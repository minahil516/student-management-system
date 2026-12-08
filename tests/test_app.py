
import os
import sys
import pytest
import uuid

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BACKEND_DIR = os.path.join(PROJECT_DIR, "backend")

sys.path.insert(0, BACKEND_DIR)

os.environ["STUDENT_DB_PATH"] = os.path.join(
    PROJECT_DIR, "test_students.db"
)

from app import app, init_db


@pytest.fixture
def client():
    app.config["TESTING"] = True
    app.config["SECRET_KEY"] = "test-secret-key"

    init_db()

    with app.test_client() as client:
        yield client


def test_homepage_redirects_to_login(client):
    response = client.get("/")
    assert response.status_code == 302
    assert "/login" in response.location


def test_login_page_loads(client):
    response = client.get("/login")
    assert response.status_code == 200


def test_register_page_loads(client):
    response = client.get("/register")
    assert response.status_code == 200


def test_registration(client):
    unique_id = uuid.uuid4().hex

    response = client.post(
        "/register",
        json={
            "username": f"testuser_{unique_id}",
            "email": f"test_{unique_id}@example.com",
            "password": "test123"
        }
    )

    assert response.status_code == 200
    assert response.json["message"] == "Registration successful"

def test_login_with_wrong_password(client):
    response = client.post(
        "/login",
        json={
            "username": "testuser",
            "password": "wrongpassword"
        }
    )

    assert response.status_code == 401
