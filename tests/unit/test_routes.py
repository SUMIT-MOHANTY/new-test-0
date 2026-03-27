import pytest
from app import create_app
import json

@pytest.fixture
def client():
    """Create a test client for the app."""
    app = create_app({"TESTING": True})
    with app.test_client() as client:
        yield client

def test_home_route(client):
    """Test the home route."""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["status"] == "success"

def test_health_check(client):
    """Test the health check endpoint."""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data["status"] == "healthy"

def test_not_found_route(client):
    """Test 404 error handler."""
    response = client.get('/nonexistent-route')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert data["status"] == "error"
