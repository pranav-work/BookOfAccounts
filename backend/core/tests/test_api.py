#!/usr/bin/env python
# Author : Panni
import pytest
from django.urls import reverse
from django.test import TestCase

@pytest.mark.api
class TestHealthCheck(TestCase):
    def setUp(self):
        self.url = reverse('health-check')

    def tearDown(self):
        pass

    def test_health_check(self):
        response = self.client.get(self.url)
        assert response.status_code == 200
