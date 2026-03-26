"""
Test cases for calculator API routes
"""
import pytest
import json
from __init__ import create_app, db

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
    })

    # Create tables in the test database
    with app.app_context():
        db.create_all()

    yield app

    # Clean up
    with app.app_context():
        db.drop_all()

@pytest.fixture
def client(app):
    """Create client for testing"""
    return app.test_client()

def test_index_route(client):
    """Test the index route"""
    response = client.get('/')
    assert response.status_code == 200

def test_calculator_route(client):
    """Test the calculator route"""
    response = client.get('/calculator')
    assert response.status_code == 200

def test_history_route(client):
    """Test the history route"""
    response = client.get('/history')
    assert response.status_code == 200

def test_calculate_endpoint(client):
    """Test the calculate API endpoint"""
    # Test basic addition
    response = client.post(
        '/api/calculate',
        json={'expression': '2+2'},
        content_type='application/json'
    )
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['result'] == 4

    # Test more complex expression
    response = client.post(
        '/api/calculate',
        json={'expression': 'sin(0)'},
        content_type='application/json'
    )
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['result'] == 0

    # Test error handling
    response = client.post(
        '/api/calculate',
        json={'expression': 'invalid/'},
        content_type='application/json'
    )
    assert response.status_code == 500

def test_history_api(client):
    """Test the history API endpoints"""
    # First add a calculation
    client.post(
        '/api/calculate',
        json={'expression': '5*5'},
        content_type='application/json'
    )

    # Get history
    response = client.get('/api/history')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert len(data['history']) >= 1

    # Clear history
    response = client.post('/api/history/clear')
    assert response.status_code == 200

    # Check if history is empty
    response = client.get('/api/history')
    data = json.loads(response.data)
    assert len(data['history']) == 0
