da9ca4e7a1dd145561c8fabb135032330590b4cc
Review one task for spec compliance.

Task brief: ## Task 5: Update the carrier set and remove check (g)

Depends on: Task 4

Covers: REQ-1583001

In `tests/skills/test_review_severity_rule.py` make these edits by matching the text they name, not by line number: the first edit moves every line below it, so the line numbers given here are those of the file before this task. Remove the `src/superclaude/templates/documents/skill_template.md` entry from `S1_S3_FILES` (lines 181 to 193; eleven entries become ten) and change the section comment at line 179 from "eleven-file set" to "ten-file set". Replace `S5_FILES = S1_S3_FILES[:6]` (line 194) by an explicit tuple of exactly `src/superclaude/agents/rf-qa.md`, `src/superclaude/agents/rf-qa-qualitative.md`, `src/superclaude/templates/documents/agent_template_qa.md`, `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` and `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md`, and directly after it add one module-level guard `assert set(S5_FILES) <= set(S1_S3_FILES)`. After the removal a bare `[:6]` would pull in `src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md`, which carries S1 to S3 but no S5 bullet. Delete section (g) by its content (lines 356 to 368 before any edit): the comment line `# --- (g) shared verdict suffixes kept ---`, `NO_CONDITIONAL_PASS` and `test_g_no_conditional_pass_kept` with its decorator (the sentence it checks exists only in the deleted file). Leave exactly two blank lines between the code before the removed block and the comment `# --- (h) sc-implement-protocol plugin twins ---` that follows it (the format check in Task 9 rejects more). Never leave an empty parametrize list, which pytest skips silently, and do not renumber the other check letters.

Acceptance criteria:
- T5.AC1: `S1_S3_FILES` has ten entries and none names the deleted template; `S5_FILES` is the explicit five-path tuple followed by the subset guard; `grep -n "NO_CONDITIONAL_PASS\|test_g_" tests/skills/test_review_severity_rule.py` prints nothing; the section comment says "ten-file set"; exactly two blank lines separate the code before the removed block from the section (h) comment.
- T5.AC2: `uv run pytest tests/skills/test_review_severity_rule.py -k "test_c_ or test_d_" -q` passes, including `test_c_s1_s3_copied_verbatim` for every remaining carrier (the tests and fixtures reflect the decision), and `uv run pytest tests/skills/test_review_severity_rule.py --collect-only -q` lists no `test_g_` item (not skipped); the output tail is saved in `./artifacts/t5-carriers.log`.
- T5.AC3: The dependents of `canonical_rule_bullets` still pass: `uv run pytest tests/skills/test_implement_severity_static.py tests/skills/test_review_severity_mapping.py tests/skills/test_spec_panel_review_loop.py tests/skills/test_spec_panel_stoprule.py -q` prints no failure.
(AC ids: T5.AC1 to T5.AC3; the plan file is .dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/TASK-WF-designSpec-20261222-091641.md)
Global constraints: ## Constraints

- Delete, do not replace. No new starter, redirect stub, alias or migration is added. No installer module changes: `src/superclaude/cli/install_templates.py`, `src/superclaude/cli/install_retired_files.py`, `pyproject.toml` and `Makefile` stay as they are. The retire step covers commands, skills and agents only, so an installed `~/.claude/templates/documents/skill_template.md` on upgraded workspaces stays; that is an accepted risk.
- Files this plan may change: `src/superclaude/templates/documents/skill_template.md` (deleted), `tests/skills/test_review_severity_rule.py`, `tests/skills/fixtures/review_severity_cap_edits.yaml`, `tests/skills/fixtures/review_severity_sweep_edits.yaml`, `tests/unit/test_cli_install.py`, `docs/developer-guide/review-severity-rule.md`; and only with the owner's yes: `.dev/review-severity-rule/cap-edits.yaml`, `.dev/review-severity-rule/sweep-edits.yaml` (owner decision 1) and `CHANGELOG.md` (owner decision 2).
- Not edited: `docs/developer-guide/agent-dispositions.md` (frozen audit snapshot), `docs/releases/v6.1.0.md` (published release record), the six install transcripts under `docs/testing/`, every other `.dev/` record, and the three held stage 4 records of issue 552 (the older and the revised plan `TASK-WF-blockerStage4-20261116-030206` and `TASK-WF-blockerStage4-20261117-170451` and the request `stage4-request.md` of the `BLOCKER-CLASSIFICATION-PROGRAM-20261115` folder): they check text inside the template, their review-cap check already prints 0 on today's tree, and issue 552 is closed with stage 4 held. They stay unchanged; their disposition goes into the reason text of the `.dev/tasks/` scan key and into the retirement evidence file.
- Issue 1572 (the skill creator, assigned to another person) is not touched in any way. Its work in progress could not be read when this plan was written. If it turns out to load, copy or name the old template, stop and record that as an open owner decision; nothing in this plan edits its files.
- Order matters. The new tests are added and run red before the template is deleted. The template is deleted (by `git rm` or plain removal) before the first `make sync-dev` of the implementation, because `make sync-dev` copies but never deletes and a leftover ignored copy `.claude/templates/documents/skill_template.md` makes `make verify-sync` fail (Makefile reverse loop) and with it `tests/cli/test_verify_sync_hooks.py::test_V1_clean_tree_exits_zero` inside `make test`. Never stage `.claude/` copies.
- The literal `skill_template.md` stays a plain string literal in the scan needle and in the absence test; never build it from pieces, or the exact scan keys of those two files go stale.
- Red evidence must come from assertion failures. An import error, collection error or missing fixture is not a valid red run.
- Test evidence goes under `./artifacts/`, the `artifacts/` folder of this plan's own package (never the project-root `artifacts/` folder). For any full test run keep only the summary line and the failure lines (issue 1591), never a whole verbose log.
- Environment: fix a red gate by fixing the environment (`make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755), then run one full test run alone, in the background. When waiting on that run, wait on the process itself or bound the wait; a wait loop on a marker line must also stop when the test process is gone. A failure that remains must be shown to fail identically on a clean copy of `origin/integration` and be named in the evidence file.
- If the session's launch guard blocks a command that names a `.claude` path, check or remove the one generated file through the file tools or end the message with a `DECISION NEEDED:` line naming that exact file; never widen the removal to the directory.
- Plain English, no em or en dashes in any changed text (guide row, changelog bullet, test docstrings and comments).
Start sha: da9ca4e7a1dd145561c8fabb135032330590b4cc
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t5-carriers.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t5-carriers.log
new file mode 100644
index 000000000..f58e6c202
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-091641/artifacts/t5-carriers.log
@@ -0,0 +1,3 @@
+====================== 23 passed, 34 deselected in 0.23s =======================
+0
+============================= 117 passed in 1.49s ==============================
diff --git a/tests/skills/test_review_severity_rule.py b/tests/skills/test_review_severity_rule.py
index 39e0cdbc8..623e6daa7 100644
--- a/tests/skills/test_review_severity_rule.py
+++ b/tests/skills/test_review_severity_rule.py
@@ -176,13 +176,12 @@ def test_a_no_any_severity_wording_in_tracked_primitives():
     assert not hits, "any-severity wording survives:\n" + "\n".join(hits)
 
 
-# --- (c) S1-S3 / S5 copies in the eleven-file set ---------------------------
+# --- (c) S1-S3 / S5 copies in the ten-file set ------------------------------
 
 S1_S3_FILES = (
     "src/superclaude/agents/rf-qa.md",
     "src/superclaude/agents/rf-qa-qualitative.md",
     "src/superclaude/templates/documents/agent_template_qa.md",
-    "src/superclaude/templates/documents/skill_template.md",
     "src/superclaude/templates/workflow/01_mdtm_template_generic_task.md",
     "src/superclaude/templates/workflow/02_mdtm_template_complex_task.md",
     "src/superclaude/rules/prompts/automated_qa_workflow_qa_prompt.md",
@@ -191,7 +190,14 @@ S1_S3_FILES = (
     "src/superclaude/rules/prompts/recruiting_expert_qa_prompt.md",
     "src/superclaude/agents/reflect-reviewer.md",
 )
-S5_FILES = S1_S3_FILES[:6]
+S5_FILES = (
+    "src/superclaude/agents/rf-qa.md",
+    "src/superclaude/agents/rf-qa-qualitative.md",
+    "src/superclaude/templates/documents/agent_template_qa.md",
+    "src/superclaude/templates/workflow/01_mdtm_template_generic_task.md",
+    "src/superclaude/templates/workflow/02_mdtm_template_complex_task.md",
+)
+assert set(S5_FILES) <= set(S1_S3_FILES)
 
 
 @pytest.mark.parametrize("rel", S1_S3_FILES)
@@ -353,21 +359,6 @@ def test_f_no_old_cap_numbers_outside_implement_protocol():
     )
 
 
-# --- (g) shared verdict suffixes kept ---------------------------------------
-
-NO_CONDITIONAL_PASS = "Only PASS or FAIL — no conditional pass."
-
-
-@pytest.mark.parametrize(
-    "rel",
-    [
-        "src/superclaude/templates/documents/skill_template.md",
-    ],
-)
-def test_g_no_conditional_pass_kept(rel):
-    assert NO_CONDITIONAL_PASS in _read(rel)
-
-
 # --- (h) sc-implement-protocol plugin twins ---------------------------------
 
 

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
