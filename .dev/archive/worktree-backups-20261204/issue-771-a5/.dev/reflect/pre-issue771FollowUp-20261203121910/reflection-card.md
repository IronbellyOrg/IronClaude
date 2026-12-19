# Tier 1 reflection card (UC-1, pre-execution)

Spec: .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/source.md
Plan: .dev/tasks/to-do/TASK-WF-issue771FollowUp-20261203-121409/TASK-WF-issue771FollowUp-20261203-121409.md
Codegraph: not used (shell hooks are not indexed); floor = Grep/Read. index_state for the run: fresh (see package artifacts/codegraph-grounding.md).

## Coverage map (Step 1B.0)

Pass 1 (labeled IDs): 0 rows. Pass 2 (inferred, quote-pinned): 10 rows. coverage_degraded: parsed-sparse (inferred 10 > parsed 0), so no Tier 1 stop.

| id | source quote (source.md) | task coverage | result |
|---|---|---|---|
| INF-001 | "at level full-submit the guard allows a push only to the branch that was recorded for the launch" (source.md:5) | Task 1 (record), Task 3(a)(b) | mapped |
| INF-002 | "denies forced staging of ignored files" (source.md:5) | Task 3(c) | mapped, bypassable (finding F2) |
| INF-003 | "no change to levels worktree and full" (source.md:5) | Constraints, Task 3 acceptance bullet 3 and 4, Task 2 | mapped |
| INF-004 | "a full-submit record without a branch must fail closed to denying the push" (source.md:12) | Task 3 acceptance bullet 2 | mapped |
| INF-005 | "keep the one-word record readable by older guard copies where possible" (source.md:12) | Constraints, Task 1 acceptance bullet 3 | mapped |
| INF-006 | "the guard stays a bash hook with no new dependency" (source.md:12) | Constraints | mapped |
| INF-007 | "edit src/ and tests/ and docs only, never stage .claude/ paths; no upstream; UV only" (source.md:12) | Constraints (UV only not restated) | mapped |
| INF-008 | "Out of scope: an allowlist of staged paths ..., any change to SUBMIT_AUTHORIZED, R38 wording" (source.md:12) | Constraints | mapped |
| INF-009 | "coordinator duty H7/H8 ... starts the agent with `pending --level <level>`" (source.md:9) | Task 4 | mapped |
| INF-010 | "designs docs/designs/sc-issue-launch-level-hook.md and sc-issue-claim-pipeline-flag.md name the one-word record" (source.md:10) | Task 4 | partial (finding F5) |

coverage_pct (parsed) = null; coverage_pct_union = 10 mapped of 10 (2 with gaps: INF-002, INF-010).

## Findings (grounded)

F1 BLOCKING (Missing). The plugin mirror of both hooks is tracked and must stay byte-identical, and the plan never updates it.
- `plugins/superclaude/hooks/scripts/launch-level-guard.sh` and `plugins/superclaude/hooks/scripts/launch-job-identity.sh` are tracked files (git ls-files) and `cmp` shows both identical to the src copies today.
- tests/hooks/test_launch_level_guard.py:4753-4758 asserts `mirror.read_text() == HOOK.read_text()` and the stamp text. Task 3 changes the guard and bumps the stamp, so `uv run pytest tests/hooks` (Task 3 acceptance) fails until the mirror is copied. `make sync-dev` copies to `.claude/`, not to `plugins/`.
- Fix: Task 2 and Task 3 each copy their hook to the `plugins/superclaude/hooks/scripts/` mirror, and the stamp test (and its name, "carry_stamp_three") is updated to 4.

F2 BLOCKING (Decision/Safety). The forced-staging check in Task 3(c) misses abbreviated long options.
- Task 3(c) names `-f`, `--force` and clustered short options. Git accepts any unambiguous prefix of a long option. I ran `git add --forc a.env` and `git add --f b.env` on ignored files in a scratch repo: both staged them (`git ls-files` showed a.env and b.env). So `git add --f .env` passes the planned check and the goal "denies forced staging of ignored files" (source.md:5) is not met.
- Fix: FORCEADD matches `--f`, `--fo`, `--for`, `--forc`, `--force` (any non-empty prefix of `--force`), plus the existing forms; acceptance adds `git add --f .env` and `git add --forc .env`.

F3 MEDIUM. Task 2 tells the implementer to size "the read limit at line 151". Line 151 is `data = os.read(fd, limit + 1)` where `limit` is the shared constant `LIMIT = 65536` (launch-job-identity.sh:71, :142) used for every state file; only the check at line 183 needs to change. "No larger" would push someone to lower a shared limit.

F4 MEDIUM. Unnamed dependents of the one-word record: tests/hooks/test_launch_level_guard.py:166 (`_pending` helper docstring and writer), src/superclaude/cli/issue_pipeline/brief.py:161 (comment on `pending`), docs/designs/issue-pipeline-guard-g2.md:18 and docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:264,1442 (describe the pending record). Task 4 updates only two design docs, so these drift.

F5 MEDIUM. Task 3 does not say where FORCEADD is detected. The `add` verb sits in the no-op list of the G3 subcommand table (launch-level-guard.sh:727), command position only; the new class must be added in that table, the class loop (line 809) and the table (lines 811-829), because the default arm `*) ll_deny LL-BROKEN` (line 828) would otherwise fire on an unlisted class. The plan names the loop for PUSHBR but not for FORCEADD.

F6 NOTE. Task 4 depends only on Task 1; the contract's H7 `--branch` instruction is only safe once the guard (Task 3) reads the record, so it should also depend on Task 3 (an older guard degrades the whole session to worktree, which is strict but loses the grant).

## Grounding verified this run

- Record read: launch-level-guard.sh:266 and :306 (`read -r -N 13`), level case :268-273.
- Canonical push regex and PROTECTED: launch-level-guard.sh:739-743; PUSHFORM for non-canonical push: :745.
- Class loop and table: :809-830. FS allows SUBMIT, COMMIT, PUSH, SKILL (:813).
- Identity hook: LEVELS :74, check :183.
- orca_worktree.py: publish_pending :1664, cmd_pending :1691, cmd_launch :1952 (record at :1997), `pending` --level choices :2130.
- Pins of the guard stamp: tests/hooks/test_launch_level_guard.py:265, :4756-4758; tests/skills/test_issue_orca_worktree.py:1392, :2156-2164, :2319-2322; GUARD_VERSION_LINE orca_worktree.py:1015.
