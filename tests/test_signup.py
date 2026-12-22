from copy import deepcopy

import pytest
from fastapi.testclient import TestClient

import src.app as app_module
from src.app import app


client = TestClient(app)


@pytest.fixture(autouse=True)
def restore_activities():
    original_activities = deepcopy(app_module.activities)

    yield

    app_module.activities.clear()
    app_module.activities.update(original_activities)


def test_signup_new_student():
    # Arrange
    activity_name = "Chess Club"
    email = "new.student@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {email} for {activity_name}"
    }
    assert app_module.activities[activity_name]["participants"].count(email) == 1


def test_signup_duplicate_student():
    # Arrange
    activity_name = "Chess Club"
    email = app_module.activities[activity_name]["participants"][0]
    participants_before = list(app_module.activities[activity_name]["participants"])

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Student is already signed up"}
    assert app_module.activities[activity_name]["participants"] == participants_before


def test_signup_full_activity():
    # Arrange
    activity_name = "Chess Club"
    activity = app_module.activities[activity_name]
    activity["max_participants"] = 2
    activity["participants"] = [
        "student.one@mergington.edu",
        "student.two@mergington.edu",
    ]
    participants_before = list(activity["participants"])

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": "student.three@mergington.edu"},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Activity is full"}
    assert activity["participants"] == participants_before


def test_signup_accepts_last_available_spot():
    # Arrange
    activity_name = "Chess Club"
    activity = app_module.activities[activity_name]
    activity["max_participants"] = 3
    activity["participants"] = [
        "student.one@mergington.edu",
        "student.two@mergington.edu",
    ]
    email = "student.three@mergington.edu"

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": email},
    )

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": f"Signed up {email} for {activity_name}"
    }
    assert len(activity["participants"]) == activity["max_participants"]
    assert activity["participants"].count(email) == 1


def test_signup_unknown_activity():
    # Arrange
    activity_name = "Unknown Activity"
    activities_before = deepcopy(app_module.activities)

    # Act
    response = client.post(
        f"/activities/{activity_name}/signup",
        params={"email": "student@mergington.edu"},
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert app_module.activities == activities_before
