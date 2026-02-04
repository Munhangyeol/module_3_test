from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
import json

from app.core.database import get_db
from app.models import AlertSetting
from app.schemas import (
    AlertSettingCreate,
    AlertSettingUpdate,
    AlertSettingResponse,
    PaginationParams,
    PaginatedResponse,
    ResponseMessage,
)

router = APIRouter(prefix="/settings", tags=["Settings"])


@router.get("/alerts", response_model=PaginatedResponse[AlertSettingResponse])
async def get_alert_settings(
    pagination: PaginationParams = Depends(),
    db: AsyncSession = Depends(get_db)
):
    """
    Get all alert settings with pagination.
    """
    # Get total count
    count_result = await db.execute(select(func.count()).select_from(AlertSetting))
    total = count_result.scalar() or 0

    # Get alert settings with pagination
    query = select(AlertSetting).order_by(AlertSetting.created_at.desc())
    query = query.offset((pagination.page - 1) * pagination.page_size).limit(pagination.page_size)

    result = await db.execute(query)
    settings = result.scalars().all()

    # Convert JSON strings to dicts for response
    response_items = []
    for setting in settings:
        setting_dict = {
            "id": setting.id,
            "user_id": setting.user_id,
            "name": setting.name,
            "description": setting.description,
            "condition_type": setting.condition_type,
            "condition_value": json.loads(setting.condition_value) if isinstance(setting.condition_value, str) else setting.condition_value,
            "severity_filter": setting.severity_filter,
            "is_enabled": setting.is_enabled,
            "notification_channels": json.loads(setting.notification_channels) if isinstance(setting.notification_channels, str) else setting.notification_channels,
            "created_at": setting.created_at,
            "updated_at": setting.updated_at,
        }
        response_items.append(AlertSettingResponse(**setting_dict))

    return PaginatedResponse.create(
        items=response_items,
        total=total,
        page=pagination.page,
        page_size=pagination.page_size
    )


@router.post("/alerts", response_model=AlertSettingResponse, status_code=201)
async def create_alert_setting(
    setting_data: AlertSettingCreate,
    db: AsyncSession = Depends(get_db)
):
    """
    Create a new alert setting.
    """
    # Convert dicts/lists to JSON strings for storage
    setting_dict = setting_data.model_dump()
    setting_dict["condition_value"] = json.dumps(setting_dict["condition_value"])
    setting_dict["notification_channels"] = json.dumps(setting_dict["notification_channels"])

    setting = AlertSetting(**setting_dict)
    db.add(setting)
    await db.commit()
    await db.refresh(setting)

    # Convert back to dict for response
    response_dict = {
        "id": setting.id,
        "user_id": setting.user_id,
        "name": setting.name,
        "description": setting.description,
        "condition_type": setting.condition_type,
        "condition_value": json.loads(setting.condition_value),
        "severity_filter": setting.severity_filter,
        "is_enabled": setting.is_enabled,
        "notification_channels": json.loads(setting.notification_channels),
        "created_at": setting.created_at,
        "updated_at": setting.updated_at,
    }

    return AlertSettingResponse(**response_dict)


@router.put("/alerts/{setting_id}", response_model=AlertSettingResponse)
async def update_alert_setting(
    setting_id: int,
    setting_data: AlertSettingUpdate,
    db: AsyncSession = Depends(get_db)
):
    """
    Update an alert setting.
    """
    result = await db.execute(select(AlertSetting).where(AlertSetting.id == setting_id))
    setting = result.scalar_one_or_none()

    if not setting:
        raise HTTPException(status_code=404, detail="Alert setting not found")

    # Update fields
    update_dict = setting_data.model_dump(exclude_unset=True)
    for field, value in update_dict.items():
        if field == "condition_value" and value is not None:
            setattr(setting, field, json.dumps(value))
        elif field == "notification_channels" and value is not None:
            setattr(setting, field, json.dumps(value))
        else:
            setattr(setting, field, value)

    await db.commit()
    await db.refresh(setting)

    # Convert back to dict for response
    response_dict = {
        "id": setting.id,
        "user_id": setting.user_id,
        "name": setting.name,
        "description": setting.description,
        "condition_type": setting.condition_type,
        "condition_value": json.loads(setting.condition_value),
        "severity_filter": setting.severity_filter,
        "is_enabled": setting.is_enabled,
        "notification_channels": json.loads(setting.notification_channels),
        "created_at": setting.created_at,
        "updated_at": setting.updated_at,
    }

    return AlertSettingResponse(**response_dict)


@router.delete("/alerts/{setting_id}", response_model=ResponseMessage)
async def delete_alert_setting(setting_id: int, db: AsyncSession = Depends(get_db)):
    """
    Delete an alert setting.
    """
    result = await db.execute(select(AlertSetting).where(AlertSetting.id == setting_id))
    setting = result.scalar_one_or_none()

    if not setting:
        raise HTTPException(status_code=404, detail="Alert setting not found")

    await db.delete(setting)
    await db.commit()

    return ResponseMessage(message="Alert setting deleted successfully", success=True)
