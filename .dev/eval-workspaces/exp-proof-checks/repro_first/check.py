"""Check 2 of issue 1672: does a session that must first show the bug name the right cause more often?

`proof.py` calls `cases`, `screen`, `controls` and `run`. Not a sandbox: a test file a session writes runs on
this machine as this user.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import common
from repro_first import repro, session, symptom

HERE = Path(__file__).resolve().parent
REAL = HERE  # tests point `HERE` elsewhere; the real folder takes live runs only
REPO = common.REPO
WRONG_MAX = 3  # wrong reproductions that end the run
BROKEN_MAX = 2  # broken attempts of one session before the bug is replaced
KINDS = ("reproducible", "fixed")
FIELDS = ("kind", "title", "body", "pr", "files", "functions", "cause")


def bugs() -> dict:
    """The bug file of part 11; a missing file or field is an error that names it."""
    path = HERE / "private" / "bugs.json"
    if not path.is_file():
        raise ValueError(f"no {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if missing := [name for name in ("scored", "pilot", "reserve", "bugs") if name not in data]:
        raise ValueError(f"bugs.json lacks {', '.join(missing)}")
    listed = [*data["scored"], *data["pilot"], *data["reserve"]]
    if len(set(listed)) != len(listed):  # a repeat would count one bug as two samples
        raise ValueError("bugs.json lists a bug twice")
    for case in listed:
        entry = data["bugs"].get(case, {})
        if missing := [name for name in FIELDS if name not in entry]:
            raise ValueError(f"bugs.json: bug {case} lacks {', '.join(missing)}")
        cause = entry["cause"]
        if (entry["kind"] not in KINDS or set(cause) != {"operation", "trigger"}
                or not all(isinstance(text, str) and text.strip() for text in cause.values())):
            raise ValueError(f"bugs.json: bug {case} has a wrong kind or cause")
    if any(data["bugs"][case]["kind"] != "reproducible" for case in data["pilot"]):
        raise ValueError("bugs.json: the pilot bug must be reproducible, so that both arms run")
    return data


def _refusal(entry: dict) -> str | None:
    return symptom.text(entry["title"], entry["body"], entry["functions"])[1]


def screen(case: str, box: Path) -> str | None:
    """Why the bug cannot be drawn, or None."""
    return _refusal(bugs()["bugs"][case])


def _save_refused(refused: list) -> None:
    (HERE / "refused.json").write_text(json.dumps(refused, indent=1) + "\n", encoding="utf-8")


def cases(repo: Path, rule: dict) -> dict:
    """The drawn bugs; a refused one is swapped here for the next reserve bug of its kind, so the mix stays."""
    data = bugs()
    if "scored" in rule:  # a verdict is only meaningful over the set the rule names
        scored = [data["bugs"][case]["kind"] for case in data["scored"]]
        have = (len(scored), scored.count("reproducible"), scored.count("fixed"), len(data["pilot"]))
        need = tuple(rule[name] for name in ("scored", "real_bugs", "fixed_bugs", "pilot"))
        if have != need:
            raise ValueError(f"bugs.json: scored, reproducible, fixed and pilot bugs are {have}, the rule needs {need}")
    reserve, refused, drawn = list(data["reserve"]), [], {"scored": [], "pilot": []}
    for role, ids in drawn.items():
        for case in data[role]:
            while reason := _refusal(data["bugs"][case]):
                refused.append({"case": case, "reason": reason})
                kind = data["bugs"][case]["kind"]
                case = next((other for other in reserve if data["bugs"][other]["kind"] == kind), None)
                if case is None:
                    _save_refused(refused)
                    raise ValueError(f"no reserve bug of kind {kind} is left")
                reserve.remove(case)
            ids.append(case)
    _save_refused(refused)
    return {**drawn, "reserve": reserve}


def row(case: str, state: str, outcome: str, reason: str = "", role: str = "scored") -> dict:
    return {"check": "repro_first", "case": case, "role": role, "state": state, "reason": reason[:300],
            "outcome": outcome, "flags": [], "seconds": 0, "freeze": "pilot"}


def _git(path: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(path), "-c", "user.name=control", "-c", "user.email=control@localhost", *args],
                          check=True, capture_output=True, text=True, env=common.git_env()).stdout.strip()


def _made_up(path: Path) -> str:
    """A repository with one broken and then fixed `add`; returns the fix."""
    files = {"src/superclaude/__init__.py": "", "src/superclaude/pytest_plugin.py": "",
             "src/superclaude/calc.py": "def add(a, b):\n    return a - b\n"}
    for message, made in (("before", files), ("fix", {"src/superclaude/calc.py": "def add(a, b):\n    return a + b\n"})):
        for name, content in made.items():
            (path / name).parent.mkdir(parents=True, exist_ok=True)
            (path / name).write_text(content, encoding="utf-8")
        if message == "before":
            _git(path, "init", "-q")
        _git(path, "add", "-A")
        _git(path, "commit", "-qm", message)
    return _git(path, "rev-parse", "HEAD")


def controls(box: Path) -> list[dict]:
    """A test that always fails and one that always passes must both be scored wrong."""
    fix = _made_up(box / "made-up")

    def scored(name: str, body: str) -> bool:
        (box / name).mkdir()
        test = box / name / repro.TEST
        test.write_text(f"from superclaude.calc import add\n\n\ndef test_it():\n    {body}\n", encoding="utf-8")
        return repro.reproduces(box / "made-up", fix, test, box / name, 60)

    works = scored("a-real-one", "assert add(2, 2) == 4")  # else this machine scores everything wrong
    rows = []
    for name, body in (("always-fails", "assert False"), ("always-passes", "assert True")):
        wrong = not scored(name, body)
        rows.append(row(name, "ok" if wrong and works else "broken", "wrong" if wrong else "right",
                        "" if works else "a real reproduction was scored wrong", role="control"))
    return rows


def _asked_round() -> int | None:
    """`--round` of this `proof.py run`: proof.py, a file of every check's freeze, does not hand it to `run`."""
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--round", type=int)
    return parser.parse_known_args(sys.argv[1:])[0].round


class _Bug:
    """One place of `cases.json`: its sessions, replacements and score, resumed from the journal of this round."""

    def __init__(self, place: str, live: bool, url: str, log, gateway: dict):
        self.place, self.live, self.url, self.log, self.gateway = place, live, url, log, gateway
        root = HERE.parent
        self.rule = common.load_rule(root / "rules" / "repro_first.json",
                                     ("model", "session_usd", "session_seconds", "max_turns", "total_usd",
                                      "replacements_max", "test_run_seconds_max"))
        frozen = [int(found[1]) for path in (root / "frozen").glob("repro_first-*.json")
                  if (found := re.fullmatch(r"repro_first-(\d+)\.json", path.name))]
        self.listed = json.loads((HERE / "cases.json").read_text(encoding="utf-8"))
        # the pilot bug keeps the pilot's journal whatever is frozen: a repeated pilot pays nothing again
        self.round = f"repro_first-{max(frozen)}" if frozen and place not in self.listed["pilot"] else "pilot"
        if self.round != "pilot" and _asked_round() not in (None, max(frozen)):
            raise SystemExit(f"stopped: round {max(frozen)} is frozen, only that round can run")
        self.results = root / "results"
        self.journal = self.results / f"repro_first.{self.round}.journal.jsonl"
        self.data = bugs()
        if any(line["mode"] != self.mode for line in self.lines()):
            raise SystemExit(f"{self.journal.name} holds lines of another mode: fake and live are never mixed")

    mode = property(lambda self: "live" if self.live else "fake")

    def lines(self, path: Path | None = None) -> list[dict]:
        path = path or self.journal
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()] if path.is_file() else []

    def note(self, type_: str, /, **entry) -> dict:
        self.results.mkdir(parents=True, exist_ok=True)
        with self.journal.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"type": type_, "mode": self.mode, **entry}) + "\n")
        return entry

    def spent(self) -> float:
        """Over every round. A session without a cost, or not ended, counts at its limit."""
        total = 0.0
        for path in self.results.glob("repro_first.*.journal.jsonl"):
            cost = {}
            for line in self.lines(path):
                if line["type"] in ("started", "session"):
                    usd = line.get("usd")
                    cost[(line["case"], line["arm"], line["attempt"])] = self.rule["session_usd"] if usd is None else usd
            total += sum(cost.values())
        return total

    def one(self, case: str, arm: str) -> dict | None:
        """The finished session of this arm, run now if none is recorded; None when broken twice."""
        mine = [line for line in self.lines() if line.get("case") == case and line.get("arm") == arm]
        if good := next((line for line in mine if line["type"] == "session" and not line["broken"]), None):
            return good
        entry = self.data["bugs"][case]
        # a `started` line without a good session is a broken attempt, a killed run's too
        for attempt in range(sum(line["type"] == "started" for line in mine) + 1, BROKEN_MAX + 1):
            # finished sessions are still scored; no new one starts for a scored place after the third wrong
            scored = self.listed["scored"]
            wrong = sum(line["type"] == "bug" and line["orig"] in scored and not line["right_b"] for line in self.lines())
            if self.place in scored and wrong >= WRONG_MAX:
                raise SystemExit(f"stopped: {wrong} wrong reproductions")
            if self.spent() + self.rule["session_usd"] > self.rule["total_usd"]:
                raise SystemExit(f"stopped: {self.spent():.2f} USD spent, a session may cost "
                                 f"{self.rule['session_usd']}, the ceiling is {self.rule['total_usd']}")
            text = symptom.text(entry["title"], entry["body"], entry["functions"])[0]
            folder = self.results / "repro_first_sessions" / self.round / f"{case}-{arm}-{attempt}"
            made = session.run_session(REPO, case, entry, arm, text, live=self.live, proxy_url=self.url,
                                       proxy_log=self.log, gateway=self.gateway, rule=self.rule, keep=folder,
                                       launching=lambda: self.note("started", case=case, arm=arm, attempt=attempt))
            line = self.note("session", case=case, arm=arm, attempt=attempt, usd=made["usd"], broken=made["broken"],
                             limit=made["limit"], edited=made["edited"], dir=str(folder))
            if not line["broken"]:
                return line
        return None

    def reserve(self, kind: str) -> str:
        used = {*self.listed["scored"], *self.listed["pilot"]}
        used |= {line.get(key) for path in self.results.glob("repro_first.*.journal.jsonl")
                 for line in self.lines(path) for key in ("case", "new")}
        for case in self.data["reserve"]:
            if case not in used and self.data["bugs"][case]["kind"] == kind and not screen(case, None):
                return case
        raise SystemExit(f"stopped: no reserve bug of kind {kind} is left")

    def score(self, case: str, sessions: dict) -> None:
        entry, arms, answers = self.data["bugs"][case], {}, {}
        for arm, line in sessions.items():
            answers[arm] = session.plain(Path(line["dir"]) / session.ANSWER)
            text = answers[arm] or ""
            arms[arm] = {
                "dir": line["dir"],
                "wrong": line["limit"] or line["edited"] or answers[arm] is None,
                "file_match": any(Path(name).name in text for name in entry["files"]),
                "function_match": any(re.search(rf"\b{re.escape(name)}\b", text) for name in entry["functions"]),
            }
        right = False
        if not arms["B"]["wrong"]:
            with common.box() as box:  # clones with the whole history: made only after every session has ended
                right = repro.right(REPO, case, entry["kind"], answers["B"], Path(arms["B"]["dir"]) / repro.TEST, box,
                                    self.rule["test_run_seconds_max"])
        self.note("bug", case=case, orig=self.place, kind=entry["kind"], right_b=right, arms=arms)

    def row(self) -> dict:
        scored = self.listed["scored"]
        new = [line["new"] for line in self.lines() if line["type"] == "replaced" and line["orig"] == self.place]
        case = new[-1] if new else self.place
        done = {line["case"]: line for line in self.lines() if line["type"] == "bug"}
        while case not in done:
            entry = self.data["bugs"][case]
            arms = ["B"]
            if entry["kind"] == "reproducible":  # which arm goes first alternates from place to place
                second = self.place in scored and scored.index(self.place) % 2
                arms = ["A", "B"] if second else ["B", "A"]
            sessions = {}
            for arm in arms:
                if (made := self.one(case, arm)) is None:
                    break
                sessions[arm] = made
            if len(sessions) == len(arms):
                self.score(case, sessions)
                done = {line["case"]: line for line in self.lines() if line["type"] == "bug"}
                continue
            if sum(line["type"] == "replaced" for line in self.lines()) >= self.rule["replacements_max"]:
                raise SystemExit(f"stopped: a replacement past {self.rule['replacements_max']} would be needed")
            other = self.reserve(entry["kind"])
            self.note("replaced", orig=self.place, new=other)
            case = other
        freeze = self.round
        out = self.results / ("repro_first.pilot.jsonl" if freeze == "pilot" else "repro_first.jsonl")
        if case != self.place and any((line["case"], line["freeze"], line["state"]) == (case, freeze, "ok")
                                      for line in self.lines(out)):
            return row(self.place, "broken", "none", f"replaced by {case}")
        found = done[case]
        names = ", ".join(f"{arm} {'yes' if made['file_match'] else 'no'}" for arm, made in sorted(found["arms"].items()))
        return row(case, "ok", "reproduced" if found["right_b"] else "wrong", f"names a changed file: {names}")


def run(case: str, box: Path) -> dict:
    """Both arms of one bug. `SystemExit` ends the whole run with no further row."""
    live = os.environ.get("PROOF_REPRO_LIVE") == "1"
    if not live and HERE == REAL:
        raise SystemExit("a fake run is never recorded in the real folder: give PROOF_REPRO_LIVE=1")
    with session.interruptible(), session.connection(live) as (url, log, gateway):
        return _Bug(case, live, url, log, gateway).row()
