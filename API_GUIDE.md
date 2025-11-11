# FastAPI Application Guide

## Overview

This project has been refactored to use FastAPI as the modern web framework for the Arknights Logistics Skills API.

## Project Structure

```
app/
├── __init__.py
├── main.py           # FastAPI application entry point
├── settings.py       # Pydantic settings configuration
├── api/              # API routes
│   ├── __init__.py
│   └── health.py     # Health check endpoints
├── services/         # Business logic services
│   └── __init__.py
└── frontend/         # Frontend assets
    └── __init__.py

tests/
├── __init__.py
├── conftest.py       # Test configuration
└── test_health.py    # Health check tests

scripts/
├── setup.sh          # Setup development environment
├── dev.sh            # Run development server
└── install-browsers.sh  # Install Playwright browsers

Makefile              # Development commands
requirements.txt      # Python dependencies
.env.example          # Example environment variables
```

## Setup and Installation

### Prerequisites
- Python 3.8+
- pip

### Quick Setup

1. **Using Makefile:**
   ```bash
   make install
   make install-browsers
   ```

2. **Using shell scripts:**
   ```bash
   ./scripts/setup.sh
   ```

3. **Manual setup:**
   ```bash
   pip install -r requirements.txt
   playwright install
   ```

## Running the API

### Development Mode (with auto-reload)
```bash
make dev
# or
./scripts/dev.sh
# or
uvicorn app.main:app --reload
```

### Production Mode
```bash
make run
# or
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## Configuration

Environment variables can be set in a `.env` file. See `.env.example` for all available options.

### Key Configuration Variables

- `DEBUG` - Enable/disable debug mode (default: False)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 8000)
- `ARCHIVE_ROOT_PATH` - Root path for archives
- `PLAYWRIGHT_EXECUTABLE_PATH` - Custom Playwright executable path
- `NGINX_TEMPLATE_LOCATION` - Location of nginx template files
- `DB_TYPE` - Database type: mongodb or mysql (default: mongodb)
- `REQUEST_DELAY` - Delay between requests in seconds (default: 1.0)

## API Endpoints

### Health Check
- **Endpoint:** `GET /health`
- **Response:**
  ```json
  {
    "status": "ok",
    "message": "API is running successfully"
  }
  ```

## Testing

Run the unit tests:
```bash
make test
# or
pytest tests/ -v
```

Run tests with coverage:
```bash
pytest tests/ -v --cov=app
```

## Development Commands

All available commands can be viewed with:
```bash
make help
```

- `make install` - Install dependencies
- `make install-browsers` - Install Playwright browsers
- `make run` - Run production server
- `make dev` - Run development server with auto-reload
- `make test` - Run tests
- `make clean` - Clean up cache files
- `make lint` - Run linting checks
- `make format` - Format code
- `make type-check` - Run type checking

## Dependencies

### Core Dependencies
- **fastapi** - Modern web framework
- **uvicorn** - ASGI web server
- **pydantic** - Data validation using Python type annotations
- **pydantic-settings** - Settings management
- **playwright** - Browser automation
- **jinja2** - Template engine
- **python-multipart** - Multipart form data support

### Database Support
- **pymongo** - MongoDB driver
- **pymysql** - MySQL driver

### Utilities
- **python-dotenv** - Environment variable loading

## Adding New Endpoints

1. Create a new route file in `app/api/`:
   ```python
   # app/api/operators.py
   from fastapi import APIRouter

   router = APIRouter(prefix="/operators", tags=["operators"])

   @router.get("/")
   async def list_operators():
       return {"operators": []}
   ```

2. Include the router in `app/main.py`:
   ```python
   from app.api import operators
   app.include_router(operators.router)
   ```

## Adding New Services

Place business logic in `app/services/`:
```python
# app/services/operator_service.py
class OperatorService:
    def get_operator(self, name: str):
        # Business logic here
        pass
```

## Documentation

Once the API is running, interactive API documentation is available at:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## License

See LICENSE file in the project root.
