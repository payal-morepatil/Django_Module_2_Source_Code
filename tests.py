from django.test import TestCase
from django.urls import reverse

class EmployeePagesTests(TestCase):
    def test_home(self):
        response = self.client.get(reverse("home"))
        self.assertContains(response, "Rahul")
        self.assertTemplateUsed(response, "employees/home.html")

    def test_detail(self):
        self.assertContains(self.client.get(reverse("employee_details", args=[101])), "Rahul")

    def test_missing_employee(self):
        self.assertEqual(self.client.get(reverse("employee_details", args=[999])).status_code, 404)

    def test_json(self):
        self.assertEqual(self.client.get(reverse("employee_json")).json()["id"], 101)
