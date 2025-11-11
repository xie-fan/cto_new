# FastAPI Migration Guide

## Overview

The project has been migrated from a legacy command-line scraper to a modern FastAPI web application with a modular project structure.

## What Changed

### Legacy Entry Point
- **File:** `main.py` (command-line scraper)
- **Purpose:** CLI-based data scraping with argparse for configuration
- **Status:** Kept for backward compatibility, but no longer the main entry point

### New FastAPI Application
- **Entry Point:** `app/main.py`
- **Framework:** FastAPI with Uvicorn ASGI server
- **Purpose:** RESTful API server for accessing scraped data

## Project Structure

### New Directory Layout

```
project/
├── app/                          # New FastAPI application
│   ├── __init__.py
│   ├── main.py                   # FastAPI app creation
│   ├── settings.py               # Pydantic configuration
│   ├── api/                      # API routes
│   │   ├── __init__.py
│   │   └── health.py             # Health check endpoint
│   ├── services/                 # Business logic layer (for future)
│   │   └── __init__.py
│   └── frontend/                 # Frontend assets (for future)
│       └── __init__.py
├── tests/                        # Unit tests
│   ├── __init__.py
│   ├── conftest.py              # Test configuration
│   └── test_health.py           # Health check tests
├── scripts/                      # Development helper scripts
│   ├── setup.sh                 # Setup environment
│   ├── dev.sh                   # Run dev server
│   └── install-browsers.sh      # Install Playwright
├── Makefile                      # Development commands
├── requirements.txt              # Updated dependencies
├── .env.example                  # Updated configuration example
├── API_GUIDE.md                  # API documentation
└── FASTAPI_MIGRATION.md         # This file
```

### Legacy Files (Preserved)
The following legacy files are kept for potential future use or reference:
- `main.py` - Original CLI scraper entry point
- `config.py` - Original configuration module
- `database.py` - Database abstraction layer
- `scraper.py` - Web scraper implementation
- Other utilities and helpers

## Dependencies

### Added
- **fastapi** - Modern web framework
- **uvicorn** - ASGI web server
- **pydantic-settings** - Settings management with validation
- **playwright** - Browser automation
- **jinja2** - Template engine
- **python-multipart** - Multipart form data handling

### Removed (Legacy)
- requests (scrapers now use playwright)
- beautifulsoup4 (use playwright DOM queries)
- lxml (not needed with playwright)

### Retained
- **pymongo** - MongoDB driver for database operations
- **pymysql** - MySQL driver for database operations
- **python-dotenv** - Environment variable management

## Configuration Management

### New Pydantic Settings
The new `app/settings.py` uses Pydantic's BaseSettings for type-safe configuration:

```python
from app.settings import Settings

settings = Settings()
# Access any config value with type checking
db_type = settings.db_type
playwright_path = settings.playwright_executable_path
```

### Environment Variables
All settings can be configured via environment variables (see `.env.example`):
- `DEBUG` - Debug mode
- `HOST` and `PORT` - Server configuration
- `ARCHIVE_ROOT_PATH` - Archive location
- `PLAYWRIGHT_EXECUTABLE_PATH` - Playwright executable
- `NGINX_TEMPLATE_LOCATION` - Nginx templates
- Database connection settings
- Request configuration

## Development Workflow

### Running the Application

**Development mode (with auto-reload):**
```bash
make dev
# or
uvicorn app.main:app --reload
```

**Production mode:**
```bash
make run
# or
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Installing Playwright Browsers
```bash
make install-browsers
# or
./scripts/install-browsers.sh
# or
playwright install
```

### Running Tests
```bash
make test
# or
pytest tests/ -v
```

## API Endpoints

### Health Check
- **Endpoint:** `GET /health`
- **Response:** `{"status": "ok", "message": "API is running successfully"}`
- **Purpose:** Verify API is running

### Interactive Documentation
- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`
- **OpenAPI Schema:** `http://localhost:8000/openapi.json`

## Migration Path

### For Scrapers
Future scraper functionality should be:
1. Integrated as background tasks or scheduled jobs
2. Accessed through dedicated API endpoints in `app/api/scrapers.py`
3. Use services in `app/services/scraper_service.py` for business logic

### For CLI Tools
Existing CLI scraper (`main.py`) can still be used:
```bash
python main.py --file operators.html
python main.py --limit 10
```

But new automation should use the API instead.

## Testing

### Unit Tests
All tests are in the `tests/` directory with pytest:

```bash
pytest tests/ -v                    # Run all tests
pytest tests/test_health.py -v     # Run specific test
pytest tests/ -v --cov=app         # Run with coverage
```

### Integration Tests (Future)
Once more endpoints are added, integration tests can be added to the `tests/` directory.

## Next Steps

1. **Add database service layer** (`app/services/database.py`)
2. **Create operator endpoints** (`app/api/operators.py`)
3. **Add scraper API endpoints** (`app/api/scrapers.py`)
4. **Implement authentication** (JWT/OAuth2)
5. **Add request logging and monitoring**
6. **Deploy with Docker** (add Dockerfile)
7. **Set up CI/CD pipeline** (GitHub Actions/GitLab CI)

## Backward Compatibility

The legacy CLI scraper is still available and functional. You can continue using it:
```bash
python main.py --create-sample
python main.py --file operators.html --limit 5
```

This allows for a gradual migration where both systems can coexist during the transition period.

## Reference Documentation

- [API_GUIDE.md](API_GUIDE.md) - Detailed API usage guide
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
