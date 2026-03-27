"""
Pytest configuration file for tests.
"""
import os
import sys
import pytest
from pathlib import Path

# Ensure the application root is in the Python path
root_dir = Path(__file__).parent.parent
sys.path.insert(0, str(root_dir))

try:
    from app.main import app as flask_app
except ImportError as e:
    print(f"Error importing app.main: {e}")
    print(f"Current sys.path: {sys.path}")
    raise

@pytest.fixture
def app():
    """
    Flask app test fixture.
    """
    return flask_app

@pytest.fixture
def client(app):
    """
    Flask test client fixture.
    """
    with app.test_client() as test_client:
        with app.app_context():
            yield test_client
