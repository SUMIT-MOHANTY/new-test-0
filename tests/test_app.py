import unittest
import json
from app import app

class FlaskTestCase(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
        self.app.testing = True

    def test_home_status_code(self):
        """Test that the home page loads successfully"""
        result = self.app.get('/')
        self.assertEqual(result.status_code, 200)

    def test_home_data(self):
        """Test that home page contains expected content"""
        result = self.app.get('/')
        self.assertIn(b'Welcome', result.data)

    def test_about_status_code(self):
        """Test that the about page loads successfully"""
        result = self.app.get('/about')
        self.assertEqual(result.status_code, 200)

    def test_contact_form(self):
        """Test that the contact form works properly"""
        result = self.app.post('/contact',
                              data=json.dumps({'name': 'Test User', 'email': 'test@example.com', 'message': 'Test message'}),
                              content_type='application/json')
        self.assertEqual(result.status_code, 200)
        self.assertIn(b'success', result.data)

    def test_invalid_route(self):
        """Test that invalid routes return 404"""
        result = self.app.get('/nonexistent')
        self.assertEqual(result.status_code, 404)

if __name__ == '__main__':
    unittest.main()
