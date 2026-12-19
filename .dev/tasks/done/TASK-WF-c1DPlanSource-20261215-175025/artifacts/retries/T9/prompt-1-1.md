908584e71823f9010026add91c9485b45ef0674d
Review one task for spec compliance.

Task brief: ## Task 9: Sync, run the checks, write the result file and hand off the commit (R-7 to R-10)

Depends on: Task 2, Task 3, Task 6, Task 8

In this worktree run `make sync-dev`, then `make verify-sync`, `make lint-architecture`, `uvx ruff@0.15.20 check` and `uvx ruff@0.15.20 format --check` on the changed Python files, and `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG uv run pytest tests/skills/iteration_clickup tests/skills/test_iteration_clickup_protocol.py tests/skills/test_iteration_clickup_return_contract.py tests/commands/test_iteration_clickup_command.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_frontmatter_delimiters.py -q`. Write the outputs under `./artifacts/` of this package (for example `./artifacts/t9-tests.log`). A failure is judged against the recorded run `.dev/tasks/done/TASK-WF-incrementC1Cv2-20261215-055028/artifacts/t11-tests.log`; never check out, stash or reset to rerun the base commit.

Then create the stub `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md` first and fill it: the plan paths and the result of this plan's review (full reviewers, or what happened if the debate orchestrator did not resume within 15 minutes and the single-reviewer route with a second independent reviewer was used); a part for each of M-1 to M-5 and N-1 to N-5 with its files and the finding's real line numbers (the verification's numbers for `refs/return-contract.md` do not exist); N-2 skipped (the test parser needs the layout) and N-3 skipped (the wording slips are in the finished C-1c result file, which is not edited) with the reasons; the record that the plan review of C-1c fell back to one reviewer (`.dev/reflect/pre-incrementC1Cv2-20261215055234/adversarial/merged-verdict.yaml`, merge method `single-reviewer-fallback`) and was not re-reviewed; the audit of Task 4 in short with the path of `c1d-told-audit.md`; the deviations (page line 103 and the lines naming "its router paragraph" left as a quotation and a name, with the reason); test and lint output; and what is not verified (no live ClickUp call; S5 to S8 codes backed by the design only; the planning worktree copy written once). Stage `.dev/tasks` and never stage anything under `.claude/`.

Hand-off, done by the builder after the executor ends (a plan task cannot run after the executor): commit the changed files, the audit, the result file, the plan review folders under `.dev/reflect/` and `.dev/tasks` (never `.claude/`), and push the branch `clayphi/iteration-clickup-build-c1` to `origin` with a normal push; no pull request.

Acceptance criteria:
T9.AC1: `make verify-sync` and `make lint-architecture` exit 0, ruff 0.15.20 is clean on every changed Python file, and the test run passes except for failures that also appear in the recorded C-1c run (each named in the result file).
T9.AC2: `git status --short` shows no path under `.claude/` staged and no path under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`, `src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md` or `.dev/tasks/done/`; `git diff HEAD -U0 -- src tests docs` shows no added line that matches `at most [0-9]|MAX_LINES|<= [0-9]+ lines` (`.dev/` is left out of the diff on purpose, because plan and review files quote that pattern).
T9.AC3: The result file has no `{{RF_PLACEHOLDER` marker, has a part for each of M-1 to M-5 and N-1 to N-5 with its files, lists the skipped items, the deviations and what is not verified, and records the review route of this plan and the C-1c fallback.
Global constraints: - The spec is the brief `/home/coder/workspaces/IronFlow/.dev/research/release-planning-20261127/briefs/iteration-clickup-skill-build-c1d.md`; its evidence is `/home/coder/workspaces/worktrees/IronClaude/iteration-planning-skill/.dev/brainstorms/20261215-scale-verification/verification-clickup-2.md`, section 5. Verify each cited line against the file before editing it: the verification's line numbers for `refs/return-contract.md` (151 to 156, 170 to 183) do not exist in the 127-line file; the real places are lines 50 and 52 and the blocks `handoff/features/*.md`, `cards/*`, `plan/*` and `handoff/*` (found by heading, not by line number).
- The driver is the truth: nothing under `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/` is edited, and neither is the planning skill (`src/superclaude/skills/sc-iteration-plan-protocol/`, `tests/skills/test_iteration_plan_protocol.py`, `docs/designs/sc-iteration-plan.md`), any finished plan package under `.dev/tasks/done/` or `.dev/tasks/archive/`, or the history files under `.dev/brainstorms/20261210-iteration-clickup-skill/` other than `design-spec.md`, the new audit and the new result file.
- No size number is a limit anywhere: a count may appear only as a measured fact, and a closed list is compared by name. No em dash or en dash; plain English.
- Source of truth is `src/superclaude/`; `.claude/` is a gitignored copy made by `make sync-dev` and is never staged. Everything under `.dev/tasks/` is staged.
- Both design copies stay byte-identical to each other (the tracked `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md` and the untracked copy in the planning worktree); the public page `docs/designs/sc-iteration-clickup.md` differs from them on purpose (names left out) and receives the same text edits.
- The skill text may not hold the words `gh api` or `gh pr`, or a git write verb (`tests/skills/test_worker_contract.py` scans for them), nor a turn-end marker phrase without a `DECISION NEEDED:` line near it (`tests/skills/test_turn_end_marker.py`).
- Never make a live ClickUp call and never write to ClickUp or GitHub except pushing the branch (Task 9). Run every command under `env -u CLICKUP_API_TOKEN -u ITERCLICK_LIVE_READ -u ITERCLICK_LIVE_CONFIG`, with `uv run`, and use the project's pinned ruff (`uvx ruff@0.15.20`). No pull request is opened.
- Tasks 1 to 8 leave their edits uncommitted, so no task undoes an edit with `git checkout`, `git restore` or `git stash`; a temporary edit is made and undone with the Edit tool only, with `sha256sum` before and after.
- Review cap: three attempts per task. When a task's review fails a third time, the run stops there and the open finding is written into `.dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md`.
- The plan review of C-1c fell back to one reviewer (finding M-5); the result file records that (Task 9). This plan's own review runs with full reviewers.
Start sha: 908584e71823f9010026add91c9485b45ef0674d
Diff against the start snapshot: Task 9 runs checks and writes the result file; evidence follows. Logs are in .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/artifacts/ (t9-*.log). The result file is .dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md (untracked, new).

## git status --short
 M .dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md
 M docs/designs/sc-iteration-clickup.md
 M src/superclaude/skills/sc-iteration-clickup-protocol/data/error-codes.json
 M src/superclaude/skills/sc-iteration-clickup-protocol/refs/errors.md
 M src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md
 M src/superclaude/skills/sc-iteration-clickup-protocol/refs/return-contract.md
 M tests/skills/iteration_clickup/test_data_files.py
 M tests/skills/iteration_clickup/test_inputs_contract.py
?? .dev/brainstorms/20261210-iteration-clickup-skill/c1d-plan-source.md
?? .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
?? .dev/brainstorms/20261210-iteration-clickup-skill/result-build-c1d.md
?? .dev/reflect/pre-c1DPlanSource-20261215170637/
?? .dev/tasks/archive/TASK-WF-c1DPlanSource-20261215-170234/
?? .dev/tasks/to-do/TASK-WF-c1DPlanSource-20261215-175025/

## git diff --stat HEAD (tracked files)
 .../design-spec.md                                 |  14 +-
 docs/designs/sc-iteration-clickup.md               |  14 +-
 .../data/error-codes.json                          |   8 +-
 .../sc-iteration-clickup-protocol/refs/errors.md   |   8 +-
 .../sc-iteration-clickup-protocol/refs/intake.md   |   2 +-
 .../refs/return-contract.md                        |  12 +-
 tests/skills/iteration_clickup/test_data_files.py  |  54 +++++
 .../iteration_clickup/test_inputs_contract.py      | 264 ++++++++++++++++++++-
 8 files changed, 349 insertions(+), 27 deletions(-)

## limit-pattern check (added lines in src tests docs matching 'at most [0-9]|MAX_LINES|<= [0-9]+ lines')
0

## tails
-- t9-verify-sync.log
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
-- t9-lint-architecture.log
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
-- t9-ruff.log
All checks passed!
2 files already formatted
-- t9-tests.log
tests/commands/test_frontmatter_delimiters.py .                          [100%]

======================= 3518 passed, 2 skipped in 59.53s =======================

## staged paths (git diff --cached --name-only)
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
