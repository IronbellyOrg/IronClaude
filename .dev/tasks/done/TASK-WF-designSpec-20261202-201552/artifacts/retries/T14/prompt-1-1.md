838e7ec2464d5c55bc1c39f76ef77b0df7597afb
Review one task for spec compliance.

Task brief: ## Task 14: Rewrite the 651 sentence and the example in `refs/create.md`

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md` (requirement FR-23, `./source.md` sections 4.8 table and 6). Two edits, nothing else:

- Line 80: replace the part "so an issue arrives with its plan already written and whoever picks it up only executes." with: "so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (`refs/claim.md` Wave 5)." Keep the first half of the sentence (the three headings are the last three, in that order).
- The `Fix approach` bullet at line 85: the example commands become, for a medium or complex feature, `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`, and for a simple one `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`. The text does not say "owner review". Leave the sentence at line 82 (the one pinned as `PLAN_SECTIONS_RULE` in `tests/skills/test_issue_worker_agents.py:34-40`) byte for byte.

Acceptance criteria:
- `grep -c 'only executes' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0` and `grep -c 'owner review' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0`.
- `tests/skills/test_issue_protocol.py::test_create_ref_defines_priority_rule_set_and_required_sections` and `tests/skills/test_issue_worker_agents.py` still pass.

AC ids (source order):
T14.AC1: `grep -c 'only executes' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0` and `grep -c 'owner review' src/superclaude/skills/sc-issue-protocol/refs/create.md` prints `0`.
T14.AC2: `tests/skills/test_issue_protocol.py::test_create_ref_defines_priority_rule_set_and_required_sections` and `tests/skills/test_issue_worker_agents.py` still pass.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: 838e7ec2464d5c55bc1c39f76ef77b0df7597afb
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 85fb8c6f2..d843c118c 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -77,12 +77,12 @@ Secrets rule: the drafting worker never copies anything that looks like a secret
 
 ### Required plan sections (Priority, Fix approach, Test plan)
 
-The three sections `## Priority`, `## Fix approach` and `## Test plan` are the last three headings of every issue-body template, in that order, so an issue arrives with its plan already written and whoever picks it up only executes.
+The three sections `## Priority`, `## Fix approach` and `## Test plan` are the last three headings of every issue-body template, in that order, so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (`refs/claim.md` Wave 5).
 
 At every depth (quick, standard and deep) the worker fills `## Priority`, `## Fix approach` and `## Test plan` from its `/sc:analyze` pass; "Not known yet" is not allowed in these three sections; where the pass leaves a gap, the worker states its assumption in the section and lists it in `draft-notes.md`; every other section keeps the "Not known yet" rule.
 
 - **Priority**: exactly one of Urgent, High, Medium or Low, a colon, then a one-line reason that names the trigger from the rule set below. Never blank.
-- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback.
+- **Fix approach**: the ordered steps to do the work; for each step the files or components it touches (taken from the `/sc:analyze` pass); the SC commands or skills to run in order (for example, for a medium or complex feature `/sc:brainstorm`, then `/sc:design`, then `/sc:workflow`, then `/sc:implement`; for a simple one `/sc:workflow`, then `/sc:implement`, then `/sc:pr-submit --monitor 3`); and the repo and the base branch; the allowed files with an estimated diff size and one stop-and-ask sentence; and one line each for the drawback and the rollback.
 - **Test plan**: the tests to add or change (one of them fails without the change), the regression gate (each as a command), and how a reviewer verifies the result, as checkboxes that each name the command.
 
 An assumption the worker makes where the pass leaves a gap goes under "New material" in `draft-notes.md`, one line per assumption, starting with "Assumption:". Assumptions are kept and never cause a question.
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
