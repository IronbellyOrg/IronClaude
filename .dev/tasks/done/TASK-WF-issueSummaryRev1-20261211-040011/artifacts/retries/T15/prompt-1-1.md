98112e13525fa132438f0d45eb3df573d3bc2005
Review one task for spec compliance.

Task brief: ## Task 15: Update the protocol tests: fixtures, check, entry tests, result template and the not-merged matrix

Depends on: Task 14

Covers: REQ-1088001, REQ-1088002, REQ-1088005

In `tests/skills/test_closeout_protocol.py`: rewrite `FAKE_SUPERCLAUDE` (near line 406) into a trap that appends its arguments to `$FAKE_SC_LOG` and exits 2 for every call (no `report-entry` branch, no `FAKE_ENTRY_WORD` or `FAKE_ENTRY_RC`), and keep `install_superclaude` and `sc_log`, so a test can prove the script never calls `superclaude`. Change `GOOD_LINES` (near line 3194) to the two lines `ISSUE ...` and `TASK none_found`, rename `test_check_accepts_three_good_lines` to say two, drop the `ENTRY` case from the parametrized `test_check_fails_an_item_with_no_status_or_an_unknown_why`, and update the ISSUE case that slices `GOOD_LINES.split("\n", 1)[1]` so that it still removes the first line. Change the regex to `^\| (?:issue|task|both|any) \| ...` in `test_check_knows_every_why_token_of_the_reference` (near line 3246) and in `_settle_why_tokens` (near line 3743; the helper holds a regex and no count). Change the pinned count 18 to 16 in both places: `test_check_knows_every_why_token_of_the_reference` (near line 3248) and `test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse` (near line 3835). Delete the entry section (near lines 3259-3301: `test_entry_with_a_fake_report_command`, `test_entry_without_the_report_command_is_surface_absent`, `test_entry_with_the_issue_open_runs_no_command`). Remove the `"entry": ("key", "status", "detail")` item from the `nested` mapping of `test_result_template_holds_every_field_and_parses`. In the not-merged section (near lines 4547-4711) remove the `entry` and `entry_issue_open` items of `NOT_MERGED_REFUSAL`, the `entry` item of `UNREADABLE_PULL_REQUEST` and of `NOT_MERGED_PRECEDENCE`, and delete `test_not_merged_entry_without_a_pull_request_is_a_usage_error`. Add `test_entry_step_and_issue_open_are_removed`: `settle.sh entry --key k --pr 34` prints `SETTLE_FAIL usage` with exit 2 and the trap log stays empty; `settle.sh task 34 --issue 12 --issue-open` also prints `SETTLE_FAIL usage`. Add `test_no_entry_step_text_remains`: for every file under the `src` and `plugins` skill folders and for both command files, assert that none contains `report-entry`, `orchestrator report`, `--entry-key`, `--issue-open` or `settle.sh entry`.

Acceptance criteria:
- `uv run pytest tests/skills/test_closeout_protocol.py -k "check_accepts or check_fails or check_knows or result_template or why_token or not_merged or entry_step_and_issue_open or no_entry_step_text"` passes. The selector has no bare `entry` term; the hand-run, secret and write-count tests still call the removed step and are fixed by Task 16, so they are not run here.
- `test_no_entry_step_text_remains` fails if `report-entry` is put back into `settle.sh` or `refs/settle.md`.
- The check tests prove that two lines give `CHECK ok` and that a missing `ISSUE` or `TASK` line gives `CHECK_FAIL`.

AC ids (source order):
T15.AC1: `uv run pytest tests/skills/test_closeout_protocol.py -k "check_accepts or check_fails or check_knows or result_template or why_token or not_merged or entry_step_and_issue_open or no_entry_step_text"` passes. The selector has no bare `entry` term; the hand-run, secret and write-count tests still call the removed step and are fixed by Task 16, so they are not run here.
T15.AC2: `test_no_entry_step_text_remains` fails if `report-entry` is put back into `settle.sh` or `refs/settle.md`.
T15.AC3: The check tests prove that two lines give `CHECK ok` and that a missing `ISSUE` or `TASK` line gives `CHECK_FAIL`.
Global constraints: 
- Scope is the removal of the entry step that the owner dropped on 2026-12-02. Do not add a replacement report surface, a new flag or a new item.
- Edit only `src/superclaude/`, `plugins/superclaude/`, `docs/`, `CHANGELOG.md` and `tests/`. The dev mirror folder that `make sync-dev` produces is never edited by hand and never staged.
- Every file under `src/superclaude/skills/sc-closeout-protocol/`, `src/superclaude/commands/closeout.md` and `src/superclaude/core/HOW-WE-WORK.md` has a byte copy under `plugins/superclaude/`. After each edit, copy the file to its twin with `cp -p` (this keeps the executable bit of the scripts) and confirm with `cmp`. The twin paths are `plugins/superclaude/skills/sc-closeout-protocol/<same relative path>`, `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`.
- Line numbers in this plan were read at HEAD 8ba750f63 of the planning checkout, which is behind `origin/integration` (where the accuracy check was made). Search for the quoted text before each edit; the numbers are only a guide.
- Open issue 1053 edits the same design document (section 5.4, the `--match` paragraph) and the sentence "before any other read or write of the step" in `refs/settle.md`, `SKILL.md`, the `settle.sh` header and the design document. Leave that sentence and section 5.4 as they are. Change only entry-related text, so the two changes merge without a conflict.
- Keep numbered section ids of `docs/designs/sc-closeout.md` stable (leave section 5.3 as a short removal note rather than renumbering), because other documents cite sections 5.4 and 5.6.
- The coordinator's own `superclaude coordinator report-entry` text (in `src/superclaude/skills/sc-coordinator-protocol/`) is a different verb and stays untouched. A `report-entry` hit under a coordinator protocol copy is not a leftover of this change.
- Plain English, no em dashes or en dashes in any text the closeout scripts or tests scan (`tests/skills/test_closeout_protocol.py` checks the skill files for them).
- The word `entry` also has unrelated uses that stay: "escalations entry" in `refs/result.md` (lines near 27 and 29), "the never-as-worker entry" on the scope line of `PROVENANCE.md` (line near 84, both copies), and, in `tests/skills/test_closeout_protocol.py`, the permission fake (lines near 293 to 308), a scanner docstring (line near 2223) and `test_root_notice_has_entry_2` (lines near 4096 to 4102). Acceptance checks below name these as allowed.
- An acceptance check that runs tests names test files or exact test names. It never uses a bare `entry` selector, because `-k` also matches parametrize ids.
Start sha: 98112e13525fa132438f0d45eb3df573d3bc2005
Diff against the start snapshot: diff --git a/tests/skills/test_closeout_protocol.py b/tests/skills/test_closeout_protocol.py
index 851219941..8acfb8d34 100644
--- a/tests/skills/test_closeout_protocol.py
+++ b/tests/skills/test_closeout_protocol.py
@@ -404,15 +404,8 @@ exec "$REAL_GIT" "$@"
 """
 
 FAKE_SUPERCLAUDE = """#!/bin/bash
-# Fake `superclaude orchestrator report-entry`: prints FAKE_ENTRY_WORD.
+# A trap: closeout never calls `superclaude`. Every call is logged and refused.
 printf '%s\\n' "$*" >> "$FAKE_SC_LOG"
-if [ "${1:-}" = "orchestrator" ] && [ "${2:-}" = "report-entry" ]; then
-    if [ "${3:-}" = "--help" ]; then
-        exit 0
-    fi
-    printf '%s\\n' "${FAKE_ENTRY_WORD:-moved}"
-    exit "${FAKE_ENTRY_RC:-0}"
-fi
 exit 2
 """
 
@@ -3192,13 +3185,11 @@ def test_evidence_with_a_failing_mktemp_is_a_settle_fail(
 # -- check (row 5) ---------------------------------------------------------------
 
 GOOD_LINES = (
-    "ISSUE settled n=12 links=closing how=closed_now note=posted\n"
-    "ENTRY already_final key=acme__widgets__12 how=issue_open\n"
-    "TASK none_found\n"
+    "ISSUE settled n=12 links=closing how=closed_now note=posted\nTASK none_found\n"
 )
 
 
-def test_check_accepts_three_good_lines() -> None:
+def test_check_accepts_two_good_lines() -> None:
     res = _run_check(GOOD_LINES)
     assert res.code == 0 and res.lines == ["CHECK ok"]
 
@@ -3218,7 +3209,7 @@ def _run_check(stdin: str) -> Result:
     ("stdin", "item"),
     [
         (GOOD_LINES.split("\n", 1)[1], "ISSUE"),
-        (GOOD_LINES.replace("ENTRY already_final", "ENTRY"), "ENTRY"),
+        (GOOD_LINES.split("\n", 1)[0] + "\n", "TASK"),
         (GOOD_LINES.replace("TASK none_found", "TASK maybe"), "TASK"),
         (
             GOOD_LINES.replace("TASK none_found", "TASK escalated why=no_such_reason"),
@@ -3242,10 +3233,8 @@ def test_check_fails_an_item_with_no_status_or_an_unknown_why(
 
 def test_check_knows_every_why_token_of_the_reference() -> None:
     text = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
-    tokens = re.findall(
-        r"^\| (?:issue|entry|task|all three|any) \| `([a-z_]+)` \|", text, re.M
-    )
-    assert len(tokens) == len(set(tokens)) == 18
+    tokens = re.findall(r"^\| (?:issue|task|both|any) \| `([a-z_]+)` \|", text, re.M)
+    assert len(tokens) == len(set(tokens)) == 16
     for token in tokens:
         line = f"TASK escalated why={token}\n"
         res = _run_check(GOOD_LINES.replace("TASK none_found\n", line))
@@ -3256,49 +3245,41 @@ def test_check_knows_every_why_token_of_the_reference() -> None:
         assert EM_DASH not in sentence_row and EN_DASH not in sentence_row
 
 
-# -- entry and task ----------------------------------------------------------------
+# -- the entry step is gone, and the task ------------------------------------------
 
 
-@pytest.mark.parametrize(
-    ("word", "rc", "line"),
-    [
-        ("moved", "0", "ENTRY settled key=k1 how=moved"),
-        ("already_closed", "0", "ENTRY already_final key=k1 how=already_closed"),
-        ("no_entry", "0", "ENTRY none_found key=k1"),
-        ("moved", "1", "ENTRY escalated key=k1 why=entry_command_failed"),
-        ("surprise", "0", "ENTRY escalated key=k1 why=entry_command_failed"),
-    ],
-)
-def test_entry_with_a_fake_report_command(
-    scratch: Scratch, word: str, rc: str, line: str
-) -> None:
+def test_entry_step_and_issue_open_are_removed(scratch: Scratch) -> None:
+    """The owner dropped the work report entry step (issue 1088)."""
     scratch.add_pr(PR_N)
     scratch.install_superclaude()
-    env = scratch.env(FAKE_ENTRY_WORD=word, FAKE_ENTRY_RC=rc)
-    res = scratch.run(SETTLE, "entry", "--key", "k1", "--pr", "34", env=env)
-    assert res.lines == [line]
-    assert res.code == (1 if "escalated" in line else 0)
-    log = scratch.sc_log.read_text(encoding="utf-8")
-    assert "orchestrator report-entry --key k1 --closed" in log
-
-
-def test_entry_without_the_report_command_is_surface_absent(scratch: Scratch) -> None:
-    scratch.add_pr(PR_N)
-    res = scratch.run(SETTLE, "entry", "--key", "acme__widgets__12", "--pr", "34")
-    assert res.code == 1
-    assert res.lines == ["ENTRY escalated key=acme__widgets__12 why=surface_absent"]
+    res = scratch.run(SETTLE, "entry", "--key", "k", "--pr", "34")
+    assert res.code == 2 and res.lines == ["SETTLE_FAIL usage"]
+    res = scratch.run(SETTLE, "task", "34", "--issue", "12", "--issue-open")
+    assert res.code == 2 and res.lines == ["SETTLE_FAIL usage"]
+    assert scratch.sc_log.read_text(encoding="utf-8") == ""
 
 
-def test_entry_with_the_issue_open_runs_no_command(scratch: Scratch) -> None:
-    scratch.add_pr(PR_N)
-    scratch.install_superclaude()
-    res = scratch.run(SETTLE, "entry", "--key", "k1", "--issue-open", "--pr", "34")
-    assert res.code == 0 and res.lines == ["ENTRY already_final key=k1 how=issue_open"]
-    assert scratch.sc_log.read_text(encoding="utf-8") == ""
-    res = scratch.run(
-        SETTLE, "entry", "--key", "k1", "--issue-open", "--match", "differs"
+def test_no_entry_step_text_remains() -> None:
+    gone = (
+        "report-entry",
+        "orchestrator report",
+        "--entry-key",
+        "--issue-open",
+        "settle.sh entry",
     )
-    assert res.lines == ["ENTRY escalated key=k1 why=merge_differs"]
+    roots = (
+        REPO_ROOT / "src" / "superclaude" / "skills" / "sc-closeout-protocol",
+        REPO_ROOT / "plugins" / "superclaude" / "skills" / "sc-closeout-protocol",
+    )
+    files = [REPO_ROOT / "src" / "superclaude" / "commands" / "closeout.md"]
+    files.append(REPO_ROOT / "plugins" / "superclaude" / "commands" / "closeout.md")
+    for root in roots:
+        files += [p for p in sorted(root.rglob("*")) if p.is_file()]
+    assert len(files) > 10
+    for path in files:
+        text = path.read_text(encoding="utf-8")
+        for phrase in gone:
+            assert phrase not in text, f"{phrase!r} in {path.relative_to(REPO_ROOT)}"
 
 
 TASK_ROW = {"id": "task_1", "title": f"{REPO_SLUG}#12", "status": "dispatched"}
@@ -3739,9 +3720,7 @@ def _section(text: str, start: str, end: str | None) -> str:
 
 def _settle_why_tokens() -> list[str]:
     text = (REFS_DIR / "settle.md").read_text(encoding="utf-8")
-    return re.findall(
-        r"^\| (?:issue|entry|task|all three|any) \| `([a-z_]+)` \|", text, re.M
-    )
+    return re.findall(r"^\| (?:issue|task|both|any) \| `([a-z_]+)` \|", text, re.M)
 
 
 def _result_block() -> str:
@@ -3832,7 +3811,7 @@ def test_every_stop_code_and_why_token_is_in_the_error_table_and_the_reverse() -
     text = SKILL_MD.read_text(encoding="utf-8")
     table = _section(text, "## Error handling", "## Will Do")
     why_tokens = _settle_why_tokens()
-    assert len(why_tokens) == 18 and len(set(why_tokens)) == 18
+    assert len(why_tokens) == 16 and len(set(why_tokens)) == 16
     for token in why_tokens:
         assert f"why={token}" in table, token
     for code in STOP_CODES:
@@ -3930,7 +3909,6 @@ def test_result_template_holds_every_field_and_parses() -> None:
             "remaining",
             "handback_text",
         ),
-        "entry": ("key", "status", "detail"),
         "task": ("id", "status", "detail", "dispatch"),
     }
     # The shape with the placeholders still in it, and with sample values.
@@ -4557,10 +4535,6 @@ NOT_MERGED_REFUSAL = {
         ["evidence", "34", "--issue", "12"],
         "EVIDENCE escalated why=not_merged",
     ),
-    "entry": (
-        ["entry", "--key", "k1", "--pr", "34"],
-        "ENTRY escalated key=k1 why=not_merged",
-    ),
     "task": (
         ["task", "34", "--issue", "12", "--issue-done"],
         "TASK escalated why=not_merged",
@@ -4569,10 +4543,6 @@ NOT_MERGED_REFUSAL = {
         ["task", "34", "--dispatch", "ctx_1"],
         "TASK escalated why=not_merged",
     ),
-    "entry_issue_open": (
-        ["entry", "--key", "k1", "--issue-open", "--pr", "34"],
-        "ENTRY escalated key=k1 why=not_merged",
-    ),
 }
 
 
@@ -4631,7 +4601,6 @@ UNREADABLE_PULL_REQUEST = {
     "issue": (["issue", "34", "--issue", "12"], "issue_lookup_failed"),
     "audit": (["audit", "34", "--issue", "12"], "issue_lookup_failed"),
     "evidence": (["evidence", "34", "--issue", "12"], "gh_failed"),
-    "entry": (["entry", "--key", "k1", "--pr", "34"], "entry_command_failed"),
     "task": (["task", "34", "--issue", "12", "--issue-done"], "task_lookup_failed"),
 }
 
@@ -4672,10 +4641,6 @@ NOT_MERGED_PRECEDENCE = {
         ["evidence", "34", "--issue", "12", "--match", "differs"],
         "EVIDENCE escalated why=merge_differs",
     ),
-    "entry": (
-        ["entry", "--key", "k1", "--match", "differs"],
-        "ENTRY escalated key=k1 why=merge_differs",
-    ),
     "task": (
         ["task", "34", "--issue", "12", "--issue-done", "--match", "differs"],
         "TASK escalated why=merge_differs",
@@ -4695,16 +4660,6 @@ def test_not_merged_match_differs_still_comes_first_with_no_read(
     assert scratch.orca_calls_list() == []
 
 
-def test_not_merged_entry_without_a_pull_request_is_a_usage_error(
-    scratch: Scratch,
-) -> None:
-    not_merged_world(scratch)
-    res = scratch.run(SETTLE, "entry", "--key", "k1")
-    assert res.code == 2
-    assert res.lines == ["SETTLE_FAIL usage"]
-    assert scratch.gh_calls() == []
-
-
 def test_not_merged_check_accepts_the_new_why_token() -> None:
     line = "ISSUE escalated n=12 why=not_merged note=none\n"
     res = _run_check(GOOD_LINES.replace(GOOD_LINES.split("\n", 1)[0] + "\n", line))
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
