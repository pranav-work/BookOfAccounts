# Author : Panni
import pytest
from django.test import TestCase
from django.urls import reverse


@pytest.mark.api
class TestHealthCheck(TestCase):
    def setUp(self):
        self.url = reverse("health-check")

    def tearDown(self):
        pass

    def test_health_check(self):
        response = self.client.get(self.url)
        assert response.status_code == 200
