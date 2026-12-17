### Variant 2 Advocate (haiku alias, qa) — Round 1

## Position summary

Variant 2 is strongest at checking whether acceptance tests actually enforce the requested behaviour. Its parser finding and missing-start exemption identify real ways to accept an invalid copy. Its no-write finding exposes an unresolved acceptance contradiction, not merely awkward wording. However, Variant 2 is not a complete review: it misses important attachment, source-row and existing-test interactions.

## Steelman

**Variant 1:** Its strongest argument is that evidence must measure the event the plan needs. A worker reporting completion does not measure the coordinator’s later admission. It also traces how a dispatch-specific copy could incorrectly enter the old worktree-based attachment path. Both arguments examine actual behaviour rather than trusting the plan’s stated intent.

**Variant 3:** Its strongest contribution is checking the joins between steps: accepting a copy is insufficient if an earlier unreadable-source row subsequently overrides classification. It also finds an existing phrase assertion that Task 9’s rewrite can break. These are concrete obstacles to the plan’s own promised outcomes.

## Verified points

“Limited” means the underlying concern is right, but not every claim or grade in that card survives verification.

| Point id | What I Read with path:line | Winner variant | Grade |
|---|---|---|---|
| C-001 | `tests/sweep/fixtures/captured-task-list.json:38–40`: worker report and completion differ by 1 ms; neither measures admission. | 1, limited | Blocking (Decision): choosing slack from this gap is unsupported. |
| C-002 | `src/superclaude/cli/sweep/classify.py:676–690`: named-path and worktree fallbacks do not exclude another dispatch’s kept copy. | 1 and 3 | Blocking (Decision): wrong-row attachment. |
| C-003 | `src/superclaude/cli/sweep/probes.py:824–864`: malformed/non-mapping YAML becomes an ordinary record with null status. | 2 | Blocking (Decision): parser success does not establish required validity. |
| C-004 | `src/superclaude/cli/sweep/probes.py:484–491`: non-string timestamps are rejected; receipt serialization remains unspecified. | 1 and 3 | Medium: conditional serialization risk, not an inevitable failure. |
| C-005 | plan:110,128–132: dependency omitted, but Task 6 explicitly stops the whole plan when blocked. | 3, limited | Medium: missing edge; claimed blocked-then-continue failure is not established. |
| C-006 | `tests/skills/test_worker_contract.py:488–496`: existing assertion requires the uninterrupted merge-then-remove phrase. | 3 | Blocking (Missing): Task 9 omits handling an assertion its rewrite can break. |
| C-007 | `probes.py:2039–2052`; `classify.py:930–934,1071–1072`: retained unreadable-source rows override successful classification. | 3 | Blocking (Decision): accepted copy may remain unknown. |
| C-008 | `.dev/issues/954/issue-body.md:69`; `src/superclaude/cli/sweep/commands.py:431–450`: literal no-write acceptance conflicts with actual publication. | 2 | Blocking (Decision): report exception needs explicit resolution. |
| C-009 | `classify.py:359–365`: guard-refused classification bypasses contract status. | 1, limited | Blocking (Decision): source’s failed/blocked prohibition needs reconciliation. |
| C-010 | `src/superclaude/core/WORKER-CONTRACT.md:292`: “without merging” does not mean “without checking.” | none | Note: ambiguity is possible; direct contradiction is unproved. |
| C-011 | `WORKER-CONTRACT.md:367`: “bound to” already exists independently of keeping contracts. | 3 | Medium: weak new-rule test. |
| C-012 | plan:158–160: dependency list omits steps, but prose explicitly requires Tasks 1–9 first. | 3, limited | Note: inconsistent dependency accounting, not missing ordering in substance. |
| C-013 | `source.md:7`: design routing exists outside the matrix’s selected spans. | 2 | Note: record its disposition; do not restart automatically. |
| C-014 | `src/superclaude/cli/sweep/report.py:174–187`: blocked wait age consumes contract mtime, so copy time can change the displayed age. | 1 | Medium: substantive reporting risk, not a demonstrated acceptance blocker. |
| C-015 | `.gitignore:83–85`: comment and negations contain the task-directory text without ignoring it. | 1 and 3 | Note: avoid an incorrect substring test. |
| X-001 | `test_worker_contract.py:494`: the removal phrase is explicitly pinned. | 3 | Blocking (Missing): same omitted test handling as C-006. |
| X-002 | `captured-worker-show-3.json:1–210`: completion and release exist, not an admission timestamp; Variant 1’s worker-report evidence comes from task-list instead. | 3, limited | Note: “never blocked” is unjustified; stopping for evidence is allowed. |
| X-003 | `issue-body.md:46`: only absent end time authorizes skipping, not absent start time. | 2 | Blocking (Decision): changes which copies are accepted, not just their label. |
| X-004 | `classify.py:930–934,1071–1072`: an additional unreadable-source row can defeat the required finished result. | 3 | Blocking (Decision): Variant 2’s “sound” assessment was too broad. |

## Strengths claimed

Variant 2’s QA-3 identifies an actual validation mismatch, stronger than Variant 3’s general normalization concern. QA-2 correctly separates a misleading message from the more important unauthorized exemption. QA-1 refuses to silently reinterpret an explicit acceptance criterion merely because existing code already violates its literal wording.

## Weaknesses identified in other variants

Variant 1 overstates the slack conclusion: a near-simultaneous worker report proves no admission tolerance, but does not prove the executor must choose it. Its “upper bound is an invention” argument also overlooks the full issue’s dispatch-window requirement.

Variant 3 understates QA-2 as wording only. Its Task 6 dependency argument overlooks the explicit whole-plan stop. Its discarded-experiment argument conflates skipping merge with skipping the check.

## Concessions

I withdraw Variant 2’s broad assurance about Task 7 and qualify its Task 5 assurance. Variants 1 and 3 found attachment and classification interactions it missed. Variant 3 also decisively wins the existing-test dispute. Variant 2’s adherence count should not be treated as comprehensive correctness evidence.

## Shared assumptions

- **A-001 — REJECT:** Numeric-order execution is not established by the reviewed plan; dependency edges and explicit stop instructions must stand independently.
- **A-002 — REJECT:** Existing report publication does not authorize an exception to literal no-write acceptance.
- **A-003 — QUALIFY:** Current cited passages were checked, but present agreement cannot establish an unchanged-file history.

No tests, commands or live operations were run. Runtime behaviour remains unverified; the findings concern the plan and inspected source.
