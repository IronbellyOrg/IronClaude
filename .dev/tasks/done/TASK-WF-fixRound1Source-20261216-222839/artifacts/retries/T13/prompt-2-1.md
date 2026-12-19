97ee0e60adc68cb6308e5ad7333b405ef4a7920b
Review one task for spec compliance.

Task brief: ## Task 13: Run the fresh readers and fix what holds

Depends on: Task 12

Start fresh readers at the same time, one per changed prose file (`SKILL.md`, each of the 12 refs, the command, the user guide section, and the design page lines 43 and 146), each told to report every sentence that states something the code or data decides and disagrees with it (no edit notes given), plus one fresh reader that compares the whole skill folder with the template of section 1 of the result file and reports everything that goes beyond it. Fix each finding that holds, repeat, stop when a round finds no Blocking item or after three rounds. Write each round's findings, whether each held and what was changed, and what is left, into section 10.3 of the result file, with the reader reports under `./artifacts/t13-round-<n>/`; after the last fix run the checks of Task 12 again.

Acceptance criteria:
- T13.AC1: Section 10.3 lists each round and each finding with the file and sentence, whether it held and what was changed; what is left after the last round is written down.
- T13.AC2: After the last fix, `make verify-sync`, `make lint-architecture` and the tests of Task 12 pass again, or each remaining failure is named with whether it fails on base commit 1a85f4922.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file except the one clause of Task 5, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass.
- Delete, do not move. Add no new file, section or rule; the only additions are the one-clause sentences that Tasks 1 to 8 name.
- Add no size number as a limit anywhere, in prose or in a test. No em dash and no en dash in anything written; plain English.
- The removal list in `./source.md` (X1 to X23) is the scope of each task below; the same list was written into section 10.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any cut.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 97ee0e60adc68cb6308e5ad7333b405ef4a7920b
Diff against the start snapshot: Start snapshot tree: 97ee0e60adc68cb6308e5ad7333b405ef4a7920b. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-1-source.md                          |  77 ---------------
 .../result-strip-planning.md                       | 110 ++++++++++++++++++++-
 .../refs/return-contract.md                        |   2 +-
 .../sc-iteration-plan-protocol/refs/review.md      |   2 +-
 4 files changed, 108 insertions(+), 83 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T13.AC1 at=result-strip-planning.md:484 chk=amiss:y family=ac1-findings-not-listed: comparer and design findings only as aggregate rows
F1.2 ac=T13.AC1 at=result-strip-planning.md:473 chk=false:y family=stop-reason-false: heading said no item blocks, design reader counted blocking=1
F1.3 ac=T13.AC2 at=result-strip-planning.md:496 chk=amiss:y family=ac2-rerun-subset: rerun omitted tests/hooks and tests/docs and the second set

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
