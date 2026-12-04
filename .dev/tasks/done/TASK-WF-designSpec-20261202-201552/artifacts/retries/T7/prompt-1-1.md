adefb9b7575ff80034591f438f3124659d0f333a
Review one task for spec compliance.

Task brief: ## Task 7: Run the check inside `handoff-create` and update the handoff test inputs

Depends on: Task 6

In `src/superclaude/cli/issue_pipeline/cli.py`, inside `handoff_create_command.action` (lines 215-258), run the check for a ready handoff (requirements FR-11, FR-14, FR-30, `./source.md` section 4.5). Place it after every refusal that exists today, so those refusals keep their reasons: after the ready-fields check, after the `--submit` check, after the three input files are read (the missing and unreadable refusals of `_input_entry`, lines 150-159), and after the level is validated. The level check today happens inside `handoff.create` (`bad-level`, `src/superclaude/cli/issue_pipeline/handoff.py:161`); validate `--level` against `handoff.LEVELS` in `cli.py` before the floor check and refuse with the same `bad-level` word. The floor check comes before `handoff.create` is called. Read the three input files once as bytes, hash those same bytes for the stored `inputs` entries (extend `_input_entry` at lines 150-163 or add a sibling helper so the check and the stored sha256 use the same bytes), decode them as UTF-8 and call `route_floor.decide(summary, next_steps, launch_prompt_text=prompt)`.

A `violated` result raises `handoff.HandoffError("route-floor")`, so the verb prints `refused:route-floor` and exits 1 through `_run_record`. A bad-input result raises `HandoffError("route-floor-unchecked")`. Failed and blocked outcomes are not checked. The level, `--submit`, `--stage` and the repo are not inputs to the check. No change to `ERROR_CODES` in `src/superclaude/cli/issue_pipeline/handoff.py` (it types a stored record field, not a refusal).

The new hook refuses the placeholder input files the existing handoff tests write; update them in this task so no existing test is red after it:

- In `tests/issue_pipeline/test_handoff_cli.py`, change the `inputs` fixture (lines 26-33) so `issue-summary.md` holds `- Type: bug` and `- Complexity: simple` lines and `next-steps.md` holds one valid step line (for example one backticked `/sc:troubleshoot` step), keeping the launch prompt text as a plain non-stage file.
- In `tests/issue_pipeline/test_handoff_concurrency.py`, change the input files written at lines 125-129 the same way.

Acceptance criteria:
- A ready handoff whose `next-steps.md` is the issue 963 shape for a feature complex summary prints `refused:route-floor`, exits 1 and writes no record (`handoff-show` lists none).
- A ready handoff with an unknown level and a violating chain prints `refused:bad-level`, not `refused:route-floor`.
- A ready handoff for a held chain, a bug or a simple feature is written exactly as before and its stored sha256 values equal the sha256 of the files that were checked.
- A `--stage` option given with no rendered stage block in the launch prompt never exempts; a launch prompt with a rendered stage block returns `not applicable (stage)` and the handoff is written.
- `uv run pytest tests/issue_pipeline/test_handoff_cli.py tests/issue_pipeline/test_handoff_concurrency.py` passes (the existing handoff tests, with the updated placeholder inputs).

AC ids (source order):
T7.AC1: A ready handoff whose `next-steps.md` is the issue 963 shape for a feature complex summary prints `refused:route-floor`, exits 1 and writes no record (`handoff-show` lists none).
T7.AC2: A ready handoff with an unknown level and a violating chain prints `refused:bad-level`, not `refused:route-floor`.
T7.AC3: A ready handoff for a held chain, a bug or a simple feature is written exactly as before and its stored sha256 values equal the sha256 of the files that were checked.
T7.AC4: A `--stage` option given with no rendered stage block in the launch prompt never exempts; a launch prompt with a rendered stage block returns `not applicable (stage)` and the handoff is written.
T7.AC5: `uv run pytest tests/issue_pipeline/test_handoff_cli.py tests/issue_pipeline/test_handoff_concurrency.py` passes (the existing handoff tests, with the updated placeholder inputs).
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: adefb9b7575ff80034591f438f3124659d0f333a
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 1292b1a3c..e4718c396 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -148,12 +148,18 @@ def _check_issue_dir(issue_dir: str, issue: int) -> None:
         raise handoff.HandoffError("issue-dir-mismatch")
 
 
-def _input_entry(name: str, path: str | None, required: bool) -> dict[str, str]:
-    """``{path, sha256}`` of one input file; an absent input is allowed only when not required."""
+def _read_input(
+    name: str, path: str | None, required: bool
+) -> tuple[dict[str, str], bytes]:
+    """``({path, sha256}, bytes)`` of one input file, read once.
+
+    An absent input is allowed only when not required. The route floor check decodes the same
+    bytes that the stored sha256 is taken from, so the check and the record never disagree.
+    """
     if path is None:
         if required:
             raise handoff.HandoffError("input-missing")
-        return {"path": name, "sha256": hashlib.sha256(b"").hexdigest()}
+        return {"path": name, "sha256": hashlib.sha256(b"").hexdigest()}, b""
     try:
         data = Path(path).read_bytes()
     except OSError:
@@ -161,7 +167,25 @@ def _input_entry(name: str, path: str | None, required: bool) -> dict[str, str]:
     return {
         "path": os.path.abspath(path),
         "sha256": hashlib.sha256(data).hexdigest(),
-    }
+    }, data
+
+
+def _route_floor_gate(data: dict[str, bytes]) -> None:
+    """Refuse a ready handoff whose ``next-steps.md`` breaks the route floor (offline).
+
+    ``data`` holds the bytes of the three inputs. A violation is ``route-floor``; an input
+    that is not UTF-8 text is ``route-floor-unchecked``. The ``--stage`` option and the level
+    are never inputs: the stage exemption is read from the rendered launch prompt only.
+    """
+    try:
+        summary = data["issue-summary.md"].decode("utf-8")
+        next_steps = data["next-steps.md"].decode("utf-8")
+        prompt = data["launch-prompt.md"].decode("utf-8")
+    except UnicodeDecodeError:
+        raise handoff.HandoffError("route-floor-unchecked") from None
+    result = route_floor.decide(summary, next_steps, launch_prompt_text=prompt)
+    if result.floor == route_floor.VIOLATED:
+        raise handoff.HandoffError("route-floor")
 
 
 @issue_pipeline_group.command("handoff-create")
@@ -228,6 +252,15 @@ def handoff_create_command(
             "next-steps.md": next_steps,
             "issue-summary.md": issue_summary,
         }
+        entries: dict[str, dict[str, str]] = {}
+        texts: dict[str, bytes] = {}
+        for name, p in paths.items():
+            entries[name], texts[name] = _read_input(name, p, ready)
+        # The floor check runs after every refusal made above and after the input reads, and
+        # only for a ready handoff with a known level; an unknown level is refused by
+        # handoff.create as bad-level, exactly as before. It runs before handoff.create writes.
+        if ready and eff_level in handoff.LEVELS:
+            _route_floor_gate(texts)
         return handoff.create(
             issue_dir,
             {
@@ -247,9 +280,7 @@ def handoff_create_command(
                     # a failed or blocked claim may have no start time: use now
                     "started_at": claim_started_at or approval_record._now(),
                 },
-                "inputs": {
-                    name: _input_entry(name, p, ready) for name, p in paths.items()
-                },
+                "inputs": entries,
                 "worktree": {
                     "status": worktree_status,
                     "first_tab": first_tab,
diff --git a/tests/issue_pipeline/test_handoff_cli.py b/tests/issue_pipeline/test_handoff_cli.py
index 1cba3e1c5..cc692bdc8 100644
--- a/tests/issue_pipeline/test_handoff_cli.py
+++ b/tests/issue_pipeline/test_handoff_cli.py
@@ -23,12 +23,22 @@ def folder(tmp_path: Path) -> Path:
     return path
 
 
+# The route floor check of handoff-create reads these three files: a bug of simple
+# complexity with one valid step is not judged against the floor (issue 1083). The launch
+# prompt is a plain file with no rendered Stage block.
+INPUT_TEXT = {
+    "launch-prompt.md": "text of launch-prompt.md\n",
+    "next-steps.md": "1. `/sc:troubleshoot the symptom`\n",
+    "issue-summary.md": "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n",
+}
+
+
 @pytest.fixture
 def inputs(tmp_path: Path) -> dict[str, Path]:
     files = {}
-    for name in ("launch-prompt.md", "next-steps.md", "issue-summary.md"):
+    for name, text in INPUT_TEXT.items():
         path = tmp_path / name
-        path.write_text(f"text of {name}\n")
+        path.write_text(text)
         files[name] = path
     return files
 
diff --git a/tests/issue_pipeline/test_handoff_concurrency.py b/tests/issue_pipeline/test_handoff_concurrency.py
index ce5b797e3..a5360be9e 100644
--- a/tests/issue_pipeline/test_handoff_concurrency.py
+++ b/tests/issue_pipeline/test_handoff_concurrency.py
@@ -122,10 +122,17 @@ def test_creates_with_different_claims_make_one_record_and_the_rest_blocked(
 def test_two_creates_through_the_cli_at_once_make_one_record(tmp_path: Path) -> None:
     folder = tmp_path / "9"
     folder.mkdir()
+    # the route floor check of handoff-create reads the summary and the steps (issue 1083):
+    # a bug of simple complexity with one valid step is not judged against the floor
+    texts = {
+        "launch-prompt.md": "launch-prompt.md",
+        "next-steps.md": "1. `/sc:troubleshoot the symptom`\n",
+        "issue-summary.md": "- Type: bug\n- Complexity: simple (rubric: `refs/claim.md`)\n",
+    }
     files = []
     for name in ho.INPUT_NAMES:
         path = tmp_path / name
-        path.write_text(name)
+        path.write_text(texts[name])
         files.append(path)
 
     def worker(n: int, start, out) -> None:
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t7.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t7.py
new file mode 100644
index 000000000..8c54f699f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t7.py
@@ -0,0 +1,135 @@
+"""Task 7 acceptance check: the route floor check inside ``handoff-create``.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t7.py
+"""
+
+import hashlib
+import json
+import tempfile
+from pathlib import Path
+
+from click.testing import CliRunner
+
+from superclaude.cli.main import main
+
+FEATURE = "- Type: feature\n- Complexity: complex (rubric: `refs/claim.md`)\n"
+SIMPLE_FEATURE = "- Type: feature\n- Complexity: simple (rubric: `refs/claim.md`)\n"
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
+PLAIN_PROMPT = "plain launch prompt\n"
+STAGE_PROMPT = "Stage: spec. design only\n"
+
+runner = CliRunner()
+root = Path(tempfile.mkdtemp(prefix="route-floor-t7-"))
+counter = [100]
+
+
+def make(summary: str, steps: str, prompt: str):
+    counter[0] += 1
+    issue = counter[0]
+    folder = root / str(issue)
+    folder.mkdir()
+    files = {}
+    for name, text in (
+        ("launch-prompt.md", prompt),
+        ("next-steps.md", steps),
+        ("issue-summary.md", summary),
+    ):
+        path = root / f"{issue}-{name}"
+        path.write_text(text)
+        files[name] = path
+    return issue, folder, files
+
+
+def create(issue, folder, files, **over):
+    opts = {
+        "--repo": "IronbellyOrg/IronClaude",
+        "--stage": "implement",
+        "--level": "worktree",
+        "--outcome": "ready",
+        "--path": f"/wt/issue-{issue}",
+        "--branch": f"me/issue-{issue}",
+        "--match-key": f"path:/wt/issue-{issue}",
+        "--claim-started-at": "2026-12-01T00:00:00Z",
+        "--launch-prompt": files["launch-prompt.md"],
+        "--next-steps": files["next-steps.md"],
+        "--issue-summary": files["issue-summary.md"],
+    }
+    opts.update(over)
+    args = ["issue-pipeline", "handoff-create", str(folder), "--issue", str(issue)]
+    for key, value in opts.items():
+        if value is not None:
+            args += [key, str(value)]
+    return runner.invoke(main, args)
+
+
+def records(issue, folder):
+    res = runner.invoke(main, ["issue-pipeline", "handoff-show", str(folder), "--issue", str(issue)])
+    assert res.exit_code == 0, res.output
+    return json.loads(res.output)["handoffs"]
+
+
+# the issue 963 shape for a feature complex summary is refused and writes nothing
+issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
+res = create(issue, folder, files)
+assert res.exit_code == 1 and res.output.strip() == "refused:route-floor", (res.exit_code, res.output)
+assert records(issue, folder) == []
+print("violating chain refused, no record OK")
+
+# an unknown level with a violating chain is bad-level, not route-floor
+issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
+res = create(issue, folder, files, **{"--level": "everything"})
+assert res.exit_code == 1 and res.output.strip() == "refused:bad-level", res.output
+assert records(issue, folder) == []
+print("unknown level is bad-level OK")
+
+# a held chain, a bug and a simple feature are written, with the sha256 of the checked files
+for label, summary, steps in (
+    ("held", FEATURE, HELD),
+    ("bug", BUG, BAD),
+    ("simple feature", SIMPLE_FEATURE, BAD),
+):
+    issue, folder, files = make(summary, steps, PLAIN_PROMPT)
+    res = create(issue, folder, files)
+    assert res.exit_code == 0, (label, res.output)
+    assert json.loads(res.output)["status"] == "written", (label, res.output)
+    (rec,) = records(issue, folder)
+    for name, path in files.items():
+        assert rec["inputs"][name]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest(), (label, name)
+print("held, bug and simple feature written with the checked sha256 OK")
+
+# a --stage option never exempts; a rendered Stage block in the launch prompt does
+issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
+res = create(issue, folder, files, **{"--stage": "plan"})
+assert res.exit_code == 1 and res.output.strip() == "refused:route-floor", res.output
+issue, folder, files = make(FEATURE, BAD, STAGE_PROMPT)
+res = create(issue, folder, files, **{"--stage": "spec"})
+assert res.exit_code == 0, res.output
+assert len(records(issue, folder)) == 1
+print("stage exemption comes from the rendered prompt only OK")
+
+# failed and blocked outcomes are not checked
+issue, folder, files = make(FEATURE, BAD, PLAIN_PROMPT)
+res = create(
+    issue, folder, files,
+    **{"--outcome": "failed", "--reason": "worktree-failed", "--path": None, "--branch": None},
+)
+assert res.exit_code == 0, res.output
+print("failed outcome not checked OK")
+
+# a non-UTF-8 input is route-floor-unchecked and writes nothing
+issue, folder, files = make(FEATURE, HELD, PLAIN_PROMPT)
+files["next-steps.md"].write_bytes(b"\xff\xfe\x00bad")
+res = create(issue, folder, files)
+assert res.exit_code == 1 and res.output.strip() == "refused:route-floor-unchecked", res.output
+assert records(issue, folder) == []
+print("non-UTF-8 input refused OK")
+print("ALL TASK 7 CHECKS PASSED")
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
