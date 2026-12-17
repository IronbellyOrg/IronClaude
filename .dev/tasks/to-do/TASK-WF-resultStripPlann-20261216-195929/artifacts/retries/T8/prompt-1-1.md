9e344059e936df7667fad3873f538b993b13a442
Review one task for spec compliance.

Task brief: ## Task 8: Correct the design page where the strip makes a statement false

Depends on: Task 1, Task 2, Task 4, Task 5, Task 6, Task 7

Edit `docs/designs/sc-iteration-plan.md` only where a statement about the skill's files or tests is no longer true after Tasks 1 to 10, as removal R28 of `./source.md` section 2 lists: D13, the Command and Skill rows of section 4 and the folder listing of the refs, the rows R7, R9, R12 and R20 of section 13, the test descriptions of section 14 (the selection rules, the map checks, the pinned sentences, the cell-for-cell error table), DV15, the per-wave code lists of section 12 that restate `data/error-codes.json` (point to the data file instead), the Q12 research line and the risk row about a rule table drifting. Keep every design decision, departure, config rule, planning rule, script, template, gate, output and open question.

Acceptance criteria:
- T8.AC1: The page no longer says that `SKILL.md` has a Gate or Ends-when column, that error cells are compared cell for cell, that refs hold rule tables pinned by word-parity tests, or lists `refs/dependencies.md`, `refs/handoffs.md`, `refs/publish.md` or `refs/refresh.md` as files of the skill.
- T8.AC2: `git diff --stat docs/designs/sc-iteration-plan.md` shows only edits of the rows and sentences named above.
- T8.AC3: No wide dash is added.
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: 9e344059e936df7667fad3873f538b993b13a442
Diff against the start snapshot: Start snapshot tree: 9e344059e936df7667fad3873f538b993b13a442. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 87 ----------------------
 docs/designs/sc-iteration-plan.md                  | 47 +++++-------
 .../sc-iteration-plan-protocol/refs/apply.md       |  2 +-
 .../refs/return-contract.md                        |  2 +-
 4 files changed, 21 insertions(+), 117 deletions(-)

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
