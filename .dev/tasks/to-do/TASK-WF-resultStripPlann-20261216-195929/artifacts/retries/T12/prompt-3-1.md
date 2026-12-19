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
Earlier blocking findings of this start (empty on the first review): F2.1 ac=T12.AC1 at=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md:180 anchor="each finding with the file and sentence, whether it held, and what was changed" chk=amiss=y,false=n,harm=n,constraint=n family=section5-itemisation fix=Add two columns to the comparer table at lines 180-287, "Held" (yes or no) and "What was changed, or left". Fill them for every Medium and Note row from `artifacts/t12-round-<n>/comparer.md` and the current files. Do not rely on the first-45-characters search to say what changed. covers="whether it held, and what was changed": The comparer table now lists every round's finding with its file and quoted sentence, so the "each finding with the file and sentence" part of F1.1 is fixed. The table has only the columns Round, Finding, Where, Quoted words and State now (line 180). It has no "held" value for any of its 104 Medium and Note rows. "State now" says only "quoted words gone" or "still present". Line 148 admits that "a wording that was changed but still starts the same shows as 'still present'". So a "still present" row does not show whether the sentence was changed or left. A "gone" row does not say what replaced it. The line 148 definition of "Held" applies only to the first table. This is the same gap as F1.1, reduced but not closed.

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
F3.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
