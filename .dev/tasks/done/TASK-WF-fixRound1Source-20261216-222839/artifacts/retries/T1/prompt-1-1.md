860b5a308c57833afbf19f2bf3a4c58b3680992b
Review one task for spec compliance.

Task brief: ## Task 1: Fix and strip SKILL.md

Edit `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` as `./source.md` removals X1 to X5 and items B-2, M-1, M-3 and M-4 say. Inputs: add to the `--resume <run-id> --take-over` row, in the first-driver-call cell, that `worker --take-over` also abandons every worker still started and puts its stub back to what the driver wrote (one clause); delete the row `--resume <run-id> --refresh`. Rules: the bullet that starts "Run every step as" says a verb exits 0 when done, 1 when a check failed or a file is still waiting out its quiet time (`waiting`: call the verb again later) and 5 when it needs a person, and names the refs of waves 0, 4, 9, 10 and 11 as the ones that name the waits. Files of this skill: delete the sentence "A test compares this table with the folder in both directions." Waves: delete the rows for waves 8, 12 and R. Error handling: delete "; a test compares the two lists in both directions" and change the Behavior cells of `E-ITER-NOT-A-PERSON-SESSION` ("The command stops and prints no block"), `E-ITER-ROUTE-MISSING` ("Not a stop; fix the input and rerun"), `E-ITER-HAND-EDIT` and `E-ITER-HAND-EDIT-UNVERIFIED` ("Stop") to what `data/error-codes.json` says for each code. Will Not Do: the last bullet reads "Run as a worker, or work on another session's run without `--take-over` (`--status` alone needs no run lock)." Keep the frontmatter, the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, and both command paths.

Acceptance criteria:
- T1.AC1: `SKILL.md` has no sentence that mentions a test, no row whose Ref cell says "not built in this version", no "no driver code raises it" or "No code raises it in this version" text, and no `--refresh` row.
- T1.AC2: The take-over row of the Inputs table and the command Options cell of Task 2 carry the same clause about abandoning the started workers, and it agrees with `abandon_started` at `src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py:599` (called only from `_worker`, `scripts/iterplan.py:837`).
- T1.AC3: The exit legend names exit 1 for a failed check or `waiting`, which agrees with `check cards`, `check buckets` and `check links` at `scripts/iterplan.py:1083`, `:1196` and `:1405`; the waits clause names wave 11, which agrees with `apply --approved` calling `review.refuse_while_blocking` at `scripts/lib/apply.py:85`.
- T1.AC4: Every code of `data/error-codes.json` is still a row of the error table and every `E-ITER-` token in the file is a code of that data file (the codes-both-ways check that Task 9 keeps passes).
- T1.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 860b5a308c57833afbf19f2bf3a4c58b3680992b
Diff against the start snapshot: Start snapshot tree: 860b5a308c57833afbf19f2bf3a4c58b3680992b. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          |  77 ---
 .../result-strip-planning.md                       |  21 +-
 docs/designs/sc-iteration-plan.md                  |   4 +-
 docs/user-guide/commands.md                        |   7 +-
 src/superclaude/commands/iteration-plan.md         |  22 +-
 .../skills/sc-iteration-plan-protocol/SKILL.md     |  22 +-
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
 21 files changed, 162 insertions(+), 1020 deletions(-)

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
