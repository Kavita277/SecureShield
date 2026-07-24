from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.models.schemas import LoginRequest, LoginResponse, StatusResponse
from app.services.auth_service import is_logged_in, login_user, logout_user

router = APIRouter(tags=["Authentication"])


@router.post("/login", response_model=LoginResponse, summary="Authenticate a demo user")
def login(payload: LoginRequest) -> LoginResponse | JSONResponse:
    """Authenticate the demo user and create a dummy token."""
    result = login_user(payload.username, payload.password)

    if not result.success:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content=result.model_dump(),
        )

    return result


@router.post("/logout", response_model=LoginResponse, summary="Clear the in-memory login state")
def logout() -> LoginResponse:
    """Clear the current login state for the demo user."""
    return logout_user()


@router.get("/status", response_model=StatusResponse, summary="Check current login state")
def status() -> StatusResponse:
    """Return whether the demo user is currently logged in."""
    return is_logged_in()
