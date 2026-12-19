b4bbba28ab5d9616107028c3abb9776d623c36a2
Review one task for spec compliance.

Task brief: ## Task 7: Rewrite the refs of waves 4 and 9 to 13

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/review.md`, `refs/approve.md`, `refs/apply.md` and `refs/return-contract.md` as removals R24 to R27 of `./source.md` section 2 describe. `review.md`: the five steps of a round (`prepare qa`, `superclaude review ledger revise` from round 2, start the reviewer and `worker --end-check`, `check qa`, then `superclaude review merge` and `ledger verdict`), what to do after a verdict that is not PASS, the cap wait in short form, the Decision rows named in the approval line and deferred after it. `approve.md`: `live`, `plan-writes`, the plan review, `brief`, `ruling approve` in order; what the brief shows the person; the approval line form `approved ap-<run id>-plan-<plan code>` with its optional `without`, `no-publish` and `accept-findings` parts in that order; one sentence that `--at` is an ISO time given with `Z` or an offset. `apply.md`: the order `live`, `plan-writes`, `apply` (dry run), `apply --approved <approval id>`, `ready-check`; the seven journal state words; that only `apply --approved` writes to GitHub and never over a value already set; what to tell the person when it exits 1 (partial). `return-contract.md`: `status --final`, the table of the nine keys of `iteration_plan_return` (what each means), and print the block once, last, as a fenced yaml block. Delete the write-plan tables of Pipeline and Status and every restated check.

Acceptance criteria:
- T7.AC1: `refs/return-contract.md` has a row `| \`<key>\` |` for each of the nine keys in `templates/build/result.md`, and `refs/review.md`, `refs/approve.md` and `refs/apply.md` keep the headings or wave titles that `SKILL.md` Waves table points to.
- T7.AC2: `refs/approve.md` states the approval line form and the `--at` sentence; `refs/apply.md` names the seven journal states `verified`, `already-correct`, `left-alone`, `drift`, `restricted`, `skipped-closed` and `failed`.
- T7.AC3: Each of `refs/approve.md` and `refs/apply.md` still exists, so `tests/skills/iteration_plan/test_approved_guard.py` (which plants a write in them) still passes.
- T7.AC4: No ref copies an error cell of `data/error-codes.json`, and every `E-ITER-` token is a code of that file.
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: b4bbba28ab5d9616107028c3abb9776d623c36a2
Diff against the start snapshot: Start snapshot tree: b4bbba28ab5d9616107028c3abb9776d623c36a2. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 87 ----------------------
 .../sc-iteration-plan-protocol/refs/apply.md       | 37 ++-------
 .../sc-iteration-plan-protocol/refs/approve.md     | 61 ++-------------
 .../refs/return-contract.md                        | 20 ++---
 .../sc-iteration-plan-protocol/refs/review.md      | 20 ++---
 5 files changed, 29 insertions(+), 196 deletions(-)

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
