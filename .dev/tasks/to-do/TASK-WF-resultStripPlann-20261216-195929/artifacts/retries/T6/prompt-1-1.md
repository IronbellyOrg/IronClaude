ee00cdb51687a8a26f4a44f2d8636dbb96452d46
Review one task for spec compliance.

Task brief: ## Task 6: Rewrite the refs of waves 5 to 7

Depends on: Task 4

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/refs/select.md`, `refs/assign.md` and `refs/map.md` as removals R21 to R23 of `./source.md` section 2 describe. `select.md`: the one verb `select --run <run dir>`, the reasons are the closed lists in `data/vocabulary.json`, the rulings that change it with who may record each, the approver's own words where the rule needs them, rerun after a ruling. `assign.md`: the one verb, rulings `person` and `theme-owner`, `E-ITER-NO-OWNER` means fix the input and rerun from wave 5. `map.md`: `build map`, then `check map`; a failed check is fixed in an earlier wave and the map is never edited by hand; the MAP checks are in `scripts/lib/mapcheck.py`, run by the verb. Delete the 16-rule table, the 7-rule and split-rule tables and the 26-row MAP table.

Acceptance criteria:
- T6.AC1: None of the three refs contains a markdown table that lists rules, reasons or checks of the driver.
- T6.AC2: `refs/map.md` says the map is never edited by hand and names both verbs; `refs/select.md` and `refs/assign.md` each name their verb and the rulings that change the result.
- T6.AC3: No ref names a person, repository, organization or branch, and every `E-ITER-` token is a code of `data/error-codes.json`.
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: ee00cdb51687a8a26f4a44f2d8636dbb96452d46
Diff against the start snapshot: Start snapshot tree: ee00cdb51687a8a26f4a44f2d8636dbb96452d46. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 87 ----------------------
 .../sc-iteration-plan-protocol/refs/assign.md      | 64 +---------------
 .../skills/sc-iteration-plan-protocol/refs/map.md  | 71 ++----------------
 .../sc-iteration-plan-protocol/refs/select.md      | 46 ++----------
 4 files changed, 14 insertions(+), 254 deletions(-)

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
