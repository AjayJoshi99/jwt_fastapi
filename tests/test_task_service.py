from unittest.mock import Mock, patch
from app.services.task_services import TaskServices
from app.schemas.task import CreateTaskRequest
from app.schemas.token import Token


@patch("app.services.task_services.get_current_user")
@patch("app.services.task_services.is_expired")
def test_create_task(mock_expired, mock_user, mock_db):

    service = TaskServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 99999999}
    mock_expired.return_value = False

    task = CreateTaskRequest(
        title="Task1",
        description="Testing",
        status="completed"
    )

    service.repo.create_task_repo = Mock(return_value={"task_id": 1})

    result = service.create_task_service(Token(token="abc"), task)

    assert result["task_id"] == 1


@patch("app.services.task_services.get_current_user")
@patch("app.services.task_services.is_expired")
def test_get_tasks(mock_expired, mock_user, mock_db):

    service = TaskServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 99999999}
    mock_expired.return_value = False

    service.repo.get_task_by_user = Mock(return_value=[{"task_id": 1}])

    result = service.get_tasks_user(Token(token="abc"))

    assert len(result) == 1


@patch("app.services.task_services.get_current_user")
@patch("app.services.task_services.is_expired")
def test_update_task(mock_expired, mock_user, mock_db):

    service = TaskServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 99999999}
    mock_expired.return_value = False

    service.repo.update_task_repo = Mock(return_value={"task_id": 1})

    result = service.update_user_task(Token(token="abc"), 1, {})

    assert result["task_id"] == 1


@patch("app.services.task_services.get_current_user")
@patch("app.services.task_services.is_expired")
def test_get_task_by_id(mock_expired, mock_user, mock_db):

    service = TaskServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 99999999}
    mock_expired.return_value = False

    service.repo.get_task_by_id_repo = Mock(return_value={"task_id": 1})

    result = service.get_task_by_id_service(Token(token="abc"), 1)

    assert result["task_id"] == 1


@patch("app.services.task_services.get_current_user")
@patch("app.services.task_services.is_expired")
def test_delete_task(mock_expired, mock_user, mock_db):

    service = TaskServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 99999999}
    mock_expired.return_value = False

    service.repo.detete_task_by_id_repo = Mock(return_value={"message": "deleted"})

    result = service.delete_task_service(Token(token="abc"), 1)

    assert result["message"] == "deleted"