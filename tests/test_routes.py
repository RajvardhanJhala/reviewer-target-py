import unittest
from app import create_app
from models import db

class TaskApiTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.client = self.app.test_client()
        self.app_context = self.app.app_context()
        self.app_context.push()
        db.create_all()

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        self.app_context.pop()

    def test_get_tasks_empty(self):
        response = self.client.get('/api/tasks')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, [])

    def test_create_task(self):
        response = self.client.post('/api/tasks', json={'title': 'Test Task'})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json['title'], 'Test Task')

if __name__ == '__main__':
    unittest.main()
