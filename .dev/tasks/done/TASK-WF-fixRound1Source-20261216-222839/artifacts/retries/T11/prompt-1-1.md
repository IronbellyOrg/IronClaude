557c092f91657f93700ed15cb8446cc438d85485
Review one task for spec compliance.

Task brief: ## Task 11: Correct the template and list the design page statements in the result file

Depends on: Task 10

Edit `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` as `./source.md` item M-9 says: in section 1 correct the claims that the exemplars leave out exit codes per verb and any walk through a script step (closeout `refs/settle.md:18,28,30,157` states exit codes per script step and what each step prints), correct "17-row STOP table" to 18 rows, and say in the table row for refs that the exemplars do state exit codes and printed lines of their scripts where the session acts on them. Then fill section 10.4 with the false statements about what exists on disk that the independent check listed as N-6 (the "Design only: nothing is built" line at `:7`; the eight-module `lib/` list at `:133`; `witnesses/` at `:137` and `:581`; `test_handoffs.py` at `:872`; 26 templates at `:535-565`; `--refresh` and ClickUp-call rows at `:111` and `:169`; `qa` targets at `:437-438`; the "UNVERIFIED" open items at `:485`, `:571`, `:1192`, `:1196`; `chains.md` at `:821`; `worker --stub` at `:460`; `check cards` catching foreign edits at `:485`; stale line numbers at `:885` and `:1067`), saying that they are identical at the base commit and were left.

Acceptance criteria:
- T11.AC1: Section 1 no longer says the exemplars leave out exit codes per verb or script step walk-throughs, and no longer says 17 rows for the implement STOP table.
- T11.AC2: Section 10.4 lists each N-6 statement with its line and says it is left on purpose.
- T11.AC3: The file holds no wide dash.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 557c092f91657f93700ed15cb8446cc438d85485
Diff against the start snapshot: Start snapshot tree: 557c092f91657f93700ed15cb8446cc438d85485. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          | 77 ----------------------
 .../result-strip-planning.md                       | 21 ++++--
 2 files changed, 17 insertions(+), 81 deletions(-)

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
