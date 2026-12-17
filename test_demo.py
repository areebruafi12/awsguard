import unittest

from fastapi.testclient import TestClient
from demo import app


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.client = TestClient(app)

    def test_no_aws_connection(self):
        response = self.client.get("/status")
        self.assertEqual(response.status_code, 200)
        self.assertFalse(response.json()["aws_connected"])

    def test_samples_are_labeled(self):
        response = self.client.get("/events")
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["synthetic"])
        self.assertTrue(all(0 <= e["risk"] <= 100 for e in response.json()["events"]))

    def test_summary_agrees_with_fixture(self):
        response = self.client.get("/threat-summary")
        self.assertEqual(response.status_code, 200)
        summary = response.json()
        events = self.client.get("/events").json()["events"]
        self.assertEqual(summary["total_events"], len(events))
        self.assertEqual(sum(s["count"] for s in summary["top_tactics"]), len(events))

    def test_no_credentials_endpoint(self):
        self.assertEqual(self.client.post("/connect", json={}).status_code, 404)
