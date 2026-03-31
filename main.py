from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from models import SecurityEvent, SecurityEventResponse, HealthResponse, ServerStatusResponse
from security_events import get_security_events
from server_status import get_server_status, get_server_info
from typing import Optional

app = FastAPI(
    title="Security Events API",
    description="API to retrieve security events from Ubuntu server",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="ok",
        message="Security Events API is running"
    )


@app.get("/api/events", response_model=SecurityEventResponse)
async def get_events(
    limit: int = Query(50, ge=1, le=500, description="Number of events to return"),
    offset: int = Query(0, ge=0, description="Number of events to skip"),
    event_type: Optional[str] = Query(None, description="Filter by event type")
):
    """
    Get security events from the system.
    
    Query parameters:
    - limit: Number of events to return (1-500, default: 50)
    - offset: Number of events to skip (default: 0)
    - event_type: Filter by specific event type (e.g., auth, sudo, kernel)
    """
    try:
        events = get_security_events(limit=limit + offset, event_type=event_type)
        
        # Apply offset
        paginated_events = events[offset:offset + limit]
        
        return SecurityEventResponse(
            events=paginated_events,
            total_count=len(events),
            limit=limit,
            offset=offset
        )
    except PermissionError:
        raise HTTPException(
            status_code=403,
            detail="Permission denied. This API may require elevated privileges to read system logs."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving security events: {str(e)}"
        )


@app.get("/api/events/type/{event_type}", response_model=SecurityEventResponse)
async def get_events_by_type(
    event_type: str,
    limit: int = Query(50, ge=1, le=500)
):
    """
    Get security events filtered by type.
    
    Path parameters:
    - event_type: Type of events to retrieve (e.g., auth, sudo, kernel)
    """
    try:
        events = get_security_events(limit=limit, event_type=event_type)
        return SecurityEventResponse(
            events=events,
            total_count=len(events),
            limit=limit,
            offset=0
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving events: {str(e)}"
        )


@app.get("/api/events/level/{level}", response_model=SecurityEventResponse)
async def get_events_by_level(
    level: str,
    limit: int = Query(50, ge=1, le=500)
):
    """
    Get security events filtered by severity level.
    
    Path parameters:
    - level: Severity level (info, warning, critical)
    """
    valid_levels = ["info", "warning", "critical"]
    if level not in valid_levels:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid level. Must be one of: {', '.join(valid_levels)}"
        )
    
    try:
        all_events = get_security_events(limit=limit * 2)
        filtered_events = [e for e in all_events if e.level == level][:limit]
        
        return SecurityEventResponse(
            events=filtered_events,
            total_count=len(filtered_events),
            limit=limit,
            offset=0
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving events: {str(e)}"
        )


@app.get("/api/status", response_model=ServerStatusResponse)
async def get_status():
    """
    Get comprehensive server status.
    
    Returns:
    - Server health status (ok, degraded, error)
    - CPU, memory, and disk usage
    - Running services status
    - Any warnings or errors
    """
    try:
        return get_server_status()
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving server status: {str(e)}"
        )


@app.get("/api/status/info")
async def get_info():
    """
    Get server information.
    
    Returns basic server details like hostname, OS, Python version, etc.
    """
    try:
        info = get_server_info()
        return {
            "status": "ok",
            "info": info
        }
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving server info: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
