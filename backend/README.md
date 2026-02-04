# Firewall Monitor Backend API

FastAPI-based backend for the Firewall Log Monitoring Web Admin Page.

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry point
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py          # Application settings
│   │   └── database.py        # Database connection and session management
│   ├── models/
│   │   ├── __init__.py
│   │   ├── firewall_log.py    # FirewallLog model
│   │   ├── user.py            # User model
│   │   ├── alert_setting.py   # AlertSetting & AlertHistory models
│   │   └── blocked_ip.py      # BlockedIP model
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── common.py          # Pagination and common schemas
│   │   ├── firewall_log.py    # Firewall log schemas
│   │   ├── user.py            # User schemas
│   │   ├── alert_setting.py   # Alert setting schemas
│   │   └── blocked_ip.py      # Blocked IP schemas
│   └── api/
│       ├── __init__.py
│       ├── health.py          # Health check endpoints
│       ├── logs.py            # Firewall log endpoints
│       ├── users.py           # User management endpoints
│       ├── settings.py        # Alert settings endpoints
│       └── blocked_ips.py     # Blocked IP endpoints
├── database/
│   └── firewall_monitor.db    # SQLite database (auto-created)
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
├── .env                      # Environment variables (not in git)
└── .gitignore               # Git ignore rules

```

## Technology Stack

- **FastAPI 0.109.2**: Modern, fast web framework
- **SQLAlchemy 2.0.25**: Async ORM
- **SQLite + aiosqlite**: Database (can migrate to PostgreSQL later)
- **Pydantic 2.6.1**: Data validation
- **Uvicorn 0.27.1**: ASGI server

## Setup Instructions

### 1. Install Dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy environment template
cp .env.example .env

# Edit .env and update SECRET_KEY (required for production!)
# Generate a strong secret key:
# python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Run the Server

**Development mode (with auto-reload):**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Production mode:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

### 4. Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

## Database Schema

### Tables

#### 1. firewall_logs
Stores firewall log entries with comprehensive metadata.

**Columns:**
- `id`: Primary key
- `timestamp`: Log timestamp (indexed)
- `source_ip`, `destination_ip`: IP addresses (source_ip indexed)
- `source_port`, `destination_port`: Port numbers
- `protocol`: TCP/UDP/ICMP
- `action`: blocked/allowed (indexed)
- `severity`: danger/warning/success/info (indexed)
- `message`: Log message
- `rule_id`: Firewall rule ID
- `bytes_sent`, `bytes_received`: Traffic volume
- `country`: GeoIP country
- `threat_type`: Threat classification
- `created_at`: Record creation time

**Indexes:**
- Composite: `(timestamp, severity)`, `(source_ip, action)`

#### 2. users
User accounts with role-based access.

**Columns:**
- `id`: Primary key
- `username`: Unique username (indexed)
- `email`: Unique email (indexed)
- `hashed_password`: Bcrypt hashed password
- `full_name`: Optional full name
- `role`: admin/operator/viewer
- `is_active`: Account status
- `last_login`: Last login timestamp
- `created_at`, `updated_at`: Timestamps

#### 3. alert_settings
Configurable alert rules.

**Columns:**
- `id`: Primary key
- `user_id`: Foreign key to users (indexed)
- `name`, `description`: Alert metadata
- `condition_type`: ip_blocked/threshold_exceeded/pattern_detected
- `condition_value`: JSON configuration
- `severity_filter`: Comma-separated severities
- `is_enabled`: Active status
- `notification_channels`: JSON array (email/webhook)
- `created_at`, `updated_at`: Timestamps

#### 4. alert_history
Alert trigger history.

**Columns:**
- `id`: Primary key
- `alert_setting_id`: Foreign key to alert_settings (indexed)
- `log_id`: Foreign key to firewall_logs (indexed)
- `triggered_at`: Trigger timestamp (indexed)
- `message`: Alert message
- `is_acknowledged`: Acknowledgement status
- `acknowledged_by`: Foreign key to users
- `acknowledged_at`: Acknowledgement timestamp

#### 5. blocked_ips
Blocked IP address management.

**Columns:**
- `id`: Primary key
- `ip_address`: Unique IP address (indexed)
- `reason`: Block reason
- `block_type`: manual/automatic
- `blocked_by`: Foreign key to users
- `blocked_at`: Block timestamp
- `expires_at`: Expiration time (NULL for permanent)
- `is_active`: Active status

## API Endpoints

### Health Check
- `GET /health` - Server health status
- `GET /` - API information

### Firewall Logs (`/api/v1/logs`)
- `GET /api/v1/logs/` - List logs (with pagination & filters)
  - Query params: `page`, `page_size`, `action`, `severity`, `source_ip`
- `GET /api/v1/logs/statistics` - Dashboard statistics
- `GET /api/v1/logs/{log_id}` - Get log by ID
- `POST /api/v1/logs/` - Create log entry
- `DELETE /api/v1/logs/{log_id}` - Delete log

### Users (`/api/v1/users`)
- `GET /api/v1/users/` - List users (with pagination)
- `GET /api/v1/users/{user_id}` - Get user by ID
- `POST /api/v1/users/` - Create user
- `PUT /api/v1/users/{user_id}` - Update user
- `DELETE /api/v1/users/{user_id}` - Delete user

### Alert Settings (`/api/v1/settings`)
- `GET /api/v1/settings/alerts` - List alert settings
- `POST /api/v1/settings/alerts` - Create alert setting
- `PUT /api/v1/settings/alerts/{setting_id}` - Update alert setting
- `DELETE /api/v1/settings/alerts/{setting_id}` - Delete alert setting

### Blocked IPs (`/api/v1/blocked-ips`)
- `GET /api/v1/blocked-ips/` - List blocked IPs
- `POST /api/v1/blocked-ips/` - Block IP
- `PUT /api/v1/blocked-ips/{ip_id}` - Update blocked IP
- `DELETE /api/v1/blocked-ips/{ip_id}` - Unblock IP

## Features

### Implemented
✅ FastAPI application with CORS middleware
✅ SQLAlchemy 2.0 async database integration
✅ Complete database schema (5 tables)
✅ Pydantic schemas for request/response validation
✅ RESTful API endpoints (skeleton implementation)
✅ Pagination support with configurable page sizes
✅ Query filtering for logs (action, severity, source_ip)
✅ Statistics endpoint for dashboard
✅ Comprehensive API documentation (OpenAPI/Swagger)
✅ Database auto-initialization on startup
✅ Environment-based configuration

### Pending (Next Phase)
- [ ] JWT authentication implementation
- [ ] Password hashing with bcrypt
- [ ] Role-based access control (RBAC)
- [ ] Advanced filtering and search
- [ ] Real-time WebSocket support
- [ ] Alert triggering logic
- [ ] Email/webhook notifications
- [ ] Data seeding scripts
- [ ] Unit and integration tests

## Configuration

### Environment Variables

Edit `.env` file:

```env
# Database
DATABASE_URL=sqlite+aiosqlite:///./database/firewall_monitor.db

# CORS (add your frontend URLs)
CORS_ORIGINS=["http://localhost:3000","http://127.0.0.1:3000"]

# JWT (change SECRET_KEY in production!)
SECRET_KEY=your-secret-key-here-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Pagination
DEFAULT_PAGE_SIZE=50
MAX_PAGE_SIZE=200

# Log Retention
LOG_RETENTION_DAYS=90
```

### CORS Configuration

The backend is configured to accept requests from:
- `http://localhost:3000` (Next.js dev server)
- `http://127.0.0.1:3000`

To add more origins, update `CORS_ORIGINS` in `.env`.

## Development

### Database Migrations

The database schema is automatically created on first run. To reset the database:

```bash
# Stop the server
# Delete the database file
rm database/firewall_monitor.db

# Restart the server (database will be recreated)
uvicorn app.main:app --reload
```

### Adding New Endpoints

1. Create model in `app/models/`
2. Create schema in `app/schemas/`
3. Create router in `app/api/`
4. Register router in `app/main.py`

### Code Structure Best Practices

- **Models**: SQLAlchemy ORM models (database tables)
- **Schemas**: Pydantic models (request/response validation)
- **API Routers**: Endpoint handlers (business logic)
- **Core**: Configuration, database, utilities

## Testing

### Manual Testing with curl

```bash
# Health check
curl http://localhost:8000/health

# Get logs (empty initially)
curl http://localhost:8000/api/v1/logs/

# Get statistics
curl http://localhost:8000/api/v1/logs/statistics

# Create a log entry
curl -X POST http://localhost:8000/api/v1/logs/ \
  -H "Content-Type: application/json" \
  -d '{
    "timestamp": "2026-02-04T15:00:00",
    "source_ip": "192.168.1.100",
    "destination_ip": "10.0.0.1",
    "protocol": "TCP",
    "action": "blocked",
    "severity": "danger",
    "message": "Suspicious activity detected"
  }'
```

### Frontend Integration

The backend is ready for frontend integration. Update your frontend API client to point to:

```javascript
const API_BASE_URL = 'http://localhost:8000/api/v1';

// Example: Fetch logs
const response = await fetch(`${API_BASE_URL}/logs/`);
const data = await response.json();
// data.items contains the log entries
// data.total, data.page, data.page_size, data.total_pages
```

## Troubleshooting

### Database Locked Error
If you get "database is locked" errors:
- Ensure only one server instance is running
- Close any SQLite browser tools

### Import Errors
If you get import errors:
- Ensure you're running from the `backend/` directory
- Check that all `__init__.py` files exist

### CORS Errors
If frontend can't connect:
- Verify frontend URL is in `CORS_ORIGINS`
- Check that backend is running on port 8000
- Use browser DevTools Network tab to inspect requests

## License

This project is part of the Firewall Monitor system.
