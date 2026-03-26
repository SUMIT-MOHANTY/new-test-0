import unittest
from unittest.mock import patch, MagicMock
import json
import sys
from pathlib import Path
from app import create_app
from app.models import Task, User

class TestRoutes(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()

    def tearDown(self):
        self.app_context.pop()

    def test_index_route(self):
        """Test the main index route returns 200"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Task Manager', response.data)

    def test_register_user(self):
        """Test user registration functionality"""
        with patch('app.routes.auth.db.session.add') as mock_add:
            with patch('app.routes.auth.db.session.commit') as mock_commit:
                response = self.client.post('/auth/register', data={
                    'username': 'testuser',
                    'email': 'test@example.com',
                    'password': 'password123',
                    'confirm_password': 'password123'
                }, follow_redirects=True)

                self.assertEqual(response.status_code, 200)
                mock_add.assert_called_once()
                mock_commit.assert_called_once()

    def test_login_user(self):
        """Test user login functionality"""
        # Create a mock user
        mock_user = MagicMock(spec=User)
        mock_user.id = 1
        mock_user.username = 'testuser'
        mock_user.verify_password.return_value = True

        with patch('app.routes.auth.User.query') as mock_query:
            mock_query.filter_by.return_value.first.return_value = mock_user

            with patch('app.routes.auth.login_user') as mock_login:
                response = self.client.post('/auth/login', data={
                    'email': 'test@example.com',
                    'password': 'password123'
                }, follow_redirects=True)

                self.assertEqual(response.status_code, 200)
                mock_login.assert_called_once_with(mock_user, remember=False)

    def test_task_creation(self):
        """Test task creation functionality"""
        with patch('app.routes.tasks.current_user') as mock_current_user:
            mock_current_user.id = 1

            with patch('app.routes.tasks.db.session.add') as mock_add:
                with patch('app.routes.tasks.db.session.commit') as mock_commit:
                    response = self.client.post('/tasks/create', data={
                        'title': 'Test Task',
                        'description': 'This is a test task',
                        'due_date': '2023-12-31',
                        'priority': 'medium'
                    }, follow_redirects=True)

                    self.assertEqual(response.status_code, 200)
                    mock_add.assert_called_once()
                    mock_commit.assert_called_once()

    def test_task_update(self):
        """Test task update functionality"""
        mock_task = MagicMock(spec=Task)
        mock_task.id = 1
        mock_task.title = 'Original Title'
        mock_task.user_id = 1

        with patch('app.routes.tasks.Task.query') as mock_query:
            mock_query.get_or_404.return_value = mock_task

            with patch('app.routes.tasks.current_user') as mock_current_user:
                mock_current_user.id = 1

                with patch('app.routes.tasks.db.session.commit') as mock_commit:
                    response = self.client.post('/tasks/update/1', data={
                        'title': 'Updated Task',
                        'description': 'This is an updated task',
                        'due_date': '2023-12-31',
                        'priority': 'high'
                    }, follow_redirects=True)

                    self.assertEqual(response.status_code, 200)
                    self.assertEqual(mock_task.title, 'Updated Task')
                    mock_commit.assert_called_once()

if __name__ == '__main__':
    unittest.main()
