# Reviewer 1 brief (persona: analyzer; model class sonnet)

You are a read-only reviewer of a PLAN (UC-1, pre-execution). Audit the plan against its source and against the real code the plan relies on. You run no shell and edit nothing. Return your card as text.

## T1 card excerpt

Spec (the plan's source): `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/source.md`. Plan: `.dev/tasks/to-do/TASK-WF-c1EPlanSource-20261215-202600/TASK-WF-c1EPlanSource-20261215-202600.md` (10 tasks). The plan fixes false sentences in a ClickUp skill (`src/superclaude/skills/sc-iteration-clickup-protocol/`), its data/refs, a design page, and adds a test. Your lens: root cause and truth. Excerpt of the T1 card (`.dev/reflect/pre-c1EPlanSource-20261215202935/t1-card.md`): coverage 14 of 14; concerns: closed told sentences only sketched, `ast` feasibility of Task 3, line-number drift in design tasks, `.claude/` staging, and whether the facts in the plan's Constraints are right.

Your main job: check the FACTS the plan states in `## Constraints` (exit values by code, which verb can raise which stop, RESUMABLE contents, `_block_run`, the 429 and 401/403 rules, which verbs send ClickUp requests) against the code in `src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py` and `scripts/lib/clickup_api.py` and `data/error-codes.json`. A plan fact the code contradicts is a blocking finding (an executor would write a false sentence from it). Also check each task's acceptance criteria can actually be met and would catch a false sentence, and that a dependency or file named is real.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

Grading rule for each finding: Blocking only if correcting the text would change a named decision, required behaviour or acceptance check the plan rests on, or a required deliverable is absent, or following the plan would lose data or break a safety boundary. A wording or formatting defect is MINOR. A zero-finding result is valid if you state what you checked. Cite the repo-relative path and lines of the plan or spec for each finding.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-15T20:26:06Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1 projectPath=/home/coder/workspaces/worktrees/IronClaude/iteration-clickup-build-c1

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/iterclick.py:652-660
`RESUMABLE` is read from the file; also read `_block_run` (about 2578), `refuse_if_blocked` (about 826), `_conclude` (about 966), `_finish_run` (about 3658), `_check_list` (about 1309).

### src/superclaude/skills/sc-iteration-clickup-protocol/scripts/lib/clickup_api.py:149-256
Read `request`, `_on_http_error`, `_honor_pause`, `get_task`.

## Coverage slice

| Requirement | Task | Status |
|---|---|---|
| R-1, R-2 exit sentences | Task 7 | covered |
| R-3 told/meaning/steps | Task 1, Task 2 | covered |
| R-4 test | Task 3 | covered |
| R-9, R-10 design and refs | Task 4 to Task 9 | covered |
