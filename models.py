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
