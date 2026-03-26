import unittest
import os
import tempfile
from app import create_app, db
from app.models import User, Product, Order

class TestDatabaseIntegration(unittest.TestCase):
    def setUp(self):
        self.db_fd, self.db_path = tempfile.mkstemp()
        self.app = create_app({'SQLALCHEMY_DATABASE_URI': f'sqlite:///{self.db_path}',
                              'TESTING': True})
        self.client = self.app.test_client()
        with self.app.app_context():
            db.create_all()

    def tearDown(self):
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def test_user_crud(self):
        with self.app.app_context():
            # Create
            user = User(username='testuser', email='test@example.com', password_hash='hash')
            db.session.add(user)
            db.session.commit()

            # Read
            saved_user = User.query.filter_by(username='testuser').first()
            self.assertIsNotNone(saved_user)
            self.assertEqual(saved_user.email, 'test@example.com')

            # Update
            saved_user.email = 'updated@example.com'
            db.session.commit()
            updated_user = User.query.get(saved_user.id)
            self.assertEqual(updated_user.email, 'updated@example.com')

            # Delete
            db.session.delete(saved_user)
            db.session.commit()
            deleted_user = User.query.get(saved_user.id)
            self.assertIsNone(deleted_user)

    def test_relationships(self):
        with self.app.app_context():
            # Create user and products
            user = User(username='customer', email='customer@example.com')
            product1 = Product(name='Product 1', price=10.00)
            product2 = Product(name='Product 2', price=20.00)

            db.session.add_all([user, product1, product2])
            db.session.commit()

            # Create order
            order = Order(user_id=user.id)
            order.products.append(product1)
            order.products.append(product2)
            db.session.add(order)
            db.session.commit()

            # Test relationships
            saved_order = Order.query.get(order.id)
            self.assertEqual(len(saved_order.products), 2)
            self.assertEqual(saved_order.user.username, 'customer')

            user_orders = User.query.get(user.id).orders
            self.assertEqual(len(user_orders), 1)
            self.assertEqual(user_orders[0].id, order.id)
