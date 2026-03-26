import unittest
from unittest.mock import patch, MagicMock
from app.routes import app

class TestHomeRoute(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_home_route(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Welcome to our E-commerce Store', response.data)

class TestProductRoute(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    @patch('app.models.Product.get_by_id')
    def test_product_detail_route(self, mock_get_by_id):
        mock_product = MagicMock()
        mock_product.name = "Test Product"
        mock_product.price = 29.99
        mock_product.description = "A test product"

        mock_get_by_id.return_value = mock_product

        response = self.app.get('/product/1')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Test Product', response.data)
        self.assertIn(b'29.99', response.data)

class TestCartRoute(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()

    def test_add_to_cart(self):
        with self.app.session_transaction() as session:
            session['cart'] = {}

        response = self.app.post('/cart/add', data={'product_id': '1', 'quantity': '2'})
        self.assertEqual(response.status_code, 302)  # Redirect after adding

        with self.app.session_transaction() as session:
            self.assertIn('1', session['cart'])
            self.assertEqual(session['cart']['1'], 2)
