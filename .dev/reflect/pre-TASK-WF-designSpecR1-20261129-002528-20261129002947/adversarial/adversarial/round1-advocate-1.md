# Round 1 advocate 1

## Position summary

FAIL. V1 correctly identifies the contradictory negative test as Blocking (Decision) and the missing cross-module check as Blocking (Missing). V2 contributes real omissions, especially the policy-freeze check, invented owner-value requirement and incomplete repository derivation. Its broader card is useful, but several extra findings assume implementation choices the plan does not require.

Citation keys resolve to files under `/home/coder/workspaces/worktrees/IronClaude/issue-721/`: P = `.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-002528/TASK-WF-designSpecR1-20261129-002528.md`; S = its sibling `source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`; Story = `.dev/iterations/iteration-3/stories/721.md`; W = `/home/coder/.claude/skills/sc-implement-protocol/SKILL.md`; M = its `refs/managed-workspace.md`.

## Steelman of variant 2

V2 reads the plan as a sequence of changing files, not merely a list of deliverables. Its strongest argument is that a later hash cannot establish that the original policy survived unchanged: S:268 says "A manifest hash is no proof of order", while P:37 saves only scope baselines and P:99 rejects a missing policy, not an altered one. This required safeguard is absent.

V2 also correctly finds that P:40 requires an illustration for "every owner value", while P:181 requires "no illustration chosen" for acceptance fields. R:625 explicitly says "No value is proposed where the sources proposed none". Correcting this changes Task 1's acceptance check, so it blocks.

## Strengths of variant 1

V1 applies the consequence rule correctly to the negative test. P:155 "lists unmatched paths as `unmapped:<top folder>`", P:158 tests that allowed result, yet P:159 requires "a planted unmapped path makes it fail". S:260 expressly permits "listed as unmapped". This is not merely weak coverage: the named acceptance check requires rejecting compliant classification. Plant an unaccounted path or corrupt its accounting instead.

V1's cross-module finding is more complete. S:268 requires the repository grep over "every module that calls `gh`". P:52 covers only "the module"; P:65 lists survey cases without that check; P:75 tests GET and writes but omits explicit repository naming.

V1 also correctly rejects invented post-archive obligations. P:6 names the package slug; P:192's check concerns the finished task work. M:55 performs final review before M:70 moves the package. No acceptance requires another scope-check run after that move. Likewise P:155's connected registry-and-rebuild work violates no task-size limit.

## Weaknesses of variant 2

The attribution finding is valid but needs narrowing. P:109 already recognizes branches containing `issue-<N>-`; it does not miss every suffixed session. However, repository derivation still requires the component before `issue-<N>` when cwd exists. The supported naming rule is `issue-<N>-<words>` (CLAUDE.md:316). Correct issue attribution by branch cannot repair that repository-resolution gap. S:273 requires repository derivation, so the incomplete rule changes measured coverage.

The rebuild concern is real but overstated as "no input". P:155 explicitly keeps "the first snapshot" and requests a rebuild; P:95 defines acquisition output as the builder's input. P:48 and P:125 expose an unstated transition from finalized inputs back to pending output, not proof that re-acquisition is necessary. Clarify that transition, but the intended preserved input already exists.

Several other findings overreach. P:155 explicitly reads labels "acquired in Task 4"; the classifier can read stored raw labels without adding a dataset field (S:260 permits precisely that source). P:71 already assigns query-text recording to acquisition, so Task 4 can create that part of the manifest before Task 6 completes it. P:84 defines the comparison as acquired closed issues "with a claim comment" against the survey, rather than necessarily comparing search with itself. Search lag is an unverified operational risk, not proof this guard is undefined. Finally S:252 explicitly requires the temporary src-file test, so P:198 is not an unauthorized scope expansion.

## Per-point positions

The evidence column uses the path keys above. "Right card" concerns the conclusion, not identical wording.

| point | right card | final grade | confidence | evidence path:line |
|---|---|---|---|---|
| S-001 | both | not a defect | 100% | Cards' finding counts are descriptive only |
| S-002 | V1 | Note | 99% | V1:18 gives FAIL; V2:27-31 has coverage but no binary verdict |
| C-001 | both | Medium | 96% | P:37 "base-commit"; P:192 tracked diff lacks initial contents |
| C-002 | both | Blocking (Missing) | 99% | S:268 "every module"; P:52,65,75 incomplete checks |
| C-003 | neither | Medium | 80% | P:155 "first snapshot is kept"; P:48,125 pending renamed |
| C-004 | V2 | Blocking (Missing) | 94% | S:268 "no proof of order"; P:37,99 no freeze comparison |
| C-005 | V2 | Blocking (Decision) | 99% | P:40 "every owner value"; P:181 "no illustration chosen"; R:625 |
| C-006 | V2 | Blocking (Decision) | 94% | P:109 branch fallback but exact cwd component; S:273; CLAUDE.md:316 |
| C-007 | V1 | not a defect | 83% | P:71 comments acquired; P:84 "From the raw data", comparison defined |
| C-008 | V1 | not a defect | 92% | P:155 "labels ... acquired in Task 4"; S:260 requires that source |
| C-009 | V1 | not a defect | 84% | P:71 "query text goes into the manifest"; P:76 acquisition output |
| C-010 | V2 | Medium | 86% | P:131 source coverage counts; P:192 coverage required; P:196 allowed sources omit survey |
| C-011 | V2 | Medium | 88% | Story:22 "and the board"; R:107 board UNVERIFIED; P:131 omits it |
| C-012 | V2 | Medium | 85% | P:95 registry hash is identifier input, not listed manifest field; P:192 hashes omit registry |
| C-013 | V1 | not a defect | 97% | S:252 expressly requires "throwaway file under `src/`"; P:198 removes it |
| C-014 | V2 | Note | 94% | S:268; no matching row found by search of coverage-matrix.json for 268/INV-005/proof of order |
| C-015 | both | not a defect | 94% | P:19 deferral; P:155,160 rebuild deliverable present, ambiguity separately C-003 |
| X-001 | V1 | Blocking (Decision) | 100% | P:155,158 permit unmapped accounting; P:159 requires it to fail; S:260 |
| X-002 | V1 | not a defect | 98% | P:6 slug; P:192 scope check; M:55,70 review precedes move |
| X-003 | V1 | not a defect | 98% | P:155,158-162 connected deliverable and checks; no size limit |
| A-001 | both | not a defect | 100% | S:248 "must fix ... must not repeat"; P:15 adopts it |
| A-002 | both | not a defect | 99% | W:110 source order; W:141-149 per-task review; M:55,70 archive after FINAL |
| A-003 | neither | not a defect | 95% | S:6,14 input and requirement inheritance; P:192 direct owner-decision reference |

## Shared assumptions

- A-001: ACCEPT. S:248 explicitly incorporates the earlier findings into this revision's required work, and P:15 accepts that list. Their earlier severity labels do not automatically determine their present grade.
- A-002: ACCEPT. The installed executor specifies source-order execution (W:110), checks each task's acceptance criteria (W:141-149), then performs final review before archive (M:55,70). Post-archive rerunning of the scope checker is not required.
- A-003: QUALIFY. S:6 and S:14 identify the merged requirements as the design's input; P:192 directly incorporates its owner decisions. The owner's board request therefore supplies legitimate coverage context, but neither every story instruction nor every historical discussion automatically becomes a new acceptance check. The board omission supports a Medium follow-up, not an unsupported expansion of the entire P0 contract.

## Concessions

V1 missed three blockers identified by V2: policy-freeze verification, the forced illustration value and repository derivation for suffixed folders. Its narrow card therefore cannot be the complete merged result. V2's source-survey, board and registry-hash observations also deserve retention as Medium findings. The rebuild transition merits clarification, without claiming the preserved raw input is absent.

No acquisition or measurement tools were run. Search-index behavior, actual affected transcript populations and rebuild behavior remain unverified. The initial statement edit was blocked by the freshness hook; reading the statement file resolved it before the edit proceeded.
