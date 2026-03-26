import unittest
import json
from app import create_app, db
from app.models import User, Product, Order

class TestAPIIntegration(unittest.TestCase):
    def setUp(self):
        self.app = create_app({
            'SQLALCHEMY_DATABASE_URI': 'sqlite:///:memory:',
            'TESTING': True,
            'WTF_CSRF_ENABLED': False
        })
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()
            # Add test data
            self.setup_test_data()

    def tearDown(self):
        with self.app.app_context():
            db.drop_all()

    def setup_test_data(self):
        with self.app.app_context():
            # Create products
            product1 = Product(name="Test Product 1", price=29.99, description="First test product")
            product2 = Product(name="Test Product 2", price=49.99, description="Second test product")
            db.session.add_all([product1, product2])

            # Create user
            user = User(username="testuser", email="test@example.com", password_hash="hashedpw")
            db.session.add(user)
            db.session.commit()

    def test_product_list_api(self):
        response = self.client.get('/api/products')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(len(data['products']), 2)
        self.assertEqual(data['products'][0]['name'], "Test Product 1")
        self.assertEqual(data['products'][1]['name'], "Test Product 2")

    def test_product_detail_api(self):
        with self.app.app_context():
            product_id = Product.query.filter_by(name="Test Product 1").first().id

        response = self.client.get(f'/api/products/{product_id}')
        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertEqual(data['name'], "Test Product 1")
        self.assertEqual(data['price'], 29.99)

    def test_user_login_api(self):
        # Test with correct credentials
        response = self.client.post('/api/login',
                                    data=json.dumps({'username': 'testuser', 'password': 'password'}),
                                    content_type='application/json')
        self.assertEqual(response.status_code, 200)

        # Test with incorrect credentials
        response = self.client.post('/api/login',
                                    data=json.dumps({'username': 'testuser', 'password': 'wrongpassword'}),
                                    content_type='application/json')
        self.assertEqual(response.status_code, 401)

    def test_order_creation_api(self):
        # Login first
        self.client.post('/api/login',
                        data=json.dumps({'username': 'testuser', 'password': 'password'}),
                        content_type='application/json')

        # Get product id
        with self.app.app_context():
            product_id = Product.query.filter_by(name="Test Product 1").first().id

        # Create an order
        order_data = {
            'products': [{'id': product_id, 'quantity': 2}]
        }

        response = self.client.post('/api/orders',
                                  data=json.dumps(order_data),
                                  content_type='application/json')

        self.assertEqual(response.status_code, 201)
        data = json.loads(response.data)
        self.assertIn('order_id', data)
