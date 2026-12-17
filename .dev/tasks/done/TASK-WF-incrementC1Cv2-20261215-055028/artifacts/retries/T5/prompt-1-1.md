eee6a65a750f73dece0b7de0ac21f53679bf1d77
Review one task for spec compliance.

Task brief: ## Task 5: Add tests that run the S9 `finish` path against a stubbed 429 and a stubbed failed read (R-2)

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_finish.py`, next to `test_a_listing_stopped_by_the_page_cap_is_a_note_in_the_result_and_never_a_stop` (about line 370) and with its `done_world` fixture, `FakeClickUp` forced answers (`http(...)`, `Forced`, `TIMEOUT` of `tests/skills/iteration_clickup/fake_clickup.py`) and the `finish_kit.build` world. No live call: the fake transport is the only transport. Read `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py` and `tests/skills/iteration_clickup/test_clickup_api.py` first to choose a 429 that the helper's one-wait rule does not absorb (a reset time further away than `MAX_WAIT_SECONDS`, or a second 429) and a failed read (the helper retries only a 429 on a read, so one forced timeout or one forced 5xx is enough; stub the clock so the test does not sleep).

- Test A: with the fake forced to answer the listing with that unabsorbed 429, `finish` ends with the stop `E-CLK-RATE-LIMITED`, the exit that `data/error-codes.json` gives it (read through the file's `exit_of` helper), outcome `stopped`, and no `receipt.json` and no `Status: complete` first line in `record.md`.
- Test B: the same with the failed read: `E-CLK-READ`, its exit, outcome `stopped`.
- Test C: for each of the two codes, the data file has no `note_in_s9` and kind `stop`, so the data and the driver cannot drift apart again.
- Before writing the expectations, run the verb once against each stub and read what the driver really does; assert that. If the driver does something other than the stop of Task 1, stop and write the question in the result file instead of changing the driver.
- Show once that the tests can fail: make a temporary edit with the Edit tool that changes the expected stop code in test A, run it and see it fail, then undo it with the Edit tool. Save `sha256sum` of `test_finish.py` before the edit to `./artifacts/t5-sha-before.txt` and after the undo to `./artifacts/t5-sha-after.txt`; the two hashes are equal. Never undo with `git checkout`, `git restore` or `git stash`.

Acceptance criteria:
T5.AC1: The three tests exist in `tests/skills/iteration_clickup/test_finish.py`, make no network call (the fake saw only GET requests, as the file's runner already asserts) and pass.
T5.AC2: Test C fails when the data of `E-CLK-RATE-LIMITED` or `E-CLK-READ` gets `note_in_s9: true` back; tests A and B fail when the expected stop code or exit is changed (the driver never reads `note_in_s9`, so only test C can fail on that flag).
T5.AC3: The two hash files exist under `./artifacts/` and hold the same hash.
T5.AC4: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_finish.py -q` passes.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1c.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup.md` (findings F-1 to F-5, N-1, N-2). The first plan of this increment failed its review; the report is `.dev/reflect/pre-incrementC1CForT-20261215043934/REPORT.md` and this plan fixes its findings. Verify each cited line before editing it; the lines in the brief were true at commit `1ba4ac196`.
- No replacement size number anywhere: a count may appear only as a measured fact, never as a limit, and a closed list is compared by name.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Do not edit: any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, the planning skill or its tests (`tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), anything under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` (the driver's behaviour is fixed; the S9 tests only document it), the audit items 9 to 11, or the brainstorm history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md` and the result file.
- Finding F-6 (the C-1b plan review ran as Tier 1 with one reviewer) is not fixed here. It is recorded in the result file only.
- Open question on S9 (brief line 14 says to stop and write the question in the result file when the driver is wrong against the design). The design is split: page rows 493, 817, 819 and 821 of `docs/designs/sc-iteration-clickup.md` agree with the driver (only the page cap is a note at S9), and rows 864 to 866 say "stop (in S9 a note only)" for `E-CLK-RATE-LIMITED`, `E-CLK-READ` and the page cap. Brief line 7 orders the data corrected from the driver, and this increment changes neither the driver nor those design rows, so its edits are the same whatever the owner answers and the run does not halt. Task 11 writes the question into the result file with both row sets.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`). No em dash or en dash anywhere; plain English.
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 11). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the ruff pinned by the project (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 10 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1c.md`.
Start sha: eee6a65a750f73dece0b7de0ac21f53679bf1d77
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_finish.py b/tests/skills/iteration_clickup/test_finish.py
index 0bebaf8ae..287fab899 100644
--- a/tests/skills/iteration_clickup/test_finish.py
+++ b/tests/skills/iteration_clickup/test_finish.py
@@ -14,7 +14,7 @@ import re
 import pytest
 
 from . import planrun
-from .fake_clickup import FakeClickUp, Response
+from .fake_clickup import TIMEOUT, FakeClickUp, Response, http
 from .finish_kit import DRIVER, DRIVER_PATH, Runner, build
 from .journal_kit import ev as journal_ev
 from .journal_kit import install_clock, intent
@@ -384,6 +384,56 @@ def test_a_listing_stopped_by_the_page_cap_is_a_note_in_the_result_and_never_a_s
     assert len(receipt_of(done_world)["created"]) == 5  # the receipt is still built
 
 
+# ---------------------------------------------------------------- S9 stops on a rate limit and on a failed read
+# Only the page cap is a note at S9. A rate limit the helper cannot absorb and a failed read are stops, as at every other
+# step; these tests run the verb against a fake transport (no live call) and pin what the driver really does.
+# far later than the runner's made-up now, so the helper does not wait and stops
+FAR_RESET = {"X-RateLimit-Reset": "1900000000"}
+
+
+def _stopped_at_s9(world, code, answer):
+    world.fake.forced = [answer]
+    done = world.finish()
+    assert done.line.startswith(f"ITERCLICK finish stop code={code} step=finish"), (
+        done.out
+    )
+    assert done.code == exit_of(code)
+    assert done.block["outcome"] == "stopped" and done.block["stop"] == code
+    assert "scan=incomplete" not in done.line  # not the page cap note
+    assert not (world.run_dir / "receipt.json").exists()
+    assert first_line(world) != "Status: complete"
+    assert [c["mode"] for c in world.driver_calls()] == ["cleanup"]
+    assert methods(world) == {"GET"}
+
+
+def test_a_rate_limit_the_helper_cannot_absorb_stops_finish_and_is_not_a_scan_note(
+    done_world,
+):
+    _stopped_at_s9(done_world, "E-CLK-RATE-LIMITED", http(429, **FAR_RESET))
+
+
+def test_a_failed_read_stops_finish_and_is_not_a_scan_note(done_world):
+    _stopped_at_s9(done_world, "E-CLK-READ", TIMEOUT)
+
+
+@pytest.mark.parametrize("code", ["E-CLK-RATE-LIMITED", "E-CLK-READ"])
+def test_the_data_gives_these_two_s9_codes_the_kind_stop_and_no_s9_note(code):
+    table = json.loads(
+        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
+    )
+    entry = next(c for c in table["codes"] if c["code"] == code)
+    assert entry["kind"] == "stop" and "note_in_s9" not in entry
+
+
+def test_the_data_keeps_the_s9_note_on_the_page_cap_only():
+    table = json.loads(
+        (state.SKILL_BASE / "data" / "error-codes.json").read_text("utf-8")
+    )
+    assert [c["code"] for c in table["codes"] if "note_in_s9" in c] == [
+        "E-CLK-PAGE-CAP"
+    ]
+
+
 # ---------------------------------------------------------------- the receipt
 def test_the_receipt_holds_ids_links_names_and_issue_keys_and_no_text_and_no_token(
     done_world,

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: the new tests only add to test_finish.py (imports TIMEOUT and http from fake_clickup.py, which already defines them); no symbol changed, no dependents. Evidence files of this task: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1/.dev/tasks/to-do/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t5-sha-before.txt and t5-sha-after.txt (same folder, equal hashes) and t5-temporary-edit-run.txt (the one forced failure).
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
