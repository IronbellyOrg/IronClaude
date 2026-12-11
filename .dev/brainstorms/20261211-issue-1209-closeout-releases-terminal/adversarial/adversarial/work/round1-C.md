## Position summary

Variant C is the strongest safety and acceptance-test foundation: it preserves the existing release safeguards, treats missing hand-back evidence as unknown rather than clear, and requires observed proof of Task integrity and lock removal. It is not implementation-ready unchanged: its clearance transport conflict, ambiguous gate precedence and under-specified hand-back transition must be repaired, borrowing A's explicit caller transport and B's small, precisely bounded changes where appropriate.

Evidence labels below name the following fully read inputs; section references use these labels to keep the position table readable.

- A: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-A.md
- B: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-B.md
- C: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/blind/variant-C.md
- D: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/adversarial/adversarial/diff-analysis.md
- Seed: /home/coder/workspaces/worktrees/IronClaude/issue-1209/.dev/brainstorms/20261211-issue-1209-closeout-releases-terminal/seed-brief.md

## Steelman

### Variant A

A's best argument is that safe automation needs an explicit way for the coordinator to convey information closeout cannot infer. Its FR-7 supplies that path with `--keep-terminal`; FR-3 validates actual ISSUE/TASK receipts rather than trusting an isolated success flag. Its paged lookup, exact Dispatch matching, one-release limit, result template example and explicit changes to existing static tests make implementation and review concrete. A also correctly refuses to hide the contradiction between releasing before hand-back and sending the next instruction to the old agent: its Risks section says the PR must surface that tension instead of silently settling it.

That is a strong implementation-oriented proposal. I would retain A's caller-information transport and its precise test-edit inventory, not reject them because they come from another variant.

### Variant B

B's strongest argument is regression containment. The Design stance and FR-1 constrain changes to the already-tested task behavior, while the new terminal step has its own output and exits. B also requires both `reclaimable` and `nextAction.kind=release`, validates Dispatch syntax, distinguishes unsuccessful release from ordinary retention, and preserves the two-item checker. Its source-scan test requiring one release site is a useful protection against accidentally widening authority.

Those are real advantages. Releasing a terminal should not become an excuse to redesign task settlement, introduce new public arguments unnecessarily, or loosen forbidden operations throughout unrelated scripts. B's caution about changing existing behavior is worth adopting even where its safety inputs are incomplete.

## Strengths claimed

1. **C preserves the complete release predicate, not just one convenient state.** C FR-5 requires the bound Run, unique Dispatch, settled state, reclaimable state, release action and absence of active/newer users of the same handle. These are not speculative defenses: /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 expressly requires `runId`, the reclaimable/release pair, no active/newer shared-handle row and no open S14 ask. C FR-3 also preserves the person's keep order. Acceptance should include one negative test per predicate and a target appearing only on a later page. A omits several predicates; B preserves only part of them.

2. **C tests hand-back evidence at the right level.** C FR-3 says `pending` and `unknown` keep; `issue.handback: none` alone does not establish clearance. The latter is verified in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:46: unclear escalations also print `none`. The actual run-note definition is in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461: no unread remaining-sent round and no waiting HANDBACK STOPPED line. C's tests cover both, unknown clearance, flagged audit and required audit not run. This is substantially stronger than testing only a freshly printed ISSUE line.

3. **C makes the Task-order unknown a release gate for the implementation.** C FR-7 says “do not ship an unverified default,” records Task and Dispatch state before/after, and pins the observed behavior in a regression test. Its alternate sequence validates task eligibility before release, then performs final task settlement afterwards. A's FR-6 instead skips its TASK gate if release must move earlier, weakening protection exactly when ordering becomes difficult. B has no TASK gate to preserve. C also explicitly prohibits rewriting a successful release as “kept” merely because the later Task write failed. That separates two independent side effects honestly.

4. **C prevents explicit Dispatch task completion from becoming terminal-release authority.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:1183-1188 gates title-based completion on the issue verdict, but explicit Dispatch completion bypasses that gate. C's opening and FR-2 keep terminal eligibility independent. The script also accepts `failed` as already-final at :1241-1242; C explicitly keeps that case rather than treating finality as success. Its negative test therefore must assert zero release calls even when task settlement itself returns a non-escalated line.

5. **C's release tests verify truth, not a successful command invocation.** C FR-6 requires a fresh read before mutation and a released readback afterwards. Its test plan covers incomplete lists, duplicate rows, absent rows, shared handles, wrong Run, pending release and failed readback. “Exit zero alone is not success” is an appropriate acceptance rule. Pending/unknown results must remain visible even when item settlement is complete; C's result contract states that distinction explicitly.

6. **C gives the lock requirement an observable before/after criterion.** C's Live acceptance paragraph requires the original lock refusal, release, then normal archive/retire checks, retaining Task/Dispatch evidence. Seed Success Criteria requires the absence of the lock refusal, not merely a release call. C also separates unrelated cleanup guards from this criterion. That avoids both false acceptance caused by deleting the lock and false failure caused by some other cleanup restriction. No live acceptance has occurred in this debate.

## Weaknesses identified in other variants

1. **A's release predicate loses existing protections; B's loses fewer but still loses some.** A FR-4 proceeds from `reclaimable` directly to release. B FR-5 checks the release action but does not specify the bound-row Run identity, shared active/newer handle, person's latest keep order or open S14 ask. The stronger predicate is already required by /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461. A happy-path fake with one reclaimable row would miss these regressions. C's identity matrix is the better minimum acceptance surface.

2. **B's one-page lookup cannot prove unique identity or inspect all shared-handle rows.** B FR-4 explicitly uses one unpaged list. D X-007 reports the installed help's 100-row default and cursor continuation; independently, the current contract at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 requires reading to the last page, matching totals and detecting changes while reading. Keeping when a target is off page one is a missed release; releasing without seeing a conflicting later-page handle is the more serious risk. A and C at least require pagination; all need the completeness checks discussed in Concessions.

3. **B's hand-back flags ignore durable round state.** B FR-8 derives `--handback-open` only from `left_open` or a flagged audit. A done rerun can have neither while the run note still contains an unread round or a waiting stop line. A's FR-7 supplies a caller flag for those facts; C FR-3 models unknown evidence safely. B needs that information path before its short interface is acceptable.

4. **A and B do not close the full negative test surface for items and audit.** B has no TASK gate despite Seed Constraints requiring escalated items to keep. A FR-3 rejects missing/escalated/none_found TASK but allows already_failed. Both focus on flagged audit and omit escalated or required-but-not-run audit. /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:26 documents audit escalation and several not_run cases; not all imply safe release. C's more explicit gates should become parameterized negative tests, not merely descriptive prose.

5. **A's alternate order drops a safety gate rather than preserving it.** A FR-6 says gate 5 is skipped when terminal moves before task. That is not equivalent to the default path. B FR-8's text-only reordering similarly does not demonstrate final Task integrity. C's preflight/final-write alternative costs more only if the live observation requires it, and retains the same release eligibility. The acceptance test should fail if any branch releases after failed preflight or leaves the Task reset.

6. **Several apparent precision advantages are not reliable as written.** D X-010 reports B's case-sensitive O9 pin mismatch; X-012 and X-014 report A's incorrect pin inventory and line count; X-013 reports B's unlisted Never-pin break. These are the diff analyst's findings, not tests I ran. A's selective prohibition split is better than B's removal from both shared lists: unrelated scripts should still forbid release. Passing old pins alone is not proof of correct behavior, but a spec that promises unchanged tests must name every intentional change.

7. **A's token precedence and B's retained-code mapping are inconsistent with the intended contracts.** A checks no Dispatch before match differs, whereas /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/refs/result.md:40 gives match differs precedence. B maps `not_done` into not-releasable, even when `left_open` is the cause; A folds unclear into handback-open. The terminal-settlement paragraph at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:461 distinguishes those reasons. C's separate unclear case is better, but still needs a fully ordered decision table.

## Concessions

- **X-015 is C's own unresolved interface conflict.** Requiring the caller to check its run note while forbidding new public arguments does not define how a person-run invocation acquires that note. Defaulting to unknown is safe but may prevent the required release indefinitely. C needs a defined source and transport, an unbound/person-run case and an integration test. A's public keep transport solves more of this problem than C's present prose, although absence of A's keep flag must not itself become proof of clearance. I favor accepting a narrowly specified transport over defending C's no-new-flags constraint.

- **C lacks one ordered gate table.** Its required receipt flags and early no-Dispatch outcome also need reconciliation: a caller without Dispatch should not need fabricated receipts. Argument errors, match mismatch, no Dispatch, missing evidence and operation failure need deterministic precedence and exact-output tests. A/B's structured gate lists are superior presentation for this purpose.

- **C is too compressed about existing test edits and wording.** A's per-file inventory and B's bounded extraction tests are better implementation aids. C's “reconcile” instruction for Post-merge/Never does not establish which pins change; preserving already-compatible sentences is safer than rewriting them. The factual errors D attributes to A/B are not C's errors, but they are a warning against accepting any of our unexecuted test-edit claims.

- **C's release-answer parser is unnecessary unless observation proves it necessary.** A/B correctly use readback as the status authority. A prior released row can mean already gone; a reclaimable row followed by a confirmed released row can mean released even if the release answer is opaque. If an already_released response needs distinguishing after a race, C must first capture the actual schema. No field names should be invented to satisfy the output design.

- **C's kept status can misdescribe an unknown operation.** Its own FR-7 says a completed release must not be rewritten as kept, yet FR-8 puts unknown/failure into kept details. B's explicit failed outcome communicates operation uncertainty more cleanly. C needs either a documented “not confirmed released” meaning or a distinct failure status; the caller must still produce the final result after exit 1.

- **C's STOP-as-kept choice overstates observation.** A/B's null fields better distinguish a terminal step that never ran from one that inspected and retained a terminal. The known Dispatch may be reported separately, but a STOP should not imply a checked terminal state.

- **C does not fully specify consistent pagination.** “Complete list” needs the contract's total-count and unchanged-during-read checks, a bounded failure policy and cursor-cycle handling. A supplies a concrete bound; C supplies no bound. Neither should release on a merely syntactically complete but inconsistent snapshot.

- **C's hand-back alignment is a requirement, not an executable transition.** /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:459 currently sends to the existing idle agent. C correctly identifies that a released terminal cannot receive it, but must not invent an unapproved worker-launch mechanism. A is better at exposing the conflict for a precise ruling; keep-before-ambiguity is the interim safe outcome.

- **The shared already-closed gap is real.** The issue early return at /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:852-858 prints already_closed with no done note. C's done-note gate therefore excludes an ordinary already-closed receipt. Safety does not justify silently calling that full coverage: specify independent done evidence or explicitly report that it is unavailable. Do not turn every manually closed issue into a done verdict.

## Shared assumptions

- **A-001 — QUALIFY.** The coordinator's adoption path is defined to pass Dispatch in /home/coder/workspaces/worktrees/IronClaude/issue-1209/src/superclaude/core/WORKER-CONTRACT.md:451, but that does not establish every person-run invocation does. Require a tested missing-Dispatch result and a named reporting/recovery owner; never infer identity by title to fill the gap.
- **A-002 — QUALIFY.** Bound-Run identity is a mutation safeguard, not a universal property of callers. A person-run unbound session must keep without binding another Run, and the result must name the blocked release so the authorized coordinator can handle it deliberately.
- **A-003 — REJECT.** No specified delivery path proves every person-run result enters a coordinator run note. Result printing and result consumption are separate acceptance cases; automated marks need a defined ingestion path, not assumed ambient visibility.
- **A-004 — REJECT.** Merged PR plus settled Dispatch alone does not prove the worker has finished all local writes. The existing Completion/Post-merge duties sequence reading the result before finish, but direct closeout can bypass that context. Preserve final-worker/idle evidence and test a session still writing its result; do not use task-update completed as a substitute.
- **A-005 — REJECT.** The claimed completeness of the done-note rule is false: the already-closed early return lacks a note. Keep the distinction between actual done evidence and mere closure, but explicitly cover already-closed-with-established-done, already-closed-without-evidence and flagged-audit cases. Broadening eligibility silently would be unsafe.
- **A-006 — QUALIFY.** The owner-decided coordinator role remains binding; compatibility with the current same-agent hand-back mechanism is not established. The next-round transition must be reconciled explicitly, with a test proving no send targets a released terminal, before that branch is accepted. This qualification does not reopen who owns done-path release.
- **A-007 — ACCEPT.** The existing never-as-worker boundary makes no self-release guard necessary within the supported caller contract; pin that boundary.
- **A-008 — QUALIFY.** Contract/help names are adequate for a proposed design, not an observed wire schema. Capture a real paged list and release response before implementing shape-dependent parsing.
- **A-009 — ACCEPT.** Idempotent release is part of the supplied documented contract, but tests still require read-first behavior and confirmed released readback; idempotency does not authorize automatic retries.
- **A-010 — QUALIFY.** Lock disappearance is a live acceptance hypothesis, not an established effect. If it survives release, the requirement remains unmet; neither removing nor whitelisting it is an acceptable substitute.
- **A-011 — ACCEPT.** Terminal is a reported side effect, not a settled item. Keep the two-item checker and test that release uncertainty remains visible without changing item completion.
- **A-012 — QUALIFY.** Release requires a settled supervised Dispatch; closeout must verify that eligibility rather than assume invocation implies settlement. Task completion and Dispatch settlement are distinct evidence.
- **A-013 — QUALIFY.** The after-task default is provisional. Record the one throwaway state comparison and pin the observed order before implementation acceptance.

## Position table

The evidence column refers to the full-path labels above and their named sections. Confidence measures this comparative judgment, not whether implementation or live checks have passed. `tie` includes genuine equivalent approaches; `none` identifies a gap none resolves adequately.

| id | superior (A, B, C, none or tie) | confidence 50-100 | evidence in at most 15 words |
|---|---|---|---|
| S-001 | B | 91 | B Decisions: numbered choices plus explicit regression-containment stance. |
| S-002 | C | 92 | C FR-2/3/5/7 separate eligibility, clearance, identity and Task integrity. |
| S-003 | C | 95 | C FR-7: observation is mandatory before shipping; regression pins observed order. |
| S-004 | C | 96 | C uses full absolute paths and ranges for evidence. |
| S-005 | A | 92 | A FR-2 table makes closed status/token combinations easier to audit. |
| S-006 | tie | 86 | All Risks sections enumerate relevant hazards; formatting alone changes no guarantee. |
| S-007 | A | 94 | A Test plan inventories existing test edits and fixture changes concretely. |
| S-008 | tie | 90 | C is shorter; A/B expose implementation detail; length alone proves neither quality. |
| S-009 | B | 94 | B FR-3 explicitly orders gates and makes match mismatch first. |
| S-010 | A | 92 | A Result block provides directly inspectable YAML schema. |
| C-001 | A | 85 | A FR-1 receipts on stdin avoid C's many required receipt arguments. |
| C-002 | tie | 94 | A FR-3 and C FR-2 validate issue receipts independently. |
| C-003 | C | 97 | C FR-3 checks durable run-note state and preserves unknown clearance. |
| C-004 | A | 87 | A FR-7 defines caller transport; C forbids flags without replacing transport. |
| C-005 | C | 97 | C FR-2 also rejects already-failed Tasks; B has no TASK gate. |
| C-006 | C | 97 | C FR-2 rejects escalated audit and required audit not run. |
| C-007 | C | 92 | C FR-5 requires complete pagination; A caps; B reads one page. |
| C-008 | C | 99 | C FR-5 preserves Run, settled state, release action and shared-handle guards. |
| C-009 | C | 97 | C FR-6 rereads immediately before mutation, matching existing safeguards. |
| C-010 | tie | 96 | B FR-4 and C FR-5 keep missing identities, never infer gone. |
| C-011 | tie | 93 | A/C distinguish no target from inspecting and retaining a target. |
| C-012 | B | 85 | B FR-6 distinguishes operation failure from ordinary known retention. |
| C-013 | tie | 91 | B/C signal failed operations while requiring final result production. |
| C-014 | C | 92 | C FR-8 names terminal handle and contract code, meeting identity reporting. |
| C-015 | C | 87 | C details cover real safeguards, though precedence and maintenance need tightening. |
| C-016 | C | 90 | C Result block carries released identity and contract accounting code. |
| C-017 | tie | 93 | A/B null STOP fields avoid implying that the terminal step ran. |
| C-018 | C | 96 | C separates unclear from not-done hand-back retention. |
| C-019 | C | 99 | C FR-7 preserves preflight eligibility and verifies final Task completion. |
| C-020 | A | 90 | A FR-5 leaves cmd_task unchanged unless equivalence tests justify reuse. |
| C-021 | C | 91 | C boundary clearly separates forbidden stop/message from narrowly authorized release. |
| C-022 | none | 88 | A/B pin mistakes; C wholesale rewrite lacks exact changed-pin inventory. |
| C-023 | A | 92 | A preserves already-compatible Post-merge/Never wording and existing pins. |
| C-024 | C | 92 | C consumes receipts while preserving identity, keep-order and readback safeguards. |
| C-025 | C | 92 | C confines coordinator role to kept final workers before hand-back. |
| C-026 | A | 95 | A Risks surfaces conflicting same-agent hand-back instead of inventing a transition. |
| C-027 | C | 96 | C Live acceptance requires lock refusal before and successful checks afterwards. |
| C-028 | C | 96 | C tests identity conflicts, readback uncertainty and final Task integrity. |
| C-029 | A | 97 | A splits prohibition sets, retaining release ban for unrelated scripts. |
| C-030 | tie | 94 | A/B rely on readback without inventing release-answer fields. |
| C-031 | B | 92 | B FR-2 gives a concrete Dispatch syntax and rejection result. |
| C-032 | tie | 98 | B/C make match mismatch first after argument validation. |
| X-001 | A | 87 | A defines transport; C's unchanged-public-interface restriction creates X-015. |
| X-002 | tie | 93 | A/C no_dispatch is not applicable, not proof of retained state. |
| X-003 | tie | 96 | B/C treat zero rows as uncertain identity, not harmless absence. |
| X-004 | B | 88 | B failed outcome avoids labeling an uncertain completed release kept. |
| X-005 | tie | 94 | A/B null STOP fields distinguish no observation from known retention. |
| X-006 | C | 99 | C preserves complete existing release predicate; A/B omit safeguards. |
| X-007 | tie | 97 | A/C paginate; B's one-page identity proof is incomplete. |
| X-008 | C | 99 | C preflight/final-write order preserves gates and verifies Task integrity. |
| X-009 | C | 96 | C distinguishes unclear from hand-back reasons; A/B misclassify cases. |
| X-010 | none | 94 | D reports B's case-sensitive O9 pin failure; no unchanged-pin promise survives. |
| X-011 | none | 93 | D reports A's replacement removes limits its test-edit inventory retains. |
| X-012 | B | 94 | D confirms B identifies the real settlement_scope pinned phrase. |
| X-013 | A | 95 | A leaves compatible Never wording; B insertion breaks an unlisted pin. |
| X-014 | none | 96 | D reports A's line-count error; no rival approach settles this fact. |
| X-015 | A | 97 | A supplies public transport; C lacks a defined person-run clearance path. |
| X-016 | tie | 98 | B/C honor first-match-mismatch convention; A no_dispatch masks it. |
| X-017 | tie | 93 | A/B avoid undocumented release JSON parsing; confirmed readback remains authority. |
| X-018 | C | 97 | C keeps escalated or missing-required audit evidence. |
| X-019 | C | 97 | C rejects failed Task as evidence of successful closeout. |
| A-001 | none | 96 | Adoption path passes Dispatch; none guarantees all person-run calls do. |
| A-002 | none | 94 | All keep unbound callers; none defines complete recovery ownership. |
| A-003 | none | 96 | None defines guaranteed ingestion of person-run results into coordinator notes. |
| A-004 | C | 86 | C final-worker safeguards help; result-write completion still needs explicit evidence. |
| A-005 | none | 98 | All done-note gates exclude ordinary already_closed note=none receipts. |
| A-006 | A | 97 | A explicitly surfaces release versus same-agent hand-back contradiction. |
| A-007 | tie | 97 | All preserve coordinator/person-only closeout and never-as-worker boundary. |
| A-008 | C | 90 | C FR-6 explicitly requires captured JSON before parser implementation. |
| A-009 | tie | 95 | All rely on documented idempotency and read before repeated mutation. |
| A-010 | C | 97 | C tests lock refusal before release and treats survival as acceptance failure. |
| A-011 | tie | 99 | All keep terminal outside ISSUE/TASK checker and item escalation counts. |
| A-012 | C | 94 | C FR-5 explicitly requires settled Dispatch before releasing. |
| A-013 | C | 99 | C requires observed state comparison and regression-pinned production order. |

No code changed and no tests or live release ran. The remaining risks are undefined clearance transport, unresolved next-round delivery and unobserved release/lock behavior.
