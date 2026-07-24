import time
from datetime import datetime, timezone, timedelta

from app.models.schemas import SimulationAttempt, SimulationResponse, SimulationStatistics
from app.services.auth_service import DEMO_USERNAME, authenticate_user

DEMO_WORDLIST = [
    "password",
    "123456",
    "admin",
    "admin123",
    "welcome",
    "Secure123!",
    "letmein",
    "qwerty",
]

SIMULATOR_STATE = {
    "logs": [],
    "statistics": None,
    "consecutive_failures": 0,
    "locked_until": None,
    "next_attempt_number": 1,
}


def _reset_state() -> None:
    """Reset the in-memory simulator state before a new run."""
    SIMULATOR_STATE["logs"] = []
    SIMULATOR_STATE["statistics"] = None
    SIMULATOR_STATE["consecutive_failures"] = 0
    SIMULATOR_STATE["locked_until"] = None
    SIMULATOR_STATE["next_attempt_number"] = 1


def run_simulation(speed: int) -> SimulationResponse:
    """
    Simulate a sequential password-guessing attack against the in-memory demo user.
    The simulation is educational and never targets external systems.
    """
    _reset_state()

    start_time = time.perf_counter()
    logs: list[SimulationAttempt] = []

    for attempt_number, password in enumerate(DEMO_WORDLIST, start=1):
        success, _ = authenticate_user(DEMO_USERNAME, password)
        timestamp = datetime.now(timezone.utc).isoformat()

        logs.append(
            SimulationAttempt(
                attempt_number=attempt_number,
                password_tried=password,
                success=success,
                timestamp=timestamp,
            )
        )

        if success:
            break

        if speed > 0:
            time.sleep(1 / speed)

    elapsed_time = round(time.perf_counter() - start_time, 4)
    successful_attempts = sum(1 for log in logs if log.success)
    failed_attempts = len(logs) - successful_attempts

    statistics = SimulationStatistics(
        total_attempts=len(logs),
        failed_attempts=failed_attempts,
        successful_attempts=successful_attempts,
        time_taken=elapsed_time,
        attack_status="completed" if successful_attempts else "failed",
    )

    SIMULATOR_STATE["logs"] = logs
    SIMULATOR_STATE["statistics"] = statistics
    SIMULATOR_STATE["next_attempt_number"] = len(logs) + 1

    return SimulationResponse(
        success=successful_attempts > 0,
        message="Simulation completed." if successful_attempts else "Simulation completed without a match.",
        statistics=statistics,
        logs=logs,
    )


def get_simulation_logs() -> list[SimulationAttempt]:
    """Return the in-memory logs from the last simulation run."""
    return SIMULATOR_STATE["logs"]


def get_simulation_statistics() -> SimulationStatistics:
    """Return the in-memory statistics from the last simulation run."""
    if SIMULATOR_STATE["statistics"] is None:
        return SimulationStatistics(
            total_attempts=0,
            failed_attempts=0,
            successful_attempts=0,
            time_taken=0.0,
            attack_status="idle",
        )

    return SIMULATOR_STATE["statistics"]


def _recalculate_statistics() -> None:
    logs = SIMULATOR_STATE["logs"]
    successful_attempts = sum(1 for log in logs if log.success)
    failed_attempts = len(logs) - successful_attempts
    total_attempts = len(logs)
    time_taken = 0.0

    attack_status = "completed" if successful_attempts else ("idle" if total_attempts == 0 else "failed")

    SIMULATOR_STATE["statistics"] = SimulationStatistics(
        total_attempts=total_attempts,
        failed_attempts=failed_attempts,
        successful_attempts=successful_attempts,
        time_taken=time_taken,
        attack_status=attack_status,
    )


def manual_test(password: str) -> dict:
    """Perform a single manual password test against the demo user.

    Returns a dict with keys: success, attempt_number, message, timestamp.
    Implements in-memory lockout after 5 consecutive failures for 30 seconds.
    """
    now = datetime.now(timezone.utc)

    # Check lockout
    locked_until = SIMULATOR_STATE.get("locked_until")
    if locked_until is not None and now < locked_until:
        return {
            "success": False,
            "attempt_number": SIMULATOR_STATE.get("next_attempt_number", 1),
            "message": "Account Locked",
            "timestamp": now.isoformat(),
        }

    attempt_number = SIMULATOR_STATE.get("next_attempt_number", 1)

    success, _ = authenticate_user(DEMO_USERNAME, password)
    timestamp = now.isoformat()

    # Append log
    attempt = SimulationAttempt(
        attempt_number=attempt_number,
        password_tried=password,
        success=success,
        timestamp=timestamp,
    )

    SIMULATOR_STATE["logs"].insert(0, attempt)
    SIMULATOR_STATE["next_attempt_number"] = attempt_number + 1

    # Update consecutive failures / lockout
    if success:
        SIMULATOR_STATE["consecutive_failures"] = 0
    else:
        SIMULATOR_STATE["consecutive_failures"] += 1
        if SIMULATOR_STATE["consecutive_failures"] >= 5:
            # lock for 30 seconds
            SIMULATOR_STATE["locked_until"] = now + timedelta(seconds=30)

    # Recalculate statistics
    _recalculate_statistics()

    # Prepare response
    message = "Success" if success else ("Account Locked" if SIMULATOR_STATE.get("locked_until") and now < SIMULATOR_STATE.get("locked_until") else "Failure")

    return {
        "success": success,
        "attempt_number": attempt_number,
        "message": message,
        "timestamp": timestamp,
    }
