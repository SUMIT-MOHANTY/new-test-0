import os
import sys
import pytest
from unittest.mock import patch

# Add the app directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from fastapi.testclient import TestClient

@pytest.fixture
def client():
    """Create a test client for the FastAPI app"""
    return TestClient(app)

@pytest.fixture
def mock_db():
    """Mock database connection for testing"""
    with patch('app.database.get_connection') as mock:
        yield mock

@pytest.fixture
def auth_token():
    """Create a mock authentication token for testing"""
    return "mock_test_token"

@pytest.fixture
def authenticated_client(client, auth_token):
    """Create an authenticated test client"""
    def _request(*args, **kwargs):
        headers = kwargs.pop("headers", {})
        headers.update({"Authorization": f"Bearer {auth_token}"})
        kwargs["headers"] = headers
        return client.request(*args, **kwargs)

    # Create a new client that includes the auth headers
    authenticated = TestClient(app)
    authenticated.request = _request
    return authenticated

@pytest.fixture
def test_user():
    """Create test user data for testing"""
    return {
        "id": 1,
        "username": "testuser",
        "email": "test@example.com"
    }

@pytest.fixture
def mock_env_vars():
    """Mock environment variables for testing"""
    original_env = os.environ.copy()

    # Set test environment variables
    os.environ["DATABASE_URL"] = "postgresql://test:test@localhost/testdb"
    os.environ["SECRET_KEY"] = "test_secret_key"
    os.environ["API_KEY"] = "test_api_key"
    os.environ["REDIS_URL"] = "redis://localhost:6379/0"

    yield

    # Restore original environment
    os.environ.clear()
    os.environ.update(original_env)
