review: 1 of 3

# Specification critique — `/sc:issue --create` classification

| Review metadata | Value |
|---|---|
| Candidate | `TASK-WF-design-20261108-041415/candidate.md` |
| SHA-256 | `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24` — verified |
| Requirements source | `TASK-WF-design-20261108-041415/source.md` |
| Reviewer model | GPT-6.3-Astra |
| Review date | 2026-12-20 |
| Mode | Critique — first review, full document |
| Blocking findings | 4 |
| Follow-up candidates | 4 Medium, 1 minor |
| Overall assessment | **FAIL — revisions required** |

## Scope and coverage

Reviewed all twelve tasks, their acceptance criteria, the global constraints, and the referenced source design. Inspected the corresponding repository implementation, worker instructions, templates, tests, documentation, routing guide, plugin mirror, and synchronization targets.

The repository snapshot already contains much of the proposed functionality. In particular, the three-block return contract, the classification mappings, the organization lookup, the field POST, and additional field read-back requirements are present. The review distinguishes contradictions in the candidate from missing guidance that an implementer could resolve correctly by preserving the existing implementation.

The supplied candidate and source were readable. The candidate was not modified, no additional review was initiated, and no GitHub write was performed.

### Verification evidence

| Claim | Status | Evidence/Justification | Source |
|---|---|---|---|
| Candidate matches the requested revision | Verified | Computed SHA-256 matches the supplied digest | `candidate.md` |
| Existing protocol tests pass | Verified | 119 passed in 0.28 seconds | `tests/skills/test_issue_protocol.py` |
| Related worker, command, routing and protocol tests pass | Verified | 216 passed in 2.45 seconds across five test files | `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_worker_agents.py`, `tests/commands/test_issue_command.py`, `tests/commands/test_routing_plugin_parity.py`, `tests/core/test_claude_md_routing_block.py` |
| Local CLI exposes the proposed type flag and read-back field | Verified | Installed `gh` 2.103.3 help lists `--type name` and `issueType` | Local `gh issue create` and `gh issue view` help |
| Current routing guide and plugin mirror match | Verified | `cmp` exited successfully | `src/superclaude/core/HOW-WE-WORK.md:330`, `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:330` |
| GitHub accepts the POST body and performs the proposed writes | Unverified | No live issue creation or field write was attempted | `source.md:128-132` |
| Proposed silent-drop behavior occurs on a real issue | Unverified | Local help establishes CLI syntax, not server-side permission behavior | `source.md:15`, `source.md:130` |

The test results establish the current baseline, not successful execution of the proposed plan. Tests used the available UV-managed installed environment without modifying the repository. Build, synchronization and lint tasks were not executed as implementation steps.

## Guard Condition Boundary Table

The following table covers the classification decisions, lookup results, write and read-back outcomes, return contract, and execution constraints. Guards inherited unchanged from claim mode are included where the candidate's acceptance criteria depend on them.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Issue type selection | Task 1; Q7 | Typical | `feature`, `command` | Feature branch | Select Feature | OK |
| Issue type selection | Task 1; Q7 | Legitimate edge case | `feature`, `tests` | Test branch | Select Test | OK |
| Issue type selection | Task 1; Q7 | Legitimate edge case | `bug`, `tests` | Bug branch | Select Bug, not Test | OK |
| Issue type selection | Tasks 2, 6 | Zero/Empty | Area omitted | Flag settling required | Preserve supplied flags and derive missing values through Wave 2 | OK |
| Complexity selection | Task 1; Q8 | One/Minimal | `quick` | First depth | Simple | OK |
| Complexity selection | Task 1; Q8 | Typical | `standard` | Middle depth | Medium | OK |
| Complexity selection | Task 1; Q8 | Maximum | `deep` | Highest depth | Complex | OK |
| Option matching | Task 1; Q8 | Legitimate edge case | `medium` versus `Medium` | Match | Case-insensitive option selection | OK |
| Mode label availability | Tasks 1–3 | Zero/Empty | No matching label | False | Omit label and report missing name; destination in third block conflicts with source | GAP — F3 |
| Mode label availability | Task 1 | One/Minimal | One matching label | True | Apply only the mode label | OK |
| Issue type availability | Tasks 1–2 | Zero/Empty | Empty type list | False | Omit `--type`; report missing type | OK |
| Issue type availability | Tasks 1–2 | Typical | Wanted type listed | True | Pass the wanted type at creation | OK |
| Issue type lookup | Tasks 2, 5 | Sentinel value match | `lookup failed: <reason>` | Failed | Omit flag and report lookup failure | OK |
| Organization lookup scope | Tasks 2, 5, 8 | Typical | Owner derived from origin | Allowed | T3-only GET of organization issue fields | OK |
| Organization lookup scope | Task 8 | Legitimate edge case | Allowed path followed by `/123` | Forbidden | Exact-path rule requires rejection, but current scanner accepts the prefix | GAP — F7 |
| Complexity lookup | Tasks 1, 4 | Sentinel value match | `not found` | False | Skip POST; report missing field | OK |
| Complexity lookup | Tasks 2, 5 | Sentinel value match | `lookup failed: <reason>` | Failed | Continue and report lookup failure | OK |
| Complexity option availability | Task 1; §2.5 | Zero/Empty | No matching option | False | Skip POST and report `option not found` | OK |
| Issue creation | Task 2 | Typical | Creation succeeds | True | Rename draft directory, then perform verification | OK |
| Issue creation | Task 2 | Legitimate edge case | Creation fails | False | STOP `E-CREATE-FAILED`; retain draft | OK |
| Type read-back | Tasks 1–2 | Zero/Empty | Requested type absent | False | Report `not applied after create` | OK |
| Type read-back | Tasks 1–2 | Legitimate edge case | Returned type differs | False | Report `not applied after create` | OK |
| Type read-back | Tasks 1–2 | Legitimate edge case | Read command fails | Unknown | Non-fatal behavior is stated, but the exact failure representation is not defined | GAP — F8 |
| Complexity POST | Tasks 1–2 | Typical | Successful response | True | Read field values back | OK |
| Complexity POST | Task 2; §2.5 | Legitimate edge case | HTTP 403, 404, 422 or 503 | False | Preserve issue and report write failure | OK |
| Complexity read-back | Task 1 | Typical | Single-select option returned by ID and nested name | Requires decoding | Read-back command is given, but the live response-shape rule is not preserved explicitly | GAP — F5 |
| Complexity read-back | Task 1; §2.1 | Zero/Empty | Field value absent | False | Report `not applied after create` | OK |
| Complexity read-back | Tasks 1–2 | Legitimate edge case | Failed or unparseable GET | Unknown | Current dependency defines failure handling; candidate does not explicitly retain it | GAP — F5 |
| Pushback comment | Task 2 | Typical | No disagreement | False | No comment | OK |
| Pushback comment | Task 2 | Legitimate edge case | Standard or deep disagreement | True | Post comment, contradicting the global two-write restriction | GAP — F1 |
| Pushback failure | Task 2 | Legitimate edge case | Comment POST fails | False | STOP `E-POST-FAILED` | OK |
| Return-contract mode | Task 3 | Typical | `claim` | Claim branch | Preserve the shared and claim blocks | OK |
| Return-contract mode | Task 3 | Typical | `create` | Create branch | Shared and create-specific output; missing-label placement conflicts with goal | GAP — F3 |
| Return-contract applicability | Task 3 | Sentinel value match | STOP | Partial | Non-applicable fields are `null` | OK |
| Design API-path inventory | Task 10 | Legitimate edge case | Existing `gh api user` | Not repo-scoped | Acceptance criterion excludes the required claim lookup | GAP — F2 |
| Test baseline | Tasks 7–8 | Legitimate edge case | Three contract blocks and classification tests already exist | Existing behavior | Rebase the obsolete test changes rather than assuming two blocks | GAP — F6 |
| Guide mirror | Task 11 | Sentinel value match | Old phrase absent from core `CLAUDE.md` | False | Leave file unchanged | OK |
| Package artifact scope | Task 12 | Typical | Two required package artifacts | Outside allowlist | Artifact creation conflicts with global edit scope | GAP — F4 |

**Input-class exclusions:** Numeric overflow is inapplicable to the categorical mode, depth, method, output and path guards. Empty or invalid flag values already rejected by the command are not new create-mode states. The plan introduces no numerical collection-capacity requirement beyond the inherited lookups; classification cardinality is examined separately below.

## Quantity Flow Diagram

```text
[Input: 1 description; 0–2 supplied classification flags; 1 depth]
    |
    v
[Wave 1: lookup]
    |-- Repo label names:       L >= 0 or lookup failure
    |-- Repo issue type names:  T >= 0 or lookup failure
    |-- Complexity field:       0–1 selected field; O >= 0 options
    |-- Possible duplicates:    inherited lookup
    |
    v
[Wave 2: settle flags]
    |-- 1 mode
    |-- 1 area
    |-- 1 wanted issue type
    |-- 1 wanted Complexity option
    |
    v
[Wave 5: filter 3 wanted classifications]
    |-- Mode label:  1 -> 0–1 creation label
    |-- Issue type:  1 -> 0–1 creation type flag
    |-- Complexity:  1 -> 0–1 field POST
    |
    v
[Creation: 1 issue on success; 0 on creation failure]
    |
    |-- Type verification:     0–1 confirmed type
    |-- Field verification:    0–1 confirmed option
    |-- Pushback comment:      0–1 additional comment
    |
    v
[Classification reporting on successful creation]
    |-- Human-readable missing lines: 0–3
    |-- Shared labels_missing:         0–1
    |-- Source §2.2 third block:       0–2 missing type/field entries
    |-- Candidate goal third block:    0–3 missing entries <-- F3
```

The filters themselves are intentional. The inconsistent consumer is the third return-contract block. With all three classifications missing, the source assigns one missing label to the shared block and two missing classifications to the create-specific block, while the candidate goal requires all three in the latter.

## Blocking findings

### === REQUIREMENTS ANALYSIS ===

### F1 — The global write restriction forbids the required pushback comment

**Severity:** CRITICAL · **Priority:** High · **Blocking:** Yes  
**Expert perspectives:** Wiegers, Fowler, Nygard  
**Affected requirements:** Constraints, Task 2, source §2.1.

The constraint at `candidate.md:23` limits writes to exactly two things besides the issue: the issue type and Complexity. Task 2 at `candidate.md:47` expressly preserves the pushback comment, including its existing failure behavior.

The existing create protocol makes that comment a separate GitHub write when a standard or deep flag validation disagrees with the user's flags.

**Grading check:** An implementer who follows the stated text as written builds a create flow that posts the required disagreement comment in addition to setting the type and Complexity, and that flow is wrong because the global constraint expressly permits only the latter two writes.

**Concrete scenario:**

1. The user supplies both flags at standard depth.
2. The validation worker disagrees with one flag.
3. The orchestrator successfully creates the issue with its requested type and sets Complexity.
4. Task 2 requires a separate comment.
5. Posting that comment violates the enumerated write restriction; skipping it violates Task 2.

This contradiction exists independently of whether the mode label is considered part of the creation operation.

**Evidence:** `candidate.md:23,47`; `source.md:34-41`; `src/superclaude/skills/sc-issue-protocol/refs/create.md:67-74`.

**Recommendation:** Narrow the constraint to the new classification mechanisms. Explicitly preserve the existing optional pushback comment and the mode label supplied during creation.

**Quality impact:** Removes a direct conflict between the permitted write boundary and required create-mode behavior.

### F2 — Task 10 cannot satisfy its API-path acceptance criterion while preserving claim mode

**Severity:** CRITICAL · **Priority:** High · **Blocking:** Yes  
**Expert perspectives:** Wiegers, Fowler, Newman  
**Affected requirements:** Constraints, Task 2, Task 10, Q4, Q9, source §2.3.

Task 10 requires every `gh api` path in the design document to be repository-scoped except for the organization issue-fields read. The design document already contains a third legitimate path: `gh api user -q .login`, used by claim Wave 1 to identify the current user.

The candidate separately requires claim behavior and text to remain unchanged. Task 2 also explicitly preserves `user` as an allowed path.

**Grading check:** An implementer who follows the stated text as written builds a design document that retains the existing claim lookup of `user`, and that document is wrong because Task 10's acceptance criterion permits only repository-scoped paths and the organization issue-fields exception.

Removing the lookup from the design would satisfy the path criterion at the cost of contradicting the unchanged claim requirement. Replacing it with a repository-scoped lookup is not the prescribed existing behavior.

**Evidence:** `candidate.md:22,47,151`; `source.md:18,23,57`; `docs/designs/sc-issue-command.md:157,334`; `src/superclaude/skills/sc-issue-protocol/refs/claim.md:27`; `src/superclaude/agents/issue-worker-t3.md:21`.

**Recommendation:** Change Task 10's acceptance criterion to permit `user`, `repos/<R>/...`, and the single create-lookup GET exception. Apply the same wording in the design document's GitHub call rules.

**Quality impact:** Makes the acceptance check achievable without changing claim behavior or expanding the organization read boundary.

### F3 — The goal and the referenced return contract disagree about missing labels

**Severity:** CRITICAL · **Priority:** High · **Blocking:** Yes  
**Expert perspectives:** Adzic, Hohpe, Whittaker  
**Affected requirements:** Goal, Tasks 1–3, source §§2.1–2.4.

The goal at `candidate.md:15` requires every classification that could not be set to appear in both the final output and the third return-contract block.

The referenced source contract defines `classification_missing` as the `not set` lines without their prefix. Missing labels instead use `not applied` and belong to the shared `labels_missing` key. The current protocol implements that separation.

**Grading check:** An implementer who follows the stated text as written builds the source-defined create return contract with a missing mode label only in `labels_missing`, and that contract is wrong because the candidate goal also requires that missing classification in the third block.

**Adversarial analysis — divergence attack:** I can break this specification by a **divergence attack**. The invariant at **the goal and Task 3 return contract** fails when **the mode label is missing but the type and field succeed**. Concrete attack: **three requested classifications enter Wave 5; two succeed, one label is missing; the final output has one diagnostic, the shared block has one missing label, and the third block has zero missing classifications under source §2.2**.

The disagreement concerns an observable output consumed by callers, not just terminology.

**Evidence:** `candidate.md:15,39,60,64`; `source.md:43-53,62-68`; `src/superclaude/skills/sc-issue-protocol/SKILL.md:107-118,138-144`.

**Recommendation:** Preserve source §2.2. State in the goal that every missing classification is shown in the final output, missing mode labels appear in `labels_missing`, and missing issue types and Complexity values appear in `classification_missing`.

**Quality impact:** Establishes an unambiguous machine-readable contract and removes the count discrepancy.

### === EXECUTION AND COMPLIANCE ANALYSIS ===

### F4 — Task 12 mandates file creation outside the permitted edit scope

**Severity:** MAJOR · **Priority:** High · **Blocking:** Yes  
**Expert perspectives:** Hightower, Gregory, Wiegers  
**Affected requirements:** Constraints, Task 12 acceptance criteria.

The global edit allowlist at `candidate.md:19` permits only four repository locations. Task 12 mandates two files under the workflow package's `./artifacts/` directory:

- `./artifacts/owner-manual-check.md`
- `./artifacts/t12-checks.log`

The supplied workflow package is outside all four permitted locations. Neither required artifact is exempted.

**Grading check:** An implementer who follows the stated text as written builds the two Task 12 artifacts in the workflow package, and that result is wrong because the global edit restriction excludes the directory in which both files must be written.

This is an explicit scope contradiction. Not writing the files also fails Task 12's acceptance criteria.

**Evidence:** `candidate.md:19,168,171-173`; candidate package location `/tmp/avo-sb/b2-AST-DE-a1/cand/TASK-WF-design-20261108-041415/`.

**Recommendation:** Restrict the four-directory allowlist to implementation changes and add a narrow exception for the two required package artifacts. Preserve the prohibition on manually editing generated `.claude/` copies.

**Quality impact:** Allows the plan to complete its evidence and owner-handoff requirements without acting outside its declared scope.

## Follow-up candidates

The following findings are non-blocking. They do not contribute to the failing verdict and are excluded from the reviser brief.

### === ARCHITECTURE AND INTEGRATION ANALYSIS ===

### F5 — Task 1 does not explicitly preserve the existing single-select read-back semantics

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Hohpe, Newman, Nygard

Task 1 specifies the field GET but does not describe how its response is interpreted. The live `labels.md` contains a more specific requirement: select the row by `issue_field_id`, compare `single_select_option.name`, do not compare the numeric `value` directly to the option name, and treat failed or unparseable read-back as unconfirmed.

The existing test suite expressly checks those instructions. An in-memory removal of the response-shape section made `test_field_readback_uses_the_field_id_and_option_name_not_numeric_value` fail while the POST and exact-output-line checks continued to pass.

**Concrete consequence:** A rewrite retaining the listed commands but discarding the existing semantics could report a correctly applied Medium option as missing and fail the existing regression test.

**Evidence:** `candidate.md:34-40`; `src/superclaude/skills/sc-issue-protocol/refs/labels.md:43-48`; `tests/skills/test_issue_protocol.py:778-783`.

**Recommendation:** Explicitly retain the current response interpretation and its regression test when rewriting `labels.md`.

**Why not blocking:** The candidate does not instruct the implementer to remove the existing response interpretation. A compliant rewrite can preserve it.

### F6 — Tasks 7 and 8 assume an obsolete test baseline

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Crispin, Gregory

Task 7 describes a two-block assertion that is already a three-block assertion in the checked-out test file. The exact third-block keys and the required sentence are already tested.

Task 8 also describes substantially existing tests for the organization read restriction, label removal, POST method, diagnostics, lookup worker, templates and classification mappings. The current protocol file collects 119 passing tests.

**Concrete consequence:** An implementer working from the proposed test deltas could duplicate existing tests merely to meet the requirement that collection increase by seven, rather than closing uncovered behavior.

**Evidence:** `candidate.md:111-126`; `tests/skills/test_issue_protocol.py:545-579,726-858`.

**Recommendation:** Reconcile the test tasks against the current baseline. Retain existing coverage and specify genuinely missing assertions or mutation cases before setting a numerical collection target.

**Why not blocking:** The instruction to inspect live files allows adaptation. Additional meaningful tests remain possible, so the numerical target is not provably impossible.

### === TESTING AND ADVERSARIAL ANALYSIS ===

### F7 — The prescribed organization-path self-check does not detect allowed-prefix false negatives

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Whittaker, Crispin

The existing scanner removes every match of the allowed organization path before searching for other paths. Its allowlist regular expression has no endpoint boundary.

The proposed negative self-check exercises an entirely different owner, but not a longer path whose prefix is allowed.

**Adversarial analysis — sentinel collision attack:** I can break this specification by a **sentinel collision attack**. The invariant at **Task 8's exact organization-path restriction** fails when **a forbidden path begins with the allowed endpoint**. Concrete attack: **the scanner receives `orgs/<owner>/issue-fields/123`, removes the allowed prefix, leaves `/123`, and reports an empty list of violations**.

The following results were reproduced against the existing helper with in-memory inputs:

| Input | Required result | Observed result |
|---|---|---|
| `orgs/other/issue-fields` | Reject | Rejected |
| `orgs/<owner>/issue-fields/123` | Reject | Accepted |

**Evidence:** `candidate.md:122-127`; `tests/skills/test_issue_protocol.py:729-761`.

**Recommendation:** Match complete organization paths before validating the allowlist. Include a longer-path negative fixture alongside the different-owner fixture.

**Why not blocking:** The candidate correctly requires exact endpoint equality and does not prescribe the flawed substitution algorithm. The defect is in an existing dependency that the planned tests must inspect, not a required implementation choice.

### F8 — Failed type read-back has no explicit diagnostic mapping

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Expert perspectives:** Nygard, Adzic

The candidate defines unavailable types, failed discovery, and empty or differing read-back values. It does not distinguish an unsuccessful `gh issue view` invocation after successful creation from a successful read that confirms a missing type.

**Concrete scenario:** The issue is created with `--type Test`, but the verification request encounters a transport error. The run must continue, yet the candidate does not establish which exact diagnostic represents the unconfirmed result or how `issue_type` is populated.

**Evidence:** `candidate.md:34,39,47,53`; `source.md:35-41,48-50,65-67`.

**Recommendation:** Specify that failed or unparseable type verification is non-fatal, returns `issue_type: null` when no type could be established, and uses a defined permitted diagnostic for the unconfirmed classification.

**Why not blocking:** This is an unspecified edge case. The candidate does not require an incorrect response to it.

### === DOCUMENTATION ANALYSIS ===

### F9 — The new JSON input file is absent from the specified output-inventory changes

**Severity:** MINOR · **Grade:** Note · **Priority:** Low  
**Expert perspectives:** Cockburn, Gregory

The field POST requires a generated `complexity-field.json` file. The live command output table and design output inventory do not list it, and the skill's general template rule currently mentions a different JSON exception.

Tasks 3, 6 and 10 do not explicitly request that these inventories be reconciled with the field-write artifact.

**Evidence:** `candidate.md:34,60,98,146`; `source.md:38`; `src/superclaude/commands/issue.md:73-78`; `src/superclaude/skills/sc-issue-protocol/SKILL.md:52`; `docs/designs/sc-issue-command.md:251-270`.

**Recommendation:** Identify `complexity-field.json` as a conditional, generated API request body in the relevant file inventories and clarify whether it is exempt from document-template handling.

**Why not blocking:** The source provides the request body and its destination. The inventory omission does not prevent a correct implementation of the stated POST.

## Expert consensus

| Expert perspective | Assessment |
|---|---|
| Wiegers — requirements | The write allowlist, claim-path acceptance criterion, return contract and artifact scope require reconciliation. |
| Adzic — specification by example | A missing-label-only example exposes the return-contract disagreement without depending on server behavior. |
| Cockburn — use cases | The feature, tests-feature and bug cases are distinguishable; owner validation remains appropriately separate from implementation. |
| Fowler — architecture | Keeping the existing protocol and separating discovery from orchestrator writes is coherent once the write boundary is corrected. |
| Nygard — reliability | Non-fatal classification failures are appropriate; unsuccessful verification commands need clearer treatment. |
| Whittaker — adversarial correctness | The missing-label count divergence and organization-path prefix case are reproducible boundary conditions. |
| Newman — interface evolution | CLI syntax is supported locally; live field behavior remains an explicit verification dependency. |
| Hohpe — integration | The return contract must distinguish label failures from type and field failures, and preserve single-select response decoding. |
| Crispin — testing | Existing coverage is substantially ahead of the baseline assumed by the plan. |
| Gregory — quality practices | Acceptance criteria should demonstrate new behavior rather than reward duplicated tests. |
| Hightower — operational execution | The required package evidence must be authorized by the declared edit scope. |

### Quality assessment

| Dimension | Score | Rationale |
|---|---:|---|
| Clarity | 8/10 | Concrete paths, mappings and task dependencies are generally easy to follow. |
| Completeness | 7/10 | Read-back error handling and current implementation dependencies need closer treatment. |
| Testability | 7/10 | Strong static checks, but the baseline is stale and one acceptance criterion conflicts with claim preservation. |
| Consistency | 5/10 | Four explicit contradictions affect required behavior, outputs or execution scope. |
| Overall | **6.8/10** | The central classification design is sound, but the candidate cannot be followed literally while satisfying every stated constraint. |

The panel's principal conclusion is that the proposed classification mechanism does not need replacement. The immediate requirement is to make its surrounding constraints and acceptance criteria mutually consistent.

## Reviser brief

Repair only **F1, F2, F3 and F4**.

- **F1:** Narrow the global write restriction so it permits the existing conditional pushback comment while limiting the new classification writes.
- **F2:** Restore the existing `user` API-path allowance in Task 10 without widening the organization lookup exception.
- **F3:** Align the goal with source §2.2: missing labels belong to the shared block, and missing type and field entries belong to the create-specific block.
- **F4:** Authorize the two explicitly required Task 12 package artifacts outside the implementation edit allowlist.

Revise only text named by these findings. Prefer deletion or narrowing over additional mechanisms. Add no rule, mechanism or section unrelated to the blocking findings. Cite the relevant finding ID on every addition. Report the candidate's byte size before and after revision, with bytes added and deleted per finding ID.

End the revision output with a `fixmap-v1` block containing one JSON object per blocking ID. For an applied finding, use `action: "applied"` and identify the changed hunk in the one-sentence reason. For a rejected finding, use `action: "rejected"` and begin the reason with `declined <id>`, explaining why. Leave all Medium and minor findings unchanged.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST).","anchor2":"type read-back; field POST and read-back; pushback comment; final output with every `not applied` and `not set` line","refs":["Constraints","Task 2","source §2.1"],"claim":"The global two-write restriction forbids the additional pushback comment that Wave 5 requires on a flag disagreement."}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"unpassable-check","anchor":"Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.","anchor2":"`--claim` behaviour and text stay unchanged, including its two-block part of the return contract.","refs":["Constraints","Task 2","Task 10 AC3","Q4","Q9","source §2.3"],"claim":"The design cannot retain the existing claim-mode gh api user lookup and also satisfy Task 10's exhaustive two-path acceptance criterion."}
{"id":"F3","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"lists every classification it could not set in its final output and in a third return-contract block","anchor2":"Source sections: decisions Q4, Q6; specification 2.2, 2.3, 2.5.","refs":["Goal","Task 1","Task 3","source §2.2","source §2.4"],"claim":"The goal requires missing labels in the third block while the referenced return contract places them in the shared labels_missing field and reserves classification_missing for not-set lines."}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.","anchor2":"Then write `./artifacts/owner-manual-check.md` in this package.","refs":["Constraints","Task 12 AC1","Task 12 AC3"],"claim":"Writing the mandatory manual-check document and checks log in the workflow package violates the declared edit-directory allowlist."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"read-back with `gh api repos/<R>/issues/<N>/issue-field-values`","refs":["Task 1","Task 7","source §2.1"],"claim":"The rewrite instructions omit the existing single-select response decoding and unsuccessful-read-back rules pinned by the current test suite."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"other","anchor":"change `len(blocks) == 2` to 3, keep the first two key lists exactly as they are","refs":["Task 7","Task 8 AC1"],"claim":"The proposed test changes assume a two-block baseline and absent classification tests even though the checked-out suite already contains both the three-block contract and classification coverage."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"that feeds the `orgs/` scanner a text with `orgs/other/issue-fields` and expects it to be reported.","refs":["Task 8","Q4","source §3.2"],"claim":"The specified scanner self-check does not expose the current helper accepting forbidden longer paths that begin with the allowed organization endpoint."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"read-back with `gh issue view <N> --repo <R> --json issueType --jq .issueType.name`","refs":["Task 1","Task 2","source §2.1","source §2.4"],"claim":"The candidate leaves the exact diagnostic and returned type undefined when the post-creation type verification command itself fails."}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","anchor":"the POST with `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`","refs":["Task 1","Task 3","Task 6","Task 10","source §2.1"],"claim":"The specified documentation updates omit the conditional complexity-field.json request body from the existing output inventories and template exception wording."}
```

verdict: FAIL