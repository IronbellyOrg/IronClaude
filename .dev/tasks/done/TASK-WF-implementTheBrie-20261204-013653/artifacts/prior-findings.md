# Reflect report (UC-1, pre-execution, second review): pragmatic open asks plan

```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.84
citations_total: 65
citations_revalidated: 63
citations_dropped: 2
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

Plan: `.dev/tasks/to-do/TASK-WF-implementTheBrie-20261204-011124/TASK-WF-implementTheBrie-20261204-011124.md` (the regenerated plan that replaced TASK-WF-implementTheBrie-20261204-002743 after the first review found 6 blocking defects). Full merged card (11 rows): `adversarial/merged-output.md`.

Why status is partial: the evidence validator dropped 2 citations (on a Medium row and an advisory gap; the claims stand on other citations). Degraded: two reviewers (the session's own model class is excluded), Wave 1B and 1C inline, codegraph stale, memory persistence skipped.

Final finding counts: `{blocking: 3, label_high: 3, medium: 3, note: 5}`. Finding ids for the repair step: F1, F2, F3 are the blocking findings below.

## Blocking findings

- F1, Blocking (Decision), plan:153 (Task 7 last criterion): "nothing under `.claude/` is staged or tracked" is false on a correct run, because `.claude/settings.json` and `.claude/cache/sc-recommend-lookup.yaml` are tracked. Fix: "`git diff --name-only HEAD -- .claude` prints nothing and no new `.claude/` path is staged". Evidence: plan:153; .gitignore:127-128, 131-132; CLAUDE.md:18.
- F2, Blocking (Decision), plan:68, plan:116, plan:123 (Task 2 criterion and Task 5 test): the block-last repair is partial; plain text after the block, or the block between the "**2." heading and its answer line in the Multi-point example, passes every planned check. Fix: in each example assert that everything after the block heading belongs to the block (Simple, Normal and Multi-point end with the block reading None.; in Wrap-up only the numbered item and its Yes: and No: lines follow); cut the examples at the four explicit template names and end the last one at the end of its blockquote or at "\n## " (the Multi-point example is followed by "## Work discipline", pragmatic.md:119); run the Yes: and No: check on the text after the block heading; say in Task 2 that the Wrap-up numbered item is plain text. Evidence: source.md:48; plan:68, 116, 123; pragmatic.md:113-117, 119; test_sweep_command.py:68-85.
- F3, Blocking (Decision), plan:101, plan:128, plan:132-133 (Task 4 criterion, Task 6): Task 4's test criterion holds only "after Task 6" while Task 6 depends on Task 4, and /sc:implement reviews each task's criteria before advancing, so Task 4 cannot pass its own review. Fix: move the two pin updates of `tests/commands/test_sweep_command.py` into Task 4 (Task 4's heading and Edit list name that file; Task 6 loses the two swaps, its "change nothing else" sentence and its dependency on the swaps, and only adds the new pin; its docstring at test_sweep_command.py:10 may be updated). Evidence: plan:93, 101, 128, 132-133; test_sweep_command.py:204-210, 250-255; sc-implement-protocol/SKILL.md:115, 137, 146-147, 156.

## Medium findings (not repaired by the surgical route)

- Row 4: Task 5 does not pin "write the entry when you first ask it" nor the handed-off half of the removal rule (plan:113; source.md:56). Judge decision Medium after a split debate (unresolved_conflicts 2).
- Row 5: the block must repeat context while pragmatic.md:31 and :40 say each fact exactly once; the Wrap-up example repeats "all six checks pass" in three places (plan:38, 64, 65).
- Row 6: the last Constraints bullet (plan:26) omits the brief's pull-request handling (source.md:30, 36, 37).

## Notes (rows 7 to 11) and advisory gaps

See the merged card: Task 6 "change nothing else" and the stale module docstring; two missing matrix rows; sweep.md and WORKER-CONTRACT.md wording; the Wrap-up numbered item; skill and style version skew. Advisory gaps: two sessions in one checkout share one `.dev/open-asks.md`; no fallback outside a git repository.

## Dropped citations (evidence gate)

- Row 5: `plan:37` does not support the "stand alone" claim (it is at plan:38; "is not repeated here" is at plan:65); the row stands on the other citations.
- Gap G2: `install_user_setup.py:205-215` is `install_output_styles`, unrelated to a non-git fallback; the claim stands on plan:40-41.

## Recommendations

### Recommendation R-001: Fix the Task 7 final check
- **File:** plan Task 7 (plan:153)
- **Change:** replace the `.claude/` clause by "`git diff --name-only HEAD -- .claude` prints nothing and no new `.claude/` path is staged".
- **Verifier:** the criterion can pass on a correct run (settings.json is tracked and unchanged).
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Make the block-last test fail on every wrong layout
- **File:** plan Tasks 2 and 5 (plan:68, 116, 123)
- **Change:** as in F2.
- **Verifier:** the test fails when a closing sentence follows the block, when the block sits between the "**2." heading and its answer, and when the block moves above "**My recommendation:**".
- **Linked deviation(s):** F2
- **Priority:** P0

### Recommendation R-003: Make Task 4 passable at its own review
- **File:** plan Tasks 4 and 6
- **Change:** as in F3.
- **Verifier:** after Task 4 alone, `uv run pytest tests/commands/test_sweep_command.py -q` passes.
- **Linked deviation(s):** F3
- **Priority:** P0

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Every reply ends with the open questions block, | source.md:18 | Task 1 (containment) |
| INF-002 | The block does not count toward the response-length limits, the same as the table. | source.md:18 | Task 1 (containment) |
| INF-003 | what the thing is in plain words (never an issue or pull request number alone: the plain name first, the number after it) | source.md:19 | Task 1 (containment) |
| INF-004 | one line per possible answer saying what that answer does | source.md:19 | Task 1 (containment) |
| INF-005 | Never point elsewhere: | source.md:20 | Task 1 (containment) |
| INF-006 | keep the list in `.dev/open-asks.md` at the repository root | source.md:21 | Task 1 (containment) |
| INF-007 | Remove an entry only when the user answers it or says it has been handed to someone else | source.md:21 | Task 1 (containment) |
| INF-008 | Decide and state in the style whether the file is committed | source.md:21 | Task 1 (containment) |
| INF-009 | list only questions about work this session started or was assigned | source.md:22 | Task 1 (containment) |
| INF-010 | not with a question tool | source.md:23 | Task 1 (containment) |
| INF-011 | the block re-lists already-asked ones, each as its own numbered item, never as a table | source.md:24 | Task 1 (containment) |
| INF-012 | Make the open questions block allowed (required) in that reply too | source.md:25 | Task 7 (containment) |
| INF-013 | A subagent or worker never keeps `.dev/open-asks.md`; it returns its questions to its parent. | source.md:26 | Task 1 (containment) |
| INF-014 | Update the response templates and their examples so they show the block | source.md:27 | Task 2 (containment) |
| INF-015 | Also update every test, sync copy or doc that pins the style's text | source.md:15 | none (containment) |
| INF-016 | never edit the installed copy | source.md:15 | Task 7 (containment) |
| INF-017 | plain English, no em or en dashes, short rules | source.md:35 | Task 1 (containment) |
| INF-018 | Run the tests that pin the style and `make verify-sync`. | source.md:34 | none (containment) |
| INF-019 | Commit, push the feature branch, then `/sc:pr-submit --monitor 3` into `integration`. | source.md:36 | none (containment) |
| INF-020 | write `.dev/issues/pragmatic-open-asks/result.md` in the worktree | source.md:37 | Task 1 (containment) |
| INF-021 | Branch `clayphi/pragmatic-open-asks` from `origin/integration`. | source.md:34 | none (containment) |
| INF-022 | Mirror the same one sentence in src/superclaude/skills/sc-sweep-protocol/SKILL.md "Final reply" | source.md:1 | Task 2 (containment) |
| INF-023 | Add a CHANGELOG.md [Unreleased] entry. | source.md:1 | Task 7 (containment) |
| INF-024 | keep the counts it pins | source.md:1 | Task 6 (containment) |
| INF-025 | add tests/commands/test_pragmatic_open_asks.py | source.md:1 | Task 5 (containment) |
| INF-026 | Do not commit, push or open the PR in the plan | source.md:1 | none (containment) |
| INF-027 | Check tracked paths only (git diff --name-only HEAD must list only the six implementation paths) and allow untracked paths only under .dev/. | source.md:46 | Task 7 (containment) |
| INF-028 | the entry must say the installed style is refreshed by `superclaude update` or `superclaude install --force` | source.md:47 | Task 7 (containment) |
| INF-029 | The criteria and the test must pin the block after the last body line of every example. | source.md:48 | Task 2 (containment) |
| INF-030 | must be reworded to include the block | source.md:49 | Task 5 (containment) |
| INF-031 | it must be updated together with line 618 | source.md:50 | none (containment) |
| INF-032 | the new section must say that where another rule says something ends or closes the reply, the block still follows it | source.md:51 | Task 1 (containment) |
| INF-033 | The block heading must not contain the phrase "waiting on you" | source.md:54 | Task 5 (containment) |
| INF-034 | The skill sentence must carry the same carve-out as the style sentence | source.md:55 | Task 5 (containment) |
| INF-035 | The new test must pin the removal rule, the create-and-write-when-first-asked rule and the parts of each question | source.md:56 | Task 5 (containment) |
| INF-036 | The plan must name an owner for .dev/issues/pragmatic-open-asks/result.md and for the message to the coordinator | source.md:57 | none (containment) |
| INF-037 | The final verification must not ask for a comparison with a "clean origin/integration checkout" without a safe method | source.md:58 | none (containment) |
| INF-038 | The new section's first bullet and the templates introduction must be scoped to the top-level session | source.md:59 | Task 5 (containment) |
| INF-039 | A missing .dev/open-asks.md must be said to mean that no question is open. | source.md:60 | Task 1 (containment) |
| INF-040 | the phrase "Except for the sweep chat-summary exception above," must occur exactly 6 times | source.md:61 | Task 2 (containment) |

No inferred row was dropped. Union coverage 32 of 40 = 0.8000; the 8 unmatched rows were read by meaning (INF-015, 018, 031, 037 are covered by Tasks 4 to 7; INF-019, 021, 026 are deliberately outside the plan; INF-036 is carried by the last Constraints bullet).

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 65` = 0.00
