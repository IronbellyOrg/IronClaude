6c9e80f557b329a565ebffbcd83cf150397467cf
Review one task for spec compliance.

Task brief: ## Task 7: Run the checks and record what was done in the result file

Depends on: Tasks 3, 4, 5 and 6

Run `make sync-dev`, `make verify-sync`, `make lint-architecture`, `uv run ruff check` and `uv run ruff format --check` on the two test files, and the tests of the skill, the command, the user guide and the design page: `uv run pytest tests/skills/iteration_plan tests/skills/test_iteration_plan_protocol.py tests/skills/test_iteration_plan_return_contract.py tests/skills/test_worker_contract.py tests/skills/test_turn_end_marker.py tests/commands/test_iteration_plan_command.py tests/hooks/test_iterplan_worker_guard.py tests/core/test_how_we_work_routing_table.py tests/recommend/test_routing_refresh.py tests/docs`, then `uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_user_setup.py tests/cli/test_install_retired_files.py tests/agents tests/skills/test_primitive_dual_surface_lookup.py tests/core`. Check the import of the eight names. Write each command's log under `./artifacts/` (for example `./artifacts/t7-pytest.log`). Then add to section 11 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` a subsection 11.2 "What was done, item by item" (one line per item of 11.1: where, what changed, the code line checked), a counts table (lines and bytes before at base 4cf7e6969 and after, for each changed file) and the command results with their output, leaving one marker `{{PLACEHOLDER: reader rounds, not verified and deviations}}` for Task 8 and Task 9 to fill.

Acceptance criteria:
- T7.AC1: Every command above exits 0, or each failing test is named with its output and compared with base commit 4cf7e6969 in section 11.2.
- T7.AC2: Section 11.2 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` has one line for each item of 11.1 (B-3 with its eight lines, B-4 with its four places, M-10 to M-14 and M-16), a before and after count for each changed file, and the output of the commands; the import of the eight names is recorded as exit 0.
- T7.AC3: The result file holds no em dash and no en dash, and exactly one placeholder marker.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 6c9e80f557b329a565ebffbcd83cf150397467cf
Diff against the start snapshot: Start snapshot tree: 6c9e80f557b329a565ebffbcd83cf150397467cf. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-2-source.md                          | 51 --------------------
 .../result-strip-planning.md                       | 54 +++++++++++++++++++++-
 2 files changed, 53 insertions(+), 52 deletions(-)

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
