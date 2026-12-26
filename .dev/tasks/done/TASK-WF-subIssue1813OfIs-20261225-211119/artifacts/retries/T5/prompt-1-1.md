eaf512d2546b840af7a804987fe08a3fc3f409a1
Review one task for spec compliance.

Task brief: 
## Task 5: Run the checks on resume, before the old completion file is removed

Depends on: Task 4

In `_run_resume_branch` (`src/superclaude/cli/swarm/commands.py`, line 2650): after the job is rebuilt by `resume_mode` (the `ResumeDelimitersError` refusal is at lines 2778 to 2781) and the workers still to be sent are known (`remaining_indices`, lines 2823 to 2825), and before the old completion file is removed (`(output_path / DONE_SENTINEL_FILENAME).unlink()`, line 2987), call the two functions of Task 4 on the rebuilt job, under these rules (finding B4):

- The next-command check runs on every resume.
- The recipe check runs only when at least one worker remains to be sent and the rebuilt recipe (`recipe_name`, line 2807) is not empty. That is the same condition under which resume uses the recipe today (line 3029: `if redispatched and recipe_name`). A record written before deliverable 03 saved no recipe, and for a `custom` lens its rebuilt recipe is empty (`preflight.py` lines 2191 to 2192); such a record resumes as today (rule R5). A resume with nothing to send does not use the recipe and is not refused for it.

A failure prints the same rule block as a first run and exits with `EXIT_INVALID` (1). This holds with and without `--force-relens` (with it, the recipe and the template come from the live lens). Nothing is written before the refusal. Source: section D4, design decision item 4; sub-issue item 4. The two limits on the recipe check narrow item 4 of the sub-issue text; Task 10 says so in the pull request notes.

Write the tests first, in `tests/swarm/test_resume_context.py`.

- Refused: a job record whose saved recipe is changed to an unregistered name, and one whose saved next-command template has an unbalanced brace, each resumed with and without `--force-relens` where the fault survives the flag (with `--force-relens` the live lens supplies both values, so the fault is injected through a replaced lens resolver). Each record comes from a finished practice run, so the folder holds an older `done.json`; one worker's files are then removed, so the resume has work to do and reaches the line that removes `done.json`. Each is refused with exit 1, the rule name is in the error text, and every earlier file in the folder, the old `done.json` included, is byte for byte unchanged. These fail today because the old `done.json` is removed before the bad recipe or template is noticed.
- Still resumes, older record: a record whose rebuilt recipe is empty (the saved recipe fields removed, as in a record from before deliverable 03), one worker's files removed: the resume is not refused by the recipe rule and ends as it does today. Passes today; its own test, named as passing in the fail log.
- Still resumes, nothing to send: a finished record with an unregistered saved recipe and no worker to send: the resume rebuilds the result and exits 0. Passes today; its own test, named as passing in the fail log.

Existing pin that changes (rule R4), finding M1: `tests/swarm/test_force_relens.py` line 88 sets `MUTATED_RECIPE` to `verdict-only-v1`, a name that is not registered (the registered name is `verdict_only_v1`, `src/superclaude/cli/swarm/recipes/__init__.py` lines 183 to 190). The test at line 383 (`test_cli_resume_force_relens_uses_live_lens`) sends every worker again with that recipe and expects exit 0, so it would now be refused. Change the constant to `verdict_only_v1`; the test's own assertions (lines 442 and 449) compare with the constant and stay as they are. The test at line 513 has nothing to send and passes with either value. Named in `./artifacts/pr-notes.md`.

Acceptance criteria:
- [T5.AC1] `./artifacts/t5-fail.log` and `./artifacts/t5-pass.log` hold the new tests before and after the change.
- [T5.AC2] `tests/swarm/test_resume_context.py`, `tests/swarm/test_force_relens.py` and `tests/swarm/test_resume_crash_recovery.py` pass; the only edit in `tests/swarm/test_force_relens.py` is the constant at line 88.
- [T5.AC3] A resume of a record with a valid recipe and template is unchanged.
- [T5.AC4] Start state: none, reads no runtime id at start: src/superclaude/cli/swarm/commands.py:2650

Global constraints: 
## Constraints

- Scope is deliverable D4 of the source only (findings C-0388, C-0462, C-0464). No change for any other deliverable, no new command option, and no change of an exit code other than the ones the source names (exit codes in general belong to deliverable D5).
- This plan replaces a first plan that failed its review. Reference 3 of the source lists that review's findings; each one is built into the task it belongs to and is named there by its id (B1 to B4, M1 to M10, N1, N2).
- Order: deliverables 01, 02 and 03 are merged, so nothing waits. This work may run beside deliverable 06 only.
- Line numbers in this plan were read at commit `34bcf5b39`. Line numbers inside References 1 and 2 of `./source.md` are older and are leads only.
- No model call and no real swarm run. Tests use the stub transport, `httpx.MockTransport`, a patched `dispatch_wave1`, or the real transport builder with the proxy variables unset or set to dummy values and the send step replaced (rule R2 of the source). Every test command runs with `T2ProxyKey` unset (`env -u T2ProxyKey`).
- Failing first (rule R1): each new test is run before its code change and must fail for the reason the source gives, unless the task says it passes today. A case that passes today is its own test. The failing output and the passing output are saved under `./artifacts/`.
- "Pass" for a test file or a test command means no failure and only the skips the test files themselves declare (`tests/swarm/test_tmux_detached.py` and `tests/swarm/test_resume_crash_recovery.py` skip some cases on every machine).
- Moves first (rule R8): Task 1 and the first half of Task 3 are pure moves. After each, one run of `uv run pytest tests/swarm` is saved before behaviour changes.
- Apart from those runs, only the test files a task names are run while building. The full `uv run pytest tests/swarm`, `uv run pytest tests/cli/reflect` (the transport call path changes) and `make lint` are the executor's gate before the single commit (rule R3).
- Lesson 1 of the last pull request: the code that builds the model pool has a first-run form (`run_cmd`) and a resume form (`_run_resume_branch`). Task 6 tests both with the real builder `_resolve_run_transport_factory`, not only with a replaced one.
- Lesson 2 of the last pull request: a generated record of more than 1000 lines is not committed. Task 10 lists each such file with its sha256 in `./artifacts/raw-records.md` and the list is checked before the commit.
- Old job records (rule R5): this work adds no field to the job record. `contract_version` stays `"1.0"`. Resume never rewrites `manifest.json`. A record written before deliverable 03, whose rebuilt recipe is empty, still resumes (Task 5).
- An existing test that pins the faulty behaviour is changed in this work and named in `./artifacts/pr-notes.md` with the reason; no other test is loosened (rule R4).
- No file is removed or moved, and frozen expected output under `fixtures/` is not re-recorded (rule R7).
- Documents (rule R6), one rule: under `docs/swarm` only the passages the sub-issue lists are corrected, each at its current line number and only when the code change makes it wrong (Task 9). A passage outside that list is never edited, also when the change makes it wrong; Task 10 names each such passage in `./artifacts/pr-notes.md` as a follow-up for the coordinator.
- Left alone on purpose and said so in `./artifacts/pr-notes.md`: after a crash or Ctrl-C the state stays `dispatching` (resume works from it); a resume refused before it starts keeps the earlier files; a failure while writing the result file still produces no completion file.
- `.dev/tasks/` is always staged; `.claude/` and `.dev/issues/` are never staged.

Start sha: eaf512d2546b840af7a804987fe08a3fc3f409a1
Diff against the start snapshot: 
diff --git a/src/superclaude/cli/swarm/commands.py b/src/superclaude/cli/swarm/commands.py
index 791e802a3..0f299c61b 100644
--- a/src/superclaude/cli/swarm/commands.py
+++ b/src/superclaude/cli/swarm/commands.py
@@ -2806,6 +2806,22 @@ def _run_resume_branch(
         index for index in range(workers_requested) if index not in succeeded
     ]
 
+    # Issue 1765, part 04 -- the two checks a first run makes, here before the
+    # previous done.json is retired. The recipe is checked only when this
+    # resume will use it: a worker is still to be sent and the rebuilt recipe
+    # is not empty (an older record can hold none).
+    from superclaude.cli.swarm.preflight import (
+        check_next_command_template,
+        check_recipe,
+    )
+
+    resume_failures = check_next_command_template(rehydrated_spec)
+    if remaining_indices and recipe_name:
+        resume_failures = resume_failures + check_recipe(rehydrated_spec)
+    if resume_failures:
+        _emit_preflight_failures(resume_failures, env_missing_contract_path=None)
+        raise click.exceptions.Exit(EXIT_INVALID)
+
     # ----- Wave 1 redispatch (remaining slots only) -------------------------
     redispatched: list[WorkerResult] = []
     if remaining_indices:
diff --git a/tests/swarm/test_force_relens.py b/tests/swarm/test_force_relens.py
index 2f542a9f8..a50a98cdf 100644
--- a/tests/swarm/test_force_relens.py
+++ b/tests/swarm/test_force_relens.py
@@ -85,7 +85,7 @@ MUTATED_FRAGMENT: str = (
     "MUTATED lens prompt fragment. " + CANONICAL_INJECTION_GUARD_SENTENCE
 )
 MUTATED_USER_TEMPLATE: str = "MUTATED user template: {{target}}"
-MUTATED_RECIPE: str = "verdict-only-v1"
+MUTATED_RECIPE: str = "verdict_only_v1"
 MUTATED_NEXT_CMD: str = "sc:troubleshoot {job_id}"
 
 
diff --git a/tests/swarm/test_resume_context.py b/tests/swarm/test_resume_context.py
index 4c1287232..797a49ec3 100644
--- a/tests/swarm/test_resume_context.py
+++ b/tests/swarm/test_resume_context.py
@@ -1747,3 +1747,112 @@ def test_resume_on_the_proxy_allows_a_skipped_name_after_every_slot(
     )
     assert "cannot resume this practice record" not in result.output
     assert bound == ["real-a", "real-b"]
+
+
+# Issue 1765, part 04 -- resume makes the recipe check and the next-command
+# check before the earlier done.json is removed.
+_BAD_RECIPE = "no-such-recipe"
+_BAD_NEXT_COMMAND = "sc:reflect on {job_id"
+
+
+def _finished_practice_run(tmp_path: Path) -> Path:
+    """A finished practice run of three workers that left a done.json."""
+    spec = _settings_spec(tmp_path)
+    spec["runtime"]["on_completion"]["write_done_sentinel"] = True
+    path = tmp_path / "spec.json"
+    path.write_text(json.dumps(spec))
+    output = tmp_path / "out"
+    result = CliRunner().invoke(run_cmd, [str(path), "--output", str(output)])
+    assert result.exit_code == 0, result.output
+    assert (output / "done.json").is_file()
+    return output
+
+
+def _edit_record(output: Path, change) -> None:
+    path = output / "manifest.json"
+    payload = json.loads(path.read_text())
+    change(payload)
+    path.write_text(json.dumps(payload, indent=3))
+
+
+def _files(output: Path) -> dict:
+    return {
+        str(p.relative_to(output)): p.read_bytes()
+        for p in sorted(output.rglob("*"))
+        if p.is_file()
+    }
+
+
+def _resume_job(output: Path, *flags: str):
+    result = CliRunner().invoke(
+        run_cmd, ["--resume", "saved-settings", "--output", str(output), *flags]
+    )
+    return result
+
+
+@pytest.mark.parametrize("force_relens", [False, True])
+@pytest.mark.parametrize(
+    ("fault", "rule"),
+    [
+        ("recipe", "normalization.recipe"),
+        ("next-command", "recommended_next_command_template"),
+    ],
+)
+def test_resume_with_a_bad_recipe_or_next_command_is_refused_and_keeps_every_file(
+    tmp_path, monkeypatch, fault, rule, force_relens
+):
+    from dataclasses import replace
+
+    from superclaude.cli.swarm.lenses import LENSES
+
+    output = _finished_practice_run(tmp_path)
+    if force_relens:
+        # With --force-relens both values come from the live lens.
+        bad = (
+            {"recipe_name": _BAD_RECIPE}
+            if fault == "recipe"
+            else {"recommended_next_command_template": _BAD_NEXT_COMMAND}
+        )
+        live = replace(LENSES["bare-review"], **bad)
+        monkeypatch.setattr(preflight_mod, "resolve_lens", lambda _name: live)
+    elif fault == "recipe":
+        _edit_record(output, lambda p: p.update(accepted_recipe=_BAD_RECIPE))
+    else:
+        _edit_record(
+            output,
+            lambda p: p.update(recommended_next_command_template=_BAD_NEXT_COMMAND),
+        )
+    _remove_slot_one(output)
+    before = _files(output)
+    assert "done.json" in before
+    result = _resume_job(output, *(["--force-relens"] if force_relens else []))
+    assert result.exit_code == 1, result.output
+    assert isinstance(result.exception, SystemExit)
+    assert rule in result.output
+    assert _files(output) == before
+
+
+def test_resume_of_a_record_with_no_recipe_at_all_is_not_refused(tmp_path):
+    """Passes before and after the change: an older record resumes as it did."""
+    output = _finished_practice_run(tmp_path)
+    _drop_saved_settings(output)
+    _edit_record(output, lambda p: p["resolved_lens_entry"].update(recipe_name=""))
+    assert (
+        preflight_mod.resume_mode(output / "manifest.json").normalization.recipe == ""
+    )
+    _remove_slot_one(output)
+    result = _resume_job(output)
+    assert result.exit_code == 0, result.output
+    assert "normalization.recipe" not in result.output
+    assert "redispatched=1" in result.output
+
+
+def test_resume_with_nothing_to_send_is_not_refused_for_its_recipe(tmp_path):
+    """Passes before and after the change: such a resume does not use the recipe."""
+    output = _finished_practice_run(tmp_path)
+    _edit_record(output, lambda p: p.update(accepted_recipe=_BAD_RECIPE))
+    result = _resume_job(output)
+    assert result.exit_code == 0, result.output
+    assert "normalization.recipe" not in result.output
+    assert "redispatched=0" in result.output
+    assert (output / "return-contract.yaml").is_file()

Codegraph context
index_state: fresh
checked_at: 2026-12-25T21:20:10Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1765
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1765
call codegraph only when index_state: fresh, never to widen scope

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
