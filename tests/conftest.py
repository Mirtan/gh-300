import pytest
from fastapi.testclient import TestClient

from src import app as app_module


@pytest.fixture
def activities_data(monkeypatch):
    activities = {
        "Chess Club": {
            "description": "Learn chess strategies",
            "schedule": "Fridays, 3:30 PM - 5:00 PM",
            "max_participants": 12,
            "participants": ["existing@example.com"],
        }
    }
    monkeypatch.setattr(app_module, "activities", activities)
    return activities


@pytest.fixture
def client(activities_data):
    return TestClient(app_module.app)
