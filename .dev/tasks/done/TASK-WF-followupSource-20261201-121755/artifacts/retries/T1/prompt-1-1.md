22bc92d28b2f1f6ead25bbff1cba83698a04a720
Review one task for spec compliance.

Task brief: ## Task 1: Add the Secrets line to the brief head and update every golden that holds the head

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`: add one line to the `[head]` section, directly after the `Outward actions:` line and before the `Relaunch:` line, word for word equal to the `Secrets:` line in the template of section 5 of `src/superclaude/core/WORKER-CONTRACT.md`. Update the header comment of the template so it lists `Secrets:` among the fixed lines copied from the contract. In `tests/issue_pipeline/test_brief.py`: add the same `Secrets:` line to the `HEAD` constant (lines 21 to 30, between its `Outward actions:` and `Relaunch:` lines), which `test_golden_brief_per_allowed_status` compares with exact equality, and add `"Secrets:"` to the prefix tuple of `test_fixed_lines_equal_the_contract_template_word_for_word`. In `tests/skills/test_launch_prompt_handoff.py`, replace the assertion `"Secrets:" not in brief.build(452, "plan")` (the deferral pin from pull request 1017, in `test_c9_brief_is_unchanged`, near line 208) with an assertion that the brief holds exactly one `Secrets:` line equal to the contract line, and re-word that test's name and docstring so they no longer say the brief is unchanged. Also write the file `./artifacts/baseline-head.txt` holding the output of `git rev-parse HEAD` taken before any edit (the commit the branch starts from), for Task 6.

Acceptance criteria (ids as written here):
T1.AC1: `brief.build(452, "plan")` and `brief.build(452, "implement", None, "a" * 32, "full-submit")` each contain exactly one `Secrets:` line, equal to the contract line, placed after `Outward actions:`.
T1.AC2: `uv run pytest tests/issue_pipeline/test_brief.py tests/skills/test_launch_prompt_handoff.py tests/hooks/test_launch_level_guard_worker.py tests/issue_pipeline/test_handoff.py -q` passes, including `test_golden_brief_per_allowed_status` for all five rows; the callers of `brief.build` in `tests/hooks/test_launch_level_guard_worker.py` (lines 346 to 392) and `tests/issue_pipeline/test_handoff.py` (line 852) pass without edits.
T1.AC3: `test_output_holds_only_template_characters_plus_the_issue_number` still passes, so no issue text reaches the new line.
T1.AC4: `./artifacts/baseline-head.txt` holds one 40-hex line.
Global constraints: - Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
- The brief gets no issue text: every slot is filled from a validated integer, a closed stage word, a closed level word or a 32-hex nonce, and a refusal reason never repeats input. Tasks 1 to 3 widen the slot list on purpose (adding `{ROUND}` and `{PRS}`, both filled only from validated whole numbers) and update the template header and the module docstring of `brief.py` to say so.
- The audit and every closeout change only report: no new write to GitHub, no reopening, no edit of an issue; the words `Fixes`, `Closes` and `Refs` stay data that decide no item status.
- Do not change the `already_closed` branches of `cmd_issue` and `do_close` in `settle.sh`, and do not add rows to the `why` token table of `refs/settle.md` section 3 (a test counts its rows).
- Out of scope, deferred elsewhere: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop, cap and launch side (issue 799), text hygiene and a secrets redactor (issue 802).
Start sha: 22bc92d28b2f1f6ead25bbff1cba83698a04a720
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index 6425ca9b3..32ef45832 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -1,8 +1,9 @@
 # Worker brief template for a coordinator's worker (issue pipeline, plan Tasks 7 and 11).
 # One row per allowed Status (research, spec, plan, debug) at level none; the spec row has two routes,
 # chosen from the `spec-route:` line of issue-summary.md. Slots: {N} (a validated issue number) and
-# {STAGE} (one of the four closed stage words) only. The five fixed lines below are copied from
-# section 5 of src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The
+# {STAGE} (one of the four closed stage words) only. The six fixed lines below (Guard, Chain,
+# On a blocked gate, Local commit, Outward actions, Secrets) are copied from section 5 of
+# src/superclaude/core/WORKER-CONTRACT.md; a test keeps the two copies equal. The
 # Worktree line differs on purpose: the coordinator fills the path of the worktree the claim script
 # made. The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row
 # has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which
@@ -16,6 +17,7 @@ Local commit: not authorized
 Report directory: .dev/issues/{N}/worker-{STAGE}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
+Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
 [marker]
 Launch marker: [sc-launch:v1:{NONCE}]

diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index d5666ae9d..ae222ce70 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -26,6 +26,7 @@ Local commit: not authorized
 Report directory: .dev/issues/452/worker-{stage}
 Worktree: path:<existing worktree>
 Outward actions: none; the coordinator performs every push, PR, comment, install and paid run.
+Secrets: never print, log, commit, or write into a file, pull request or comment a token, password, API key, private key or credential; name the file that holds one, never its value. If a command prints one, copy it nowhere.
 Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
 """
 S = '"issue 452 @.dev/issues/452/issue-summary.md"'
@@ -325,6 +326,7 @@ def test_fixed_lines_equal_the_contract_template_word_for_word() -> None:
         "On a blocked gate:",
         "Local commit:",
         "Outward actions:",
+        "Secrets:",
     ):
         theirs = [line for line in block if line.startswith(prefix)]
         mine = [line for line in ours if line.startswith(prefix)]

diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index a6d69bc59..0a631a9be 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -205,10 +205,22 @@ def test_c9_skill_states_no_script_checks_the_choice():
     assert SKILL_SENTENCE in SKILL.read_text(encoding="utf-8")
 
 
-def test_c9_brief_is_unchanged():
+def test_c9_brief_carries_the_secrets_line_equal_to_the_contract():
+    """The coordinator brief holds the one `Secrets:` line of the contract (issue 790 follow-up)."""
     from superclaude.cli.issue_pipeline import brief
 
-    assert "Secrets:" not in brief.build(452, "plan")
+    contract = _contract_secrets_lines()
+    assert contract == [SECRETS]
+    for text in (
+        brief.build(452, "plan"),
+        brief.build(452, "implement", None, "a" * 32, "full-submit"),
+    ):
+        lines = text.splitlines()
+        assert [line for line in lines if line.startswith("Secrets:")] == contract
+        assert lines.index(contract[0]) == (
+            next(i for i, line in enumerate(lines) if line.startswith("Outward actions:"))
+            + 1
+        )
 
 
 # --- hand-back round block (owner ruling R2) -------------------------------

Codegraph context
index_state: fresh
checked_at: 2026-12-01T13:39:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task changes no Python symbol; it adds one template line and edits tests.
Dependents of the template (read through `brief._sections`, the only reader): `brief.build` callers outside the touched files are tests/hooks/test_launch_level_guard_worker.py (calls at lines 360, 365, 392) and tests/issue_pipeline/test_handoff.py (line 854); both only assert allowed or truthy results, so the new line does not change them.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t1-checks.log holds the pytest summary of the four named test files, the baseline head line and the Secrets line count and position for two briefs.
To verify the claims, read: src/superclaude/core/WORKER-CONTRACT.md (the `Secrets:` line of the section 5 template block), tests/issue_pipeline/test_brief.py lines 21 to 31 (HEAD constant) and the prefix tuple of `test_fixed_lines_equal_the_contract_template_word_for_word`, and tests/skills/test_launch_prompt_handoff.py (`test_c9_brief_carries_the_secrets_line_equal_to_the_contract`).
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
