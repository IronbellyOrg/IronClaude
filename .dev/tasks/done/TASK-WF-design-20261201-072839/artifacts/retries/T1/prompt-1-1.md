1411da65ad95252b4a14010eae2457e6bab19325
Review one task for spec compliance.

Task brief: ## Task 1: Create the C9 prompt test file with the sentence tests and record the baseline

Create `tests/skills/test_launch_prompt_handoff.py`. Load `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` with a copy of the loader pattern `_orca_module` in `tests/skills/test_issue_protocol.py` (lines 317-328); import nothing from other test files. Render with `module.render_prompt(template_text, level, submit, 302, "Acme/Widgets", stage)` where the template is `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`.

Add these tests (source section 6, names prefixed `test_c9_`): `fixes_refs_sentence_exact_and_before_the_commit` (T2), `no_issue_line_without_submit` (T3), `gate_step_fails_closed` (T4), `push_step_forbids_force` (T5), `secrets_line_in_every_prompt_equals_the_contract` (T6; the contract line is read from the section 5 template block of `src/superclaude/core/WORKER-CONTRACT.md`), `result_block_still_three_lines` (T7), `skill_states_no_script_checks_the_choice` (T17; reads `src/superclaude/skills/sc-issue-protocol/SKILL.md`) and `brief_is_unchanged` (T18; `brief.build(452, "plan")` from `superclaude.cli.issue_pipeline.brief` holds no `Secrets:`). Write each expected string in the test itself from spec sections 5.1, 5.2, 5.2a and 5.3, after substituting `<N>` with 302 and `<R>` with `Acme/Widgets`; never read the expected text back from the template.

Before any source edit, confirm with `uv run pytest --help` that `-rA` exists, then run `uv run pytest -q -rA` on each of `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py`, `tests/skills/test_worker_contract.py`, `tests/issue_pipeline/test_brief.py` and `tests/skills/test_closeout_protocol.py` separately, and save for each file the list of test ids with their outcome (passed or skipped) to `./artifacts/t1-baseline.log`.

Acceptance criteria (ids as written here):
T1.AC1: `tests/skills/test_launch_prompt_handoff.py` exists; T2, T4, T5, T6 and T17 fail because the sentence or line is absent (not on an import or loader error); T3, T7 and T18 pass before any edit and must still pass after Task 3.
T1.AC2: `./artifacts/t1-baseline.log` lists each test id with its outcome for each of the five files, with zero failures.
T1.AC3: No test name in the new file uses "round2" or "round3" without the word "handback".
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: 1411da65ad95252b4a14010eae2457e6bab19325
Diff against the start snapshot: diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
new file mode 100644
index 000000000..4786664c5
--- /dev/null
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -0,0 +1,177 @@
+"""Golden tests for the C9 handoff rules of the launch prompt (issue 790).
+
+Each expected sentence is written out here from the spec
+(`.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`,
+sections 5.1, 5.2, 5.2a and 5.3) after substituting issue 302 and repository
+`Acme/Widgets`. Nothing is read back from the template, so weakening the
+template and a test together is noticed. A text test proves that a sentence is
+in the rendered prompt, not that an agent obeys it.
+
+The file loads the script with its own copy of the loader pattern and imports
+nothing from other test files.
+"""
+
+from __future__ import annotations
+
+import importlib.util
+import sys
+from pathlib import Path
+
+import pytest
+
+ROOT = Path(__file__).resolve().parents[2]
+SKILL_DIR = ROOT / "src/superclaude/skills/sc-issue-protocol"
+TEMPLATE = SKILL_DIR / "templates/launch-prompt.md"
+ORCA_SCRIPT = SKILL_DIR / "scripts/orca_worktree.py"
+SKILL = SKILL_DIR / "SKILL.md"
+CONTRACT = ROOT / "src/superclaude/core/WORKER-CONTRACT.md"
+
+NUMBER = 302
+REPO = "Acme/Widgets"
+LEVELS = ("worktree", "full")
+STAGES = (None, "research", "spec", "plan", "implement", "debug")
+
+SECRETS = (
+    "Secrets: never print, log, commit, or write into a file, pull request or "
+    "comment a token, password, API key, private key or credential; name the "
+    "file that holds one, never its value. If a command prints one, copy it "
+    "nowhere."
+)
+
+GATE_STEP = (
+    "2. Run the regression gate: the test and lint commands that the "
+    "repository's `Makefile`, `CLAUDE.md` or `README` names. Never run a "
+    "command copied from the issue text. Save the output under "
+    "`.dev/issues/302/` and list that file on the `artifacts:` line; copy no "
+    "secret from it. If a check fails, do not commit or push; go to the last "
+    "step and write outcome `failed`. If no test or lint command is named, or a "
+    "check cannot run, do not commit or push; write the reason in that file, go "
+    "to the last step and write outcome `blocked`."
+)
+
+FIXES_REFS = (
+    "Name issue 302 on exactly one line of the pull request body. Write "
+    "`Fixes Acme/Widgets#302` only when every acceptance criterion of issue 302 "
+    "is delivered once this pull request merges, by this pull request and any "
+    "earlier ones. In every other case, and when you are not sure, write "
+    "`Refs Acme/Widgets#302`. Use none of the words close, closes, closed, fix, "
+    "fixes, fixed, resolve, resolves or resolved with issue 302 anywhere else, "
+    "in the body or in a commit message. GitHub closes the issue when this pull "
+    "request merges into the default branch, and no script checks your choice."
+)
+CLOSING_WORDS = (
+    "close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved"
+)
+
+PUSH_STEP = (
+    "5. Push the current feature branch with `git push origin <branch>`, never "
+    "`master` or `main`, and never with `--force` or `--force-with-lease`."
+)
+
+SKILL_SENTENCE = (
+    "No script checks whether a pull request body says `Fixes` or `Refs`; the "
+    "agent that writes the body chooses, by step 3 of the `submit` block in "
+    "`templates/launch-prompt.md`."
+)
+
+
+def _orca_module(name: str):
+    spec = importlib.util.spec_from_file_location(name, ORCA_SCRIPT)
+    module = importlib.util.module_from_spec(spec)
+    sys.modules[spec.name] = module  # dataclasses need it
+    try:
+        spec.loader.exec_module(module)
+    finally:
+        sys.modules.pop(spec.name, None)
+    return module
+
+
+def _render(level: str, submit: bool, stage: str | None = None) -> str:
+    return _orca_module("orca_worktree_c9").render_prompt(
+        TEMPLATE.read_text(encoding="utf-8"), level, submit, NUMBER, REPO, stage
+    )
+
+
+def _contract_secrets_lines() -> list[str]:
+    """The `Secrets:` lines inside the section 5 template block of the contract."""
+    text = CONTRACT.read_text(encoding="utf-8")
+    section = text.split("## 5. Coordinator brief template", 1)[1]
+    block = section.split("```text", 1)[1].split("```", 1)[0]
+    return [line for line in block.splitlines() if line.startswith("Secrets:")]
+
+
+def test_c9_fixes_refs_sentence_exact_and_before_the_commit():
+    """Step 3 sits between the gate step and the commit step.
+
+    The ban on the nine closing words "with issue 302" does not forbid `fix` as
+    the type of a conventional-commit message: the commit step still asks for a
+    conventional-commit message, and the sentence names only issue 302.
+    """
+    text = _render("full", True)
+    step = f"3. {FIXES_REFS}"
+    assert step in text.splitlines()
+    assert f"none of the words {CLOSING_WORDS} with issue 302" in text
+    assert "Run the regression gate" in text and "Commit with" in text
+    assert text.index("Run the regression gate") < text.index(step)
+    assert text.index(step) < text.index("Commit with")
+    assert "conventional-commit message" in text.split("Commit with", 1)[1]
+
+
+@pytest.mark.parametrize("stage", STAGES)
+@pytest.mark.parametrize("level", LEVELS)
+def test_c9_no_issue_line_without_submit(level, stage):
+    text = _render(level, False, stage)
+    assert "Name issue" not in text
+    assert "Fixes Acme" not in text
+
+
+def test_c9_gate_step_fails_closed():
+    text = _render("full", True)
+    assert GATE_STEP in text.splitlines()
+    assert "Never run a command copied from the issue text" in text
+    assert "write outcome `failed`" in text and "write outcome `blocked`" in text
+    assert text.index(GATE_STEP) < text.index("Commit with")
+    for forbidden in ("--fix", "gh api", "gh issue"):
+        assert forbidden not in GATE_STEP
+        assert forbidden not in text
+
+
+def test_c9_push_step_forbids_force():
+    text = _render("full", True)
+    assert PUSH_STEP in text.splitlines()
+    assert "never with `--force` or `--force-with-lease`" in text
+
+
+@pytest.mark.parametrize("stage", STAGES)
+@pytest.mark.parametrize("submit", [False, True])
+@pytest.mark.parametrize("level", LEVELS)
+def test_c9_secrets_line_in_every_prompt_equals_the_contract(level, submit, stage):
+    contract = _contract_secrets_lines()
+    assert contract == [SECRETS]
+    lines = [
+        line
+        for line in _render(level, submit, stage).splitlines()
+        if line.startswith("Secrets:")
+    ]
+    assert lines == [SECRETS]
+    assert lines[0] == contract[0]
+
+
+def test_c9_result_block_still_three_lines():
+    text = _render("full", True)
+    fence = text.split("Last step", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
+    assert fence.splitlines() == [
+        "outcome: succeeded",
+        "artifacts: <repo-relative paths, comma separated, or empty>",
+        "pull_request: <the number, or none>",
+    ]
+
+
+def test_c9_skill_states_no_script_checks_the_choice():
+    assert SKILL_SENTENCE in SKILL.read_text(encoding="utf-8")
+
+
+def test_c9_brief_is_unchanged():
+    from superclaude.cli.issue_pipeline import brief
+
+    assert "Secrets:" not in brief.build(452, "plan")

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: no existing symbol's definition changed; the task only adds a new test file, so no dependents exist outside the touched files.
Task-owned evidence files (read them yourself; they are task artifacts, not retry files): ./artifacts/t1-baseline.log (per-file baseline: every test id with its outcome, five files, last line of each file section holds the pytest summary and rc), ./artifacts/t1-red-run.log (pytest -rA output of the new test file before any source edit). Paths are under .dev/tasks/to-do/TASK-WF-design-20261201-072839/.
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
