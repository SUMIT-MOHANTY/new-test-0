"""
Pytest configuration file for test fixtures
"""
import pytest
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.main import app as flask_app

@pytest.fixture
def app():
    """Create application for the tests"""
    # Set test config here if needed
    flask_app.config.update({
        "TESTING": True,
        "DEBUG": True,
    })

    # Return app to the tests
    return flask_app

@pytest.fixture
def client(app):
    """Create a test client for the app"""
    return app.test_client()

@pytest.fixture
def runner(app):
    """Create a test CLI runner for the app"""
    return app.test_cli_runner()
