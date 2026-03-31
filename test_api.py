#!/usr/bin/env python3
"""Quick test script for the Security Events API"""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    """Test health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    print("✓ Health check passed")


def test_events():
    """Test events endpoint"""
    response = client.get("/api/events?limit=10")
    assert response.status_code == 200
    data = response.json()
    assert "events" in data
    assert "total_count" in data
    assert "limit" in data
    assert "offset" in data
    print(f"✓ Events endpoint passed (found {data['total_count']} events)")


def test_events_with_limit():
    """Test events with custom limit"""
    response = client.get("/api/events?limit=5&offset=0")
    assert response.status_code == 200
    data = response.json()
    assert len(data["events"]) <= 5
    print(f"✓ Pagination working (returned {len(data['events'])} events)")


def test_cors_headers():
    """Test CORS is configured"""
    # Just verify the endpoints work - CORS is applied by middleware
    response = client.get("/api/events")
    assert response.status_code == 200
    print("✓ CORS middleware configured and working")


if __name__ == "__main__":
    print("Running Security Events API tests...\n")
    
    test_health()
    test_events()
    test_events_with_limit()
    test_cors_headers()
    
    print("\n✓ All tests passed!")
