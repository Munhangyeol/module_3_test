from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class BlockedIPBase(BaseModel):
    """Base schema for blocked IP."""

    ip_address: str = Field(max_length=45, description="IP address to block")
    reason: str = Field(max_length=500, description="Reason for blocking")
    block_type: str = Field(max_length=20, description="Block type (manual/automatic)")
    expires_at: Optional[datetime] = Field(None, description="Expiration time (NULL for permanent)")


class BlockedIPCreate(BlockedIPBase):
    """Schema for creating a blocked IP."""

    blocked_by: Optional[int] = Field(None, description="User ID who blocked this IP")


class BlockedIPUpdate(BaseModel):
    """Schema for updating a blocked IP."""

    reason: Optional[str] = Field(None, max_length=500)
    expires_at: Optional[datetime] = None
    is_active: Optional[bool] = None


class BlockedIPResponse(BlockedIPBase):
    """Schema for blocked IP response."""

    id: int
    blocked_by: Optional[int]
    blocked_at: datetime
    is_active: bool

    class Config:
        from_attributes = True
