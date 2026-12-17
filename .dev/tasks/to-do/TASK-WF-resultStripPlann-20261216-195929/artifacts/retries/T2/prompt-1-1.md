ac7133793dc26fae3c280dece9d1bb34b28bfe78
Review one task for spec compliance.

Task brief: ## Task 2: Trim the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md` as removals R11 to R13 of `./source.md` section 2 describe: keep the frontmatter, Triggers, Usage, Examples, Activation (naming `Skill sc:iteration-plan-protocol` and both skill paths), the STOP rules after Activation and Related Commands; cut each Options cell for `--iteration`, `--resume`, `--take-over`, `--amend-config` and `--status` to one plain sentence (keeping the default and the "needs `--resume`" or "needs a run id" note); shorten Outputs; make the Boundaries Will and Will Not bullets identical to the Will Do and Will Not Do bullets of `SKILL.md` from Task 1 (the exemplar `sc-closeout-protocol` keeps them identical); keep the intro to two short sentences on what this version builds.

Acceptance criteria:
- T2.AC1: The Options flags equal the Usage flags in both directions, each flag has a default and a meaning, and each example is a built form (the checks of `tests/commands/test_iteration_plan_command.py` that Task 10 keeps pass).
- T2.AC2: The Boundaries bullets equal the `SKILL.md` Will Do and Will Not Do bullets.
- T2.AC3: No Options cell states a rule about finding the run folder, the `dir=` line, baseline hashes or what `status` reads.
- T2.AC4: `make lint-architecture` prints no error or warning for `iteration-plan.md`.
- T2.AC5: Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1
Global constraints: ## Constraints

- Delete, do not move. Add no new file, no new section and no new rule, except one short sentence where a removed sentence was the only place a behaviour the session needs was stated (put it where the exemplars `sc-closeout-protocol` and `sc-issue-protocol` put such a thing).
- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/`, `data/` or `templates/`. Its tests under `tests/skills/iteration_plan/` stay and must pass.
- Add no size number as a limit anywhere, in prose or in a test.
- `data/error-codes.json` stays the one place for the wave, when, effect and exit of each code; `SKILL.md` must not copy them.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy).
- Plain English in anything a person reads; no em dashes or en dashes. Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
- The removal list in `./source.md` section 2 (R1 to R31) is the scope of each task below.
Start sha: ac7133793dc26fae3c280dece9d1bb34b28bfe78
Diff against the start snapshot: Start snapshot tree: ac7133793dc26fae3c280dece9d1bb34b28bfe78. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../result-strip-planning.md                       | 87 ----------------------
 src/superclaude/commands/iteration-plan.md         | 26 +++----
 2 files changed, 13 insertions(+), 100 deletions(-)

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
