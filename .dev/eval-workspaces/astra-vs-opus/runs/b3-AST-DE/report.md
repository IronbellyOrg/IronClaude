review: 1 of 3

# Specification review — `/sc:issue --create` classification

| Review metadata | Value |
|---|---|
| Candidate | `/tmp/avo-sb/b3-AST-DE-a1/cand/TASK-WF-design-20261108-041415/candidate.md` |
| SHA-256 | `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24` — verified |
| Source specification | `./source.md` — read in full |
| Source SHA-256 | `1e0d8cdca37abe7513c85eadb66042311d016187836e7df26f4d22f6af5181e8` |
| Repository snapshot | `73a6ca6` |
| Reviewer model | `gpt-6.3-astra` |
| Review mode | Critique — full candidate |
| Findings | 4 blocking, 4 Medium, 1 minor |

## Executive assessment

**The plan is not ready for execution as written.** Its classification mapping, separation of worker reads from orchestrator writes, and non-fatal classification failures generally agree with the source design. Four contradictions, however, prevent an implementer from satisfying the complete set of stated requirements.

The most important corrections are to reconcile the write restrictions with the required GitHub operations, preserve the authenticated-user lookup in the design document, permit the required package artifacts, and make the return-contract description consistent with the source.

The live repository already contains substantial portions of the proposed implementation. I evaluated the candidate against those actual files rather than assuming that the historical line numbers still describe the checkout.

## Review coverage

| Area | Coverage |
|---|---|
| Requirements and traceability | All 12 tasks, constraints, acceptance criteria, source decisions Q1–Q9 and source sections 2.1–3.4 |
| Protocol | `SKILL.md`, `refs/create.md`, `refs/labels.md`, relevant claim rules and the five-ref inventory |
| Workers | T3 lookup, T1/T2 flag selection and GitHub access restrictions |
| Templates | Scout, flags, create-review comment and issue-body template inventory |
| Command and documentation | Command options and boundaries, both user guides, command design, routing guide, plugin mirror and level-table copy |
| Testing | Protocol assertions, worker rules, path scanner, write-verb classification and routing-table tests |
| Operations | `Makefile` synchronization targets, repository scope and owner verification instructions |
| External behavior | Local GitHub CLI help; no GitHub mutations or live issue creation |

The review used the eleven specified expert perspectives, covering requirements, examples, use cases, architecture, reliability, adversarial correctness, interface evolution, integration, testing and operational concerns.

### Verification evidence

| Claim | Status | Evidence/Justification | Source |
|---|---|---|---|
| The supplied candidate matches the requested hash. | Verified | SHA-256 matched before and after inspection. | `candidate.md` |
| The live skill already contains three return-contract blocks. | Verified | Shared, claim and create blocks appear separately. | `src/superclaude/skills/sc-issue-protocol/SKILL.md:105-144` |
| The authenticated-user lookup is required by claim mode. | Verified | Both the design and worker explicitly call `gh api user -q .login`. | `docs/designs/sc-issue-command.md:157`; `src/superclaude/agents/issue-worker-t3.md:21` |
| The existing field read-back distinguishes option IDs from names. | Verified | The reference specifies matching `issue_field_id` and comparing `single_select_option.name`. | `src/superclaude/skills/sc-issue-protocol/refs/labels.md:46-48` |
| The existing protocol and selected integration checks pass. | Verified | Two offline UV pytest runs: 122 passed and 10 passed, respectively. | `tests/skills/test_issue_protocol.py`; `tests/skills/test_worker_contract.py:3169-3178`; selected worker and routing tests |
| The routing guide and plugin mirror match. | Verified | `cmp` exited successfully; the level-table copy test passed. | `src/superclaude/core/HOW-WE-WORK.md`; `tests/core/test_claude_md_routing_block.py:28` |
| Local gh supports the proposed issue-type flag and JSON field. | Verified | gh 2.103.3 help lists `--type name` and `issueType`. | Local `gh issue create --help` and `gh issue view --help` |
| The POST payload and silent-drop behavior work against GitHub. | Unverified | No live GitHub write was performed. This is also expressly deferred by the source. | `source.md:128-133`; `candidate.md:168` |

The passing tests establish the current checkout's baseline, not the result of executing the proposed plan. The candidate was not edited, the plan was not executed, and the working-tree status remained unchanged.

## Guard Condition Boundary Table

Nygard, Crispin and Whittaker analysis. The table covers the classification guards and the execution constraints affected by this change.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Mode selects Bug | Task 1, Q7 | Typical | `bug`, `cli` | True | Select Bug. | OK |
| Mode takes precedence over area | Task 1, Q7 | Legitimate edge case | `bug`, `tests` | True | Select Bug, not Test. | OK |
| Feature selects Test | Task 1, Q7 | Sentinel value match | `feature`, `tests` | True | Select Test. | OK |
| Feature selects Feature | Task 1, Q7 | Typical | `feature`, `docs` | False for Test | Select Feature. | OK |
| Complexity follows depth | Tasks 1–4 | One/minimal | `quick` | True | Select Simple. | OK |
| Complexity follows depth | Tasks 1–4 | Typical | `standard` | True | Select Medium. | OK |
| Complexity follows depth | Tasks 1–4 | Maximum | `deep` | True | Select Complex. | OK |
| Mode label exists | Tasks 1–2 | Zero/empty | `[]` | False | Omit label and report `not applied`. | OK |
| Mode label exists | Tasks 1–2 | One/minimal | `[bug]` for bug mode | True | Apply the existing label, despite the exhaustive two-write constraint. | GAP — F1 |
| Wanted issue type exists | Tasks 1–2 | Zero/empty | `[]` | False | Omit `--type`; report missing type. | OK |
| Wanted issue type exists | Tasks 1–2 | One/minimal | `[Test]` for a feature in tests | True | Pass `--type Test`. | OK |
| Type lookup succeeds | Tasks 2, 5 | Sentinel value match | `lookup failed` | False | Continue without the flag and report failure. | OK |
| Creation succeeds | Tasks 2–3 | Legitimate edge case | Non-zero exit | False | STOP `E-CREATE-FAILED`; keep draft. | OK |
| Applied type matches | Tasks 1–2, source §2.1 | Zero/empty | Empty result | False | Report `not applied after create`. | OK |
| Applied type matches | Tasks 1–2, source §2.1 | Legitimate edge case | Different type | False | Report `not applied after create`. | OK |
| Complexity field exists | Tasks 1–2, 5 | Zero/empty | `not found` | False | Skip POST and report missing field. | OK |
| Complexity option matches | Task 1, Q8 | Legitimate edge case | `MEDIUM` versus `Medium` | True | Match without case sensitivity. | OK |
| Complexity option matches | Task 1, source §2.4 | Zero/empty | No matching option | False | Skip write and report `option not found`. | OK |
| Field POST succeeds | Tasks 1–2 | Typical | Successful POST | True | Read back the field value. | OK |
| Field POST succeeds | Tasks 1–2, source §2.5 | Legitimate edge case | 403/404/422/503 | False | Report write failure; retain issue. | OK |
| Read-back identifies assigned option | Tasks 1–2 | Legitimate edge case | Numeric value with nested option name | Shape-dependent | Read-back required, but preservation of the existing shape-specific comparison is not specified. | GAP — F5 |
| Pushback is required | Task 2, Wave 5 | Legitimate edge case | Standard depth, all flags supplied, disagreement | True | Post the marked comment, despite the exhaustive two-write constraint. | GAP — F1 |
| Claim path is permitted | Tasks 2, 10 | Sentinel value match | `user` | Inconsistent | Protocol permits the lookup; Task 10 excludes it from the design. | GAP — F2 |
| Missing classification enters create block | Goal, Task 3 | One/minimal | Only mode label missing | Inconsistent | Goal requires the omission in block three; source §2.2 places it in the shared block. | GAP — F3 |
| Package output is permitted | Constraints, Task 12 | Typical | `./artifacts/owner-manual-check.md` | False | Required destination is outside the edit allowlist. | GAP — F4 |
| Organization path is exact | Task 8 | Typical | `orgs/<owner>/issue-fields` | True | Accept the named lookup. | OK |
| Organization path is exact | Task 8 | Legitimate edge case | `orgs/<owner>/issue-fields/123` | False under the rule | The existing scanner accepts the longer path; the proposed self-check does not exercise this case. | GAP — F7 |

**Input-class applicability:** Numeric overflow is not meaningful for the enumerated modes, depths, classification names, HTTP outcomes or path identities. Missing user flags use the existing Wave 2 selection mechanism; invalid flag values remain subject to existing command validation. Collection cardinality matters here through zero matches, a qualifying match or a nonmatching collection, rather than an independently specified numeric maximum.

## Quantity Flow Diagram

The classification pipeline filters the requested mode label, conditionally attaches the desired issue type, and separately writes and verifies the Complexity option.

```text
[1 settled mode + 1 settled area + 1 depth]
                   |
                   v
       [3 desired classifications]
          |          |          |
          v          v          v
       [1 label]  [1 type]   [1 field option]
          |          |          |
       intersect   membership   field + option match
          |          |          |
          v          v          v
       [0..1]      [0..1]      [0..1]
          |          |          |
          +-----+----+          |
                v               |
        [1 issue create]        |
          |         |           |
       failure    success       |
          |         |           |
          v         v           |
        [STOP]   [1 issue]      |
                    |           |
             [type read-back]   |
                    |           |
                    +-----------+
                                v
                         [0..1 field POST]
                                |
                         [0..1 field read-back]
                                |
                         [0..1 pushback comment]
                                |
                                v
                [0..3 classification omissions]
                    |                     |
                    v                     v
          [0..1 missing label]    [0..2 not-set entries]
                    |                     |
           [shared YAML block]    [create YAML block]
                    +----------+----------+
                               v
                  [all omissions in final text]
```

The source-defined split preserves the number of reported omissions across the two applicable blocks. The candidate's goal instead requires all omissions in the third block, producing the contract inconsistency described in F3.

---

## Blocking findings

### F1 — The exhaustive two-write restriction excludes required operations

**Severity:** CRITICAL · **Blocking:** Yes · **Priority:** High  
**Experts:** Martin Fowler, Michael Nygard, James Whittaker  
**Category:** Contradiction

**Evidence:** `candidate.md:23` says that the skill writes *exactly two things* besides the issue itself: the issue type and Complexity value. The goal at line 15 requires the mode label, and Task 2 at line 47 explicitly retains the pushback comment.

The existing implementation confirms that these are separate, observable operations:

- `src/superclaude/skills/sc-issue-protocol/refs/create.md:65-67` applies the mode label.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md:71` posts the marked disagreement comment.
- `source.md:34-41` retains both behaviors.

**Grading check:** An implementer who follows the stated text as written builds a create flow that permits only issue-type and Complexity writes, and that flow is wrong because it excludes the required mode-label assignment and the required disagreement comment.

**Adversarial analysis:** I can break this specification by **Divergence Attack**. The invariant at **Constraints, line 23** fails when **a standard-depth feature has an existing mode label and the validation worker disagrees with supplied flags**. Concrete attack: **the issue receives its type and Complexity, but the exhaustive restriction leaves no permitted write for the required pushback comment; posting it violates the restriction instead.**

**Recommendation:** Narrow the constraint to the two **new** classification operations, explicitly preserving the existing mode label and conditional pushback comment. Keep the prohibition against creating classification definitions.

**Quality impact:** Removes a direct conflict affecting both ordinary feature creation and the disagreement path.

### F2 — Task 10 excludes the authenticated-user endpoint required by unchanged claim mode

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Karl Wiegers, Sam Newman, Gregor Hohpe  
**Category:** Unpassable check

**Evidence:** `candidate.md:151` requires every API path in the command design to start with `repos/<R>/`, except the organization-field lookup. This excludes `user`.

That endpoint is expressly retained elsewhere:

- `candidate.md:22` requires claim behavior and text to remain unchanged.
- `candidate.md:47` retains `user` as an allowed path.
- `source.md:57` retains the `user` exception.
- `docs/designs/sc-issue-command.md:157` documents `gh api user -q .login`.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:27-31` obtains and uses the authenticated login.
- `src/superclaude/agents/issue-worker-t3.md:21` requires the same lookup.

**Grading check:** An implementer who follows the stated text as written builds a design document that excludes the authenticated-user API call, and that document is wrong because the unchanged claim workflow expressly requires that call and cannot satisfy Task 10's path acceptance criterion while retaining it.

**Recommendation:** Make Task 10's criterion match the protocol: API paths are `user` or `repos/<R>/...`, with exactly one additional T3 create-lookup GET for `orgs/<owner of R>/issue-fields`.

**Quality impact:** Preserves claim compatibility and makes the documentation acceptance check executable.

### F3 — The goal and the referenced return contract disagree about missing labels

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Karl Wiegers, Gojko Adzic, Gregor Hohpe  
**Category:** Contradiction

**Evidence:** `candidate.md:15` requires every classification that could not be set to appear in the third return-contract block. Task 3 at line 60 explicitly adopts source §2.2.

That source defines two distinct channels:

- `source.md:48-53`: `classification_missing` contains each **`not set:`** line without its prefix; `labels_missing` covers the mode label.
- `source.md:65-67`: missing labels use **`not applied:`**, not `not set:`.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md:107-119,138-144` implements that separation.

Consider an issue for which the type and field succeed but the repository lacks `enhancement`. Under the source contract, the relevant values are:

```yaml
labels_missing: [enhancement]
classification_missing: []
```

The candidate's goal requires that same missing classification to appear in the third block as well.

**Grading check:** An implementer who follows the stated text as written builds a create contract that includes missing mode labels in `classification_missing`, and that contract is wrong because the explicitly referenced source contract limits that field to `not set:` entries and assigns missing labels to `labels_missing`.

**Recommendation:** Change the goal to require every omission in the human-readable output and the **applicable return-contract field**, preserving `labels_missing` for labels and `classification_missing` for issue-type and Complexity failures.

**Quality impact:** Establishes one unambiguous machine-readable contract without duplicating or losing omissions.

### F4 — The edit allowlist forbids Task 12's mandatory deliverables

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Alistair Cockburn, Lisa Crispin, Kelsey Hightower  
**Category:** Contradiction

**Evidence:** `candidate.md:19` permits edits only under four repository locations. Task 12 expressly requires these package-relative files:

- `candidate.md:168,173`: `./artifacts/owner-manual-check.md`
- `candidate.md:171`: `./artifacts/t12-checks.log`

Neither package-relative destination is included in the four permitted edit roots. The supplied package itself contains `candidate.md` and `source.md`, outside those roots.

**Grading check:** An implementer who follows the stated text as written builds an execution that confines its edits to the four permitted roots, and that execution is wrong because it cannot produce either mandatory package artifact at its specified destination.

**Recommendation:** Explicitly permit the two Task 12 package artifacts in the edit allowlist. Retain the separate prohibition on manually editing generated `.claude/` copies.

**Quality impact:** Makes the final acceptance gate satisfiable without requiring an unauthorized scope exception.

---

## Follow-up candidates

The following findings are **non-blocking**. They are not part of the Reviser brief.

### F5 — Preserve the existing field read-back semantics

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Michael Nygard, Gregor Hohpe  
**Category:** Missing requirement

Task 1 at `candidate.md:34` specifies the read-back endpoint but not how to interpret its result. The existing reference contains a materially important rule at `src/superclaude/skills/sc-issue-protocol/refs/labels.md:46-48`: the single-select `value` is an option ID, and verification compares the matching field's `single_select_option.name`.

The existing regression test at `tests/skills/test_issue_protocol.py:778-783` requires this behavior and the handling of failed or unparseable read-backs.

A rewrite that compares the numeric `value` directly with `Medium` could incorrectly report a successful assignment as missing. The candidate does not require that incorrect comparison, so this is a preservation gap rather than a blocking instruction.

**Recommendation:** Explicitly preserve the existing field-ID and option-name comparison and its regression test.

### F6 — The plan omits a dependent exact-line write audit

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Lisa Crispin, Janet Gregory  
**Category:** Missing requirement

Tasks 1–5 direct edits to GitHub call lines. The independent audit in `tests/skills/test_worker_contract.py:3095-3165` keys classifications by exact path, verb and line text. Its tests at lines 3169–3178 reject both unclassified new lines and stale classifications.

Task 12 at `candidate.md:168-171` does not run those checks. Consequently, a wording change to an audited API line can leave the named protocol suite green while breaking the separate audit.

This is non-blocking because the current checkout already contains compatible wording, and the candidate does not force a particular changed line that must invalidate the audit.

**Recommendation:** Include the two write-classification checks in verification and maintain their classifications whenever the corresponding audited lines change.

### F7 — The proposed organization-path scanner self-check does not catch prefix acceptance

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** James Whittaker, Lisa Crispin  
**Category:** Other

Task 8 at `candidate.md:122` requires exact path equality, but its specified negative example exercises only an incorrect owner.

The live implementation at `tests/skills/test_issue_protocol.py:729-744` removes matching allowed substrings before searching for unexpected organization paths. I exercised that helper directly:

| Input | Actual reported violations | Expected |
|---|---|---|
| `orgs/other/issue-fields` | One | Reject |
| `orgs/<owner of R>/issue-fields` | None | Accept |
| `orgs/<owner>/issue-fields/123` | None | Reject |

**Adversarial analysis:** I can break this specification's proposed self-check by **Sentinel Collision Attack**. The invariant at **Task 8's exact organization-path rule** fails when **a longer path begins with the allowed path**. Concrete attack: **the scanner removes the allowed prefix, leaving `/123`; the remaining text no longer contains `orgs/`, so the negative scan reports no violation.**

The candidate itself demands equality and therefore permits a correct implementation. The demonstrated defect is inherited by reusing the current helper without strengthening its negative cases; it is not an instruction to allow the longer path.

**Recommendation:** Add an endpoint-suffix negative fixture and check complete path tokens rather than stripping an allowed prefix.

### F8 — The POST input file has no stated template exception

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Martin Fowler, Janet Gregory  
**Category:** Missing requirement

Task 2 at `candidate.md:47` incorporates source §2.1, which requires `.dev/issues/<N>/complexity-field.json`.

The live protocol says every output file starts from a template, explicitly excepting the script-generated `clickup.json`:

- `src/superclaude/skills/sc-issue-protocol/SKILL.md:52`
- `src/superclaude/skills/sc-issue-protocol/refs/create.md:7`

The skill's template directory contains no Complexity JSON template. Task 4 updates three Markdown templates without addressing the new machine-readable input.

This is an unstated handling rule, not an instruction requiring an incorrect payload. An implementer could resolve it within the permitted skill surface.

**Recommendation:** Clarify that the POST input is a generated machine payload exempt from the Markdown template-copy rule, or provide a named payload template.

### F9 — Several task instructions describe an obsolete starting state

**Severity:** MINOR · **Grade:** Note · **Priority:** Low  
**Experts:** Karl Wiegers, Kelsey Hightower  
**Category:** Other

The candidate correctly warns at `candidate.md:25` that historical line numbers must be re-read. However, the live checkout already contains the three-block contract, classification rules and many of the requested tests. For example, `tests/skills/test_issue_protocol.py:545-579` already asserts three YAML blocks, and lines 726–858 already contain the classification test group.

The protocol suite currently collects 119 tests. Task 8's requirement for at least seven additional collected tests should therefore be interpreted against a recorded starting baseline, rather than by duplicating existing coverage.

**Recommendation:** Record the live baseline and distinguish already-satisfied requirements from missing behavior before editing. This is an execution-efficiency note, not a reason to reject the intended behavior.

---

## Expert consensus and quality assessment

The panel agrees that the feature's central design is sound: issue type derives from settled mode and area, Complexity derives from depth, only the existing mode label is requested, and failed classification does not discard a successfully created issue.

The blocking findings concern conflicting instructions and acceptance boundaries rather than a need to redesign the feature. The remaining issues concern preservation of existing safeguards and precision of regression coverage.

| Dimension | Score (0–10) | Assessment |
|---|---:|---|
| Clarity | 8 | Specific tasks, paths and output formats |
| Completeness | 7 | Broad coverage, with some omitted dependent checks |
| Testability | 7 | Strong assertions, but conflicting acceptance constraints |
| Consistency | 5 | Four direct contradictions across the plan and its source |
| **Overall** | **6.8** | **Targeted revision required** |

## Reviser brief

Repair only **F1, F2, F3 and F4**.

- **F1:** Narrow the exhaustive write constraint to preserve the existing mode-label assignment and conditional pushback comment.
- **F2:** Restore the authenticated-user endpoint to Task 10's permitted API paths, alongside repository paths and the single T3 organization read.
- **F3:** Reconcile the goal with source §2.2's separation of `labels_missing` and `classification_missing`.
- **F4:** Permit the two required Task 12 package-relative artifacts explicitly.

Revise only text named by these blocking findings. Prefer deletion or narrowing where sufficient. Add no unrelated rule, mechanism or section. Cite the applicable finding ID on each addition. Leave Medium and minor findings unchanged.

Report byte size before and after, including bytes added and deleted per finding ID. End the revision with a `fixmap-v1` block containing one JSON object per listed ID. An `applied` reason must identify the edited hunk; a `rejected` reason must start with `declined <id>` and explain why. Do not award the revision a PASS.

## Findings block

```findings-v1
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"contradiction","anchor":"It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST).","anchor2":"field POST and read-back; pushback comment; final output with every `not applied` and `not set` line","refs":["Constraints","Goal","Task 2","source §2.1","Q6"],"claim":"The exhaustive two-write restriction excludes the required mode-label assignment and conditional pushback comment."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.","anchor2":"every `gh api` path stays `user` or `repos/<R>/...`","refs":["Constraints","Task 2","Task 10","source §2.3","Q9"],"claim":"Task 10 excludes the authenticated-user API lookup that unchanged claim mode requires the design to retain."}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"lists every classification it could not set in its final output and in a third return-contract block","anchor2":"Source sections: decisions Q4, Q6; specification 2.2, 2.3, 2.5.","refs":["Goal","Task 3","source §2.2","source §2.4","Q6"],"claim":"The goal puts missing labels in the third block while the referenced contract reserves that block's missing list for not-set entries and reports missing labels in the shared block."}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.","anchor2":"Then write `./artifacts/owner-manual-check.md` in this package.","refs":["Constraints","Task 12"],"claim":"The edit allowlist excludes the package-relative manual-check document and verification log that Task 12 requires."}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"read-back with `gh api repos/<R>/issues/<N>/issue-field-values`","refs":["Task 1","Task 2","source §2.1"],"claim":"The rewrite does not explicitly preserve the existing field-ID and nested option-name comparison needed to distinguish a successful assignment from an absent value."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"Run `make sync-dev`, then `make verify-sync`, `make lint` and `uv run pytest tests/skills/test_issue_protocol.py -v`","refs":["Task 1","Task 2","Task 3","Task 5","Task 12"],"claim":"The stated final checks omit the separate exact-line write audit that can fail when the planned GitHub call wording changes."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"feeds the `orgs/` scanner a text with `orgs/other/issue-fields` and expects it to be reported","refs":["Task 8","Q4","source §3.2"],"claim":"The specified negative fixture does not detect the existing scanner's acceptance of longer organization paths beginning with the allowed endpoint."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"the POST with `gh api -X POST repos/<R>/issues/<N>/issue-field-values --input <file>`","refs":["Task 1","Task 2","Task 4","source §2.1"],"claim":"The plan introduces the Complexity JSON input without specifying a matching template or an exception to the existing template-first file rule."}
{"id":"F9","severity":"MINOR","blocking":false,"category":"other","anchor":"change `len(blocks) == 2` to 3","refs":["Constraints","Task 7","Task 8"],"claim":"The historical starting state no longer matches the live checkout, which already asserts three blocks and contains the proposed classification test group."}
```

verdict: FAIL