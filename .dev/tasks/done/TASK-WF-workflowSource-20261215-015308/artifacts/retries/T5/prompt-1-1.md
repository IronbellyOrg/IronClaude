3e13bee3bb9f624b56eaeb9b96674ec20df52c17
Review one task for spec compliance.

Task brief: ## Task 5: Delete the release-testing skill and reference ceilings

Covers: REQ-1379002

Depends on: Task 2

In `tests/skills/test_release_testing_protocol.py`, delete the three constants `SKILL_CAP`, `PROMOTE_CAP` and `RUN_CAP` (lines 58 to 60) and the test `test_line_caps_are_asserted` (lines 268 to 271, which holds only the three ceiling assertions). Keep `PROMOTE_MD`, `RUN_MD` and `SKILL_MD`: other tests in the same file read them. Keep the regression test added by Task 2.

Acceptance criteria:
- T5.AC1: The three constant names and `test_line_caps_are_asserted` no longer appear anywhere under `tests/`.
- T5.AC2: `uv run pytest tests/skills/test_release_testing_protocol.py -q -k "not size_ceiling"` passes (F1: the regression test from Task 2 is left out because it passes only after Task 7), and `uv run ruff check tests/skills/test_release_testing_protocol.py` reports no unused name.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: 3e13bee3bb9f624b56eaeb9b96674ec20df52c17
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index ecd3e88d8..0bad075b3 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -56,9 +56,6 @@ SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh")
 
 PR_SUBMIT_MODELS = REPO_ROOT / "src" / "superclaude" / "pr_submit" / "models.py"
 STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
-SKILL_CAP = 110
-PROMOTE_CAP = 45
-RUN_CAP = 90
 # The one place a script may name a src/superclaude path: the version file of the
 # repository under test, which promote.sh reads at the commit it checks.
 ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
@@ -266,12 +263,6 @@ def test_frontmatter_has_name_description_and_tools_and_no_model() -> None:
         assert re.search(rf"^{re.escape(heading)}$", text, re.M), heading
 
 
-def test_line_caps_are_asserted() -> None:
-    assert len(read(SKILL_MD).splitlines()) <= SKILL_CAP
-    assert len(read(PROMOTE_MD).splitlines()) <= PROMOTE_CAP
-    assert len(read(RUN_MD).splitlines()) <= RUN_CAP
-
-
 # The release-testing and release-prep tests must not hold a size or file-count ceiling
 # on a skill, a command or a reference page: the developer guide gives typical sizes as
 # guidance only, and no test checks them (issue 1379).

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
