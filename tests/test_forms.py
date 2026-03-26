import unittest
from app.forms import ContactForm

class FormsTestCase(unittest.TestCase):
    def test_valid_contact_form(self):
        """Test that valid data passes form validation"""
        form_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': 'This is a test message'
        }
        form = ContactForm(**form_data)
        self.assertTrue(form.validate())

    def test_invalid_email(self):
        """Test that invalid email fails form validation"""
        form_data = {
            'name': 'Test User',
            'email': 'not_an_email',
            'message': 'This is a test message'
        }
        form = ContactForm(**form_data)
        self.assertFalse(form.validate())

    def test_empty_name(self):
        """Test that empty name fails form validation"""
        form_data = {
            'name': '',
            'email': 'test@example.com',
            'message': 'This is a test message'
        }
        form = ContactForm(**form_data)
        self.assertFalse(form.validate())

    def test_empty_message(self):
        """Test that empty message fails form validation"""
        form_data = {
            'name': 'Test User',
            'email': 'test@example.com',
            'message': ''
        }
        form = ContactForm(**form_data)
        self.assertFalse(form.validate())

if __name__ == '__main__':
    unittest.main()
