22b1ce9d421319080071d1feaf72cbdf54657cc6
Review one task for spec compliance.

Task brief: ## Task 2: Fix the command file (B-4, M-13)

Depends on: Task 1

Edit `src/superclaude/commands/iteration-plan.md`. Three changes. In the Options table (about lines 34 and 36): the `--resume` cell gains that a stopped or closed run is not continued or taken over; the `--amend-config` cell gains that without it a team file edit found at the start or end of a worker wave stops the run for good, and keeps "a change to a key the run cannot take in is refused" (`state.hold` at `scripts/lib/state.py:179-192`, `check_install` at `:687-705`, `reset_config_baseline` at `:708`). In the Boundaries section (about line 75), the Will Not bullet "Run as a worker, or work on another session's run without `--take-over`" gets the same clause as Task 1 gave the last Will Not Do bullet of `SKILL.md`, word for word, so the two stay equal.

Acceptance criteria:
- T2.AC1: The `--resume` cell of `src/superclaude/commands/iteration-plan.md` says a stopped or closed run is not continued or taken over, and the `--amend-config` cell says that without it a team file edit found at the start or end of a worker wave stops the run for good; both agree with `scripts/lib/state.py:179-192` and `:687-723`.
- T2.AC2: The Options table keeps four columns and seven flags, and every row still has a non-blank Default and Meaning (`test_options_name_every_usage_flag_once_with_a_default_and_a_meaning` in `tests/commands/test_iteration_plan_command.py` passes).
- T2.AC3: The Will Not bullets of the command equal the Will Not Do bullets of `src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md` (`test_boundaries_match_the_skill_will_do_and_will_not_do` passes).
- T2.AC4: Start state: none, launch path unchanged: src/superclaude/commands/iteration-plan.md:1
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 22b1ce9d421319080071d1feaf72cbdf54657cc6
Diff against the start snapshot: Start snapshot tree: 22b1ce9d421319080071d1feaf72cbdf54657cc6. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-2-source.md                          | 51 ----------------------
 docs/user-guide/commands.md                        |  4 +-
 src/superclaude/commands/iteration-plan.md         |  6 +--
 3 files changed, 5 insertions(+), 56 deletions(-)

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
