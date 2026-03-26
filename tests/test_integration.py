import unittest
import os
import sys
import time
from unittest.mock import patch

# Add the app directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.main import app
from fastapi.testclient import TestClient

class TestIntegration(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_full_user_flow(self):
        """Test the full user registration, login, and profile update flow"""
        # Step 1: Register a new user
        register_data = {
            "username": f"testuser_{int(time.time())}",
            "email": f"test_{int(time.time())}@example.com",
            "password": "StrongP@ssw0rd123!"
        }

        with patch('app.services.user_service.create_user', return_value={"id": 1, **register_data}):
            register_response = self.client.post("/api/register", json=register_data)
            self.assertEqual(register_response.status_code, 200)
            user_id = register_response.json().get("id")

        # Step 2: Login with the new user
        login_data = {
            "username": register_data["username"],
            "password": register_data["password"]
        }

        with patch('app.services.auth_service.authenticate_user', return_value={"access_token": "test_token"}):
            login_response = self.client.post("/api/login", data=login_data)
            self.assertEqual(login_response.status_code, 200)
            token = login_response.json().get("access_token")
            self.assertIsNotNone(token)

        # Step 3: Access protected endpoint with the token
        with patch('app.auth.verify_token', return_value=True):
            profile_response = self.client.get(
                "/api/profile",
                headers={"Authorization": f"Bearer {token}"}
            )
            self.assertEqual(profile_response.status_code, 200)

        # Step 4: Update user profile
        update_data = {"name": "Updated Name"}

        with patch('app.services.user_service.update_user', return_value={"id": user_id, **update_data}):
            with patch('app.auth.verify_token', return_value=True):
                update_response = self.client.put(
                    "/api/profile",
                    json=update_data,
                    headers={"Authorization": f"Bearer {token}"}
                )
                self.assertEqual(update_response.status_code, 200)
                self.assertEqual(update_response.json().get("name"), "Updated Name")

    def test_database_integration(self):
        """Test integration with the database layer"""
        # Mock DB connection and test data retrieval
        mock_db_data = [{"id": 1, "name": "Test Item"}]

        with patch('app.database.execute_query', return_value=mock_db_data):
            response = self.client.get("/api/items")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), mock_db_data)

    def test_external_api_integration(self):
        """Test integration with external APIs"""
        # Mock external API call
        mock_external_data = {"external_id": "ext123", "status": "success"}

        with patch('app.services.external_service.call_api', return_value=mock_external_data):
            response = self.client.get("/api/external/status")
            self.assertEqual(response.status_code, 200)
            self.assertEqual(response.json(), mock_external_data)

if __name__ == "__main__":
    unittest.main()
