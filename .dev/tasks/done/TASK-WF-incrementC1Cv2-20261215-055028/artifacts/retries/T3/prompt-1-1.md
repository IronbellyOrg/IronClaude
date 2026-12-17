e4f0a9bc21d3c2300665f4f940215266c80e567c
Review one task for spec compliance.

Task brief: ## Task 3: Pin the S9 second fields of the data file to the driver (R-2)

Depends on: Task 1

Edit `tests/skills/iteration_clickup/test_data_files.py`: in `SECOND_FIELDS` (lines 63 to 65) keep only `"E-CLK-PAGE-CAP": ("note_in_s9", True)` of the three `note_in_s9` entries. Repair the failing case "second field missing" of the second-field block (about line 328): it pops `note_in_s9` from `E-CLK-PAGE-CAP` instead of `E-CLK-READ`. The case "second field on another code" stays on `E-CLK-AUTH` and needs no change. Add two failing cases, "S9 note on a rate limit" (`E-CLK-RATE-LIMITED` gets `note_in_s9=True`) and "S9 note on a failed read" (`E-CLK-READ` gets `note_in_s9=True`), each of which `check_error_codes` must report.

Acceptance criteria:
T3.AC1: `SECOND_FIELDS` holds no `note_in_s9` entry for `E-CLK-RATE-LIMITED` or `E-CLK-READ`, and `check_error_codes` returns a problem for each of the two new cases (they are entries of `ERROR_CODE_BREAKS`, so the existing parametrized test runs them).
T3.AC2: `env -u CLICKUP_API_TOKEN uv run pytest tests/skills/iteration_clickup/test_data_files.py -q` passes with the data of Task 1 (the exact counts of the file are still in place and still hold, because Task 1 changes no `kind`).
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
Start sha: e4f0a9bc21d3c2300665f4f940215266c80e567c
Diff against the start snapshot: diff --git a/tests/skills/iteration_clickup/test_data_files.py b/tests/skills/iteration_clickup/test_data_files.py
index 708ea9fbf..828c13d0e 100644
--- a/tests/skills/iteration_clickup/test_data_files.py
+++ b/tests/skills/iteration_clickup/test_data_files.py
@@ -61,8 +61,6 @@ SECOND_FIELDS = {
     "E-CLK-AMBIGUOUS": ("kind_in_plan_run", "finding"),
     "E-CLK-UNMAPPED-MATCH": ("kind_in_derive", "finding"),
     "E-CLK-PAGE-CAP": ("note_in_s9", True),
-    "E-CLK-RATE-LIMITED": ("note_in_s9", True),
-    "E-CLK-READ": ("note_in_s9", True),
     "E-CLK-CONFIG-MISSING": ("contract_status", "skipped"),
     "E-CLK-NO-TOKEN": ("contract_status", "skipped"),
 }
@@ -325,10 +323,19 @@ ERROR_CODE_BREAKS = {
     "unknown kind": lambda codes: _find(codes, "E-CLK-AUTH").update(kind="halt"),
     "wrong exit": lambda codes: _find(codes, "E-CLK-AUTH").update(exit=3),
     "missing code": lambda codes: codes.pop(),
-    "second field missing": lambda codes: _find(codes, "E-CLK-READ").pop("note_in_s9"),
+    "second field missing": lambda codes: _find(codes, "E-CLK-PAGE-CAP").pop(
+        "note_in_s9"
+    ),
     "second field on another code": lambda codes: _find(codes, "E-CLK-AUTH").update(
         note_in_s9=True
     ),
+    # the driver stops on a rate limit and on a failed read at S9; only the page cap is a note there
+    "S9 note on a rate limit": lambda codes: _find(codes, "E-CLK-RATE-LIMITED").update(
+        note_in_s9=True
+    ),
+    "S9 note on a failed read": lambda codes: _find(codes, "E-CLK-READ").update(
+        note_in_s9=True
+    ),
     "empty told": lambda codes: _find(codes, "E-CLK-AUTH").update(told=""),
 }

Codegraph context
index_state: fresh
checked_at: 2026-12-15T15:34:56Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1
call codegraph only when index_state: fresh, never to widen scope
Q2b: dependents of SECOND_FIELDS and ERROR_CODE_BREAKS are check_error_codes (same file, lines 163 and 267-268) and the parametrized test_error_code_check_fails_on; no other file imports them. Grep/Read floor.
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
