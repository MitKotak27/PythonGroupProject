import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from departments import contact_for, count_placeholders
from app import app

client = TestClient(app)


def test_department_has_contact_people():
    c = contact_for("Water")
    assert c["name"] == "Water Supply Department"
    assert len(c["contacts"]) >= 1
    assert "email" in c["contacts"][0]


def test_review_falls_back_to_general_cell():
    c = contact_for("Needs Review")
    assert "General" in c["name"]


def test_unknown_department_falls_back():
    c = contact_for("Unknown Dept")
    assert c["contacts"]


def test_route_response_includes_contacts():
    r = client.post("/complaints", json={"text": "No water supply in our area"})
    first = r.json()["results"][0]
    assert first["contact"]["contacts"]


def test_departments_endpoint():
    r = client.get("/departments")
    assert r.status_code == 200
    assert "Roads" in r.json()


def test_placeholder_counter_runs():
    assert isinstance(count_placeholders(), int)
