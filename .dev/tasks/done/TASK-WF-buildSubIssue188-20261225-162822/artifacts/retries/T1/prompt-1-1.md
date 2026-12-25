acb0d3d5b68fdd334475750db7c9ad5d6ad80ed7
Review one task for spec compliance.

Task brief: 
## Task 1: Write the census, the selection rule and the seeded draw in `cases.py`

Create `.dev/eval-workspaces/exp-subtract-first/cases.py`, `.dev/eval-workspaces/exp-subtract-first/conftest.py` (it only puts the experiment folder on `sys.path` so tests can `import cases`) and `.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py`.

`census(root: Path) -> list[dict]` ports the ledger reading of `.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` (lines 28 to 105), without its line-count fields and with one change (finding M5): `ruling` is true only for a line that holds `Ruling` and `T<task>` as a whole word (`T1` does not match `T10`), and a line saying `no Ruling recorded` does not count. It reads `progress.md` under `<root>/.dev/tasks/done/*/` and `<root>/.dev/tasks/to-do/*/`, and `progress.md` or `ledger.md` under `<root>/.dev/implement/*/`. For every task with a line `T<id>: retry n=3 step=open checkpoint=<40 hex>` after a line `T<id>: start sha=<40 hex>` it returns one row with: `pkg`, `task`, `start`, `failed` (the checkpoint id), `accepted` (the `start sha` of the next different task in that ledger, or `None`), the object type of each of the three ids as the version-control tool reports it for the repository at `root` (`tree`, another type, or `missing`), `halts`, `ruling`, `complete`, `files` (from the task's last `complete` line), `src_code` (a recorded file ends in `.py`, `.sh`, `.js` or `.ts` and is not under `tests/`), `tests` (a recorded file is under `tests/`), `review2` (file `review-2.md` exists in the task's retries folder) and `ac_block` (the task's `T<id>_brief-3.md` holds a line `Acceptance criteria:`).

`eligible(census_rows: list[dict]) -> list[dict]` keeps a row only when all of these hold (specification section 5.5): source code changed (`src_code`); the accepted snapshot is a tree and the recorded files include tests; no halt and no ruling; the start and failed snapshots are trees. It reads nothing about how many attempts the task needed. The census rows record `complete`, `review2` and `ac_block`, but these do not decide eligibility (finding M2).

`draw(rows: list[dict], seed: str, cap: int = 2) -> dict` builds one id per row, `<pkg>/T<task>`, orders the ids with `seeded(seed, ids)`, walks that order and keeps at most `cap` ids per package. It returns a dict with four lists: `order` (every kept id, in draw order), `scored` (positions 1 to 12), `pilot` (positions 13 and 14) and `reserve` (the rest). It raises `ValueError` naming the count when fewer than 14 ids remain.

Acceptance criteria:
- `tests/test_cases.py` builds a throwaway repository and ledgers under `tmp_path` and shows that `census` returns the expected row for a task with a third attempt, and no row for a task without one. The fixtures also hold a halted task, a task with a Ruling line and a ledger with two later `start sha` lines of other tasks, and the test checks every field of each row, including `halts`, `ruling` and which id is `accepted` (finding M4).
- A test with a Ruling line for T10 and a `no Ruling recorded` line for T1 shows `ruling` true for T10 and false for T1 (finding M5).
- A test with fixture rows shows that `eligible` drops a row whose recorded files are tests only, a halted row, a ruled row, and a row whose start, failed or accepted snapshot is missing, and keeps a complete row and a hand-made row without a second review (finding M2).
- A test shows that `draw` leaves out the third case of one package, returns the same order on two calls with the same seed, returns a different order for another seed, and puts 12 ids in `scored`, 2 in `pilot` and the rest in `reserve` with no id twice.
- A test shows that `draw` raises `ValueError` when fewer than 14 ids remain after the cap.
- `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q` passes, and the failing-first run of these tests is saved as `./artifacts/t1-red.log`.
Global constraints: 
- The rules come from `.dev/issues/1670/sub-issues/01-cases-pin-draw-save.md` (the sub-issue), `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md` (the specification: sections 5.5 and 5.9, requirements FR-1 to FR-4) and `.dev/brainstorms/20261225-141602-exp-subtract-first/design-spec.md` (the design: sections 3 to 5). Read the cited section before building a task.
- New files go only under `.dev/eval-workspaces/exp-subtract-first/`, plus the one listing file of Task 6. No file under `src/` changes. No installed command, skill, agent or hook changes. No new dependency: Python standard library plus imports from this repository's package.
- No model call anywhere in this plan.
- Reuse, do not rewrite: `seeded`, `sha256_file`, `atomic_write` and `write_json_atomic` from `src/superclaude/cli/review/decide/eval/runner_env.py` (lines 181, 155, 159 and 175), imported as `from superclaude.cli.review.decide.eval.runner_env import ...`.
- Tests run with `uv run pytest .dev/eval-workspaces/exp-subtract-first/ -q`. Use `uv` for every Python command. Each test named in a task is written first and seen to fail before the code that makes it pass.
- Tests never touch this repository's own objects: every test that needs a repository builds a small throwaway one under pytest's `tmp_path` and passes its path in.
- An "archive" in this plan is one pack file (the version-control tool's own object container), named `<40-character tree id>.pack`. Reason, measured in this checkout: every snapshot tree holds one submodule link, which a tar file cannot carry, so a tar could never restore to the recorded tree id; a tar of one snapshot is also about 1.1 GiB against about 240 MiB for a pack.
- A worker session must not run, or hide inside a script, the pack-writing command against this repository: the session guard refused it when typed (specification section 4). The real `save` run on this repository is done by the coordinator (Task 7). Running `prepare` here is allowed: it only reads ledgers and asks for object types.
- Never invent a case or a snapshot: a missing one is named in the output and left out.
- The folder `.dev/eval-workspaces/exp-subtract-first/private/` is ignored by `.gitignore:171` (`private/`); nothing under it is ever staged.
- Keep the code small: the whole experiment folder has a budget of 1,300 lines across all eight parts (specification NFR-1). This part aims at no more than 300 lines of code and 250 lines of tests.
- No value of the two open owner decisions (the pass rule and the model seats) is written anywhere in this part.
Start sha: acb0d3d5b68fdd334475750db7c9ad5d6ad80ed7
Diff against the start snapshot: 
diff --git a/.dev/eval-workspaces/exp-subtract-first/cases.py b/.dev/eval-workspaces/exp-subtract-first/cases.py
new file mode 100644
index 000000000..639c43057
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/cases.py
@@ -0,0 +1,88 @@
+"""Cases of the "remove first" experiment (issue 1670): which past tasks are replayed, and their snapshots."""
+
+from __future__ import annotations
+
+import re
+import subprocess
+from collections import Counter
+from pathlib import Path
+
+from superclaude.cli.review.decide.eval.runner_env import seeded
+
+ROOT = Path(__file__).resolve().parents[3]
+CODE = (".py", ".sh", ".js", ".ts")
+LEDGERS = (".dev/tasks/done/*/progress.md", ".dev/tasks/to-do/*/progress.md",
+           ".dev/implement/*/progress.md", ".dev/implement/*/ledger.md")
+ID = r"[0-9A-Za-z.-]+"
+
+
+def git(repo: Path, *args: str, data: bytes | None = None) -> subprocess.CompletedProcess:
+    return subprocess.run(["git", "-C", str(repo), *args], input=data, capture_output=True, check=False)
+
+
+def kind(repo: Path, sha: str | None) -> str:
+    """Object type of `sha` in `repo`: `tree`, another type, `missing`, or `none` when there is no id."""
+    if not sha:
+        return "none"
+    done = git(repo, "cat-file", "-t", sha)
+    return done.stdout.decode().strip() if done.returncode == 0 else "missing"
+
+
+def census(root: Path) -> list[dict]:
+    """One row per past task that reached a third attempt, read from the ledgers under `root`."""
+    rows = []
+    for led in sorted((p for g in LEDGERS for p in root.glob(g)), key=lambda p: p.as_posix()):
+        lines = led.read_text(errors="replace").splitlines()
+        pkg = led.parent
+        retries = pkg / "artifacts" / "retries" if "tasks" in led.relative_to(root).parts else pkg / "retries"
+        starts = [(i, m.group(1), m.group(2)) for i, line in enumerate(lines)
+                  if (m := re.match(rf"T({ID}): start sha=([0-9a-f]{{40}})", line))]
+        for i, line in enumerate(lines):
+            m = re.match(rf"T({ID}): retry n=3 step=open checkpoint=([0-9a-f]{{40}})", line)
+            before = [s for s in starts if m and s[1] == m.group(1) and s[0] < i]
+            if not before:
+                continue
+            tid, failed = m.group(1), m.group(2)
+            si, _, start = before[-1]
+            end = next((s[0] for s in starts if s[1] == tid and s[0] > i), len(lines))
+            own = [x for x in lines[si:end] if x.startswith(f"T{tid}: ")]
+            done = [x for x in own if x.startswith(f"T{tid}: complete ")]
+            found = re.search(r" files=(\S*)", done[-1]) if done else None
+            files = found.group(1).split(",") if found else []
+            # whole task id only: T1 must not match T10 or T1.2
+            named = re.compile(rf"(?<![0-9A-Za-z.-])T{re.escape(tid)}(?![0-9A-Za-z-]|\.[0-9A-Za-z])")
+            accepted = next((s[2] for s in starts if s[0] > si and s[1] != tid), None)
+            brief = retries / f"T{tid}_brief-3.md"
+            rows.append(dict(
+                pkg=pkg.name, task=tid, start=start, failed=failed, accepted=accepted,
+                start_t=kind(root, start), failed_t=kind(root, failed), accepted_t=kind(root, accepted),
+                halts=[h.group(1) for x in own if " halt " in x and (h := re.search(r"reason=(\S+)", x))],
+                ruling=any("Ruling" in x and "no Ruling recorded" not in x and named.search(x) for x in lines),
+                complete=bool(done), files=files,
+                src_code=any(f.endswith(CODE) and not f.startswith("tests/") for f in files),
+                tests=any(f.startswith("tests/") for f in files),
+                review2=(retries / f"T{tid}" / "review-2.md").exists(),
+                ac_block=brief.exists() and "Acceptance criteria:" in brief.read_text(errors="replace"),
+            ))
+    return rows
+
+
+def eligible(census_rows: list[dict]) -> list[dict]:
+    """Selection rule of specification section 5.5. It reads nothing about how many attempts a task needed."""
+    return [r for r in census_rows
+            if r["src_code"] and r["accepted_t"] == "tree" and r["tests"] and not r["halts"] and not r["ruling"]
+            and r["start_t"] == "tree" and r["failed_t"] == "tree"]
+
+
+def draw(rows: list[dict], seed: str, cap: int = 2) -> dict:
+    """Seeded order of the case ids, at most `cap` per package: 12 scored, 2 pilot, the rest reserve."""
+    package = {f"{r['pkg']}/T{r['task']}": r["pkg"] for r in rows}
+    taken: Counter = Counter()
+    order = []
+    for case_id in seeded(seed, package):
+        if taken[package[case_id]] < cap:
+            taken[package[case_id]] += 1
+            order.append(case_id)
+    if len(order) < 14:
+        raise ValueError(f"only {len(order)} cases remain after the cap of {cap} per package; 14 are needed")
+    return {"order": order, "scored": order[:12], "pilot": order[12:14], "reserve": order[14:]}
diff --git a/.dev/eval-workspaces/exp-subtract-first/conftest.py b/.dev/eval-workspaces/exp-subtract-first/conftest.py
new file mode 100644
index 000000000..907e74386
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/conftest.py
@@ -0,0 +1,6 @@
+"""Puts this folder on the import path so the tests can `import cases` and `import run`."""
+
+import sys
+from pathlib import Path
+
+sys.path.insert(0, str(Path(__file__).resolve().parent))
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
new file mode 100644
index 000000000..14d0735b9
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py
@@ -0,0 +1,103 @@
+"""Tests of cases.py and run.py. Every repository used here is a throwaway one under tmp_path."""
+
+import subprocess
+
+import cases
+import pytest
+
+DONE = "T{t}: complete verdict=compliant ac=T{t}.AC1 evidence=a.py:1 extras=lint:skip,typecheck:skip,test:pass files={f}"
+OPEN = "T{t}: retry n=3 step=open checkpoint={c} tier=x"
+
+
+def git(repo, *args):
+    done = subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True)
+    return done.stdout.strip()
+
+
+@pytest.fixture
+def repo(tmp_path):
+    path = tmp_path / "repo"
+    path.mkdir()
+    git(path, "init", "-q")
+    return path
+
+
+def tree(repo, name):
+    """Add one more file and return the id of the tree that now holds every file added so far."""
+    target = repo / name
+    target.parent.mkdir(parents=True, exist_ok=True)
+    target.write_text(name + "\n")
+    git(repo, "add", "-f", name)
+    return git(repo, "write-tree")
+
+
+def write(path, text):
+    path.parent.mkdir(parents=True, exist_ok=True)
+    path.write_text(text)
+    return path
+
+
+def row(pkg="p", task="1", **over):
+    base = dict(pkg=pkg, task=task, start="s", failed="f", accepted="a", start_t="tree", failed_t="tree",
+                accepted_t="tree", halts=[], ruling=False, complete=True, files=["src/a.py", "tests/test_a.py"],
+                src_code=True, tests=True, review2=True, ac_block=True)
+    return {**base, **over}
+
+
+def test_census_reads_third_attempts(repo):
+    s1, s2, c2, s3, c3, s4 = (tree(repo, f"f{i}") for i in range(6))
+    blob = git(repo, "hash-object", "-w", "f0")
+    gone = "0" * 39 + "1"
+    pkg = repo / ".dev/tasks/done/PKG-A"
+    write(pkg / "progress.md", "\n".join([
+        "# implement ledger",
+        f"T1: start sha={s1}", DONE.format(t=1, f="src/a.py"),
+        f"T2: start sha={s2}", OPEN.format(t=2, c=c2), DONE.format(t=2, f="src/a.py,tests/test_a.py"),
+        f"T3: start sha={s3}", OPEN.format(t=3, c=c3), "T3: halt review=3 reason=budget",
+        "T3: Ruling: accept T3 - why - cost",
+        f"T4: start sha={s4}",
+        f"T10: start sha={blob}", OPEN.format(t=10, c=gone), DONE.format(t=10, f="tests/test_b.py"),
+    ]) + "\n")
+    write(pkg / "artifacts/retries/T2/review-2.md", "x\n")
+    write(pkg / "artifacts/retries/T2_brief-3.md", "Acceptance criteria:\n- T2.AC1 x\nSteps:\n1. y\n")
+    assert cases.census(repo) == [
+        row("PKG-A", "2", start=s2, failed=c2, accepted=s3),
+        row("PKG-A", "3", start=s3, failed=c3, accepted=s4, halts=["budget"], ruling=True, complete=False,
+            files=[], src_code=False, tests=False, review2=False, ac_block=False),
+        row("PKG-A", "10", start=blob, failed=gone, accepted=None, start_t="blob", failed_t="missing",
+            accepted_t="none", files=["tests/test_b.py"], src_code=False, review2=False, ac_block=False),
+    ]
+
+
+def test_census_ruling_is_for_the_whole_task_id(repo):
+    s1, c1, s10, c10 = (tree(repo, f"f{i}") for i in range(4))
+    write(repo / ".dev/implement/x-1/ledger.md", "\n".join([
+        f"T1: start sha={s1}", OPEN.format(t=1, c=c1), "note for T1: no Ruling recorded",
+        f"T10: start sha={s10}", OPEN.format(t=10, c=c10), "T10: Ruling: accept T10 - why - cost",
+    ]) + "\n")
+    assert {r["task"]: r["ruling"] for r in cases.census(repo)} == {"1": False, "10": True}
+
+
+def test_eligible_applies_the_four_conditions():
+    keep = [row(task="1"), row(task="2", review2=False, ac_block=False, complete=False)]
+    drop = [row(task="3", src_code=False), row(task="4", halts=["budget"]), row(task="5", ruling=True),
+            row(task="6", start_t="missing"), row(task="7", failed_t="missing"),
+            row(task="8", accepted_t="none"), row(task="9", tests=False)]
+    assert cases.eligible(keep + drop) == keep
+
+
+def test_draw_caps_per_package_and_is_seeded():
+    rows = [row(f"p{i}", "1") for i in range(15)] + [row("p0", "2"), row("p0", "3")]
+    one = cases.draw(rows, "seed-a")
+    assert one == cases.draw(rows, "seed-a")
+    assert one["order"] != cases.draw(rows, "seed-b")["order"]
+    assert sum(i.startswith("p0/") for i in one["order"]) == 2
+    assert (len(one["scored"]), len(one["pilot"]), len(one["reserve"])) == (12, 2, 2)
+    assert one["scored"] + one["pilot"] + one["reserve"] == one["order"]
+    assert len(set(one["order"])) == 16
+
+
+def test_draw_needs_fourteen_cases():
+    rows = [row(f"p{i}", "1") for i in range(12)] + [row("p0", str(t)) for t in range(2, 6)]
+    with pytest.raises(ValueError, match="13"):
+        cases.draw(rows, "seed-a")
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-green.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-green.log
new file mode 100644
index 000000000..175f91fa4
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-green.log
@@ -0,0 +1,2 @@
+.....                                                                    [100%]
+5 passed in 2.10s
diff --git a/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-red.log b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-red.log
new file mode 100644
index 000000000..b2dc2fcfe
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-buildSubIssue188-20261225-162822/artifacts/t1-red.log
@@ -0,0 +1,34 @@
+FFFFF                                                                    [100%]
+=================================== FAILURES ===================================
+_______________________ test_census_reads_third_attempts _______________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:63: in test_census_reads_third_attempts
+    assert cases.census(repo) == [
+           ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'census'
+_________________ test_census_ruling_is_for_the_whole_task_id __________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:78: in test_census_ruling_is_for_the_whole_task_id
+    assert {r["task"]: r["ruling"] for r in cases.census(repo)} == {"1": False, "10": True}
+                                            ^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'census'
+__________________ test_eligible_applies_the_four_conditions ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:86: in test_eligible_applies_the_four_conditions
+    assert cases.eligible(keep + drop) == keep
+           ^^^^^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'eligible'
+___________________ test_draw_caps_per_package_and_is_seeded ___________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:91: in test_draw_caps_per_package_and_is_seeded
+    one = cases.draw(rows, "seed-a")
+          ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'draw'
+________________________ test_draw_needs_fourteen_cases ________________________
+.dev/eval-workspaces/exp-subtract-first/tests/test_cases.py:103: in test_draw_needs_fourteen_cases
+    cases.draw(rows, "seed-a")
+    ^^^^^^^^^^
+E   AttributeError: module 'cases' has no attribute 'draw'
+=========================== short test summary info ============================
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_census_reads_third_attempts
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_census_ruling_is_for_the_whole_task_id
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_eligible_applies_the_four_conditions
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_draw_caps_per_package_and_is_seeded
+FAILED .dev/eval-workspaces/exp-subtract-first/tests/test_cases.py::test_draw_needs_fourteen_cases
+5 failed in 0.35s

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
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
