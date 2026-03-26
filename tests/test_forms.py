import unittest
from app import create_app
from app.forms import RegisterForm, LoginForm, TaskForm

class TestForms(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_register_form_validation(self):
        """Test register form validation"""
        # Valid form data
        form = RegisterForm(
            username='testuser',
            email='test@example.com',
            password='password123',
            confirm_password='password123'
        )
        self.assertTrue(form.validate())

        # Invalid: passwords don't match
        form = RegisterForm(
            username='testuser',
            email='test@example.com',
            password='password123',
            confirm_password='different'
        )
        self.assertFalse(form.validate())

        # Invalid: email format
        form = RegisterForm(
            username='testuser',
            email='invalid-email',
            password='password123',
            confirm_password='password123'
        )
        self.assertFalse(form.validate())

    def test_login_form_validation(self):
        """Test login form validation"""
        # Valid form data
        form = LoginForm(
            email='test@example.com',
            password='password123'
        )
        self.assertTrue(form.validate())

        # Invalid: email format
        form = LoginForm(
            email='invalid-email',
            password='password123'
        )
        self.assertFalse(form.validate())

    def test_task_form_validation(self):
        """Test task form validation"""
        # Valid form data
        form = TaskForm(
            title='Test Task',
            description='This is a test task',
            due_date='2023-12-31',
            priority='medium'
        )
        self.assertTrue(form.validate())

        # Invalid: missing title
        form = TaskForm(
            title='',
            description='This is a test task',
            due_date='2023-12-31',
            priority='medium'
        )
        self.assertFalse(form.validate())

if __name__ == '__main__':
    unittest.main()
