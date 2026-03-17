from unittest.mock import Mock, patch
from app.services.auth_service import AuthService
from app.schemas.user import RegisterRequest
from app.schemas.token import Token


def test_register_user(mock_db):

    service = AuthService(mock_db)

    user = RegisterRequest(
        name="Ajay",
        email="ajay@test.com",
        password="123",
        confirm_password="123"
    )

    service.repo.register_user_repo = Mock(return_value={"message": "User registered"})

    result = service.register_user(user)

    assert result["message"] == "User registered"


def test_register_admin(mock_db):

    service = AuthService(mock_db)

    user = RegisterRequest(
        name="Admin",
        email="admin@test.com",
        password="123",
        confirm_password="123"
    )

    service.repo.register_admin_repo = Mock(return_value={"message": "Admin registered"})

    result = service.register_admin(user)

    assert result["message"] == "Admin registered"


def test_login_user(mock_db):

    service = AuthService(mock_db)

    form = Mock()
    service.repo.login_repo = Mock(return_value={"access_token": "abc"})

    result = service.login_user(form)

    assert result["access_token"] == "abc"


@patch("app.services.auth_service.get_current_user")
@patch("app.services.auth_service.is_expired")
def test_refresh_token_service(mock_expired, mock_user, mock_db):

    service = AuthService(mock_db)

    mock_user.return_value = {
        "user_id": 1,
        "type": "refresh",
        "refresh_token_version": 1,
        "exp": 999999999
    }

    mock_expired.return_value = False

    service.repo.get_refresh_token_version = Mock(return_value=1)
    service.repo.update_refresh_token_version = Mock()

    with patch("app.services.auth_service.create_access_token", return_value="access"):
        with patch("app.services.auth_service.create_refresh_token", return_value="refresh"):

            result = service.refresh_token_service(Token(token="abc"))

            assert result["access_token"] == "access"
            assert result["refresh_token"] == "refresh"