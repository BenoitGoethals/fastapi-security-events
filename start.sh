#!/bin/bash
# Start the Security Events API server

echo "Starting Security Events API..."
echo "================================"
echo ""
echo "FastAPI Security Events API will start on http://0.0.0.0:8000"
echo ""
echo "Documentation available at:"
echo "  - Swagger UI: http://localhost:8000/docs"
echo "  - ReDoc: http://localhost:8000/redoc"
echo ""
echo "Example requests:"
echo "  curl http://localhost:8000/api/events"
echo "  curl http://localhost:8000/api/events?limit=20"
echo "  curl http://localhost:8000/api/events/level/warning"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python3 main.py
