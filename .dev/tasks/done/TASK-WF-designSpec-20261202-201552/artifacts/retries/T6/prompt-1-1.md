2aa223a2c5275c339d7f2214b8f1536e51c0faab
Review one task for spec compliance.

Task brief: ## Task 6: Add the `route-floor check` verb

Depends on: Task 4

In `src/superclaude/cli/issue_pipeline/cli.py` add a nested click group `route-floor` under `issue_pipeline_group` (declared at line 62; registered as `issue-pipeline` at `src/superclaude/cli/main.py:581-583`) with one command `check` (requirements FR-01, FR-06, FR-14, `./source.md` section 4.4). Import `route_floor` in the existing `from . import (...)` block.

Options: `--summary PATH` and `--next-steps PATH` (required), `--launch-prompt PATH` (optional) and `--json`. Read each file once as bytes, decode as UTF-8, call `route_floor.decide` and print:

- without `--json`: first line `route floor: held`, `route floor: not applicable (<reason>)` or `route floor: violated: <reason>`;
- with `--json`: only one JSON object, with no first line before or after it, holding `floor`, `reason`, `steps` (commands only) and `next_steps_sha256`.

Exit codes: 0 for held or not applicable; 1 (`_EXIT_REFUSED`) for violated; 2 (`_EXIT_CONFIG`) for bad input such as an unreadable or non-UTF-8 file, printing `route floor: not checked (bad input)`. The verb writes nothing and makes no network call.

Acceptance criteria:
- `uv run superclaude issue-pipeline route-floor check --help` lists the options and `uv run superclaude issue-pipeline --help` lists `route-floor`.
- The verb returns the same decision as `route_floor.decide` for the same files and exit codes 0, 1 and 2 as stated.
- With `--json` the whole standard output parses with `json.loads` (one object, nothing else), for exit codes 0 and 1.
- `tests/cli/test_issue_pipeline_registered.py` still passes.

AC ids (source order):
T6.AC1: `uv run superclaude issue-pipeline route-floor check --help` lists the options and `uv run superclaude issue-pipeline --help` lists `route-floor`.
T6.AC2: The verb returns the same decision as `route_floor.decide` for the same files and exit codes 0, 1 and 2 as stated.
T6.AC3: With `--json` the whole standard output parses with `json.loads` (one object, nothing else), for exit codes 0 and 1.
T6.AC4: `tests/cli/test_issue_pipeline_registered.py` still passes.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 2aa223a2c5275c339d7f2214b8f1536e51c0faab
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index b83ff0a6b..1292b1a3c 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -28,6 +28,7 @@ from . import (
     plan_hash,
     reads,
     release,
+    route_floor,
     stage_predicates,
 )
 
@@ -806,3 +807,79 @@ def claim_status_command(
 
 def _claim_timeout() -> float | None:
     return cycle.GH_TIMEOUT_S
+
+
+# --- route-floor: the offline check of next-steps.md (issue 1083) ----------------------
+
+
+def _read_utf8(path: str) -> str:
+    """One file read once as bytes and decoded as UTF-8 (``OSError``/``UnicodeDecodeError`` on failure)."""
+    return Path(path).read_bytes().decode("utf-8")
+
+
+def _route_floor_line(result: route_floor.FloorResult) -> str:
+    """The first output line: held, not applicable (<reason>) or violated: <reason>."""
+    if result.floor == route_floor.HELD:
+        return "route floor: held"
+    if result.floor == route_floor.NOT_APPLICABLE:
+        return f"route floor: not applicable ({result.reason})"
+    return f"route floor: violated: {result.reason}"
+
+
+@issue_pipeline_group.group("route-floor")
+def route_floor_group() -> None:
+    """The route floor: brainstorm and design come before the build steps (offline)."""
+
+
+@route_floor_group.command("check")
+@click.option("--summary", "summary_path", required=True, type=click.Path())
+@click.option("--next-steps", "next_steps_path", required=True, type=click.Path())
+@click.option(
+    "--launch-prompt",
+    "launch_prompt_path",
+    default=None,
+    type=click.Path(),
+    help="Present at handoff-create and launch; its rendered Stage block exempts the claim.",
+)
+@click.option(
+    "--json",
+    "as_json",
+    is_flag=True,
+    help="Print only one JSON object: floor, reason, steps and next_steps_sha256.",
+)
+def route_floor_check_command(
+    summary_path: str,
+    next_steps_path: str,
+    launch_prompt_path: str | None,
+    as_json: bool,
+) -> None:
+    """Judge NEXT-STEPS against the route floor. Exit 0 held or not applicable, 1 violated, 2 bad input.
+
+    Writes nothing and makes no network call; prints no file text.
+    """
+    try:
+        summary = _read_utf8(summary_path)
+        next_steps = _read_utf8(next_steps_path)
+        launch_prompt = (
+            _read_utf8(launch_prompt_path) if launch_prompt_path is not None else None
+        )
+    except (OSError, UnicodeDecodeError):
+        click.echo("route floor: not checked (bad input)")
+        raise SystemExit(_EXIT_CONFIG) from None
+    result = route_floor.decide(summary, next_steps, launch_prompt_text=launch_prompt)
+    if as_json:
+        click.echo(
+            json.dumps(
+                {
+                    "floor": result.floor,
+                    "reason": result.reason,
+                    "steps": list(result.steps),
+                    "next_steps_sha256": result.next_steps_sha256,
+                },
+                sort_keys=True,
+            )
+        )
+    else:
+        click.echo(_route_floor_line(result))
+    if result.floor == route_floor.VIOLATED:
+        raise SystemExit(_EXIT_REFUSED)
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t6.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t6.py
new file mode 100644
index 000000000..3a6bd6685
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t6.py
@@ -0,0 +1,103 @@
+"""Task 6 acceptance check: the ``route-floor check`` verb.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t6.py
+"""
+
+import json
+import tempfile
+from pathlib import Path
+
+from click.testing import CliRunner
+
+from superclaude.cli.issue_pipeline import route_floor as rf
+from superclaude.cli.main import main
+
+FEATURE = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+BUG = "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n"
+APPEND = (
+    "uv run --no-project python ~/.claude/skills/sc-issue-protocol/scripts/issue_criteria.py "
+    "append --criteria .dev/issues/<N>/criteria.md --to <brainstorm dir>/design-spec.md"
+)
+HELD = (
+    "1. `/sc:brainstorm x`\n2. `/sc:design a.md --output <brainstorm dir>/design-spec.md`\n"
+    f"3. `{APPEND}`\n4. `/sc:workflow y`\n5. `/sc:implement z`\n"
+)
+BAD = "1. `/sc:workflow y`\n2. `/sc:implement z`\n"
+STAGE = "Stage: spec. design only\n"
+
+runner = CliRunner()
+tmp = Path(tempfile.mkdtemp(prefix="route-floor-t6-"))
+
+
+def write(name: str, text: str | bytes) -> str:
+    path = tmp / name
+    path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
+    return str(path)
+
+
+def verb(summary, steps, prompt=None, *extra):
+    args = ["issue-pipeline", "route-floor", "check", "--summary", summary, "--next-steps", steps]
+    if prompt:
+        args += ["--launch-prompt", prompt]
+    return runner.invoke(main, args + list(extra))
+
+
+# help output lists the options and the group is listed
+helped = runner.invoke(main, ["issue-pipeline", "route-floor", "check", "--help"])
+assert helped.exit_code == 0
+for option in ("--summary", "--next-steps", "--launch-prompt", "--json"):
+    assert option in helped.output, option
+assert "route-floor" in runner.invoke(main, ["issue-pipeline", "--help"]).output
+print("help OK")
+
+cases = [
+    ("held", FEATURE, HELD, None, 0, "route floor: held"),
+    ("violated", FEATURE, BAD, None, 1, "route floor: violated: missing-brainstorm"),
+    ("bug", BUG, BAD, None, 0, "route floor: not applicable (bug)"),
+    ("stage", FEATURE, BAD, STAGE, 0, "route floor: not applicable (stage)"),
+]
+for name, summary_text, steps_text, prompt_text, code, first in cases:
+    summary = write(f"{name}-summary.md", summary_text)
+    steps = write(f"{name}-steps.md", steps_text)
+    prompt = write(f"{name}-prompt.md", prompt_text) if prompt_text else None
+    res = verb(summary, steps, prompt)
+    assert res.exit_code == code, (name, res.exit_code, res.output)
+    assert res.output.splitlines()[0] == first, (name, res.output)
+    # the same decision as route_floor.decide
+    expect = rf.decide(summary_text, steps_text, launch_prompt_text=prompt_text)
+    # --json: the whole standard output is one JSON object
+    res = verb(summary, steps, prompt, "--json")
+    assert res.exit_code == code, (name, res.exit_code)
+    data = json.loads(res.output)
+    assert data == {
+        "floor": expect.floor,
+        "reason": expect.reason,
+        "steps": list(expect.steps),
+        "next_steps_sha256": expect.next_steps_sha256,
+    }, (name, data)
+    assert res.output.count("\n") == 1, name
+print("exit codes 0 and 1, first lines, --json parity OK")
+
+# bad input: unreadable, non-UTF-8 and missing files give exit 2 and one fixed line
+good_summary = write("s.md", FEATURE)
+good_steps = write("n.md", HELD)
+for label, args in (
+    ("missing steps", (good_summary, str(tmp / "nope.md"))),
+    ("missing summary", (str(tmp / "nope.md"), good_steps)),
+    ("non-utf8 steps", (good_summary, write("bad.md", b"\xff\xfe\x00bad"))),
+    ("a directory", (good_summary, str(tmp))),
+):
+    res = verb(*args)
+    assert res.exit_code == 2, (label, res.exit_code, res.output)
+    assert res.output.strip() == "route floor: not checked (bad input)", (label, res.output)
+res = verb(good_summary, good_steps, str(tmp / "nope.md"))
+assert res.exit_code == 2
+res = verb(good_summary, good_steps, None, "--json")
+assert res.exit_code == 0
+print("bad input OK")
+
+# the verb writes nothing: the files are unchanged and nothing new appears next to them
+before = sorted(p.name for p in tmp.iterdir())
+verb(good_summary, good_steps)
+assert sorted(p.name for p in tmp.iterdir()) == before
+print("ALL TASK 6 CHECKS PASSED")
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-check.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-check.log
new file mode 100644
index 000000000..e93127695
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-check.log
@@ -0,0 +1,5 @@
+help OK
+exit codes 0 and 1, first lines, --json parity OK
+bad input OK
+ALL TASK 6 CHECKS PASSED
+rc=0
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-help.log b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-help.log
new file mode 100644
index 000000000..2cbc70456
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/logs/T6-help.log
@@ -0,0 +1,17 @@
+Usage: superclaude issue-pipeline route-floor check [OPTIONS]
+
+  Judge NEXT-STEPS against the route floor. Exit 0 held or not applicable, 1
+  violated, 2 bad input.
+
+  Writes nothing and makes no network call; prints no file text.
+
+Options:
+  --summary PATH        [required]
+  --next-steps PATH     [required]
+  --launch-prompt PATH  Present at handoff-create and launch; its rendered
+                        Stage block exempts the claim.
+  --json                Print only one JSON object: floor, reason, steps and
+                        next_steps_sha256.
+  --help                Show this message and exit.
+rc=0
+24:  route-floor     The route floor: brainstorm and design come before the...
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
