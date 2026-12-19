e94923d9c405c875e4dcb578ed97288d98181520
Review one task for spec compliance.

Task brief: ## Task 8: Run fresh readers on the changed files and fix what holds

Depends on: Task 7

Start one fresh reader per changed prose file in parallel (`SKILL.md`, `refs/cards.md`, `refs/themes.md`, `refs/links.md`, `refs/return-contract.md`, `refs/apply.md`, `refs/review.md`, the command, the user guide section, and the changed lines of the design page), with the reader instructions of the earlier rounds (check every sentence against the code and data it describes, grade by what changes if the sentence is corrected, write a stub-first report) and no note of the edits. Write each report under `./artifacts/t8-round-<n>/`. Fix what holds in the changed files, at most 3 rounds, and stop when a round has no Blocking item. A finding in a file this round did not change is logged in the result file and not fixed. Rerun the checks of Task 7 after the last fix. Record each round in section 11 of the result file: the file and sentence of each finding, whether it held, what changed and what is left.

Acceptance criteria:
- T8.AC1: Each report under `./artifacts/t8-round-1/` exists with `Status: complete`, and the last round has no Blocking item.
- T8.AC2: The result file lists every finding of every round with its file and sentence, whether it held and what was changed or left; a finding that is only a statement of the design page's old false statements is named as left for Clay, not repaired.
- T8.AC3: The checks of Task 7 pass again after the last edit (`make verify-sync`, `make lint-architecture`, the skill, command and worker tests), recorded in the result file.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: e94923d9c405c875e4dcb578ed97288d98181520
Diff against the start snapshot: Start snapshot tree: e94923d9c405c875e4dcb578ed97288d98181520. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-2-source.md                          | 51 ----------------------
 .../result-strip-planning.md                       | 51 ++++++++++++++++++++--
 docs/designs/sc-iteration-plan.md                  |  6 +--
 3 files changed, 51 insertions(+), 57 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T8.AC1 at=docs/designs/sc-iteration-plan.md:571 anchor="the last round has no Blocking item" chk=amiss:y,false:y,harm:n,constraint:n family=t8-last-round-blocking fix=delete the false clauses at line 571 (--complete flag, iterplan quiet, only the checker verb flips it), run a round 3 reader on the eight lines and record it: the last round (t8-round-2) still had a Blocking item on a line this round rewrote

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
