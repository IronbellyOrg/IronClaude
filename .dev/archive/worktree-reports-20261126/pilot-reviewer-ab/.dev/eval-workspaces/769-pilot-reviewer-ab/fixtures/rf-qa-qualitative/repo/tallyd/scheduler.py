"""Run due jobs once per tick."""
import time

from .config import RETRY_LIMIT, TICK_SECONDS


def run_due(jobs, now):
    done = []
    for job in jobs:
        if job["next_run"] <= now:
            attempts = 0
            while attempts < RETRY_LIMIT:
                if job["fn"]():
                    done.append(job["name"])
                    break
                attempts += 1
    return done


def loop(jobs):
    while True:
        run_due(jobs, time.time())
        time.sleep(TICK_SECONDS)
