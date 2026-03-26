import unittest
import json
import os
import sys
from unittest.mock import patch

# Add the app directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from fastapi.testclient import TestClient

class TestAPI(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_health_check(self):
        """Test the health check endpoint"""
        response = self.client.get("/api/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_api_authentication(self):
        """Test API authentication"""
        # Test without authentication
        response = self.client.get("/api/protected")
        self.assertEqual(response.status_code, 401)

        # Test with invalid authentication
        response = self.client.get(
            "/api/protected",
            headers={"Authorization": "Bearer invalid_token"}
        )
        self.assertEqual(response.status_code, 401)

        # Test with valid authentication (mocked)
        with patch('app.auth.verify_token', return_value=True):
            response = self.client.get(
                "/api/protected",
                headers={"Authorization": "Bearer valid_token"}
            )
            self.assertEqual(response.status_code, 200)

    def test_input_validation(self):
        """Test input validation on API endpoints"""
        # Test with missing required field
        response = self.client.post("/api/users", json={
            "email": "test@example.com"
            # Missing password field
        })
        self.assertEqual(response.status_code, 422)  # Unprocessable Entity

        # Test with invalid email format
        response = self.client.post("/api/users", json={
            "email": "invalid_email",
            "password": "password123"
        })
        self.assertEqual(response.status_code, 422)

        # Test with valid data
        with patch('app.routes.create_user', return_value={"id": 1}):
            response = self.client.post("/api/users", json={
                "email": "test@example.com",
                "password": "StrongP@ssw0rd123!"
            })
            self.assertEqual(response.status_code, 200)

    def test_error_handling(self):
        """Test proper error handling in API"""
        # Test internal server error handling
        with patch('app.routes.get_user_by_id', side_effect=Exception("Database error")):
            response = self.client.get("/api/users/1")
            self.assertEqual(response.status_code, 500)
            self.assertIn("error", response.json())

    def test_rate_limiting_api(self):
        """Test API rate limiting"""
        # Make multiple requests to test rate limiting
        for _ in range(10):
            response = self.client.get("/api/public")

        # By the 10th request, we should be rate limited
        self.assertIn(response.status_code, [429, 403])

if __name__ == "__main__":
    unittest.main()
