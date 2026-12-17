# Reviewer 2 brief (persona: qa; UC-1 pre-execution audit)

You audit a PLAN before it is executed. You are read-only: use only Read, Grep and Glob. Run no command. Audit only what is written here and in the two files named below.

Files (repo root `/home/coder/workspaces/worktrees/IronClaude/issue-785`):
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/TASK-WF-issueSummary-20261203-081431.md`

## Tier 1 card slice

The plan creates a coordinator skill `src/superclaude/skills/sc-coordinator-protocol/` with a loader script `scripts/load-guide.sh` (runs `orca skills get orchestration`, exits 3 on command failure, 4 on empty or whitespace output), a Wave 0 ref, and two test files (`tests/skills/test_coordinator_guide_load.py`, `tests/skills/test_coordinator_startup_contract.py`), plus a drafted follow-up file for the Coder launch prompt. Tier 1 found all 8 inferred requirements mapped. Tier 1 weak points: Task 3's optional timeout-override clause is conditional wording; Task 4's ordering check allows "inside a sentence that forbids it"; the project-vs-installed path of `load-guide.sh`; Task 5 drafts the follow-up instead of filing it.

## Grounding hunks

- Codegraph run state: index_state: not used (graph:unresolved), checked_at: 2026-12-03T08:14Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785, projectPath: same. Call no codegraph tool; use Grep and Read.
- `tests/skills/test_closeout_protocol.py` (lines 1-50) builds fake commands on `PATH` in a pytest temporary directory and skips when `git`, `bash` or `jq` are missing; the plan's Task 3 copies that style.
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` has an `allowed-tools` frontmatter line; the plan's Task 2 sets `allowed-tools` to a `Bash(bash ~/.claude/skills/sc-coordinator-protocol/scripts/load-guide.sh:*)` pattern.
- The project rule in `CLAUDE.md`: installed primitives name installed paths (`~/.claude/skills/<name>/...`), never `src/superclaude/...`; edit under `src/superclaude/`, then `make sync-dev` and `make verify-sync`; never stage `.claude/`.

## Coverage matrix slice (your rows: INF-005 to INF-008)

INF-005 tests for ordering, refusal, no vendored guide: Tasks 3, 4. INF-006 Coder launch prompt change or follow-up: Task 5. INF-007 coordinate names with issues 782, 783, 786, 787: Constraints, Task 2. INF-008 scope: Constraints.

## What to do

Judge whether the tests the plan asks for would actually fail when the behaviour breaks (a test that cannot fail is a defect), whether each acceptance criterion is observable, whether any task depends on something an earlier task does not produce, and whether the plan's scope rules (no vendored guide, no `.claude/` staging, no GitHub writes, no Coder repository change) can be followed together. Check that Task 4's "each checked once by temporarily editing a copy through `tmp_path`" is feasible given the tests read the real skill directory.

## Output: your reviewer card

Reply with a card in plain markdown. Header lines first: `persona: qa`. Then `## Findings` with one entry per finding: id (F1, F2 ...), `deviation_class` (authorized | necessary | drift | regression | none), severity (blocking | medium | note), a `file:line` citation you Read just now (plan or spec; quote the line), the consequence if the plan text is corrected, and the fix. State `[INFERRED]` on any claim without a citation. A finding is blocking only if correcting it changes a named decision, a required behaviour, an acceptance check, or if following the plan would lose data, expose a secret or act outside scope. End with `## Verdict` (PASS or FAIL for your rows) and one line `confidence: <0.00-1.00>`. A zero-finding card must list what you checked.
