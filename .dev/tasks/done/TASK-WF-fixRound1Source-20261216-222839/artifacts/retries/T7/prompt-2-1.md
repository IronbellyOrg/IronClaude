c580dfc22d76ef111c352a0550ca87460cdbe9f0
Review one task for spec compliance.

Task brief: ## Task 7: Strip the refs of waves 5 to 7 and the review loop

Depends on: Task 6

Edit `refs/select.md`, `refs/assign.md`, `refs/map.md` and `refs/review.md` in `src/superclaude/skills/sc-iteration-plan-protocol/` as `./source.md` removals X13 to X16 say. `select.md`, `assign.md` and `map.md` keep the verb, the rulings that change the result, the `E-ITER-NO-OWNER` repair in `assign.md` and the "never edit `plan/map.json` or `PLAN.md`" rule in `map.md`; they lose the refusal conditions, the files written, the rule-module pointers and the sentence about the approver's quoted words. `review.md` keeps the five steps of a round, the fixmap of round 2, the replacement reviewer, what to do after a verdict that is not PASS and the whole cap wait paragraph; it loses the two intro sentences about the engine and the cap, the list of what `prepare qa` writes (except the fixmap), the stall counting sentence of step 3, the exit numbers of the verdict (the words PASS, REVISE and ESCALATE stay) and the sentence about which row categories must be resolved.

Acceptance criteria:
- T7.AC1: None of the four refs says what a verb refuses until, which file it writes (except the fixmap in `review.md`) or which script module holds a rule.
- T7.AC2: `refs/review.md` still names `superclaude review ledger verdict`, `revise` and `defer`, and its cap wait paragraph still says a strict row is fixed, never accepted, which agrees with `review.refuse_while_blocking` in `scripts/lib/review.py`.
- T7.AC3: No wide dash and no `src/superclaude/` path in the four refs.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: c580dfc22d76ef111c352a0550ca87460cdbe9f0
Diff against the start snapshot: Start snapshot tree: c580dfc22d76ef111c352a0550ca87460cdbe9f0. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          |  77 ---
 .../result-strip-planning.md                       |  26 +-
 docs/user-guide/commands.md                        |   1 +
 .../sc-iteration-plan-protocol/refs/apply.md       |   8 +-
 .../sc-iteration-plan-protocol/refs/approve.md     |   8 +-
 .../sc-iteration-plan-protocol/refs/assign.md      |   2 +-
 .../skills/sc-iteration-plan-protocol/refs/map.md  |   6 +-
 .../refs/return-contract.md                        |   6 +-
 .../sc-iteration-plan-protocol/refs/review.md      |  14 +-
 .../sc-iteration-plan-protocol/refs/select.md      |   2 +-
 tests/commands/test_iteration_plan_command.py      | 335 +----------
 tests/skills/test_iteration_plan_protocol.py       | 610 ++-------------------
 12 files changed, 128 insertions(+), 967 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T7.AC1 at=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md:9 anchor="None of the four refs says ... which file it writes (except the fixmap in `review.md`)" chk=amiss:y,false:n,harm:n,constraint:y family=review-prepare-qa-file-list fix=Cut the parenthetical so the step reads "prepares the round and registers one reviewer". Keep the sentence about the round 2 fixmap. covers="the list of what `prepare qa` writes (except the fixmap)": Step 1 still says `prepare qa` "prepares the round (candidate, report stub and prompt)". That names the files the verb writes, and removal X16 says that list goes (only the fixmap stays). I could not read the file's pre-edit text (no git or Bash tool), so I could not confirm whether this parenthetical was already trimmed. The text as it stands does not meet the AC.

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
F2.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
