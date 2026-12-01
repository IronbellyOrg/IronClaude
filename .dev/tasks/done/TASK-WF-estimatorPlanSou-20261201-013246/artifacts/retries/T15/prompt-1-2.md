8dc1f80b545e15cea98c2d3fc4c709f0a853e1e8
Review one task for spec compliance.

Task brief: ## Task 15: Wire the estimate job into Wave 4 of the claim and the summary template

Depends on: Task 11, Task 12, Task 14

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 4 (`claim.md:54-64`; Wave 4 is one paragraph plus unnumbered bullets, so add a lettered sub-step headed "Step 4b: estimate job (shadow)" between `claim.md:62` and `claim.md:64`): run `estimate_filter.py` (it writes the pointer file), spawn `issue-estimator` with the prompt of design section 5.1 and never pass the `model` parameter, run `estimate_lookup.py validate-breakdown`, `classify` and `apply` (passing `--isolation instruction-only` when the guard did not run), then remove the pointer file; any failure records `estimate job: <failure cause>` and never stops the claim (FR-25); name the run folder `<D>/estimate/<run-id>/` (UTC timestamp plus 6 hex characters) and state that nothing deletes another run's files and that a re-claim makes a new run folder (design section 5.4). Add the matching sentence to the claim-mode list in `src/superclaude/skills/sc-issue-protocol/SKILL.md:88` (item 5, Wave 4). Edit `templates/issue-summary.md` (24 lines; `Complexity:` at `:8`, `Effort estimate:` at `:9`) to add the marker block `<!-- estimate:begin -->` / `<!-- estimate:end -->` with the `Estimate basis:` line and the `## Effort breakdown` section, leaving `:8-10` as they are (phase 1: the accuracy worker still writes `Complexity:`, `Effort estimate:` and `spec-route:`). Keep the strings pinned by `tests/issue_pipeline/test_brief.py:104-111` and `tests/skills/test_issue_protocol.py:895-927`. Do not change the rubric lines `claim.md:66-74` in this phase.

Acceptance criteria:
- T15.AC1: `tests/skills/test_issue_protocol.py`, `tests/issue_pipeline/test_brief.py`, `tests/skills/test_issue_worker_agents.py`, `tests/skills/test_issue_t1_fallback.py`, `tests/issue_watch/test_marker_contract.py` and `tests/skills/test_worker_contract.py` all pass, with the assertions at `test_issue_protocol.py:878-927` unedited.
- T15.AC2: A new test in `tests/skills/test_issue_estimate_claim_wiring.py` asserts that Wave 4 names the filter, the agent, the three lookup subcommands, the isolation flag, the pointer removal and the failure rule, that the new text contains the sentence "never pass the `model` parameter", and that the summary template holds the marker block and the `Estimate basis:` line while `Complexity:` and `Effort estimate:` remain.
- T15.AC3: A fixture test runs the filter, a fake agent output, `validate-breakdown`, `classify` and `apply` end to end against a copy of the summary template and checks the written block, the written `result.json`, and that the `Effort estimate:` and `Complexity:` lines are byte-identical to the input (requirement FR-26).
- T15.AC4: `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
Global constraints: ## Constraints

- This plan builds design phase P1 only. The design is the file `.dev/tasks/done/TASK-WF-designSpecR1-20261129-033303/source.md` (sections 2 to 9, build steps 4 to 7 of its section 8), written on the requirements in `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md` (FR-1 to FR-71, O-1 to O-21). The evidence it rests on is in `.dev/estimation/evidence/` and in the snapshot `.dev/estimation/dataset/4ee616f7a807/`. Clay's approval to build (his message of 30 Nov 2026, relayed by the supervising session) satisfies requirement FR-66 for the work named here.
- Phase 2 (the switch commit: flip `phase` to 2, move the new definitions into the launch inputs, remove the guess from the accuracy worker, change the 16-hour cutoff text and every restated copy of it, edit `tests/skills/test_issue_protocol.py:878-927`) is deferred on purpose, not dropped. Its design precondition is that issue 772 has merged, and issue 772 is open (read-only read of `IronbellyOrg/IronClaude` on 1 Dec 2026); it also needs Clay's approval of a before-and-after route table (FR-48). Phase 3 (adoption) needs prospective shadow records that do not exist yet. Task 18 records both as blocked, with what unblocks each.
- Clay's two requirements hold in every task that touches a figure or a line of output. Projected time varies with complexity: the lookup is per class (issue type plus the structural complexity word) and carries the class step ratios. The projection allows for human reply wait, interruptions and downtime, measured separately: the three components stay apart everywhere, and the standard allowance and its form are owner values stored as `null` in the constants block of `refs/estimate.md` (never chosen by the build, changeable by Clay without a code change). These two requirements are met in the structure and shown working on fixtures that set the owner values. Under the shipped constants every class is thin (FR-23), so no figure is produced; the evidence does not show projected time growing with complexity for every issue type (the Bug class `complex` has a lower median than the class `medium`, ratio 0.669, thin, in `.dev/estimation/dataset/4ee616f7a807/table-report.md`). No task may say otherwise.
- No value that Clay owns is chosen: idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound, standard allowance and its form. Each is stored as `null` or as a labelled illustration.
- Everything a claim runs is a stdlib-only script in the skill folder, called as `uv run --no-project python "<skill base>/scripts/<name>.py"`. Installed primitives (files under `src/superclaude/skills`, `agents`, `commands`, `core`, `hooks`) never name a `src/superclaude/...` path; the new files must pass the existing checks `tests/skills/test_issue_protocol.py:972-983` and `tests/skills/test_worker_contract.py:1886-1948` (no write verbs such as `git add`, `git commit`, `git push`, `gh pr` or `gh api` in new text files of the skill or agent folders). Every task that changes a file under `src/superclaude/` ends with `make sync-dev`, `make verify-sync` and `grep -rn 'src/superclaude' src/superclaude/{commands,skills,agents,core,hooks}`, whose hits are checked against the allowed list of the repository `CLAUDE.md`.
- Python only through `uv run`. Edit under `src/superclaude/` and `tests/`; never stage `.claude/` contents (only `.claude/settings.json` is tracked). New package code under `src/superclaude/cli/estimate/` and new tests must pass `make lint` (ruff rules E, F, I, N, W, TID, line length 88, Python 3.10 target).
- The table and every new document hold public-repository data only; non-public repositories contribute counts only; `.dev/estimation/local/` is never committed. The folder `.dev/estimation/` is untracked today and its tests and documents are committed with the pull request (everything except `local/`, `shadow/` and `dataset/*/raw/`, which Task 1 sets in `.dev/estimation/.gitignore`; the manifest of the raw pages, `dataset/4af79006e845/raw-manifest.json`, is committed too, and the committed derived records, the snapshot `dataset/4ee616f7a807/` and the non-raw files of `dataset/4af79006e845/`, are not ignored); every test that reads data kept only on this host (`local/`, `raw/`) skips when that data is absent; every check that "nothing changed" compares file hashes or `git status --porcelain`, never `git diff --stat`, which cannot see untracked files.
- A test that pins unchanged text pins literals written in the test, never the text of an earlier commit (`git show HEAD:` is green only until the commit).
- Work stays on the feature branch `clayphi/issue-721`. Nothing merges and nothing goes to `master` or `integration`; `SuperClaude-Org/SuperClaude_Framework` is never touched; the Orca link flags `--issue` and `--pr` are never passed for this repository. The pull request is opened later by `/sc:pr-submit --monitor 3` against `IronbellyOrg/IronClaude`. `.dev/tasks/` is always staged (`git add .dev/tasks`); no task commits.
Start sha: 8dc1f80b545e15cea98c2d3fc4c709f0a853e1e8
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index b9586219f..df684f9fe 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -88,7 +88,7 @@ Load `refs/claim.md` now. `<N>` is the issue number, `<D>` = `.dev/issues/<N>/`.
 2. **Wave 1, lookup.** Load `refs/tiers.md`. Spawn `issue-worker-t3` first (B13); it writes `<D>/scout.md` from `templates/scout-report.md`.
 3. **Wave 2, edge cases** from `scout.md`: a pull request is STOP `E-NOT-AN-ISSUE`; closed or assigned to someone else stops with the stated message and no write (B9); re-claim continues; earlier marked comment IDs are kept for Wave 6. A read-only blocker check follows (the GitHub "blocked by" list of the issue, read before the Wave 3 assignment): an open blocker is STOP `E-BLOCKED` naming each one, with no write; none or only closed blockers continues; an unreadable list continues and the final output says the check could not run.
 4. **Wave 3, assign.** `gh issue edit <N> --repo <R> --add-assignee @me` (failure STOP `E-ASSIGN-FAILED`, before ClickUp and any comment), then `scripts/clickup_claim.py` with stdout to `<D>/clickup.json`; every ClickUp outcome except an argument error is non-fatal.
-5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings.
+5. **Wave 4, accuracy check and summary.** Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` says `complex`; it writes `<D>/accuracy-check.md`, `<D>/issue-summary.md` (effort in hours) and, when out of date, the analysis report as `<D>/analysis/analyze-<scope>.md` (`<scope>` in this file name is the last segment of the main path the issue touches). No file under `<D>/analysis/` has a name that starts with analysis, report, summary or findings. Then step 4b (`refs/claim.md`, shadow): `scripts/estimate_filter.py` writes the facts file and the pointer, the `issue-estimator` agent (never pass the `model` parameter) writes `<D>/estimate/<run-id>/output.md`, and `scripts/estimate_lookup.py` `validate-breakdown`, `classify` and `apply` add the marked estimate block to `<D>/issue-summary.md` and write `result.json`; a failure is recorded as `estimate job: <cause>` and never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`.
 6. **Wave 5, next steps.** Load `refs/chains.md`. Without `--stage`, invoke `Skill sc-recommend` with the goal format of `refs/chains.md` and save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`; with `--stage`, do not invoke it and write `<D>/recommend.md` as the one `Skipped: --stage <stage> ...` line (`refs/claim.md` Wave 5). Write `<D>/next-steps.md` from `templates/next-steps.md`, starting with the `/model` tier line and carrying the `Plan boundary: after step <K>` line (and, with `--stage`, the `Stage:` and `Level:` lines and the stage command as step 1, `refs/claim.md` Wave 5). This wave also sets the level `<L>`: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` picks from the issue. Unless `--pipeline none`, render `<D>/launch-prompt.md` with `orca_worktree.py prompt` (passing `--stage <stage>` when given; the script keeps the existing prompt only while a launch entry's worktree still exists).
 7. **Wave 6, post.** Post or edit (by marker) the accuracy-check comment and the claim comment (`templates/claim-comment.md`). Then continue with Wave 7 and Wave 8, except for `--pipeline none`, which ends the claim here (print the final output and the return contract). A STOP in Waves 0 to 6 means no Orca call after the Wave 0 check. This skill never runs a step of `next-steps.md` (B2).
 8. **Wave 7, worktree.** Not for `--pipeline none`. `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <D>` creates or reuses the worktree and copies `<D>` into it. Every failure is a warning: the claim `status` stays `success`.
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 5da0dd7a8..2f467d6dc 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -61,6 +61,19 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 - always writes `<D>/issue-summary.md` from `templates/issue-summary.md`: what the issue asks for, the relevant files and systems (the cheatsheet), type, complexity, the effort estimate in hours using the rubric below (B3), the one `spec-route: design|brainstorm — <reason>` line (`design` only when the complexity is Simple or Medium and the issue states an acceptance criterion; anything else, and every Complex issue, is `brainstorm`, which hands off to `/sc:design`), and links to anything under `<D>/analysis/` (default D22);
 - returns both paths.
 
+**Step 4b: estimate job (shadow).** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and in phase 1 only adds the marked estimate block to `<D>/issue-summary.md`: `Complexity:`, `Effort estimate:` and `spec-route:` stay as the worker wrote them (`refs/estimate.md`). Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
+
+a. Save the issue once more, read only (the Wave 1 fetch is not saved anywhere): `gh issue view <N> --repo <R> --json title,body,comments,labels > "<D>/issue.json"`.
+b. Filter: `uv run --no-project python "<skill base>/scripts/estimate_filter.py" --issue "<D>/issue.json" --scout "<D>/scout.md" --run <run-id> --claim-folder "<D>" --root <repository root>`. It writes `<D>/estimate/<run-id>/input.md` and the pointer file `<repository root>/.dev/estimate-active-run.json`, and prints one JSON line (`"status": "failed"` carries the cause).
+c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these items and nothing else: the job `estimate`, `<R>`, `<N>`, `<run-id>`, the absolute path of `<D>/estimate/<run-id>/input.md` and the absolute path of the definitions file `<skill base>/refs/estimate.md`. The agent writes `<D>/estimate/<run-id>/output.md`.
+d. Lookup, each stdout saved in the run folder:
+   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" validate-breakdown --in "<D>/estimate/<run-id>/output.md" > "<D>/estimate/<run-id>/validated.json"`
+   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" classify --in "<D>/estimate/<run-id>/output.md" --repo <R> --root <repository root> [--labels <the issue's label names, comma separated>] > "<D>/estimate/<run-id>/classified.json"` (`--labels` only feeds the security and data-migration flag)
+   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" apply --summary "<D>/issue-summary.md" --run <run-id> --validated "<D>/estimate/<run-id>/validated.json" --classified "<D>/estimate/<run-id>/classified.json" --table "<skill base>/data/estimate-table.json" --constants "<skill base>/refs/estimate.md" --repo <R> --root <repository root> --out "<D>/estimate/<run-id>" --agent-run-id <the agent id the spawn returned, or empty> --modes <names of the session modes injected into the agent, or empty> [--isolation instruction-only]`
+   Pass `--isolation instruction-only` when `<D>/estimate/<run-id>/guard.log` does not exist (the guard hook appends a line to it on every decision, so no file means the hook did not run); otherwise leave the flag out. `apply` writes the block and `<D>/estimate/<run-id>/result.json`.
+e. At the end, whatever happened, delete the pointer file `<repository root>/.dev/estimate-active-run.json` when it still names this `<run-id>` (a later run in the same checkout owns it otherwise).
+f. Failure rule (FR-25, FR-26): when the filter fails, the spawn fails or returns no path, `output.md` is missing, or a script exits non-zero or prints no JSON, write `<D>/estimate/<run-id>/validated.json` as `{"valid": false, "pieces": [], "total": null, "cause": "<failure cause>"}` (create the run folder first when the filter never did) and run `apply` of step d with it (`classified.json` may be absent). `apply` then records the basis `estimate job:` with that cause, writes no breakdown and leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone. An invalid breakdown takes the same path through `validate-breakdown`. The claim goes on to Wave 5.
+
 Missing or empty file: retry the worker once, then STOP `E-WORKER-NO-OUTPUT` naming the missing path.
 
 ### Effort and complexity rubric (default D5)
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
index fc9b1c116..a7193e0fd 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-summary.md
@@ -9,6 +9,14 @@ Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.
 - Effort estimate: <hours> hours
 - spec-route: <design | brainstorm> — <one-line reason> (design: Simple or Medium with a stated acceptance criterion; brainstorm: anything else, and always for Complex, which then hands off to `/sc:design`)
 
+<!-- estimate:begin -->
+## Effort breakdown (worker estimate, not measured, not used for routing)
+
+<One line per piece and the Total line, written by the lookup script after the worker returns; leave this block as it is.>
+
+- Estimate basis: <written by the lookup script>
+<!-- estimate:end -->
+
 ## What the issue asks for
 
 <Two to five sentences, in plain words. Write "Not known yet" when nothing is known.>
diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
new file mode 100644
index 000000000..d0c136c13
--- /dev/null
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -0,0 +1,650 @@
+"""Wiring of the estimate job into Wave 4 of the claim and into the summary template.
+
+Enforcement type: TEXT (the step 4b paragraph of ``refs/claim.md``, the claim-mode
+list of ``SKILL.md`` and ``templates/issue-summary.md`` name what the design says)
+and EXECUTABLE (an end-to-end run of the real scripts on fixtures, no network and
+no agent: the test writes the fake ``output.md`` the estimate agent would write).
+
+The end-to-end fixtures live in ``tmp_path``; the table, registry and constants are
+the fixtures of ``test_issue_estimate_apply.py`` (correct hashes), so nothing here
+depends on the untracked ``.dev/estimation/`` folder.
+"""
+
+import difflib
+import hashlib
+import json
+import re
+import subprocess
+import sys
+from pathlib import Path
+from types import SimpleNamespace
+
+from tests.skills.test_issue_estimate_apply import (
+    _SHIPPED_CONSTANTS,
+    _SHIPPED_TABLE,
+    BEGIN,
+    END,
+    REPO,
+    _edit_table,
+    _write_env,
+)
+
+ROOT = Path(__file__).resolve().parents[2]
+SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
+SCRIPTS = SKILL / "scripts"
+CLAIM_MD = SKILL / "refs/claim.md"
+SKILL_MD = SKILL / "SKILL.md"
+TEMPLATE = SKILL / "templates/issue-summary.md"
+
+RUN = "20261201T043000Z-a1b2c3"
+AGENT_ID = "agent-0042"
+EFFORT_LINE = re.compile(r"^- Effort estimate: [0-9]+(\.[0-9]+)? hours$")
+
+
+def _wave(text: str, number: int) -> str:
+    match = re.search(rf"^## Wave {number}\b.*?(?=^## |\Z)", text, re.M | re.S)
+    assert match, f"refs/claim.md has no Wave {number}"
+    return match.group(0)
+
+
+# --- the text of Wave 4 step 4b ----------------------------------------------------
+
+
+def test_wave4_names_the_estimate_job_and_what_it_runs():
+    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
+    for needle in (
+        "Step 4b: estimate job (shadow)",
+        "gh issue view <N> --repo <R> --json title,body,comments",
+        '> "<D>/issue.json"',
+        "estimate_filter.py",
+        '--issue "<D>/issue.json"',
+        '--scout "<D>/scout.md"',
+        "--claim-folder",
+        "subagent_type: issue-estimator",
+        "never pass the `model` parameter",
+        "the job `estimate`",
+        "`<skill base>/refs/estimate.md`",
+        "estimate_lookup.py",
+        "validate-breakdown",
+        "classify",
+        "apply",
+        '--table "<skill base>/data/estimate-table.json"',
+        "--agent-run-id",
+        "--modes",
+        "--isolation instruction-only",
+        "guard.log",
+        ".dev/estimate-active-run.json",
+        "delete the pointer file",
+        "estimate job:",
+        '{"valid": false, "pieces": [], "total": null, "cause": "<failure cause>"}',
+        "never stops the claim",
+        "`<D>/estimate/<run-id>/`",
+        "Nothing deletes another run's files",
+        "a re-claim makes a new run folder",
+    ):
+        assert needle in wave4, needle
+    # every script call is the form of the other waves
+    assert (
+        'uv run --no-project python "<skill base>/scripts/estimate_filter.py"' in wave4
+    )
+    assert (
+        'uv run --no-project python "<skill base>/scripts/estimate_lookup.py" '
+        "validate-breakdown"
+    ) in wave4
+    # phase 1: the three lines stay with the worker
+    assert "`Complexity:`, `Effort estimate:` and `spec-route:` stay" in wave4
+
+
+def test_step_4b_sits_between_the_worker_bullets_and_the_missing_file_paragraph():
+    claim = CLAIM_MD.read_text(encoding="utf-8")
+    wave4 = _wave(claim, 4)
+    bullet = wave4.index("- returns both paths.")
+    step = wave4.index("**Step 4b: estimate job (shadow).**")
+    missing = wave4.index("Missing or empty file: retry the worker once")
+    assert bullet < step < missing
+    assert wave4.count("Step 4b: estimate job (shadow)") == 1
+    # the rubric heading still follows the paragraph, and the rubric is untouched
+    assert missing < wave4.index("### Effort and complexity rubric (default D5)")
+    assert "| simple | up to 4 hours of work in one area |" in wave4
+    assert "| medium | over 4 and up to 16 hours |" in wave4
+
+
+def test_step_4b_runs_after_both_files_exist_and_fixes_the_run_id_form():
+    step = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
+    step = step[step.index("**Step 4b") : step.index("Missing or empty file")]
+    assert "only after both returned files exist" in step
+    assert "the missing-file retry below" in step
+    assert "`YYYYMMDDTHHMMSSZ`" in step and "6 hex characters" in step
+    assert "only `<D>/estimate/<run-id>/output.md` of the run id" in step
+
+
+def test_claim_mode_item_5_of_skill_md_names_step_4b():
+    items = [
+        ln
+        for ln in SKILL_MD.read_text(encoding="utf-8").splitlines()
+        if ln.startswith("5. **Wave 4, accuracy check and summary.**")
+    ]
+    assert len(items) == 1
+    item = items[0]
+    for needle in (
+        "step 4b",
+        "estimate_filter.py",
+        "issue-estimator",
+        "never pass the `model` parameter",
+        "estimate_lookup.py",
+        "validate-breakdown",
+        "classify",
+        "apply",
+        "estimate job: <cause>",
+        "never stops the claim",
+    ):
+        assert needle in item, needle
+
+
+def test_wave5_step_3_keeps_its_pinned_sentence_starts():
+    """Only the pinned sentences are asserted, so a later label does not break it."""
+    wave5 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 5)
+    start = wave5.index("\n3. ")
+    step3 = wave5[start : wave5.index("\n4. ", start)]
+    assert "Resolve the level `<L>`" in step3
+    assert "When `--pipeline` was given, `<L>` is its value" in step3
+    assert "an explicit value always wins" in step3
+    assert "Hold one line and print nothing yet" in step3
+
+
+# --- the summary template ----------------------------------------------------------
+
+
+def test_summary_template_holds_the_marker_block_and_keeps_the_headline_lines():
+    text = TEMPLATE.read_text(encoding="utf-8")
+    lines = text.splitlines()
+    assert text.count(BEGIN) == 1 and text.count(END) == 1
+    assert text.index(BEGIN) < text.index(END)
+    assert text.index(END) < text.index("## What the issue asks for")
+    assert text.index("- spec-route:") < text.index(BEGIN)
+    block = text[text.index(BEGIN) : text.index(END) + len(END)].splitlines()
+    assert block[1].startswith("## Effort breakdown (worker estimate, not measured")
+    assert block[-2].startswith("- Estimate basis: ")
+    assert len([ln for ln in lines if ln.startswith("- Effort estimate:")]) == 1
+    assert len([ln for ln in lines if ln.startswith("- spec-route:")]) == 1
+    assert len([ln for ln in lines if ln.startswith("- Complexity:")]) == 1
+    # the three lines keep their place and form
+    assert lines[7].startswith("- Complexity: <simple | medium | complex>")
+    assert lines[8] == "- Effort estimate: <hours> hours"
+    assert lines[9].startswith("- spec-route: <design | brainstorm>")
+
+
+# --- fixtures of the end-to-end run ------------------------------------------------
+
+ISSUE = {
+    "title": "Sample: add the alpha and beta parsers",
+    "body": (
+        "Requirements:\n- The parser reads both formats.\n"
+        "Effort Estimate (hours): 12\nComplexity: complex\n"
+    ),
+    "labels": [{"name": "bug"}],
+    "comments": [
+        {"body": "Please also cover the error cases."},
+        {"body": "CLAIM-COMMENT-TEXT\n<!-- sc:issue:claim -->"},
+    ],
+}
+SCOUT = """# Scout report
+
+## Claim
+
+### Merged pull requests since creation
+
+| PR | Title | Merged at | Changed files |
+|---|---|---|---|
+| #3 | Add the alpha loader | 2026-11-20 | src/alpha/loader.py, .dev/note.md |
+
+### Commits on the default branch since creation
+
+| Commit | Changed files |
+|---|---|
+| abc1234 | src/beta/b.py |
+
+### First guesses
+
+- Complexity: complex: FIRST-GUESS-REASON
+- Type: bug: it is broken
+"""
+NEXT_STEPS = """# Next steps: #7
+
+Use `/model claude-gw-tier1b` for these steps.
+Plan boundary: after step 1
+Stage: spec
+Level: full (default: bug)
+
+| Bug, medium | `/sc:troubleshoot` then `/sc:implement` |
+"""
+REGISTRY = {
+    "repository": REPO,
+    "ignore": [".dev/", ".claude/"],
+    "entries": [
+        {
+            "name": "alpha",
+            "capability": "reads alpha files",
+            "boundary": "the alpha format",
+            "prefixes": ["src/alpha/", "tests/alpha/"],
+        },
+        {
+            "name": "beta",
+            "capability": "reads beta files",
+            "boundary": "the beta format",
+            "prefixes": ["src/beta/"],
+        },
+    ],
+}
+# The exact sum is 16 (4.4 + 5.7 + 5.3 + 0.6); one piece has no path, one is unmapped.
+OUTPUT = """# Effort breakdown
+
+- p1 | code | 4.4 hours | src/alpha/a.py, tests/alpha/test_a.py | The alpha part
+- p2 | code | 5.7 hours | src/beta/b.py | The beta part
+- p3 | docs | 5.3 hours | docs/x.md | The document
+- p4 | tests | 0.6 hours | | A manual check
+- Total: 16 hours
+"""
+
+
+def _filled_summary() -> str:
+    """A copy of the real template with sample values for the placeholders."""
+    fills = {
+        "# Summary:": "# Summary: #7 Sample issue",
+        "- Issue:": "- Issue: https://example.test/7",
+        "- Type:": "- Type: bug",
+        "- Complexity:": "- Complexity: medium (rubric: `refs/claim.md`)",
+        "- Effort estimate:": "- Effort estimate: 6 hours",
+        "- spec-route:": "- spec-route: design — it states an acceptance criterion",
+    }
+    out = []
+    for line in TEMPLATE.read_text(encoding="utf-8").splitlines():
+        if line.startswith(("<!-- Optional", "Handled by issue-worker-t2")):
+            continue
+        for prefix, filled in fills.items():
+            if line.startswith(prefix):
+                line = filled
+                break
+        out.append(line)
+    return "\n".join(out) + "\n"
+
+
+def _script(name: str, *args) -> subprocess.CompletedProcess:
+    return subprocess.run(
+        [sys.executable, "-I", str(SCRIPTS / name), *map(str, args)],
+        capture_output=True,
+        text=True,
+        check=False,
+    )
+
+
+def _json_line(done: subprocess.CompletedProcess, label: str) -> dict:
+    assert done.returncode == 0, done.stderr
+    print(f"[{label}] {done.stdout.strip()}")
+    return json.loads(done.stdout)
+
+
+def _claim(tmp_path: Path) -> SimpleNamespace:
+    """A claim folder ``D``, a checkout root and the lookup fixtures."""
+    env = _write_env(tmp_path / "checkout")
+    env.registry.write_text(json.dumps(REGISTRY), encoding="utf-8")
+    digest = hashlib.sha256(env.registry.read_bytes()).hexdigest()
+    _edit_table(env, lambda data: data["header"].update(registry_sha256=digest))
+    d = tmp_path / "claim"
+    d.mkdir()
+    (d / "issue.json").write_text(json.dumps(ISSUE), encoding="utf-8")
+    (d / "scout.md").write_text(SCOUT, encoding="utf-8")
+    (d / "next-steps.md").write_text(NEXT_STEPS, encoding="utf-8")
+    (d / "issue-summary.md").write_text(_filled_summary(), encoding="utf-8")
+    return SimpleNamespace(d=d, env=env, root=env.root, run=d / "estimate" / RUN)
+
+
+def _step_b(c: SimpleNamespace) -> dict:
+    """Step 4b (b): the filter."""
+    done = _script(
+        "estimate_filter.py",
+        "--issue",
+        c.d / "issue.json",
+        "--scout",
+        c.d / "scout.md",
+        "--run",
+        RUN,
+        "--claim-folder",
+        c.d,
+        "--root",
+        c.root,
+    )
+    return _json_line(done, "estimate_filter")
+
+
+def _step_d(c: SimpleNamespace, isolation: str | None = None) -> dict:
+    """Step 4b (d): validate-breakdown, classify, apply."""
+    out = c.run / "output.md"
+    lookup = ["estimate_lookup.py"]
+    validated = _script(*lookup, "validate-breakdown", "--in", out)
+    (c.run / "validated.json").write_text(validated.stdout, encoding="utf-8")
+    print(f"[validate-breakdown] {validated.stdout.strip()}")
+    classified = _script(
+        *lookup,
+        "classify",
+        "--in",
+        out,
+        "--repo",
+        REPO,
+        "--root",
+        c.root,
+        "--constants",
+        c.env.constants,
+        "--labels",
+        "bug",
+    )
+    (c.run / "classified.json").write_text(classified.stdout, encoding="utf-8")
+    print(f"[classify] {classified.stdout.strip()}")
+    return _apply(c, isolation)
+
+
+def _apply(c: SimpleNamespace, isolation: str | None = None) -> dict:
+    args = [
+        "apply",
+        "--summary",
+        c.d / "issue-summary.md",
+        "--run",
+        RUN,
+        "--validated",
+        c.run / "validated.json",
+        "--classified",
+        c.run / "classified.json",
+        "--table",
+        c.env.table,
+        "--constants",
+        c.env.constants,
+        "--repo",
+        REPO,
+        "--root",
+        c.root,
+        "--out",
+        c.run,
+        "--agent-run-id",
+        AGENT_ID,
+        "--modes",
+        "pragmatic,ponytail",
+    ]
+    if isolation:
+        args += ["--isolation", isolation]
+    return _json_line(_script("estimate_lookup.py", *args), "apply")
+
+
+def _split(text: str) -> tuple[str, str]:
+    """``(the text outside the marker block, the marker block)``."""
+    start, end = text.index(BEGIN), text.index(END) + len(END)
+    return text[:start] + text[end:], text[start:end]
+
+
+def _line(text: str, label: str) -> str:
+    found = [x for x in text.splitlines() if x.startswith(f"- {label}:")]
+    assert len(found) == 1, found
+    return found[0]
+
+
+def _others(d: Path) -> dict:
+    """Every file of the claim folder except the summary and the run folders."""
+    return {
+        str(p.relative_to(d)): p.read_bytes()
+        for p in sorted(d.rglob("*"))
+        if p.is_file()
+        and p.name != "issue-summary.md"
+        and "estimate" not in p.relative_to(d).parts
+    }
+
+
+def _show_diff(before: str, after: str) -> None:
+    diff = difflib.unified_diff(
+        before.splitlines(),
+        after.splitlines(),
+        "issue-summary.md (before)",
+        "issue-summary.md (after)",
+        lineterm="",
+    )
+    print("\n".join(diff))
+
+
+# --- the end-to-end run ------------------------------------------------------------
+
+
+def test_end_to_end_filter_agent_output_lookup_and_apply(tmp_path):
+    c = _claim(tmp_path)
+    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    others = _others(c.d)
+
+    # (b) the filter writes input.md and the pointer
+    filtered = _step_b(c)
+    assert filtered["status"] == "ok"
+    facts = (c.run / "input.md").read_text(encoding="utf-8")
+    assert "The parser reads both formats." in facts
+    assert "Please also cover the error cases." in facts
+    for hidden in (
+        "CLAIM-COMMENT-TEXT",
+        "FIRST-GUESS-REASON",
+        ".dev/note.md",
+        "Effort Estimate (hours)",
+        "Complexity: complex",
+    ):
+        assert hidden not in facts, hidden
+    assert "[masked line]" in facts and "src/alpha/loader.py" in facts
+    pointer = c.root / ".dev/estimate-active-run.json"
+    assert json.loads(pointer.read_text(encoding="utf-8"))["run_id"] == RUN
+
+    # (c) a fake estimate agent writes output.md
+    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
+
+    # (d) validate-breakdown, classify, apply
+    result = _step_d(c)
+    validated = json.loads((c.run / "validated.json").read_text(encoding="utf-8"))
+    assert validated["valid"] is True and validated["total"] == "16"
+    classified = json.loads((c.run / "classified.json").read_text(encoding="utf-8"))
+    assert classified["word"] == "complex" and classified["entries"] == [
+        "alpha",
+        "beta",
+    ]
+    assert result["status"] == "ok" and result["phase"] == 1
+    assert result["headline"] == {
+        "source": "unchanged",
+        "hours": None,
+        "complexity": None,
+    }
+
+    # (e) the claim deletes the pointer at the end
+    pointer.unlink()
+
+    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    print("[summary diff]")
+    _show_diff(before, after)
+    # the block and the basis line are written
+    outside_before, block_before = _split(before)
+    outside_after, block_after = _split(after)
+    basis = _line(block_after, "Estimate basis")[len("- Estimate basis: ") :]
+    assert basis.startswith("reference class Bug, complex (n=5, p50 6")
+    assert "- p1 | code | 4.4 hours | src/alpha/a.py, tests/alpha/test_a.py |" in (
+        block_after
+    )
+    assert "- Total: 16 hours" in block_after
+    assert block_after.splitlines()[1] == (
+        "## Effort breakdown (worker estimate, not measured, not used for routing)"
+    )
+    # the template block has the skeleton that apply writes
+    skeleton = block_before.splitlines()
+    written = block_after.splitlines()
+    assert skeleton[:2] == written[:2]
+    assert skeleton[-2].startswith("- Estimate basis: ") and skeleton[-1] == END
+    assert written[-2].startswith("- Estimate basis: ") and written[-1] == END
+    # FR-26, FR-46: nothing outside the block changed, byte for byte
+    assert outside_after == outside_before
+    assert _others(c.d) == others
+    # FR-15, FR-16: the headline lines, once each
+    for label in ("Effort estimate", "Complexity", "spec-route", "Type"):
+        assert _line(after, label) == _line(before, label)
+    assert EFFORT_LINE.match(_line(after, "Effort estimate"))
+    assert _line(after, "Effort estimate") == "- Effort estimate: 6 hours"
+    # the shadow record
+    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
+    print(f"[result.json] {json.dumps(record, sort_keys=True)}")
+    assert record["run"] == RUN and record["phase"] == 1
+    assert record["total"] == "16" and record["basis"] == basis
+    assert record["entries"] == ["alpha", "beta"]
+    assert record["predicted_paths"] == [
+        "docs/x.md",
+        "src/alpha/a.py",
+        "src/beta/b.py",
+        "tests/alpha/test_a.py",
+    ]
+    assert record["agent_run_id"] == AGENT_ID
+    assert record["modes"] == ["pragmatic", "ponytail"]
+    assert record["isolation"] == "guarded"
+    assert record["headline"]["effort_estimate"] == "- Effort estimate: 6 hours"
+    assert record["headline"]["complexity"] == _line(before, "Complexity")
+
+
+def test_a_second_apply_run_is_idempotent(tmp_path):
+    c = _claim(tmp_path)
+    _step_b(c)
+    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
+    _step_d(c)
+    summary = (c.d / "issue-summary.md").read_bytes()
+    record = (c.run / "result.json").read_bytes()
+    _apply(c)
+    assert (c.d / "issue-summary.md").read_bytes() == summary
+    assert (c.run / "result.json").read_bytes() == record
+
+
+def test_isolation_instruction_only_is_recorded_when_there_is_no_guard_log(tmp_path):
+    c = _claim(tmp_path)
+    _step_b(c)
+    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
+    assert not (c.run / "guard.log").exists()
+    _step_d(c, isolation="instruction-only")
+    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
+    assert record["isolation"] == "instruction-only"
+
+
+def test_failure_rule_a_not_valid_validated_file_gives_the_estimate_job_basis(
+    tmp_path,
+):
+    c = _claim(tmp_path)
+    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    others = _others(c.d)
+    c.run.mkdir(parents=True)
+    cause = "the estimate agent returned no path"
+    failure = {"valid": False, "pieces": [], "total": None, "cause": cause}
+    (c.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
+    result = _apply(c)  # classified.json is absent, as the claim text allows
+    assert result["status"] == "ok" and result["headline"]["source"] == "unchanged"
+    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    print("[summary diff]")
+    _show_diff(before, after)
+    outside_before, _block = _split(before)
+    outside_after, block_after = _split(after)
+    basis = _line(block_after, "Estimate basis")[len("- Estimate basis: ") :]
+    assert basis.startswith("estimate job: ") and cause in basis
+    assert "## Effort breakdown" not in block_after
+    assert outside_after == outside_before
+    assert _others(c.d) == others
+    for label in ("Effort estimate", "Complexity", "spec-route"):
+        assert _line(after, label) == _line(before, label)
+    record = json.loads((c.run / "result.json").read_text(encoding="utf-8"))
+    assert record["basis"] == basis and record["total"] is None
+
+
+def test_failure_rule_a_failed_filter_leaves_no_input_and_no_pointer(tmp_path):
+    c = _claim(tmp_path)
+    (c.d / "issue.json").unlink()
+    result = _step_b(c)
+    assert result["status"] == "failed" and "issue JSON" in result["cause"]
+    assert not (c.run / "input.md").exists()
+    assert not (c.root / ".dev/estimate-active-run.json").exists()
+    # the orchestrator records the cause through apply and the claim goes on
+    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    c.run.mkdir(parents=True)
+    failure = {"valid": False, "pieces": [], "total": None, "cause": result["cause"]}
+    (c.run / "validated.json").write_text(json.dumps(failure), encoding="utf-8")
+    _apply(c)
+    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    assert "- Estimate basis: estimate job: " in after
+    assert _split(after)[0] == _split(before)[0]
+
+
+def test_an_invalid_agent_output_takes_the_same_path_through_validate_breakdown(
+    tmp_path,
+):
+    c = _claim(tmp_path)
+    _step_b(c)
+    (c.run / "output.md").write_text("- p1 | code | 3 hours | a.py | x\n")  # no Total
+    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    result = _step_d(c)
+    assert result["status"] == "ok" and result["thin"] is None
+    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    basis = _line(_split(after)[1], "Estimate basis")
+    assert basis.startswith("- Estimate basis: estimate job: ")
+    assert "missing Total line" in basis
+    assert _split(after)[0] == _split(before)[0]
+
+
+def test_the_shipped_table_and_constants_write_the_block_and_keep_the_headline(
+    tmp_path,
+):
+    c = _claim(tmp_path)
+    _step_b(c)
+    (c.run / "output.md").write_text(OUTPUT, encoding="utf-8")
+    shipped = tmp_path / "shipped-estimate.md"
+    shipped.write_bytes(_SHIPPED_CONSTANTS.read_bytes())
+    table = tmp_path / "shipped-table.json"
+    table.write_bytes(_SHIPPED_TABLE.read_bytes())
+    before = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    out = c.run / "output.md"
+    validated = _script("estimate_lookup.py", "validate-breakdown", "--in", out)
+    (c.run / "validated.json").write_text(validated.stdout, encoding="utf-8")
+    classified = _script(
+        "estimate_lookup.py",
+        "classify",
+        "--in",
+        out,
+        "--repo",
+        REPO,
+        "--root",
+        c.root,
+        "--constants",
+        shipped,
+    )
+    (c.run / "classified.json").write_text(classified.stdout, encoding="utf-8")
+    # the registry path of the shipped block is not under this root
+    assert json.loads(classified.stdout)["basis_hint"] == (
+        f"no subsystem registry for {REPO}"
+    )
+    done = _script(
+        "estimate_lookup.py",
+        "apply",
+        "--summary",
+        c.d / "issue-summary.md",
+        "--run",
+        RUN,
+        "--validated",
+        c.run / "validated.json",
+        "--classified",
+        c.run / "classified.json",
+        "--table",
+        table,
+        "--constants",
+        shipped,
+        "--repo",
+        REPO,
+        "--root",
+        c.root,
+        "--out",
+        c.run,
+    )
+    result = _json_line(done, "apply (shipped files)")
+    assert result["status"] == "ok" and result["phase"] == 1
+    after = (c.d / "issue-summary.md").read_text(encoding="utf-8")
+    assert _split(after)[0] == _split(before)[0]
+    assert "- Total: 16 hours" in _split(after)[1]
+    assert _line(after, "Effort estimate") == "- Effort estimate: 6 hours"
+    assert (c.run / "result.json").is_file()

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t15-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: (1) the plan text places Step 4b between claim.md:62 and claim.md:64 (after the bullet `- returns both paths.` and before the `Missing or empty file` paragraph) and the step says it runs only after both returned files exist; (2) the implementer fetches the issue with `--json title,body,comments,labels` (the filter reads only title, body and comments; labels feed `classify --labels`); (3) the failure rule uses a validated file with `valid: false`, for which `apply` already writes `estimate job: validated result is not valid: <cause>`; (4) the real spawn and a real guard.log are not exercised here (see Task 14's t14-spawn.md); (5) Wave 5 step 3 and the rubric lines must be unchanged by this task (Task 16 adds the label).

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 1e7c126f3..2f467d6dc 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -65,7 +65,7 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 
 a. Save the issue once more, read only (the Wave 1 fetch is not saved anywhere): `gh issue view <N> --repo <R> --json title,body,comments,labels > "<D>/issue.json"`.
 b. Filter: `uv run --no-project python "<skill base>/scripts/estimate_filter.py" --issue "<D>/issue.json" --scout "<D>/scout.md" --run <run-id> --claim-folder "<D>" --root <repository root>`. It writes `<D>/estimate/<run-id>/input.md` and the pointer file `<repository root>/.dev/estimate-active-run.json`, and prints one JSON line (`"status": "failed"` carries the cause).
-c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these five items and nothing else: the job `estimate`, `<R>`, `<N>`, `<run-id>`, the absolute path of `<D>/estimate/<run-id>/input.md` and the absolute path of the definitions file `<skill base>/refs/estimate.md`. The agent writes `<D>/estimate/<run-id>/output.md`.
+c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these items and nothing else: the job `estimate`, `<R>`, `<N>`, `<run-id>`, the absolute path of `<D>/estimate/<run-id>/input.md` and the absolute path of the definitions file `<skill base>/refs/estimate.md`. The agent writes `<D>/estimate/<run-id>/output.md`.
 d. Lookup, each stdout saved in the run folder:
    `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" validate-breakdown --in "<D>/estimate/<run-id>/output.md" > "<D>/estimate/<run-id>/validated.json"`
    `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" classify --in "<D>/estimate/<run-id>/output.md" --repo <R> --root <repository root> [--labels <the issue's label names, comma separated>] > "<D>/estimate/<run-id>/classified.json"` (`--labels` only feeds the security and data-migration flag)

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=scope at=src/superclaude/skills/sc-issue-protocol/refs/claim.md:68 anchor=src/superclaude/agents/issue-estimator.md:25 chk=amiss:n,false:y,harm:n,constraint:n family=claim-4b-spawn-prompt fix=remove the wrong count (say these items) first=start origin=new: claim.md says the prompt carries these five items and then lists six (job, repository, issue number, run id, input.md path, definitions path).

Saved-probe re-check hit locations (may be empty): 68:c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these items and nothing else: the j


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
