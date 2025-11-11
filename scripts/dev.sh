#!/bin/bash
# Run the API Server in Development Mode with Auto-Reload

set -e

echo "=== Arknights Logistics Skills API - Development Mode ==="
echo "Starting development server with auto-reload..."
echo ""

exec python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
