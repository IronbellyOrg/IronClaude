c32a1a58a39848454757834ea828374ff7870f1c
Review one task for spec compliance.

Task brief: ## Task 4: Delete the prep command's line ceiling test

Covers: REQ-1379002

Depends on: Task 2

In `tests/commands/test_release_prep_command.py`, delete `test_command_is_at_most_70_lines` (its lines 66 and 67) and the blank line that follows it. Leave every other test.

Acceptance criteria:
- T4.AC1: The test name and the number 70 as a line limit are gone from the file.
- T4.AC2: `uv run pytest tests/commands/test_release_prep_command.py -q` passes and `uv run ruff check tests/commands/test_release_prep_command.py` reports no unused name.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: c32a1a58a39848454757834ea828374ff7870f1c
Diff against the start snapshot: diff --git a/tests/commands/test_release_prep_command.py b/tests/commands/test_release_prep_command.py
index 03ec0eeb5..ca6c24096 100644
--- a/tests/commands/test_release_prep_command.py
+++ b/tests/commands/test_release_prep_command.py
@@ -63,10 +63,6 @@ def test_stop_rules_come_before_activation():
         assert case in stop
 
 
-def test_command_is_at_most_70_lines():
-    assert len(TEXT.splitlines()) <= 70
-
-
 def test_activation_names_the_skill_and_both_copies():
     activation = section(TEXT, "Activation")
     assert "> Skill sc:release-prep-protocol" in activation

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
