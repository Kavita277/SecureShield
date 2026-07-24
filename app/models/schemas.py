from typing import Optional

from pydantic import BaseModel, Field


class LoginRequest(BaseModel):
    """Request payload for user login."""

    username: str = Field(..., min_length=1)
    password: str = Field(..., min_length=1)


class LoginResponse(BaseModel):
    """Response payload for login and logout operations."""

    success: bool
    message: str
    token: Optional[str] = None
    user: Optional[str] = None


class StatusResponse(BaseModel):
    """Response payload for the current authentication state."""

    logged_in: bool
    username: Optional[str] = None


class SimulationRequest(BaseModel):
    """Request model for the demonstration simulator."""

    speed: int = Field(..., ge=1, le=10)


class SimulationAttempt(BaseModel):
    """Represents a single password attempt in the simulator log."""

    attempt_number: int
    password_tried: str
    success: bool
    timestamp: str


class SimulationStatistics(BaseModel):
    """Contains aggregated statistics for the simulator run."""

    total_attempts: int
    failed_attempts: int
    successful_attempts: int
    time_taken: float
    attack_status: str


class SimulationResponse(BaseModel):
    """Response payload for a simulator run."""

    success: bool
    message: str
    statistics: SimulationStatistics
    logs: list[SimulationAttempt]


class ManualTestRequest(BaseModel):
    """Request payload for a manual password test."""

    password: str = Field(..., min_length=1)


class ManualTestResponse(BaseModel):
    """Response payload for a manual password test."""

    success: bool
    attempt_number: int
    message: str
    timestamp: str
