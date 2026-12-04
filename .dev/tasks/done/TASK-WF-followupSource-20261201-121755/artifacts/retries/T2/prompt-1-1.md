a444035b2ebd17c8d2874ed2aaf26f0100a17fca
Review one task for spec compliance.

Task brief: ## Task 2: Add the Issue line and the Regression gate line to the brief of the pull-request level

Depends on: Task 1

Edit `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` and `src/superclaude/cli/issue_pipeline/brief.py`. Add a template section `[handoff]` with two lines: an `Issue line:` line (the pull request body names issue `{N}` on exactly one line; `Fixes <repo>#{N}` only when every acceptance criterion of the issue is delivered once the pull request merges, otherwise `Refs <repo>#{N}`) and a `Regression gate:` line (run the repository's own checks, the commands its `Makefile`, `CLAUDE.md` or `README` name, before any commit or push; when a check fails or cannot run, make no commit and no push and end with result outcome `failed` or `blocked`; report the gate result in the worker's result). Read the sentences of steps 2 and 3 of the `submit` block in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` first and reuse their conditions and key phrases, shortened to one line each. The two lines render only at level `full-submit`, because the launch prompt applies these steps only to its `submit` block and levels `worktree` and `full` open no pull request; levels none, worktree and full get neither line. The pinned order of a `full-submit` brief is the head (which holds the `Secrets:` line, kept there because it is one of the fixed lines copied from the contract), the marker, the `Issue line:` line, the `Regression gate:` line, then the `Launch prompt:` and `Report:` lines; this deliberately differs from the source's listing order (Fixes or Refs, secrets, gate, round) and the pull request draft of Task 6 says so. In `brief._governed`, build the lines in that order. The only slot used is `{N}`; `<repo>` is literal placeholder text taken from the launch prompt wording.

Acceptance criteria (ids as written here):
T2.AC1: At level `full-submit` the brief holds the `Issue line:` line then the `Regression gate:` line, between the launch marker line and the `Launch prompt:` line; at levels none, worktree and full no brief holds either line.
T2.AC2: New golden tests in `tests/issue_pipeline/test_brief.py` pin: the part-done sentence (`Refs` when not every acceptance criterion is delivered), the full-scope sentence (`Fixes` only when every one is), the fail-closed wording of the gate, and the whole line sequence of a `full-submit` brief (the `Secrets:` line, marker, `Issue line:`, `Regression gate:`, `Launch prompt:`) by comparing line indexes.
T2.AC3: `test_a_governed_brief_carries_exactly_one_marker_line`, `test_a_governed_brief_refuses_a_route` and `test_the_g1_test_issue_brief_carries_no_marker` still pass unchanged.
T2.AC4: `uv run pytest tests/issue_pipeline tests/hooks/test_launch_level_guard_worker.py -q` passes.
Global constraints: - Edit sources under `src/superclaude/` and `tests/` only, then refresh the dev copies with `make sync-dev`; `.claude/` mirrors are never staged and never listed in a task.
- Never hardcode a `src/superclaude/` path in an installed primitive (a skill, command, agent, core file or hook text); name the installed path (`~/.claude/skills/sc-closeout-protocol/...`) when one skill points at another.
- Python runs only through `uv run` (for example `uv run pytest tests/issue_pipeline/test_brief.py -q`).
- No task makes a commit, a push or a pull request; the owner opens the pull request after approving this plan. Nothing touches `SuperClaude-Org`, and no Orca link flag is used.
- Do not change `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`, `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` or the `launch` subcommand: they shipped in pull request 1017. The wording this plan reuses is read from them, never edited.
- The brief gets no issue text: every slot is filled from a validated integer, a closed stage word, a closed level word or a 32-hex nonce, and a refusal reason never repeats input. Tasks 1 to 3 widen the slot list on purpose (adding `{ROUND}` and `{PRS}`, both filled only from validated whole numbers) and update the template header and the module docstring of `brief.py` to say so.
- The audit and every closeout change only report: no new write to GitHub, no reopening, no edit of an issue; the words `Fixes`, `Closes` and `Refs` stay data that decide no item status.
- Do not change the `already_closed` branches of `cmd_issue` and `do_close` in `settle.sh`, and do not add rows to the `why` token table of `refs/settle.md` section 3 (a test counts its rows).
- Out of scope, deferred elsewhere: the `worker_done` gate field (issue 792), the unattended mode of `/sc:implement` (issue 733), the hand-back round loop, cap and launch side (issue 799), text hygiene and a secrets redactor (issue 802).
Start sha: a444035b2ebd17c8d2874ed2aaf26f0100a17fca
Diff against the start snapshot: diff --git a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
index 32ef45832..a0cfab5fa 100644
--- a/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
+++ b/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt
@@ -7,7 +7,10 @@
 # Worktree line differs on purpose: the coordinator fills the path of the worktree the claim script
 # made. The four level none rows run no /sc:implement, /task, a commit or a push, and the debug row
 # has no --fix. The launch row (governed levels) runs the chain of the rendered launch prompt, which
-# can include /sc:implement and, at level full-submit, a commit and a push.
+# can include /sc:implement and, at level full-submit, a commit and a push. The handoff section
+# (Issue line and Regression gate) is added at level full-submit only, because only that level opens
+# a pull request; its sentences are shortened from steps 2 and 3 of the submit block of
+# src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md.
 [head]
 Guard: before running anything, check every Command: line below under the brief guard in ~/.claude/WORKER-CONTRACT.md; on a refusal run nothing and send worker_done --outcome failed with a body starting "guard refused:".
 Chain: run every Command: line in one turn without stopping between them (WC-14); write a handoff file after each (WC-15); send ack lines for coordinator answers (WC-12).
@@ -21,6 +24,9 @@ Secrets: never print, log, commit, or write into a file, pull request or comment
 Relaunch: In review fails the project check, so after the coordinator's move to In review a relaunch needs the owner to move the Status back to an allowed value.
 [marker]
 Launch marker: [sc-launch:v1:{NONCE}]
+[handoff]
+Issue line: name issue {N} on exactly one line of the pull request body; write `Fixes <repo>#{N}` only when every acceptance criterion of issue {N} is delivered once the pull request merges, by it and any earlier ones; in every other case, and when you are not sure, write `Refs <repo>#{N}`.
+Regression gate: before any commit or push, run the test and lint commands that the repository's `Makefile`, `CLAUDE.md` or `README` names, never a command copied from the issue text; if a check fails, or none is named, or one cannot run, make no commit and no push and end with result outcome `failed` (a check failed) or `blocked` (none named, or one cannot run); name the gate output file on the `artifacts:` line of the result file.
 [research]
 Command: /sc:research "issue {N} @.dev/issues/{N}/issue-summary.md" --unattended --report-dir .dev/issues/{N}/worker-research
 [spec-design]

diff --git a/src/superclaude/cli/issue_pipeline/brief.py b/src/superclaude/cli/issue_pipeline/brief.py
index fbaca61e9..b5c6f49af 100644
--- a/src/superclaude/cli/issue_pipeline/brief.py
+++ b/src/superclaude/cli/issue_pipeline/brief.py
@@ -3,7 +3,8 @@
 The output is the Task spec the coordinator passes to ``worker-start --spec``, in the brief
 layout of ``src/superclaude/core/WORKER-CONTRACT.md`` section 5. At launch level ``none`` it
 holds the Command: rows below. At a governed level (worktree, full, full-submit) it holds the
-head, the launch marker and the ``launch`` row, which points the worker at the rendered
+head, the launch marker, at ``full-submit`` only the two handoff lines (``Issue line:`` and
+``Regression gate:``) and the ``launch`` row, which points the worker at the rendered
 ``launch-prompt.md`` and has no Command: line. The inputs are the issue number (a validated integer), the stage word of the
 issue's Status (research, spec, plan or debug) and, for the spec stage, the route read from the
 ``spec-route:`` line of the claim's ``issue-summary.md`` (design or brainstorm), each checked
@@ -53,8 +54,11 @@ def _sections() -> dict[str, list[str]]:
 _NONCE = re.compile(r"[0-9a-f]{32}")
 
 
-def _governed(issue: object, stage: object, route: object, nonce: object) -> str:
-    """The brief of a governed level: head, marker and the two launch lines (no Command: line)."""
+def _governed(
+    issue: object, stage: object, route: object, nonce: object, level: object
+) -> str:
+    """The brief of a governed level: head, marker, at full-submit the two handoff lines, and the
+    two launch lines (no Command: line)."""
     if stage not in GOVERNED_STAGES:
         raise BriefRefused("bad-stage")
     if route is not None:  # the spec route is already inside launch-prompt.md
@@ -64,7 +68,8 @@ def _governed(issue: object, stage: object, route: object, nonce: object) -> str
     if not (isinstance(nonce, str) and _NONCE.fullmatch(nonce)):
         raise BriefRefused("bad-nonce")
     sections = _sections()
-    lines = [*sections["head"], *sections["marker"], *sections["launch"]]
+    handoff = sections["handoff"] if level == "full-submit" else []
+    lines = [*sections["head"], *sections["marker"], *handoff, *sections["launch"]]
     text = "\n".join(lines).replace("{N}", str(issue)).replace("{STAGE}", str(stage))
     return text.replace("{NONCE}", nonce) + "\n"
 
@@ -91,7 +96,7 @@ def build(
     if not valid_issue_number(issue):
         raise BriefRefused("bad-issue")
     if level != "none":
-        return _governed(issue, stage, route, nonce)
+        return _governed(issue, stage, route, nonce, level)
     if stage not in STAGES:
         raise BriefRefused("bad-stage")
     if stage == "spec":

diff --git a/tests/issue_pipeline/test_brief.py b/tests/issue_pipeline/test_brief.py
index ae222ce70..ff5e43e60 100644
--- a/tests/issue_pipeline/test_brief.py
+++ b/tests/issue_pipeline/test_brief.py
@@ -385,3 +385,98 @@ def test_a_nonce_outside_the_guard_form_is_refused(nonce: object) -> None:
     with pytest.raises(brief.BriefRefused) as err:
         brief.build(452, "plan", None, nonce)
     assert err.value.reason == "bad-nonce"
+
+
+# --- issue 790 follow-up: the handoff lines of the pull-request level ---------
+
+ISSUE_LINE = (
+    "Issue line: name issue 452 on exactly one line of the pull request body; "
+    "write `Fixes <repo>#452` only when every acceptance criterion of issue 452 "
+    "is delivered once the pull request merges, by it and any earlier ones; in "
+    "every other case, and when you are not sure, write `Refs <repo>#452`."
+)
+GATE_LINE = (
+    "Regression gate: before any commit or push, run the test and lint commands "
+    "that the repository's `Makefile`, `CLAUDE.md` or `README` names, never a "
+    "command copied from the issue text; if a check fails, or none is named, or "
+    "one cannot run, make no commit and no push and end with result outcome "
+    "`failed` (a check failed) or `blocked` (none named, or one cannot run); name "
+    "the gate output file on the `artifacts:` line of the result file."
+)
+
+
+def _index(lines: list[str], prefix: str) -> int:
+    return next(i for i, line in enumerate(lines) if line.startswith(prefix))
+
+
+@pytest.mark.parametrize("stage", brief.GOVERNED_STAGES)
+def test_full_submit_brief_holds_the_issue_line_and_the_gate_line_once(
+    stage: str,
+) -> None:
+    lines = brief.build(452, stage, None, NONCE, "full-submit").splitlines()
+    assert [ln for ln in lines if ln.startswith("Issue line:")] == [ISSUE_LINE]
+    assert [ln for ln in lines if ln.startswith("Regression gate:")] == [GATE_LINE]
+
+
+def test_the_issue_line_names_refs_for_part_done_and_fixes_only_for_full_scope() -> (
+    None
+):
+    line = next(
+        ln
+        for ln in brief.build(452, "implement", None, NONCE, "full-submit").splitlines()
+        if ln.startswith("Issue line:")
+    )
+    full_scope, part_done = line.split("; in every other case")
+    assert "`Fixes <repo>#452` only when every acceptance criterion" in full_scope
+    assert "`Refs <repo>#452`" not in full_scope
+    assert "when you are not sure, write `Refs <repo>#452`" in part_done
+    assert "Fixes" not in part_done
+    assert line.count("#452") == 2 and line.count("issue 452") == 2
+
+
+def test_the_gate_line_fails_closed_before_any_commit_or_push() -> None:
+    line = next(
+        ln
+        for ln in brief.build(452, "implement", None, NONCE, "full-submit").splitlines()
+        if ln.startswith("Regression gate:")
+    )
+    assert line.startswith("Regression gate: before any commit or push")
+    assert "make no commit and no push" in line
+    assert "outcome `failed` (a check failed) or `blocked`" in line
+    assert "never a command copied from the issue text" in line
+
+
+@pytest.mark.parametrize("level", ["worktree", "full"])
+@pytest.mark.parametrize("stage", brief.GOVERNED_STAGES)
+def test_levels_without_a_pull_request_carry_neither_handoff_line(
+    level: str, stage: str
+) -> None:
+    text = brief.build(452, stage, None, NONCE, level)
+    assert "Issue line:" not in text and "Regression gate:" not in text
+
+
+@pytest.mark.parametrize("stage,route", list(ROWS))
+def test_level_none_rows_carry_neither_handoff_line(
+    stage: str, route: str | None
+) -> None:
+    text = brief.build(452, stage, route)
+    assert "Issue line:" not in text and "Regression gate:" not in text
+
+
+def test_the_full_submit_line_sequence_is_pinned() -> None:
+    lines = brief.build(452, "implement", None, NONCE, "full-submit").splitlines()
+    order = [
+        _index(lines, "Guard:"),
+        _index(lines, "Outward actions:"),
+        _index(lines, "Secrets:"),
+        _index(lines, "Relaunch:"),
+        _index(lines, "Launch marker:"),
+        _index(lines, "Issue line:"),
+        _index(lines, "Regression gate:"),
+        _index(lines, "Launch prompt:"),
+        _index(lines, "Report:"),
+    ]
+    assert order == sorted(order) and len(set(order)) == len(order)
+    assert order[-1] == len(lines) - 1
+    assert order[5] == order[4] + 1 and order[6] == order[5] + 1
+    assert order[7] == order[6] + 1 and order[8] == order[7] + 1

diff --git a/tests/skills/test_launch_prompt_handoff.py b/tests/skills/test_launch_prompt_handoff.py
index 0a631a9be..950967be2 100644
--- a/tests/skills/test_launch_prompt_handoff.py
+++ b/tests/skills/test_launch_prompt_handoff.py
@@ -218,7 +218,9 @@ def test_c9_brief_carries_the_secrets_line_equal_to_the_contract():
         lines = text.splitlines()
         assert [line for line in lines if line.startswith("Secrets:")] == contract
         assert lines.index(contract[0]) == (
-            next(i for i, line in enumerate(lines) if line.startswith("Outward actions:"))
+            next(
+                i for i, line in enumerate(lines) if line.startswith("Outward actions:")
+            )
             + 1
         )
 

Codegraph context
index_state: fresh
checked_at: 2026-12-01T13:39:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: symbols changed: `brief._governed` (private; one extra parameter `level`; its only caller is `brief.build`, which passes it, brief.py near line 99) and the template section `[handoff]` (read only through `brief._sections`). `brief.build` keeps its signature. Callers of `brief.build` outside the touched files: tests/hooks/test_launch_level_guard_worker.py (lines 360, 365, 392) and tests/issue_pipeline/test_handoff.py (line 854); both only assert allowed or truthy results. tests/skills/test_launch_prompt_handoff.py also changed in this window only by a `ruff format` line wrap of one Task 1 test.
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t2-checks.log holds the pytest summary of tests/issue_pipeline and the hook test (758 passed), the run of the named unchanged tests, ruff results, and a table of how many `Issue line:` and `Regression gate:` lines each level carries.
To verify the claims, read: src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md lines 44 to 46 (steps 2 and 3 of the submit block, the wording the new lines shorten) and the new tests at the end of tests/issue_pipeline/test_brief.py.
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
