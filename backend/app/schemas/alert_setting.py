from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, Dict, Any, List


class AlertSettingBase(BaseModel):
    """Base schema for alert setting."""

    name: str = Field(max_length=100, description="Alert name")
    description: Optional[str] = Field(None, max_length=500, description="Alert description")
    condition_type: str = Field(max_length=50, description="Condition type (ip_blocked/threshold_exceeded/pattern_detected)")
    condition_value: Dict[str, Any] = Field(description="Condition configuration (JSON)")
    severity_filter: Optional[str] = Field(None, max_length=100, description="Severity filter (comma-separated)")
    is_enabled: bool = Field(default=True, description="Enable/disable alert")
    notification_channels: List[str] = Field(description="Notification channels (email/webhook)")


class AlertSettingCreate(AlertSettingBase):
    """Schema for creating an alert setting."""

    user_id: int = Field(description="User ID who owns this alert")


class AlertSettingUpdate(BaseModel):
    """Schema for updating an alert setting."""

    name: Optional[str] = Field(None, max_length=100)
    description: Optional[str] = Field(None, max_length=500)
    condition_type: Optional[str] = Field(None, max_length=50)
    condition_value: Optional[Dict[str, Any]] = None
    severity_filter: Optional[str] = Field(None, max_length=100)
    is_enabled: Optional[bool] = None
    notification_channels: Optional[List[str]] = None


class AlertSettingResponse(AlertSettingBase):
    """Schema for alert setting response."""

    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class AlertHistoryResponse(BaseModel):
    """Schema for alert history response."""

    id: int
    alert_setting_id: int
    log_id: Optional[int]
    triggered_at: datetime
    message: str
    is_acknowledged: bool
    acknowledged_by: Optional[int]
    acknowledged_at: Optional[datetime]

    class Config:
        from_attributes = True
