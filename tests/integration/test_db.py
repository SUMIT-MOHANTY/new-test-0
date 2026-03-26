import unittest
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from app.models import db

class TestDatabase(unittest.TestCase):
    def test_database_connection(self):
        """Test that database connection can be established"""
        try:
            # This assumes your app has some way to test the DB connection
            # Replace with actual logic from your app
            self.assertTrue(db.is_connected())
        except Exception as e:
            self.fail(f"Database connection failed with error: {str(e)}")

if __name__ == '__main__':
    unittest.main()
