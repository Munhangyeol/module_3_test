from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class FirewallLogBase(BaseModel):
    """Base schema for firewall log."""

    timestamp: datetime = Field(description="Log timestamp")
    source_ip: str = Field(max_length=45, description="Source IP address")
    destination_ip: str = Field(max_length=45, description="Destination IP address")
    source_port: Optional[int] = Field(None, ge=0, le=65535, description="Source port")
    destination_port: Optional[int] = Field(None, ge=0, le=65535, description="Destination port")
    protocol: str = Field(max_length=10, description="Protocol (TCP/UDP/ICMP)")
    action: str = Field(max_length=20, description="Action (blocked/allowed)")
    severity: str = Field(max_length=20, description="Severity (danger/warning/success/info)")
    message: str = Field(max_length=500, description="Log message")
    rule_id: Optional[str] = Field(None, max_length=50, description="Firewall rule ID")
    bytes_sent: Optional[int] = Field(0, ge=0, description="Bytes sent")
    bytes_received: Optional[int] = Field(0, ge=0, description="Bytes received")
    country: Optional[str] = Field(None, max_length=100, description="Country from GeoIP")
    threat_type: Optional[str] = Field(None, max_length=100, description="Type of threat detected")


class FirewallLogCreate(FirewallLogBase):
    """Schema for creating a firewall log."""
    pass


class FirewallLogUpdate(BaseModel):
    """Schema for updating a firewall log."""

    severity: Optional[str] = Field(None, max_length=20)
    message: Optional[str] = Field(None, max_length=500)
    threat_type: Optional[str] = Field(None, max_length=100)


class FirewallLogResponse(FirewallLogBase):
    """Schema for firewall log response."""

    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class LogStatistics(BaseModel):
    """Schema for log statistics (dashboard)."""

    total_logs: int = Field(description="Total number of logs")
    blocked_ips: int = Field(description="Number of blocked IPs")
    today_warnings: int = Field(description="Number of warnings today")
    system_status: str = Field(description="System status (active/inactive)")
