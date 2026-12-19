673032ea6a3bf449aba2fd61758eb614eaec3a3f
Review one task for spec compliance.

Task brief: ## Task 1: Rewrite SKILL.md in the exemplar shape

Rewrite `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` as removals R1 to R10 of `./source.md` section 2 describe, keeping the frontmatter fields (`name: sc:iteration-plan-protocol`, `allowed-tools: Read, Write, Edit, Bash, Task, Skill`), the headings `## Inputs`, `## Rules`, `## Files of this skill`, `## Waves`, `## The four waits`, `## Return contract`, `## Error handling`, `## Will Do` and `## Will Not Do`, and both command paths (`~/.claude/commands/sc/iteration-plan.md` and the project `.claude/commands/sc/iteration-plan.md`). Shape: a short purpose; an Inputs table of command form and first driver verb; one short line each for `<run dir>`, `<run-id>`, `<checkout>` and `--session`; Rules as short bullets (who runs it, the one driver command line, the six shared exit codes in one sentence, scripts decide and workers judge, the `Task` start rule, stub-first files, how a ruling and the approval are recorded, what is written and when, resume); a Files table with one row per group that names every file of the folder (paths exactly, each file once); a Waves table with the columns Wave, Name, Ref (waves 8, 12 and R say "not built in this version" in the Ref column and name no ref) plus one sentence that the checker verb, not the session, decides that a wave ended; the four waits; the return contract in a few lines; an error table with the columns Code, Scenario, Behavior with one short cell each for all 38 codes of `data/error-codes.json` and nothing copied from its `when` or `effect` text; Will Do and Will Not Do of about nine short bullets each, without the long refusal lists.

Acceptance criteria:
- T1.AC1: `SKILL.md` has no `Ends when` column, no `Gate` column, no `Wave` / `When` / `Effect` / `Exit` columns in the error table, and no sentence that says a test compares a table cell for cell.
- T1.AC2: Every code of `src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json` is a row of the error table and every `E-ITER-` token in the file is a code of that data file.
- T1.AC3: The Files table names every file that exists in the skill folder after Tasks 4 to 7 and no file that does not; the refs `handoffs`, `publish`, `refresh` and `dependencies` appear nowhere in it.
- T1.AC4: No wide dash, no `src/superclaude/` path, no person, repository, organization or branch name appears (the checks of `tests/skills/test_iteration_plan_protocol.py` named in Task 9 pass).
- T1.AC5: The one sentence on giving `--at` as an ISO time with `Z` or an offset is in `refs/approve.md` (Task 7), not here.
- T1.AC6: Start state: none, launch path unchanged: src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md:1
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: 673032ea6a3bf449aba2fd61758eb614eaec3a3f
Diff against the start snapshot: Start snapshot tree: 673032ea6a3bf449aba2fd61758eb614eaec3a3f. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       |  87 ---------
 .../skills/sc-iteration-plan-protocol/SKILL.md     | 214 ++++++++++-----------
 2 files changed, 102 insertions(+), 199 deletions(-)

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
