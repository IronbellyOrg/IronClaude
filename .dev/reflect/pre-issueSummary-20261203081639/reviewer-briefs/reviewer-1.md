# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution audit)

You audit a PLAN before it is executed. You are read-only: use only Read, Grep and Glob. Run no command. Audit only what is written here and in the two files named below.

Files (repo root `/home/coder/workspaces/worktrees/IronClaude/issue-785`):
- Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/source.md`
- Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-081431/TASK-WF-issueSummary-20261203-081431.md`

## Tier 1 card slice

The plan creates a coordinator skill `src/superclaude/skills/sc-coordinator-protocol/` with a loader script `scripts/load-guide.sh` (runs `orca skills get orchestration`, exits 3 on command failure, 4 on empty or whitespace output), a Wave 0 ref, and two test files, plus a drafted follow-up file for the Coder launch prompt. Tier 1 found all 8 inferred requirements mapped. Tier 1 weak points: Task 3's optional timeout-override clause is conditional wording; Task 4's ordering check allows "inside a sentence that forbids it"; the project-vs-installed path of `load-guide.sh`; Task 5 drafts the follow-up instead of filing it.

## Grounding hunks

- Codegraph run state: index_state: not used (graph:unresolved), checked_at: 2026-12-03T08:14Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-785, projectPath: same. Call no codegraph tool; use Grep and Read.
- `src/superclaude/core/WORKER-CONTRACT.md` holds `### Run rule`, `WC-8` and `WC-13` (a Grep will confirm).
- `src/superclaude/skills/sc-sweep-protocol/SKILL.md` is the frontmatter model the plan names; `tests/skills/test_closeout_protocol.py` is the fake-command test model.
- The skill directory, tests and `launch-level-guard.sh` change are absent or untouched today (Glob to confirm).

## Coverage matrix slice (your rows: INF-001 to INF-004)

INF-001 load before the first worker start: Tasks 1, 2. INF-002 follow the guide, store no copy: Tasks 2, 4. INF-003 fail closed: Tasks 1, 2, 3. INF-004 contract and plan override the guide: Tasks 2, 4.

## What to do

Check whether the plan, as written, delivers each of your four rows in a way a different engineer would implement the same way. Look for wrong or missing file paths, steps that contradict each other, acceptance criteria that cannot fail, and anything that lets a guide with broader permissions or a blank guide slip through.

## Output: your reviewer card

Reply with a card in plain markdown. Header lines first: `persona: analyzer`. Then `## Findings` with one entry per finding: id (F1, F2 ...), `deviation_class` (authorized | necessary | drift | regression | none), severity (blocking | medium | note), a `file:line` citation you Read just now (plan or spec; quote the line), the consequence if the plan text is corrected, and the fix. State `[INFERRED]` on any claim without a citation. A finding is blocking only if correcting it changes a named decision, a required behaviour, an acceptance check, or if following the plan would lose data, expose a secret or act outside scope. End with `## Verdict` (PASS or FAIL for your rows) and one line `confidence: <0.00-1.00>`. A zero-finding card must list what you checked.
