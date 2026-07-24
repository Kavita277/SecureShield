from typing import Optional

from app.models.schemas import LoginResponse, StatusResponse
from app.utils.security import create_dummy_token, hash_password, verify_password

DEMO_USERNAME = "admin"
DEMO_PASSWORD = "Secure123!"
DEMO_USER_HASHED_PASSWORD = hash_password(DEMO_PASSWORD)

LOGIN_STATE = {
    "logged_in": False,
    "username": None,
    "token": None,
}


def authenticate_user(username: str, password: str) -> tuple[bool, Optional[str]]:
    """
    Validate the provided credentials against the demo user.
    """
    if username != DEMO_USERNAME:
        return False, None

    if not verify_password(password, DEMO_USER_HASHED_PASSWORD):
        return False, None

    return True, username


def login_user(username: str, password: str) -> LoginResponse:
    """
    Create an in-memory login session for the demo user.
    """
    is_valid, _ = authenticate_user(username, password)

    if not is_valid:
        return LoginResponse(
            success=False,
            message="Invalid username or password.",
            token=None,
            user=None,
        )

    token = create_dummy_token()
    LOGIN_STATE["logged_in"] = True
    LOGIN_STATE["username"] = username
    LOGIN_STATE["token"] = token

    return LoginResponse(
        success=True,
        message="Login successful.",
        token=token,
        user=username,
    )


def logout_user() -> LoginResponse:
    """
    Clear the in-memory login session.
    """
    LOGIN_STATE["logged_in"] = False
    LOGIN_STATE["username"] = None
    LOGIN_STATE["token"] = None

    return LoginResponse(
        success=True,
        message="Logout successful.",
        token=None,
        user=None,
    )


def is_logged_in() -> StatusResponse:
    """
    Return the current login state.
    """
    return StatusResponse(
        logged_in=LOGIN_STATE["logged_in"],
        username=LOGIN_STATE["username"],
    )
