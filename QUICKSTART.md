# FastAPI Security Events API - Quick Start

## What You Have

A production-ready FastAPI application that retrieves security events from Ubuntu servers with:
- ✅ **FastAPI** - Modern async web framework
- ✅ **Pydantic** - Data validation and serialization
- ✅ **CORS** - Cross-Origin Resource Sharing enabled
- ✅ **Type hints** - Full type annotations for IDE support
- ✅ **Auto-documentation** - Swagger UI and ReDoc included

## Installation

```bash
pip3 install -r requirements.txt
```

## Running the Server

**Option 1: Simple startup script**
```bash
./start.sh
```

**Option 2: Direct with Python**
```bash
python3 main.py
```

**Option 3: Direct with Uvicorn (with auto-reload)**
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## Access the API

Once running, visit:
- **API**: http://localhost:8000/api/events
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Quick Examples

```bash
# Get last 50 security events
curl http://localhost:8000/api/events

# Get 20 events with pagination
curl 'http://localhost:8000/api/events?limit=20&offset=0'

# Get only authentication events
curl 'http://localhost:8000/api/events?event_type=auth'

# Get critical security events
curl http://localhost:8000/api/events/level/critical

# Get sudo command events
curl http://localhost:8000/api/events/type/sudo
```

## Project Files

| File | Purpose |
|------|---------|
| `main.py` | FastAPI application and route handlers |
| `models.py` | Pydantic models for data validation |
| `security_events.py` | Log parsing and event extraction |
| `requirements.txt` | Python package dependencies |
| `test_api.py` | API unit tests |
| `start.sh` | Startup script |
| `README.md` | Full documentation |

## Features

### Security Event Parsing
- Reads `/var/log/auth.log` for authentication events
- Parses `/var/log/syslog` for system events
- Extracts timestamps, event types, severity levels, users, and hosts

### Event Types
- `auth` - Authentication events
- `failed_auth` - Failed login attempts
- `invalid_user` - Invalid user attempts
- `sudo` - Sudo command execution
- `kernel` - Kernel events
- `system` - General system events

### Severity Levels
- `info` - Informational events
- `warning` - Warning events (failed logins, errors)
- `critical` - Critical events

### API Endpoints
- `GET /` - Health check
- `GET /api/events` - Get security events with pagination
- `GET /api/events/type/{event_type}` - Filter by type
- `GET /api/events/level/{level}` - Filter by severity

## Running Tests

```bash
python3 test_api.py
```

## Notes

- The API will return an empty list if run outside Ubuntu or without log file permissions
- To read system logs, you may need elevated privileges: `sudo python3 main.py`
- CORS is configured to allow all origins (`allow_origins=["*"]`) - modify for production
- The API is async and handles concurrent requests efficiently

## Deployment

For production, use a production server like Gunicorn:

```bash
pip3 install gunicorn
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app
```

Or with Docker (create a Dockerfile as needed).

Enjoy! 🚀
