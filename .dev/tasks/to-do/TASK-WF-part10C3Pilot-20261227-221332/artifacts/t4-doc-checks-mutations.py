"""Breaks each behaviour in memory and requires its check to fail; no file of the experiment changes."""

import contextlib
import io
from pathlib import Path

from ftd import pilot

here = Path(__file__).with_name("t4-doc-checks.py")
checks = {"__name__": "checks", "__file__": str(here)}
exec(compile(here.read_text().replace("\nmain()\n", "\n"), str(here), "exec"), checks)
summary, disproved = pilot.summary, pilot.disproved


def without_timed_out(made, *args, **kwargs):
    kept = [{**row, "calls": [call for call in row["calls"] if not call["timed_out"]]} for row in made]
    return summary(kept, *args, **kwargs)


def from_the_proxy_log(private, cases):
    return any(
        log.read_text() for case in cases for log in (private / "runs/B" / case.record["id"]).rglob("disprove-1/**/proxy.log")
    )


for name, broken, check in (
    ("summary", without_timed_out, "limit_time_limit"),
    ("disproved", from_the_proxy_log, "limit_folder"),
):
    original = getattr(pilot, name)
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        checks[check]()  # passes on the real code
        setattr(pilot, name, broken)
        try:
            checks[check]()
            caught = False
        except AssertionError:
            caught = True
        finally:
            setattr(pilot, name, original)
    assert caught, f"{check} did not fail with {name} broken"
    print(f"{check}: passes on the real code, fails with {name} broken")
