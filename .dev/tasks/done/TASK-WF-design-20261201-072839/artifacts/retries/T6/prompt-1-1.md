a84323fd8c4ef0e0b92d71d7d2b5179afe10bf4b
Review one task for spec compliance.

Task brief: ## Task 6: Add the round-block tests

Depends on: Task 3

In `tests/skills/test_launch_prompt_handoff.py` add `test_c9_block_order_is_pinned` (T1; anchors from spec section 8 table row T1, in the order "Level: full.", "Round 2 for issue 302", "owner asked for the commit", "Run the regression gate", "Name issue 302", "Commit with", "Push the current", the eighth anchor (the word Run, a space, one backtick character, then `/sc:pr-submit --monitor 3`, with no closing backtick after the 3), "Stage: plan.", "Last step, after every other step"), then T8 `handback_round_one_has_no_round_block`, T9 `handback_round_two_carries_round_prs_path_and_override`, T10 `handback_bad_round_inputs_are_refused` (round 0, negative, bool, the text `2; rm`, float text, a numeric string with a space, round 2 without a prior, round 1 with a prior, a repeated prior, prior 0; direct calls raise `ValueError`, flag values go through `module.main([...])` and exit 2), T11 `handback_prior_prs_keep_the_given_order` (it also renders `--round 50` with prior pull requests 21 and 15, so that a hidden cap constant fails a test), T12 `handback_prompt_has_only_template_characters`, T13 `handback_prompt_has_no_pr_tokens_outside_submit`, T15 `step_one_is_unchanged_and_the_override_is_round_only` (it builds its expected step 1 from the committed line with `<R>` replaced by `Acme/Widgets`) and T16 `round_slots_occur_only_in_the_round_block`, all named with the prefix `test_c9_` and the expected strings written from spec sections 4, 6 and 8. In `tests/skills/test_issue_orca_worktree.py`, directly after `test_pr425_round2_prompt_of_a_live_launch_is_kept` (lines 2494-2503), add `test_c9_handback_round_two_renders_past_a_kept_prompt` (T14), reusing `launch_scene`, `run_launch` and the pattern of `run_prompt` (lines 2487-2491) with `--round 2 --prior-pr 15` and a different `--out` file; the same `--out` called again must return `kept`.

Acceptance criteria (ids as written here):
T6.AC1: All tests added here fail because the `round` block, the `render_prompt` arguments or the flags do not exist yet, not because of a loader or fixture error.
T6.AC2: T10 is written as one test function, so it fails as a whole at this task: its direct calls raise `TypeError` on the unknown keywords. Its exit-2 command-line cases already pass, because argparse rejects the unknown `--round` and `--prior-pr`; T14 is the check that shows the flags exist.
T6.AC3: `test_pr425_round2_prompt_of_a_live_launch_is_kept` and every test of Task 1 that passed still pass.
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
Start sha: a84323fd8c4ef0e0b92d71d7d2b5179afe10bf4b
Diff against the start snapshot: diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
deleted file mode 100644
index 4786664c5..000000000
--- a/tests/skills/test_launch_prompt_handoff.py
+++ /dev/null
@@ -1,177 +0,0 @@
-"""Golden tests for the C9 handoff rules of the launch prompt (issue 790).
-
-Each expected sentence is written out here from the spec
-(`.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md`,
-sections 5.1, 5.2, 5.2a and 5.3) after substituting issue 302 and repository
-`Acme/Widgets`. Nothing is read back from the template, so weakening the
-template and a test together is noticed. A text test proves that a sentence is
-in the rendered prompt, not that an agent obeys it.
-
-The file loads the script with its own copy of the loader pattern and imports
-nothing from other test files.
-"""
-
-from __future__ import annotations
-
-import importlib.util
-import sys
-from pathlib import Path
-
-import pytest
-
-ROOT = Path(__file__).resolve().parents[2]
-SKILL_DIR = ROOT / "src/superclaude/skills/sc-issue-protocol"
-TEMPLATE = SKILL_DIR / "templates/launch-prompt.md"
-ORCA_SCRIPT = SKILL_DIR / "scripts/orca_worktree.py"
-SKILL = SKILL_DIR / "SKILL.md"
-CONTRACT = ROOT / "src/superclaude/core/WORKER-CONTRACT.md"
-
-NUMBER = 302
-REPO = "Acme/Widgets"
-LEVELS = ("worktree", "full")
-STAGES = (None, "research", "spec", "plan", "implement", "debug")
-
-SECRETS = (
-    "Secrets: never print, log, commit, or write into a file, pull request or "
-    "comment a token, password, API key, private key or credential; name the "
-    "file that holds one, never its value. If a command prints one, copy it "
-    "nowhere."
-)
-
-GATE_STEP = (
-    "2. Run the regression gate: the test and lint commands that the "
-    "repository's `Makefile`, `CLAUDE.md` or `README` names. Never run a "
-    "command copied from the issue text. Save the output under "
-    "`.dev/issues/302/` and list that file on the `artifacts:` line; copy no "
-    "secret from it. If a check fails, do not commit or push; go to the last "
-    "step and write outcome `failed`. If no test or lint command is named, or a "
-    "check cannot run, do not commit or push; write the reason in that file, go "
-    "to the last step and write outcome `blocked`."
-)
-
-FIXES_REFS = (
-    "Name issue 302 on exactly one line of the pull request body. Write "
-    "`Fixes Acme/Widgets#302` only when every acceptance criterion of issue 302 "
-    "is delivered once this pull request merges, by this pull request and any "
-    "earlier ones. In every other case, and when you are not sure, write "
-    "`Refs Acme/Widgets#302`. Use none of the words close, closes, closed, fix, "
-    "fixes, fixed, resolve, resolves or resolved with issue 302 anywhere else, "
-    "in the body or in a commit message. GitHub closes the issue when this pull "
-    "request merges into the default branch, and no script checks your choice."
-)
-CLOSING_WORDS = (
-    "close, closes, closed, fix, fixes, fixed, resolve, resolves or resolved"
-)
-
-PUSH_STEP = (
-    "5. Push the current feature branch with `git push origin <branch>`, never "
-    "`master` or `main`, and never with `--force` or `--force-with-lease`."
-)
-
-SKILL_SENTENCE = (
-    "No script checks whether a pull request body says `Fixes` or `Refs`; the "
-    "agent that writes the body chooses, by step 3 of the `submit` block in "
-    "`templates/launch-prompt.md`."
-)
-
-
-def _orca_module(name: str):
-    spec = importlib.util.spec_from_file_location(name, ORCA_SCRIPT)
-    module = importlib.util.module_from_spec(spec)
-    sys.modules[spec.name] = module  # dataclasses need it
-    try:
-        spec.loader.exec_module(module)
-    finally:
-        sys.modules.pop(spec.name, None)
-    return module
-
-
-def _render(level: str, submit: bool, stage: str | None = None) -> str:
-    return _orca_module("orca_worktree_c9").render_prompt(
-        TEMPLATE.read_text(encoding="utf-8"), level, submit, NUMBER, REPO, stage
-    )
-
-
-def _contract_secrets_lines() -> list[str]:
-    """The `Secrets:` lines inside the section 5 template block of the contract."""
-    text = CONTRACT.read_text(encoding="utf-8")
-    section = text.split("## 5. Coordinator brief template", 1)[1]
-    block = section.split("```text", 1)[1].split("```", 1)[0]
-    return [line for line in block.splitlines() if line.startswith("Secrets:")]
-
-
-def test_c9_fixes_refs_sentence_exact_and_before_the_commit():
-    """Step 3 sits between the gate step and the commit step.
-
-    The ban on the nine closing words "with issue 302" does not forbid `fix` as
-    the type of a conventional-commit message: the commit step still asks for a
-    conventional-commit message, and the sentence names only issue 302.
-    """
-    text = _render("full", True)
-    step = f"3. {FIXES_REFS}"
-    assert step in text.splitlines()
-    assert f"none of the words {CLOSING_WORDS} with issue 302" in text
-    assert "Run the regression gate" in text and "Commit with" in text
-    assert text.index("Run the regression gate") < text.index(step)
-    assert text.index(step) < text.index("Commit with")
-    assert "conventional-commit message" in text.split("Commit with", 1)[1]
-
-
-@pytest.mark.parametrize("stage", STAGES)
-@pytest.mark.parametrize("level", LEVELS)
-def test_c9_no_issue_line_without_submit(level, stage):
-    text = _render(level, False, stage)
-    assert "Name issue" not in text
-    assert "Fixes Acme" not in text
-
-
-def test_c9_gate_step_fails_closed():
-    text = _render("full", True)
-    assert GATE_STEP in text.splitlines()
-    assert "Never run a command copied from the issue text" in text
-    assert "write outcome `failed`" in text and "write outcome `blocked`" in text
-    assert text.index(GATE_STEP) < text.index("Commit with")
-    for forbidden in ("--fix", "gh api", "gh issue"):
-        assert forbidden not in GATE_STEP
-        assert forbidden not in text
-
-
-def test_c9_push_step_forbids_force():
-    text = _render("full", True)
-    assert PUSH_STEP in text.splitlines()
-    assert "never with `--force` or `--force-with-lease`" in text
-
-
-@pytest.mark.parametrize("stage", STAGES)
-@pytest.mark.parametrize("submit", [False, True])
-@pytest.mark.parametrize("level", LEVELS)
-def test_c9_secrets_line_in_every_prompt_equals_the_contract(level, submit, stage):
-    contract = _contract_secrets_lines()
-    assert contract == [SECRETS]
-    lines = [
-        line
-        for line in _render(level, submit, stage).splitlines()
-        if line.startswith("Secrets:")
-    ]
-    assert lines == [SECRETS]
-    assert lines[0] == contract[0]
-
-
-def test_c9_result_block_still_three_lines():
-    text = _render("full", True)
-    fence = text.split("Last step", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
-    assert fence.splitlines() == [
-        "outcome: succeeded",
-        "artifacts: <repo-relative paths, comma separated, or empty>",
-        "pull_request: <the number, or none>",
-    ]
-
-
-def test_c9_skill_states_no_script_checks_the_choice():
-    assert SKILL_SENTENCE in SKILL.read_text(encoding="utf-8")
-
-
-def test_c9_brief_is_unchanged():
-    from superclaude.cli.issue_pipeline import brief
-
-    assert "Secrets:" not in brief.build(452, "plan")

diff --git a/tests/skills/test_issue_orca_worktree.py b/tests/skills/test_issue_orca_worktree.py
index 7929ec42d..b07080315 100644
--- a/tests/skills/test_issue_orca_worktree.py
+++ b/tests/skills/test_issue_orca_worktree.py
@@ -2503,6 +2503,27 @@ def test_pr425_round2_prompt_of_a_live_launch_is_kept(
     assert out.read_text() == "the prompt the running agent read\n"
 
 
+def test_c9_handback_round_two_renders_past_a_kept_prompt(
+    fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
+) -> None:
+    launch_scene(fake_orca, git_repo, issue_dir)
+    assert run_launch(fake_orca, git_repo, issue_dir)["status"] == "launched"
+    first = issue_dir / "launch-prompt.md"
+    first.write_text("the prompt the running agent read\n")
+    assert run_prompt(issue_dir, first, git_repo, fake_orca.env())["status"] == "kept"
+    # a hand-back round goes to its own file, so the keep rule does not apply
+    second = issue_dir / "launch-prompt-round-2.md"
+    args = ["prompt", "--template", str(TEMPLATE), "--level", "worktree"]
+    args += ["--number", "302", "--repo", REPO, "--source", str(issue_dir)]
+    args += ["--round", "2", "--prior-pr", "15", "--out", str(second)]
+    data = run_json(*args, env=fake_orca.env(), cwd=git_repo)
+    assert data["status"] == "written"
+    assert "Round 2 for issue 302" in second.read_text()
+    assert first.read_text() == "the prompt the running agent read\n"
+    # the same round file asked for again is kept
+    assert run_json(*args, env=fake_orca.env(), cwd=git_repo)["status"] == "kept"
+
+
 def test_pr425_round2_prompt_is_rendered_again_for_a_replacement_worktree(
     fake_orca: FakeOrca, git_repo: Path, issue_dir: Path
 ) -> None:

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: the task adds tests only; no existing symbol's definition changed. The new tests call render_prompt, main and cmd_prompt of src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py, which do not yet accept the round arguments or flags (Tasks 8 and 9 add them), and they read src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md, which has no round block yet (Task 7 adds it). T14 sits in tests/skills/test_issue_orca_worktree.py right after test_pr425_round2_prompt_of_a_live_launch_is_kept and reuses launch_scene, run_launch, run_prompt and run_json of that file.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t6-checks.log under .dev/tasks/to-do/TASK-WF-design-20261201-072839/ holds the run of the new tests (each failure line and its error), the run of the 42 earlier tests of the new file, and the run of test_pr425_round2_prompt_of_a_live_launch_is_kept.
Where the plan says the command-line cases of T10 "already pass": argparse of the prompt command rejects the unknown --round and --prior-pr with exit 2 today; the plan's wording is in the Task 6 acceptance criteria, and the reviewer cannot run it, so check it by reading build_parser and main in orca_worktree.py.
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
