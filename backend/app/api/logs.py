from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from typing import Optional
from datetime import datetime, timedelta

from app.core.database import get_db
from app.models import FirewallLog
from app.schemas import (
    FirewallLogCreate,
    FirewallLogUpdate,
    FirewallLogResponse,
    LogStatistics,
    PaginationParams,
    PaginatedResponse,
    ResponseMessage,
)

router = APIRouter(prefix="/logs", tags=["Firewall Logs"])


@router.get("/", response_model=PaginatedResponse[FirewallLogResponse])
async def get_logs(
    pagination: PaginationParams = Depends(),
    action: Optional[str] = Query(None, description="Filter by action (blocked/allowed)"),
    severity: Optional[str] = Query(None, description="Filter by severity (danger/warning/success/info)"),
    source_ip: Optional[str] = Query(None, description="Filter by source IP"),
    db: AsyncSession = Depends(get_db)
):
    """
    Get firewall logs with pagination and filtering.
    """
    # Build query with filters
    query = select(FirewallLog)
    conditions = []

    if action:
        conditions.append(FirewallLog.action == action)
    if severity:
        conditions.append(FirewallLog.severity == severity)
    if source_ip:
        conditions.append(FirewallLog.source_ip == source_ip)

    if conditions:
        query = query.where(and_(*conditions))

    # Order by timestamp descending (newest first)
    query = query.order_by(FirewallLog.timestamp.desc())

    # Get total count
    count_query = select(func.count()).select_from(FirewallLog)
    if conditions:
        count_query = count_query.where(and_(*conditions))

    result = await db.execute(count_query)
    total = result.scalar() or 0

    # Apply pagination
    query = query.offset((pagination.page - 1) * pagination.page_size).limit(pagination.page_size)

    # Execute query
    result = await db.execute(query)
    logs = result.scalars().all()

    return PaginatedResponse.create(
        items=[FirewallLogResponse.model_validate(log) for log in logs],
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.get("/statistics", response_model=LogStatistics)
async def get_log_statistics(db: AsyncSession = Depends(get_db)):
    """
    Get log statistics for dashboard.
    """
    # Total logs count
    total_logs_result = await db.execute(select(func.count()).select_from(FirewallLog))
    total_logs = total_logs_result.scalar() or 0

    # Blocked IPs count (distinct source IPs with action='blocked')
    blocked_ips_result = await db.execute(
        select(func.count(func.distinct(FirewallLog.source_ip)))
        .where(FirewallLog.action == "blocked")
    )
    blocked_ips = blocked_ips_result.scalar() or 0

    # Today's warnings count
    today_start = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    today_warnings_result = await db.execute(
        select(func.count())
        .select_from(FirewallLog)
        .where(
            and_(
                FirewallLog.timestamp >= today_start,
                FirewallLog.severity.in_(["warning", "danger"])
            )
        )
    )
    today_warnings = today_warnings_result.scalar() or 0

    return LogStatistics(
        total_logs=total_logs,
        blocked_ips=blocked_ips,
        today_warnings=today_warnings,
        system_status="active"
    )


@router.get("/{log_id}", response_model=FirewallLogResponse)
async def get_log(log_id: int, db: AsyncSession = Depends(get_db)):
    """
    Get a specific firewall log by ID.
    """
    result = await db.execute(select(FirewallLog).where(FirewallLog.id == log_id))
    log = result.scalar_one_or_none()

    if not log:
        raise HTTPException(status_code=404, detail="Log not found")

    return FirewallLogResponse.model_validate(log)


@router.post("/", response_model=FirewallLogResponse, status_code=201)
async def create_log(log_data: FirewallLogCreate, db: AsyncSession = Depends(get_db)):
    """
    Create a new firewall log entry.
    """
    log = FirewallLog(**log_data.model_dump())
    db.add(log)
    await db.commit()
    await db.refresh(log)

    return FirewallLogResponse.model_validate(log)


@router.delete("/{log_id}", response_model=ResponseMessage)
async def delete_log(log_id: int, db: AsyncSession = Depends(get_db)):
    """
    Delete a firewall log entry.
    """
    result = await db.execute(select(FirewallLog).where(FirewallLog.id == log_id))
    log = result.scalar_one_or_none()

    if not log:
        raise HTTPException(status_code=404, detail="Log not found")

    await db.delete(log)
    await db.commit()

    return ResponseMessage(message="Log deleted successfully", success=True)
