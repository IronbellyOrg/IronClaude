```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 65
citations_revalidated: 65
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: sampled
coverage_degraded: parsed-sparse
```

> **Citation budget: sampled mode**
> - `citations_revalidated: 65`: all 33 reviewer-card citations and all 32 inferred-requirement rows were checked (the card citations by `review verify-citations` and the merged set by an independent re-read; the inferred quotes mechanically against `source.md`).
> - `citations_dropped: 1`: the card citation `src/superclaude/cli/review/findings.py:319-323` (reviewer 1, finding F3). Lines 315-323 are the end of the findings-v1 parser, not the citation checker; the checker loop is at 208-214, which the merged finding M3 cites instead.
> - `citations_dropped_extrapolated: 1`
> The extrapolated value is telemetry, not a verdict. The sample-count is what the validator actually examined.

## In plain words

Background: this checks the plan for issue 1041 (let the review engine accept the `decide` finding kind, and add an opt-in strict mode to the shared citation checker) against its design. Two reviewers on different models read both, a third model scored their cards, and the findings were merged and re-read against the files.
What each answer does: no answer is asked of you here. The workflow's repair step uses the findings: six blocking defects (listed below) are repaired in the plan before `/sc:implement` runs.
Risks: the plan, as written, would give a weaker manifest-stage check than the design, could capture its baseline numbers from a failing base, expects a test result that the code cannot give, lacks a final test run, would pass the allowed-files check on nothing staged, and omits two required statements from the pull request body. One of the two reviewers reported itself as a non-Claude model, so the independence of the panel is not verified.

## Summary

The plan covers all six requirements (REQ-1041001 to REQ-1041006) and the 13 recorded shadow manifests named in the design are the ones the plan lists. Six defects block it; two are Medium; three are Notes. Both reviewers found the same three main defects (M1, M2, M3), which the debate merged. Convergence of the adversarial merge was 0.76 against a threshold of 0.80, blocked by two unaddressed HIGH invariants (INV-005, INV-016), which the repairs of M5 and M2 must close. Coverage: parsed 6 of 6 (1.0), union 0.8684 (parsed-sparse: 32 inferred rows against 6 parsed).

## Inferred requirements (Pass 2)

| INF id | Verbatim quote | Citation (file:line) | Match result |
|---|---|---|---|
| INF-001 | One raise of `CitationCheckError(ValueError)` after every row is computed; the exception carries all failures in citation order | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:22 | matched (ratio 0.818) |
| INF-002 | Every non-`None` flag: `missing-file` (reasons `not-in-snapshot`, `outside-root`, `not-readable`), `out-of-range`, `quote-not-found`; plus a malformed citation member and an invalid citation list (new strict-only flag `malformed-citation`) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:23 | matched (ratio 0.864) |
| INF-003 | Keyword-only `hard_fail: bool = False` on `check_finding_citations` only; `check_citation_file` is unchanged | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:24 | matched (ratio 0.857) |
| INF-004 | Without the keyword (or with `False`) the function body path is unchanged: same rows, same cache effects, no new raise; `verify_cmd.py` is not edited and has no `--strict` option | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:25 | matched (ratio 0.778) |
| INF-005 | Append `"decide"` as the 4th tuple entry; build the refusal text from the tuple; no `PRIMARY_ROLES` key, no `cluster.py` edit | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:26 | matched (ratio 0.769) |
| INF-006 | Reconciled list in section 8; written into the plan and the PR body before the first edit | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:27 | matched (ratio 0.7) |
| INF-007 | One private helper `_citation_list_error` in `findings.py`; `check_anchor_or_citations` calls it and returns the same strings as today; the strict branch calls the same helper | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:28 | matched (ratio 0.692) |
| INF-008 | One pull request, three commits (guards, lens, strict); the issue's two pull requests map 1:1 to commits 2 and 3 | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:29 | unmapped (ratio 0.455) |
| INF-009 | ACCEPTED RISK, stated in the plan, the PR body and `Refs` instead of `Fixes` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:30 | matched (ratio 0.889) |
| INF-010 | Exact result after the change: `lens must be spec, reflect-pre, reflect-post or decide`. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:37 | matched (ratio 0.8) |
| INF-011 | Return type unchanged: a list of `(number from 1, citation, flag, reason)` rows. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:49 | matched (ratio 0.889) |
| INF-012 | first line `<k> citation(s) failed the strict check`, then one line per row `citation <n>: <flag> (<reason>)` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:51 | matched (ratio 1.0) |
| INF-013 | The strict branch must test `finding.get("citations") is None` (not truthiness) before any other step. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:68 | matched (ratio 0.818) |
| INF-014 | A strict retry after a fix needs a new dict; reusing the old one reproduces the stale flag | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:72 | matched (ratio 0.667) |
| INF-015 | `root` must be an absolute resolved path. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:73 | matched (ratio 1.0) |
| INF-016 | `review verify-citations` output on every existing fixture: `precheck.json` bytes, the stdout `written` line, cards, exactly one output file. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:100 | matched (ratio 0.933) |
| INF-017 | The strict tests reach the class as `fnd.CitationCheckError` through the module object inside the test body, never by a module-level `from ... import` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:107 | matched (ratio 0.8) |
| INF-018 | line lens `decide`, block lens `decide` with a line without lens, null line lens under a decide block, and `parse_block(..., lens="decide")` state `complete` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:111 | matched (ratio 0.9) |
| INF-019 | `v2.LENSES == ("spec","reflect-pre","reflect-post","decide")`; `post`, `Decide` and a wrong-type lens give exactly the D-5 text, each set on only one of line and block | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:112 | matched (ratio 0.875) |
| INF-020 | real `decide` blocks parsed first, then clustered (resolved first; unresolved first with resolved second; anchor-only; inherited block lens equals explicit lens) | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:115 | matched (ratio 0.6) |
| INF-021 | `mf.STATES` equals the nine names written out literally | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:124 | matched (ratio 0.875) |
| INF-022 | the 13 listed directory names under `.dev/reflect/`, each file exists, `mf.validate(m) == []`, `set(m["stages"]) == set(mf.STATES)`; `pytest.skip` only when `.dev/reflect` itself is absent; a missing listed file fails | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:126 | matched (ratio 1.0) |
| INF-023 | Never staged: anything under `.dev/issues/` (the launch prompt and the story's step 9 forbid it), anything under `.claude/`, any new fixture file without an explicit scope expansion. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:140 | unmapped (ratio 0.263) |
| INF-024 | A red gate is first treated as an environment fault: `make sync-dev`, `uv sync --extra dev`, `chmod 755` on scripts that git records as 755, then one new full run. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:146 | matched (ratio 0.947) |
| INF-025 | Capture constants** of T9 and G2 only after a green base, as literals; the capture commit is named in a test comment. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:147 | unmapped (ratio 0.5) |
| INF-026 | re-run G1, G2 and T9 on the rebased tip. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:149 | unmapped (ratio 0.429) |
| INF-027 | raises for not-in-snapshot, outside-root (fixture `src/link.txt`), not-readable (listed but absent file), out-of-range, empty file (`file has 0 lines`), last line plus one, quote-not-found, a malformed member | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:116 | matched (ratio 1.0) |
| INF-028 | `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5`, nine citations each give exactly one row 0; eight valid pass; absent and `None` return `[]` | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:117 | matched (ratio 1.0) |
| INF-029 | three bad plus one good: numbers `[1,2,3]` in order; cache equals the cache after a default call | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:118 | matched (ratio 1.0) |
| INF-030 | strict raise on an absent file; after writing it a new dict passes; the old dict still raises | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:122 | matched (ratio 0.833) |
| INF-031 | exactly the 15 keys of `manifest.py:121-146`, schema `review-panel-manifest/1`, state `frozen`, the 7 `FROZEN_FIELDS`, all literal | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:125 | matched (ratio 1.0) |
| INF-032 | `verify_cmd.py` drops out; the new-module slot is forbidden. | .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/source.md:140 | unmapped (ratio 0.5) |

Postscript: no inferred row was dropped. One candidate row (the PR body line `Refs ...` at `source.md:151`) overlapped a parsed span and was not emitted.

## Deviations

### Deviation D-1: Task 2 checks the stages of a recorded manifest as a subset, the design says equality (M1)

- **Location:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/TASK-WF-designSpec-20261222-044656.md:59
- **Mapped tasklist item:** Task 2
- **Spec section:** section 7, G3 (source.md:126)
- **Evidence:** plan: "must be a subset of `mf.STATES`"; source.md:126: `set(m["stages"]) == set(mf.STATES)` (both re-read).
- **Classification:** drift
- **Classification rationale:** the plan weakens a stated acceptance check; today 13 of 13 manifests pass equality, so the risk is future (a published manifest that lost a stage).
- **Default remediation:** state in Task 2 that `set(m["stages"]) == set(mf.STATES)` for each of the 13 manifests.
- **Grade:** Blocking (Decision)

### Deviation D-2: Task 1 can capture the baseline constants from a red base (M2)

- **Location:** plan:33, 37, 40
- **Mapped tasklist item:** Task 1
- **Spec section:** section 9 steps 1 and 2 (source.md:146-147)
- **Evidence:** plan:33 lets a remaining failure pass once shown identical on a clean copy; plan:37 captures with no green condition; source.md:146: "no constant is captured while the base is red"; source.md:147: "only after a green base".
- **Classification:** drift (label: contradiction)
- **Classification rationale:** the environment rule of the brief (show a remaining failure identical on a clean copy and name it) and the design rule must both hold; the plan keeps only the first. Invariant INV-016 (HIGH) is unaddressed until the wording is chosen.
- **Default remediation:** constants are captured only when the two test files that build them (`tests/review/test_review_verify_citations.py`, `tests/review/test_review_manifest.py`) pass on the base; an unrelated remaining failure is shown identical on a clean copy of `origin/integration` and named; a failure inside those two files stops the task and reports blocked.
- **Grade:** Blocking (Decision)

### Deviation D-3: Task 8 expects nine valid citations to return `[]` in a default call (M3)

- **Location:** plan:153
- **Mapped tasklist item:** Task 8
- **Spec section:** section 5 behaviour table (source.md:62) and test table (source.md:117)
- **Evidence:** `src/superclaude/cli/review/findings.py:208-214` appends one row per well-formed citation with no cap; source.md:62 says the default call "iterates what is there, as today"; source.md:117 repeats the wrong expectation (the plan copies a design error).
- **Classification:** drift (inherited spec error)
- **Classification rationale:** a test written as stated fails on the unchanged code, so the acceptance check cannot pass.
- **Default remediation:** in Task 8, say that a default call with nine valid citations returns nine rows (no error), and note the same fix is needed at source.md:117.
- **Grade:** Blocking (Decision)

### Deviation D-4: no final full test run or focused run in the hand-off (M4)

- **Location:** plan:190-194
- **Mapped tasklist item:** Task 10
- **Spec section:** section 9 step 5 (source.md:150), REQ-1041005 (source.md:194)
- **Evidence:** `make test` appears in the plan only at plan:33 and plan:40; Task 10 acceptance (plan:194) says tests pass but quotes only `make verify-sync` and `make lint`.
- **Classification:** drift
- **Classification rationale:** the design requires each final result quoted from a run that happened, including the full `make test` and `uv run pytest tests/review tests/cli/reflect -q`.
- **Default remediation:** add the two runs to Task 10 (or a task before it), save only their summary and failure lines under `./artifacts/`, and quote them in the PR body (INV-018).
- **Grade:** Blocking (Missing)

### Deviation D-5: the allowed-files check lists unstaged changes only (M5)

- **Location:** plan:190
- **Mapped tasklist item:** Task 10
- **Spec section:** section 8 and section 9 step 3 (source.md:142, 148)
- **Evidence:** plan:190 uses `git diff --name-only`; source.md:142 uses `git diff --cached --name-only` on the staged set before each commit.
- **Classification:** drift (label: contradiction)
- **Classification rationale:** the unstaged list can pass with nothing staged and can miss a staged forbidden file (INV-005, HIGH, unaddressed).
- **Default remediation:** use `git diff --cached --name-only`, require the set to be non-empty, and compare it with the reconciled list; keep `git status --porcelain` for untracked files.
- **Grade:** Blocking (Decision)

### Deviation D-6: PR body omits the story's decided block and the 150-line departure (M6)

- **Location:** plan:190-195
- **Mapped tasklist item:** Task 10
- **Spec section:** section 9 step 6 (source.md:151)
- **Evidence:** source.md:151 requires both; a grep of the plan finds neither "Decided for this work" nor "150".
- **Classification:** drift
- **Default remediation:** add both statements to the Task 10 body list and its acceptance.
- **Grade:** Blocking (Missing)

### Deviation D-7: Task 8 acceptance names two characterization tests, Task 8 adds one (M7)

- **Location:** plan:164 (also plan:158, 147, 170)
- **Mapped tasklist item:** Task 8
- **Evidence:** plan:164 "the two characterization tests passing there"; only T11 is labelled characterization at plan:158; Tasks 8 and 9 both depend only on Task 7.
- **Classification:** drift
- **Default remediation:** name the second test in Task 8's check or say "the characterization test T11".
- **Grade:** Medium

### Deviation D-8: the default-output pin moved out of the first commit (M8)

- **Location:** plan:22, 174
- **Mapped tasklist item:** Task 9
- **Spec section:** section 9 step 3 (source.md:148)
- **Evidence:** the design puts T9 in commit 1; the plan puts it in group C; the plan discloses the move. A shared test file does not force a shared commit. Restoring it to commit 1 needs a task reorder or partial staging (INV-017).
- **Classification:** drift (disclosed)
- **Default remediation:** keep the disclosure in the PR body and, in the hand-off, offer the owner the choice; no plan change needed unless the owner rejects the move.
- **Grade:** Medium

### Deviation D-9: the post-rebase re-run is not restated (M9)

- **Location:** plan:26 against source.md:149
- **Classification:** drift
- **Default remediation:** one sentence in the Constraints: re-run G1, G2 and T9 on the rebased tip.
- **Grade:** Note

### Deviation D-10: reconciled file list timing (M10)

- **Location:** plan:19, 190 against source.md:27
- **Classification:** drift (timing only)
- **Default remediation:** none needed; the list is in the plan (source files and tests, plan:19) and in Task 10's body.
- **Grade:** Note

### Deviation D-11: Task 9 names only Task 7 as a dependency (M11)

- **Location:** plan:170 (constants used at plan:174, 178)
- **Classification:** drift
- **Default remediation:** add `Task 1` to Task 9's `Depends on:` line.
- **Grade:** Note

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 65` = 0.00

## Recommendations

### Recommendation R-1: Require equality of stages in Task 2

- **File:** .dev/tasks/to-do/TASK-WF-designSpec-20261222-044656/TASK-WF-designSpec-20261222-044656.md
- **Change:** Replace "must be a subset of `mf.STATES`" in Task 2 with equality for each of the 13 manifests.
- **Verifier:** re-read plan line 59; `rg 'subset' <plan>` shows no stage-subset wording.
- **Linked deviation(s):** D-1
- **Priority:** P0

### Recommendation R-2: Gate the constants on a green base

- **File:** the plan, Task 1
- **Change:** capture constants only when the two test files that build them pass; show unrelated remaining failures identical on a clean copy and name them.
- **Verifier:** Task 1 acceptance names the condition; plan lines 33, 37 and 40 agree with source.md:146-147.
- **Linked deviation(s):** D-2
- **Priority:** P0

### Recommendation R-3: Correct the nine-citation expectation

- **File:** the plan, Task 8 (and the design copy `source.md`, which stays an unedited snapshot; note the error in the PR body)
- **Change:** nine valid citations in a default call return nine rows.
- **Verifier:** `uv run pytest tests/review/test_review_verify_citations.py -q` passes on the untouched source for that test.
- **Linked deviation(s):** D-3
- **Priority:** P0

### Recommendation R-4: Add the final test runs to the hand-off

- **File:** the plan, Task 10
- **Change:** run and record `make test` and `uv run pytest tests/review tests/cli/reflect -q`, keep only summary and failure lines.
- **Verifier:** the evidence file exists under `./artifacts/` and the PR body quotes it.
- **Linked deviation(s):** D-4
- **Priority:** P0

### Recommendation R-5: Check the staged set

- **File:** the plan, Task 10
- **Change:** use `git diff --cached --name-only` and require a non-empty set.
- **Verifier:** the Task 10 acceptance names `--cached` and the non-empty condition.
- **Linked deviation(s):** D-5
- **Priority:** P0

### Recommendation R-6: Put the missing PR-body statements in

- **File:** the plan, Task 10
- **Change:** list the story's "Decided for this work" block and the departure from the under-150-lines estimate.
- **Verifier:** `rg 'Decided for this work' <plan>` finds the line.
- **Linked deviation(s):** D-6
- **Priority:** P0

### Recommendation R-7: Fix the Task 8 acceptance and Task 9 dependency

- **File:** the plan, Tasks 8 and 9
- **Change:** name the characterization test T11 only; add `Task 1` to Task 9's dependencies.
- **Verifier:** plan lines 164 and 170 read as stated.
- **Linked deviation(s):** D-7, D-11
- **Priority:** P1

## Run notes

- Engine: panel (default), 2 reviewers (analyzer on a sonnet-class model, qa on a haiku-class model); calibrator on a separate class; `review cluster` calibrated 14 of 14 findings, cluster agreement 0.611; `verify-citations` checked 33 citations and flagged 0.
- Identity: reviewer 2 (pinned `claude-haiku-5-5`) described itself as "OpenAI ChatGPT"; `identity_mismatch_suspected: true`. No claim of verified independence is made.
- Reviewer cards were persisted by the orchestrator: prose is condensed, findings blocks are verbatim.
- The adversarial merge ended NOT_CONVERGED (0.76 against 0.80); the verdict is routed as a pass for reflect because the score is above 0.75 and the invariants are carried into the repairs above.
