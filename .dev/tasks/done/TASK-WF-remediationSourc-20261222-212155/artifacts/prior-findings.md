```yaml
contract_version: 1.9.0
status: success
mode: pre
tier_reached: 2
confidence_calibrated: 0.72   # mean of the three Tier 2 reviewer calibrations 0.72, 0.67 and 0.78 (0.7233, rounded)
citations_total: 39
citations_revalidated: 39
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread   # stricter than the sampled policy that more than 20 citations would allow
coverage_degraded: parsed-sparse
```

# Reflection report: plan for issue 1636 (pre-execution review)

## In plain words

Background: This reviews the written plan that is meant to let a restricted worker run the two harmless Orca guide commands (`orca skills get` and `orca skills list`) through the launch-level guard, against the spec the plan was built from. Three independent reviewers checked it, a debate merged their cards, and the merged verdict is FAIL because of one missing step.
What each answer does: No answer needed from a person now; the plan workflow repairs the missing step itself. Three smaller points are left for the owner as follow-ups: whether `--environment` use against a remote Orca server stays read-only (F5), the stale allow-list text in the technical reference (F6), and whether to bump the guard version stamp.
Risks: If the plan is run as written, its new tests could pass without ever showing that they fail on the unedited hook, so they might not test the fix; the real shim path would also stay untested.

## Verdict and routing

- Mode: pre (UC-1); tier reached: 2 (heterogeneous ensemble of three reviewers plus adversarial merge).
- Merged verdict: **FAIL** (one Blocking finding). Convergence score 1.0 (26 of 26 debate points agreed), merge method `adversarial`.
- Tier decision: the parse-density guard fired (`coverage_degraded: parsed-sparse`, 15 inferred rows against 3 labeled ids), which forbids a Tier 1 stop; the Tier 1 card was also calibrated at 0.66 (below 0.85). Rule table: `artifacts/tier_decision.yaml`.
- Engine: `--t2-engine panel` (default) fell back to the legacy reviewer rotation because the model aliases are gateway ids (rule D4). Reviewers: analyzer on sonnet, qa on haiku, refactorer on opus. Degraded components: `t2-engine-panel-gateway`, `executor-class-unresolved`, calibrator class not disjoint from the reviewer classes (`calibrator_diversity: degraded`), `t2_vendor_diversity: single`, and an identity mismatch on reviewer 2 (it reported itself as another vendor's model).
- Finding counts: blocking 1, label_high 1, medium 1, note 4.

## Coverage matrix summary

Pass 1 (labeled ids): REQ-1636001, REQ-1636002 and REQ-1636003, all matched exactly through the plan's `Covers:` lines (`coverage_pct` 1.0). Union with the 15 inferred rows: 16 of 18 matched (`coverage_pct_union` 0.8889, `S_dev_density` 0.1111). Unmatched: INF-011 (the scope limit, which the plan states in its Constraints section) and INF-012 (the lint requirement, one bullet of Task 5, containment ratio 0.4). The matcher stores INF-014 and INF-007 quotes cut short, so those two rows matched on the first half of their sentences; that is how F1 and part of F2 slipped past the automated check. Full matrix: `artifacts/coverage-matrix.json`.

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | The fix is to add the two pairs `'skills get'` and `'skills list'` to the existing read-only arm | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:7 | Task 1 (containment 0.9) |
| INF-002 | The pairs `skills install`, `skills update`, `skills share` and `skills installed` keep their pair, are not on the list and stay ESCAPE. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:7 | Task 1 (0.909) |
| INF-003 | add the two pairs at line 625; change nothing else in this file and leave the version stamp at 6 | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:11 | Task 1 (0.667) |
| INF-004 | the same edit, so the two files stay byte-identical | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:12 | Task 2 (0.667) |
| INF-005 | add rows to the lists NONE_BASH (allowed) and ESCAPE_BASH (refused) | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:13 | Task 5 (0.714) |
| INF-006 | add one allowed group and one refused group for a bound worker next to the existing Orca rows | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:14 | Task 5 (0.636) |
| INF-007 | Allowed rows to add: `orca skills get orchestration`, `orca skills list`, `orca skills list --json` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:21 | Task 3 (1.0; the quote omits the shim-path clause, see F2) |
| INF-008 | Refused rows to add: `orca skills install x`, `orca skills update x`, `orca skills share x`, `orca skills installed foo` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:22 | Task 4 (1.0) |
| INF-009 | The existing test `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` in tests/hooks/test_launch_level_guard.py | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:23 | Task 2 (1.0) |
| INF-010 | The deny message text is unchanged (tests compare it byte for byte). | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:24 | Task 4 (0.714) |
| INF-011 | The change is limited to the files listed under Files. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:25 | none (covered by the plan's Constraints section) |
| INF-012 | No new lint or type errors introduced. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:26 | none (ratio 0.4; Task 5 holds a `ruff check` bullet) |
| INF-013 | Do not bump the version stamp `# launch-level-guard-version: 6` | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:30 | Task 1 (0.833) |
| INF-014 | Run the new tests through the real hook (the repo's `_run` helper), never through a helper that replaces the hook | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:31 | Task 3 (0.727; the stored quote stops before "and confirm the new allowed rows are refused before the edit and allowed after it", see F1) |
| INF-015 | Edit under src/superclaude and the plugin mirror only; never stage anything under `.claude/`. | .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:32 | Task 2 (0.778) |

## Findings (gap registry)

### Finding F1: no step proves the new allowed rows fail before the hook edit

- **Grade:** Blocking (Missing); label HIGH; raised by reviewers 1, 2 and 3.
- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md:59
- **Spec section:** source.md "Constraints from the diagnosis", second bullet (line 31).
- **Evidence:** "confirm the new allowed rows are refused before the edit and allowed after it." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:31); "Depends on: Task 1" (plan line 59); "passes, with every new case allowed at every level." (plan line 65). The matrix row INF-014 quotes the spec line only up to "never through a helper that replaces the hook" (.dev/reflect/pre-remediationSourc-20261222202847/artifacts/coverage-matrix.json:189-191).
- **Classification rationale:** a required deliverable (the before-edit confirmation) is absent: Task 1 has no dependency and every test task depends on it, so no task shows the new allowed rows failing against the unedited hook; the plan itself treats the Constraints section as binding (spec lines 30 and 32 appear in the plan). Debate points C-001, X-002, A-001, U-001, U-003.
- **Default remediation:** add a step before the hook edit that adds the new allowed rows to the test files, runs them against the unedited hook, saves the full output to a package artifact, and checks that exactly those cases fail with `LL-ESCAPE`; then reword Tasks 3 and 5 to re-run the same rows after the edit.

### Finding F2: the plan tests a stand-in path instead of the spec's real shim path

- **Grade:** Medium; label MEDIUM; raised by reviewers 1 (as Note), 2 (as Blocking (Decision)) and 3 (as Medium); the debate settled on Medium.
- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md:61
- **Spec section:** source.md "Acceptance", allowed rows (line 21).
- **Evidence:** "and the first two by the absolute shim path `/home/coder/.config/orca/linux-orca-cli-shim/orca`." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:21); "b=${w##*/}" (src/superclaude/hooks/scripts/launch-level-guard.sh:592); the tamper patterns at line 922 name only `.config/git` and `.config/superclaude`.
- **Classification rationale:** the hook behaves the same for both paths today, so no named decision changes, but the documented real path (docs/designs/issue-watcher-zero-setup-coder-handoff.md:24) is never tested and a later `.config` rule could block it unnoticed.
- **Default remediation:** use the spec's path in the three rows (Task 3 line 61, Task 5 line 91).

### Finding F3: the Task 4 test filter is broader than stated

- **Grade:** Note; label LOW; raised by reviewers 1 and 3.
- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md:80
- **Evidence:** "def test_tamper_escape_bash_oracle(tmp_path, command, level, msg_id):" (tests/hooks/test_launch_level_guard.py:3378); pytest lower-cases both sides when it matches `-k` (.venv/lib/python3.11/site-packages/_pytest/mark/__init__.py:224-225).
- **Classification rationale:** more rows run, none are missed; wording only.
- **Default remediation:** none required; optionally state that the filter selects every row of that test.

### Finding F4: the worker tests extend existing lists instead of adding new groups

- **Grade:** Note; label LOW; raised by reviewer 3.
- **Location:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md:91
- **Evidence:** "add one allowed group and one refused group for a bound worker next to the existing Orca rows" (.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:14).
- **Classification rationale:** same coverage, different layout.
- **Default remediation:** none.

### Finding F5: options after the two new pairs are allowed, including remote-server options

- **Grade:** Note; label LOW; raised by the debate (A-003).
- **Location:** src/superclaude/hooks/scripts/launch-level-guard.sh:619
- **Evidence:** "break" (src/superclaude/hooks/scripts/launch-level-guard.sh:619, the word loop stops at the second non-option word); "--to* | --run* | --environment* | --pairing-code*) LL_SBAD=1 ;;" (src/superclaude/hooks/scripts/launch-level-guard.sh:666, applies to send and ask only); "this was not exercised against a remote server." (.dev/troubleshoot/bug-launch-level-guard-blocks-orca-skills-20261222200225/REPORT.md:94).
- **Classification rationale:** a premise of the spec and the same exposure as the existing read-only pairs, not a plan defect.
- **Default remediation:** the owner confirms that `skills get` or `skills list` with `--environment` stays read-only against a remote Orca server.

### Finding F6: a technical reference list of allowed Orca commands will go stale

- **Grade:** Note; label LOW; raised by the debate (A-002).
- **Location:** docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1030
- **Evidence:** "the allow list is `status`, `help`, `--version`" (docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1030); "The change is limited to the files listed under Files." (.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/source.md:25).
- **Classification rationale:** a follow-up outside the plan's file scope; correcting the plan changes nothing.
- **Default remediation:** record it as an owner follow-up together with the version-stamp question.

## Recommendations

### Recommendation R-001: Add the before-edit confirmation step to the plan

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md
- **Change:** insert a first task that adds the Task 3 and Task 5 allowed rows, runs them against the unedited hook and saves the full output as a package artifact, then reword Tasks 3 and 5 to keep those rows and re-run them after the hook edit.
- **Verifier:** the repaired plan holds a task before the hook edit whose acceptance bullets name the expected `LL-ESCAPE` failures, and `/sc:reflect --mode pre` on the repaired plan no longer reports F1.
- **Linked deviation(s):** F1
- **Priority:** P0

### Recommendation R-002: Use the spec's shim path in the three absolute-path rows

- **File:** .dev/tasks/to-do/TASK-WF-remediationSourc-20261222-202535/TASK-WF-remediationSourc-20261222-202535.md
- **Change:** replace `/usr/local/bin/orca` by `/home/coder/.config/orca/linux-orca-cli-shim/orca` in the Task 3 rows (line 61) and the Task 5 row (line 91).
- **Verifier:** a search of the plan for the shim path finds all three rows.
- **Linked deviation(s):** F2
- **Priority:** P1

### Recommendation R-003: Record the owner follow-ups

- **File:** n/a (cross-cutting)
- **Change:** list F5 (remote-server option check), F6 (stale technical reference line) and the version-stamp question as owner follow-ups.
- **Verifier:** the pull request description or the troubleshoot report names the three items.
- **Linked deviation(s):** F5, F6
- **Priority:** P2

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 39` = 0.00

## Audit artifacts

- Tier 1 card and calibration: t1-card.md, t1-calibration.md (0.66).
- Reviewer cards and calibrations: reviewer-cards/ (0.72, 0.67, 0.78; `calibrator_diversity: degraded`).
- Adversarial run: adversarial/ (merged-verdict.yaml, merged-output.yaml, adversarial/adversarial/ holds the diff analysis, transcripts, invariant probe, scoring and merge log).
- Evidence validation: evidence-validation.md (39 citations re-read in full, 39 verified, 0 dropped; two Pass 2 table cells and the confidence derivation were corrected after the validator named them).
- Panel engine: not used (rule D4, gateway aliases); `t2_engine_requested: panel`, `t2_engine_effective: legacy`.
- Memory: the tracked `docs/memory/reflect/deviation-patterns-*.md` file was not written (a tracked repository file is out of this issue's scope); `memory_persist_skipped: tracked-file-out-of-scope`.
