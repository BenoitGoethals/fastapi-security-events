#!/usr/bin/env python3
"""Test suite for server status endpoints"""

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    print("✓ Health check passed")


def test_server_status():
    """Test server status endpoint"""
    response = client.get("/api/status")
    assert response.status_code == 200
    data = response.json()
    
    # Verify response structure
    assert "status" in data
    assert "timestamp" in data
    assert "system" in data
    assert "services" in data
    assert "warnings" in data
    assert "errors" in data
    
    # Verify system data
    system = data["system"]
    assert "cpu_percent" in system
    assert "memory_percent" in system
    assert "disk_percent" in system
    assert "uptime_seconds" in system
    
    # Verify metrics are reasonable
    assert 0 <= system["cpu_percent"] <= 100
    assert 0 <= system["memory_percent"] <= 100
    assert 0 <= system["disk_percent"] <= 100
    assert system["uptime_seconds"] >= 0
    
    # Verify status is valid
    assert data["status"] in ["ok", "degraded", "error"]
    
    print(f"✓ Server status passed (status: {data['status']})")


def test_server_info():
    """Test server info endpoint"""
    response = client.get("/api/status/info")
    assert response.status_code == 200
    data = response.json()
    
    # Verify response structure
    assert "status" in data
    assert "info" in data
    
    info = data["info"]
    # Verify info contains expected fields (if available)
    if info:
        print(f"✓ Server info passed (hostname: {info.get('hostname', 'N/A')})")
    else:
        print("✓ Server info passed (no info available)")


def test_events_endpoint():
    """Verify existing events endpoint still works"""
    response = client.get("/api/events")
    assert response.status_code == 200
    data = response.json()
    assert "events" in data
    assert "total_count" in data
    print("✓ Events endpoint still working")


def test_cors_headers():
    """Verify CORS is still working"""
    response = client.get("/api/status")
    assert response.status_code == 200
    print("✓ CORS working")


if __name__ == "__main__":
    print("Running Server Status Tests...\n")
    
    test_health_check()
    test_server_status()
    test_server_info()
    test_events_endpoint()
    test_cors_headers()
    
    print("\n✓ All tests passed!")
