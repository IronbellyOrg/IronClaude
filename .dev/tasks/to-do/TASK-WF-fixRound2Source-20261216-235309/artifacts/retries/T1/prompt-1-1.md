97233192ecd7aeb120f4c333cf59e084e9909e18
Review one task for spec compliance.

Task brief: ## Task 1: Fix SKILL.md (B-4, M-10, M-11, M-13)

Edit `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`; read each line against the code first. Four changes. First, the `E-ITER-OVERWRITE-REFUSED` row of the error table (about line 124): add "or the team file" to the scenario ("an installed file or the team file changed") and say in the behavior that a changed installed file, or a team file edit not taken in with `intake --run --amend`, marks the run stopped for good and a new run must be started (`state.py:663-723`, `workers.py:256-263` and `500-509`). Second, the `waiting` clause of the exit legend (about line 43): call the verb again later when `why=changing`; with `why=deadline` the worker wrote nothing and must be replaced (`state.py:747-762`, `iterplan.py:1089-1100`). Third, the Behavior cells of the four codes that nothing in this version raises, `E-ITER-ROUTE-MISSING`, `E-ITER-HAND-EDIT`, `E-ITER-HAND-EDIT-UNVERIFIED` (about lines 130 to 132) and `E-ITER-KIND-NOT-APPROVED` (about line 140): say "Not raised in this version" the way the `when` text of `data/error-codes.json` does. Fourth, the last Will Not Do bullet (about line 164): add that two sessions that give no `--session` share one lock, keeping the `--status` carve-out (`iterplan.py:240-242`).

Acceptance criteria:
- T1.AC1: The `E-ITER-OVERWRITE-REFUSED` row of the error table in `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` names the team file in its scenario and says a changed installed file or an unamended team file edit marks the run stopped for good; this agrees with `check_install` and `refuse_if_stopped` at `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py:687-723`.
- T1.AC2: The exit legend says to call the verb again later for `why=changing` and for the case where a worker flipped the status itself (the quiet time restarts), and says a `why=deadline` worker must be replaced; this agrees with `quiet_status` at `scripts/lib/state.py:747-762` and the `why` value built at `scripts/iterplan.py:1089-1100`.
- T1.AC3: The four rows named above no longer read as live rules: each Behavior cell says "Not raised in this version", and the table still has one row for each of the 38 codes of `data/error-codes.json` (the codes-both-ways test keeps passing).
- T1.AC4: The last Will Not Do bullet says that two sessions with no `--session` share one lock and keeps "`--status` alone needs no run lock"; this agrees with `session_id` at `scripts/iterplan.py:240-242` and with the lock check at `scripts/iterplan.py:390-400`.
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 97233192ecd7aeb120f4c333cf59e084e9909e18
Diff against the start snapshot: Start snapshot tree: 97233192ecd7aeb120f4c333cf59e084e9909e18. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-2-source.md                          | 51 ----------------------
 docs/user-guide/commands.md                        |  4 +-
 src/superclaude/commands/iteration-plan.md         |  6 +--
 .../skills/sc-iteration-plan-protocol/SKILL.md     | 14 +++---
 4 files changed, 12 insertions(+), 63 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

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
F1.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
