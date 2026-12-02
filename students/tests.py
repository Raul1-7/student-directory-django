from django.test import TestCase


class StudentsApiTests(TestCase):
    def test_list_returns_json(self):
        response = self.client.get("/api/students/")
        self.assertEqual(response.status_code, 200)
        self.assertIn("items", response.json())

    def test_student_detail_found(self):
        response = self.client.get("/api/students/2/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "Radu Ionescu")

    def test_student_detail_not_found(self):
        response = self.client.get("/api/students/999/")
        self.assertEqual(response.status_code, 404)

    def test_health_endpoint(self):
        response = self.client.get("/api/health/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})

    def test_post_not_allowed_on_student_list(self):
        response = self.client.post("/api/students/", data={"name": "Test", "year": 1})
        self.assertEqual(response.status_code, 405)