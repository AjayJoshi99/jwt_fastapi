import sys
import os
from datetime import datetime
from fastapi.testclient import TestClient
from unittest.mock import patch

from app.main import app

client = TestClient(app)


def test_register_user():

    fake_response = {"message": "User registered"}

    with patch("app.services.auth_service.AuthService.register_user") as mock:
        mock.return_value = fake_response

        response = client.post(
            "/auth/register",
            json={
                "name": "ajay",
                "email": "test@gmail.com",
                "password": "123456",
                "confirm_password": "123456"
            }
        )

        assert response.status_code == 200
        assert response.json() == fake_response


def test_register_admin():

    fake_response = {"message": "Admin registered"}

    with patch("app.services.auth_service.AuthService.register_admin") as mock:
        mock.return_value = fake_response

        response = client.post(
            "/admin/register",
            json={
                "name": "admin",
                "email": "admin@gmail.com",
                "password": "123456",
                "confirm_password": "123456"
            }
        )

        assert response.status_code == 200
        assert response.json() == fake_response


def test_login_user():

    fake_response = {
        "access_token": "token123",
        "refresh_token": "refresh123"
    }

    with patch("app.services.auth_service.AuthService.login_user") as mock:
        mock.return_value = fake_response

        response = client.post(
            "/auth/login",
            data={
                "username": "test@gmail.com",
                "password": "123456"
            }
        )

        assert response.status_code == 200
        assert response.json() == fake_response


def test_refresh_token():

    fake_response = {
        "access_token": "newtoken",
        "refresh_token": "newrefresh"
    }

    with patch("app.services.auth_service.AuthService.refresh_token_service") as mock:
        mock.return_value = fake_response

        response = client.post(
            "/auth/refresh",
            json={"token": "abc"}
        )

        assert response.status_code == 200
        assert response.json() == fake_response


def test_create_task():

    fake_response = {
        "task_id": 1,
        "title": "Task1",
        "description": "Demo",
        "status": "completed",
        "created_at": datetime.now().isoformat(),
        "user_id": 1
    }

    with patch("app.services.task_services.TaskServices.create_task_service") as mock:
        mock.return_value = fake_response

        response = client.post(
            "/task",
            json={
                "title": "Task1",
                "description": "Demo",
                "status": "completed"
            },
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert response.json()["title"] == "Task1"


def test_get_tasks():

    fake_response = {
        "Tasks": [
            {
                "Task_id": 1,
                "Title": "Task1",
                "Description": "Demo",
                "created_at": datetime.now().isoformat(),
                "user_id": 1
            }
        ]
    }

    with patch("app.services.task_services.TaskServices.get_tasks_user") as mock:
        mock.return_value = fake_response

        response = client.get(
            "/task",
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert "Tasks" in response.json()


def test_update_task():

    fake_response = {
        "task_id": 1,
        "title": "Updated",
        "description": "Demo",
        "status": "completed",
        "created_at": datetime.now().isoformat(),
        "user_id": 1
    }

    with patch("app.services.task_services.TaskServices.update_user_task") as mock:
        mock.return_value = fake_response

        response = client.put(
            "/task/1",
            json={
                "title": "Updated",
                "description": "Demo",
                "status": "completed"
            },
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert response.json()["title"] == "Updated"


def test_get_task_by_id():

    fake_response = {
        "task_id": 1,
        "title": "Task1",
        "description": "Demo",
        "status": "completed",
        "created_at": datetime.now().isoformat(),
        "user_id": 1
    }

    with patch("app.services.task_services.TaskServices.get_task_by_id_service") as mock:
        mock.return_value = fake_response

        response = client.get(
            "/task/1",
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert response.json()["task_id"] == 1


def test_delete_task():

    fake_response = {"message": "Task deleted"}

    with patch("app.services.task_services.TaskServices.delete_task_service") as mock:
        mock.return_value = fake_response

        response = client.delete(
            "/tasks/1",
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert response.json()["message"] == "Task deleted"


def test_get_current_user():

    fake_response = {
        "Name": "Ajay",
        "Email": "test@gmail.com"
    }

    with patch("app.services.user_service.UserServices.curr_user") as mock:
        mock.return_value = fake_response

        response = client.get(
            "/me",
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert response.json()["Name"] == "Ajay"


def test_get_all_users():

    fake_response = {
        "Users": ["test@gmail.com", "admin@gmail.com"]
    }

    with patch("app.services.user_service.UserServices.get_all_user_service") as mock:
        mock.return_value = fake_response

        response = client.get(
            "/users",
            headers={"Authorization": "Bearer token"}
        )

        assert response.status_code == 200
        assert len(response.json()["Users"]) == 2