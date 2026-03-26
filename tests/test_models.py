import unittest
import datetime
from app.models import User, Message

class ModelsTestCase(unittest.TestCase):
    def test_new_user(self):
        """Test User model creation and attributes"""
        user = User(username="testuser", email="test@example.com")
        user.set_password("password123")

        self.assertEqual(user.username, "testuser")
        self.assertEqual(user.email, "test@example.com")
        self.assertTrue(user.check_password("password123"))
        self.assertFalse(user.check_password("wrongpassword"))

    def test_user_representation(self):
        """Test User string representation"""
        user = User(username="testuser", email="test@example.com")
        self.assertEqual(str(user), "User: testuser")

    def test_new_message(self):
        """Test Message model creation and attributes"""
        now = datetime.datetime.now()
        message = Message(
            name="Test Sender",
            email="sender@example.com",
            content="Test message content",
            timestamp=now
        )

        self.assertEqual(message.name, "Test Sender")
        self.assertEqual(message.email, "sender@example.com")
        self.assertEqual(message.content, "Test message content")
        self.assertEqual(message.timestamp, now)

    def test_message_representation(self):
        """Test Message string representation"""
        message = Message(
            name="Test Sender",
            email="sender@example.com",
            content="Test message content"
        )
        self.assertEqual(str(message), "Message from: Test Sender <sender@example.com>")

if __name__ == '__main__':
    unittest.main()
