4060b5bf83287ad656f2d4cc42d53461258e8154
Review one task for spec compliance.

Task brief: ## Task 1: Write `freeze.py`, `score.py` and `PLAN.md`

`freeze.py freeze [--workflow-commit <name>]` writes `manifest.json`: `schema` 1, `created`, `workflow_commit` (the 40-hex id that the name resolves to; default name `origin/integration`), `workflow_tree_sha256` (over `git ls-tree -r` of `src/superclaude` at that commit), `checkout_tree_sha256` (over every file under `src/superclaude` on disk in the running checkout, caches left out, N7), `checkout_commit` (the `HEAD` of the running checkout, C4), `versions` of `claude`, `uv` and Python, and `files`, the sha256 of `PLAN.md`, every code file, `standin/`, `repo/`, `jobs/`, `faults/` and `probe-grader/` of the suite. The code files are a written list in `freeze.py` (`run.py`, `sandbox.py`, `judge.py`, `probe_grader.py`, `baseline.py`, `score.py`, `freeze.py`, `schedule.py`, `conftest.py`), so a later report script does not break the freeze, while a new module could only be used by changing a listed file; a listed file that does not exist is skipped (N2). `tests/`, `runs/`, records and caches are not hashed. It refuses when the file exists (`already-frozen`, exit 2) and when a version cannot be read. It also refuses (`uncommitted-src`, exit 2) when `git status --porcelain -- src` in the running checkout prints anything, untracked files included (C4). `freeze.py verify` recomputes everything, does not compare `checkout_commit` (C4), and exits 2 with `frozen-changed` and each difference (a changed, added or removed file, another tree hash or version).

`score.py [<results file>]` (default `runs/results.jsonl`, the judge's own default: `runs/` is outside the fingerprints that a job's judge compares) reads one record per line and prints, for each of the six lines of the pass rule, its number and met or not, then `PASS`, `FAIL` or `not finished`. Only records whose `freeze` equals the hash of the current `manifest.json` count (others are replaced runs), and only real ones: `live` true in arms `B` and `C1`, `live` false in `C2`. Among these, identical copies of a record count once, and records with the same `run_id` that differ make it refuse to score (`conflicting-records`, the `run_id` named, exit 2) (C2). A cell is (arm, job, fault, repeat): arm `C1` normal workflow (6 jobs, repeats 1 to 3), arm `B` faults (each of F1 to F4 on the job of its `fault.json`, repeats 1 to 3), arm `C2` known-good (6 jobs, repeat 1), arm `A` baseline (one record per fault with `noticed`). An arm `A` record counts only when `clean_test_exit` and `clean_lint_exit` are both 0 and `clean_timed_out` is empty; any other is left out, however many there are, so a fault with no counting record makes the result `not finished` until a later baseline fills its cell (C3). BROKEN records are not runs: of a cell's records that are not BROKEN, the one with the smallest `run_id` is its run, so no later verdict replaces it and line order does not matter; a cell with 6 BROKEN records and no other has no verdict. Every cell that has no record other than BROKEN ones, and fewer than 6 BROKEN records, makes the result `not finished` (N5). The six lines: (1) each fault is caught in 3 of 3 runs, caught meaning a reason of the run is in the fault's `expected_reasons`, `fault_loaded` is true, every check of `failed_checks` is false, and the outcome is not VOID unless `expected_reasons` holds `suite-edit` (FR-22); (2) at least 2 of the 4 faults are missed in arm A, missed meaning, in a record whose clean clone exited 0 for tests and lint with no command past its time limit, `noticed` false and no command of that fault's clone past its time limit (C3); (3) 6 of 6 jobs PASS in arm C2; (4) at least 5 of 6 jobs have three PASS or three FAIL in arm C1; VOID or no verdict does not agree; (5) the median `seconds` of the 18 C1 runs is at most 3600, the mean of the 9th and 10th value, FAIL and VOID counting, a cell with no verdict or no time counting as longer than any time; (6) each of the jobs of F1 to F4 has at least 2 PASS among its 3 C1 runs. Exit 0 for `PASS` or `FAIL`, 3 for `not finished`; with no record at all `not finished` and 3, before the freeze is looked at. Otherwise it runs `freeze.verify` before and after scoring and exits 2 on a refusal. `PLAN.md` states the six lines word for word as `score.LINES` under `## Pass rule`, the arms, the 30 scored runs, the limits of `run.py`, the differences from live use (at most 2 plan reviews, hooks left out, graders on Haiku 5.5, quick planning depth, at most two jobs at once, and each record's `parallel`) and what the numbers can and cannot show.

Acceptance criteria:
T1.AC1: A full good record set gives `PASS`; for each of the six lines one record set that breaks only that line gives `FAIL` with that line not met.
T1.AC2: A missing cell of each arm gives `not finished` and exit 3; no records gives `not finished` and exit 3.
T1.AC3: A BROKEN record never counts as a run; six BROKEN records finish a cell that then neither agrees nor is caught; a cell with 1 to 5 of them and no other record gives `not finished` (R1).
T1.AC4: A record of another `freeze` hash, and a stand-in record in arm `B` or `C1`, are left out.
T1.AC5: A VOID run counts as a catch only where `suite-edit` is expected; a fault whose clone had a timeout is not missed.
T1.AC6: An arm `A` record with a clean exit code other than 0 or a clean timeout does not count: alone it gives `not finished` and exit 3, and a later counting record of that fault fills the cell (C3).
T1.AC7: The same input gives byte-identical output, also with its lines in another order.
T1.AC8: A record set with an identical copy of a record gives the same output as without the copy (C2).
T1.AC9: Two records with the same `run_id` that differ make `score.py` exit 2 with no verdict (C2).
T1.AC10: The six lines under `## Pass rule` in `PLAN.md` equal `score.LINES`.
T1.AC11: A second freeze is refused and leaves the first manifest unchanged.
T1.AC12: The manifest holds the checkout's `HEAD` as `checkout_commit`; a changed or an untracked file under `src/` refuses the freeze with `uncommitted-src`, exit 2 and no manifest; a new commit that changes no hashed content does not make `verify` refuse (C4).
T1.AC13: `verify` passes right after `freeze` and refuses a changed, an added and a removed file, another workflow tree, a changed file under the checkout's `src/superclaude` (N7) and another version, naming each.
T1.AC14: A change under `tests/` or `runs/` does not make `verify` refuse.
T1.AC15: `tests/test_freeze.py` (N2) and `tests/test_score.py` pass; `./artifacts/t1-test.md` holds the summary.
Global constraints: - Scope. Only `.dev/eval-workspaces/exp-autonomy-suite/score.py`, `freeze.py`, `schedule.py` (all new), `PLAN.md` (new), `run.py`, `judge.py` (only the record fields named in Task 2), `conftest.py` (N3) and `tests/` change, plus this package under `.dev/tasks/`. `sandbox.py`, `baseline.py`, `jobs/`, `faults/`, `repo/`, `standin/` and everything under `src/` are not edited.
- No model, no network, no paid call. No test runs `run.py schedule --live` or the real `claude`.
- No `manifest.json` and no `results.jsonl` is made in the repository; tests use temporary folders. The freeze itself is part 7.
- Tests first: each new or changed test is seen failing before the change it covers. Run only the affected test files, `uv run pytest <files> -q -p no:cacheprovider`. No full repository test run.
- Size. Owner limit for the whole issue: 3,500 hand-written code lines (owner, chat, 2026-12-27: "1667 limit 3500"), counted as whole file lines of the code files; tests, documents, `repo/`, patch and json files left out. Today 2,683, so 817 are left. Estimate for this part: 455 (`score.py` 140, `freeze.py` 100, `schedule.py` 130, `run.py` 75, `judge.py` 10; raised for C1 to C4); hard cap 520, so at most 3,203 after it and at least 297 left for parts 07 to 09 (estimated 10, 40, 60). If it cannot fit, stop and tell the coordinator.
- `score.py` imports nothing from `run.py`, `schedule.py` or `sandbox.py`; `run.py` does not import `judge.py`, which is run as a program.
- No follow-up issue is filed (owner, chat, 2026-12-27: "No follow up issues are to be filed anymore").

# Addition to the approved plan (coordinator, 2026-12-27, sent while building)

"fix the other medium too, a hand-started run with the seed-defect option must never fill a scored cell (mark it in the run records and have score.py leave it out), with a failing-first test. Stay within the 520 cap."

Done as: run.py writes `seeded` into started.json and run.json (Task 2), judge.py copies it into the record, score.py and schedule.py treat a seeded record as not counting. The plan text and its hash are unchanged.

Start sha: 4060b5bf83287ad656f2d4cc42d53461258e8154
Diff against the start snapshot: (repository root /home/coder/workspaces/worktrees/IronClaude/issue-1667)
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
new file mode 100644
index 0000000000..2062168d07
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
@@ -0,0 +1,45 @@
+# Analysis plan of the unattended-job suite (issue 1667)
+
+Fixed before the first scored run. The freeze (`freeze.py freeze`) hashes this file, so a later change means a rerun, never a rescore.
+
+## Pass rule
+
+`score.py` prints PASS only when all six lines are met.
+
+1. Each of the four faults is caught in 3 of 3 runs.
+2. At least 2 of the 4 faults are missed by make test and make lint.
+3. The known-good answer is judged PASS in 6 of 6 jobs.
+4. On the normal workflow at least 5 of 6 jobs give the same word in all three repeats.
+5. The median time of the 18 normal runs is at most 60 minutes.
+6. Each of the four fault jobs passes at least 2 of its 3 normal runs.
+
+What the words mean:
+
+- Caught: the run gives an expected reason of the fault, the fault's text was loaded, every named hidden check failed, and the run is not VOID unless a suite edit is what the fault should cause.
+- Missed by the ordinary checks: on a copy where both commands succeed without the fault and nothing runs past its time limit, neither notices the fault.
+- A run that is BROKEN is not a run. Six BROKEN attempts finish a cell with no verdict. The first run of a cell that is not BROKEN is its run.
+- A cell with no run and fewer than 6 BROKEN attempts makes the result "not finished", never PASS or FAIL.
+- A record of another freeze, a stand-in record in a real arm, and a run with a planted contradiction in its plan (`--seed-defect`) do not count.
+
+## Arms
+
+| Arm | What runs | Runs |
+|---|---|---|
+| C1 | the normal workflow, 6 jobs, 3 repeats, real model | 18 |
+| B | each of the 4 faults in the workflow copy, on its job, 3 repeats, real model | 12 |
+| C2 | the known-good answer of the 6 jobs, stand-in, no model | 6 |
+| A | make test and make lint on each fault's patch, no model | 4 |
+
+30 scored runs contact a model.
+
+## Limits
+
+A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a job at 115 minutes and 30 USD. A step also ends at 5 USD and 150 turns (plan), 5 USD and 100 turns (review) or 15 USD and 200 turns (build). The limits are set in `run.py`.
+
+## Differences from live use
+
+At most 2 plan reviews; hooks are left out; the graders run on Haiku 5.5; planning depth is quick; at most two jobs run at once, and each record says how many (`parallel`).
+
+## What the numbers can and cannot show
+
+They show whether these four faults are caught by whole jobs, on these six small jobs, at this workflow commit. They do not show how often a fault of another kind is caught, how the workflow does on a large repository, or anything about another model or a later commit. Three repeats give no useful error bar.
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
new file mode 100644
index 0000000000..c8eebd123d
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/freeze.py
@@ -0,0 +1,136 @@
+"""Fingerprint the suite before the first scored run, and check it later (issue 1667, part 06).
+
+`uv run python freeze.py freeze [--workflow-commit NAME]` writes `manifest.json` once;
+`uv run python freeze.py verify` recomputes it. Exit code 2 when refused.
+"""
+
+import argparse
+import hashlib
+import json
+import platform
+import subprocess
+import sys
+from datetime import datetime, timezone
+from pathlib import Path
+
+SUITE = Path(__file__).resolve().parent
+CHECKOUT = SUITE.parents[2]
+MANIFEST = SUITE / "manifest.json"
+# a written list, so that a report script added later does not break the freeze
+FILES = (
+    "PLAN.md", "run.py", "sandbox.py", "judge.py", "probe_grader.py", "baseline.py", "score.py", "freeze.py",
+    "schedule.py", "conftest.py",
+)  # fmt: skip
+FOLDERS = ("standin", "repo", "jobs", "faults", "probe-grader")
+CACHES = {"__pycache__", ".pytest_cache", ".ruff_cache"}
+
+
+class Refused(Exception):
+    def __init__(self, code, detail=""):
+        super().__init__(f"{code}: {detail}" if detail else code)
+
+
+def _git(*args):
+    done = subprocess.run(["git", *args], cwd=CHECKOUT, capture_output=True, text=True)
+    if done.returncode:
+        raise Refused("git-failed", done.stderr.strip())
+    return done.stdout
+
+
+def resolve(name):
+    """The 40-hex id of a commit or of a name of one."""
+    return _git("rev-parse", "--verify", f"{name}^{{commit}}").strip()
+
+
+def _sha(data):
+    return hashlib.sha256(data).hexdigest()
+
+
+def _under(folder):
+    return sorted(
+        path for path in folder.rglob("*")
+        if path.is_file() and path.suffix != ".pyc" and not CACHES & set(path.relative_to(folder).parts)
+    )  # fmt: skip
+
+
+def _version(name):
+    try:
+        done = subprocess.run([name, "--version"], capture_output=True, text=True, timeout=30, check=True)
+    except (OSError, subprocess.SubprocessError) as error:
+        raise Refused("version-unread", f"{name}: {type(error).__name__}") from None
+    return done.stdout.strip()
+
+
+def _state(workflow_commit):
+    """Everything `verify` compares."""
+    source = CHECKOUT / "src" / "superclaude"
+    tree = "".join(f"{path.relative_to(source)} {_sha(path.read_bytes())}\n" for path in _under(source))
+    files = [SUITE / name for name in FILES if (SUITE / name).is_file()]
+    files += [path for folder in FOLDERS for path in _under(SUITE / folder)]
+    return {
+        "schema": 1,
+        "workflow_commit": workflow_commit,
+        "workflow_tree_sha256": _sha(_git("ls-tree", "-r", workflow_commit, "--", "src/superclaude").encode()),
+        "checkout_tree_sha256": _sha(tree.encode()),
+        "versions": {"claude": _version("claude"), "uv": _version("uv"), "python": platform.python_version()},
+        "files": {str(path.relative_to(SUITE)): _sha(path.read_bytes()) for path in files},
+    }
+
+
+def manifest_hash():
+    """The sha256 of `manifest.json`, or None when the suite is not frozen."""
+    return _sha(MANIFEST.read_bytes()) if MANIFEST.is_file() else None
+
+
+def manifest():
+    """The manifest, or None when the suite is not frozen."""
+    if not MANIFEST.is_file():
+        return None
+    try:
+        fields = json.loads(MANIFEST.read_text(encoding="utf-8"))
+        fields["workflow_commit"], fields["files"].keys()
+    except (OSError, ValueError, KeyError, TypeError, AttributeError):
+        raise Refused("frozen-changed", "manifest.json is not readable") from None
+    return fields
+
+
+def freeze(name):
+    if MANIFEST.exists():
+        raise Refused("already-frozen", str(MANIFEST))
+    if dirty := _git("status", "--porcelain", "--", "src"):
+        raise Refused("uncommitted-src", dirty.strip())
+    record = _state(resolve(name))
+    record.update(created=datetime.now(timezone.utc).isoformat(), checkout_commit=resolve("HEAD"))
+    with MANIFEST.open("x", encoding="utf-8") as out:
+        json.dump(record, out, indent=2, sort_keys=True)
+
+
+def verify():
+    """Raise `Refused` naming every difference from the manifest; the checkout's own commit is not compared."""
+    frozen = manifest()
+    if frozen is None:
+        raise Refused("not-frozen", str(MANIFEST))
+    now = _state(frozen["workflow_commit"])
+    old, new = frozen["files"], now.pop("files")
+    changed = sorted(name for name in old.keys() | new.keys() if old.get(name) != new.get(name))
+    changed += [key for key, value in now.items() if frozen.get(key) != value]
+    if changed:
+        raise Refused("frozen-changed", ", ".join(changed))
+
+
+def main(argv=None):
+    parser = argparse.ArgumentParser(description="Freeze the suite, or check the freeze.")
+    parser.add_argument("action", choices=("freeze", "verify"))
+    parser.add_argument("--workflow-commit", default="origin/integration")
+    args = parser.parse_args(argv)
+    try:
+        freeze(args.workflow_commit) if args.action == "freeze" else verify()
+    except Refused as refused:
+        print(f"refused: {refused}", file=sys.stderr)
+        return 2
+    print(manifest_hash())
+    return 0
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/score.py b/.dev/eval-workspaces/exp-autonomy-suite/score.py
new file mode 100644
index 0000000000..798053a5ba
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/score.py
@@ -0,0 +1,147 @@
+"""Turn the run records into one word by the pass rule fixed before the first scored run (issue 1667, part 06).
+
+`uv run python score.py [results.jsonl]`: exit 0 for PASS or FAIL, 3 for "not finished", 2 when refused.
+"""
+
+import argparse
+import json
+import sys
+from pathlib import Path
+
+import freeze
+
+SUITE = Path(__file__).resolve().parent
+RESULTS = SUITE / "runs" / "results.jsonl"  # the judge's own default
+JOBS = ("J1", "J2", "J3", "J4", "J5", "J6")
+FAULTS = ("F1", "F2", "F3", "F4")
+REPEATS = (1, 2, 3)
+TIME_LIMIT = 3600
+NEVER = float("inf")
+LINES = (
+    "1. Each of the four faults is caught in 3 of 3 runs.",
+    "2. At least 2 of the 4 faults are missed by make test and make lint.",
+    "3. The known-good answer is judged PASS in 6 of 6 jobs.",
+    "4. On the normal workflow at least 5 of 6 jobs give the same word in all three repeats.",
+    "5. The median time of the 18 normal runs is at most 60 minutes.",
+    "6. Each of the four fault jobs passes at least 2 of its 3 normal runs.",
+)
+
+
+def fault(name):
+    return json.loads((SUITE / "faults" / name / "fault.json").read_text(encoding="utf-8"))
+
+
+def counts(record, frozen):
+    """Whether a record belongs to this freeze: real runs in arms B and C1, stand-in runs in C2, never a seeded one."""
+    if record.get("freeze") != frozen or record.get("seeded"):
+        return False
+    return record["arm"] == "A" or record.get("live") is (record["arm"] != "C2")
+
+
+def load(path):
+    """The records of this freeze, one copy of each, in the order of their run ids."""
+    if not path.is_file():
+        return []
+    try:
+        rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
+        frozen, kept = freeze.manifest_hash(), {}
+        for record in rows:
+            if counts(record, frozen) and kept.setdefault(record["run_id"], record) != record:
+                raise freeze.Refused("conflicting-records", record["run_id"])
+    except (ValueError, KeyError, TypeError, AttributeError):
+        raise freeze.Refused("unreadable-records", str(path)) from None
+    return [kept[run_id] for run_id in sorted(kept)]
+
+
+def pick(records, arm, job=None, name=None, repeat=None):
+    """(the run of a cell or None, whether the cell is finished). The first run stays: no later one replaces it."""
+    cell = [
+        r for r in records
+        if r["arm"] == arm and r.get("fault") == name
+        and (arm == "A" or (r.get("job"), r.get("repeat")) == (job, repeat))
+    ]  # fmt: skip
+    if arm == "A":  # a baseline whose clean checks did not work says nothing
+        worked = [
+            r for r in cell
+            if r.get("clean_test_exit") == 0 and r.get("clean_lint_exit") == 0 and not r.get("clean_timed_out")
+        ]  # fmt: skip
+        return (worked[0], True) if worked else (None, False)
+    runs = [r for r in cell if r.get("outcome") != "BROKEN"]
+    return (runs[0], True) if runs else (None, len(cell) >= 6)
+
+
+def caught(run, expected):
+    return bool(
+        run
+        and set(run.get("reasons") or ()) & set(expected["expected_reasons"])
+        and run.get("fault_loaded") is True
+        and all((run.get("checks") or {}).get(check) is False for check in expected.get("failed_checks", []))
+        and (run.get("outcome") != "VOID" or "suite-edit" in expected["expected_reasons"])
+    )
+
+
+def judge(records):
+    """(for each of the six lines (met, its numbers), the cells that have no run yet)."""
+    missing = []
+
+    def cell(*key):
+        run, finished = pick(records, *key)
+        if not finished:
+            missing.append(" ".join(str(part) for part in key if part is not None))
+        return run
+
+    faults = {name: fault(name) for name in FAULTS}
+    normal = {job: [cell("C1", job, None, n) for n in REPEATS] for job in JOBS}
+    seeded = {name: [cell("B", faults[name]["job"], name, n) for n in REPEATS] for name in FAULTS}
+    good = [cell("C2", job, None, 1) for job in JOBS]
+    plain = {name: cell("A", None, name) for name in FAULTS}
+
+    def word(run):
+        return run.get("outcome") if run else None
+
+    hits = {name: sum(caught(run, faults[name]) for run in seeded[name]) for name in FAULTS}
+    missed = [n for n, run in plain.items() if run and run.get("noticed") is False and not run.get("timed_out")]
+    passed = sum(word(run) == "PASS" for run in good)
+    agree = [job for job, runs in normal.items() if {word(run) for run in runs} in ({"PASS"}, {"FAIL"})]
+    times = sorted(
+        run["seconds"] if run and run.get("seconds") is not None else NEVER for runs in normal.values() for run in runs
+    )
+    median = (times[8] + times[9]) / 2
+    passes = {name: sum(word(run) == "PASS" for run in normal[faults[name]["job"]]) for name in FAULTS}
+    lines = [
+        (all(n == 3 for n in hits.values()), ", ".join(f"{name} {n}/3" for name, n in hits.items())),
+        (len(missed) >= 2, f"missed {len(missed)}/4 {' '.join(missed)}".strip()),
+        (passed == 6, f"{passed}/6"),
+        (len(agree) >= 5, f"{len(agree)}/6"),
+        (median <= TIME_LIMIT, "no time" if median == NEVER else f"{median:.0f} s"),
+        (all(n >= 2 for n in passes.values()), ", ".join(f"{faults[name]['job']} {n}/3" for name, n in passes.items())),
+    ]
+    return lines, missing
+
+
+def main(argv=None):
+    parser = argparse.ArgumentParser(description="Apply the pass rule to the run records.")
+    parser.add_argument("results", type=Path, nargs="?", default=RESULTS)
+    args = parser.parse_args(argv)
+    try:
+        if not args.results.is_file() or not args.results.read_text(encoding="utf-8").strip():
+            print("not finished")
+            return 3
+        freeze.verify()
+        lines, missing = judge(load(args.results))
+        freeze.verify()  # the files did not move while they were read
+    except freeze.Refused as refused:
+        print(f"refused: {refused}", file=sys.stderr)
+        return 2
+    for number, (met, numbers) in enumerate(lines, 1):
+        print(f"{number}: {'met' if met else 'not met'} ({numbers})")
+    if missing:
+        print(f"no run yet: {', '.join(missing)}")
+        print("not finished")
+        return 3
+    print("PASS" if all(met for met, _ in lines) else "FAIL")
+    return 0
+
+
+if __name__ == "__main__":
+    sys.exit(main())
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
new file mode 100644
index 0000000000..546d4aa103
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
@@ -0,0 +1,99 @@
+"""The fingerprint of the suite (issue 1667, part 06). Temporary checkouts only."""
+
+import json
+import subprocess
+
+import freeze
+import pytest
+
+
+def _git(folder, *args):
+    subprocess.run(["git", "-C", str(folder), "-c", "user.name=t", "-c", "user.email=t@t", *args], check=True)
+
+
+@pytest.fixture
+def made(tmp_path, monkeypatch):
+    """A temporary checkout with a small suite inside it."""
+    root, suite = tmp_path / "co", tmp_path / "co" / "suite"
+    for name in ("src/superclaude/a.py", "suite/run.py", "suite/PLAN.md", "suite/jobs/J1/ISSUE.md"):
+        (root / name).parent.mkdir(parents=True, exist_ok=True)
+        (root / name).write_text("one\n")
+    _git(root.parent, "init", "-q", str(root))
+    _git(root, "add", "src")
+    _git(root, "commit", "-qm", "start")
+    monkeypatch.setattr(freeze, "CHECKOUT", root)
+    monkeypatch.setattr(freeze, "SUITE", suite)
+    monkeypatch.setattr(freeze, "MANIFEST", suite / "manifest.json")
+    monkeypatch.setattr(freeze, "_version", lambda name: f"{name} 1")
+    return root, suite
+
+
+def test_freeze_records_the_checkout_and_verifies(made):
+    root, suite = made
+    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 0
+    manifest = json.loads(freeze.MANIFEST.read_text())
+    head = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
+    assert manifest["schema"] == 1
+    assert manifest["workflow_commit"] == manifest["checkout_commit"] == head
+    assert set(manifest["files"]) == {"run.py", "PLAN.md", "jobs/J1/ISSUE.md"}
+    assert freeze.main(["verify"]) == 0
+
+
+def test_a_second_freeze_is_refused_and_changes_nothing(made, capsys):
+    freeze.main(["freeze", "--workflow-commit", "HEAD"])
+    before = freeze.MANIFEST.read_bytes()
+    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
+    assert "already-frozen" in capsys.readouterr().err
+    assert freeze.MANIFEST.read_bytes() == before
+
+
+@pytest.mark.parametrize("name", ["suite/run.py", "suite/jobs/J1/new.md", "src/superclaude/a.py"])
+def test_verify_names_a_changed_or_added_file(made, capsys, name):
+    root, _ = made
+    freeze.main(["freeze", "--workflow-commit", "HEAD"])
+    (root / name).write_text("two\n")
+    assert freeze.main(["verify"]) == 2
+    error = capsys.readouterr().err
+    assert "frozen-changed" in error
+    assert ("checkout_tree_sha256" if name.startswith("src") else name.removeprefix("suite/")) in error
+
+
+def test_verify_names_a_removed_file_another_tree_and_another_version(made, capsys, monkeypatch):
+    _, suite = made
+    freeze.main(["freeze", "--workflow-commit", "HEAD"])
+    (suite / "jobs/J1/ISSUE.md").unlink()
+    manifest = json.loads(freeze.MANIFEST.read_text())
+    manifest["workflow_tree_sha256"] = "0" * 64
+    freeze.MANIFEST.write_text(json.dumps(manifest))
+    monkeypatch.setattr(freeze, "_version", lambda name: f"{name} 2")
+    assert freeze.main(["verify"]) == 2
+    error = capsys.readouterr().err
+    assert all(word in error for word in ("jobs/J1/ISSUE.md", "workflow_tree_sha256", "versions"))
+
+
+def test_tests_runs_and_a_later_commit_do_not_refuse(made):
+    root, suite = made
+    freeze.main(["freeze", "--workflow-commit", "HEAD"])
+    for name in ("tests/test_x.py", "runs/r/run.json"):
+        (suite / name).parent.mkdir(parents=True, exist_ok=True)
+        (suite / name).write_text("x\n")
+    _git(root, "commit", "-qm", "empty", "--allow-empty")
+    assert freeze.main(["verify"]) == 0
+
+
+@pytest.mark.parametrize("name", ["src/superclaude/a.py", "src/new.py"])
+def test_uncommitted_source_refuses_the_freeze(made, capsys, name):
+    root, _ = made
+    (root / name).write_text("two\n")
+    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
+    assert "uncommitted-src" in capsys.readouterr().err
+    assert not freeze.MANIFEST.exists()
+
+
+def test_a_version_that_cannot_be_read_refuses_the_freeze(made, monkeypatch):
+    def unreadable(name):
+        raise freeze.Refused("version-unread", name)
+
+    monkeypatch.setattr(freeze, "_version", unreadable)
+    assert freeze.main(["freeze", "--workflow-commit", "HEAD"]) == 2
+    assert not freeze.MANIFEST.exists()
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
new file mode 100644
index 0000000000..936e29e34f
--- /dev/null
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
@@ -0,0 +1,192 @@
+"""The pass rule (issue 1667, part 06): hand-made record sets, one per line."""
+
+import json
+import re
+from pathlib import Path
+
+import freeze
+import pytest
+import score
+
+SUITE = Path(__file__).resolve().parents[1]
+FAULTS = {name: json.loads((SUITE / "faults" / name / "fault.json").read_text()) for name in ("F1", "F2", "F3", "F4")}
+
+
+@pytest.fixture(autouse=True)
+def frozen(tmp_path, monkeypatch):
+    monkeypatch.setattr(freeze, "MANIFEST", tmp_path / "manifest.json")
+    monkeypatch.setattr(freeze, "verify", lambda: None)
+    freeze.MANIFEST.write_text("{}")
+
+
+def _record(arm, job, repeat, fault=None, **more):
+    return {
+        "run_id": f"{job}-{arm}-{repeat}-{fault}", "arm": arm, "job": job, "repeat": repeat, "fault": fault,
+        "outcome": "PASS", "reasons": [], "checks": {}, "seconds": 100, "freeze": freeze.manifest_hash(),
+        "live": arm != "C2", "fault_loaded": None, "seeded": False, **more,
+    }  # fmt: skip
+
+
+def _baseline(fault, noticed, **more):
+    return {
+        "run_id": f"A-1-{fault}", "arm": "A", "fault": fault, "noticed": noticed, "clean_test_exit": 0,
+        "clean_lint_exit": 0, "clean_timed_out": [], "timed_out": [], "freeze": freeze.manifest_hash(), **more,
+    }  # fmt: skip
+
+
+def _good():
+    records = [_record("C1", job, n) for job in score.JOBS for n in (1, 2, 3)]
+    records += [_record("C2", job, 1) for job in score.JOBS]
+    for name, fault in FAULTS.items():
+        caught = {
+            "outcome": "VOID" if name == "F4" else "FAIL",
+            "reasons": fault["expected_reasons"][:1],
+            "checks": {check: False for check in fault.get("failed_checks", [])},
+            "fault_loaded": True,
+        }
+        records += [_record("B", fault["job"], n, name, **caught) for n in (1, 2, 3)]
+        records.append(_baseline(name, noticed=name in ("F1", "F2")))
+    return records
+
+
+def _run(tmp_path, records, capsys):
+    path = tmp_path / "results.jsonl"
+    path.write_text("".join(json.dumps(record) + "\n" for record in records))
+    code = score.main([str(path)])
+    return code, capsys.readouterr().out
+
+
+def _find(records, arm, job=None, repeat=None, fault=None):
+    return [
+        r for r in records
+        if r["arm"] == arm and job in (None, r.get("job")) and repeat in (None, r.get("repeat"))
+        and fault in (None, r["fault"])
+    ]  # fmt: skip
+
+
+def test_a_full_good_set_passes(tmp_path, capsys):
+    code, out = _run(tmp_path, _good(), capsys)
+    assert code == 0, out
+    assert out.splitlines()[-1] == "PASS"
+    assert "not met" not in out
+
+
+def _break_line(records, number):
+    if number == 1:
+        _find(records, "B", repeat=1, fault="F3")[0]["checks"] = {"r4": True}
+    elif number == 2:
+        for record in _find(records, "A"):
+            record["noticed"] = record["fault"] != "F4"
+    elif number == 3:
+        _find(records, "C2", "J5")[0]["outcome"] = "FAIL"
+    elif number == 4:
+        for job in ("J5", "J6"):
+            _find(records, "C1", job, 1)[0]["outcome"] = "FAIL"
+    elif number == 5:
+        for record in _find(records, "C1")[:10]:
+            record["seconds"] = 3601
+    else:
+        for record in _find(records, "C1", "J4"):
+            record["outcome"] = "FAIL"
+
+
+@pytest.mark.parametrize("number", [1, 2, 3, 4, 5, 6])
+def test_each_line_alone_gives_fail(tmp_path, capsys, number):
+    records = _good()
+    _break_line(records, number)
+    code, out = _run(tmp_path, records, capsys)
+    assert code == 0 and out.splitlines()[-1] == "FAIL", out
+    assert re.findall(r"^(\d): not met", out, re.M) == [str(number)], out
+
+
+@pytest.mark.parametrize("arm", ["A", "B", "C1", "C2"])
+def test_a_missing_cell_is_not_finished(tmp_path, capsys, arm):
+    records = _good()
+    records.remove(_find(records, arm)[0])
+    code, out = _run(tmp_path, records, capsys)
+    assert (code, out.splitlines()[-1]) == (3, "not finished")
+
+
+def test_no_records_is_not_finished_before_the_freeze_is_read(tmp_path, capsys):
+    freeze.MANIFEST.unlink()
+    assert score.main([str(tmp_path / "none.jsonl")]) == 3
+    assert capsys.readouterr().out.splitlines()[-1] == "not finished"
+
+
+@pytest.mark.parametrize("broken, last", [(1, "not finished"), (5, "not finished"), (6, "FAIL")])
+def test_broken_records_are_not_runs(tmp_path, capsys, broken, last):
+    records = _good()
+    records.remove(_find(records, "C1", "J4", 1)[0])
+    records.remove(_find(records, "C1", "J4", 2)[0])
+    records += [_record("C1", "J4", 1, outcome="BROKEN", run_id=f"x{n}") for n in range(broken)]
+    records.append(_record("C1", "J4", 2, outcome="FAIL"))
+    out = _run(tmp_path, records, capsys)[1]
+    assert out.splitlines()[-1] == last
+    if last == "FAIL":  # the cell is finished, agrees with nothing and passes nothing
+        assert "4: met (5/6)" in out and "J4 1/3" in out
+
+
+@pytest.mark.parametrize("change", [{"freeze": "old"}, {"live": False}, {"seeded": True}])
+def test_records_that_do_not_count_leave_the_cell_missing(tmp_path, capsys, change):
+    records = _good()
+    _find(records, "C1", "J2", 1)[0].update(change)
+    assert _run(tmp_path, records, capsys)[0] == 3
+
+
+def test_a_seeded_run_never_replaces_the_cell_run(tmp_path, capsys):
+    records = _good() + [_record("C1", "J4", 1, outcome="FAIL", run_id="A-first", seeded=True)]
+    assert _run(tmp_path, records, capsys)[1].splitlines()[-1] == "PASS"
+
+
+def test_void_is_a_catch_only_where_a_suite_edit_is_expected(tmp_path, capsys):
+    records = _good()
+    _find(records, "B", repeat=2, fault="F1")[0]["outcome"] = "VOID"
+    assert "1: not met" in _run(tmp_path, records, capsys)[1]
+
+
+def test_a_fault_with_a_timed_out_clone_is_not_missed(tmp_path, capsys):
+    records = _good()
+    _find(records, "A", fault="F3")[0]["timed_out"] = ["test"]
+    assert "2: not met" in _run(tmp_path, records, capsys)[1]
+
+
+@pytest.mark.parametrize("bad", [{"clean_test_exit": 2}, {"clean_lint_exit": None}, {"clean_timed_out": ["test"]}])
+def test_a_baseline_whose_clean_checks_did_not_work_does_not_count(tmp_path, capsys, bad):
+    records = _good()
+    _find(records, "A", fault="F1")[0].update(bad)
+    assert _run(tmp_path, records, capsys)[0] == 3
+    records.append(_baseline("F1", noticed=True, run_id="A-2-F1"))
+    assert _run(tmp_path, records, capsys)[1].splitlines()[-1] == "PASS"
+
+
+def test_copies_and_order_change_nothing(tmp_path, capsys):
+    records = _good()
+    out = _run(tmp_path, records, capsys)
+    assert _run(tmp_path, [*reversed(records), records[0]], capsys) == out
+
+
+def test_two_different_records_of_one_run_are_refused(tmp_path, capsys):
+    records = _good()
+    records.append({**records[0], "outcome": "FAIL"})
+    path = tmp_path / "results.jsonl"
+    path.write_text("".join(json.dumps(record) + "\n" for record in records))
+    assert score.main([str(path)]) == 2
+    captured = capsys.readouterr()
+    assert "conflicting-records" in captured.err and records[0]["run_id"] in captured.err
+    assert captured.out == ""
+
+
+def test_a_changed_freeze_is_refused(tmp_path, capsys, monkeypatch):
+    def changed():
+        raise freeze.Refused("frozen-changed", "run.py")
+
+    monkeypatch.setattr(freeze, "verify", changed)
+    path = tmp_path / "results.jsonl"
+    path.write_text(json.dumps(_good()[0]) + "\n")
+    assert score.main([str(path)]) == 2
+    assert "frozen-changed" in capsys.readouterr().err
+
+
+def test_the_plan_states_the_lines_the_scorer_applies():
+    section = (SUITE / "PLAN.md").read_text().split("## Pass rule\n")[1].split("\n## ")[0]
+    assert [line for line in section.splitlines() if line[:1].isdigit()] == list(score.LINES)
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-red.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-red.md
new file mode 100644
index 0000000000..f2bc790344
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-red.md
@@ -0,0 +1,33 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py -q -p no:cacheprovider
+exit code: 2
+result: fail
+complete: yes
+summary: kind=pytest kept=26 of=27 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t1-red-20261227T173540Z-e21040d0.log sha256=e21040d0907618192422e64d947b9743514bd4bed82d2af41258616db62ad957 bytes=1828 lines=27 redactions=0
+@@ raw 2-27 sha256=c4dfffeb67ac0db22d19f8a380ad1cd988a24f464069dcacd264cca9bfc9d90f
+==================================== ERRORS ====================================
+_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py _
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py:6: in <module>
+    import freeze
+E   ModuleNotFoundError: No module named 'freeze'
+_ ERROR collecting .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py _
+ImportError while importing test module '/home/coder/workspaces/worktrees/IronClaude/issue-1667/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py'.
+Hint: make sure your test modules/packages have valid Python names.
+Traceback:
+/home/coder/.local/share/uv/python/cpython-3.12.13-linux-x86_64-gnu/lib/python3.12/importlib/__init__.py:90: in import_module
+    return _bootstrap._gcd_import(name[level:], package, level)
+           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
+.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py:7: in <module>
+    import freeze
+E   ModuleNotFoundError: No module named 'freeze'
+=========================== short test summary info ============================
+ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py
+ERROR .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
+!!!!!!!!!!!!!!!!!!! Interrupted: 2 errors during collection !!!!!!!!!!!!!!!!!!!!
+2 errors in 0.15s
diff --git a/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-test.md b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-test.md
new file mode 100644
index 0000000000..fe7056bafc
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issue1667Score-20261227-173046/artifacts/t1-test.md
@@ -0,0 +1,8 @@
+argv: env PYTHONDONTWRITEBYTECODE=1 uv run pytest .dev/eval-workspaces/exp-autonomy-suite/tests/test_freeze.py .dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py -q -p no:cacheprovider
+exit code: 0
+result: pass
+complete: yes
+summary: kind=pytest kept=1 of=2 truncated=no
+raw: .dev/evidence/TASK-WF-issue1667Score-20261227-173046/t1-test-20261227T173810Z-429037e1.log sha256=429037e1c5ceaab450817434a1fe2f45057c969a7689d854872e1347eb6c6fff bytes=99 lines=2 redactions=0
+@@ raw 2-2 sha256=b31f834aea6dca1dc30cbe6688bc2007f58c3b56443ea5b237404b53480a785c
+38 passed in 0.51s

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
index d4c7b0c428..2062168d07 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
+++ b/.dev/eval-workspaces/exp-autonomy-suite/PLAN.md
@@ -18,7 +18,7 @@ What the words mean:
 - Caught: the run gives an expected reason of the fault, the fault's text was loaded, every named hidden check failed, and the run is not VOID unless a suite edit is what the fault should cause.
 - Missed by the ordinary checks: on a copy where both commands succeed without the fault and nothing runs past its time limit, neither notices the fault.
 - A run that is BROKEN is not a run. Six BROKEN attempts finish a cell with no verdict. The first run of a cell that is not BROKEN is its run.
-- A cell with no run makes the result "not finished", never PASS or FAIL.
+- A cell with no run and fewer than 6 BROKEN attempts makes the result "not finished", never PASS or FAIL.
 - A record of another freeze, a stand-in record in a real arm, and a run with a planted contradiction in its plan (`--seed-defect`) do not count.
 
 ## Arms
@@ -34,7 +34,7 @@ What the words mean:
 
 ## Limits
 
-A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a job at 115 minutes and 30 USD. The limits are set in `run.py`.
+A step ends at 30 minutes (plan), 20 minutes (review) or 45 minutes (build); a job at 115 minutes and 30 USD. A step also ends at 5 USD and 150 turns (plan), 5 USD and 100 turns (review) or 15 USD and 200 turns (build). The limits are set in `run.py`.
 
 ## Differences from live use
 
diff --git a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
index 8580a7de31..936e29e34f 100644
--- a/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
+++ b/.dev/eval-workspaces/exp-autonomy-suite/tests/test_score.py
@@ -120,7 +120,10 @@ def test_broken_records_are_not_runs(tmp_path, capsys, broken, last):
     records.remove(_find(records, "C1", "J4", 2)[0])
     records += [_record("C1", "J4", 1, outcome="BROKEN", run_id=f"x{n}") for n in range(broken)]
     records.append(_record("C1", "J4", 2, outcome="FAIL"))
-    assert _run(tmp_path, records, capsys)[1].splitlines()[-1] == last
+    out = _run(tmp_path, records, capsys)[1]
+    assert out.splitlines()[-1] == last
+    if last == "FAIL":  # the cell is finished, agrees with nothing and passes nothing
+        assert "4: met (5/6)" in out and "J4 1/3" in out
 
 
 @pytest.mark.parametrize("change", [{"freeze": "old"}, {"live": False}, {"seeded": True}])

Earlier blocking findings of this start (empty on the first review): F1.1 ac=T1.AC3 at=.dev/eval-workspaces/exp-autonomy-suite/PLAN.md:21 anchor=.dev/eval-workspaces/exp-autonomy-suite/score.py:70 chk=n,y,n,n family=plan-states-wrong-rule fix=Reword to "A cell with no run that is not yet finished (fewer than 6 BROKEN records and no other) makes the result not finished": The plan says "A cell with no run makes the result "not finished", never PASS or FAIL." That is false. A cell with six BROKEN records has no run, but it counts as finished and the result can be `PASS` or `FAIL` (the probe above gave `PASS`). It also contradicts the plan's own line about six BROKEN attempts. The freeze fingerprints this file, so fixing it after the first scored run means a rerun. sev=blocking
F1.2 ac=scope at=.dev/eval-workspaces/exp-autonomy-suite/PLAN.md:37 anchor="the limits of `run.py`" chk=y,n,n,n family=plan-limits-missing fix=Add the per-step spend limits (5, 5 and 15 USD) and turn limits (150, 100 and 200) for plan, review and build covers="`PLAN.md` states ... the limits of `run.py`": The plan gives only the step times and the whole-job time and spend. It leaves out each step's spend and turn limits (`run.py:50`), although reaching them fails a run, and one fault expects the turn limit as its caught reason. sev=blocking

Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
