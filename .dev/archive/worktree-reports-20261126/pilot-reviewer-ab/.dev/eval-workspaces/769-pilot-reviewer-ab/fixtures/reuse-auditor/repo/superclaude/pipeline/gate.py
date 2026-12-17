"""Gate handling for the pipeline."""
import time


def wait_for_gate(read_status, timeout=300, first_delay=1.0, cap=30.0):
    """Poll read_status() until it returns 'done'.

    util.retry cannot do this (it only retries on exceptions), so this loops
    itself with exponential backoff.
    """
    deadline = time.monotonic() + timeout
    delay = first_delay
    while time.monotonic() < deadline:
        if read_status() == "done":
            return True
        time.sleep(delay)
        delay = min(delay * 2, cap)
    return False


def validate_gate_config(cfg):
    """Return a list of problems with a gate config."""
    problems = []
    timeout = cfg.get("timeout")
    poll = cfg.get("poll_every")
    if not isinstance(timeout, int) or timeout <= 0:
        problems.append("timeout must be a positive integer")
    if not isinstance(poll, (int, float)) or poll <= 0:
        problems.append("poll_every must be positive")
    elif isinstance(timeout, int) and poll > timeout:
        problems.append("poll_every must not exceed timeout")
    return problems
