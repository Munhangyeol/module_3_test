from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class AlertSetting(Base):
    """Alert configuration table."""

    __tablename__ = "alert_settings"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)

    # Alert Information
    name = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)

    # Condition Configuration (stored as JSON string)
    condition_type = Column(String(50), nullable=False)  # ip_blocked, threshold_exceeded, pattern_detected
    condition_value = Column(Text, nullable=False)  # JSON string

    # Filtering
    severity_filter = Column(String(100), nullable=True)  # Comma-separated: danger,warning

    # Status
    is_enabled = Column(Boolean, default=True, nullable=False)

    # Notification Configuration (stored as JSON string)
    notification_channels = Column(Text, nullable=False)  # JSON array: ["email", "webhook"]

    # Metadata
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)

    # Relationships
    user = relationship("User", backref="alert_settings")

    def __repr__(self):
        return f"<AlertSetting(id={self.id}, name={self.name}, is_enabled={self.is_enabled})>"


class AlertHistory(Base):
    """Alert history/logs table."""

    __tablename__ = "alert_history"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Keys
    alert_setting_id = Column(Integer, ForeignKey("alert_settings.id"), nullable=False, index=True)
    log_id = Column(Integer, ForeignKey("firewall_logs.id"), nullable=True, index=True)

    # Alert Information
    triggered_at = Column(DateTime, nullable=False, index=True)
    message = Column(String(500), nullable=False)

    # Acknowledgement
    is_acknowledged = Column(Boolean, default=False, nullable=False)
    acknowledged_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    acknowledged_at = Column(DateTime, nullable=True)

    # Relationships
    alert_setting = relationship("AlertSetting", backref="history")
    firewall_log = relationship("FirewallLog", backref="alerts")
    acknowledger = relationship("User", foreign_keys=[acknowledged_by], backref="acknowledged_alerts")

    def __repr__(self):
        return f"<AlertHistory(id={self.id}, triggered_at={self.triggered_at}, is_acknowledged={self.is_acknowledged})>"
