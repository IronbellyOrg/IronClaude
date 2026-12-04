80fdf7818d3cb652a54be6180277db4685323da7
Review one task for spec compliance.

Task brief: ## Task 15: Add the Status line and the example to the four issue templates

Depends on: Task 14

Edit the four files `src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md`, `issue-bug-complex.md`, `issue-feature-simple.md` and `issue-feature-complex.md` (requirement FR-23, `./source.md` section 6).

- In all four, add the identical line `Status: proposed at filing; not an approved plan.` as the first line under `## Fix approach` (before the `Repo:` line), followed by a blank line, so the plan block stays identical across templates.
- In the two feature templates only, change the `Commands, in order:` line (line 45 of the simple template, line 79 of the complex one) to the same text in both: for a medium or complex feature `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`; for a simple feature `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. It keeps `/sc:workflow` in the line, contains no `troubleshoot` and no "owner review". The bug templates keep their `Commands, in order:` line.

Acceptance criteria:
- `grep -c 'Status: proposed at filing; not an approved plan.'` prints `1` for each of the four templates.
- `tests/skills/test_issue_protocol.py::test_plan_block_is_identical_in_each_pair_and_across_all_four`, `test_feature_commands_line_keeps_the_generic_route`, `test_issue_template_headings_in_order` and `test_issue_template_has_required_plan_sections` pass.

AC ids (source order):
T15.AC1: `grep -c 'Status: proposed at filing; not an approved plan.'` prints `1` for each of the four templates.
T15.AC2: `tests/skills/test_issue_protocol.py::test_plan_block_is_identical_in_each_pair_and_across_all_four`, `test_feature_commands_line_keeps_the_generic_route`, `test_issue_template_headings_in_order` and `test_issue_template_has_required_plan_sections` pass.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 80fdf7818d3cb652a54be6180277db4685323da7
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
index 2abaa2c7c..e5fc0b60c 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-complex.md
@@ -86,6 +86,8 @@ Re-check: <the command that shows the bug and the output that proves it (say so
 
 ## Fix approach
 
+Status: proposed at filing; not an approved plan.
+
 Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
index 44bbc7c77..ad1a2b3b3 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-bug-simple.md
@@ -56,6 +56,8 @@ Re-check: <the command that shows the bug and the output that proves it (say so
 
 ## Fix approach
 
+Status: proposed at filing; not an approved plan.
+
 Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
index 2800ecde4..d0870f16f 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md
@@ -72,11 +72,13 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 ## Fix approach
 
+Status: proposed at filing; not an approved plan.
+
 Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
 
-Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
+Commands, in order: <the SC commands or skills to run: for a medium or complex feature /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement; for a simple feature /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
 
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
index b10665e99..afe80711e 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/issue-feature-simple.md
@@ -38,11 +38,13 @@ As a <role>, I want <capability>, so that <benefit>. Write "Not known yet" when
 
 ## Fix approach
 
+Status: proposed at filing; not an approved plan.
+
 Repo: <owner/repo>. Base branch: <branch>.
 
 Allowed files: <repo-relative paths the change may touch>; keep the diff under <n> changed lines (an estimate). Stop and ask first if a change would leave the allowed files, needs a GitHub write, or breaks a test that pins existing wording.
 
-Commands, in order: <the SC commands or skills to run, for example /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
+Commands, in order: <the SC commands or skills to run: for a medium or complex feature /sc:brainstorm, then /sc:design, then /sc:workflow, then /sc:implement; for a simple feature /sc:workflow, then /sc:implement, then /sc:pr-submit --monitor 3>.
 
 Steps, in order:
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
