# Quick Start Guide

Get the Firewall Monitor Backend API running in 3 minutes.

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

## Step-by-Step Setup

### 1. Navigate to Backend Directory

```bash
cd backend
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- FastAPI (web framework)
- Uvicorn (ASGI server)
- SQLAlchemy (ORM)
- Pydantic (data validation)
- And other required packages

### 3. Setup Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# (Optional) Edit .env to change SECRET_KEY for production
```

**For development, the default values in `.env.example` work fine.**

### 4. Start the Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output:**
```
INFO:     Will watch for changes in these directories: [...]
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
✓ Database initialized successfully
INFO:     Application startup complete.
```

🎉 **The server is now running!**

## Verify Installation

### Method 1: Browser

1. Open http://localhost:8000/docs in your browser
2. You should see interactive API documentation (Swagger UI)
3. Try the `/health` endpoint - click "Try it out" then "Execute"

### Method 2: Command Line

```bash
# Test health check
curl http://localhost:8000/health

# Expected response:
# {"message":"Firewall Monitor API is running","success":true}
```

## Access Points

- **API Server**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Common Issues

### Port Already in Use

If port 8000 is already in use, change the port:

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```

### Module Not Found Errors

Make sure you're in the `backend/` directory when running the server:

```bash
pwd  # Should show: .../module_3/backend
```

### Database Errors

The database is created automatically. If you encounter issues:

```bash
# Delete the database file
rm database/firewall_monitor.db

# Restart the server (database will be recreated)
```

## Next Steps

### Try the API

**Get empty log list:**
```bash
curl http://localhost:8000/api/v1/logs/
```

**Create a log entry:**
```bash
curl -X POST http://localhost:8000/api/v1/logs/ \
  -H "Content-Type: application/json" \
  -d '{
    "timestamp": "2026-02-04T15:00:00",
    "source_ip": "192.168.1.100",
    "destination_ip": "10.0.0.1",
    "protocol": "TCP",
    "action": "blocked",
    "severity": "danger",
    "message": "Test log entry"
  }'
```

**Get statistics:**
```bash
curl http://localhost:8000/api/v1/logs/statistics
```

### Connect Frontend

1. Make sure backend is running on port 8000
2. Start the frontend (should be on port 3000)
3. Frontend will automatically connect to backend API

### Explore API Documentation

Visit http://localhost:8000/docs to:
- See all available endpoints
- Try requests interactively
- View request/response schemas
- Test API without writing code

## Stopping the Server

Press `CTRL+C` in the terminal where the server is running.

## Production Deployment

For production, use more workers and disable auto-reload:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

**Important for production:**
1. Change `SECRET_KEY` in `.env` to a strong random value
2. Set `DEBUG=False` in config
3. Use PostgreSQL instead of SQLite
4. Enable HTTPS
5. Use a reverse proxy (nginx/Apache)

## Need Help?

- Check `README.md` for detailed documentation
- Check `VERIFICATION.md` for testing procedures
- Review API docs at http://localhost:8000/docs

---

**That's it! You're ready to start developing.** 🚀
