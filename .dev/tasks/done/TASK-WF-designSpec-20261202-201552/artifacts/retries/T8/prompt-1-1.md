540ab9898ae9011dbc35e0d8b7893dfdc25fd8ef
Review one task for spec compliance.

Task brief: ## Task 8: Add the hook tests

Depends on: Task 7

Task 7 already updated the placeholder inputs of the existing handoff tests. Add tests (requirements TR-05 handoff part, TR-06, TR-07 verb and handoff part, TR-12, TR-29 and TR-30 at the CLI level; `./source.md` section 8).

- Add tests: the issue 963 shape for a feature complex summary is refused with `refused:route-floor` and no record is written; the same call for a held chain is written; a `--stage plan` option with an ordinary prompt does not exempt; a launch prompt with a rendered `Stage: spec. ` line exempts; the verb `route-floor check` and `handoff-create` give the same decision for the same three files (parity); a failed outcome with no input files is still written; the refusal output holds the reason word and no launch advice; an unknown level with a violating chain is refused as `bad-level`; a design step with no `--output` and one with no append are refused for a non-stage claim and not for a stage claim.
- Add tests for the verb as step 2a calls it (no `--launch-prompt`): a feature medium chain with a design step without `--output`, and one without the append, each exit 1 with the reasons `design-output-missing` and `design-append-missing`; the default rows exit 0.

Acceptance criteria:
- `uv run pytest tests/issue_pipeline` passes (every existing handoff test still passes with the updated inputs).
- A test that calls `handoff-create` with no network access available passes (the hook makes no GitHub or network call).

AC ids (source order):
T8.AC1: `uv run pytest tests/issue_pipeline` passes (every existing handoff test still passes with the updated inputs).
T8.AC2: A test that calls `handoff-create` with no network access available passes (the hook makes no GitHub or network call).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 540ab9898ae9011dbc35e0d8b7893dfdc25fd8ef
Diff against the start snapshot: diff --git a/tests/issue_pipeline/test_handoff_cli.py b/tests/issue_pipeline/test_handoff_cli.py
index cc692bdc8..76a102f5f 100644
--- a/tests/issue_pipeline/test_handoff_cli.py
+++ b/tests/issue_pipeline/test_handoff_cli.py
@@ -5,12 +5,20 @@ from __future__ import annotations
 import fcntl
 import hashlib
 import json
+import socket
+import subprocess
 from pathlib import Path
 
 import pytest
 from click.testing import CliRunner
 
 from superclaude.cli.issue_pipeline.cli import issue_pipeline_group
+from tests.issue_pipeline.test_route_floor import (
+    PLACEHOLDER,
+    ROWS,
+    STAGE_PROMPT,
+    summary,
+)
 
 ISSUE = 949
 REPO = "IronbellyOrg/IronClaude"
@@ -248,3 +256,183 @@ def test_full_submit_is_created_listed_and_its_reservation_is_refused(
     assert out["revision"] == 1
     assert not list((folder / "handoff").glob("*.start-intent"))
     assert _show(folder)[0]["revision"] == 1
+
+
+# --- the route floor check of handoff-create (issue 1083) ---
+
+FEATURE_COMPLEX = summary("feature", "complex")
+FEATURE_MEDIUM = summary("feature", "medium")
+# the issue 963 shape: a plan and a build step with no brainstorm and no design step
+NO_BRAINSTORM = (
+    "1. `/sc:workflow <brainstorm dir>/design-spec.md --depth standard --handoff none`\n"
+    "2. `/sc:implement <plan path>`\n"
+)
+HELD = ROWS["Feature, complex"]
+
+
+def _floor_inputs(
+    tmp_path: Path, summary_text: str, steps_text: str, prompt: str | None = None
+) -> dict[str, Path]:
+    texts = {
+        "launch-prompt.md": prompt or "text of launch-prompt.md\n",
+        "next-steps.md": steps_text,
+        "issue-summary.md": summary_text,
+    }
+    files = {}
+    for name, text in texts.items():
+        path = tmp_path / name
+        path.write_text(text)
+        files[name] = path
+    return files
+
+
+def _verb(files: dict[str, Path], *, with_prompt: bool = True):
+    args = [
+        "route-floor", "check",
+        "--summary", str(files["issue-summary.md"]),
+        "--next-steps", str(files["next-steps.md"]),
+    ]  # fmt: skip
+    if with_prompt:
+        args += ["--launch-prompt", str(files["launch-prompt.md"])]
+    return _run(*args)
+
+
+def test_issue_963_shape_for_a_feature_complex_is_refused_and_writes_no_record(
+    folder, tmp_path
+) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
+    res = _run(*_create_args(folder, files))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:route-floor"
+    assert "launch" not in res.output  # a reason word only, no advice
+    assert _show(folder) == []
+
+
+def test_a_held_chain_is_written(folder, tmp_path) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, HELD)
+    res = _run(*_create_args(folder, files))
+    assert res.exit_code == 0, res.output
+    assert json.loads(res.output)["status"] == "written"
+    assert len(_show(folder)) == 1
+
+
+def test_a_stage_option_with_an_ordinary_prompt_does_not_exempt(
+    folder, tmp_path
+) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
+    res = _run(*_create_args(folder, files, **{"--stage": "plan"}))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:route-floor"
+    assert _show(folder) == []
+
+
+def test_a_rendered_stage_block_in_the_launch_prompt_exempts(folder, tmp_path) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM, prompt=STAGE_PROMPT)
+    res = _run(*_create_args(folder, files, **{"--stage": "spec"}))
+    assert res.exit_code == 0, res.output
+    assert len(_show(folder)) == 1
+    verb = _verb(files)
+    assert verb.exit_code == 0
+    assert verb.output.splitlines()[0] == "route floor: not applicable (stage)"
+
+
+@pytest.mark.parametrize(
+    "summary_text,steps_text,prompt",
+    [
+        (FEATURE_COMPLEX, NO_BRAINSTORM, None),
+        (FEATURE_COMPLEX, HELD, None),
+        (FEATURE_COMPLEX, NO_BRAINSTORM, STAGE_PROMPT),
+        (summary("bug", "complex"), NO_BRAINSTORM, None),
+        (summary("feature", "simple"), NO_BRAINSTORM, None),
+        (FEATURE_COMPLEX, "1. `/sc:workflow x`\n", None),
+    ],
+    ids=["violated", "held", "stage", "bug", "simple-feature", "one-step"],
+)
+def test_the_verb_and_handoff_create_give_the_same_decision(
+    folder, tmp_path, summary_text, steps_text, prompt
+) -> None:
+    files = _floor_inputs(tmp_path, summary_text, steps_text, prompt)
+    verb = _verb(files)
+    create = _run(*_create_args(folder, files))
+    # exit 1 of the verb is the refusal route-floor; exit 0 is a written record
+    assert verb.exit_code == create.exit_code
+    assert (create.output.strip() == "refused:route-floor") == (verb.exit_code == 1)
+    assert len(_show(folder)) == (0 if verb.exit_code == 1 else 1)
+
+
+def test_a_failed_or_blocked_outcome_is_not_checked(folder, tmp_path) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
+    res = _run(
+        *_create_args(
+            folder,
+            files,
+            **{"--outcome": "failed", "--reason": "worktree-failed", "--path": None},
+        )
+    )
+    assert res.exit_code == 0, res.output
+    assert json.loads(res.output)["status"] == "written"
+    (rec,) = _show(folder)
+    assert rec["outcome"] == "failed"
+
+
+def test_an_unknown_level_with_a_violating_chain_is_bad_level(folder, tmp_path) -> None:
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, NO_BRAINSTORM)
+    res = _run(*_create_args(folder, files, **{"--level": "everything"}))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:bad-level"
+    assert _show(folder) == []
+
+
+def _no_output(text: str) -> str:
+    return text.replace(f" --output {PLACEHOLDER}", "")
+
+
+def _no_append(text: str) -> str:
+    return "\n".join(line for line in text.split("\n") if not line.startswith("3. "))
+
+
+@pytest.mark.parametrize(
+    "change,word",
+    [(_no_output, "design-output-missing"), (_no_append, "design-append-missing")],
+)
+def test_a_design_step_without_output_or_append_is_refused_unless_a_stage_claim(
+    folder, tmp_path, change, word
+) -> None:
+    broken = change(ROWS["Feature, medium"])
+    assert broken != ROWS["Feature, medium"]
+    files = _floor_inputs(tmp_path, FEATURE_MEDIUM, broken)
+    res = _run(*_create_args(folder, files))
+    assert res.exit_code == 1
+    assert res.output.strip() == "refused:route-floor"
+    assert _show(folder) == []
+    # the verb names the word, as step 2a calls it (no --launch-prompt)
+    verb = _verb(files, with_prompt=False)
+    assert verb.exit_code == 1
+    assert verb.output.splitlines()[0] == f"route floor: violated: {word}"
+    # a claim made with --stage (a rendered stage block) is not judged
+    staged = _floor_inputs(tmp_path, FEATURE_MEDIUM, broken, prompt=STAGE_PROMPT)
+    res = _run(*_create_args(folder, staged, **{"--stage": "spec"}))
+    assert res.exit_code == 0, res.output
+
+
+@pytest.mark.parametrize("name", sorted(ROWS))
+def test_the_default_rows_pass_the_verb_without_a_launch_prompt(tmp_path, name) -> None:
+    kind, complexity = (part.lower() for part in name.split(", "))
+    files = _floor_inputs(tmp_path, summary(kind, complexity), ROWS[name])
+    res = _verb(files, with_prompt=False)
+    assert res.exit_code == 0, (name, res.output)
+
+
+def test_handoff_create_makes_no_network_call(folder, tmp_path, monkeypatch) -> None:
+    def refuse(*args, **kwargs):
+        raise AssertionError("handoff-create reached for the network or a process")
+
+    monkeypatch.setattr(socket.socket, "connect", refuse)
+    monkeypatch.setattr(socket, "create_connection", refuse)
+    monkeypatch.setattr(subprocess, "Popen", refuse)
+    files = _floor_inputs(tmp_path, FEATURE_COMPLEX, HELD)
+    assert _run(*_create_args(folder, files)).exit_code == 0
+    other = tmp_path / "second"
+    other.mkdir()
+    bad = _floor_inputs(other, FEATURE_COMPLEX, NO_BRAINSTORM)
+    assert _run(*_create_args(folder, bad)).exit_code == 1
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
