from unittest.mock import Mock, patch
from app.services.user_service import UserServices
from app.schemas.token import Token


@patch("app.services.user_service.get_current_user")
@patch("app.services.user_service.is_expired")
def test_current_user(mock_expired, mock_user, mock_db):

    service = UserServices(mock_db)

    mock_user.return_value = {"user_id": 1, "exp": 9999999}
    mock_expired.return_value = False

    service.repo.get_curr_user_repo = Mock(return_value={"Name": "Ajay"})

    result = service.curr_user(Token(token="abc"))

    assert result["Name"] == "Ajay"


@patch("app.services.user_service.get_current_user")
@patch("app.services.user_service.is_expired")
def test_get_all_users(mock_expired, mock_user, mock_db):

    service = UserServices(mock_db)

    mock_user.return_value = {
        "user_id": 1,
        "is_admin": True,
        "exp": 9999999
    }

    mock_expired.return_value = False

    service.repo.get_all_users = Mock(return_value=["user1", "user2"])

    result = service.get_all_user_service(Token(token="abc"))

    assert len(result) == 2