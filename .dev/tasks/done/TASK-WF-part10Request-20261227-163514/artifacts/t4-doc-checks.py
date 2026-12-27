"""Run each statement of the section "The call layer" of LEFT-OUT-RULES.md on made-up folders.

usage: uv run python <this file>   (from the repository root; no model, no network)
Not checked, because it says what was not checked: the first known limit (no real program is run).
"""

import importlib.util
import json
import re
import sys
import tempfile
from dataclasses import replace
from pathlib import Path

ROOT = Path.cwd()
F = ROOT / ".dev/eval-workspaces/exp-find-then-disprove"
sys.path[:0] = [str(F), str(F / "tests")]

from ftd import calls, formats  # noqa: E402
from test_calls import MODEL, USAGE, attempt, served, stream  # noqa: E402
from test_run_call import MODELS_PY, Fake, run  # noqa: E402
from test_run_step import answer, step  # noqa: E402
from test_verdict import baseline  # noqa: E402

FAILED = []


def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        FAILED.append(name)


def fresh():
    return Path(tempfile.mkdtemp(prefix="doc-check-"))


class Spy(Fake):
    """The fake, also keeping what the supervisor hands to capture and to the process."""

    def __init__(self, *script):
        super().__init__(*script)
        self.captured, self.processes = [], []

    def process(self, **kwargs):
        self.processes.append(kwargs)
        return super().process(**kwargs)

    def deps(self, tmp_path):
        deps = super().deps(tmp_path)

        def capture(models_path, **kwargs):
            self.captured.append(kwargs)
            return deps.capture(models_path, **kwargs)

        return replace(deps, capture=capture)


tmp, spy = fresh(), Spy()
step(tmp, spy)
seen = spy.captured[0]
check("P2 role seat", seen["role"] == "seat")
check("P2 arm kind review", seen["arm_kind"] == "review")
check("P2 config ftd-B for arm B", seen["config"] == "ftd-B")
tmp_a, spy_a = fresh(), Spy()
run(tmp_a, spy_a)
check("P2 config ftd-A for arm A", spy_a.captured[0]["config"] == "ftd-A")

check("P3 unit <step>-<ask> under private", (tmp / "private/runs/B/c1/r1/review-1/eval/attempt-1").is_dir())
check("P3 models.jsonl under private", (tmp / "private/models.jsonl").is_file())
check("P3 asked and launched model are the caller's",
      (seen["requested_model"], seen["launched_model"], spy.processes[0]["model"]) == (MODEL,) * 3)

events = [
    {"type": "system", "subtype": "init", "model": MODEL, "id": "from-system", "usage": {"input_tokens": 1}},
    {"type": "assistant", "message": {"id": "from-assistant", "usage": {"input_tokens": 99}, "content": []}},
    {"type": "result", "subtype": "success", "is_error": False, "result": "r", "usage": USAGE},
]
entry = calls.attempt_entry(attempt(fresh(), "".join(json.dumps(e) + "\n" for e in events)), "review", 1, MODEL)
check("P4 four counters from the result's usage", list(entry["tokens"].values()) == [2, 3000, 2000, 7])
check("P4 identifier from the assistant message", entry["reply_id"] == "from-assistant")

short = {k: v for k, v in USAGE.items() if k != "output_tokens"}
fake = Fake({"stream": stream(usage=short)})
found = run(fresh(), fake)
check("P5 a lacking counter is invalid", not found.valid and found.reason == "missing_counter")
check("P5 and retried by the supervisor", (fake.launches, fake.sleeps) == (3, [60, 300]))
found = run(fresh(), Fake({"stream": stream(message_id=None)}))
check("P5 a missing identifier is null and valid", found.valid and found.calls[0]["reply_id"] is None)

check("P6 a seen identifier makes the later call a fault",
      step(fresh(), Fake(answer("x")), seen={"x"}).reason == "repeated_id")
check("P6 the step adds its earlier asks",
      step(fresh(), Fake(answer("x", "bad"), answer("x"))).reason == "repeated_id")
check("P6 the step adds its earlier attempts",
      step(fresh(), Fake({"stream": stream(usage=None, message_id="x")}, answer("x"))).reason == "repeated_id")

for label, record, expected in (("code 124", {"returncode": 124}, True), ("600 s", {"seconds": 600}, True),
                                ("599.9 s", {"seconds": 599.9}, False)):
    folder = attempt(fresh(), stream(), record=record)
    check(f"P7 {label} timed out is {expected}", calls.attempt_entry(folder, "review", 1, MODEL)["timed_out"] is expected)
fake = Fake({"rc": 124})
run(fresh(), fake)
check("P7 a timed-out call is not retried", fake.launches == 1)

own = {word for word, side in calls.REASONS.items() if side == "own"}
outside = {word for word, side in calls.REASONS.items() if side == "outside"}
check("P8 the arm's own words", own == {"time_limit", "unparseable"})
check("P8 the outside words", outside == set((
    "program_not_started proxy_not_started reply_not_recorded connection_fault rate_limit gateway_error "
    "error_no_reply other_model model_not_proven error_exit missing_counter repeated_id").split()))
check("P8 a time limit is judged first",
      run(fresh(), Fake({"rc": 124, "log": "", "stream": stream(usage=None)})).reason == "time_limit")

fake = Fake()
run(fresh(), fake)
cache = Path(fake.envs[0]["XDG_CACHE_HOME"])
check("P9 an empty folder as XDG_CACHE_HOME", cache.is_dir() and not list(cache.iterdir()))
spec = importlib.util.spec_from_file_location("models_under_test", MODELS_PY)
models = importlib.util.module_from_spec(spec)
spec.loader.exec_module(models)
import os  # noqa: E402

os.environ["XDG_CACHE_HOME"] = str(cache)
check("P9 the repository's model list is loaded", models.load()[1] == "bundled")

spy = Spy(answer("m1", "bad"), answer("m2"))
found = step(fresh(), spy)
check("P10 asked once more as ask 2", [c["ask"] for c in found.calls] == [1, 2])
check("P10 with the same prompt", spy.processes[0]["prompt"] == spy.processes[1]["prompt"])
spy = Spy(answer("m1", "bad"), answer("m2", "bad"))
step(fresh(), spy)
check("P10 only once", spy.launches == 2)

raw = json.dumps({"type": "assistant", "message": {"id": "m", "content": [{"text": "a\u2028b"}]}}, ensure_ascii=False)
entry = calls.attempt_entry(attempt(fresh(), raw + "\n"), "review", 1, MODEL)
check("limit: a rare line break loses the event", entry["reply_id"] is None)

entry = calls.attempt_entry(attempt(fresh(), stream(message_id="\ud800")), "review", 1, MODEL)
row = baseline().records()[1][0]
try:
    formats.write_records(fresh() / "rows.jsonl", "ftd-repeat-row/1", [{**row, "calls": [entry]}])
    error = None
except Exception as exc:  # noqa: BLE001 - the kind is what is checked
    error = type(exc).__name__
check(f"limit: half a character passes the check and cannot be written ({error})", error == "UnicodeEncodeError")

entry = calls.attempt_entry(attempt(fresh(), stream(), log=served("") + served("other")), "review", 1, MODEL)
check("limit: a blank served line hides the other name", entry["served_model"] is None)

found = step(fresh(), Fake({"stream": stream(usage=None, message_id="old")}, answer("new")), seen={"old"})
check("limit: a discarded attempt's identifier is not checked", found.reason is None)

tmp = fresh()
run(tmp, Fake({"stream": stream(usage=None)}))
rows = [json.loads(line) for line in (tmp / "private/models.jsonl").read_text().splitlines()]
check("limit: the models.jsonl row does not show a missing counter", {r["outcome"] for r in rows} == {"ok"})

private = set(re.findall(r"supervisor\.(_\w+)\(", (F / "ftd/calls.py").read_text()))
check("limit: three private functions of the supervisor", private == {"_verified", "_check_inputs", "_finalize"})

tempfile.tempdir = str(fresh())
fake = Fake({"stream": stream(usage=None)})
tmp = Path(tempfile.mkdtemp(dir="/tmp", prefix="doc-check-"))
run(tmp, fake)
left = sorted(Path(tempfile.tempdir).glob("ftd-cache-*"))
check("limit: each proxy start leaves one empty folder", len(left) == 3 and not any(list(d.iterdir()) for d in left))

print(f"{len(FAILED)} failed")
sys.exit(1 if FAILED else 0)
