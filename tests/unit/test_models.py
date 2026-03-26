import unittest
from app.models import User, Product, Order

class TestUserModel(unittest.TestCase):
    def test_user_creation(self):
        user = User(username="testuser", email="test@example.com")
        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")

    def test_user_validation(self):
        user = User(username="", email="invalid")
        self.assertFalse(user.is_valid())

        user = User(username="validuser", email="valid@example.com")
        self.assertTrue(user.is_valid())

class TestProductModel(unittest.TestCase):
    def test_product_creation(self):
        product = Product(name="Test Product", price=29.99, description="A test product")
        self.assertEqual(product.name, "Test Product")
        self.assertEqual(product.price, 29.99)

    def test_product_discount(self):
        product = Product(name="Test Product", price=100.00)
        discounted = product.apply_discount(0.2)
        self.assertEqual(discounted, 80.00)

class TestOrderModel(unittest.TestCase):
    def test_order_total(self):
        product1 = Product(name="Product 1", price=10.00)
        product2 = Product(name="Product 2", price=20.00)
        order = Order(products=[product1, product2])
        self.assertEqual(order.get_total(), 30.00)
