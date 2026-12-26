from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Project, Task


class TaskFlowAPITests(APITestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username="alice", password="password123")
        self.user2 = User.objects.create_user(username="bob", password="password123")
        self.project1 = Project.objects.create(name="Work", owner=self.user1)
        self.task1 = Task.objects.create(title="Ship API", project=self.project1, owner=self.user1)

    def test_unauthenticated_blocked(self):
        res = self.client.get("/api/tasks/")
        self.assertEqual(res.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_user_cannot_access_others_task(self):
        self.client.force_authenticate(user=self.user2)
        res = self.client.get(f"/api/tasks/{self.task1.id}/")
        self.assertEqual(res.status_code, status.HTTP_404_NOT_FOUND)

    def test_crud_and_pagination(self):
        self.client.force_authenticate(user=self.user1)
        res = self.client.post("/api/tasks/", {
            "title": "Write tests",
            "project": self.project1.id,
            "priority": "HIGH",
        })
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        list_res = self.client.get("/api/tasks/")
        self.assertIn("results", list_res.data)
        self.assertEqual(list_res.data["count"], 2)