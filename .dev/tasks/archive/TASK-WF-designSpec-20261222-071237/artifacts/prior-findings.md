```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.61
citations_total: 81
citations_revalidated: 81
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the review of the 11-task plan for issue 1392 (reflect reads its default comparison branch from the roles file, installed text names branch roles, and a scan test keeps typed branch names out), checked against its source. Two reviewers on different Claude models read it, a debate merged their cards, and an independent reader re-checked every citation.
What each answer does: No answer needed from a person here. The workflow repairs the 3 blocking findings on a copy of the plan and reviews the copy again; the four owner questions in the plan are asked later, at plan approval.
Risks: as written, the plan would stop at its first owner-gated task (the executor retries a task it cannot finish and then halts), would let part of the work land after an owner `no` for OD-2, and never runs the issue's own regression gate; none of this changes any file until the plan is repaired and run.

## Inferred requirements (Pass 2)

The source has 13 parsed requirement ids and 40 inferred rows, each quote-pinned to its source line. Coverage over the union: 36 of 40 inferred rows map to a task; `coverage_pct` 1.0 is the parsed-only figure and the union figure is 0.9245; unmapped: INF-001, INF-006, INF-015, INF-040 (see D-010). `coverage_degraded: parsed-sparse` forced Tier 2.

| INF id | Verbatim quote (cut at 220 characters) | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | replace the fixed default by a call-time role lookup on the last step of `_resolve_base` | source.md:24 | MATCH; tasks: unmapped |
| INF-002 | `_names`, `_files`, `_hits`, allowlist, fixtures | source.md:25 | MATCH; tasks: T10 |
| INF-003 | role words instead of typed names | source.md:26 | MATCH; tasks: T1 |
| INF-004 | strict fakes, real repository, role-based agreement | source.md:27 | MATCH; tasks: T5 |
| INF-005 | only after the owner says yes | source.md:28 | MATCH; tasks: T9 |
| INF-006 | K1 must precede K4's reflect cases | source.md:31 | MATCH; tasks: unmapped |
| INF-007 | `_DEFAULT_BASE_BRANCH` and its comment (`:41-44`) are deleted. | source.md:44 | MATCH; tasks: T4 |
| INF-008 | else `branch = base_branch or _development_branch(cwd)`, inside a `try` of its own whose only job is to produce the branch name: | source.md:50 | MATCH; tasks: T4 |
| INF-009 | an empty or non-absolute `top` raises `ValueError` | source.md:51 | MATCH; tasks: T4 |
| INF-010 | becomes `ValueError(f"base-unresolved: no development role ({exc}); pass --base <ref> or set frontmatter start_commit")` | source.md:53 | MATCH; tasks: T4 |
| INF-011 | its failure keeps the existing message | source.md:54 | MATCH; tasks: T4 |
| INF-012 | a caller-supplied `base_branch` still wins and never reads the roles file | source.md:56 | MATCH; tasks: T4 |
| INF-013 | `base-unresolved:` with the reader's message plus the two ways out | source.md:62 | MATCH; tasks: T4 |
| INF-014 | No fallback to `origin/HEAD` and no typed name. | source.md:67 | MATCH; tasks: T4 |
| INF-015 | Hit forms (four contexts only; no verb forms, no pairs, no prose): | source.md:84 | MATCH; tasks: unmapped |
| INF-016 | a name alone in single backticks; | source.md:86 | MATCH; tasks: T10 |
| INF-017 | `origin/` or `refs/heads/` immediately followed by a name; | source.md:87 | MATCH; tasks: T10 |
| INF-018 | the operand of `--base` or `--base-branch` (space, tab or `=`), with an optional `origin/`. | source.md:88 | MATCH; tasks: T10 |
| INF-019 | A `..` range and a sentence-ending dot end a name | source.md:90 | MATCH; tasks: T10 |
| INF-020 | same text in an allowlisted path (not reported), in its sibling (reported) | source.md:101 | MATCH; tasks: T10 |
| INF-021 | same text in `docs/`, `README.md`, `KNOWLEDGE.md`, root `CLAUDE.md` (not scanned) | source.md:102 | MATCH; tasks: T10 |
| INF-022 | `roles(...)` with all three keys (an emptied `[roles]` fails the test) | source.md:103 | MATCH; tasks: T10 |
| INF-023 | every pull request into the development or release branch has needed one approving review | source.md:109 | MATCH; tasks: T1 |
| INF-024 | `origin/<development-branch>`; the trailing comment says it is the development role in `.github/branch-roles.conf` (at most 12 words) | source.md:110 | MATCH; tasks: T2 |
| INF-025 | Never merge anything, and never push to the default branch or to a development, staging or release branch. | source.md:111 | MATCH; tasks: T8 |
| INF-026 | never to the default branch or to a development, staging or release branch, and never with `--force` or `--force-with-lease`. | source.md:112 | MATCH; tasks: T8 |
| INF-027 | role wording; line 128 states today's values once; net byte change at most 0 | source.md:113 | MATCH; tasks: T3 |
| INF-028 | `PUSH_STEP` in `tests/skills/test_launch_prompt_handoff.py:69-72` changes to match; nothing else in that file changes. | source.md:115 | MATCH; tasks: T8 |
| INF-029 | the `CLAUDE.md` `--base` value, the PR template value and `refs/heads/<dev>` in the hook list equal `dev` | source.md:122 | MATCH; tasks: T6 |
| INF-030 | one merge-base call kept, total 2 becomes 3, merge-base argument equals the roles value | source.md:124 | MATCH; tasks: T7 |
| INF-031 | new whole-file digest plus one comment line in the existing style | source.md:125 | MATCH; tasks: T9 |
| INF-032 | key string only | source.md:126 | MATCH; tasks: T9 |
| INF-033 | two section hashes (only if OD-3 is yes; the 18846-byte ceiling is not raised) | source.md:127 | MATCH; tasks: T3 |
| INF-034 | May `tests/cli/reflect/test_cli_smoke.py:248-295` change as in section 6? | source.md:135 | MATCH; tasks: T4 |
| INF-035 | stop; no dated row, no exception | source.md:136 | MATCH; tasks: T10 |
| INF-036 | those lines stay; lines 128, 132, 135 are converted with no byte growth | source.md:137 | MATCH; tasks: T3 |
| INF-037 | both unchanged; the pull request says the brief conversion is incomplete and uses `Refs` | source.md:138 | MATCH; tasks: T11 |
| INF-038 | Stated limits (named in the pull request): | source.md:142 | MATCH; tasks: T11 |
| INF-039 | over 300, compress tests by parameterizing, never cut scope, then ask for a split. | source.md:144 | MATCH; tasks: T11 |
| INF-040 | The scan test, last (it needs steps 1, 2 and 4 to pass on the real tree). | source.md:152 | MATCH; tasks: unmapped |

Postscript: no INF row was dropped (40 of 40 MATCH).

## Verdict

FAIL as a plan to execute: 3 blocking, 5 medium, 3 note (finding_counts `{blocking: 3, label_high: 3, medium: 5, note: 3}`). Merge: `sc-adversarial-protocol` Mode A, base reviewer 1 (analyzer, sonnet class), convergence 1.00 over the advocates' 19 diff points; the Round 2.5 invariant probe added one HIGH item (INV-007, the executor halts on a gated task) and ten others, which the orchestrator graded in Round 3 (`adversarial/adversarial/rounds/round3-resolution.md`), so the figure does not cover those. Full rows: `adversarial/merged-output.md`; citation check: `artifacts/evidence-validation.md` (81 re-read, 2 dropped from one row, 2 line-off). Status is `partial` because the evidence validator dropped two citations. Panel notes: `panel/notes.md` (anthropic-only, 2 reviewers, executor class unknown, reviewer 2 self-reported a different model than its pin).

## Deviations

"P" is `.dev/tasks/to-do/TASK-WF-designSpec-20261222-063104/TASK-WF-designSpec-20261222-063104.md`; "S" is the same folder's `source.md`; "OD" is its `artifacts/owner-decisions.md`; "IB" is `.dev/issues/1392/issue-body.md`; "SK" is `~/.claude/skills/sc-implement-protocol/SKILL.md`. The finding ids below are the ids of this review; the grade at the start of each headline is the grade.

### Deviation D-001: Blocking (Decision): OD-2 `no`, `split` and unanswered are folded together
- **Location:** P:21, :114, :156
- **Mapped tasklist item:** Tasks 8 to 11 and the Constraints section
- **Spec section:** n/a
- **Evidence:** P:21 makes `split` count as `no` for the launch-prompt tasks and says an unanswered or `no` answer means stop and report blocked; P:156 lets Tasks 1 to 7 and 11 land when OD-2 is `no`; the owner file (OD:8) says `no` means the issue stops and only `split` lands the reflect and wording parts.
- **Classification:** drift
- **Classification rationale:** a named decision of the owner file, what `no` does, is contradicted by the plan; the later tasks rest on it.
- **Default remediation:** State three behaviours in the owner file's words: `no` = the run is not started; `split` = Tasks 1 to 7 and 11 land and the launch-prompt tasks record `not done`; unanswered = `no` (OD:8 default `stop`). Delete the clause at P:21 that folds `split` into `no`; apply it to P:21, P:114, P:156 and S:136.

### Deviation D-002: Blocking (Missing): Task 11 has no regression gate
- **Location:** P:158-161
- **Mapped tasklist item:** Task 11
- **Spec section:** n/a
- **Evidence:** IB:119-127 lists the five-path pytest command, `make test`, `make lint`, `make sync-dev` then `make verify-sync`, and `git diff --check`; S:153 lists "the regression gate"; Task 11's acceptance criteria (P:158-161) name only `make sync-dev`, `make verify-sync`, the notes file and the changed-path list.
- **Classification:** drift
- **Classification rationale:** a required step of the issue is absent in substance from the plan's last task.
- **Default remediation:** Add to Task 11's acceptance criteria: the issue's regression pytest command passes, `make lint` passes, `git diff --check` passes, and `make test` passes or every failure also fails on a clean copy of `origin/integration` and is named; let the staged-path check allow `.dev/tasks/` (IB:127).

### Deviation D-003: Blocking (Decision): An owner-gated task that stops and reports blocked halts the executor
- **Location:** P:21, :64, :104, :114, :127, :156
- **Mapped tasklist item:** Tasks 4, 7, 8, 9 and 11
- **Spec section:** n/a
- **Evidence:** The executor ignores the `depends-on` field (SK:100), runs tasks in source order (SK:118), ends when every task has a `complete` line (SK:202) and gives a blocked task up to five attempts and then `E-HALT-QA` (refs/retry.md:11-14); with the default OD-1 `no` the run halts at Task 4 and Tasks 8 to 11 never run.
- **Classification:** drift
- **Classification rationale:** the plan's gating behaviour, a gated task is skipped and the run goes on, cannot happen under the executor that runs the plan.
- **Default remediation:** Write every owner-gated task's acceptance criteria as two satisfiable branches: the answer is yes, do X; the answer is not yes, change no repository file and record `not done: OD-n <answer>` in `./artifacts/owner-decisions.md`. Task 11 lists every `not done` line. No task says stop or report blocked. A `no` for OD-2 means the run is not started.

### Deviation D-004: Medium: Task 5 says "five existing tests" and "byte-unchanged"; the file has six
- **Location:** P:79, :85
- **Mapped tasklist item:** Task 5
- **Spec section:** n/a
- **Evidence:** `tests/cli/reflect/test_base_precedence.py:51-114` holds six tests (headers at 51, 57, 63, 74, 85, 96) and `test_merge_base_fallback` moves to the strict fake.
- **Classification:** drift
- **Classification rationale:** a count in an acceptance check is wrong and the moved test cannot stay byte-unchanged.
- **Default remediation:** Say "six existing tests; the five other than `test_merge_base_fallback` are byte-unchanged" in P:79, P:85 and S:121.

### Deviation D-005: Medium: Task 4's constant check fails at its own boundary
- **Location:** P:67
- **Mapped tasklist item:** Task 4
- **Spec section:** n/a
- **Evidence:** `tests/core/test_default_branch_agreement.py:6,22,23,29` still use `_DEFAULT_BASE_BRANCH` until Task 6 removes them.
- **Classification:** drift
- **Classification rationale:** the acceptance check cannot pass when Task 4 finishes.
- **Default remediation:** Reword P:67 to "except in tests/core/test_default_branch_agreement.py, which Task 6 rewrites".

### Deviation D-006: Medium: An OD-3 yes has no task that can carry it out
- **Location:** P:19-20, :92
- **Mapped tasklist item:** Constraints, Task 6
- **Spec section:** n/a
- **Evidence:** OD:9 asks to change `CLAUDE.md` lines 67, 73 and 158-159 and two hashes in `tests/core/test_project_claude_md_absolute_rules.py`; that file is outside the constraint list (P:19-20) and an edit of line 67 would break Task 6's check of that line (P:92); S:127 records the same limit.
- **Classification:** drift
- **Classification rationale:** an owner answer would have no executable route.
- **Default remediation:** Drop the OD-3 yes path: lines 67, 73 and 158-159 stay as they are; OD-3 stays in the owner file as an open decision for the pull-request notes and starts no task.

### Deviation D-007: Medium: The real-repository test commits with no git identity and no isolation from the host
- **Location:** P:79
- **Mapped tasklist item:** Task 5
- **Spec section:** n/a
- **Evidence:** P:79 asks for `git init -b trunk` and one commit; the house pattern is `-c user.name=t -c user.email=t@t` (`tests/hooks/test_launch_level_guard.py:2727`) and real-git tests isolate with `GIT_CONFIG_GLOBAL=/dev/null` and `GIT_CONFIG_NOSYSTEM=1` (`tests/vcs/conftest.py:50-51`).
- **Classification:** drift
- **Classification rationale:** on a host with no `user.name` the test fails for a reason outside the change.
- **Default remediation:** Pass `-c user.name=t -c user.email=t@t -c commit.gpgsign=false` to every git call and set the two config variables.

### Deviation D-008: Medium: Task 3 needs zero net bytes but does not say which words go
- **Location:** P:53, :56
- **Mapped tasklist item:** Task 3
- **Spec section:** n/a
- **Evidence:** `tests/core/test_project_claude_md_absolute_rules.py:90,97-102` caps `CLAUDE.md` at 18846 bytes; lines 128, 132 and 135 (`CLAUDE.md:128,132,135`) name `integration` and `master` several times and line 128 must gain the roles-file reference. The byte count itself was not measured by the validator.
- **Classification:** drift
- **Classification rationale:** the executor has to guess which words to delete.
- **Default remediation:** Name the words dropped (for example "(pull requests are opened against it)") and check `wc -c CLAUDE.md` prints 18846 or less.

### Deviation D-009: Note: "The new lines grant nothing" in Task 8
- **Location:** P:114
- **Mapped tasklist item:** Task 8
- **Spec section:** n/a
- **Evidence:** The new lines drop the literal `main` and `master` words (`launch-prompt.md:20,55`) while the hook floor still blocks them (`launch-level-pre-push.sh:19`).
- **Classification:** drift
- **Classification rationale:** wording only: no authorization is added.
- **Default remediation:** Say "add no authorization; the hook floor still blocks main and master".

### Deviation D-010: Note: Four inferred rows map to no task
- **Location:** artifacts/coverage-matrix.json
- **Mapped tasklist item:** coverage matrix
- **Spec section:** n/a
- **Evidence:** INF-001, INF-006, INF-015 and INF-040 have empty `tasks`; `coverage_pct` is 1.0 (parsed rows only) beside `coverage_pct_union` 0.9245.
- **Classification:** drift
- **Classification rationale:** the matrix reads as contradictory; the plan needs no change.
- **Default remediation:** State in the report that `coverage_pct` is the parsed-only figure.

### Deviation D-011: Note: The two forecasts differ in condition and Task 2's note has no comment to sit in on line 113
- **Location:** P:23, :44; S:144
- **Mapped tasklist item:** Tasks 2 and 11
- **Spec section:** n/a
- **Evidence:** P:23 says about 291 "with OD-1 and OD-2 answered yes"; S:144 says about 291 "by default"; `src/superclaude/commands/auggie-review.md:113` has no trailing comment (line 37 has one).
- **Classification:** drift
- **Classification rationale:** wording only.
- **Default remediation:** Quote one condition in P:23 and S:144; say Task 2 adds a trailing comment on line 113 and no new line.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 81` = 0.00

## Recommendations

### Recommendation R-001: Repair the three blocking findings on a copy of the plan
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-063104/TASK-WF-designSpec-20261222-063104.md (copy only)
- **Change:** apply the default remediation of D-001, D-002 and D-003 (owner-answer semantics, the regression gate in Task 11, two-branch acceptance criteria for every gated task).
- **Verifier:** the re-review marks D-001 to D-003 resolved and finds no new blocking finding.
- **Linked deviation(s):** D-001, D-002, D-003
- **Priority:** P0

### Recommendation R-002: Repair the Medium findings in the one Medium pass
- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-063104/TASK-WF-designSpec-20261222-063104.md (copy only) and its `source.md`
- **Change:** apply the default remediation of D-004 to D-008 (Task 5 count, Task 4 constant wording, drop the OD-3 yes path, git identity and isolation, Task 3 byte budget).
- **Verifier:** the final review finds none of D-004 to D-008 open and no new blocking finding.
- **Linked deviation(s):** D-004, D-005, D-006, D-007, D-008
- **Priority:** P1
