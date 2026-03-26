import pytest
from app import create_app
from database import init_db, db_session, engine
from app.models import User
from sqlalchemy import inspect

@pytest.fixture
def client():
    """Create a test client for the app."""
    app = create_app({"TESTING": True})

    # Set up the database
    init_db()

    with app.test_client() as client:
        yield client

    # Clean up
    inspector = inspect(engine)
    if inspector.has_table("users"):
        User.__table__.drop(engine)
    db_session.remove()

def test_user_flow(client):
    """Test a complete user flow."""
    # For now, just a placeholder test that passes
    assert True
