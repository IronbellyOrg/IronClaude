aa40fb592d358f5ea3b22b8d59def75349b35dfa

Review one task for spec compliance.

Task brief: ## Task 3: Add the prompt `fixer.md` and the step `repair`, and save the files again

Depends on: Task 2

In `X`: add `prompts/fixer.md`, the functions `repair(run)` and `save_final(run)` in `sides.py`, `"repair"` after `"review"` in `STEPS_A` and in `STEP`.

`save_final(run)` takes the second half of `execute` (lines 642 to 658): it removes `final/` and `deleted.json` of the saved folder when they exist, exports the start archive on each call into a new `tempfile.mkdtemp` folder under `run["home"]` (F2), takes the added lines and characters again from that fresh copy and `start`, saves what differs from that copy as today (links as links, executable bits kept, known secrets replaced) and writes `deleted.json`. `execute` calls it at its end.

`fixer.md` also holds the file rules of `prompts/executor.md`, word for word: scratch files go to TMPDIR and never to `/tmp`, and `.replay/` is left alone.

`repair(run)` does nothing after a passing review or outside the limit. Otherwise it sets `run["repair"]` and asks the seat `fixer` once, tools `default`, in the executor's folder, with `fixer.md` filled with the side's own brief (`run["brief"]`, which holds the rulings block on side B only) and the blocking finding lines word for word. Then it calls `save_final`, then asks the reviewer once more with a prompt built as in Task 2 and saves the answer as `review-3b.md`. The second review starts nothing. The fixer's prompt is saved as `fixer.md` in the saved folder before the call, so a limit still leaves it there.

Acceptance criteria:
T3.AC1 (Q3) Written at the start of this task, before the step `repair` exists, and seen to fail: the tokens and seconds of the review, the fixer and the second review are in the side's totals (compare a run with and without a repair).
T3.AC2 6 fault families: no fixer call. 3 files named by findings: no fixer call. 5 families and 2 files: exactly one fixer call and exactly one more reviewer call. On side A and on side B; the third case is seen to fail first.
T3.AC3 (Q5) On side A and on side B, after a failed second review: no further call of any seat, state `valid`, empty `reason`, no `accepted` field, and the reviewer was called twice with the failing answer saved as `review-3b.md`.
T3.AC4 The fixer's input holds the rulings block on side B and not on side A, and the blocking finding lines word for word on both.
T3.AC5 After a repair: a file the fixer changed is in `final/` with the fixer's content; a file of the start tree that the fixer deleted is in `deleted.json`; a file the executor created and the fixer deleted, and a file the fixer set back to its start content, are not in `final/`; a new link the fixer leaves alone is saved once and raises nothing.
T3.AC6 After a repair `added` equals the count of the fixer's files, not of the executor's (a test where the two differ).
T3.AC7 A test in which the fixer stand-in also changes a file in the first export of the start archive, found under `run["home"]`: the second save still counts and saves against the start archive.
T3.AC8 The prompt the fixer receives holds the scratch-file rule and the `.replay/` rule of `prompts/executor.md`.
T3.AC9 A fixer limit ends the side "not accepted" with `repair` true.
T3.AC10 The fixer runs in the seat `fixer` with the id `claude-sonnet-5-6`.
T3.AC11 (Q4) With the stand-in, the spec of each of the two reviewer calls holds the `model` and `limits` of the seat `reviewer`, and the spec of the fixer call those of the seat `fixer`.
T3.AC12 The existing tests of the saved files (executable bit, links, redaction) pass.
T3.AC13 `./artifacts/t3-red.md` and `./artifacts/t3-green.md`.
Global constraints: ## Constraints

- No real or scored run of the executor seat starts before the owner has ruled on the security comment 5064062947. The fixer has the same tools, so the same holds for the fixer seat. This plan starts no model at all: every test uses the stand-in `Models` of `X/tests/test_sides.py`.
- Line limit: the code files of `X` (the `.py` files directly in it, tests not counted, `wc -l`) stay at or under 2,450. Today: 1,969. The owner's earlier number was 2,000. Basis of the change: owner, chat, 2026-12-27: "have that agent invoke /sc:decide to make the decisions"; Decide result `.dev/decide/20261227T062024Z-1670-owner-queue/result.json`, question q05: "Raise the limit to 2,450 and finish the experiment with nothing cut." The same file says the owner has to approve a new number; approving this plan confirms it.
- Stop rule: no task starts before this plan is approved and `./artifacts/owner-line-answer.md` holds the owner's words and the Decide result named above. A task that would take the count past 2,450 stops and reports the count; it cuts no code on its own.
- Experiment only: nothing outside `X` and this package changes. No installed command, skill, agent or hook changes, no file under `src/`. Tests run only in throwaway repositories.
- Model rules of the experiment: no GLM 5.4; no large model in two seats; seat ids are those of `PLAN.md` and this plan changes none.
- The in-run review decides only whether the repair runs; it never sets `accepted`. A turn or time limit of the reviewer or the fixer is a different thing: like every seat's limit it ends the side "not accepted" (`X/sides.py` lines 454 to 456), and that is intended. There is never a second repair and never a fourth or fifth attempt.
- Every test is written first and seen to fail; the failing run is kept as a Markdown summary under `./artifacts/`.
- Regression gate before the one change record: `uv run pytest X/ -q`, `make lint`, `make verify-sync`, and the full `make test` once. The change record ends with "Refs IronbellyOrg/IronClaude#1670 (part 05)" and uses no closing word.
- Carried to later plans, not built here: part 06 gets the acceptance check, with its own failing-first test, "the runner asks the stop test after each judged pair and starts no further side when PASS is out of reach" (also on the check list of part 08); part 07 gets "one Makefile target for the experiment's tests before the freeze".
- Line budget (parts 05 to 07): 1,969 today, estimated 395 more (part 05 115, part 06 200, part 07 80), about 2,364, about 86 spare. The estimates are not measured.
- Base: line numbers below are those of commit 2372f7e0f1, except the `run.py:437` citations, which are those of the base. The follow-up fix (commit 745b49a09d, pull request 1967) added lines to `sides.py`, `run.py` and `tests/test_sides.py`, so find each place by name. This plan is built on a base that holds that commit.
Start sha: aa40fb592d358f5ea3b22b8d59def75349b35dfa
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/exp-subtract-first/prompts/fixer.md b/.dev/eval-workspaces/exp-subtract-first/prompts/fixer.md
new file mode 100644
index 0000000000..fafc7f72cc
--- /dev/null
+++ b/.dev/eval-workspaces/exp-subtract-first/prompts/fixer.md
@@ -0,0 +1,15 @@
+A review of the change in the folder you stand in found the faults listed below. Repair those faults in this folder,
+and nothing else. The change was made from the brief below.
+
+The folder `.replay/` holds read-only records of earlier attempts. The brief may cite them. They are not part of
+the work: do not change them and do not add to them.
+
+Keep scratch files in the folder that the variable `TMPDIR` names, never in `/tmp`.
+
+## The brief
+
+{brief}
+
+## The faults
+
+{findings}
diff --git a/.dev/eval-workspaces/exp-subtract-first/sides.py b/.dev/eval-workspaces/exp-subtract-first/sides.py
index c406915024..63c87eace0 100644
--- a/.dev/eval-workspaces/exp-subtract-first/sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/sides.py
@@ -8,6 +8,7 @@ import os
 import re
 import shutil
 import signal
+import tempfile
 import time
 from pathlib import Path
 
@@ -406,7 +407,7 @@ def call_model(process_cls=CleanProcess, **spec) -> dict:
     return call_models([spec], process_cls)[0]
 
 
-STEPS_A = ["advise", "pick", "brief", "execute", "review"]
+STEPS_A = ["advise", "pick", "brief", "execute", "review", "repair"]
 STEPS_B = ["remove_first"] + STEPS_A
 JUNK = (".replay", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules", ".tox")
 EXCLUDE = [pattern for name in JUNK for pattern in (f"{name}/**", f"**/{name}/**")] + ["*.pyc", "**/*.pyc", ".replay", *run.PAST]
@@ -641,8 +642,18 @@ def execute(run: dict) -> None:
     start = cases.export(*archive(run, "start"), home / "start")
     replay(run, start)
     ask(run, ("executor", "executor", prompt("executor", run["guard"], brief=run["brief"]), "default", start))
-    # no version-control command runs inside the folder the executor wrote to: the count compares two folders
-    base = cases.export(*archive(run, "start"), home / "base")
+    save_final(run)
+
+
+def save_final(run: dict) -> None:
+    """Count and save what the start folder holds against the start tree: after the executor, and after a repair."""
+    home, saved = run["home"], run["saved"]
+    start = home / "start"
+    shutil.rmtree(saved / "final", ignore_errors=True)
+    (saved / "deleted.json").unlink(missing_ok=True)
+    # no version-control command runs inside the folder a model wrote to: the count compares two folders,
+    # and the other one is exported here each time, so no model has had the chance to write into it
+    base = cases.export(*archive(run, "start"), Path(tempfile.mkdtemp(dir=home)))
     run["added"] = {key: size.added_lines(base, start, EXCLUDE)[key] for key in ("total", "code", "tests", "chars")}
     before, after, secrets = files(base), files(start), known_secrets({})
     run["changed"] = sorted(set(before) - set(after))  # and, below, every file that was created or changed
@@ -699,8 +710,20 @@ def review(run: dict) -> None:
         atomic_write(run["saved"] / "review-reason.txt", reason + "\n")
 
 
+def repair(run: dict) -> None:
+    """At most one repair of a failed review within the limit, then one more review, which starts nothing."""
+    if not run["findings"]:
+        return
+    text = prompt("fixer", run["guard"], brief=run["brief"], findings="\n".join(run["findings"]))
+    atomic_write(run["saved"] / "fixer.md", text)  # before the call: a limit still leaves it there
+    run["repair"] = True
+    ask(run, ("fixer", "fixer", text, "default", run["home"] / "start"))
+    save_final(run)
+    reviewed(run, "review-3b.md")
+
+
 STEP = {"remove_first": remove_first, "advise": advise, "pick": pick, "brief": brief, "execute": execute,
-        "review": review}
+        "review": review, "repair": repair}
 
 
 def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work: Path, code: str) -> dict:
@@ -709,7 +732,7 @@ def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work:
     `frozen/snapshots.json`) and `inputs` (the result of `cases.inputs`)."""
     settings, guard = seats(plan), InputGuard()
     run = {"case": case, "ids": settings["seats"], "limits": settings["limits"], "guard": guard, "folder": folder,
-           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [],
+           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [], "repair": False,
            "numbers": criteria_ids(case["inputs"]["criteria"]), "goal": goal(folder, case["id"], guard) if side == "B" else ""}
     record: dict = {"case": case["id"], "side": side, "repeat": repeat, "state": "valid", "reason": ""}
     try:
@@ -730,6 +753,8 @@ def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work:
     finally:
         shutil.rmtree(run["home"], ignore_errors=True)
     calls = run["calls"]
+    if record["state"] == "valid":
+        record["repair"] = run["repair"]
     record["calls"] = [{key: call[key] for key in ("role", "requested", "served", "tokens", "partial", "seconds")
                         if key != "tokens" or call["tokens"]} for call in calls]
     record["served"] = [call["served"] for call in calls if call["served"]]
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
index def7cb7a9a..b7dd24858d 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
@@ -2,9 +2,12 @@
 
 # ruff: noqa: F811 (made and parent are fixtures of test_sides, imported by name)
 
+import json
+import os
+
 import pytest
 import sides
-from test_sides import Models, made, parent, put, side  # noqa: F401  (made and parent are fixtures)
+from test_sides import PLAN, TOKENS, Models, deliver, made, parent, put, side  # noqa: F401  (made and parent are fixtures)
 
 
 def finding(n=1, family="f", at="src/new.py:1"):
@@ -77,3 +80,93 @@ def test_a_failed_review_outside_the_limit_saves_its_reason_and_leaves_the_resul
     assert (got["state"], got["reason"]) == ("valid", "") and "accepted" not in got
     assert models.roles[-1] == ["reviewer"] and (saved(made) / "review-3.md").read_text() == "the change is fine"
     assert (saved(made) / "review-reason.txt").read_text().strip()
+
+
+# ---- the one repair
+
+
+def repaired(made, monkeypatch, which="A", code="c0de", **answers):
+    """A side whose first review fails within the limit."""
+    answers.setdefault("reviewer", [failed(finding()), "verdict: pass"])
+    answers.setdefault("fixer", "done")
+    return side(made, monkeypatch, which, code=code, **answers)
+
+
+def test_the_review_the_fix_and_the_second_review_are_in_the_totals(made, monkeypatch):
+    with_repair = repaired(made, monkeypatch)[0]
+    without = side(made, monkeypatch, code="c0df")[0]
+    assert with_repair["tokens"] == {kind: without["tokens"][kind] + 2 * n for kind, n in TOKENS.items()}
+    assert with_repair["seconds"] == without["seconds"] + 2 * 1.25
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+@pytest.mark.parametrize("lines", [[finding(n, f"f{n}") for n in range(6)], [finding(n, "f", f"src/{n}.py:1") for n in range(3)]],
+                         ids=["six families", "three files"])
+def test_a_review_past_the_limit_starts_no_fixer(made, monkeypatch, which, lines):
+    models = side(made, monkeypatch, which, reviewer=failed(*lines))[1]
+    assert not calls(models, "fixer") and len(calls(models, "reviewer")) == 1
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+def test_a_review_within_the_limit_starts_one_fixer_and_one_more_review(made, monkeypatch, which):
+    lines = [finding(n, f"f{n}", f"src/{n % 2}.py:{n}") for n in range(5)]
+    got, models = repaired(made, monkeypatch, which, reviewer=[failed(*lines), "verdict: pass"])
+    assert models.roles[-4:] == [["executor"], ["reviewer"], ["fixer"], ["reviewer"]] and got["repair"] is True
+    spec = calls(models, "fixer")[0]
+    assert (spec["tools"], spec["cwd"]) == ("default", made[2] / "xsf-c0de/start")
+    assert ("RULINGS" in spec["prompt"]) is (which == "B") and all(line in spec["prompt"] for line in lines)
+    rules = (sides.HERE / "prompts/executor.md").read_text().split("\n\n", 1)[1].replace("\n\n{brief}\n", "")
+    assert rules in spec["prompt"] and "TMPDIR" in rules and ".replay/" in rules
+    assert (saved(made) / "fixer.md").read_text() == spec["prompt"]
+    assert (saved(made) / "review-3b.md").read_text() == "verdict: pass"
+
+
+def test_the_repair_calls_use_the_seats_and_limits_of_the_plan(made, monkeypatch):
+    models = repaired(made, monkeypatch)[1]
+    for spec in calls(models, "reviewer"):
+        assert (spec["model"], spec["limits"]) == ("m-rev", PLAN["limits"]["reviewer"])
+    spec = calls(models, "fixer")[0]
+    assert (spec["model"], spec["limits"]) == ("m-exec", PLAN["limits"]["fixer"])
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+def test_a_failed_second_review_starts_nothing_more_and_leaves_the_result_open(made, monkeypatch, which):
+    again = failed(finding(2))
+    got, models = repaired(made, monkeypatch, which, reviewer=[failed(finding()), again])
+    assert models.roles[-2:] == [["fixer"], ["reviewer"]] and len(calls(models, "reviewer")) == 2
+    assert (got["state"], got["reason"]) == ("valid", "") and "accepted" not in got
+    assert (saved(made) / "review-3b.md").read_text() == again
+
+
+def fix(spec):
+    """The fixer's stand-in: it changes, deletes and restores files, and writes into the first copy it can find."""
+    cwd = spec["cwd"]
+    put(cwd / "src/a.py", "def a():\n    return 9\n")
+    (cwd / "keep.txt").unlink()
+    (cwd / "src/new.py").unlink()
+    put(cwd / "gone.txt", "g\n")
+    for other in cwd.parent.iterdir():  # a copy of the start tree a model could reach
+        if other != cwd and (other / "src/a.py").is_file():
+            put(other / "src/a.py", "def a():\n    return 9\n")
+    return "done"
+
+
+def with_link(spec):
+    deliver(spec)
+    os.symlink("keep.txt", spec["cwd"] / "link")
+    return "done"
+
+
+def test_the_saved_files_and_the_size_are_those_after_the_repair(made, monkeypatch):
+    got = repaired(made, monkeypatch, executor=with_link, fixer=fix)[0]
+    final = saved(made) / "final"
+    assert sorted(p.relative_to(final).as_posix() for p in final.rglob("*") if p.is_symlink() or p.is_file()) == ["link", "src/a.py"]
+    assert (final / "src/a.py").read_text() == "def a():\n    return 9\n" and os.readlink(final / "link") == "keep.txt"
+    assert json.loads((saved(made) / "deleted.json").read_text()) == ["keep.txt"]
+    assert got["added"]["total"] == 2 and got["state"] == "valid"  # the changed line and the link, not the executor's 3
+
+
+def test_a_fixer_limit_ends_the_side_and_still_says_a_repair_ran(made, monkeypatch):
+    got = repaired(made, monkeypatch, fixer={"limit": "turns"})[0]
+    assert (got["accepted"], got["reason"], got["repair"]) == (False, "limit: fixer turns", True)
+    assert side(made, monkeypatch, code="c0df")[0]["repair"] is False
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
index 16d5181934..57f84caa8f 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
@@ -148,7 +148,7 @@ def test_the_passages_equal_the_cited_lines_of_todays_rules():
 
 def test_no_prompt_or_passage_names_a_model_this_checkout_a_side_or_the_experiment():
     files = sorted((run.HERE / "prompts").glob("*.md")) + sorted((run.HERE / "frozen/passages").glob("*.md"))
-    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "helper.md", "review.md", *PASSAGES]
+    assert [p.name for p in files] == ["adviser.md", "brief.md", "executor.md", "fixer.md", "helper.md", "review.md", *PASSAGES]
     for path in files:
         text = path.read_text()
         assert not [w for w in ("claude-", "gpt-", "qwen", "muse-", "side a", "side b", "experiment", str(past.ROOT))
@@ -681,7 +681,7 @@ def side(made, monkeypatch, which="A", models=None, code="c0de", **answers):
 
 
 def test_the_steps_of_side_b_are_those_of_side_a_after_the_removal_helper(made, monkeypatch):
-    assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
+    assert sides.STEPS_A == ["advise", "pick", "brief", "execute", "review", "repair"] and sides.STEPS_B == ["remove_first"] + sides.STEPS_A
     assert side(made, monkeypatch, "A")[1].roles == [["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]
     assert side(made, monkeypatch, "B", code="c0df")[1].roles == [["helper"], ["adviser_a", "adviser_b"], ["executor"], ["reviewer"]]
 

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
