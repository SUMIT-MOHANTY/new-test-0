import unittest
from app import app

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_route(self):
        """Test the home route returns HTTP 200"""
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)

    def test_about_route(self):
        """Test the about route returns HTTP 200"""
        response = self.app.get('/about')
        self.assertEqual(response.status_code, 200)

    def test_contact_route(self):
        """Test the contact route returns HTTP 200"""
        response = self.app.get('/contact')
        self.assertEqual(response.status_code, 200)

if __name__ == '__main__':
    unittest.main()
