0b2bd3a4daad2a42cac5328da9960de7051a8381
Review one task for spec compliance.

Task brief: ## Task 8: Fix and strip the refs of waves 10, 11 and 13

Depends on: Task 7

Edit `refs/approve.md`, `refs/apply.md` and `refs/return-contract.md` in `src/superclaude/skills/sc-iteration-plan-protocol/` as `./source.md` removals X17 to X19 and items M-2 and M-3 say. `approve.md` step 1 keeps "rebuild from the wave the drift touches" and loses the refusal, the exit and the receipt sentences; step 2 says what the session needs (the write plan is planned from the newest live read and a set value the release may not write over is left alone and listed in the brief); step 4 keeps "a built brief is the approval wait" with its exit 5 and `DECISION NEEDED:` line; the approval line paragraph keeps the form and the channel rule and loses the refusal and plan-review-state sentences. `apply.md` loses the long write-rule sentences of its first paragraph and the dropped-kind sentence, shortens the dry run and `ready-check` steps, and step 3 gains one clause that `apply --approved` raises the review cap wait (`refs/review.md`) while a strict review row is unresolved. `return-contract.md` paragraph 1 says that a wait code also prints no block (and that `status --stop` of a wait code prints its `DECISION NEEDED:` line), drops the sentence about `E-ITER-RUN-LOCKED`, and paragraph 2 drops the files `--final` writes and the unbuilt-wave sentence; the `published` row drops "nothing in this version creates one".

Acceptance criteria:
- T8.AC1: `refs/return-contract.md` says that a usage stop, `E-ITER-NOT-A-PERSON-SESSION` and a wait code print no block, which agrees with `closeout.WAIT_CODES` and `prints_block` at `scripts/lib/closeout.py:65-72` and with `_status` at `scripts/iterplan.py` (the `--stop` wait branch).
- T8.AC2: `refs/apply.md` names the review cap wait in one clause, which agrees with `scripts/lib/apply.py:85`, and keeps the seven journal states and "Tell the person which rows did not end well".
- T8.AC3: `refs/approve.md` still holds the approval line form, the `--channel chat|relay` rule, the `--at` ISO time sentence and the plan-code instruction for showing the brief.
- T8.AC4: No wide dash and no `src/superclaude/` path in the three refs.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 0b2bd3a4daad2a42cac5328da9960de7051a8381
Diff against the start snapshot: Start snapshot tree: 0b2bd3a4daad2a42cac5328da9960de7051a8381. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          |  77 ---
 .../result-strip-planning.md                       |  21 +-
 .../sc-iteration-plan-protocol/refs/apply.md       |   8 +-
 .../sc-iteration-plan-protocol/refs/approve.md     |   8 +-
 .../refs/return-contract.md                        |   6 +-
 tests/commands/test_iteration_plan_command.py      | 335 +----------
 tests/skills/test_iteration_plan_protocol.py       | 610 ++-------------------
 7 files changed, 110 insertions(+), 955 deletions(-)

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
