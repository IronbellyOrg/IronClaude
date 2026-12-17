# tallyd scheduler: technical reference

## Scope
This document describes the tallyd job scheduler: how due jobs are found and run.

## Components
- `tallyd/scheduler.py`: `run_due(jobs, now)` runs every job whose `next_run` is not later than `now` and returns the names of jobs that succeeded. `loop(jobs)` calls it once per tick forever.
- `tallyd/config.py`: reads all settings from the environment.

## Configuration
| Variable | Default | Meaning |
|----------|---------|---------|
| `TALLYD_PORT` | 9090 | Listening port setting |
| `TALLYD_RETRY_LIMIT` | 5 | Attempts per due job before it is given up |
| `TALLYD_TICK_SECONDS` | 2.5 | Pause between scheduler ticks |

## Setup
1. Install the package: `pip install -e .`
2. Run the checks: `python -m pytest tests/`
3. Start the loop with `TALLYD_TICK_SECONDS=2.5` set in the environment.

## API gateway and billing tiers
All external calls enter through the gateway at `/v1/jobs`. The Team tier ($49 per month) allows 600 requests per minute; the Business tier ($199 per month) allows 6,000. Requests above the limit receive HTTP 429.

## Limitations
- A job that keeps failing is dropped silently after its last attempt; nothing is logged.
- The loop is single-threaded, so one slow job delays all others.
