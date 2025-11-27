from django.test import TestCase
from django.urls import reverse
from .models import Todo

class TodoTests(TestCase):
    def test_home_page_loads(self):
        response = self.client.get(reverse("todo_list"))
        self.assertEqual(response.status_code, 200)

    def test_create_todo(self):
        response = self.client.post(reverse("todo_create"), {
            "title": "Test TODO",
            "description": "Testing",
            "due_date": "2025-01-01",
        })
        self.assertEqual(response.status_code, 302)  # redirect
        self.assertEqual(Todo.objects.count(), 1)
        self.assertEqual(Todo.objects.first().title, "Test TODO")

    def test_toggle_complete(self):
        todo = Todo.objects.create(title="Toggle me")
        self.assertFalse(todo.is_completed)
        response = self.client.post(reverse("todo_toggle_complete", args=[todo.pk]))
        self.assertEqual(response.status_code, 302)
        todo.refresh_from_db()
        self.assertTrue(todo.is_completed)
