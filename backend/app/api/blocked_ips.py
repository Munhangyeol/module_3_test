from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from app.core.database import get_db
from app.models import BlockedIP
from app.schemas import (
    BlockedIPCreate,
    BlockedIPUpdate,
    BlockedIPResponse,
    PaginationParams,
    PaginatedResponse,
    ResponseMessage,
)

router = APIRouter(prefix="/blocked-ips", tags=["Blocked IPs"])


@router.get("/", response_model=PaginatedResponse[BlockedIPResponse])
async def get_blocked_ips(
    pagination: PaginationParams = Depends(),
    db: AsyncSession = Depends(get_db)
):
    """
    Get all blocked IPs with pagination.
    """
    # Get total count
    count_result = await db.execute(select(func.count()).select_from(BlockedIP))
    total = count_result.scalar() or 0

    # Get blocked IPs with pagination
    query = select(BlockedIP).order_by(BlockedIP.blocked_at.desc())
    query = query.offset((pagination.page - 1) * pagination.page_size).limit(pagination.page_size)

    result = await db.execute(query)
    blocked_ips = result.scalars().all()

    return PaginatedResponse.create(
        items=[BlockedIPResponse.model_validate(ip) for ip in blocked_ips],
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.post("/", response_model=BlockedIPResponse, status_code=201)
async def create_blocked_ip(
    blocked_ip_data: BlockedIPCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Block a new IP address.
    """
    # Check if IP already exists
    result = await db.execute(select(BlockedIP).where(BlockedIP.ip_address == blocked_ip_data.ip_address))
    existing_ip = result.scalar_one_or_none()

    if existing_ip:
        raise HTTPException(status_code=400, detail="IP address already blocked")

    blocked_ip = BlockedIP(**blocked_ip_data.model_dump())
    db.add(blocked_ip)
    await db.commit()
    await db.refresh(blocked_ip)

    return BlockedIPResponse.model_validate(blocked_ip)


@router.put("/{ip_id}", response_model=BlockedIPResponse)
async def update_blocked_ip(
    ip_id: int,
    blocked_ip_data: BlockedIPUpdate,
    db: AsyncSession = Depends(get_db)
):
    """
    Update a blocked IP.
    """
    result = await db.execute(select(BlockedIP).where(BlockedIP.id == ip_id))
    blocked_ip = result.scalar_one_or_none()

    if not blocked_ip:
        raise HTTPException(status_code=404, detail="Blocked IP not found")

    # Update fields
    update_dict = blocked_ip_data.model_dump(exclude_unset=True)
    for field, value in update_dict.items():
        setattr(blocked_ip, field, value)

    await db.commit()
    await db.refresh(blocked_ip)

    return BlockedIPResponse.model_validate(blocked_ip)


@router.delete("/{ip_id}", response_model=ResponseMessage)
async def delete_blocked_ip(ip_id: int, db: AsyncSession = Depends(get_db)):
    """
    Unblock an IP address (delete from blocked list).
    """
    result = await db.execute(select(BlockedIP).where(BlockedIP.id == ip_id))
    blocked_ip = result.scalar_one_or_none()

    if not blocked_ip:
        raise HTTPException(status_code=404, detail="Blocked IP not found")

    await db.delete(blocked_ip)
    await db.commit()

    return ResponseMessage(message="IP unblocked successfully", success=True)
