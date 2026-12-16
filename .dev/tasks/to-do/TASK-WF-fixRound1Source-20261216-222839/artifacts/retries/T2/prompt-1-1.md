e0d1e3aabb77c1f8c405d0a1a8b2160d48a0e1c6
Review one task for spec compliance.

Task brief: ## Task 2: Fix and strip the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md` as `./source.md` removals X6 and X7 and items B-2, M-4 and M-5 say. Delete the paragraph that starts "This version builds waves 0 to 7". Options: delete the fifth column "Needs or refuses" so the table has the columns Flag, Takes, Default, Meaning; the `--take-over` meaning says it moves the run lock of an unfinished run to this session and abandons every worker still started, putting its stub back to what the driver wrote; the `--amend-config` meaning says it takes in an edited team file and that a change to a key the run cannot take in is refused; the `--refresh` meaning stays "not built in this version"; the other cells stay one plain sentence. Boundaries: Will and Will Not bullets identical to the Will Do and Will Not Do bullets of `SKILL.md` from Task 1, including the `--status` carve-out. Keep the frontmatter, Triggers, Usage, Examples, Outputs, Activation, the STOP rules after Activation and Related Commands.

Acceptance criteria:
- T2.AC1: The Options table has four columns, its flags equal the Usage flags in both directions, each flag has a default and a meaning, and no cell says "start form only", "needs `--resume`" or "refused with" (those rules are in the STOP rules section).
- T2.AC2: The Boundaries bullets equal the `SKILL.md` Will Do and Will Not Do bullets.
- T2.AC3: `make lint-architecture` prints no error or warning for `iteration-plan.md`.
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: e0d1e3aabb77c1f8c405d0a1a8b2160d48a0e1c6
Diff against the start snapshot: Start snapshot tree: e0d1e3aabb77c1f8c405d0a1a8b2160d48a0e1c6. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          |  77 ---
 .../result-strip-planning.md                       |  21 +-
 docs/designs/sc-iteration-plan.md                  |   4 +-
 docs/user-guide/commands.md                        |   7 +-
 src/superclaude/commands/iteration-plan.md         |  22 +-
 .../data/error-codes.json                          |   2 +-
 .../sc-iteration-plan-protocol/refs/apply.md       |   8 +-
 .../sc-iteration-plan-protocol/refs/approve.md     |   8 +-
 .../sc-iteration-plan-protocol/refs/assign.md      |   2 +-
 .../sc-iteration-plan-protocol/refs/cards.md       |  10 +-
 .../sc-iteration-plan-protocol/refs/intake.md      |   6 +-
 .../sc-iteration-plan-protocol/refs/links.md       |   8 +-
 .../skills/sc-iteration-plan-protocol/refs/map.md  |   6 +-
 .../refs/return-contract.md                        |   6 +-
 .../sc-iteration-plan-protocol/refs/review.md      |  12 +-
 .../sc-iteration-plan-protocol/refs/select.md      |   2 +-
 .../sc-iteration-plan-protocol/refs/snapshot.md    |   8 +-
 .../sc-iteration-plan-protocol/refs/themes.md      |   6 +-
 tests/commands/test_iteration_plan_command.py      | 335 +----------
 tests/skills/test_iteration_plan_protocol.py       | 610 ++-------------------
 20 files changed, 153 insertions(+), 1007 deletions(-)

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
