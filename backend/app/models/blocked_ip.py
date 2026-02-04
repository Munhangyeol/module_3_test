from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.core.database import Base


class BlockedIP(Base):
    """Blocked IP addresses table."""

    __tablename__ = "blocked_ips"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # IP Information
    ip_address = Column(String(45), unique=True, nullable=False, index=True)  # IPv6 support
    reason = Column(String(500), nullable=False)

    # Block Configuration
    block_type = Column(String(20), nullable=False)  # manual/automatic
    blocked_by = Column(Integer, ForeignKey("users.id"), nullable=True)

    # Time Management
    blocked_at = Column(DateTime, server_default=func.now(), nullable=False)
    expires_at = Column(DateTime, nullable=True)  # NULL = permanent

    # Status
    is_active = Column(Boolean, default=True, nullable=False)

    # Relationships
    blocker = relationship("User", backref="blocked_ips")

    def __repr__(self):
        return f"<BlockedIP(id={self.id}, ip_address={self.ip_address}, is_active={self.is_active})>"
