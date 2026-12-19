# Diff analysis: reviewer-1 card (analyzer, sonnet) vs reviewer-2 card (qa, haiku)

Mode A, 2 variants, blind. Subject: the W9 plan `TASK-WF-planWorkPackageW-20261201-004017.md`.

## Structural differences

| ID | Difference | Severity |
|---|---|---|
| S-001 | V1 uses the requested block format with Medium/Note grades; V2 uses its own table text, "Blocking (Decision)" in prose and MEDIUM in the table (orchestrator note, card line 5) | Low |
| S-002 | V1 lists 3 findings plus 9 "checked" lines; V2 lists 2 findings plus an adherence summary | Low |

## Content differences (shared and split points)

| ID | Point | V1 | V2 | Taxonomy |
|---|---|---|---|---|
| C-001 | Task 2 (and Task 1) per-task `git diff` acceptance line is cumulative | Medium: "nothing named rests on it", executor can read it as the increment | Blocking (Decision) in prose, MEDIUM in table: the check cannot pass as written | L3 (acceptance guard) |
| C-002 | Tasks 4 to 6 name no test functions behind `-k` selectors | Medium: a differently named test selects 0 and pytest exits 5 | Not a defect: "selectors can be satisfied by naming the tests accordingly" | L2 |
| C-003 | Task 6 "the same run proves the S13 edit left both rules intact" | Not raised; V1 lists the pins as existing and fine | Blocking (Decision) in prose: phrase checks do not prove byte-for-byte preservation | L3 |
| C-004 | S13 row names `cap_reached` which no code prints yet (inert until W8) | Note, plan already states it | Not raised (INF-005 treated as adherent) | L1 |
| C-005 | Verification depth | Read all cited ranges, real helpers; did not read the whole 3,800-line module (0.8) | No commands run; 0.91 | L1 |

## Contradictions

| ID | Claims |
|---|---|
| X-001 | C-001 grade: V1 "Medium, nothing named rests on it" vs V2 "Blocking, acceptance check cannot pass". Falsifiable by the grading rule: an acceptance line that cannot be met as written is Decision-class. |
| X-002 | C-002: V1 says unnamed tests can break the `-k` acceptance run; V2 says it is satisfiable. Both can be true: satisfiable only if the executor picks matching names. |

## Shared assumptions

| ID | Assumption | Class |
|---|---|---|
| A-001 | The plan is executed without a commit between tasks (Constraints line 19: no commit) | STATED |
| A-002 | The S13 row text, insertion points and RULE_PHRASES mechanics are correct | STATED (both verified, V1 in more detail) |
| A-003 | A one-line paragraph at WC-16 stays one line during the edit | UNSTATED (T1 card lead, neither reviewer tested it) |

## Unique contributions

| ID | Variant | Contribution | Value |
|---|---|---|---|
| U-001 | V1 | Verified S12 at line 133, blank 134, `**Answers and acks.**` 135, header 119 | Medium |
| U-002 | V1 | `-k liveness-cap-row` selects exactly two tests; other RULE_PHRASES uses unaffected | Medium |
| U-003 | V1 | Forbidden-word list of Task 6 does not occur in the S13 Response cell | Low |
| U-004 | V2 | Phrase checks (`_check_rule`, lines 856-867) are substring and placement checks, so "proves intact" overclaims | High |
| U-005 | V2 | Fix: add a baseline comparison of protected lines and of the launch-guard file | Medium |
