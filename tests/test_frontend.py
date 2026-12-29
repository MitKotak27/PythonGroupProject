import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_homepage_loads():
    r = client.get("/")
    assert r.status_code == 200
    assert "Grievance Auto-Router" in r.text
    assert "Route complaints" in r.text


def test_route_endpoint_still_works():
    r = client.post("/complaints", json={"text": "No electricity in our street since morning"})
    assert r.status_code == 200
    assert r.json()["count"] >= 1
