persona: qa
model_class: opus
model: claude-gw-tier1a (opus alias)

# Reviewer 2 card: plan TASK-WF-issueSummary-20261203-223214 vs its source

Grounding root: /home/coder/workspaces/worktrees/IronClaude/issue-787 (code index stale, Read/Grep/Glob only). Verdict: FAIL, 2 blocking findings with one-line fixes, 5 notes.

## Findings

| id | grade | claim | citation |
|---|---|---|---|
| R2-1 | Blocking (Decision) | The Task 5 negative tests for worker-stop and terminal send cannot prove the deny list works. Task 5 adds `orca orchestration worker-stop` and `orca terminal send --text x` to a ref with no table row, then asserts only that `check_orca_commands` raises AssertionError. The allowed-table check from Task 2 already raises on any command with no row, so both tests pass even if `check_orca_deny` has no worker-stop or terminal-send branch. The `run-create` test with no table row has the same problem (the empty-Condition run-create test does reach the deny check). The plan already avoids this for task-create by adding "(also with a table row for it)". Fix: call `check_orca_deny(copy)` directly, or add a matching table row, or use `pytest.raises(..., match=<deny message>)`. | plan:82, plan:85, plan:46, plan:59, source.md:12 |
| R2-2 | Blocking (Decision) | The last acceptance check of Task 5 cannot pass as written: it says `git status --short` lists only three source/test paths and the plan package, but `.dev/issues/787/` (8 files) and the reflect output folder are untracked and will also appear. [INFERRED: untracked state from the session snapshot]. Fix: limit the check to `git status --short -- src tests`. | plan:87; Glob .dev/issues/787/* |
| R2-3 | Note | Task 4 "a thirteenth table row added": the real table has 2 rows and the cap fails above 12, so the test must add 11 rows. | plan:46, plan:30, plan:72, plan:75 |
| R2-4 | Note | WORKER_ACTOR_RE is described only by example phrases; a loose regex would reject the Wave 2 row, but Task 3's "passes on the real skill" check catches that first. | SKILL.md:61, plan:59, plan:62 |
| R2-5 | Note | Task 2's rule for where the command words stop is loosely worded: the token after worker-start is a backtick-comma, and the loader has `2>/dev/null`. The positive test with exact tuples forces a correct implementation. | plan:46, plan:49, refs/start-worker.md:6, scripts/load-guide.sh:17 |
| R2-6 | Note | The coverage matrix omits 3 requirement-bearing parts of the source (preserve scaffolding L21; do not copy observer/sweep restrictions L28; #786 Run verbs later L31). The plan covers all three. | source.md:21, :28, :31 |
| R2-7 | Note | Rejecting every `terminal send` is stricter than the source's "terminal send to a worker"; the contract's A1b/A3 allow one typed copy. No built wave uses it; the plan states the choice in Constraints. | WORKER-CONTRACT.md:175, :177; plan:22; source.md:12, :33 |

## Checked and found sound

- Coverage: all 41 lines of source.md re-read; INF-001, 002, 004 to 008, 010, 011 map to tasks; INF-003 and INF-009 are handled by Constraints.
- The only lowercase `orca ` hits in the skill folder are SKILL.md:61, refs/start-worker.md:6, refs/watch.md:6, scripts/load-guide.sh:17; templates have none. The watch.md reword is needed.
- Excluded correctly: `refs/orca-guide.md` paths, capitalised "Orca".
- Task 1 against existing checks: check_ordering, `_waves`/`_section`, check_file_table, check_codes, check_skill_md (108 lines, cap 200), check_text_rules, check_boundaries, and the loader test all remain satisfied by the planned edit.
- Task 2 reuse: `_files`, `_section`, the check_codes reading pattern, the `copy` fixture and `_edit_skill` all exist.
- Deny entries against source:12 are each covered in Task 3; the coordinator's own worker-start is protected by Task 3's pass check and Task 5's positive fixture.
- Order and conflicts: dependencies are in the right order; no task contradicts a Constraint.

## Self-confidence

0.82
