import unittest
import os
import re
import sys
import requests
from unittest.mock import patch, MagicMock

# Add the app directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from fastapi.testclient import TestClient

class TestSecurity(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_csrf_protection(self):
        """Test that CSRF protection is enabled for forms"""
        response = self.client.get("/")
        self.assertIn("csrf_token", response.text)

    def test_xss_protection(self):
        """Test XSS protection by attempting to inject script tags"""
        xss_payload = "<script>alert('XSS')</script>"

        # Test form submission with XSS payload
        with patch('app.routes.render_template') as mock_render:
            response = self.client.post("/contact", data={"name": xss_payload, "email": "test@example.com", "message": "Test"})
            # Check that the script tag is properly escaped when rendered
            self.assertTrue(mock_render.called)
            args, kwargs = mock_render.call_args
            self.assertNotIn(xss_payload, args[1]["name"])

    def test_sql_injection_protection(self):
        """Test SQL injection protection"""
        sql_injection = "'; DROP TABLE users; --"

        # Mock the database connection
        with patch('app.database.execute_query') as mock_db:
            mock_db.return_value = []
            # Test a search endpoint with SQL injection attempt
            response = self.client.get(f"/search?q={sql_injection}")
            self.assertEqual(response.status_code, 200)

            # Verify the raw SQL injection wasn't passed to the database
            args, kwargs = mock_db.call_args
            self.assertNotIn(sql_injection, args[0])

    def test_authentication_required(self):
        """Test that protected routes require authentication"""
        response = self.client.get("/admin")
        # Should redirect to login page or return 401/403
        self.assertIn(response.status_code, [301, 302, 401, 403])

    def test_rate_limiting(self):
        """Test that rate limiting is enforced on critical endpoints"""
        # Make multiple rapid requests to login endpoint
        for _ in range(10):
            response = self.client.post("/login", data={"username": "test", "password": "test"})

        # The last request should be rate limited
        self.assertIn(response.status_code, [429, 403])

    def test_secure_headers(self):
        """Test that secure headers are set"""
        response = self.client.get("/")
        headers = response.headers

        # Check for important security headers
        self.assertIn("X-Content-Type-Options", headers)
        self.assertIn("X-Frame-Options", headers)
        self.assertIn("Content-Security-Policy", headers)

    def test_password_policy(self):
        """Test password policy enforcement"""
        # Test with weak password
        response = self.client.post("/register", json={
            "username": "testuser",
            "password": "123456"
        })
        self.assertEqual(response.status_code, 400)
        self.assertIn("password", response.json().get("detail", "").lower())

        # Test with strong password
        response = self.client.post("/register", json={
            "username": "testuser",
            "password": "StrongP@ssw0rd123!"
        })
        self.assertNotEqual(response.status_code, 400)

if __name__ == "__main__":
    unittest.main()
