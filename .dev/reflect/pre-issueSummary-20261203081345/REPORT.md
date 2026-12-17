```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.85
citations_total: 36
citations_revalidated: 36
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
review_verdict: FAIL
```

# Reflect report (pre): plan for issue 782, coordinator skill layout

Plan: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md`
Spec: `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/source.md`

**Verdict: FAIL.** Three blocking findings (M1, M2, M3). Five Medium and six Note findings are recorded and do not block.

Tier 2 ran because the spec has no labeled requirement IDs (parsed 0, inferred 10), so the parse-density guard forbids a Tier 1 stop. Two reviewers (opus and haiku classes, the executor's sonnet class excluded) wrote cards; each card was blind-calibrated (C = 0.84 and 0.85, T1 card 0.73); the debate merged them (convergence 0.90, base variant 1); the evidence validator re-read all 36 cited ranges and dropped none (zero-drop is flagged as an audit marker, `zero-drop-flag: true`, because the validator was asked to push hard and still found no unfounded citation).

## Coverage (inferred requirements, Pass 2)

| Row | Quote (spec line) | Task | Result |
|---|---|---|---|
| INF-001 | skill with file table and wave table (source.md:11) | 2, 3 | covered |
| INF-002 | command-level Activation section (source.md:11) | 4 | covered |
| INF-003 | stub-first output files (source.md:11) | 1 | covered |
| INF-004 | file table both directions, every wave ref exists (source.md:11) | 5 | covered |
| INF-005 | template named by a wave, every writing step names a template (source.md:11) | 5, 3 | NOT enforced (see M3) |
| INF-006 | `/sc:coordinator` must join the never-as-worker list (source.md:20) | 7 | covered, wrong acceptance (M2) |
| INF-007 | HOW-WE-WORK row, then copy (source.md:21) | 8 | covered, wrong edit (M1) |
| INF-008 | new skill in the dual-surface test (source.md:22) | 9 | covered |
| INF-009 | Activation in the command file (source.md:11) | 4, 6 | covered |
| INF-010 | closeout test patterns (source.md:19) | 5, 6 | covered |

`coverage_pct` (parsed) = null. `coverage_pct_union` = 1.0000 by task mapping, but INF-005 is mapped without enforcement, so the effective coverage is 9 of 10.

## Blocking findings

### M1. Blocking (Decision): Task 8 gives the wrong set entry
- **Location:** plan:111; `tests/core/test_how_we_work_routing_table.py:27-37`, `:287-288`; `tests/recommend/test_routing_refresh.py:37`
- **Evidence:** Task 8 says to add `coordinator` to both test sets. `_OTHER_COMMANDS` holds `sc:`-prefixed names and is compared with `==` to the table members, so the bare word fails Task 8's own acceptance run.
- **Fix:** write `sc:coordinator` for `_OTHER_COMMANDS` and `coordinator` for `_POST_REFRESH_ADDITIONS`.

### M2. Blocking (Decision): Task 7 names the wrong test
- **Location:** plan:105; `tests/skills/test_worker_contract.py:1190-1196`, `:1362-1363`, `:1922-1931`
- **Evidence:** removing the command from the real contract fails `test_never_as_worker_list_names_every_listed_command`; the removal test passes when the checker raises, so it cannot "fail" as the plan says.
- **Fix:** say that the membership test fails and the removal test passes by catching the rejection.

### M3. Blocking (Missing): "every writing step names a template" is enforced by no test
- **Location:** source.md:11; plan:41, :56, :79
- **Evidence:** Task 5 checks that named templates exist and that every template file is named; nothing makes a writing wave name a template, so a writing wave can say `none` and pass. The rule is in the issue's Done-when (carried from merged #806).
- **Fix:** name waves 5, 8 and 9 as the writing waves in Tasks 3 and 5, assert each names its template and the rest name `none`, and add a negative case that swaps a required template for `none`.

## Medium findings (warnings; follow-up candidates)

- **M4.** Wave 7's command source (SPEC.md:157) includes `gh pr merge --match-head-commit`, against plan:46. Fix: name only the FR-26 verbs `merge-gate` and `merge`, marked not built, in the ref and the SKILL.md Commands cell.
- **M5.** The write-verb audit (`tests/skills/test_worker_contract.py:2698-2709`, `:2763-2770`, `:4192-4201`) scans every skill, command and agent text for `gh pr`, `gh api` and `git add|commit|push|merge` lines, including prohibiting prose; no task tells the implementer to avoid them. Neither reviewer caught it; the invariant probe did. Fix: add one rule to Tasks 2 to 4, or add `never-worker` rows to `WRITE_VERB_CLASSIFICATION` in Task 7.
- **M6.** The developer guide keeps its own never-as-worker list (docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:982) that goes stale; the Constraint bars the edit. Fix: add that line to Task 7 and widen the Constraint.
- **M7.** Decision D08 item 9 puts the glossary line in HOW-WE-WORK.md as well as the command (DECISIONS.md:363); the plan keeps it only in the command. Fix: add it to Task 8's row, or name the later item that owns it.
- **M8.** The Constraint at plan:19 contradicts Task 8's plugin copy, which `tests/commands/test_routing_plugin_parity.py:38` enforces. Fix: name the plugin copy (and the M6 guide line) as exceptions.

## Notes

M9 stub-first rule omits "a re-run finishes without a second file" (the runtime kill test stays out of scope; name S15a as owner). M10 garbled clause at plan:52. M11 no user-guide row (convention only). M12 Task 9 should depend on Task 4 too. M13 Task 5's "copy closeout helpers" needs adapting (end heading `## Waves`, no file count, anchored `E-` regex). M14 several acceptance rules have no named test. Two candidate findings were dropped after debate (the vague issue-number fallback in Task 2, and provisional wave names).

## Process notes (not findings)

- Reviewer 2 reports itself as a non-Anthropic model although the harness pinned the haiku alias: `identity_mismatch_suspected: true`. No merged grade rests on its identity.
- The invariant probe rated two items HIGH and unaddressed (INV-001 became M5; INV-009 is carried in the contract). No third round runs at depth standard, so `unaddressed_invariants` lists both and the debate contract status is `partial`.
- Shortcuts taken: coverage matching was judged by reading (not by script); linked files named in the tasklist body were not hashed; memory files and `runs.jsonl` were not written (fail-open; writing the tracked `docs/memory/reflect` file would add an unrelated change to this branch).

## Inferred-claim audit

`citations_inferred: 0`. Inferred-fraction 0/36 = 0.00.

## Recommendations

### R-1 (P0): fix the three blocking findings in the plan
- **File:** `.dev/tasks/to-do/TASK-WF-issueSummary-20261203-080938/TASK-WF-issueSummary-20261203-080938.md` (Tasks 3, 5, 7, 8)
- **Change:** apply the M1, M2 and M3 fixes above, and the five Medium fixes in the same pass (they touch the same lines).
- **Verifier:** re-run `/sc:reflect --mode pre` on the revised package; verdict PASS.
- **Linked findings:** M1, M2, M3 (and M4 to M8)
