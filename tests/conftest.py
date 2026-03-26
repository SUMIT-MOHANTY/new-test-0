import pytest
import os
import tempfile
from app import create_app, db
from app.models import User, Product, Category, Order
from flask_login import login_user

@pytest.fixture
def app():
    """Create and configure a Flask app for testing."""
    db_fd, db_path = tempfile.mkstemp()

    app = create_app({
        'TESTING': True,
        'SQLALCHEMY_DATABASE_URI': f'sqlite:///{db_path}',
        'WTF_CSRF_ENABLED': False,
    })

    # Create the database and load test data
    with app.app_context():
        db.create_all()
        load_test_data()

    yield app

    # Cleanup
    os.close(db_fd)
    os.unlink(db_path)

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test CLI runner for the app."""
    return app.test_cli_runner()

@pytest.fixture
def auth_client(client):
    """A test client with authenticated user."""
    with client.session_transaction() as session:
        session['user_id'] = 1  # ID of the test user created in load_test_data()
    return client

def load_test_data():
    """Load test data into the database."""
    # Create test categories
    category1 = Category(name="Electronics", description="Electronic items")
    category2 = Category(name="Clothing", description="Clothing items")
    db.session.add_all([category1, category2])
    db.session.commit()

    # Create test products
    product1 = Product(name="Laptop", price=999.99, description="A test laptop",
                      category_id=category1.id, stock=10)
    product2 = Product(name="T-shirt", price=19.99, description="A test t-shirt",
                      category_id=category2.id, stock=50)
    db.session.add_all([product1, product2])

    # Create test user
    user = User(username="testuser", email="test@example.com")
    user.set_password("password")
    db.session.add(user)

    db.session.commit()
