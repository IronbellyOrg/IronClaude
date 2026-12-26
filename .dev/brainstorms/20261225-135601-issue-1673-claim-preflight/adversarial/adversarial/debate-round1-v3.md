## Position summary
The third proposal has the strongest checks for missing historical evidence, wrong refusals and scoring boundaries, but it should borrow simpler operating choices where its caution does not answer the live-use question (V3, Decisions 5; Freeze and pass rule; deliverable 5). I defend its evidence rules, not its credit for an evidenced warning as a catch or its treatment of an issue naming no file as an unknown.

Citation key: V1 is the architecture proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-1-opus-architect.md. V2 is the smaller-change proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-2-sonnet-refactorer.md. V3 is the testing proposal at /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/adversarial/adversarial/variant-3-haiku-qa.md. The requirements brief is /home/coder/workspaces/worktrees/IronClaude/issue-1673/.dev/brainstorms/20261225-135601-issue-1673-claim-preflight/seed-brief.md. Section names below cite these texts, not independently verified implementation behavior.

## Steelman of V1
The first proposal makes the strongest practical case for separating a warning from a prevented start: "Holds earn side B no credit" (V1, section 2.3). It also recognizes that warnings can still stall useful work, so it adds a hold limit, keeps good cases from both filtered and unfiltered claims, and separates the three code responsibilities for parallel work (V1, sections 2.6, 2.8 and 5; deliverables 4-6). Its assignment-based claim time directly addresses pull requests opened while a claim was running (V1, section 2.5).

## Steelman of V2
The second proposal makes the strongest small-experiment case: one baseline, three code files, no extra rule file, a pure decision function, and explicit collection ownership (V2, sections 2.1, 2.7, 2.8 and 4). It puts the main limitation first: the baseline catches almost nothing among claims that already happened, so refusal of good work matters most (V2, section 0). Its reader filter has a concrete escape hatch: one wasted start among 30 presumed-good checks causes every claim to be read, and a person checks every wasted label (V2, section 2.6).

## Strengths claimed
1. Historical evidence has explicit failure cases. V3 requires proof of the branch head and comparison base, rejects commit dates as proof of branch arrival, replays reopening, and treats same-time ambiguity as unknown (V3, Decision 5). Its collector tests include missing pages, late commits and removed heads (V3, deliverable 2). These are proposed checks, not tests already run.
2. Refusal accounting cannot hide behind wording. "Every good start where B does not explicitly say claim counts as a refusal," including warnings, errors and timeouts (V3, Freeze and pass rule). That closes the unlimited-warning gap left by V2 and avoids V1's separate, judgment-based quarter-of-good-starts allowance (V2, section 6; V1, section 5).
3. The scorer has concrete boundary examples. V3 names two versus three catches out of six missed starts, three versus four out of seven, one versus two refusals, zero missed starts, and 59.999 versus 60 seconds (V3, deliverable 5). Its result checks also reject a missing case, missing measurement or verdict inconsistent with the counts (V3, deliverable 6).
4. Missing inputs do not select the easy cases. V3 keeps selected cases with unknown decision inputs and prohibits replacements; it requires both readers to inspect every candidate before counting waste (V3, Decision 5; Shared labels and reader agreement). This is stronger protection against favorable selection than V2's removal of edited-text cases (V2, section 2.5).
5. File matching has a bounded trust boundary. V3 rejects absolute paths, parent escapes, wildcards, URLs and case mismatches, and excludes only task and experiment records rather than whole development folders (V3, Decisions 2-3; Risks and limits, untrusted text). Its tests explicitly cover unsafe paths and shared source hubs (V3, deliverable 4).
6. Freeze failures are testable. V3 includes raw evidence, tests and comparison trees, checks against a separately recorded original manifest fingerprint, and tests mutation during a run (V3, Freeze and pass rule; deliverable 5). V2's explicit full-freeze list omits its test files, although its tests are separately listed as deliverables (V2, sections 4-5).

## Weaknesses identified in the others
1. V1 correctly tries to avoid costly, unrecoverable historical reconstruction; V2 correctly isolates file warnings from catch credit (V1, section 2.5; V2, sections 2.5 and 6). But both trust dated commits as historical file evidence. V3 identifies the missing distinction: a commit's date does not establish when it reached that branch (V3, Decision 5). An earlier-dated commit uploaded later must be a collector test, not a trusted earlier file list.
2. V1 and V2 correctly use issue-number branches to avoid missing delivered work with no closing-reference entry (V1, section 2.4; V2, section 2.4). Their branch-only skip rule still treats naming as proof of coverage. V1 itself admits that one issue can need several pull requests when explaining merged branches (V1, section 2.4). V3's branch-plus-dated-link requirement is the better open-work test, while still needing wrong-coverage tests (V3, Decision 4; Risks and limits, coverage).
3. V2 correctly distinguishes replay failures from a live script's behavior (V2, section 2.5). But excluding edited issues removes cases based on evidence availability, and "needs a look" is outside its refusal count (V2, sections 2.5 and 6). A real warning still withholds permission under V1's explicit definitions, so V3's single refusal budget better tests whether useful work is blocked (V1, section 1; V3, Freeze and pass rule).
4. V1 correctly caps review burden instead of allowing warnings on everything (V1, section 5). Its quarter-of-good-starts allowance is explicitly "a judgement, not a measured value," and it excludes lost-history holds (V1, section 5). V3 needs fewer scoring exceptions: every non-claim good answer spends the same one-case budget (V3, Freeze and pass rule).
5. V1 correctly protects useful partial delivery by labeling the claim's own delivered work good first; V2 correctly requires evidence of an earlier cause for waste (V1, section 3; V2, section 3). Neither shortcut fully settles independently useful remaining work: any partial delivery can conceal duplication under V1, while V2's earlier-cover question can precede useful delivery. V3 explicitly says partial coverage leaving useful independent work is good unless existing work actually prevented it (V3, Shared labels and reader agreement).
6. V2 correctly tests a filter that saves labeling effort (V2, section 2.6). Its 30 presumed-good checks still cannot establish an exact period-wide wasted-start count without reading the remaining candidates. V3's full reading is stronger for that count, though its greater human workload is a real cost (V3, Shared labels and reader agreement; Risks and limits, effort).

## Concessions
- V1 handles catch credit better. V3 gives an evidenced review request catch credit, but matching a waste category does not prove that a start would actually be prevented. Keep V1's stop-only catch rule and V3's strict good-start refusal budget (V1, sections 2.3 and 5; V3, Freeze and pass rule).
- V1 handles an issue with no named file better. A successful scan finding no literal path is not the same as a failed read; V3's unknown can penalize ordinary issues even with complete available evidence. Report limited file coverage separately instead (V1, section 2.2; V3, Decision 2).
- V1's latency estimate is more relevant to a future live check than V3's offline-only time. It is still an estimate, not historical live latency. V3's disclosure is honest, but cannot establish that reading GitHub would meet the minute limit (V1, section 5; V3, Freeze and pass rule; requirements brief, Constraints).
- V2's separate decision and scorer files support independent testing and parallel edits better than V3's shared runner. V3 itself requires only one runner editor at a time (V2, sections 2.8 and 4; V3, deliverables 4-5).
- V2's no-tool readers, small calibration trial and human review of every wasted label are a better default for limited staffing. V3's two-human requirement depends on unconfirmed availability, and every-candidate reading needs a justified effort estimate (V2, section 2.6; V3, Decisions 6; Risks and limits, effort).
- V1's assignment-based time better addresses events during claim preparation. V3's comment time needs that sensitivity check; its fixed date window and repeated-comment cases also do not prove repeated worker starts (V1, section 2.5; V3, Decision 5; requirements brief, Known Context).
- V1 explicitly protects reopened issues from a merged-cover close recommendation. V3 should state that same rule, not rely on a general reopened-work test. V3 should also freeze rule definitions before labeling, as V2 does before collection, rather than only freezing after labels settle (V1, section 2.4; V2, section 5; V3, Decision 5; Freeze and pass rule; deliverable 4).
- V3's requirement to retain every wasted case creates an unnecessary failure when more than 60 exist. A frozen sampling rule would be a better follow-up than calling a plentiful population unsuitable, but none is adopted here (V3, Shared labels and reader agreement).

## Shared assumptions
- A-001: REJECT. Complete historical file access for every open pull request is not established. V3 explicitly names deleted heads, force pushes and ambiguous comparison bases, requires independent saved evidence to repair gaps, and otherwise retains unknown checks. Acceptance must exercise those failures rather than invent a file list (V3, Decision 5; deliverables 2 and 4).
- A-002: QUALIFY. A claim comment proves a recorded claim, not that a worker ran. V1's assignment event improves timing but still does not prove execution. A future experiment must distinguish evidenced starts from claim-only records before calling its counts worker-start counts; with only the specified evidence, that distinction remains unverified (V1, sections 1 and 2.5; V3, Decision 5; requirements brief, Known Context).
- A-003: QUALIFY. Dated causal records are an eligibility condition, not a guarantee. Keep unresolved labels, both votes and reasons visible. Fewer than six confirmed wasted starts can mean missing evidence rather than genuine rarity; V2 explicitly permits the distinction "too rare or not measurable" (V3, Shared labels and reader agreement; Risks and limits, labels; V2, section 6).

## Per-point positions
| Point | Best approach | One-line reason |
|---|---|---|
| S-001 | V2 | Short decision bullets make rules and exceptions easier to review (V2, section 2). |
| S-002 | V2 | Separate collector, collection, decision and scorer slices support independent checks (V2, deliverables D2-D6). |
| S-003 | V2 | Three code files separate responsibilities without a fourth rule file (V2, sections 2.8 and 4). |
| C-001 | V3 | The result must explicitly disclaim improvement over the newer manual gate (V3, Decision 1). |
| C-002 | V3 | Safe literal paths require a trustworthy earlier snapshot and saved tree (V3, Decision 2). |
| C-003 | V3 | Narrow exclusions preserve checks on real development and configuration files (V3, Decision 3). |
| C-004 | V1 | Merged coverage requires a dated closing signal and no later issue reopening (V1, section 2.4). |
| C-005 | V3 | Missing decision inputs stay visible and cannot cause easier-case replacements (V3, Decision 5). |
| C-006 | V1 | Assignment-based timing addresses pull requests opened during claim preparation (V1, section 2.5). |
| C-007 | V2 | One first claim per issue matches the brief's overwritten-comment limit and reduces repeated-issue weighting (V2, section 4; brief, Known Context). |
| C-008 | V3 | Reading every candidate supports the period-wide waste count without a filter miss (V3, Shared labels and reader agreement). |
| C-009 | V3 | Positive evidence and an explicit partial-useful-work rule avoid both label shortcuts (V3, Shared labels and reader agreement). |
| C-010 | V3 | One refusal budget covers every answer that withholds permission (V3, Freeze and pass rule). |
| C-011 | V1 | Recorded required-read times plus decision time address live-use cost, with estimated status disclosed (V1, section 5). |
| C-012 | V3 | Original-root verification, raw evidence and mutation tests give the strongest full freeze (V3, Freeze and pass rule; deliverable 5). |
| C-013 | V1 | Detailed pull request collection follows the rarity gate instead of being paid upfront in effort (V1, deliverables 2, 3 and 6). |
| C-014 | V2 | A five-case human-calibrated trial has an explicit reader-replacement rule (V2, section 2.6). |
| C-015 | V3 | Input-reordering tests check decision stability beyond repeating identical input (V3, deliverable 4). |
| C-016 | V3 | Plan plus runner avoids another configuration file while testing the exact arithmetic (V3, deliverable 5). |
| C-017 | V3 | Early FAIL explicitly distinguishes unbuilt code and unmeasured checks from a completed replay (V3, Freeze and pass rule; deliverables 5-6). |
| X-001 | V3 | Unknowns and review requests both count as refused good starts (V3, Freeze and pass rule). |
| X-002 | V3 | A branch needs a dated link rather than serving alone as coverage proof (V3, Decision 4). |
| X-003 | V1 | Stop-only catches separate prevented starts from unproven benefits of warnings (V1, sections 2.3 and 5). |
| X-004 | V2 | No-tool small readers, trial calibration and human checks of every wasted label reduce staffing dependence (V2, section 2.6). |
| X-005 | V1 | No named file is a successful empty extraction, not a failed historical read (V1, section 2.2). |
| X-006 | V3 | Historical branch-head and comparison-base evidence is stronger than commit dates alone (V3, Decision 5). |
| A-001 | V3 | Missing heads and unreachable historical files explicitly become unknown, not guessed data (V3, Decision 5). |
| A-002 | V1 | Assignment timing is the closest offered evidence of claim execution, though worker execution remains unproved (V1, section 2.5). |
| A-003 | V2 | The rarity rule explicitly separates rare waste from unmeasurable waste (V2, section 6). |

Scope limit: Only the supplied proposals, comparison and requirements brief were assessed. No code, historical records or tests were checked, so historical feasibility and test outcomes remain unverified.
