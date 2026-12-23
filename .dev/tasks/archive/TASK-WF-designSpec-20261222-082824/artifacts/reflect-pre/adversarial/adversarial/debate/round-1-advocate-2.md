# Round 1: Variant 2 Advocate

<!-- Structure: adversarial artifact templates, Section 2, advocate statement; required point and assumption tables added by the assignment. -->

## Position summary

Variant 2 is stronger at separating incomplete coverage evidence from missing implementation work: its four named obligations have matching plan instructions, so those evidence gaps alone do not justify failing the plan.[^v2] However, I concede that variant 1 is superior overall: the source limits the closing-heading check to level-2 headings (lines starting with `##`), while the Full template retains six level-3 subheadings (lines starting with `###`); variant 2's PASS does not address that boundary.[^source-layout][^full-tail] My position is to preserve variant 2's evidence finding, not its unconditional PASS.

[^v2]: Variant 2, the PASS review card: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial/variant-2-original.md:8-23`, with the four source-to-plan pairs at lines 14-17 and the structured finding at line 28.
[^source-layout]: Source design, the governing heading rule and reader decision: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:46-52`; valid mutation starting points are specified at line 66.
[^full-tail]: Full issue template, the concrete boundary case: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/src/superclaude/core/ISSUE-FULL.md:265-313`; the six visible subheadings are at lines 267, 271, 278, 293, 297 and 301, before the body-ending marker at line 313.

## Steelman of variant 1

1. **Its strongest argument is a specific counterexample, not a missing word by itself.** The Full-template edit inserts Priority before Pick-up note without removing its subheadings, but the same task requires Pick-up note to be the only non-wrapper heading afterward.[^plan-full] Those six subheadings are visible, before the body-ending marker, and are not wrapper headings, so neither marker cutting nor wrapper exclusion removes the counterexample.[^full-tail] Filtering to level 2, as the source requires, resolves the conflict without deleting required template content.[^source-layout]
2. **It identifies an added action, not just incomplete evidence.** The plan says the test is "committed red" while the source sequence requires writing and running the failing test, not committing it.[^plan-constraints][^source-sequence] Variant 1 names a concrete correction and distinguishes this non-blocking finding from its heading blocker.[^v1]
3. **Its scope of review is easier to inspect.** Its positive-check list gives individual citations and its final bullet labels the predicted counts as unverified; that is stronger evidence presentation than variant 2's uncited list of check areas.[^v1][^v2]

[^plan-full]: Implementation plan, the Standard and Full acceptance wording and downstream all-pass gate: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:118-152`, especially lines 123, 131, 136 and 152.
[^plan-constraints]: Implementation plan, scope, added commit instruction and checker description: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:19-34`, especially lines 21-26 and 34.
[^source-sequence]: Source design, whole-line check, red-first sequence and decision preconditions: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:93-106`, especially lines 93 and 97.
[^v1]: Variant 1, the FAIL review card: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial/variant-1-original.md:8-40`; the conditional all-levels failure is at line 16, corrections at lines 18 and 22, positive checks at lines 26-33 and unverified counts at line 34.

## Strengths claimed

1. **It tests the coverage record against the actual instructions, rather than treating an absent row as absent work.** The four pairings are concrete: scope exclusions, reader-based classification, valid starting examples for deliberately broken tests, and the whole-line character-limit check.[^v2] The source states the scope boundary at line 28, the reader choice at line 52, the baseline requirement at line 66, and the whole-line check at line 93; the plan carries those specific obligations at lines 22-23, 34, 61 and 159.[^source-boundary][^source-layout][^source-sequence][^plan-constraints][^plan-tests][^plan-pin] That supports variant 2's local finding, not its global PASS.
2. **The valid-baseline observation matters for test quality.** A deliberately damaged example proves little if it already failed before the damage; the plan explicitly checks that each starting body returns no problems before applying the defect.[^plan-tests] Variant 2 is right to preserve that obligation in the evidence record.[^v2]
3. **The whole-line observation distinguishes the real heading from a quoted mention.** The plan requires the character-limit assertion to include newlines around the heading, specifically to stop quoted guide text from satisfying it.[^plan-pin] This is a real false-pass boundary, not cosmetic wording.
4. **It does not claim that static inspection proves a passing run.** Variant 2 explicitly discloses that it ran no tests and that the predicted counts and change size need execution evidence; the plan's red-run stop condition provides the later check.[^v2][^plan-tests]

[^source-boundary]: Source design, the allowed and excluded changes: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:24-28`.
[^plan-tests]: Implementation plan, mutation starting points, red-run stop condition and nested-reader example: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:61-75`.
[^plan-pin]: Implementation plan, the explicit whole-line character-limit assertion: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/TASK-WF-designSpec-20261222-082824.md:159`.

## Weaknesses identified in variant 1

1. **Its opening "cannot pass" needs a condition.** The body of variant 1 supplies it: an implementer who counts every heading level causes the failure.[^v1] The plan also points to the source contract and says to follow the source design, so an implementer who follows those references can recover the intended level-2 filter.[^plan-constraints][^source-layout] The blocker is conflicting acceptance wording that must be clarified, not proof that every possible implementation will fail; this qualification does not rescue variant 2's blanket PASS.
2. **It overstates the connection between committing, pushing and staging.** A local commit is an added action compared with the source, but the plan's separate instruction to push nothing does not itself contradict making a local commit, and the staging sentence specifically concerns the task package.[^plan-constraints][^source-sequence] Variant 1 is right about the added instruction and less precise about why it matters.[^v1]
3. **Its evidence does not establish a current Standard-template failure.** Variant 1 itself says that only Full has the deeper closing subheadings, yet it lists the Standard task among affected actions.[^v1] Standard's wording needs the same clarification, but that is a wording repair, not another demonstrated failing case; Full remains the verified counterexample.[^plan-full][^full-tail]
4. **It does not replace variant 2's coverage-record audit.** Variant 1's positive-check list addresses the plan and files, while variant 2 identifies missing evidence rows and gives four source-to-plan pairs.[^v1][^v2] The coverage record actually warns that it is sparse and lists 20 unmapped inferred requirements; neither card discusses that broader limitation.[^matrix-summary]

[^matrix-summary]: Coverage matrix, its own limitations: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/artifacts/coverage-matrix.json:2-31`; five parsed rows and 70 inferred rows appear at lines 3-4, combined coverage of 0.7333 at line 7, 20 unmapped inferred entries at lines 9-29, and the sparse-parsing warning at line 31.

## Concessions

- **I concede the heading-boundary point and the overall verdict to variant 1.** Variant 2 checked whether its four omitted evidence items were planned, but that does not answer whether every planned rule preserved its limiting words; the Full-template counterexample defeats the unconditional PASS.[^v2][^source-layout][^plan-full][^full-tail]
- **The coverage record can hide missing words as well as missing work.** Its closing-heading row quotes "level-2" and reports a containment match to the checker task, even though the plan's restatement does not include that qualifier.[^matrix-match][^plan-constraints] Merely repairing missing rows is not enough to prove the checker is correct.
- **I concede the added commit instruction.** Variant 2 does not mention it; variant 1 correctly contrasts the plan's extra action with the source's write-and-run sequence, although the action does not logically contradict a no-push instruction.[^v2][^v1][^plan-constraints][^source-sequence]
- **Variant 2 has weaker inspection detail.** Its prose check list has no per-area citations, its finding uses the broad category `other`, and its citation objects omit quotes; variant 1 supplies specific categories, quoted evidence and a detailed positive-check list.[^v2][^v1] The missing quotes do not invalidate variant 2's line references, but they increase the work needed to verify them.
- **Neither card closes the broader evidence gap.** The sparse-parsing warning and the 20 unmapped inferred entries remain unaddressed; variant 2's four observations are useful examples, not a complete audit of the coverage record.[^matrix-summary][^v2]

[^matrix-match]: Coverage matrix, the false reassurance from a partial word match: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/artifacts/coverage-matrix.json:278-287`; the quoted requirement contains the heading-level restriction at line 280 and is marked matched at lines 282-286.

## Per-point positions

The labels below identify the comparison points, not extra findings; each row names its plain-English subject. Confidence is my confidence in the comparison, not a test result or agreement from another advocate. Repeated heading rows describe one underlying blocker, not five independent defects.

| Point ID | Superior variant | Confidence % | One-line evidence |
|---|---|---|---|
| S-001 | Neither | 95% | Identity metadata does not establish plan correctness; the comparison records inconsistencies on both sides.[^diff-structure] |
| S-002 | Neither | 95% | Finding count alone gives no advantage: variant 1 lists two findings, variant 2 one finding with four parts.[^v1][^v2] |
| S-003 | 1 | 94% | Blocking status is better supported by the Full acceptance conflict than by the unconditional PASS.[^plan-full][^full-tail] |
| S-004 | 2 | 90% | Severity presentation is clearer: variant 2 consistently calls its evidence finding minor and non-blocking; variant 1 uses both Medium and MAJOR for its second finding without explaining the mapping.[^v1][^v2] |
| S-005 | 1 | 94% | Quoted citation text makes the central discrepancy easier to inspect than line ranges alone.[^v1][^v2] |
| S-006 | 1 | 95% | Positive-check presentation is more auditable because variant 1 supplies separate cited checks.[^v1][^v2] |
| S-007 | 1 | 90% | Finding categories name the acceptance conflict and added action instead of only saying `other`.[^v1][^v2] |
| C-001 | 1 | 95% | Overall verdict: the literal Full acceptance wording conflicts with retained subheadings, so PASS is not justified.[^plan-full][^full-tail] |
| C-002 | 1 | 98% | Heading-level restriction: source line 48 says level 2; the Full acceptance line 136 does not.[^source-layout][^plan-full] |
| C-003 | 1 | 96% | Added commit instruction: the plan requires committing; the source sequence requires writing and running.[^plan-constraints][^source-sequence] |
| C-004 | 2 | 95% | Coverage-evidence gap: its four concrete source-to-plan pairs distinguish missing evidence from missing planned work.[^v2][^plan-constraints][^plan-tests][^plan-pin] |
| C-005 | 1 | 94% | Review-scope evidence: variant 1 documents individual checks rather than only naming check areas.[^v1][^v2] |
| C-006 | 1 | 90% | Blocking threshold: correcting the Full rule changes the acceptance wording; the source references qualify, but do not remove, that conflict.[^plan-full][^source-layout] |
| C-007 | 1 | 83% | Affected-template analysis: variant 1 gives a bounded claim and the Full counterexample is verified; I did not independently recount the other seven templates.[^v1][^full-tail] |
| X-001 | 1 | 95% | FAIL versus PASS: retained visible subheadings defeat the unqualified only-heading acceptance sentence.[^plan-full][^full-tail] |
| X-002 | 1 | 98% | Existence of the heading defect: the source permits deeper headings, while the plan omits that limit.[^source-layout][^plan-full] |
| X-003 | 1 | 96% | Red-first agreement: committing is an additional planned action, although it is not incompatible with withholding a push.[^plan-constraints][^source-sequence] |
| X-004 | 2 locally; 1 overall | 94% | Coverage completeness: variant 2's sentence concerns its four listed omissions and is locally true; it cannot establish that no other obligation changed.[^v2][^source-layout][^plan-full] |
| U-001 | 1 | 98% | Unique heading counterexample: six retained subheadings fall before the body marker, not in the excluded second part.[^full-tail][^plan-full] |
| U-002 | 1 | 91% | Downstream consequence: counting all levels would fail the Full real-template test and therefore the all-28-pass gate; this is conditional analysis, not an observed run.[^plan-full][^full-tail] |
| U-003 | 1 | 96% | Concrete repair: restoring the level restriction and replacing the added commit instruction address the verified wording differences.[^v1][^source-layout][^source-sequence] |
| U-004 | 1 | 96% | Commit observation: variant 1 finds the extra action that variant 2 omits.[^v1][^v2][^plan-constraints] |
| U-005 | 1 | 94% | Positive-check inventory: its citations improve repeatability, without proving the unrerun checks passed.[^v1] |
| U-006 | 1 | 93% | Nested-reader example: the plan describes nested parts but does not explicitly name their opening criteria heading.[^plan-tests] |
| U-007 | 2 | 95% | Evidence-record audit: its four pairs contribute information absent from variant 1's positive-check list.[^v1][^v2] |
| U-008 | 2 | 94% | Review limitations: it records the failed first lookup and successful nested location and explicitly says no tests ran; the historical failed lookup was not replayed here.[^v2] |
| U-009 | 2 | 97% | Source-to-plan pairing: the valid mutation baseline and actual-heading character check are both explicit in the plan.[^plan-tests][^plan-pin] |
| A-001 | Neither | 88% | Scope preservation: the documents specify the boundary, but I did not compare excluded files with the base revision.[^source-boundary][^plan-constraints] |
| A-002 | Neither | 95% | Source authority: the assignment selects the source snapshot, but neither card establishes its fidelity to earlier requirements.[^diff-assumptions] |
| A-003 | Neither | 92% | Citation freshness: central heading and acceptance citations match the live reads, not a guarantee about future edits.[^source-layout][^plan-full][^full-tail] |
| A-004 | Neither | 97% | Predicted counts: both disclose unverified results and the plan has an explicit stop condition.[^v1][^v2][^plan-tests] |
| A-005 | 1 | 89% | Static prediction: its conditional all-levels failure is justified, but a future checker that honors source references need not fail.[^v1][^plan-constraints][^source-layout] |
| A-006 | 1 | 94% | Blocking boundary: the Full acceptance sentence needs a behavioral restriction, unlike merely filling evidence rows.[^plan-full][^source-layout][^v2] |
| A-007 | 1 | 78% | Existing-file agreement: variant 1 supplies citations; this round did not independently read all affected old test and document lines.[^v1] |
| A-008 | Neither | 95% | Private-reader reuse: the source and plan both explicitly name the reader helpers and permit the commented fallback.[^source-layout][^plan-constraints] |
| A-009 | Neither | 98% | Coverage reliability: both omit the sparse-parsing warning and the misleading matched heading rule.[^matrix-summary][^matrix-match] |
| A-010 | 1 | 98% | Key phrases are insufficient: the matrix matches the closing-heading phrase despite the lost level restriction that variant 1 identifies.[^matrix-match][^source-layout][^plan-full] |

[^diff-structure]: Comparison inventory, structural differences: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial/diff-analysis.md:17-23`; used only to identify metadata and presentation topics, not as substitute proof of the heading defect.
[^diff-assumptions]: Comparison inventory, assumption about the source snapshot: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/artifacts/reflect-pre/adversarial/adversarial/diff-analysis.md:66`; it explicitly says the snapshot-to-requirements comparison was not performed.

## Shared-assumption responses

- **Scope is preserved (A-001): QUALIFY.** The source exclusions and ten-file plan boundary agree on the proposed work, but this round did not compare excluded files with the base revision to prove they are untouched.[^source-boundary][^plan-constraints]
- **The snapshot is authoritative (A-002): QUALIFY.** The assignment selects this source snapshot for comparison, but its frontmatter names an earlier requirements input whose fidelity I did not audit.[^source-header]
- **Citations remain current (A-003): QUALIFY.** The central heading rule, Full acceptance sentence and retained subheadings match the live reads in this round, which does not establish every historical or future citation.[^source-layout][^plan-full][^full-tail]
- **Predicted counts are not results (A-004): ACCEPT.** Both cards disclose unverified counts and the plan requires stopping if the first run differs from 28 collected items, five failures and 23 passes.[^v1][^v2][^plan-tests]
- **Static reading predicts the check (A-005): QUALIFY.** The reader really returns heading depth, so the all-levels failure follows under that interpretation, but no executed checker establishes which interpretation a future implementer will choose.[^reader][^plan-constraints]
- **Only outcome-changing defects block (A-006): QUALIFY.** Evidence-only omissions do not require different implementation, but the conflicting Full acceptance sentence requires an explicit level restriction before that result can be judged reliably.[^v2][^plan-full][^source-layout]
- **Existing-file edits match (A-007): QUALIFY.** Variant 1 supplies supporting citations, but this round did not independently verify every old test and document line or their uniqueness, which the plan explicitly requires at edit time.[^v1][^plan-constraints]
- **Private reader helpers are acceptable (A-008): QUALIFY.** The required helpers exist and the plan explicitly follows the source's private-helper choice with a commented fallback, so this is supported for this design rather than a blanket promise of stable private interfaces.[^reader][^source-layout][^plan-constraints]
- **Four evidence omissions exhaust the coverage concern (A-009): REJECT.** The matrix itself reports sparse parsing, 20 unmapped inferred entries and a partial match that hides the missing heading-level restriction.[^matrix-summary][^matrix-match]
- **Key phrases establish full compliance (A-010): REJECT.** The source's level-2 qualifier is essential even when the closing-heading phrase survives, as the retained Full subheadings demonstrate.[^source-layout][^plan-full][^full-tail]

[^source-header]: Source snapshot, earlier-input declaration and unverified design limits: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/.dev/tasks/to-do/TASK-WF-designSpec-20261222-082824/source.md:1-20`, especially line 7.
[^reader]: Criteria reader, live helper behavior: `/home/coder/workspaces/worktrees/IronClaude/issue-1301/src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py:165-181`; the section-start helper is at lines 165-166 and the classifier returns heading depth at lines 173-177.

Not checked: no tests were run, earlier requirements were not compared with the snapshot, and the other seven templates and satellite-file citations were not independently re-audited in this round.
Risk: variant 2's valid evidence finding does not make its unconditional PASS safe; the Full acceptance boundary remains unresolved in the live plan.[^plan-full][^full-tail]

