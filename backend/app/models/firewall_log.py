from sqlalchemy import Column, Integer, String, DateTime, BigInteger, Index
from sqlalchemy.sql import func
from app.core.database import Base


class FirewallLog(Base):
    """Firewall log entries table."""

    __tablename__ = "firewall_logs"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Timestamp
    timestamp = Column(DateTime, nullable=False, index=True)

    # IP and Port Information
    source_ip = Column(String(45), nullable=False, index=True)  # IPv6 support
    destination_ip = Column(String(45), nullable=False)
    source_port = Column(Integer, nullable=True)
    destination_port = Column(Integer, nullable=True)

    # Protocol and Action
    protocol = Column(String(10), nullable=False)  # TCP/UDP/ICMP
    action = Column(String(20), nullable=False, index=True)  # blocked/allowed
    severity = Column(String(20), nullable=False, index=True)  # danger/warning/success/info

    # Log Details
    message = Column(String(500), nullable=False)
    rule_id = Column(String(50), nullable=True)

    # Traffic Information
    bytes_sent = Column(BigInteger, nullable=True, default=0)
    bytes_received = Column(BigInteger, nullable=True, default=0)

    # GeoIP and Threat Information
    country = Column(String(100), nullable=True)
    threat_type = Column(String(100), nullable=True)  # DDoS, SQL Injection, etc.

    # Metadata
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    # Composite Indexes for common queries
    __table_args__ = (
        Index('idx_timestamp_severity', 'timestamp', 'severity'),
        Index('idx_source_ip_action', 'source_ip', 'action'),
    )

    def __repr__(self):
        return f"<FirewallLog(id={self.id}, timestamp={self.timestamp}, source_ip={self.source_ip}, action={self.action})>"
