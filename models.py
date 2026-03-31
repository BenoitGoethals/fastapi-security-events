from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List


class SecurityEvent(BaseModel):
    """Pydantic model for security events"""
    timestamp: datetime = Field(..., description="Event timestamp")
    event_type: str = Field(..., description="Type of security event (e.g., auth, sudo, firewall)")
    level: str = Field(..., description="Severity level: info, warning, critical")
    source: str = Field(..., description="Event source (e.g., sshd, sudo, kernel)")
    message: str = Field(..., description="Event message")
    user: Optional[str] = Field(None, description="Associated user")
    host: Optional[str] = Field(None, description="Associated host/IP")


class SecurityEventResponse(BaseModel):
    """Response model for security events"""
    events: List[SecurityEvent]
    total_count: int
    limit: int
    offset: int


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    message: str


class SystemStatus(BaseModel):
    """System status information"""
    cpu_percent: float = Field(..., description="CPU usage percentage (0-100)")
    memory_percent: float = Field(..., description="Memory usage percentage (0-100)")
    disk_percent: float = Field(..., description="Disk usage percentage (0-100)")
    uptime_seconds: float = Field(..., description="System uptime in seconds")


class ServerStatusResponse(BaseModel):
    """Server status response"""
    status: str = Field(..., description="Server status: ok, degraded, error")
    timestamp: datetime = Field(..., description="Status timestamp")
    system: SystemStatus = Field(..., description="System resource usage")
    services: dict = Field(..., description="Running services status")
    warnings: List[str] = Field(default_factory=list, description="Any warnings")
    errors: List[str] = Field(default_factory=list, description="Any errors")
