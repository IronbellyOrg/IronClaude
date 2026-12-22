2916ed4e68d62a4f5b9779d54d35eaf32a598cbd
Review one task for spec compliance.

Task brief: Task 4: Add default-label regression tests that fail before the change. Add tests next to the existing label tests, reading the files with the helpers each test module already uses (`_text` and the `REFS`, `SKILL` constants): (1) In `tests/skills/test_issue_protocol.py`, after `test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels`, add tests that read `refs/create.md` step 1 and step 3 and check that: both modes' labels and `issue-watch:trigger` are requested without `--prepare`; step 3 passes two `--label` arguments; a missing label is listed as `not applied: label missing in repo` and never created, without stopping the issue; step 1 says the label "grants no assignment, Status, Pipeline or approval"; `refs/labels.md` has the `## Trigger label` section and no extra `gh label create`; `refs/prepare.md` still holds the `--prepare` boundaries (assignee, Status, Pipeline, `Approved` never written); and `SKILL.md` return contract covers the trigger label. (2) In `tests/commands/test_issue_command.py`, next to `test_prepare_boundaries_keep_every_old_will_not_line`, add one test that the `--create` bullet and the create `**Will:**` line name `issue-watch:trigger`, while the `--prepare` Will line and every `**Will Not:**` phrase are still present.
AC ids:
- T4.AC1: `uv run pytest tests/skills/test_issue_protocol.py -v` passes with the new tests, and each new test fails when its target text is reverted (check by exporting the whole `origin/integration` tree into a temporary directory (for example with `git archive`), copying the two edited test files over it, running the new tests there; keep in the plan package's `artifacts/` only the pass and fail summary lines of that run).
- T4.AC2: `uv run pytest tests/commands/test_issue_command.py -v` passes, including the new command-file test.
- T4.AC3: `uv run pytest` and the repository's lint and sync checks named in `CLAUDE.md` (`make lint`, `make sync-dev`, `make verify-sync`) pass or are shown to fail identically on a clean copy of `origin/integration`.
- T4.AC4: The diff touches only the seven files listed under Constraints.
Global constraints:
- Edit only these files: `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/refs/labels.md`, `src/superclaude/skills/sc-issue-protocol/refs/prepare.md`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `src/superclaude/commands/issue.md`, `tests/skills/test_issue_protocol.py` and `tests/commands/test_issue_command.py`. The source's 150-line diff budget is an estimate; if the change needs clearly more, stop and report instead of widening scope.
- The trigger label name is the fixed built-in `issue-watch:trigger` (the value of `BUILTIN_TRIGGER_LABEL` in `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`). shortcut: a repository whose watcher config names another trigger label is not covered; upgrade when such a repository files issues through `--create`.
- Do not edit `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` or anything under `src/superclaude/cli/issue_watch/`; the watcher's eligibility rules (assignment, human approval, eligible Status, nonempty Pipeline for Ready and Implement) stay unchanged. Do not call `issue_prepare.py` by default to obtain the label, because it also assigns the issue.
- Do not add a `gh label create` line anywhere: the skill never creates a label, and an existing test pins the one-time creation lines to `bug` and `enhancement`.
- Edit only under `src/` and `tests/`; the `.claude/` copies are regenerated from `src/` by the repository's sync step and are not edited or staged.
- Known follow-up, not edited here (R1:F3): `docs/user-guide/flags.md` (line 259) and `docs/designs/sc-issue-command.md` (line 228) describe create as applying only the mode label and will be stale; mention both in the pull request description.
Start sha: 2916ed4e68d62a4f5b9779d54d35eaf32a598cbd
Diff against the start snapshot: git diff 2916ed4e68d62a4f5b9779d54d35eaf32a598cbd, whole checkout (tracked files; the files are at their repo-relative paths and may be read). Evidence logs for the checks the AC name are in the package folder, which you may read: .dev/tasks/to-do/TASK-WF-issueSummary-20261222-052628/artifacts/t4-fail-before.log, t4-full-test.log and t4-lint-sync.log (summary and failure lines only, by the owner's rule). Three files changed since the start snapshot:
tests/skills/test_issue_protocol.py (+55 lines, after test_labels_md_has_no_area_or_complexity_label_and_creates_only_the_mode_labels, formatted by ruff format):
+TRIGGER_LABEL = "issue-watch:trigger"
+
+
+def _create_step(prefix: str) -> str:
+    return next(
+        ln for ln in _text(REFS / "create.md").splitlines() if ln.startswith(prefix)
+    )
+
+
+def test_create_requests_the_mode_and_trigger_labels_without_prepare():
+    step = _create_step("1. Labels")
+    for needle in ("`enhancement`", "`bug`", f"`{TRIGGER_LABEL}`"):
+        assert needle in step, needle
+    assert "whether or not `--prepare` was typed" in step
+    assert "grants no assignment, Status, Pipeline or approval" in step
+    assert "never created" in step
+    assert "never stops the issue from being created" in step
+    create = _create_step("3. `gh issue create")
+    assert f'--label "<mode label>" --label "{TRIGGER_LABEL}"' in create
+    assert '--type "<name>"' in create
+
+
+def test_missing_trigger_label_is_reported_never_created_and_keeps_the_issue():
+    text = _text(REFS / "labels.md")
+    section = text.split("## Trigger label", 1)[1].split("\n## ", 1)[0]
+    assert TRIGGER_LABEL in section
+    assert "with or without `--prepare`" in section
+    assert f"not applied: label missing in repo: {TRIGGER_LABEL}" in section
+    assert "the issue is still created" in section
+    assert "never by this skill" in section
+    run_time = text.split("## At run time", 1)[1]
+    assert TRIGGER_LABEL in run_time.splitlines()[2]
+    assert f'gh label create "{TRIGGER_LABEL}"' not in text
+
+
+def test_default_creation_leaves_assignment_status_pipeline_and_approval_to_prepare():
+    assert (
+        "only `--prepare` assigns the issue or sets Status or Pipeline"
+        in _create_step("6b. Prepare")
+    )
+    prepare = _text(REFS / "prepare.md")
+    when = prepare.split("## When it runs", 1)[1].split("\n## ", 1)[0]
+    assert (
+        "The default path never runs the helper's assignee, Status or Pipeline" in when
+    )
+    never = prepare.split("## Never", 1)[1]
+    assert "never write the `Approved` field, never record a grant row" in never
+    skill = _text(SKILL)
+    assert "no self-assignment except with `--prepare` (B6)" in skill
+    assert (
+        "`labels_applied` and `labels_missing` cover the mode label and, in create "
+        "mode, the trigger label" in skill
+    )
tests/commands/test_issue_command.py (+24 lines, after test_prepare_boundaries_keep_every_old_will_not_line):
+def test_create_names_the_trigger_label_while_prepare_boundaries_stay():
+    text = _text()
+    bullet = next(
+        ln
+        for ln in text.splitlines()
+        if ln.startswith("- `--create` turns a description")
+    )
+    assert "`issue-watch:trigger`" in bullet
+    will = text.split("**Will:**", 1)[1].split("**Will Not:**", 1)[0]
+    create_line = next(
+        ln
+        for ln in will.splitlines()
+        if ln.startswith("- On create: set the issue type")
+    )
+    assert "`issue-watch:trigger`" in create_line
+    assert "apply only the mode label" not in text
+    assert (
+        "- With `--prepare`: assign the issue, apply the watcher's trigger label"
+        in will
+    )
+    will_not = text.split("**Will Not:**", 1)[1].split("## Activation", 1)[0]
+    assert "write the `Approved` field, record a grant row or any approval" in will_not
Two one-line pinned-value updates made after the full test run found 3 failures caused by the earlier tasks of this plan (the owner's rule for such a failure: fix it or show it fails identically on a clean copy; it does not, so it was fixed). The coordinator was asked first and answered "Decide it yourself and say what you chose when you report":
docs/testing/release/a6-baseline.md line 25: -src/superclaude/skills/sc-issue-protocol/refs/prepare.md:48 / +src/superclaude/skills/sc-issue-protocol/refs/prepare.md:49 (the file's own text says: when a line number moves, copy the new path:line from the test's failure message and drop the old one)
tests/skills/test_worker_contract.py line 4654: the pinned copy of SKILL.md step 6 ("6. **Wave 5, post.** ...") changed only in its words "Otherwise apply only the mode label, and only when it exists in `<R>`;" to "Otherwise apply the mode label and the trigger label `issue-watch:trigger`, each only when it exists in `<R>`;", matching the SKILL.md line 123 edit of Task 3.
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
