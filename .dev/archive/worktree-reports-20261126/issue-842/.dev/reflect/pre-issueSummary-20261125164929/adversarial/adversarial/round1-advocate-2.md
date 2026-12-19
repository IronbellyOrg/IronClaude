# Round 1 Advocate Statement: Variant 2 (qa card, FAIL)

Persisted by the orchestrator from the agent's reply (agent adv-r1-v2b, haiku). The reply was truncated by the harness after the Concessions list; the Per-point positions and the A-001 response did not arrive. An earlier run of the same advocate (adv-r1-v2) was also truncated, at its Weaknesses section. Both gaps are carried into Round 2, where advocate 2 is asked to state its per-point positions and its A-001 response again.

## Position summary

Variant 2 is stronger on the central issue: the written scope is correct, but the acceptance checks can pass with unrelated changes present. Its FAIL verdict is defensible as a defect in the completion checks, not as evidence that the plan authorizes extra work.

## Steelman of Variant 1

Variant 1 correctly reads the entire plan, not just its acceptance bullets. The Constraints section says "Create only" the scratch file (plan:19-23); Task 1 also says "Touch no other file" (plan:29-33). A compliant executor therefore has clear instructions to stay within scope. Mandatory task bookkeeping is expressly allowed, and merging is expressly forbidden. These provisions support Variant 1's conclusion that the intended behavior is complete and understandable.

## Strengths claimed

1. Variant 2 tests whether the checks distinguish success from failure. The status criterion excludes changes to source, tests and hooks, but does not exclude unrelated documentation or configuration. The commit criterion excludes two directories, not every unrelated path. A scratch-file commit containing an unrelated documentation change could satisfy the stated commit criterion while violating the required one-file scope. Evidence: plan:33 and plan:44; source.md:11.
2. Its proposed correction preserves the legitimate exception. Variant 2 allows mandatory task bookkeeping rather than demanding a literally one-path working tree. That matches the plan's staging rule. Evidence: variant-2-original.md:10; plan:22.

## Weaknesses identified in Variant 1

1. Clear instructions do not make an incomplete check complete. Variant 1 cites the scope constraint as covered but misses the acceptance-check counterexample. The consequence is concrete: an out-of-scope commit could pass the listed publication check. The correction changes what that check accepts, rather than merely improving wording. Evidence: variant-1-original.md:19; plan:44.
2. Its coverage conclusion is broader than its demonstrated scope checking. File contents, publication and an open pull request are explicitly checked. Exclusive scope is only partly checked.

## Concessions

- Variant 2 must not claim that the plan permits extra changes. The constraint forbids them.
- Its correction should distinguish changes made by this task from pre-existing working-tree changes. A blanket "only these paths may appear in status" rule could reject unrelated existing work without proving this task caused it.
- It cannot independently establish the coverage-matrix omission (QA-2) from the supplied plan and source: the matrix itself is not among the files read. The implementation-worktree instruction is real, but that alone does not prove the matrix omits it. QA-2 remains provisional.
- Variant 1 is stronger on harmless newline precision, pu [TRUNCATED]

## Per-point positions

[NOT RECEIVED: truncated]

## A-001 response

[NOT RECEIVED: truncated]
