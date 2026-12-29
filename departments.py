import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PATH = os.path.join(BASE_DIR, "departments.json")
FALLBACK = {
    "name": "General Grievance Cell",
    "description": "",
    "contacts": [],
}


def load_departments(path=DEFAULT_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def contact_for(department, path=DEFAULT_PATH):
    data = load_departments(path)
    info = data.get(department) or data.get("Needs Review") or FALLBACK
    return {"department": department, **info}


def count_placeholders(value=None):
    """Counts fields still set to 'ADD ...' so you know what is left to fill in."""
    if value is None:
        value = load_departments()
    if isinstance(value, str):
        return 1 if value.startswith("ADD ") else 0
    if isinstance(value, dict):
        return sum(count_placeholders(v) for v in value.values())
    if isinstance(value, list):
        return sum(count_placeholders(v) for v in value)
    return 0
