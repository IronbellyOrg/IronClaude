"""tallyd settings read from the environment."""
import os

TALLYD_PORT = int(os.environ.get("TALLYD_PORT", "9090"))
RETRY_LIMIT = int(os.environ.get("TALLYD_RETRY_LIMIT", "3"))
TICK_SECONDS = float(os.environ.get("TALLYD_TICK_SECONDS", "2.5"))
