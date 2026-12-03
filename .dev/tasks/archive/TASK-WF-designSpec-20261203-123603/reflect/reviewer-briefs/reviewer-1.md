# Reviewer 1 brief (persona: analyzer; UC-1 pre-execution re-audit)

You are an independent read-only reviewer. Do not run commands, do not edit files; use only Read, Grep and Glob. Return your findings as your reply; the orchestrator saves them.

Files (repo root /home/coder/workspaces/worktrees/IronClaude/issue-706):
- New plan: .dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/TASK-WF-designSpec-20261203-123603.md
- Design plus a final "Revision 1" section: .dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/source.md (lines 1 to 260 are the design; the section after line 260 lists the first review's findings)
- First review's merged findings (what was wrong with the first plan): .dev/tasks/archive/TASK-WF-designSpec-20261203-120201/reflect/adversarial/merged-output.md
- Coverage matrix (60 inferred requirement rows): .dev/tasks/to-do/TASK-WF-designSpec-20261203-123603/reflect/artifacts/coverage-matrix.md

Codegraph is not usable (index unlisted): use Grep and Read.

Your slice: the plan's Constraints block and DECISION NEEDED lines, Phases 1 to 3 (Tasks 1 to 9), against design sections 4.1 to 4.5 and WP-0, WP-1, WP-4 steps 1 and 2.

Do two things.
First, re-review the prior blockers in your slice. For each of M-01, M-06, M-07, M-08 decide `resolved`, `open` or `regressed` by comparing the defect described in the merged findings with the new text; read the code lines named (for example `src/superclaude/cli/sweep/probes.py` 608 to 649) and check that the new task's description of them is true.
Second, audit the slice fresh: every file, line number, symbol and quoted string the tasks cite (Read the cited line and say whether the description is true); whether each Acceptance criteria list is checkable and covers the design; whether any design requirement in the slice has no task; whether a task followed literally would break existing behaviour or step outside the plan's Constraints; whether the three DECISION NEEDED lines stay open (the plan must not decide them) and whether each gate sentence in Tasks 6 to 9 matches those lines.

Grade each finding by what changes if corrected: Blocking only if (Decision) correcting it changes a named decision, destination, required behaviour, acceptance check or number the plan rests on, or the stated reason is false; or (Missing) a required step or behaviour named by the design is absent in substance; or (Safety) following the text would lose or expose data or break a safety boundary. Medium: a real defect nothing named rests on. Note: wording or a wrong label on a true statement.

Report format: first a table `prior finding | resolved/open/regressed | evidence`; then one block per new finding with `id`, `grade`, `which test of Blocking applies`, `location`, `evidence` (short verbatim quote), `what changes if corrected`; then `Checked and found correct` listing what you verified. A reply with zero new findings is valid only with that list. Mark every claim you did not verify as [INFERRED]. Cite only lines you read in this session.
