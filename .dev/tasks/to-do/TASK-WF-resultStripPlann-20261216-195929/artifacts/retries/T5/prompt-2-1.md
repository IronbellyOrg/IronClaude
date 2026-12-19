d20fd148faba429c1e23e33ece389625e6c59b61
Review one task for spec compliance.

Task brief: ## Task 5: Rewrite the refs of waves 0 to 4

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/intake.md`, `refs/snapshot.md`, `refs/cards.md`, `refs/themes.md` and `refs/links.md` as removals R16 to R20 of `./source.md` section 2 describe. Each ref says: which verbs the session runs in which order and with which arguments, what to tell the person, how to answer a wait or repair a failed check (`prepare --rebuild`, `worker --take-over`, `ruling add`, `intake --run --amend`), and nothing about how the driver does it. Keep in `refs/cards.md` the section titled `The worker loop` in short form (start the registered workers together, `worker --wave <n> --end-check`, one replacement worker for a rejected job), because `refs/themes.md`, `refs/links.md` and `refs/review.md` point to it. Where a ref used to list stops, say once that the codes are in the error table of `SKILL.md`.

Acceptance criteria:
- T5.AC1: `refs/intake.md` still gives the `ruling add --kind branch-role` command form for the branch-role wait and the `--amend` and `--resume` forms; `refs/snapshot.md` still names the verbs `pull`, `carryover` and `ongoing` in that order.
- T5.AC2: `refs/cards.md` still has a heading `The worker loop` and `refs/themes.md`, `refs/links.md` still point to it by that title.
- T5.AC3: No ref of this task describes a driver function, a check list, an exit code per verb, a file-name list of what a verb writes, or a table that copies `data/vocabulary.json`.
- T5.AC4: Every `E-ITER-` token in these files is a code of `data/error-codes.json`.
- T5.AC5: `grep -rn "refs/\(handoffs\|publish\|refresh\|dependencies\)" src docs/user-guide` finds nothing (`SKILL.md` from Task 1 and `refs/themes.md` from this task are both rewritten); `docs/designs/sc-iteration-plan.md` is handled in Task 8. (F1)
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: d20fd148faba429c1e23e33ece389625e6c59b61
Diff against the start snapshot: Start snapshot tree: d20fd148faba429c1e23e33ece389625e6c59b61. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 87 ----------------------
 docs/user-guide/commands.md                        | 14 ++--
 .../sc-iteration-plan-protocol/refs/apply.md       | 37 ++-------
 .../sc-iteration-plan-protocol/refs/approve.md     | 61 ++-------------
 .../sc-iteration-plan-protocol/refs/assign.md      | 64 +---------------
 .../sc-iteration-plan-protocol/refs/cards.md       | 22 ++----
 .../sc-iteration-plan-protocol/refs/intake.md      | 27 ++-----
 .../sc-iteration-plan-protocol/refs/links.md       | 22 ++----
 .../skills/sc-iteration-plan-protocol/refs/map.md  | 71 ++----------------
 .../refs/return-contract.md                        | 20 ++---
 .../sc-iteration-plan-protocol/refs/review.md      | 20 ++---
 .../sc-iteration-plan-protocol/refs/select.md      | 46 ++----------
 .../sc-iteration-plan-protocol/refs/snapshot.md    | 20 +----
 .../sc-iteration-plan-protocol/refs/themes.md      | 24 +-----
 14 files changed, 78 insertions(+), 457 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T5.AC3 at=src/superclaude/skills/sc-iteration-plan-protocol/refs/links.md:8 anchor="a file-name list of what a verb writes" chk=y,n,n,n family=ac3-file-list fix=cut the file names from step 4 first=start origin=new: Step 4 named the five link plan files that apply links writes.
F1.2 sev=blocking trigger=B4 ac=scope at=src/superclaude/skills/sc-iteration-plan-protocol/refs/snapshot.md:9 anchor="Where a ref used to list stops, say once that the codes are in the error table of `SKILL.md`." chk=n,n,n,y family=stops-pointer fix=add one sentence to refs/snapshot.md saying the stops of this wave are in the error table of SKILL.md first=start origin=new: refs/snapshot.md named only E-ITER-SNAPSHOT-COUNT and never pointed to the error table.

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
