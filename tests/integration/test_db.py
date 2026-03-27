import pytest
from database import init_db, db_session, engine
from app.models import User
from sqlalchemy import inspect

@pytest.fixture(scope="function")
def setup_database():
    """Set up a test database."""
    # Create tables
    init_db()

    # Yield for the test
    yield

    # Clean up after test
    inspector = inspect(engine)
    if inspector.has_table("users"):
        User.__table__.drop(engine)
    db_session.remove()

def test_create_user(setup_database):
    """Test creating a user in the database."""
    # Create a test user
    user = User(username="testuser", email="test@example.com")
    db_session.add(user)
    db_session.commit()

    # Query the user
    retrieved_user = User.query.filter_by(username="testuser").first()

    # Assertions
    assert retrieved_user is not None
    assert retrieved_user.username == "testuser"
    assert retrieved_user.email == "test@example.com"

def test_user_to_dict(setup_database):
    """Test the to_dict method of User model."""
    # Create a test user
    user = User(username="dictuser", email="dict@example.com")
    db_session.add(user)
    db_session.commit()

    # Get the user and convert to dict
    retrieved_user = User.query.filter_by(username="dictuser").first()
    user_dict = retrieved_user.to_dict()

    # Assertions
    assert isinstance(user_dict, dict)
    assert user_dict["username"] == "dictuser"
    assert user_dict["email"] == "dict@example.com"
    assert "id" in user_dict
