# Security Events API

A FastAPI application that retrieves and exposes security events from an Ubuntu server with CORS support and Pydantic validation.

## Features

- **FastAPI** - Modern, fast web framework for building APIs
- **Pydantic** - Data validation and serialization
- **CORS** - Cross-Origin Resource Sharing enabled for all origins
- **Security Event Parsing** - Reads and parses:
  - `/var/log/auth.log` - Authentication events
  - `/var/log/syslog` - System events
- **Event Filtering** - Filter by type, severity level, or pagination
- **Interactive Documentation** - Auto-generated Swagger UI and ReDoc

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python main.py
```

Or with uvicorn directly:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check
- **GET** `/` - Health check endpoint

### Get Events
- **GET** `/api/events` - Get security events with pagination
  - Query Parameters:
    - `limit` (1-500, default: 50) - Number of events to return
    - `offset` (default: 0) - Number of events to skip
    - `event_type` (optional) - Filter by event type

### Get Events by Type
- **GET** `/api/events/type/{event_type}` - Filter events by type
  - Path Parameters:
    - `event_type` - Type of events (e.g., `auth`, `sudo`, `kernel`)

### Get Events by Level
- **GET** `/api/events/level/{level}` - Filter events by severity
  - Path Parameters:
    - `level` - Severity level (`info`, `warning`, `critical`)

## Data Models

### SecurityEvent
```python
{
    "timestamp": "2024-01-15T10:30:45",
    "event_type": "auth",
    "level": "info",
    "source": "sshd",
    "message": "Accepted publickey for user from 192.168.1.100 port 54321",
    "user": "user",
    "host": "192.168.1.100"
}
```

### SecurityEventResponse
```python
{
    "events": [...],
    "total_count": 150,
    "limit": 50,
    "offset": 0
}
```

## Example Requests

```bash
# Get latest 50 security events
curl http://localhost:8000/api/events

# Get 20 events, skip first 10
curl http://localhost:8000/api/events?limit=20&offset=10

# Get authentication events only
curl http://localhost:8000/api/events?event_type=auth

# Get all warning-level events
curl http://localhost:8000/api/events/level/warning

# Get sudo events
curl http://localhost:8000/api/events/type/sudo
```

## Interactive Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Requirements

- Python 3.8+
- FastAPI 0.104.1
- Uvicorn 0.24.0
- Pydantic 2.5.0

## Notes

- The API requires appropriate file permissions to read `/var/log/auth.log` and `/var/log/syslog`
- Run with elevated privileges if needed: `sudo python main.py`
- CORS is configured to allow all origins - modify for production use
