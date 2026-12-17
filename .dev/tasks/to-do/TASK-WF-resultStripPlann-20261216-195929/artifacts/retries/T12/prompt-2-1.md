4e1b9698ea3634f45d0a351c2acc723a3e77f4ca
Review one task for spec compliance.

Task brief: ## Task 12: Run the fresh-reader rounds and fix what holds

Depends on: Task 11

Start fresh readers at the same time, one per remaining prose file of the skill (`SKILL.md` and each remaining ref), the command and the user guide section, each told to report every sentence that states something the code or data decides and disagrees with it (no edit notes given), plus one fresh reader that compares the whole skill folder with the template of `./source.md` section 1 and reports everything that goes beyond it. Fix each finding that holds, repeat once, stop when a round finds no Blocking item or after three rounds. Write each round's findings and what was fixed into section 5 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md`, with the reader reports under `./artifacts/t12-round-<n>/`.

Acceptance criteria:
- T12.AC1: Section 5 of the result file lists each round, each finding with the file and sentence, whether it held, and what was changed; what is left after the last round is written down.
- T12.AC2: After the last fix, `make verify-sync`, `make lint-architecture` and the tests of Task 11 pass again, or each remaining failure is named with whether it fails on the base commit.
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: 4e1b9698ea3634f45d0a351c2acc723a3e77f4ca
Diff against the start snapshot: Start snapshot tree: 4e1b9698ea3634f45d0a351c2acc723a3e77f4ca. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 141 -----------
 docs/designs/sc-iteration-plan.md                  |   6 +-
 docs/user-guide/commands.md                        |  10 +-
 src/superclaude/commands/iteration-plan.md         |  12 +-
 .../skills/sc-iteration-plan-protocol/SKILL.md     |  27 +-
 .../sc-iteration-plan-protocol/refs/apply.md       |   4 +-
 .../sc-iteration-plan-protocol/refs/approve.md     |  10 +-
 .../sc-iteration-plan-protocol/refs/assign.md      |   2 +-
 .../sc-iteration-plan-protocol/refs/cards.md       |   8 +-
 .../sc-iteration-plan-protocol/refs/intake.md      |   2 +-
 .../sc-iteration-plan-protocol/refs/links.md       |   4 +-
 .../skills/sc-iteration-plan-protocol/refs/map.md  |   4 +-
 .../refs/return-contract.md                        |   2 +-
 .../sc-iteration-plan-protocol/refs/review.md      |   4 +-
 .../sc-iteration-plan-protocol/refs/select.md      |  10 +-
 .../sc-iteration-plan-protocol/refs/snapshot.md    |   2 +-
 .../sc-iteration-plan-protocol/refs/themes.md      |   2 +-
 tests/commands/test_iteration_plan_command.py      |  82 +------
 tests/skills/test_iteration_plan_protocol.py       | 273 +--------------------
 19 files changed, 55 insertions(+), 550 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T12.AC1 at=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md:148 anchor="each finding with the file and sentence, whether it held, and what was changed" chk=amiss=y,false=n,harm=n,constraint=n family=section5-itemisation fix=Add one line per comparer Medium and Note finding (C2 to C32 and C33 to C36 of round 3, and the matching ids of rounds 1 and 2) to the findings table in section 5. Each line gives the file and sentence, held yes or no, and what was changed or "left". Take the sentences from `artifacts/t12-round-<n>/comparer.md`. covers="each finding with the file and sentence": Section 5 lists reader findings and comparer Blocking findings only. Line 148 says the comparer Medium and Note findings "are not itemised one by one" and points to the reports. The round counts at lines 128-130 show how many are missing: comparer Medium 33, 17 and 31, and Note 7, 8 and 4. The round 3 comparer report alone has 31 Medium rows (C2 to C32) and 4 Notes. The AC asks for each finding in section 5. Line 148 also says round 1 comparer items C5, C6, C8 to C11, C21 to C26, C30, C36 to C38 and C42 were "changed ... or became moot" without naming what changed, so "what was changed" is absent for them.
F1.2 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json:258 anchor="Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`." chk=amiss=n,false=n,harm=n,constraint=y family=data-file-edit fix=Restore the original `when` text of E-ITER-WRITE-DRIFT in `data/error-codes.json`, with the clause that points to the drift cases in `refs/apply.md`. Record the stale pointer in section 5 as a finding left alone, or, if the owner agrees, add one short drift-cases sentence to `refs/apply.md` instead of editing the data. covers="`data/error-codes.json` stays the one place for the wave, when, effect and exit of each code": The task edited a file under `data/`. The diff stat shows `data/error-codes.json | 2 +-`. The result file admits this at line 199 ("one clause removed") and line 170 (round 2 comparer C3). `source.md` line 37 says the data file "is unchanged", and its line 69 lists the file under "Kept unchanged". Passing tests and a disclosure do not lift an explicit global constraint.
F1.3 ac=scope at=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md:166 anchor="Fix each finding that holds" chk=amiss=n,false=n,harm=n,constraint=y family=held-left-unfixed fix=Fix the held reader findings that are still left and in scope, then note each fix in section 5. These are `docs/user-guide/commands.md:465` (the sentence says the command is on `master`, which is not yet true), `refs/links.md:7`, `refs/cards.md:17`, `commands/iteration-plan.md:56`, `SKILL.md:44` and `refs/select.md:7`. The last five are wording only. Otherwise write down why each one is out of scope. covers="Fix each finding that holds": Section 5 marks these findings as held ("yes") and then "Left". The result file says line 166 is true "only once this branch is merged". Lines 167 and 173 say "yes, wording only" and "Left". The task instruction does not exempt held findings of low severity. The 14 design-page findings are out of scope, because the task's reader list does not include the design page. Everything in this finding except the line 166 sentence is a form-only Note.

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
