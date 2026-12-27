db797f1b22bf56946d37c6ae4300a4e86ddb18a6

Review one task for spec compliance.

Task brief: ## Task 4: Record the repair, the fixer's input and the removed parts that came back

Depends on: Task 3

In `X/sides.py`:
- `remove_first` keeps in `run["removed"]`, for every block ruled `remove` or `undo` that is not a removed-lines block, its path (without a trailing tab) and the lines `<first>` to `<last>` of that file in the failed tree, read there before `execute` deletes the folder.
- A function `came_back(run)` counts the entries whose consecutive lines occur more often in the file of that path in the executor's folder `start` than in the file of that path in the starting files. For these it exports the start archive itself, after the last model call, into a new folder made with `tempfile.mkdtemp` under `run["home"]`, never into `base` or another folder a model could write (Q1). The count is 0 when `run["calls"]` holds no `executor` call. A block of blank lines only is never counted. Entries of one file with the same lines count at most as often as that file holds more copies than the starting file. A missing file, a path that is a link or that resolves outside its folder counts as no occurrence; bytes that are not text are read with replacement.
- `run_side` (line 664) calls it in the `finally` block before the work folder is removed (line 689), so a limit of the executor or a later seat still gets a count; the removal sits in its own `finally` around this call, so a failing count never stops it (Q1).
- On every valid line of both sides: `repair` (true exactly when a fixer call started, else false). When true: `fixer` with `rulings_block` (true or false), `findings` (the number of lines given) and `sha256` of the saved fixer prompt. On every valid side B line, early exits included: `rulings.came_back`. A broken line carries none of these three.
- `X/score.py` is not changed: `checked` (line 82) rejects no extra field and `run_row` (lines 280 to 292) already reads `repair` and `rulings.came_back`.
- `X/PLAN.md` lines 106 to 107 describe `repair`, `fixer` and `came_back` as built.

Acceptance criteria, each with a test in `X/tests/test_repair.py` seen to fail first:
- A valid line of a run with a repair has `repair` true and `fixer.rulings_block` true on side B and false on side A; without a repair `repair` is false and `fixer` absent.
- `came_back` is 0 when nothing removed is back; 1 when the fixer writes one removed block back; 1 when the executor itself writes it back and no repair runs; 0 for a removed one-line block whose line already stood elsewhere in the starting file and was not added again; a `replace` block is not counted; two removed blocks with the same lines and one copy written back count 1; a removed new file that stays absent counts 0. At an executor limit (Q1): a removed block whose lines already stand in the starting file counts 0, and one the executor wrote back before the limit counts 1.
- Early exits of side B (rulings refused, dispute, advice rejected, a limit) carry `came_back`; a broken line carries neither field.
- `score.checked` accepts the line and `run.py report` shows whether a repair ran and "came back M".
- `./artifacts/t4-red.md` and `./artifacts/t4-green.md`.
- Start state: none, launch path unchanged: .dev/eval-workspaces/exp-subtract-first/run.py:437Acceptance criteria:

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
Start sha: db797f1b22bf56946d37c6ae4300a4e86ddb18a6
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/exp-subtract-first/PLAN.md b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
index 5308aaf982..7cda158c62 100644
--- a/.dev/eval-workspaces/exp-subtract-first/PLAN.md
+++ b/.dev/eval-workspaces/exp-subtract-first/PLAN.md
@@ -104,7 +104,10 @@ puts it in the case's place and a second entry replaces it.
   `limit: <role> time (tokens partial)`. Such a run is "not accepted": its `accepted` is false and its `added`
   numbers are all 0.
 - On a side B line `rulings` holds `not_keep`, the number of accepted rulings whose word is not `keep`. Part 05 adds
-  `came_back` and the field `repair` (true exactly when a fixer call ran).
+  `came_back` (removed parts, ruled `remove` or `undo`, that the final files hold again), early exits included.
+- On every valid line of either side `repair` is true exactly when a fixer call started; then `fixer` holds
+  `rulings_block` (true or false), `findings` (the number of finding lines given) and `sha256` of the fixer's prompt.
+  A broken line carries none of `repair`, `fixer` and `came_back`.
 - A broken line has `state` `broken`, no `accepted` and no `added`. Its `reason` is `<cause>: <detail>` with the
   cause exactly one of `served-model`, `outside-read`, `service-error`, `no-tokens`. Its `tokens` object is present
   only when every call of the run reported tokens, and is otherwise left out (the scorer counts an absent kind as
diff --git a/.dev/eval-workspaces/exp-subtract-first/sides.py b/.dev/eval-workspaces/exp-subtract-first/sides.py
index 63c87eace0..4959898d61 100644
--- a/.dev/eval-workspaces/exp-subtract-first/sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/sides.py
@@ -3,6 +3,7 @@
 Every seat (the job a model holds) and every limit is a setting of PLAN.md: this file names no model.
 """
 
+import hashlib
 import json
 import os
 import re
@@ -10,6 +11,7 @@ import shutil
 import signal
 import tempfile
 import time
+from collections import Counter
 from pathlib import Path
 
 import cases
@@ -507,6 +509,45 @@ def rulings(answer: str, count: int, numbers: list[str]) -> tuple[list[str], lis
     return lines, refused
 
 
+def read_lines(folder: Path, name: str) -> list[str]:
+    """The lines of a regular file of a folder a model may have written to; none for a link, a path that leads out
+    of the folder or a file that is not there."""
+    path = folder / name
+    if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(folder.resolve()):
+        return []
+    lines = path.read_bytes().decode(errors="replace").split("\n")  # as git counts: a form feed ends no line
+    return [line.removesuffix("\r") for line in lines[:-1] + ([lines[-1]] if lines[-1] else [])]
+
+
+def removed_parts(failed: Path, listed: list[str], ruled: list[str]) -> list[tuple[str, tuple[str, ...]]]:
+    """(file, lines in the failed tree) of every block ruled `remove` or `undo` that names lines of that tree."""
+    parts = []
+    for line in ruled:
+        number, word = re.match(r"B(\d+)\b\s*([^\s|]*)", line).groups()
+        block = listed[int(number) - 1]
+        if word in ("remove", "undo") and not block.endswith("(removed lines, old file)"):
+            name, _, span = block.rpartition(":")
+            first, last = map(int, span.split("-"))
+            parts.append((name.rstrip("\t"), tuple(read_lines(failed, name.rstrip("\t"))[first - 1:last])))
+    return parts
+
+
+def came_back(run: dict) -> int:
+    """How many removed parts the executor's folder holds again: more copies of their lines, one after the other,
+    than the starting file holds. Blank lines alone never count."""
+    if not any(call["role"] == "executor" for call in run["calls"]):
+        return 0
+    base = cases.export(*archive(run, "start"), Path(tempfile.mkdtemp(dir=run["home"])))  # no model has seen it
+    total = 0
+    for (name, block), ruled in Counter(run["removed"]).items():
+        if not any(line.strip() for line in block):
+            continue
+        now, before = (sum(tuple(lines[n:n + len(block)]) == block for n in range(len(lines)))
+                       for lines in (read_lines(run["home"] / "start", name), read_lines(base, name)))
+        total += max(0, min(ruled, now - before))
+    return total
+
+
 def remove_first(run: dict) -> None:
     failed, given = run["home"] / "failed", run["case"]["inputs"]
     listed = blocks(failed, archive(run, "start")[1], archive(run, "failed")[1])
@@ -524,6 +565,7 @@ def remove_first(run: dict) -> None:
         if not refused:
             run["rulings"] = [f"{line} | block {listed[int(line.split()[0][1:]) - 1]}" for line in lines]
             atomic_write(run["saved"] / "rulings.txt", "\n".join(run["rulings"]) + "\n")  # later calls have no block list
+            run["removed"] = removed_parts(failed, listed, lines)  # read now: the executor step deletes this folder
             return
     raise Halt("rulings")
 
@@ -716,7 +758,8 @@ def repair(run: dict) -> None:
         return
     text = prompt("fixer", run["guard"], brief=run["brief"], findings="\n".join(run["findings"]))
     atomic_write(run["saved"] / "fixer.md", text)  # before the call: a limit still leaves it there
-    run["repair"] = True
+    run["fixer"] = {"rulings_block": bool(run["rulings"]), "findings": len(run["findings"]),
+                    "sha256": hashlib.sha256((run["saved"] / "fixer.md").read_bytes()).hexdigest()}
     ask(run, ("fixer", "fixer", text, "default", run["home"] / "start"))
     save_final(run)
     reviewed(run, "review-3b.md")
@@ -732,7 +775,7 @@ def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work:
     `frozen/snapshots.json`) and `inputs` (the result of `cases.inputs`)."""
     settings, guard = seats(plan), InputGuard()
     run = {"case": case, "ids": settings["seats"], "limits": settings["limits"], "guard": guard, "folder": folder,
-           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [], "repair": False,
+           "home": work / f"xsf-{code}", "saved": folder / "private/runs" / code, "calls": [], "rulings": [], "removed": [],
            "numbers": criteria_ids(case["inputs"]["criteria"]), "goal": goal(folder, case["id"], guard) if side == "B" else ""}
     record: dict = {"case": case["id"], "side": side, "repeat": repeat, "state": "valid", "reason": ""}
     try:
@@ -751,10 +794,15 @@ def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work:
         else:
             record.update(accepted=False, added=dict.fromkeys(("total", "code", "tests", "chars"), 0))
     finally:
-        shutil.rmtree(run["home"], ignore_errors=True)
+        try:
+            back = came_back(run) if side == "B" and record["state"] == "valid" else 0
+        finally:
+            shutil.rmtree(run["home"], ignore_errors=True)
     calls = run["calls"]
     if record["state"] == "valid":
-        record["repair"] = run["repair"]
+        record["repair"] = "fixer" in run  # true exactly when a fixer call started
+        if record["repair"]:
+            record["fixer"] = run["fixer"]
     record["calls"] = [{key: call[key] for key in ("role", "requested", "served", "tokens", "partial", "seconds")
                         if key != "tokens" or call["tokens"]} for call in calls]
     record["served"] = [call["served"] for call in calls if call["served"]]
@@ -763,4 +811,6 @@ def run_side(case: dict, side: str, repeat: int, plan: dict, folder: Path, work:
     record["seconds"] = round(sum(call["seconds"] for call in calls), 3)
     if side == "B":
         record["rulings"] = {"not_keep": sum(not re.match(r"B\d+\s+keep\b", line) for line in run["rulings"])}
+        if record["state"] == "valid":
+            record["rulings"]["came_back"] = back
     return record
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
index b7dd24858d..c3a855d4c8 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
@@ -2,12 +2,14 @@
 
 # ruff: noqa: F811 (made and parent are fixtures of test_sides, imported by name)
 
+import hashlib
 import json
 import os
 
 import pytest
+import score
 import sides
-from test_sides import PLAN, TOKENS, Models, deliver, made, parent, put, side  # noqa: F401  (made and parent are fixtures)
+from test_sides import PLAN, TOKENS, Models, deliver, made, parent, put, rule, side  # noqa: F401  (made and parent are fixtures)
 
 
 def finding(n=1, family="f", at="src/new.py:1"):
@@ -170,3 +172,89 @@ def test_a_fixer_limit_ends_the_side_and_still_says_a_repair_ran(made, monkeypat
     got = repaired(made, monkeypatch, fixer={"limit": "turns"})[0]
     assert (got["accepted"], got["reason"], got["repair"]) == (False, "limit: fixer turns", True)
     assert side(made, monkeypatch, code="c0df")[0]["repair"] is False
+
+
+# ---- the record of the run
+
+
+def removing(spec):
+    return rule(spec, "remove | nothing needs it")
+
+
+def bring_back(spec):
+    put(spec["cwd"] / "src/extra.py", "EXTRA = 1\n")
+    return "done"
+
+
+def writes_it_back(spec):
+    deliver(spec)
+    return bring_back(spec)
+
+
+@pytest.mark.parametrize("which", ["A", "B"])
+def test_a_valid_line_says_whether_a_repair_ran_and_what_the_fixer_got(made, monkeypatch, which):
+    got = repaired(made, monkeypatch, which)[0]
+    digest = hashlib.sha256((saved(made) / "fixer.md").read_bytes()).hexdigest()
+    assert got["repair"] is True and got["fixer"] == {"rulings_block": which == "B", "findings": 1, "sha256": digest}
+    plain = side(made, monkeypatch, which, code="c0df")[0]
+    assert plain["repair"] is False and "fixer" not in plain
+    score.checked({**got, "accepted": True}, ["PKG/T1"])
+    row = score.run_row({**got, "accepted": True})
+    assert row[-2] == "yes" and row[-1] == ("not keep 0, came back 0" if which == "B" else "-")
+
+
+@pytest.mark.parametrize("answers, back", [
+    ({}, 0),
+    ({"reviewer": [failed(finding()), "verdict: pass"], "fixer": bring_back}, 1),
+    ({"executor": writes_it_back}, 1),
+    ({"executor": lambda spec: (bring_back(spec), {"limit": "turns"})[1]}, 1),
+    ({"executor": {"limit": "turns"}}, 0),
+    ({"helper": lambda spec: rule(spec, "replace | smaller: x"), "executor": writes_it_back}, 0),
+], ids=["nothing back", "the fixer", "the executor", "back before a limit", "a limit", "replace"])
+def test_side_b_counts_the_removed_parts_that_came_back(made, monkeypatch, answers, back):
+    got = side(made, monkeypatch, "B", **{"helper": removing, **answers})[0]
+    assert got["state"] == "valid" and got["rulings"]["came_back"] == back
+
+
+@pytest.mark.parametrize("answers", [{"helper": "none"}, {"adviser_a": "none", "adviser_b": "none", "adviser_c": "none"},
+                                     {"adviser_b": "outcome: dispute\ndispute: C2\nC1 x\nC2 y\ndiffers-by: d\n1. s\n"}],
+                         ids=["rulings refused", "advice rejected", "dispute"])
+def test_an_early_exit_of_side_b_carries_the_count(made, monkeypatch, answers):
+    got = side(made, monkeypatch, "B", **answers)[0]
+    assert got["state"] == "valid" and got["accepted"] is False and got["repair"] is False
+    assert got["rulings"]["came_back"] == 0
+
+
+def test_a_broken_line_carries_none_of_the_new_fields(made, monkeypatch):
+    got = repaired(made, monkeypatch, "B", fixer={"broken": ("gateway", "gone")})[0]
+    assert got["state"] == "broken" and "repair" not in got and "fixer" not in got and "came_back" not in got["rulings"]
+
+
+@pytest.mark.parametrize("start, now, removed, back", [
+    ("x\n", "x\n", ["x"], 0),
+    ("x\n", "x\ny\nx\n", ["x"], 1),
+    ("a\n", "a\nx\n", ["x", "x"], 1),
+    ("a\n", "x\na\nx\n", ["x", "x"], 2),
+    ("a\n", "a\n\n\n", [""], 0),
+    ("a\n", None, ["x"], 0),
+], ids=["stood there before", "a new copy", "two ruled one back", "two back", "blank", "no file"])
+def test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_the_start(tmp_path, monkeypatch, start, now,
+                                                                                          removed, back):
+    put(tmp_path / "home/start/keep", "")
+    if now is not None:
+        put(tmp_path / "home/start/f", now)
+    monkeypatch.setattr(sides, "archive", lambda run, role: (None, None))
+    monkeypatch.setattr(sides.cases, "export", lambda pack, tree, dest: put(dest / "f", start) or dest)
+    run = {"calls": [{"role": "executor"}], "home": tmp_path / "home", "removed": [("f", (line,)) for line in removed]}
+    assert sides.came_back(run) == back
+
+
+def test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows(tmp_path):
+    put(tmp_path / "f", "a\x0cb\r\nremoved\r\n")
+    assert sides.removed_parts(tmp_path, ["f:2-2"], ["B1 remove | x"]) == [("f", ("removed",))]
+
+
+def test_a_limit_does_not_count_lines_that_stood_in_the_starting_file(made, monkeypatch):
+    monkeypatch.setattr(sides, "removed_parts", lambda *_: [("src/a.py", ("def a():",))])
+    got = side(made, monkeypatch, "B", helper=removing, executor={"limit": "turns"})[0]
+    assert got["accepted"] is False and got["rulings"]["came_back"] == 0
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
index 57f84caa8f..6d78f085db 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_sides.py
@@ -698,7 +698,7 @@ def test_a_side_finishes_with_a_record_the_scorer_accepts(made, monkeypatch, whi
     assert got["calls"][-2] == {"role": "executor", "requested": "m-exec", "served": "m-exec", "tokens": TOKENS,
                                 "partial": False, "seconds": 1.25}
     assert got["served"] == [call["requested"] for call in got["calls"]] and "c0de" not in json.dumps(got)
-    assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0}, True) if which == "B" else (None, False))
+    assert (got.get("rulings"), "rulings" in got) == (({"not_keep": 0, "came_back": 0}, True) if which == "B" else (None, False))
 
 
 @pytest.mark.parametrize("link", [".replay", ".replay/attempt-1.md"])
@@ -734,7 +734,7 @@ def test_the_helper_gets_the_goal_and_the_blocks_without_records_of_a_past_task(
     assert "The old text of removed lines is in `.replay/attempt-2.md`." in helper and "up to C2." in helper
     listed = re.findall(r"^B\d+ (.*)$", helper, re.M)
     assert listed == ["keep.txt:2-2 (removed lines, old file)", "src/a.py:2-6", "src/extra.py:1-1"]  # no progress.md
-    assert got["rulings"] == {"not_keep": 3} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])
+    assert got["rulings"] == {"not_keep": 3, "came_back": 0} and all("RULINGS" in p and "B3 remove | nothing" in p for p in models.prompts[1:-1])
     assert (made[1] / "private/runs/c0de/rulings.txt").read_text().count("\n") == 3
     ruled = [f"B{n} remove | nothing needs it | block {place}" for n, place in enumerate(listed, 1)]
     assert (made[1] / "private/runs/c0de/rulings.txt").read_text().splitlines() == ruled  # the later calls have no block list
@@ -763,14 +763,14 @@ def test_a_helper_answer_that_breaks_a_rule_is_refused(made, monkeypatch, answer
     assert got["tokens"]["input"] == 6
     got, models = side(made, monkeypatch, "B", code="c0df", helper=[answer, answer])
     assert (got["state"], got["accepted"], got["reason"], models.roles) == ("valid", False, "rulings", [["helper"], ["helper"]])
-    assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0}
+    assert got["added"] == {"total": 0, "code": 0, "tests": 0, "chars": 0} and got["rulings"] == {"not_keep": 0, "came_back": 0}
     score.checked(got, ["PKG/T1"])
 
 
 def test_a_keep_that_names_a_criterion_number_and_a_replace_with_a_smaller_part_are_accepted(made, monkeypatch):
     answer = "Here are my rulings.\nB1 keep | C2 needs it\nB2 undo | back\nB3 replace | smaller: one line"
     got, models = side(made, monkeypatch, "B", helper=answer)
-    assert got["rulings"] == {"not_keep": 2} and models.roles[0] == ["helper"] and len(models.roles) == 4
+    assert got["rulings"] == {"not_keep": 2, "came_back": 0} and models.roles[0] == ["helper"] and len(models.roles) == 4
     assert "Here are my rulings" not in models.prompts[1] and "B3 replace | smaller: one line" in models.prompts[-2]
 
 
@@ -936,7 +936,7 @@ def test_no_sign_in_value_reaches_a_saved_file_or_the_record(made, monkeypatch,
     monkeypatch.setattr(Stand, "records", scripted)
     got, _ = side(made, monkeypatch, "B", lambda specs: real(specs, Stand))
     saved = made[1] / "private/runs/c0de"
-    assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0} and len(got["calls"]) == 5
+    assert got["state"] == "valid" and got["rulings"] == {"not_keep": 0, "came_back": 0} and len(got["calls"]) == 5
     texts = {p.name: p.read_text() for p in saved.rglob("*") if p.is_file()}
     assert {"1-helper.jsonl", "2-adviser_a.jsonl", "3-adviser_b.stderr.log", "4-executor.jsonl", "rulings.txt", "brief.md"} <= set(texts)
     assert not [name for name, text in texts.items() if SIGNIN in text or str(past.ROOT) in text] and SIGNIN not in json.dumps(got)

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/eval-workspaces/exp-subtract-first/sides.py b/.dev/eval-workspaces/exp-subtract-first/sides.py
index eb59f31b38..4959898d61 100644
--- a/.dev/eval-workspaces/exp-subtract-first/sides.py
+++ b/.dev/eval-workspaces/exp-subtract-first/sides.py
@@ -515,7 +515,8 @@ def read_lines(folder: Path, name: str) -> list[str]:
     path = folder / name
     if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(folder.resolve()):
         return []
-    return path.read_bytes().decode(errors="replace").splitlines()
+    lines = path.read_bytes().decode(errors="replace").split("\n")  # as git counts: a form feed ends no line
+    return [line.removesuffix("\r") for line in lines[:-1] + ([lines[-1]] if lines[-1] else [])]
 
 
 def removed_parts(failed: Path, listed: list[str], ruled: list[str]) -> list[tuple[str, tuple[str, ...]]]:
diff --git a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
index c2c6561a36..c3a855d4c8 100644
--- a/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
+++ b/.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py
@@ -247,3 +247,14 @@ def test_a_removed_part_came_back_only_where_the_file_holds_more_copies_than_at_
     monkeypatch.setattr(sides.cases, "export", lambda pack, tree, dest: put(dest / "f", start) or dest)
     run = {"calls": [{"role": "executor"}], "home": tmp_path / "home", "removed": [("f", (line,)) for line in removed]}
     assert sides.came_back(run) == back
+
+
+def test_a_line_number_of_git_picks_the_same_line_after_a_form_feed_or_a_line_end_of_windows(tmp_path):
+    put(tmp_path / "f", "a\x0cb\r\nremoved\r\n")
+    assert sides.removed_parts(tmp_path, ["f:2-2"], ["B1 remove | x"]) == [("f", ("removed",))]
+
+
+def test_a_limit_does_not_count_lines_that_stood_in_the_starting_file(made, monkeypatch):
+    monkeypatch.setattr(sides, "removed_parts", lambda *_: [("src/a.py", ("def a():",))])
+    got = side(made, monkeypatch, "B", helper=removing, executor={"limit": "turns"})[0]
+    assert got["accepted"] is False and got["rulings"]["came_back"] == 0

Earlier blocking findings of this start (empty on the first review): db797f1b22bf56946d37c6ae4300a4e86ddb18a6 tree=f5e4f2b5a52e2987bd1e37c7376ffc661df33728

- T4.AC1 met: `sides.py:802-804`, `sides.py:760-761`, `tests/test_repair.py:194-203`
- T4.AC2 unmet (F1.1, F1.2): `sides.py:521-547`, `tests/test_repair.py:206-216`, `tests/test_repair.py:233-249`
- T4.AC3 unmet (F1.3; the behaviour itself is present): `sides.py:795-814`, `tests/test_repair.py:219-230`
- T4.AC4 met: `tests/test_repair.py:201-203`, `score.py:289-291`
- T4.AC5 met: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-part05Source-20261227-062808/artifacts/t4-red.md:112` and `t4-green.md:8` in the same folder

F1.1 sev=blocking trigger=B1 first=A1 origin=new ac=T4.AC2 at=.dev/eval-workspaces/exp-subtract-first/sides.py:518 anchor="the lines `<first>` to `<last>` of that file in the failed tree" chk=y,n,n,n family=line-split fix=split on "\n" only (drop the final empty piece and a trailing "\r" on each line) and add a test with a form feed above a removed block: `read_lines` uses `str.splitlines()`, which also breaks lines at a form feed, vertical tab, lone carriage return or U+2028. The block line numbers come from git, which counts only newlines. In a file with such a character above a removed block (Python source can contain form feeds), `sides.py:530` stores the wrong lines, so the "came back" count can be wrong.
F1.2 sev=blocking trigger=B1 first=A1 origin=new ac=T4.AC2 at=.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:211 anchor="At an executor limit (Q1): a removed block whose lines already stand in the starting file counts 0" chk=y,n,n,n family=limit-test fix=add a case that hits the executor limit and whose ruled block's lines already stand in the starting file: in the current test data no removed block's lines are in the starting tree (`tests/test_sides.py:598-602`, `tests/test_sides.py:736`). The "a limit" case would therefore give 0 even if the code never subtracted the starting file's copies. The "stood there before" case (`tests/test_repair.py:234`) covers the subtraction, but without a limit.
F1.3 sev=blocking trigger=B4 first=A1 origin=new ac=T4.AC3 at=.dev/eval-workspaces/exp-subtract-first/tests/test_repair.py:228 anchor="Every test is written first and seen to fail" chk=n,n,n,y family=not-seen-red fix=record one failing run of this test against a temporary change that puts the count on a broken line: `test_a_broken_line_carries_none_of_the_new_fields` is not among the 17 failures in `t4-red.md:95-111`. It only checks that fields are absent, so it passed before the code existed.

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
