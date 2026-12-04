# T1 reflection card (UC-1, pre-execution)

Spec under review: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md` (a component design spec, 12 sections, 188 lines).
Plan under review: `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (9 tasks in 5 phases, written by /sc:workflow, depth standard).
Question: does the plan cover every requirement of the spec, and is it safe to hand to /sc:implement?

## Coverage (deterministic Wave 1B; artifact `artifacts/coverage-matrix.json`)

- Pass 1 (ID_REGEX `R-|REQ-|SPEC-|T-`): 0 parsed ids in the spec and 0 in the plan, so the spec is unlabeled.
- Pass 2: 40 inferred requirement rows emitted, each with a verbatim quote; 39 valid (spec lines cited in the matrix), 1 dropped at emission (INF-040: its quote is plan text, not spec text).
- Containment match (>= 0.6 content-word containment in one task): 29 of 39 matched, `coverage_pct_union` 0.7436, `S_dev_density` (union) 0.2564. `coverage_pct` (parsed-only) is null.
- Because inferred rows outnumber parsed rows, Step 1B.2b sets `coverage_degraded: parsed-sparse`, a table-wide pre-filter that forbids a Tier 1 stop.
- The 10 rows the lexical rule left unmapped are INF-004, 006, 008, 019, 020, 028, 029, 030, 036, 037. My manual read of each against the plan: all ten are covered in substance, and the miss is wording only. Evidence: INF-004 (pure functions, plain dict) is Task 4's opening paragraph; INF-006 (approvals directory required and must exist) is Task 5's check and Task 6's required option; INF-008 (listing authorizes nothing) is the plan Constraints and Task 7's wake step text; INF-019 (no state between wakes) is Task 5 acceptance "two consecutive `build` calls give identical output"; INF-020 and INF-036 (read-only, no subprocess or network) are Task 5's patched read-only test and Task 4's module acceptance; INF-028 (no change to `wake.md`) is Task 8's last sentence; INF-029 (contract no longer holds the sweep sentence) is Task 7 acceptance; INF-030 (registration test) is Task 6 acceptance; INF-037 (copies above 1 is reported, not acted on) is Task 5's `copies` field and Task 7's Completion sentence.

## Structural signals

- S_scope: 9 tasks. S_domains: 3 (code under `src/`, tests under `tests/`, docs under `docs/designs/`). S_dev_density: 0.2564.

## Grounding checks done by the orchestrator (all re-Read in this run)

- `_read_prompts` is defined at `src/superclaude/cli/issue_watch/cycle.py:1993` and called only by `_remember_prompt` (`cycle.py:2008`) and `status_report` (`cycle.py:2128`); no test names it. Task 1 is accurate.
- `prompt_allowed` and the two closed prompt patterns are at `src/superclaude/cli/issue_watch/launch.py:33-52`; `normalize_level`, `_STAGE_LINE`, `_LEVEL_LINE` and `MAX_BYTES` exist in `src/superclaude/cli/issue_pipeline/stage_steps.py`. Tasks 2 and 3 name real symbols.
- `format_utc` is in `src/superclaude/cli/issue_watch/predicates.py:53` (Task 4 names it correctly).
- The Wake order bullet appears in `src/superclaude/core/WORKER-CONTRACT.md` (Issue pipeline duties) and word for word in `docs/designs/issue-watcher-status-pipelines.md:197`; `tests/skills/test_worker_contract.py` has a parity test between the two. The plan's Task 7 edits both and names the parity test.
- The sweep attribution sits in three places the spec names (contract Completion and Stage progress bullets, status-pipelines design line 91) and one the spec missed: `docs/designs/issue-closeout-coordinator-route.md:34`. Task 8 covers the fourth place.
- The `tests/issue_watch/test_security_invariants.py` write-sign scan and `test_membership_single_path.py` scan both read every module of `issue_pipeline`, so the new `discover.py` is scanned; Constraints and Tasks 4 and 5 name this.

## Findings

- F1 (Medium): Task 3 says `declared` should "choose a line the same way `check_next_steps` does". `check_next_steps` (`stage_steps.py:109-114`) does not choose a line: it refuses unless exactly one `Stage:` and exactly one `Level:` line exist. The plan therefore leaves open what `declared` returns for a text with two Stage or two Level lines. An implementer who takes the first match would let `level-conflict` logic trust a file the existing checker refuses.
- F2 (Note): Task 5 adds the seventh report word `worktree-too-large` but gives its row shape in the Constraints only ("carries the `worktree` path in place of an `issue`"); Task 6's CLI test list does not include a `worktree-too-large` case.
- F3 (Note): Source section 7 item 5 says the verb prints no `approved` word; no task acceptance pins that.
- F4 (Note): the live run of source section 10 is intentionally not a task (needs an owner-named test issue and grants); Constraints say so. The plan's Task 9 only prepares the record.

## Recommendation

Proceed to Tier 2 (rubric pre-filter and rules 4 and 5 force it). Before /sc:implement, add one acceptance bullet to Task 3: a text with zero or more than one `Stage:` or `Level:` line gives `None` for that value, matching the refusal rule of `check_next_steps`; verify with `uv run pytest tests/issue_pipeline/test_stage_steps.py -q`.
