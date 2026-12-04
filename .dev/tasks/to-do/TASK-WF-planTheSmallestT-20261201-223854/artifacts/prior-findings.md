```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.64
citations_total: 25
citations_revalidated: 25
citations_dropped: 0
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

# Detached-output regression plan review

## Summary
Review verdict: FAIL. The merged review retains three blocking findings: an unspecified negative-control mechanism, an incorrect shared-stub identity oracle, and a tmux child-environment isolation gap. This is an advisory review of the proposed plan, not evidence that the product still loses output.

The nested comparison completed with status partial: agreement score 21/24 (0.875), but three HIGH invariant concerns prevented convergence. The judge recorded dissent on the negative-control and path-wording grades. No missing result was replaced with invented agreement. See ./nested/adversarial-1/merged-review.md and its adversarial/merged-verdict.yaml; the three calibrated source cards and all debate/scoring records remain on disk.

Plan alias below: .dev/tasks/to-do/TASK-WF-planTheSmallestT-20261201-205751/TASK-WF-planTheSmallestT-20261201-205751.md. The only proposed product-facing delivery file is tests/swarm/test_tmux_detached.py.

## Coverage matrix
The deterministic word-overlap check found 8 matches among 12 inferred requirements (0.6667). There are no explicit requirement IDs, so parsed-only coverage is null. Two matches are weak word overlaps; four unmatched rows are kept as unmatched, even where plan Constraints cover their meaning. Full extraction and ratios: ./artifacts/coverage-map.yaml. This sparse-label result triggered the multi-reviewer pass, not an automatic finding that the plan omits four requirements.

| Requirement | Matched task | Matching method | Additional coverage context |
|---|---|---|---|
| INF-001, smallest test-only delivery | none | none | Goal and Constraints; final test-only diff review |
| INF-002, live issue and fresh tracked code | none | none | Constraints |
| INF-003, reuse existing tests/helpers | Task 1 | containment | Task 2 also reuses helper |
| INF-004, actual emitted child subprocess | Task 1 | containment | Unmodified argv and captured cwd |
| INF-005, full bundle locations/contents/identity | Task 1 | containment | Shared assertions |
| INF-006, path/override/marker settings | Task 1 | containment | Eight combinations |
| INF-007, guarded real tmux | Task 2 | containment | Existing guards retained |
| INF-008, confirm product already fixed | none | none | Static confirmation in Constraints; future tests against unchanged product |
| INF-009, no new product change | Task 1 | containment, weak | Stronger substantive coverage in Constraints |
| INF-010, no historical inputs | none | none | Constraints |
| INF-011, related tests | Task 1 | containment, weak | Both tasks name real related suites |
| INF-012, independent final review | Task 2 | containment | Executor-owned final review |

## Inferred requirements (Pass 2)
All quotes below are literal spans from .dev/tasks/to-do/TASK-WF-planTheSmallestT-20261201-205751/source.md:1, read in full. The synthetic IDs identify extraction rows, not extra requirements.

| Inferred ID | Verbatim quote | Citation | Match result |
|---|---|---|---|
| INF-001 | Plan the smallest test-only delivery for IronClaude issue555 | source.md:1 | none |
| INF-002 | from the live issue/acceptance comment and this fresh checkout's tracked code | source.md:1 | none |
| INF-003 | Reuse existing swarm detached-child tests and helpers. | source.md:1 | Task 1 |
| INF-004 | Execute the real emitted child argv in subprocess coverage | source.md:1 | Task 1 |
| INF-005 | assert the complete result bundle's locations, contents, identities and absence of misplaced output | source.md:1 | Task 1 |
| INF-006 | including applicable path/override/completion-marker cases | source.md:1 | Task 1 |
| INF-007 | Preserve existing guarded real-tmux coverage where relevant. | source.md:1 | Task 2 |
| INF-008 | Confirm the product defect is already fixed | source.md:1 | none |
| INF-009 | no new product change | source.md:1 | Task 1, weak lexical match |
| INF-010 | No old worktree, archive, old scripts or migrated artifacts as inputs. | source.md:1 | none |
| INF-011 | Plan related tests | source.md:1 | Task 1, weak lexical match |
| INF-012 | independent final review | source.md:1 | Task 2 |

POSTSCRIPT: The independent evidence validator re-read all twelve quotes and the thirteen grouped source-range citations. No row was dropped; union coverage stays 8/12 and the four unmatched IDs stay unchanged. Citation-only status is success, but overall reflection status stays partial because the nested comparison did not converge. See ./evidence-validation.md for exact checked ranges, bookkeeping corrections and unexecuted runtime scope.

## Deviations
| Finding | Grade | Affected action and evidence | Required disposition |
|---|---|---|---|
| B-1, negative-control check | Blocking (Decision), label HIGH | Plan:43 requires the removed-output regression to fail but names no in-scope reproduction method; plan:19,21 forbid product edits and plan:31 requires unmodified positive child argv. A separate process is launched at src/superclaude/cli/swarm/commands.py:1347-1361. | Narrow the check to assertion sensitivity with a test-owned missing-artifact control, or explicitly name a permitted test-only reproduction. Never mutate product code, even transiently. All advocates graded Medium; the comparison judge retained Blocking with recorded dissent. |
| B-2, shared-stub identity oracle | Blocking (Decision), label MEDIUM | Plan:33 and :40 derive expected per-worker identities from all fixture model names. src/superclaude/cli/swarm/commands.py:598,720-723 selects one shared first-model stub; transports/stub.py:143-145 stamps that identity. Worker indices vary, not the stub model. | Require distinct indices and the actual shared stub identity; compare spec echoes against the fixture list and verify the complete merged result. No product routing change. |
| M-1, tmux environment boundary | Blocking (Safety), label MEDIUM, OPEN | Plan:22,51 promises a minimal credential-free child. src/superclaude/cli/swarm/tmux.py:169-174 and commands.py:1361 use the default server; tests/swarm/test_tmux_detached.py:352-357 copies the parent environment and :379,396-398 uses the default server for waiting/cleanup. Documented tmux server environment can defeat the minimal client environment. No actual host server or credentials were inspected. | Name a test-private server mechanism and an acceptance check proving the child environment is minimal, routing launch, wait and cleanup to that same namespace. The documented TMUX_TMPDIR direction remains unproven at runtime; a host probe would not close the boundary. |

Follow-up candidates (not repaired): M-2 is the ambiguity in "target/spec paths absolute" at plan:31,36; M-3 is the literal reading of preserving the existing same-directory override cases versus the new eight-case matrix at plan:31,42 and tests/swarm/test_tmux_detached.py:268,302,305. Both were graded Medium by the comparison judge. Four Notes cover implicit product-fixed confirmation, relative snapshot spelling, captured relative cwd and direct-subprocess versus tmux environment scope. They do not trigger a fix pass. No GitHub issue is opened in unattended mode.

## Review scope and limits
This is a planning review, not a product execution result. Reviewers inspected the two proposed tasks, all request sentences, current detached launch and test paths, stub worker identity handling, output schemas and tmux isolation assumptions. No product tests, installs, dependency sync, hooks, Git writes or GitHub writes ran. No old worktree or its local evidence was opened. The live issue/acceptance comment was read by the parent planning session; native reviewers used the source snapshot and current tracked code rather than treating earlier runtime claims as new proof.

Three requested reviewer classes were sonnet, haiku and opus; their actual resolved identities and the executor's class were not established. Calibration used opus fallback because all three available classes were already in the reviewer set, so calibration diversity is degraded. The ensemble is single-vendor. These limits weaken independence claims; they do not authorize skipping source checks or passing an open blocker. No environment secrets or existing tmux server credentials were inspected.

## Inferred-claim audit
Non-load-bearing inferred report claims: 0. Requirement extraction is inference-assisted but every extracted requirement is quote-pinned to source.md:1 and is checked separately by the evidence validator. Runtime behavior, actual model identity and this host's tmux/credential state are not claimed verified.

## Recommendations
Repair only B-1, B-2 and M-1 on a private plan copy through workflow's bounded repair route, then re-review changed lines plus prior blockers. Target: the plan alias above. Verifier: a fresh independent read must find a feasible test-only negative check, the correct shared-stub identity expectations, and explicit test-private tmux isolation with an acceptance check. No product test, product patch or implementation handoff is authorized by this planning review. Medium and Note findings stay as recorded follow-up candidates.
