review: 1 of 3

# Specification critique — `/sc:issue --create` classification

| Review metadata | Value |
|---|---|
| Candidate | `TASK-WF-design-20261108-041415/candidate.md` |
| SHA-256 | `71d4a7455d11818d9ad4718605a9254142cf1e3e250889cfdfa89285eb5f7d24` — verified |
| Requirements source | `TASK-WF-design-20261108-041415/source.md` |
| Repository inspected | `73a6ca6` |
| Reviewer model | `gpt-6.3-astra` |
| Review date | 2026-12-20 |
| Mode | Critique — full document, first review |
| Scope | All 12 tasks, their acceptance criteria, cross-task dependencies and affected repository contracts |

**Assessment: FAIL — five blocking findings and three Medium follow-up candidates.**

The classification mappings and non-destructive POST strategy are coherent. The plan nevertheless contains contradictions affecting the return contract, permitted GitHub writes, claim preservation, artifact destinations and the ability to satisfy its regression-test acceptance criteria against the supplied checkout.

The candidate was not modified. No other review was started.

## 1. Coverage and evidence

The review covered the supplied design decisions Q1–Q9, specifications §§2.1–2.5, change surface §§3.1–3.4, and the complete candidate.

The analysis applied the eleven requested expert perspectives, including requirements traceability, specification by example, interface design, failure handling, adversarial boundary analysis, integration, testing and operational verification.

### Repository verification

| Claim | Status | Evidence / justification | Source |
|---|---|---|---|
| Candidate matches the supplied digest | Verified | SHA-256 matched exactly | `candidate.md:1–174` |
| The supplied checkout already implements substantial parts of the proposed change | Verified | Classification mappings, lookups, field POST and three-block contract are present | `src/superclaude/skills/sc-issue-protocol/SKILL.md:73–74,99–107,138–144` |
| Mode labels, issue-type precedence and depth mappings agree with Q6–Q8 | Verified | Existing rule tables cover all branches | `src/superclaude/skills/sc-issue-protocol/refs/labels.md:9–36` |
| Claim mode requires the authenticated-user API endpoint | Verified | Claim lookup explicitly runs `gh api user -q .login` | `src/superclaude/skills/sc-issue-protocol/refs/claim.md:27`; `docs/designs/sc-issue-command.md:157` |
| The existing return-contract test already checks three blocks | Verified | Exact key-list equality and both mode-specific sentences are present | `tests/skills/test_issue_protocol.py:545–579` |
| Existing classification tests already cover the proposed template additions | Verified | Scout headings, flags values and review-comment wording are asserted | `tests/skills/test_issue_protocol.py:812–820` |
| An additional test suite pins the wording of GitHub API instructions | Verified | Audit keys include the complete stripped source line | `tests/skills/test_worker_contract.py:1981–2016,3094–3178` |
| The installed CLI supports issue-type creation and inspection | Verified | Local `gh` 2.103.3 help lists `--type name` and `issueType` | `gh issue create --help`; `gh issue view --help` |
| The routing-guide mirror currently matches its source | Verified | Byte comparison succeeded | `src/superclaude/core/HOW-WE-WORK.md:330`; `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md:330` |
| GitHub accepts the proposed POST body and silently drops unauthorized issue types in an actual invocation | Unverified | No live GitHub write was performed | `source.md:128–133`; `candidate.md:24,168` |

### Verification performed

The existing issue-protocol test file and the two worker-contract write-verb inventory tests were executed using an offline UV environment.

**Result: 121 passed in 0.65 seconds.**

This is evidence about the **existing checkout**, not evidence that the candidate's proposed implementation or its future acceptance checks have passed.

A separate in-memory check established that the existing organization-path scanner reports `orgs/other/issue-fields` but accepts an unauthorized suffix on an otherwise permitted endpoint. This is addressed under F7.

No implementation, development synchronization, lint remediation, live issue creation or GitHub API write was performed.

## 2. Guard condition boundary table

The following table evaluates the classification and execution guards. A GAP identifies a finding below; it does not independently determine its grade.

| Guard | Location | Input Condition | Variable Value | Guard Result | Specified Behavior | Status |
|---|---|---|---|---|---|---|
| Mode precedence | Task 1; Q7 | Typical | `bug`, `cli` | Bug | Select Bug and `bug` | OK |
| Mode precedence | Task 1; Q7 | Legitimate Edge Case | `bug`, `tests` | Bug | Bug takes precedence over the tests area | OK |
| Tests-area override | Task 1; Q7 | Sentinel Value Match | `feature`, `tests` | Test | Select Test and `enhancement` | OK |
| Tests-area override | Task 1; Q7 | Typical | `feature`, `docs` | Feature | Select Feature and `enhancement` | OK |
| Flag settlement | Task 2; §2.1 | Zero/Empty | Neither mode nor area supplied | Worker chooses | Preserve existing flag-settlement process | OK |
| Flag settlement | Task 2; §2.1 | One/Minimal | One flag supplied | Missing flag chosen | Preserve the supplied flag | OK |
| Depth mapping | Tasks 1, 4; Q8 | One/Minimal | `quick` | Simple | Select Simple | OK |
| Depth mapping | Tasks 1, 4; Q8 | Typical | `standard` | Medium | Select Medium | OK |
| Depth mapping | Tasks 1, 4; Q8 | Maximum/Overflow | `deep` | Complex | Select Complex | OK |
| Mode-label intersection | Tasks 1–3 | One/Minimal | Matching label exists | Apply | Request only the mode label | OK |
| Mode-label intersection | Goal; Tasks 1, 3 | Zero/Empty | Mode label absent | Skip | Report missing label, but its required return-block destination conflicts with §2.2 | GAP — F1 |
| Type availability | Tasks 1–2 | One/Minimal | Wanted type listed | Pass flag | Include `--type` | OK |
| Type availability | Tasks 1–2 | Zero/Empty | No matching type | Omit flag | Record `type missing in repo` | OK |
| Type availability | Tasks 1–2 | Sentinel Value Match | `lookup failed` | Omit flag | Record lookup failure and continue | OK |
| Type read-back | Tasks 1–2 | Legitimate Edge Case | Empty or different type | Not applied | Record `not applied after create` | OK |
| Complexity availability | Tasks 1–2 | Zero/Empty | No field | Skip POST | Record `field not found in org` | OK |
| Complexity availability | Tasks 1–2 | Sentinel Value Match | `lookup failed` | Skip POST | Record lookup failure | OK |
| Option matching | Task 1; Q8 | Typical | `Medium` | Match | Use the matching option name | OK |
| Option matching | Task 1; Q8 | Legitimate Edge Case | `MEDIUM` | Match | Match without case sensitivity | OK |
| Option matching | Task 1; §2.5 | Zero/Empty | No matching option | Skip POST | Record `option not found` | OK |
| Field write | Tasks 1–2; §2.1 | Typical | Successful POST | Read back | Check the stored value | OK |
| Field write | Tasks 1–2; §2.5 | Legitimate Edge Case | HTTP 403, 404, 422 or 503 | Non-fatal | Preserve issue and record write failure | OK |
| Combined write count | Constraint 23; Task 2 | Zero/Empty | Neither type nor field available | Zero classification writes of those kinds | Continue despite the exact-two-writes constraint | GAP — F2 |
| Combined write count | Constraint 23; Task 2 | Maximum/Overflow | Both available, label present, disagreement | Additional writes | Apply label and post required pushback comment despite the exclusive write list | GAP — F2 |
| Issue creation | Tasks 2–3 | Sentinel Value Match | Creation fails | STOP | `E-CREATE-FAILED`; retain draft | OK |
| Pushback eligibility | Task 2; §2.1 | Typical | Standard/deep disagreement | Post | Preserve the existing marked comment | OK |
| Pushback failure | Task 2; §2.1 | Legitimate Edge Case | Comment fails after classification failure | STOP | `E-POST-FAILED` precedes the final reporting step without an explicit flush rule | GAP — F8 |
| Claim lookup | Constraint 22; Task 10 | Legitimate Edge Case | `gh api user` | Required claim read | Task 10 excludes the existing endpoint | GAP — F3 |
| Organization endpoint | Tasks 2, 5, 8 | Typical | Origin owner's issue-fields endpoint | Permit | T3 create lookup only | OK |
| Organization endpoint | Task 8 | Sentinel Value Match | `orgs/other/issue-fields` | Reject | Scanner self-check must report it | OK |
| Organization endpoint | Task 8 | Legitimate Edge Case | Allowed endpoint plus `/123` | Must reject | Existing scanner accepts the extended path | GAP — F7 |
| Artifact destination | Constraint 19; Task 12 | Typical | Package-relative `./artifacts/` | Outside allowlist | Required outputs conflict with the edit boundary | GAP — F4 |
| Regression sensitivity | Task 8 | Legitimate Edge Case | Restore current Task 4 templates | Existing behavior retained | Required red test cannot be demonstrated by testing the already-present additions | GAP — F5 |
| Audit classification | Tasks 1–5, 12 | Legitimate Edge Case | Rewrite a pinned `gh api` instruction | Audit key changes | Plan does not include the exact-line audit dependency | GAP — F6 |

**Omitted input classes:** Mode, area and depth are finite enumerations rather than numeric quantities. API success and failure are categorical outcomes. Numeric overflow and empty-input variants that cannot reach a given guard after command validation are therefore omitted. The relevant empty lookup results, minimum and maximum depth, sentinels and legitimate combined outcomes are represented above.

## 3. Quantity flow diagram

The classification flow transforms three requested classifications into independently applicable operations and reported outcomes.

```text
[Settled flags: mode, area, depth]
                  |
                  v
[3 desired classifications]
     |                 |                  |
     v                 v                  v
[1 mode label]   [1 issue type]     [1 Complexity value]
     |                 |                  |
[Repo labels]    [Repo types]       [Org field/options]
     |                 |                  |
     v                 v                  v
[0..1 label]     [0..1 --type]      [0..1 field POST]
     |                 |                  |
     +--------+--------+                  |
              v                           |
       [1 issue creation]                 |
              |                           |
          [Rename]                        |
              |                           |
       [Type read-back]                   |
              +---------------------------+
                          |
                   [Field read-back]
                          |
                   [0..1 pushback]
                          |
            +-------------+-------------+
            |                           |
            v                           v
 [Human-readable output]          [Return contract]
 [0..3 missing items]             [Shared labels_missing: 0..1]
                                  [Create classification_missing: 0..2]
```

**Divergence:** The goal assigns every missing classification to the third block, whereas source §2.2 divides missing labels and missing type/field outcomes between two blocks. The all-missing case exposes the discrepancy: three human-readable omissions versus two entries in `classification_missing` and one in `labels_missing`.

The number of writes also varies with availability and disagreement. It is not an invariant of exactly two operations or exactly two additional issue attributes.

## 4. Blocking findings

### === REQUIREMENTS ANALYSIS ===

### F1 — The goal and return contract disagree about missing mode labels

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Wiegers, Adzic, Hohpe  
**Impact:** Incorrect machine-readable classification contract.

**Evidence**

- `candidate.md:15` requires every classification that could not be set to appear in the third return-contract block.
- `candidate.md:34,39` defines a distinct `not applied` format for missing labels.
- `candidate.md:60` incorporates source §2.2 into Task 3.
- `source.md:45–53` assigns missing labels to `labels_missing` in the shared block and defines `classification_missing` from `not set` lines only.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md:107–119,138–144` already implements that division.

**Grading check:** An implementer who follows the stated text as written builds a create return contract that excludes missing mode labels from its third block, and that contract is wrong because the candidate's goal explicitly requires every missing classification in that block.

**Concrete example**

A feature is created successfully with type Feature and Complexity Medium, but the repository has no `enhancement` label.

Under source §2.2:

```yaml
labels_missing: ["enhancement"]
```

The create-specific block contains:

```yaml
issue_type: Feature
complexity_field: Medium
classification_missing: []
```

The source contract is satisfied, but the candidate's goal is not. Conversely, including the missing label in `classification_missing` changes the source's definition of that field.

**Recommendation:** Narrow the goal to match §2.2. Require all classification failures in human-readable output, missing mode labels in the shared `labels_missing` field, and missing issue-type and Complexity outcomes in the third block. Preserve the existing keys.

---

### F2 — The exact-two-writes constraint contradicts conditional classification and pushback

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Fowler, Nygard, Cockburn, Whittaker  
**Impact:** Mutually incompatible instructions governing externally visible operations.

**Evidence**

- `candidate.md:23` says the skill writes exactly two things besides the issue itself: the issue type and Complexity.
- `candidate.md:34` requires application of an available mode label.
- `candidate.md:47,52–53` requires conditional type selection, conditional field application, non-fatal omissions and the existing pushback comment.
- `source.md:34–41` expressly preserves these conditional operations.
- `src/superclaude/skills/sc-issue-protocol/refs/create.md:65–74` confirms the existing sequence.

**Grading check:** An implementer who follows the stated text as written builds a create operation that writes exactly the issue type and Complexity and nothing else besides the issue, and that operation is wrong because the same plan requires an existing mode label and a conditional pushback comment while permitting either named classification to be skipped.

**Adversarial analysis — divergence attack**

I can break this specification by **a divergence attack**. The invariant at **constraint 23** fails when **neither the wanted issue type nor the Complexity field is available**.

Concrete attack:

1. The repository has no matching issue type.
2. The organization has no Complexity field.
3. The skill creates the issue successfully.
4. Task 2 requires omission of `--type` and omission of the POST.
5. The resulting number of the two named classification writes is zero, not exactly two.

The positive branch is also inconsistent: an available label and a required disagreement comment introduce operations outside the exclusive list.

**Recommendation:** Replace the exact-two-writes assertion with an allowlist of conditional classification operations: at most one mode label and one issue type at creation, and at most one Complexity POST afterward. Explicitly preserve the existing conditional pushback comment.

---

### === ARCHITECTURE AND COMPLIANCE ANALYSIS ===

### F3 — Task 10 cannot preserve claim text and satisfy its API-path acceptance criterion

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Fowler, Newman, Wiegers  
**Impact:** Unpassable acceptance criterion or an unauthorized claim-mode documentation change.

**Evidence**

- `candidate.md:22` requires claim behavior and text to remain unchanged.
- `candidate.md:47` explicitly permits the existing `user` API path.
- `candidate.md:151` allows only `repos/<R>/...` paths and the organization issue-fields read in the entire design document.
- `docs/designs/sc-issue-command.md:157` contains the existing claim lookup `gh api user -q .login`.
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md:27` and `src/superclaude/agents/issue-worker-t3.md:21` confirm that this is an actual claim dependency.

**Grading check:** An implementer who follows the stated text as written builds a design document that retains the required claim lookup `gh api user -q .login`, and that document is wrong because Task 10's acceptance criterion explicitly excludes every API path other than repository paths and the one organization read.

Leaving the claim instruction intact fails Task 10. Removing or changing it violates the claim-preservation constraint.

**Recommendation:** Amend Task 10's acceptance criterion to permit `user`, `repos/<R>/...`, and the single T3 create-lookup GET exception. Alternatively, scope that acceptance criterion specifically to newly introduced create-mode API paths.

---

### F4 — Task 12 mandates outputs outside the permitted edit locations

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Wiegers, Hightower, Gregory  
**Impact:** The execution plan cannot produce all required deliverables while remaining within its declared scope.

**Evidence**

- `candidate.md:19` restricts edits to four enumerated repository locations.
- `candidate.md:168` requires creation of `./artifacts/owner-manual-check.md` in the plan package.
- `candidate.md:171,173` requires that manual-check file and `./artifacts/t12-checks.log`.
- The supplied package is `/tmp/avo-sb/b1-AST-DE-a1/cand/TASK-WF-design-20261108-041415/`, outside all four permitted repository locations.

**Grading check:** An implementer who follows the stated text as written builds the two required Task 12 artifacts in the plan package, and that result is wrong because the plan's exclusive edit allowlist does not authorize either destination.

This is a scope contradiction, not an objection to producing execution evidence.

**Recommendation:** Add a narrow exception for the two specified package-relative Task 12 artifacts. Keep the existing restrictions on implementation files and `.claude/` source-of-truth handling.

---

### === TESTING AND EXECUTION ANALYSIS ===

### F5 — The prescribed reversion acceptance check cannot establish the proposed additions against the live baseline

**Severity:** MAJOR · **Blocking:** Yes · **Priority:** High  
**Experts:** Crispin, Gregory, Adzic, Whittaker  
**Impact:** An acceptance gate cannot distinguish the proposed classification behavior from the checkout before the plan is executed.

**Evidence**

| Candidate instruction | Existing checkout |
|---|---|
| Task 3: add the third YAML block | Already present at `SKILL.md:138–144` |
| Task 4: add scout headings | Already present at `templates/scout-report.md:46–55` |
| Task 4: add the issue-type row and change Complexity values | Already present at `templates/flags-decision.md:10–11` |
| Task 4: change the review comment to “not reclassified” | Already present at `templates/create-review-comment.md:3` |
| Task 5: extend the T3 lookup | Already present at `agents/issue-worker-t3.md:22,27` |
| Task 7: change `len(blocks) == 2` to three | Already `assert len(blocks) == 3` at `tests/skills/test_issue_protocol.py:549` |
| Task 8: add classification tests | Existing classification tests occupy `tests/skills/test_issue_protocol.py:726–858` |

`candidate.md:25` requires the live files to be re-read, but `candidate.md:126` still requires reverting **any** of Tasks 1–5 to turn at least one new test red.

**Grading check:** An implementer who follows the stated text as written builds tests asserting the Task 4 scout headings, flags values and review-comment wording, and those tests are wrong as evidence for Task 8's reversion check because restoring the supplied pre-task templates retains every one of those required additions.

**Adversarial analysis — sequence attack**

I can break this specification by **a sequence attack**. The invariant at **Task 8, acceptance criterion 2** fails when **Task 4 is executed against the supplied checkout and then reverted to its actual starting state**.

Concrete attack:

1. Read the current three templates.
2. Verify that all Task 4 additions already exist.
3. Add tests for those additions.
4. Restore the templates from the pre-execution checkout.
5. The newly asserted behavior remains present; the tests stay green.

The existing `test_t3_lookup_scout_template_and_flags_cover_issue_types_and_the_complexity_field` was independently invoked and passed against that starting state.

**Recommendation:** Reconcile the plan with the live baseline before execution. Treat already-satisfied changes as verification rather than mandatory rewrites. Replace the historical reversion requirement with a targeted mutation check that removes or corrupts each required behavior in a scratch copy and demonstrates the corresponding test failure. Preserve existing tests and count genuinely new coverage against the live baseline.

## 5. Follow-up candidates

These findings are **non-blocking** under the requested grading rules. They do not enter the Reviser brief.

### F6 — The verification plan omits the exact-line GitHub write audit

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Crispin, Fowler, Hightower  
**Impact:** A protocol wording change can pass the named checks while breaking another repository test suite.

`tests/skills/test_worker_contract.py:1981–2016` uses the complete stripped instruction line as part of each audit key. Its classification table at lines 3094–3165 includes nine live issue-field-related lines across the T3 worker, skill, create reference and labels reference.

The tests at lines 3169–3178 reject both missing and stale classifications.

Tasks 1–5 direct edits to precisely these locations, but Task 12 does not name the write-audit tests or their classification table. The current audit passes. A rewrite that changes a pinned line without synchronizing its key will invalidate it.

**Why Medium:** The candidate does not require every pinned line to change, and the existing wording already satisfies several proposed rules. Failure depends on the resulting edits.

**Recommendation:** Include the write-verb audit tests in verification and preserve or update the corresponding classification entries whenever a pinned line changes.

---

### F7 — The organization-path scanner's negative example does not cover extended allowed paths

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Whittaker, Crispin, Newman  
**Impact:** A regression in the exact organization endpoint boundary can escape the proposed test strategy.

Task 8 requires exact endpoint equality and a negative fixture for a different organization. The live helper removes occurrences of the allowed endpoint before searching for disallowed paths:

`tests/skills/test_issue_protocol.py:729–744`.

An offline invocation produced:

| Input | Reported unauthorized paths |
|---|---|
| `orgs/other/issue-fields` | `["orgs/other/issue-fields"]` |
| `orgs/<owner>/issue-fields/extra` | `[]` |
| `orgs/<owner of R>/issue-fields/123` | `[]` |

**Adversarial analysis — sentinel collision attack**

I can break this specification by **a sentinel collision attack**. The invariant at **Task 8's exact organization-path test** fails when **an unauthorized path begins with the entire permitted path**.

Concrete attack: the scanner removes the authorized prefix, leaving `/123`; the remaining expression contains no `orgs/` prefix, so the scanner reports no violation.

**Why Medium:** This is a demonstrated defect in the existing static helper, not evidence that the candidate directs the runtime worker to access an unauthorized endpoint. The candidate requires equality but does not expressly require preserving the defective implementation.

**Recommendation:** Extract complete endpoint tokens before comparing them with the allowed set. Include negative fixtures for suffixes alongside the different-owner fixture.

---

### F8 — A pushback STOP can bypass accumulated classification reporting

**Severity:** MAJOR · **Grade:** Medium · **Priority:** Medium  
**Experts:** Nygard, Hohpe, Adzic  
**Impact:** An issue can exist with unapplied classifications while the user receives only the later failure information.

Task 2 orders the pushback comment before final output and preserves `E-POST-FAILED`. The goal requires every missing classification to be listed. Source §2.1 and `refs/create.md:69–74` preserve that ordering.

Consider the following sequence:

1. Issue creation succeeds.
2. Type read-back discovers a silent drop.
3. Complexity POST returns 403.
4. A required disagreement comment fails.
5. The run stops with `E-POST-FAILED`.

The plan does not explicitly say whether accumulated human-readable classification failures must be emitted on that STOP path. The existing skill requires a return contract after a STOP, but that does not by itself settle the ordering of the separate human-readable output.

**Why Medium:** A compliant implementation can emit those diagnostics while handling the STOP. The wrong outcome requires choosing the less favorable interpretation.

**Recommendation:** Specify that a post-creation STOP preserves the issue URL, directory and all classification outcomes collected before the STOP, alongside the existing error code and return contract.

## 6. Quality assessment and panel consensus

| Dimension | Score / 10 | Assessment |
|---|---:|---|
| Clarity | 8 | Explicit mappings, file locations and expected commands make the main change understandable. |
| Completeness | 7 | The major paths are covered, but execution dependencies and combined failure reporting need attention. |
| Testability | 6 | Strong exact-key assertions, undermined by the stale reversion baseline and omitted audit dependency. |
| Consistency | 5 | Contradictory requirements affect the contract, write scope, API-path policy and artifact locations. |
| **Overall** | **6.5** | The design direction is sound, but the plan is not executable as written without resolving conflicting instructions. |

### Consensus

- Keep the Q7 issue-type precedence. A bug in `tests` remains Bug.
- Keep the Q8 depth mapping and case-insensitive option matching.
- Preserve the explicit repository targeting, read-only worker boundary and POST-only field update.
- Preserve the existing classification behavior already present in the supplied checkout rather than treating every historical change as new work.
- Keep live GitHub verification under owner control. Local CLI help and static tests do not demonstrate a successful field write or silent-drop behavior.

No alternative classification scheme is required to resolve the blocking findings.

## 7. Reviser brief

**Blocking finding IDs: F1, F2, F3, F4, F5.**

Repair only the following named defects:

| ID | Permitted revision |
|---|---|
| F1 | Align the goal and return-contract instructions with the shared-label and create-specific classification split in source §2.2. |
| F2 | Narrow the exact-write constraint to the conditional operations actually allowed, preserving pushback behavior. |
| F3 | Reconcile Task 10's API-path acceptance criterion with the unchanged authenticated-user claim lookup. |
| F4 | Authorize the two required package-relative verification artifacts without widening implementation scope. |
| F5 | Reconcile Tasks 1–8 with the actual checkout and replace the unworkable historical reversion check with a demonstrable behavior-removal check. |

Revise only text named by these blocking findings. Prefer deletion or narrowing over additions. Add no rule, mechanism or section that a listed finding does not call for. Cite its finding ID on every added paragraph or table.

Report the candidate's byte size before and after revision and the bytes added and deleted per finding ID. End the revision output with a `fixmap-v1` block containing one JSON object per blocking ID. Each applied entry must identify the changed hunk in its one-sentence reason. Each rejected entry must use action `rejected` and a reason beginning with `declined <id>` explaining why.

Leave Medium and minor findings unchanged during the blocking revision. Return the revised candidate once, without awarding it a PASS.

## Findings block

```findings-v1
{"id":"F1","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"lists every classification it could not set in its final output and in a third return-contract block","anchor2":"Source sections: decisions Q4, Q6; specification 2.2, 2.3, 2.5.","refs":["Goal","Task 3","source §2.2","source Q6"],"claim":"The goal requires missing mode labels in the third block while the incorporated return contract assigns them to the shared labels_missing field and reserves classification_missing for not-set lines."}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"It writes exactly two things to a created issue besides the issue itself: the issue type (through `gh issue create --type`) and the Complexity field value (through one POST).","anchor2":"mode label only; `--type` when listed; `gh issue create` and the rename; type read-back; field POST and read-back; pushback comment","refs":["Constraints","Task 1","Task 2","source §2.1","source §2.5"],"claim":"The exact-two-writes restriction excludes required label and pushback operations and contradicts valid runs that skip unavailable issue types or field writes."}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"Every `gh api` path in the file spells `repos/<R>/...` except the one documented `orgs/<owner of R>/issue-fields` read.","anchor2":"`--claim` behaviour and text stay unchanged, including its two-block part of the return contract.","refs":["Constraints","Task 2","Task 10 acceptance criterion 3","source §2.3","docs/designs/sc-issue-command.md:157"],"claim":"Preserving the existing claim-mode gh api user lookup makes Task 10's repository-or-organization-only path acceptance check fail."}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"contradiction","anchor":"Edit only under `src/superclaude/`, `tests/`, `docs/` and `plugins/superclaude/skills/sc-recommend/refs/`.","anchor2":"Then write `./artifacts/owner-manual-check.md` in this package.","refs":["Constraints","Task 12","Task 12 acceptance criteria 1 and 3"],"claim":"The required package-relative owner check and verification log cannot be written within the exclusive edit allowlist."}
{"id":"F5","severity":"MAJOR","blocking":true,"category":"unpassable-check","anchor":"Reverting any one of Tasks 1 to 5 in a scratch copy would turn at least one new test red: each new test asserts on the text that task adds.","anchor2":"Line numbers named in tasks come from the issue analysis on commit `1aa2e5c3` and must be re-read in the live file before each edit.","refs":["Task 4","Task 7","Task 8 acceptance criterion 2","tests/skills/test_issue_protocol.py:545-579","tests/skills/test_issue_protocol.py:812-820"],"claim":"Restoring the supplied pre-task templates retains all prescribed Task 4 additions, so tests for those additions cannot demonstrate the required red-on-reversion result."}
{"id":"F6","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"Run `make sync-dev`, then `make verify-sync`, `make lint` and `uv run pytest tests/skills/test_issue_protocol.py -v`","refs":["Tasks 1-5","Task 12","tests/skills/test_worker_contract.py:1981-2016","tests/skills/test_worker_contract.py:3094-3178"],"claim":"Rewording a pinned GitHub API instruction can invalidate the existing exact-line write audit without being detected by the named final checks."}
{"id":"F7","severity":"MAJOR","blocking":false,"category":"other","anchor":"that feeds the `orgs/` scanner a text with `orgs/other/issue-fields` and expects it to be reported.","refs":["Task 8","source Q4","tests/skills/test_issue_protocol.py:729-761"],"claim":"The named negative example does not expose the existing scanner's demonstrated acceptance of unauthorized suffixes on an allowed organization endpoint."}
{"id":"F8","severity":"MAJOR","blocking":false,"category":"missing-requirement","anchor":"pushback comment; final output with every `not applied` and `not set` line","refs":["Goal","Task 2","Task 3","source §2.1","source §2.2"],"claim":"A pushback-comment STOP can bypass accumulated human-readable classification diagnostics unless the post-creation failure path preserves them explicitly."}
```

verdict: FAIL