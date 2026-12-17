2fd412b408c59158a8636b6d5718863d33b04a0a
Review one task for spec compliance.

Task brief: ## Task 6: Pin the told sentences against the claims the audit found false (R-4)

Depends on: Task 5

Edit `tests/skills/iteration_clickup/test_data_files.py`: add a closed tuple `TOLD_CLAIMS_THE_SKILL_CANNOT_BACK` holding the claim phrases that Task 5 removed ("after its retries", "so nothing was written", "nothing more was written", "nothing was sent", or exactly the phrases the audit lists), and make `check_error_codes` return a problem for any code whose `told` or `meaning` contains one of them, naming the code and the phrase. Add one entry to the dict of failing cases (`ERROR_CODE_BREAKS`, a dict of lambdas over the list of codes that the parametrized `test_error_code_check_fails_on` runs, for example `lambda codes: _find(codes, "E-CLK-READ").update(told="... after its retries ...")`) per phrase, each putting the old sentence back on the code that had it. Read the file's `check_error_codes`, `_find` and `ERROR_CODE_BREAKS` first and follow their form.

Acceptance criteria:
T6.AC1: `check_error_codes` returns no problem on the real data and returns a problem for each of the failing cases; the check names no count and sets no limit.
T6.AC2: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes, and `uvx ruff@0.15.20 check` and `format --check` on the file are clean.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: 2fd412b408c59158a8636b6d5718863d33b04a0a
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_data_files.py b/tests/skills/iteration_clickup/test_data_files.py
index 91597b777..3401f9e70 100644
--- a/tests/skills/iteration_clickup/test_data_files.py
+++ b/tests/skills/iteration_clickup/test_data_files.py
@@ -55,6 +55,15 @@ EXPECTED_CODES = {
     "E-CLK-DUPLICATE-FOUND": (1, "finding"),
 }
 KINDS = {"stop", "wait", "finding", "stop-no-block"}
+# Claims the driver cannot back (the C-1d audit): only a GET 429 is tried again, a stop still writes the run's own
+# files, and no delete is sent by a step that stops before it. The sentences that say so about a delete, "Nothing is
+# sent." and "Nothing is sent twice.", are true and do not match.
+TOLD_CLAIMS_THE_SKILL_CANNOT_BACK = (
+    "after its retries",
+    "nothing was written",
+    "nothing more was written",
+    "nothing was sent",
+)
 CODE_KEYS = {"code", "exit", "kind", "steps", "meaning", "told"}
 # the second fields, on exactly these codes
 SECOND_FIELDS = {
@@ -154,6 +163,12 @@ def check_error_codes(data, expected=EXPECTED_CODES):
         for field in ("meaning", "told"):
             if not isinstance(item.get(field), str) or not item[field].strip():
                 problems.append(f"{name}: {field} is empty")
+                continue
+            for phrase in TOLD_CLAIMS_THE_SKILL_CANNOT_BACK:
+                if phrase in item[field].lower():
+                    problems.append(
+                        f"{name}: {field} says {phrase!r}, which the skill cannot back"
+                    )
         extras = {k: v for k, v in item.items() if k not in CODE_KEYS}
         wanted = SECOND_FIELDS.get(name)
         if extras != ({wanted[0]: wanted[1]} if wanted else {}):
@@ -334,6 +349,36 @@ ERROR_CODE_BREAKS = {
         note_in_s9=True
     ),
     "empty told": lambda codes: _find(codes, "E-CLK-AUTH").update(told=""),
+    # each phrase of TOLD_CLAIMS_THE_SKILL_CANNOT_BACK, put back on the code that had it
+    "told says after its retries": lambda codes: _find(codes, "E-CLK-READ").update(
+        told="A ClickUp read failed after its retries; run resume when ClickUp answers again."
+    ),
+    "told says nothing more was written": lambda codes: _find(
+        codes, "E-CLK-READ"
+    ).update(
+        told="A ClickUp read failed, so nothing more was written; run resume when ClickUp answers again."
+    ),
+    "told says nothing was written (stale approval)": lambda codes: _find(
+        codes, "E-CLK-APPROVAL-STALE"
+    ).update(
+        told="The files you approved have changed since, so nothing was written; read the new preview and approve again."
+    ),
+    "told says nothing was written (not approved)": lambda codes: _find(
+        codes, "E-CLK-NOT-APPROVED"
+    ).update(
+        told="That part has no recorded approval, so nothing was written; send the approval line first."
+    ),
+    "told says nothing was sent": lambda codes: _find(
+        codes, "E-CLK-DELETE-REFUSED"
+    ).update(
+        told="The scratch task was not deleted, for the condition shown; nothing was sent, so remove it by hand."
+    ),
+    "meaning says after its retries": lambda codes: _find(codes, "E-CLK-READ").update(
+        meaning="A ClickUp read failed after its retries; the run stops."
+    ),
+    "a capital letter does not hide the phrase": lambda codes: _find(
+        codes, "E-CLK-DELETE-REFUSED"
+    ).update(meaning="Nothing was sent."),
 }
 
 
@@ -342,6 +387,15 @@ def test_error_code_check_fails_on(name):
     assert _codes(ERROR_CODE_BREAKS[name]) != []
 
 
+def test_the_true_nothing_is_sent_sentences_are_not_flagged():
+    data = load("error-codes.json")
+    assert "Nothing is sent." in _find(data["codes"], "E-CLK-DELETE-REFUSED")["meaning"]
+    assert (
+        "Nothing is sent twice." in _find(data["codes"], "E-CLK-WRITE-UNKNOWN")["told"]
+    )
+    assert check_error_codes(data) == []
+
+
 def test_every_expected_kind_is_a_known_kind():
     assert {kind for _, kind in EXPECTED_CODES.values()} <= KINDS
 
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
