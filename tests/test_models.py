import unittest
from datetime import datetime, timedelta
from app import create_app, db
from app.models import User, Task

class TestModels(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_user_model(self):
        """Test the User model functionality"""
        # Create a user
        u = User(username='test', email='test@example.com')
        u.set_password('password')
        db.session.add(u)
        db.session.commit()

        # Test password hashing and verification
        self.assertFalse(u.verify_password('wrong_password'))
        self.assertTrue(u.verify_password('password'))

        # Test uniqueness constraints
        u2 = User(username='test2', email='test@example.com')
        u2.set_password('password')
        db.session.add(u2)
        with self.assertRaises(Exception):
            db.session.commit()
        db.session.rollback()

    def test_task_model(self):
        """Test the Task model functionality"""
        # Create a user first
        u = User(username='test', email='test@example.com')
        u.set_password('password')
        db.session.add(u)
        db.session.commit()

        # Create a task
        now = datetime.utcnow()
        due_date = now + timedelta(days=7)
        t = Task(title='Test Task',
                description='This is a test task',
                created_date=now,
                due_date=due_date,
                priority='high',
                status='pending',
                user_id=u.id)
        db.session.add(t)
        db.session.commit()

        # Test task retrieval
        task_from_db = Task.query.filter_by(title='Test Task').first()
        self.assertEqual(task_from_db.title, 'Test Task')
        self.assertEqual(task_from_db.description, 'This is a test task')
        self.assertEqual(task_from_db.user_id, u.id)

        # Test user-task relationship
        self.assertEqual(len(u.tasks.all()), 1)
        self.assertEqual(u.tasks.first().title, 'Test Task')

if __name__ == '__main__':
    unittest.main()
