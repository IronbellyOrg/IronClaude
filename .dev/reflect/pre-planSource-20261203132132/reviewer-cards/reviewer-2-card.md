persona: qa
model_class: haiku
model: claude-gw-tier2
model_observed: OpenAI GPT (self-reported; exact identifier unavailable)

# Reflect Reviewer — Deviation Findings

**Verdict: FAIL.** The plan has acceptance checks that cannot pass with its stated interfaces, omits required test cases and operator output, and drops two activation safeguards.

**Reviewer persona:** qa
**Grounding root:** `/home/coder/workspaces/worktrees/IronClaude/issue-753`
**Diff scope:** pre-execution plan as written; no implementation diff supplied
**Timestamp:** 2026-12-03
**Total deviations:** 12, including the three confirmed T1 findings.

Citation aliases:
- **plan:** `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/TASK-WF-planSource-20261203-131231.md`
- **spec:** `.dev/tasks/to-do/TASK-WF-planSource-20261203-131231/source.md`
- **matrix:** `.dev/reflect/pre-planSource-20261203132132/coverage-matrix.yaml`

## Verification of T1 findings

| Finding | Verification | Category / severity | Evidence and consequence |
|---|---|---|---|
| F-01 | **CONFIRMED** | Drift / HIGH | **Blocking (Decision):** Task 5 preserves existing failure kinds (`plan:103`), while Tasks 1 and 3 reject them (`plan:25,73`). `src/superclaude/cli/issue_watch/github.py:489-507` returns `timeout`, `transient` and `scope_missing`. Writing the required warning can therefore fail instead of continuing with static approvers. Specify the normalization table, including no-call handling at `:725-747`. |
| F-02 | **CONFIRMED** | Drift / MEDIUM | **Blocking (Decision):** The 120-second acceptance checks (`plan:111,195`; `spec:339`) lack a header-reading path. The planned argv has no header option (`plan:87`); `src/superclaude/cli/issue_watch/github.py:517-535,555-568,743-745` requires included headers to recover that wait. Specify header acquisition, parsing and propagation; do not weaken the required 120-second check. |
| F-03 | **CONFIRMED** | Drift / MEDIUM | **Blocking (Decision):** Task 10's additive audit keys violate the independent schema in `tests/issue_watch/test_no_text.py:73-82,113-118`. Task 4 edits this file only for argv coverage (`plan:85,92`); neither Task 3 nor Task 10 owns its schema update. This breaks the green-suite check (`plan:23`). Assign the mirror-key update explicitly. |

**T1 coverage conclusions: PARTLY.** The parsed-only zero is an ID-matching artifact, not zero implementation coverage. However, semantic completeness is overstated: the matrix omits spans below, falsely maps the shared fixture, and marks partially assigned test requirements as covered.

## New findings — Deviations

| ID | Category | Grade, citations, consequence and suggested fix | Severity |
|---|---|---|---|
| R2-01 | Drift | **Blocking (Decision):** Pre-activation `check-config --roles` is internally inconsistent. Task 12 builds the config-derived policy and snapshot (`plan:221-222`); that policy remains off (`plan:56`), and the builder then makes no read (`plan:104`). It cannot produce the required pre-activation roster/transition report (`spec:388`). Explicitly read with a diagnostic roles-on policy while preserving the configured value and leaving configuration unchanged; test absent/off config plus `--roles`. | MEDIUM |
| R2-02 | Drift | **Blocking (Missing):** Tasks 7 and 8 cite FR-024 but replace or omit its output contract (`plan:137,140,153,156`). The permitted acceptance-wording source, `.dev/issues/753/worker-spec/merged-requirements.md:407-411`, requires `approver_evidence_read_at`, `approver_role_state` and `approver_evidence: verb_snapshot`; neither task supplies that complete contract. Specify and test those fields in both verbs, retaining the design's approved failure-kind vocabulary rather than silently renaming fields. | MEDIUM |
| R2-03 | Drift | **Blocking (Decision):** Task 15's invalid-ID parity check cannot run as described (`plan:268,272`). Scripted claim label events reject those IDs before membership: `src/superclaude/cli/issue_watch/github.py:657-660,845-855`. Task 6 also retains the mover's `actor_id > 0` precondition (`plan:125`), so `None` can raise and zero/negative IDs never yield the demanded verdict. Define separate malformed-read tests and a typed-input test seam for verdict parity; reconcile mover ordering without relaxing production parsers. | HIGH |
| R2-04 | Drift | **Blocking (Missing):** Test ownership is incomplete. Task 5's checks omit explicit 429, timeout, non-JSON, repeated-ID and redirect assertions required by T-FAIL (`spec:339`; `plan:107-113`). Task 9 omits credential-change coverage (`spec:348`; `plan:180`). Tasks 9/15 do not run every parity row in the off configuration (`spec:342`; `plan:176,268`). The shared `role_reply` fixture also has no task (`spec:327`; `plan:100`). Assign these cases and the fixture explicitly; existing generic reader tests do not establish snapshot state/kind results. | MEDIUM |
| R2-05 | Drift | **Blocking (Decision):** Task 6 requires a passing test that the legacy collection mover call authorizes (`plan:130`), but Task 11 removes that call form and requires the suite green without retiring this newly introduced test (`plan:205-210`). Explicitly replace the transitional test with rejection of the removed form. Otherwise both acceptance requirements cannot remain true. | MEDIUM |
| R2-06 | Drift | **Blocking (Decision):** Tasks 12/13 disagree about the shared report's contents (`plan:221-222,237,240-242`). The launch warning is assigned to the command, but first run removes its own warning and expects the helper to return it. Its "only" changes also exclude the helper's new count and unknown-launch lines. Today's config step has no count line: `src/superclaude/cli/issue_watch/first_run.py:230-245`. Give the helper one complete output contract and update first-run acceptance accordingly. | MEDIUM |
| R2-07 | Drift | **Blocking (Safety):** Task 16's activation procedure says to read reports and then enable roles, omitting both the readable-report prerequisite and the owner's intervening chat answer (`spec:388-389`; `plan:282,285`). Following it can widen approval authority without the required acknowledgement. Restore both gates in the procedure and its acceptance checks; the valid-config exit code must remain zero. | HIGH |
| R2-08 | Drift | **Blocking (Missing):** No task adds the roster warning to `status`, although `spec:390` requires that operator surface. Task 10 only writes audit lines (`plan:188-197`); the existing return object has no corresponding warning field at `src/superclaude/cli/issue_watch/cycle.py:1957-1966`. Assign local audit-tail reporting and tests, including the no-candidate failure case. | MEDIUM |
| R2-09 | Drift | **Medium:** The coverage inventory is incomplete and some matches are not ownership evidence. The missing spans below are absent from its quoted requirement units; `matrix:1165-1176` nevertheless marks the unassigned fixture covered, and `matrix:1225-1236,1261-1272,1333-1344` marks the incomplete test assignments covered. Add omitted units and distinguish full from partial coverage before reusing the reported ratio. | MEDIUM |

## Spec spans missing from the matrix

These are inventory omissions, not merely rows already marked unmapped:
- **`spec:389`, first sentence:** the owner reads the report and answers in chat. INF-116 starts at "The agent then sets..." (`matrix:1478-1488`), dropping the authorization prerequisite. See R2-07.
- **`spec:146-165,168-172,191-194`:** frozen membership data structures, field/default contracts and mover-result meaning. The interface inventory jumps from failure mapping to the static-constructor comment (`matrix:456-483`); it does not inventory these contracts. Task 1 substantially covers the membership structures.
- **`spec:271`:** the closed role-rule set `off|on` is absent from the vocabulary rows, despite being implemented by Tasks 1/2.
- **`spec:356-367`:** the concrete actor-table expectations are not individually inventoried; INF-107 quotes only its heading (`matrix:1369-1379`). Inventory the cases, particularly invalid actors and off-mode expectations, rather than treating the heading as proof of complete coverage.

## Acceptance review of all 16 tasks

| Task | Assessment |
|---|---|
| 1 | Observable pure-table checks; no independent defect found. |
| 2 | Observable config/file checks; security refusals remain required. |
| 3 | Schema checks are observable; downstream independent mirror update is F-03. |
| 4 | Existing regression checks are usable; header path requires F-02 correction. |
| 5 | Failure-kind/header contradictions and incomplete test assignment: F-01/F-02, R2-04. |
| 6 | Transitional checks are usable, but must be retired in Task 11; mover ordering conflicts with Task 15. |
| 7 | Budget check is testable with a controlled clock; output contract needs R2-02. |
| 8 | Output contract needs R2-02; also declare Task 7 dependency for its helper (`plan:151,157`). |
| 9 | Cycle checks are observable; off-mode and credential-change coverage remain incomplete. |
| 10 | Audit checks are observable after F-01/F-03; required status reporting is missing. |
| 11 | Transitional-test contradiction: R2-05. |
| 12 | Off-config diagnostic read contradiction: R2-01. |
| 13 | Shared-output and "only changes" contradiction: R2-06. |
| 14 | Generation, no-overwrite and removed-reason checks are concrete and observable. |
| 15 | Invalid-ID end-to-end parity is not executable as specified: R2-03. |
| 16 | Document checks omit activation safeguards: R2-07. |

## Test-ID ownership

- T-ONE -> 15; T-VERDICT -> 1; T-PAR -> 15; T-ROLE -> 5; T-FAIL -> 5 **partial**; T-COST -> 5/9; T-CYCLE -> 9/10; T-OFF -> 9/15 **partial**.
- T-CFG -> 2; T-AUDIT -> 3; T-GEN -> 14; T-CFGCMD -> 12/13; T-ISO/T-REPLAY -> 9 **partial: credential change omitted**; T-ARGV -> 4; T-BOUND -> 1 plus Constraints.
- **T-REL is correctly dropped**, including release participation in T-PAR, under owner decision 5 (`spec:26`; `plan:19`).

## Checked and found sound

- Static-list union, exclusion precedence, launch-account default/opt-ins, and empty-file authorization follow the binding owner decisions.
- The plan does not instruct the executor to make live GitHub calls or change release behavior.
- The fake infrastructure supports deterministic timing: `tests/issue_watch/conftest.py:56-76,95-110` provides an advancing clock and callable replies. Specify their use for `plan:146`; actual sleeping is unnecessary.

## Adherence summary and limits

- Work units audited: **16 task units**; fully adherent in substance: **5**; units requiring correction: **11**.
- Authorized expansion: **0** | Necessary deviation: **0** | Drift: **11 task units** | Regression: **0 established changes**. Finding rows and affected task units are different counts.
- No tests, commands or network calls were run; no files were written. This is a plan audit, not runtime verification.

**Recommended next step:** revise the blocking rows before execution, then re-review the corrected acceptance contracts.

reviewer_model_self_report: OpenAI GPT; exact model identifier unavailable
