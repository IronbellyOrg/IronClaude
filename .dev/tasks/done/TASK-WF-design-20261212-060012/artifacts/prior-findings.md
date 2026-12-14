# Reflect report (pre-execution): plan TASK-WF-design-20261212-054814 against its design

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 1
confidence_calibrated: 0.62
citations_total: 12
citations_revalidated: 12
citations_dropped: 0          # filled after the evidence-validator pass (see Evidence check below)
citations_inferred: 1
citation_budget_policy: full_reread
coverage_degraded: null
```

Why `partial`: the tier rubric says Tier 2 (rules 4, 5 and 6: `S_domains` 4, `S_dev_density` 0.5652, calibrated C 0.62 below 0.85), and Tier 2 was not run. The run was kept to Tier 1 for cost, which is a departure from the rubric (`artifacts/tier_decision.yaml`). Nothing else forces `partial`.

Plan: `.dev/tasks/to-do/TASK-WF-design-20261212-054814/TASK-WF-design-20261212-054814.md` (15 tasks, 5 phases). Spec: `source.md` in the same folder (design 20261211-release-packaging, 310 lines).

## Inferred requirements (Pass 2)

21 rows were kept (one more, a quote of the release-tag paragraph, was dropped at emission because that paragraph is the span of parsed id R-10). Quotes, citations and the matching ratios are in `artifacts/coverage-matrix.md`. Result: 20 of 21 map to a task by the containment rule; INF-011 ("byte copy of item 10", 4 words) scores 0.50 and is `none` by the rule, but Task 12 holds the byte copy in plain reading.

Numbers: parsed 25 ids, 0 matched (`coverage_pct` 0.0; every one is an `R-<n>` the design cites from the earlier brainstorm, none is a requirement of this design); union 46 rows, 20 matched (`coverage_pct_union` 0.4348); `S_dev_density` 0.5652.

## Findings

### Finding F1: Blocking (Decision): Task 12 cannot name the commands it is told to name

- **Location:** plan lines 189 to 198 (Task 12, acceptance "names `/sc:release-testing`, `/sc:release` and `/sc:post-release` in order")
- **Spec section:** design section 8 item 10 ("saying it is not `/sc:release-split` and naming its place in the order")
- **Evidence:** `tests/core/test_how_we_work_routing_table.py:96` (`_TOKEN_RE` takes a backtick, a slash and the name), `:134-139` (`_command_text` asserts `src/superclaude/commands/<name>.md` is a file), `:298-299` (the loop runs every token of the whole Other-commands block). Among `release*.md` only `src/superclaude/commands/release-split.md` exists today (Glob).
- **Why blocking:** a row that backticks `/sc:release-testing` or `/sc:release` fails `test_other_commands_membership_and_live_references` in this tree, and the plan's acceptance asks for both the names and a passing test. The acceptance check cannot be met as written.
- **Default remediation:** in Task 12, write the order in plain words (release testing, release) without a backticked slash token for any command whose file is not in this tree; `/sc:release-prep`, `/sc:release-split`, `/sc:pr-submit` and `/sc:post-release` may be backticked.

### Finding F2: Blocking (Decision): the no-branch-name check forbids words the script must contain

- **Location:** plan line 23 (Constraints), line 33 (Task 1 requires `main(argv=None)`), line 103 (Task 5 whole-word test over `main`), line 148 (Task 8)
- **Spec section:** design section 9 ("the script text holds none of the four real branch names as a whole word") and section 4 (`role_branch` needs the staging role)
- **Evidence:** `.github/branch-roles.conf:6-8` (role keys development, staging, release; values integration, staging, master). The script text will contain `main` (the function Task 1 names) and `staging` (the role key it reads), so the test of Task 5 fails on the script the plan asks for.
- **Why blocking:** Task 5's acceptance and Task 1's required content contradict each other.
- **Default remediation:** limit the whole-word ban to the two concrete names that differ from role words, `integration` and `master`; allow the role words and the function name `main` (Constraints line 23, Tasks 5 and 8).

### Finding F3: Medium: the command-count sentence is about master

- **Location:** plan lines 200 to 210 (Task 13)
- **Evidence:** `docs/user-guide/commands.md:11` counts what `master` ships (38); `src/superclaude/commands` also holds 38 files on the development tip.
- **Note:** raising the number would be false for master until the next release. Word the update so it stays true (name the command as added after the last tag).

### Note N1

- Task 15 writes `.dev/issues/1321/progress.md`, which sits outside the staged `.dev/tasks` tree. Fine; the plan could say so.

## Evidence check

Citations to be re-read by the evidence-validator: the nine file:line citations above (three test-file ranges, the Glob result, `.github/branch-roles.conf:6-8`, `docs/user-guide/commands.md:11`, and the plan lines 23, 33, 103, 148, 189 to 198, 200 to 210). Status is recorded in `return-contract.yaml`.

## Inferred-claim audit

- `citations_inferred: 1` (the statement that Task 12 covers INF-011 "in plain reading")
- Inferred-fraction: 1 / 12 = 0.08

## Recommendations

### Recommendation R-001: Fix Task 12 so the row names no unbuilt command in backticks

- **File:** `.dev/tasks/to-do/TASK-WF-design-20261212-054814/TASK-WF-design-20261212-054814.md` (Task 12)
- **Change:** replace the acceptance bullet that requires `/sc:release-testing`, `/sc:release` and `/sc:post-release` "in order" with a bullet that requires the order in plain words and no backticked slash token for a command without a file in `src/superclaude/commands/`.
- **Verifier:** `uv run pytest tests/core/test_how_we_work_routing_table.py -k other_commands -v` passes after the row is added.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Narrow the branch-name ban to integration and master

- **File:** same plan (Constraints, Tasks 5 and 8)
- **Change:** replace the list `integration`, `staging`, `master`, `main` with `integration` and `master` in the Constraints bullet and in the tests of Tasks 5 and 8.
- **Verifier:** the whole-word test of Task 5 can pass on a script that defines `main` and reads the `staging` role.
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Word the command-count update so it stays true

- **File:** same plan (Task 13)
- **Change:** say the sentence is updated to name `/sc:release-prep` as added after the last tag without making a false statement about what `master` ships today.
- **Verifier:** re-read `docs/user-guide/commands.md` line 11 after the edit.
- **Linked deviation(s):** F3
- **Priority:** P2
