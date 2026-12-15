dd73882875f4e85c65660662ae5290e09b301706
Review one task for spec compliance.

Task brief: ## Task 2: Make the map iteration check honour an explicit include ruling

In `<skill>/scripts/lib/mapcheck.py`, `map_2` (line 55) flags a story whose board value is not the plan's iteration or the ending iteration ("is on the board in another iteration") even when an approver's `include` ruling put the story in on purpose. Skip that message for a key whose effective ruling of the kinds exclude, move and include is `include` (selection's latest-of-three rule at `lib/selection.py` lines 145 to 151; a superseded ruling does not count; the rulings are on `inp.sel.rulings`). The `is not open` message stays for every story.

Failing-first tests in `<tests>/test_map.py` (one failing fixture per MAP check): a story on the board in an older iteration with an effective `include` ruling passes MAP-2; the same story with the ruling superseded, with no ruling, and with a later `exclude` ruling still fails it; a closed story with an `include` ruling still fails with "is not open".

Acceptance criteria:
- The ruled-in story passes `check map` MAP-2 and the three paired cases still fail it; the first case fails on the base commit.
- `<nolive> uv run pytest <tests>/test_map.py -q` passes.
- `<skill>/refs/map.md` stays within 60 lines and says in one line that an `include` ruling is honoured by MAP-2.

AC ids (source order):
T2.AC1: The ruled-in story passes `check map` MAP-2 and the three paired cases still fail it; the first case fails on the base commit.
T2.AC2: `<nolive> uv run pytest <tests>/test_map.py -q` passes.
T2.AC3: `<skill>/refs/map.md` stays within 60 lines and says in one line that an `include` ruling is honoured by MAP-2.
Global constraints: ## Constraints

- Short names used in every task: `<skill>` is `src/superclaude/skills/sc-iteration-plan-protocol`, `<tests>` is `tests/skills/iteration_plan`, `<design>` is `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, `<nolive>` is `env -u ITERPLAN_LIVE_CONFIG -u ITERPLAN_LIVE_WRITE_ITEM -u ITERPLAN_LIVE_WRITE_APPROVED_OK`. Section numbers are those of `<design>`; "REQ" is `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md` (its section 7.8 describes `apply` row by row).
- Every test command in this plan is run as `<nolive> uv run pytest ...`, so no inherited setting can turn the opt-in live smoke test on. No live GitHub write of any kind while building. Every test uses `FakeGh` from `<tests>/conftest.py` (its autouse fixture makes a test that forgets a transport fail instead of reaching `gh`) and the recorded fixtures. The live smoke test of I-2 is built as an opt-in test that is skipped by default and is never run by this plan.
- `approved` starts agents on a watched repository. Conditions (a) to (g) of section 11.1, the writer account check, the approvals row for the current plan hash and the `without approved` drop each need a paired negative test that refuses and writes nothing, beside a passing case.
- Security rule of I-1 stands: every GitHub-supplied string (titles, logins, label names, field values, error text from `gh`) that reaches a file or prompt an agent reads goes through `render.untrusted_title`, `render.fenced` or the data fence, and `<tests>/test_untrusted_sites.py` must keep passing and cover every new file the write path produces (`apply-dry.md`, `apply-journal.tsv`, `apply-log.md`, `restricted-writes.md`, `ready-check.md`). Machine columns that a later write needs (action id, repository, issue number, real field values) keep the real value.
- Build nothing of I-3 and nothing of the ClickUp skill: waves 8, 12 and R, handoff generators, `publish-prep`, messages, `--refresh`, the `move` addendum and the two blocked-by write kinds stay unbuilt, and a config that switches a blocked-by kind on stays `E-ITER-CONFIG-INVALID`.
- Standing assumptions, built as designed: the approver's `move` ruling stays and its `iteration` row is the one write that may replace a set Iteration (section 11, "Moves, messages, status"); any already-set Status other than empty, Backlog or the planned word is a `left-alone` value that blocks `Approved` (result-r3g, choice 2).
- Departure recorded in `<skill>/refs/apply.md` (Task 23): `apply` does not run `live` itself (REQ 7.8 says it does). The session runs `live`, then `plan-writes`, then `apply`; `apply` refuses (`E-ITER-LIVE-STALE`) unless the newest live read is later than the approval and the write plan is current, and each row is read again right before its write, so an issue that closed or changed since the live read is `skipped-closed` or `drift`. A repeat of `apply --approved` runs without a new `live` (a new `live` shows the approved issue and changes the plan).
- Never touch `~/.claude`, other worktrees or any real board. Edit only under `src/superclaude/`, `tests/`, `docs/`, `CHANGELOG.md`; never stage a path under `.claude/` (the mirrors come from `make sync-dev`).
- Every Python command is `uv run ...`; lint with `uv run --no-project --with ruff==0.15.20 ruff check src/ tests/` and `... ruff format --check src/ tests/`. A test that also fails on the base commit is named in the result and not fixed; two are known: the two ruff tests in `tests/cli/eval/test_claude_process_adapter.py` and `tests/skills/test_issue_orca_worktree.py::test_ws_tracked_settings_file_is_not_modified`.
- Line caps of section 13: `SKILL.md` 127 lines, a built ref 60 lines, an unbuilt ref 25 lines, the command file 100 lines. Plain English, no em dashes.
Start sha: dd73882875f4e85c65660662ae5290e09b301706
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
index bbfbb0a8b..1909d874e 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/refs/map.md
@@ -14,6 +14,8 @@ What the map holds:
 
 Owner-facing text goes through `lib/render.py`: every issue is named as repository, number and title, never as a bare number, and no wide dash is used.
 
+MAP-2 (every story is open and on the board in this iteration, the ending one or none) honours an approver's `include` ruling for a story still on an older iteration, as select rule 3 does; a later `exclude` or `move` ruling overrules it.
+
 A failed check prints one line per problem, each starting with its check id (`MAP-1` to `MAP-26`) and the first problem in the result line. Fix the cause in an earlier wave, rerun from there, then `build map` again. Never edit `plan/map.json` or `PLAN.md`.
 
 ## Rulings that change it
diff --git a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
index 043b9ffca..daed82949 100644
--- a/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
+++ b/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/mapcheck.py
@@ -59,7 +59,11 @@ def map_2(inp, data, plan, ov, run):
         if inp.keys.get(k, {}).get("state", "open") != "open":
             out.append(f"{k} is not open")
         board = inp.sel.board.get(k, "")
-        if board and board not in (data["iteration"], ending):
+        own = selection.latest(inp.sel.rulings, ("exclude", "move", "include"), k)
+        included = bool(
+            own and own["kind"] == "include"
+        )  # the approver put it in on purpose (select rule 3); the latest of the three wins
+        if board and board not in (data["iteration"], ending) and not included:
             out.append(
                 f"{k} is on the board in another iteration ({render.untrusted_title(board)})"
             )
diff --git a/tests/skills/iteration_plan/test_map.py b/tests/skills/iteration_plan/test_map.py
index a8c81031b..a9d5a6af3 100644
--- a/tests/skills/iteration_plan/test_map.py
+++ b/tests/skills/iteration_plan/test_map.py
@@ -12,6 +12,7 @@ from lib import (  # noqa: E402
     mapcheck,
     planrecord,
     render,
+    rulings,
     state,
     tables,
     workmap,
@@ -1238,6 +1239,81 @@ def test_every_check_id_has_a_failing_fixture():
     assert {n.split()[0] for n in FAILS} | {"MAP-15"} == {c for c, _ in mapcheck.CHECKS}
 
 
+def on_an_older_iteration(inp, *kinds):
+    """WEB-1 is still on the board in an older iteration; `kinds` are the approver rulings about it, oldest first."""
+    inp.sel.board["WEB-1"] = "Iteration 0"
+    for n, kind in enumerate(kinds, 1):
+        inp.sel.rulings.append(
+            {
+                "id": f"R9{n}",
+                "time": "",
+                "kind": kind,
+                "key": "WEB-1",
+                "before": "",
+                "value": "",
+                "reason": "because",
+                "source": '"the approver said so"',
+                "by": "lou",
+                "supersedes": "",
+            }
+        )
+    return inp
+
+
+def map_2_messages(inp, data, plan, ov):
+    return [m for c, m in mapcheck.check(inp, data, plan, ov) if c == "MAP-2"]
+
+
+def test_map_2_flags_a_story_on_an_older_iteration_unless_an_include_ruling_put_it_in():
+    inp, data, plan, ov = clean_map()
+    assert map_2_messages(inp, data, plan, ov) == []
+    on_an_older_iteration(inp)
+    assert any(
+        "on the board in another iteration" in m
+        for m in map_2_messages(inp, data, plan, ov)
+    )
+    inp, data, plan, ov = clean_map()
+    on_an_older_iteration(inp, "include")
+    assert map_2_messages(inp, data, plan, ov) == []
+
+
+def test_map_2_still_flags_a_story_whose_include_ruling_was_superseded():
+    inp, data, plan, ov = clean_map()
+    on_an_older_iteration(inp, "include")
+    correction = {
+        **inp.sel.rulings[-1],
+        "id": "R92",
+        "kind": "note",
+        "supersedes": "R91",
+    }
+    inp.sel.rulings = rulings.effective([*inp.sel.rulings, correction])
+    assert all(r["id"] != "R91" for r in inp.sel.rulings)
+    assert any(
+        "on the board in another iteration" in m
+        for m in map_2_messages(inp, data, plan, ov)
+    )
+
+
+def test_map_2_ignores_an_include_that_a_later_exclude_or_move_overruled():
+    for later in ("exclude", "move"):
+        inp, data, plan, ov = clean_map()
+        on_an_older_iteration(inp, "include", later)
+        assert any(
+            "on the board in another iteration" in m
+            for m in map_2_messages(inp, data, plan, ov)
+        ), later
+    inp, data, plan, ov = clean_map()
+    on_an_older_iteration(inp, "exclude", "include")  # the latest of the three wins
+    assert map_2_messages(inp, data, plan, ov) == []
+
+
+def test_map_2_still_flags_a_closed_story_that_an_include_ruling_names():
+    inp, data, plan, ov = clean_map()
+    on_an_older_iteration(inp, "include")
+    inp.keys["WEB-1"]["state"] = "closed"
+    assert [m for m in map_2_messages(inp, data, plan, ov) if "is not open" in m]
+
+
 def test_a_time_figure_used_as_a_reason_fails_map_21_and_a_plain_number_does_not():
     inp, data, plan, ov = clean_map()
     inp.assignment["WEB-1"]["detail"] = "waits 3 weeks for the vendor"


Codegraph context: index_state: unresolved; checked_at: 2026-12-14T19:44:28Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
call codegraph only when index_state: fresh, never to widen scope
Q2b (Grep/Read floor): `mapcheck.map_2` is called only through the CHECKS table of lib/mapcheck.py (run by `check map` in iterplan.py, not in the diff); `selection.latest` is an existing helper of lib/selection.py already imported by mapcheck. refs/map.md changed by one added paragraph (31 lines).
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T2.AC1 at=tests/skills/iteration_plan/test_map.py:1279 anchor="the three paired cases still fail it" chk=y,n,n,y family=map2-superseded-case-untested fix=Add a test that appends an include ruling R91 and a correction row R92 whose supersedes is R91, passed through rulings.effective, and assert the message is still present: No test builds the superseded case; only two of the three paired failing cases are covered.
Saved-probe re-check hit locations (may be empty): probe map2-superseded-case-untested: grep -n "supersedes" tests/skills/iteration_plan/test_map.py now hits a non-empty value at the new test test_map_2_still_flags_a_story_whose_include_ruling_was_superseded.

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
