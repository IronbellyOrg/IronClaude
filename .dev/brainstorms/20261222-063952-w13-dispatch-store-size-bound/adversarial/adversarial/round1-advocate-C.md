# Round 1: Variant C advocate, quality assurance

<!-- Structure: artifact-templates.md Section 2, advocate statement and scoring matrix, with the task's required sections. -->

## Position summary
[Variant C, the preserve-and-measure proposal](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-C.md), wins on the first-ranked safety rule: deleting an exhausted-attempt record removes a real launch refusal, even when the watcher has never launched that issue (Variant B §2, Corrections; Variant C §2). Its observation-only change is not the requested size bound, and its explicit release blocker must remain (Variant C §6, final requirement).

## Steelman of each opposing variant
**[Variant A, deletion with a waiting period](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-A.md).** Its strongest argument is that the saved reservation precedes launching, so records with no reservation, launch count, accounting timestamp or operation identifier cannot represent a watcher launch. It protects claims, preserves daily accounting, exercises integration paths, and openly identifies the exhausted-attempt reset as a behavior change (Variant A §§2, 5, 7, 8).

**[Variant B, deletion without a waiting period](/home/coder/workspaces/worktrees/IronClaude/issue-821/.dev/brainstorms/20261222-063952-w13-dispatch-store-size-bound/adversarial/adversarial/blind/variant-B.md).** Its strongest argument removes an arbitrary clock dependency while using the same reservation proof. It explicitly recognizes that exhausted-attempt records block launching, rejects unsupported completion evidence, and requires saved results to pass validation and load again (Variant B §§2, 6, 7).

## Strengths claimed
1. **It preserves actual refusal behavior.** The [launch gate](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1643) sends an exhausted-attempt record to a marker-only recovery path; [that path](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1473) either records a claim or refuses. Deleting that record permits the ordinary launch checks instead, directly violating the task's first-ranked rule.
2. **Its tests address hidden losses, not just smaller files.** Variant C §7 checks all claim classifications and result-file rows, duplicate accounting timestamps, exact byte boundaries, replay allowances and a competing lock holder. The [daily counter](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:905) counts each timestamp occurrence, so preserving duplicates matters.
3. **It keeps acceptance honest.** Variant C §§6-7 explicitly blocks a deletion release instead of calling observation a completed bound; its serializer reuses existing save bytes and its deletion machinery is deliberately absent (§3).

## Weaknesses identified in the other variants
1. **Both deletion proposals accept a forbidden change.** Variant A §8 admits a returning exhausted issue may launch on its standing approval instead of waiting for reset. Variant B §8 calls relaxing that launch block low risk; neither supplies the paired regression test that would compare this returning issue against the untrimmed refusal.
2. **No prior watcher launch does not mean no policy remains.** Variant A §2 says deletion loses “only” attempts and backoff; Variant B §2 accepts restarting attempts. The [failure transition](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:603) preserves and increments attempts until refusal, and elapsed backoff does not erase them. A's extra waiting period delays this policy change without proving it safe.
3. **Their successful fixtures do not settle the disputed safety condition.** Variant A §7 checks that previously launched states survive; Variant B §6 narrows its launch-preservation requirement to a “previously launched issue.” Both exclude the exhausted-attempt counterexample their own risk sections acknowledge.

## Concessions about my variant
- **C does not solve growth.** Its own §§4, 8 and 10 say the mixed-store shrink criterion remains blocked; nine hours covers an interim observation change, not a comparable completed deletion feature.
- **C protects more than the immediate launch-block rule requires.** An elapsed failure below the attempt limit can already retry; keeping it preserves future retry policy rather than a permanent current refusal (Variant C §2; failure transition cited above). That alone would not prove every possible deletion unsafe.
- **Borrow B's explicit validation-and-load check and honest documentation update.** Variant B §§6-7 requires both; C §7 tests serialization round trips but does not explicitly require validation after every housekeeping fixture, and C has no design update.
- **Status expands an output contract and uses full serialization memory.** C §§4 and 8 acknowledge the chosen surface and memory cost. A/B's audit approach is a defensible alternative if its log-retention cost is accepted.

## Shared assumption responses
- **Launch-block interpretation (A-003): REJECT.** The task forbids losing any launch-blocking entry, not just a record of a previous watcher launch; A §8 and B's Corrections admit exhausted-attempt records block first launches too.
- **Value of shipping now (A-004): QUALIFY.** Synthetic large stores are appropriate preventive tests, but cannot excuse weakening a refusal or pretending dominant protected records become bounded (A/B §4). The seed's live-size figure is historical supplied evidence, not independently checked live state.
- **Checking only healthy saving cycles (A-005): REJECT.** The [final commit](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:2150) can save a dirty document despite a stop; the [locked body](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/cycle.py:1172) commits after catching a stop. A/B §3 measure before testing discovery availability; C §4 also adds independent status observation.
- **Harmless repeated warnings (A-006): REJECT.** Extra lines consume a finite [audit budget](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/audit.py:133), including a 256 KiB status tail. Existing discovery warnings establish precedent, not proof that another recurring warning cannot displace useful history.

## Per-point positions
| Point | Winner | Confidence | Evidence |
|---|---|---|---|
| Layout (S-001) | TIE | 95 | All preserve the required sections; moving corrections changes no test obligation. |
| Rule and risk presentation (S-002) | A | 80 | A §§2, 8 links each risk to a guard, making review easier despite the disputed deletion rule. |
| Test layout and coverage (S-003) | C | 85 | C §7 includes actual byte boundaries, duplicate times and lock contention, not merely more named tests. |
| Requirement form (S-004) | C | 85 | C §6 makes incomplete acceptance an explicit release blocker. |
| Deletion set (C-001) | C | 95 | A §8 and B's Corrections admit their eligible set contains a launch blocker. |
| Waiting period (C-002) | B | 85 | B §3 avoids an extra clock condition; A §2's 24-hour wait does not prove deletion safe. |
| Helper interface (C-003) | C | 90 | C §3 adds only shared serialization instead of an unsafe deletion path or unused extension point. |
| Overflow signal (C-004) | C | 80 | C §4 exposes current size without adding recurring audit lines. |
| Acceptance honesty (C-005) | C | 90 | C §7 explicitly fails shrinking acceptance; A/B's fixture passes do not preserve exhausted-attempt refusals. |
| Failure records (C-006) | C | 85 | C §2 preserves attempt history; A/B §2 explicitly discard it. |
| Exhausted-attempt records (C-007) | C | 95 | B's Corrections confirms these records block launching, exactly what C retains. |
| Effort estimate (C-008) | TIE | 90 | All §10 estimates describe different scope; C excludes deletion entirely. |
| Documentation (C-009) | B | 90 | B §6 documents what remains deferred; A marks the bound done and C omits the update. |
| Unintended launch (X-001) | C | 95 | C §8 recognizes retry refusal as safety, rather than A's no-prior-launch defense or B's low-risk acceptance. |
| Failure deletion safety (X-002) | C | 85 | C §2 preserves retry limits; A/B acknowledge resetting them without authorization. |
| Missing discovery as proof (X-003) | C | 90 | C §§2, 5 rejects absence as completion; A §8 admits returning issues can bypass reset. |
| Status visibility (X-004) | C | 80 | C §4 makes overflow directly queryable; A/B §4 choose committing-cycle warnings instead. |
| Meaning of launch blocker (A-003) | C | 95 | C §2 and B's Corrections recognize exhausted records as launch refusals regardless of prior launches. |
| Preventive value (A-004) | C | 80 | C §§4, 7 separates useful observation from falsely completed shrinking acceptance. |
| Stopped-cycle observation (A-005) | C | 85 | C §4's read-only status observation is independent of a committing cycle; the stated shared assumption is otherwise false. |
| Recurring warning volume (A-006) | C | 85 | C §4 adds no audit line; A/B §4 require recurring warnings without testing retention impact. |

## Factual errors found
1. **B §3 overstates failed-write protection; A §7 needs a narrower injected failure.** The [save implementation](/home/coder/workspaces/worktrees/IronClaude/issue-821/src/superclaude/cli/issue_watch/record.py:448) replaces bytes before changing permissions and synchronizing the directory. An error in those later operations does not restore the old bytes. C §7 correctly limits its old-file assertion to failure before replacement.
2. **The diff analysis misstates checking on stopped cycles.** Its promoted saving-cycle assumption is contradicted by the commit source cited above and by A/B's measurement-first algorithms (§3); no discovery prevents deletion, not necessarily measurement.
3. **The seed overstates closed-issue invisibility.** Its Known Context says a closed entry is “never read until” reopening, but coordinator discovery reads claimed entries independently of that filter; B's Corrections and C §5 correctly reject the broad statement.
4. **C's universal impossibility wording is too strong.** C §§1-2 and 7 establish no selected deletion class, not a mathematical proof that no safe subset of elapsed failures can exist. The exhausted-record counterexample defeats A/B as written; it does not settle every narrower proposal.

Static inspection only. No tests, network calls, live-state inspection or source changes were performed; growth remains unresolved.
