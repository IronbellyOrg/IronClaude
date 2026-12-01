# Round 1: advocate for variant 1

## Position summary

Variant 1 supplies an essential clock-start finding and better separates proven failures from imagined implementation failures. The plan still fails: retain its sound blockers, accept variant 2's stronger discoveries, and narrow unsupported claims rather than defending either card wholesale.

Citation keys resolve to repository-relative paths: P = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/TASK-WF-designSpec-20261128-231131.md`; S = `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/source.md`; R = `.dev/brainstorms/20261128-211731-claim-estimate-evidence/merged-requirements.md`. Absolute repository root: `/home/coder/workspaces/worktrees/IronClaude/issue-721`.

## Steelman of variant 2

Variant 2 traces how omissions reach the owner's decision rather than merely counting missing words. Its strongest cases are the prematurely required manifest, the forbidden fixed floor, and approval without an identified proposal version. It also correctly notices that the registry-to-record contract and dataset-wide classification test are not established. Its wider review usefully finds operational ambiguities, while respecting deliberate later-phase deferral.

## Strengths of variant 1

1. **Clock inputs are missing in substance.** P:67 acquires PR merge data and changed paths, not first-commit times; P:125 explicitly says "Nothing is added to the dataset by this task" for watcher/worker sources. P:115 clips intervals to "the record's start and end" rather than revising the start. R:159 requires the "first transcript event" and "first commit" fallback. Following the plan can exclude earlier planning and misstate durations. This is Blocking (Missing), not merely a request for extra adapters; S:201 requires the clock and transcript adapter.
2. **The scope check is a wrong acceptance check.** P:189 uses "`git diff --name-only`"; that does not enumerate newly untracked files. The affected check is accepting the no-product-change boundary in P:20. Blocking (Decision) names the consequence more accurately than calling an existing but ineffective check absent. Variant 1 already says to "record pre-existing untracked inputs separately" (variant-1-original.md:14), so variant 2's baseline fix is useful detail, not a new rebuttal.
3. **Resume is not required.** P:67 requires bounded retries and abort; R:169 likewise says "exhaustion aborts publication". Neither requires resuming a partial acquisition. Variant 1 correctly rejects that invented obligation.
4. **Table reproducibility is independently missing.** P:94 names only dataset, rejects and manifest outputs. S:202 requires "Rebuild twice, byte-identical" for the distribution deliverable. Both cards correctly block this missing acceptance test.

## Weaknesses of variant 2

1. **Unused edit history does not prove a wrong estimate.** R:159 explicitly says re-claimed hours "belongs to its last edit". P:80 uses the comment's estimate and flags edits. Replacing it with the original version, as variant 2 suggests, can contradict that rule. Historical replay reconstruction is later-phase work (P:19). Capturing unused history is not itself a required-behaviour defect.
2. **Two classifiers are possible, not inevitable.** P:137 says structural rows "are added when" the registry exists; P:154 explicitly reruns the table. Neither orders a duplicate classifier or an unconditional import of a nonexistent module. Variant 1 correctly rejects that certainty. However, S:65 requires populated `subsystems` with a registry, and R:542 requires a dataset-wide test. Those concrete gaps warrant Blocking (Missing), even though I reject variant 2's speculative failure mechanism.
3. **A potential hook rewrite is not an observed hash break.** The hook configuration establishes an operational concern, not that captured JSON lacks its final newline or exceeds the size cap. Keep those questions unverified; do not present corruption as established.
4. **Its broader coverage does not replace a binary verdict.** Variant 2 has blockers but no explicit overall FAIL. Variant 1 makes that disposition clear. This is a Note, not another plan blocker.

## Per-point positions

The evidence column uses the fully resolved citation keys above. For assumptions and size differences, “not a defect” means they are not independent findings. “Right card” identifies the stronger account, not agreement with every sentence or its original grade.

| point | right card | final grade | confidence | evidence path:line |
|---|---|---|---|---|
| S-001 | both | not a defect | 100% | variant-1-original.md:12; variant-2-original.md:12, finding count is not quality |
| S-002 | V1 | Note | 100% | variant-1-original.md:26, explicit “FAIL”; variant-2-original.md:30, no binary verdict |
| C-001 | V1 | Blocking (Decision) | 99% | P:189 “git diff --name-only”; P:20 no product changes |
| C-002 | both | Blocking (Missing) | 99% | P:94 dataset outputs only; S:202 “Rebuild twice, byte-identical” |
| C-003 | both | Blocking (Missing) | 95% | P:190 approval requested; S:203 “pull request and the story file”; R:615 “proposal version” |
| C-004 | V1 | Blocking (Missing) | 97% | P:67, P:115, P:125 “Nothing is added”; R:159 earliest event and commit fallback; S:201 clock required |
| C-005 | V2 | Blocking (Decision) | 98% | P:38 “A later tool”; P:91 manifest creation; /home/coder/.claude/skills/sc-implement-protocol/refs/qa.md:27 “produced diff” |
| C-006 | V2 | Blocking (Decision) | 99% | P:163, P:177 “n under 10”; P:25 no owner value chosen; R:631 fixed 10 withdrawn; S:87 owner values |
| C-007 | both | Medium | 94% | P:104 issue-number-only attribution; P:109 counts per repository; S:65 repository-qualified key |
| C-008 | both | Medium | 92% | P:60 excludes zero-hit repositories; P:61 tests no known positive; actual indexing unverified |
| C-009 | both | Medium | 90% | P:123 “Task 3”; P:125 “issues in the dataset”; source-order execution currently masks omission |
| C-010 | V2 | Medium | 93% | P:56 writes snapshot folder; P:91 computes identity later |
| C-011 | V2 | Medium | 88% | P:91 source hashes; P:104 local intervals; P:115 adapter consumption, pinning handoff unspecified |
| C-012 | V2 | Medium | 89% | P:33 merge rule lacks illustration label; R:630 primary end remains an owner choice |
| C-013 | V2 | Medium | 94% | P:71 finite blacklist is an incomplete read-only test; P:22 still forbids all writes; no actual unsafe request established |
| C-014 | neither | not a defect | 95% | R:159 re-claimed hours belong to last edit; P:80 flags edits; P:19 replay deferred |
| C-015 | neither | not a defect | 78% | .pre-commit-config.yaml:17, :31 establishes hooks/cap; P:70 requires matching hashes; violating output not demonstrated |
| C-016 | V2 | Blocking (Missing) | 95% | R:537 requires “dataset header”; P:91 lists policy hash, not actual gap rule/thresholds |
| C-017 | V2 | Medium | 94% | P:22 allows only two repository forms; P:56 organisation listing and P:67 GraphQL do not fit |
| C-018 | V1 | Note | 92% | /home/coder/.claude/skills/sc-reflect-protocol/SKILL.md:582 writes tracked docs; P:20 excludes docs; surrounding review, not a product task |
| C-019 | both | Note | 95% | P:19 deliberately defers P1-P3; S:27 wants whole-design planning; clarify matrix phase, do not demand deferred implementation |
| X-001 | V2 | Blocking (Missing) | 94% | S:65 “subsystems (from the registry...)”; R:542 dataset-wide test; P:151 lacks that test; P:154 reruns table only |
| X-002 | V2 | Medium | 93% | S:201 names tests/estimate; P:20 prohibits it; P:21 supplies explicit test run, so tests are not absent in substance |
| X-003 | V1 | not a defect | 99% | P:67 bounded abort; R:169 bounded abort; no resume obligation |
| A-001 | both | not a defect | 99% | S:6 input points to requirements; S:14 “turns the merged requirements”; P:184 explicitly consumes owner decisions |
| A-002 | neither | not a defect | 95% | S:201-203 binds substantive outputs; P:21 preserves tests but changes location; grade by consequence |
| A-003 | both | not a defect | 99% | /home/coder/.claude/skills/sc-implement-protocol/SKILL.md:110 “sequential in source order”; refs/qa.md:27 task's produced diff |

## Shared assumptions

- **A-001: ACCEPT.** The requirements are incorporated, not a free-floating untracked authority: S:6 names the input, S:14 derives this design from it, and S:238 maps the dataset requirements. Tracking status does not erase a source's contract. Design refinements take precedence where explicit.
- **A-002: QUALIFY.** The build table binds the phase's substantive deliverables and approval record. A changed fixture directory with an explicit runnable test command is not an absent test deliverable. It is a real integration departure, hence Medium, not Blocking (Missing).
- **A-003: ACCEPT.** The live executor says source order, not arbitrary dependency scheduling, and reviews each task's own changed files. The premature manifest acceptance therefore blocks Task 1. The missing Task 9 dependency is latent, not proof this executor actually runs it too early.

## Concessions

1. Variant 2 is right about Task 1's impossible acceptance timing: P:38 requires a later manifest before the task can pass. Move that check to the builder task.
2. Variant 2 is right about hard-coded thin labels: P:163 and P:177 say “under 10,” while P:137 says floors are “illustration only.” Those labels feed P:188's proposal; correcting them changes a named acceptance check.
3. Variant 1 overstates missing approval: P:19 already requires “the approval recorded.” The narrower missing elements are the version and the two required recording destinations, not the existence of the gate. Likewise, I withdraw variant 1's Blocking test-location grade.
4. Variant 1's classifier grade is too low for the explicit missing record/test contract, even though its caution about invented import failures is sound. The dataset-header requirement also deserves Blocking (Missing), above variant 2's Medium, because a named required content item is absent.

No live GitHub behaviour, transcript retention, actual hook rewrites or test runs were checked. Only the assigned debate statement was changed.
