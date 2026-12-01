a545b7fd556cb2383d32b2f73c5feef8b11c7994
Review one task for spec compliance.

Task brief: ## Task 16: Add the label "Launch level rule" to Wave 5 step 3

Depends on: Task 15

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5 step 3 (the line that starts `3. Resolve the level` and sits at `claim.md:82` before Task 15 and a few lines lower after it) add the label "Launch level rule:" before the words "Resolve the level `<L>`" so that the rule has one named place that issue 773 can cite (design decision DD-5, FR-45); change no other word of step 3, keep every pinned sentence and their order, and do not touch the rubric lines. The phrase "Launch level" appears nowhere in the skill today, so the label is new text.

Acceptance criteria:
- T16.AC1: `tests/skills/test_issue_protocol.py::test_default_level_rule_is_bug_full_complex_feature_worktree` (`:895-927`) and `test_default_level_is_full_and_only_worktree_waits_for_a_person` (`:878-892`) pass with no edit to the test file.
- T16.AC2: A test in `tests/skills/test_issue_estimate_claim_wiring.py` asserts the label occurs exactly once in `refs/claim.md`, at the start of step 3, and holds, as literal strings written in the test (copied from the file when this task runs, before the label is added), every sentence of step 3 after the label, found in `refs/claim.md` in that order. The test does not read an earlier commit.
- T16.AC3: `make sync-dev`, `make verify-sync` and the `grep -rn 'src/superclaude'` check pass.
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
Start sha: a545b7fd556cb2383d32b2f73c5feef8b11c7994
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 2f467d6dc..266570361 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -92,7 +92,7 @@ Load `refs/chains.md`.
 
 1. Without `--stage`: invoke `Skill sc-recommend` with the goal format of `refs/chains.md`: issue URL, type, complexity, the summary path and the default chain row for that type and complexity as the suggested route. `/sc:recommend` picks the starting chain and depth (B4). Save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`. With `--stage <stage>`: do not invoke `Skill sc-recommend` (the watcher sends `--stage` only after the issue's Project Status says where to start, so a recommended chain would be thrown away); write `<D>/recommend.md` from `templates/recommend-record.md` as the title plus the single line `Skipped: --stage <stage> sets step 1 (the Project Status names the starting command).` with `<stage>` filled in, and no goal or output block.
 2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's command instead of the recommended chain, and the `Default row not used` line is not written: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. The stage command never runs `/sc:implement` or `/task`.
-3. Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
+3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
 4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1`. Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
 5. Render the launch prompt, for `--pipeline` `worktree` or `full` (not `none`): `uv run --no-project python "<skill base>/scripts/orca_worktree.py" prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"`, where `<L>` is the level from step 3. It is written before Wave 7 so the copy into the worktree carries it. The script keeps an existing `<D>/launch-prompt.md` (it prints `status: kept`) only while `<D>/worktree.json` has a `launch` entry whose worktree still exists, because that agent reads the file; when the worktree was removed and replaced, it renders a fresh prompt for the new launch.
 6. Do not run any of the steps of `next-steps.md` (B2): the launched agent runs them, at the level the user chose.
diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index d0c136c13..7fac26cf3 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -648,3 +648,59 @@ def test_the_shipped_table_and_constants_write_the_block_and_keep_the_headline(
     assert "- Total: 16 hours" in _split(after)[1]
     assert _line(after, "Effort estimate") == "- Effort estimate: 6 hours"
     assert (c.run / "result.json").is_file()
+
+
+# --- the label "Launch level rule" on Wave 5 step 3 (Task 16) -------------------------
+
+LAUNCH_LEVEL_LABEL = "Launch level rule:"
+# Every sentence of Wave 5 step 3 after the label, written out as literals (not read
+# from an earlier commit), in the order the file holds them.
+STEP3_SENTENCES = (
+    "Resolve the level `<L>`.",
+    "When `--pipeline` was given, `<L>` is its value (an explicit value always wins)"
+    " and no rule runs.",
+    "When it was omitted, read `Type`, `Complexity` and `Effort estimate` from"
+    " `<D>/issue-summary.md`.",
+    "If any of the three cannot be read (a missing line, a value that is not one of"
+    " the allowed words, or hours that are not a number), `<L>` is `worktree` and no"
+    " other check runs; this check comes first, so a bug whose hours cannot be read"
+    " also gets `worktree`.",
+    "Otherwise `<L>` is `full` for a bug (every bug, including a complex one),"
+    " `full` for a feature whose complexity is `simple` or `medium` and whose effort"
+    " is 16 hours or less, and `worktree` for a feature whose complexity is"
+    " `complex` or whose effort is over 16 hours.",
+    "Hold one line and print nothing yet; the Final output prints it once, with the"
+    " launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L>"
+    " (default: <reason>)` with the reason one of `bug`, `simple or medium feature"
+    " of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not"
+    " read type, complexity or hours`.",
+    "`--pipeline none` prints no level line.",
+    "The `--submit` check of the command has already run: `--submit` needs an"
+    " explicit `--pipeline full`.",
+)
+
+
+def _step3() -> str:
+    wave5 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 5)
+    match = re.search(r"^3\. .*$", wave5, re.M)
+    assert match, "Wave 5 of refs/claim.md has no step 3"
+    return match.group(0)
+
+
+def test_the_launch_level_label_occurs_once_at_the_start_of_step_3():
+    text = CLAIM_MD.read_text(encoding="utf-8")
+    assert text.count(LAUNCH_LEVEL_LABEL) == 1
+    assert _step3().startswith(f"3. {LAUNCH_LEVEL_LABEL} Resolve the level `<L>`.")
+
+
+def test_step_3_after_the_label_is_the_pinned_text_in_order():
+    step3 = _step3()
+    after_label = step3.split(f"{LAUNCH_LEVEL_LABEL} ", 1)[1]
+    assert after_label == " ".join(STEP3_SENTENCES)
+    positions = [step3.index(sentence) for sentence in STEP3_SENTENCES]
+    assert positions == sorted(positions)
+
+
+def test_the_label_does_not_appear_in_the_rubric_or_elsewhere_in_wave_4():
+    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
+    assert LAUNCH_LEVEL_LABEL not in wave4

Codegraph context: index_state: fresh; checked_at: 2026-12-01T01:42:24Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep and Read floor (codegraph does not index .dev/): the dependents of the moved modules outside the touched set are the files under .dev/estimation/tools that import them as `from tools import X`; they are served by the stubs in this diff.
The package evidence logs for this task are the files ./artifacts/t16-*.log under /home/coder/workspaces/worktrees/IronClaude/issue-721/.dev/tasks/to-do/TASK-WF-estimatorPlanSou-20261201-013246/ (read them; they hold test, check and ruff output). The current checkout holds every file named in the diff.
Judgement points given to the reviewer by the coordinator: the label was written as `3. Launch level rule: Resolve the level `<L>`.` (the label sits between the step number and the first sentence); the task says to add the label before the words `Resolve the level `<L>``, change no other word of step 3, keep every pinned sentence and their order, and not touch the rubric lines. The new tests (appended to tests/skills/test_issue_estimate_claim_wiring.py) pin the sentences as literals written in the test, never reading an earlier commit. The tests/skills/test_issue_protocol.py file has no diff in this task. The package evidence for this task is ./artifacts/t16-*.log.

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
