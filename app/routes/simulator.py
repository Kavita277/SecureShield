from fastapi import APIRouter

from app.models.schemas import SimulationRequest, SimulationResponse, SimulationAttempt, SimulationStatistics
from app.services.simulator_service import get_simulation_logs, get_simulation_statistics, run_simulation
from app.models.schemas import ManualTestRequest, ManualTestResponse
from app.services.simulator_service import manual_test

router = APIRouter(tags=["Simulator"])


@router.post("/simulate", response_model=SimulationResponse, summary="Run a local demo brute-force simulation")
def simulate(payload: SimulationRequest) -> SimulationResponse:
    """Run a synchronous, in-memory password-guessing simulation against the demo user."""
    return run_simulation(payload.speed)


@router.get("/logs", response_model=list[SimulationAttempt], summary="Retrieve the latest simulator logs")
def logs() -> list[SimulationAttempt]:
    """Return the logs from the most recent simulator run."""
    return get_simulation_logs()


@router.get("/statistics", response_model=SimulationStatistics, summary="Retrieve simulator statistics")
def statistics() -> SimulationStatistics:
    """Return the statistics from the most recent simulator run."""
    return get_simulation_statistics()


@router.post("/manual-test", response_model=ManualTestResponse, summary="Perform a single manual password test")
def manual_test_route(payload: ManualTestRequest) -> ManualTestResponse:
    """Test a single password against the in-memory demo user and append to logs/statistics.

    Implements in-memory lockout after 5 consecutive failures for 30 seconds.
    """
    result = manual_test(payload.password)
    return ManualTestResponse(
        success=result["success"],
        attempt_number=result["attempt_number"],
        message=result["message"],
        timestamp=result["timestamp"],
    )
