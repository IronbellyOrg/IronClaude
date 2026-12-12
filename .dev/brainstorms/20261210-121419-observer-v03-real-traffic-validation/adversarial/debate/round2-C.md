# Round 2 rebuttal — Variant C, QA advocate

## Position and reading scope

C remains the strongest source of loss accounting, uncertainty handling and completion gates. A is stronger on actors, terminal isolation and witnessed checks that also retain machine-checkable observations. B is stronger on concrete capture, boundary selection, publication size and the ordered sweep investigation. I change several votes below. I do not accept that a likely operational blocker allows a spec to silently weaken an explicit acceptance clause.

I read all three Round 1 statements, both preceding Round 2 rebuttals, all three blind variants, the diff analysis, the seed brief and the binding issue summary. I used Read and Glob, not Codegraph: no fresh index envelope was supplied. I inspected relevant local source and historical evidence; I ran no shell command, test, live UI, Orca or GitHub operation. This document is debate input, not an execution approval or a live result.

### Reference key

All document aliases below resolve to these absolute paths. Requirement numbers refer to the named blind variant; round citations refer to that advocate's revised argument, not a modification of the original variant.

- A: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-A.md`
- B: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-B.md`
- C: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-C.md`
- R1-A: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round1-A.md`
- R1-B: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round1-B.md`
- R1-C: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round1-C.md`
- R2-A: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round2-A.md`
- R2-B: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round2-B.md`
- Diff: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/diff-analysis.md`
- Authority: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md`
- Seed: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/seed-brief.md`

## Steelman before critique

### A

A now offers the clearest division of responsibility. Its isolated-terminal rule prevents setup from rebinding a coordinator; its ordering guard tests the potentially consuming read on the test Run before exposing production; and its fresh-store reads plus the person's witness separate source return from screen visibility. Its Round 2 acceptance of confirmed sender identities, unknown production loss, boundary controls and a smaller evidence extract removes serious original weaknesses. Actor tags are useful even in a short specification. I now give A S-004, C-012, C-018, C-024, X-008 and X-011.

A's best sweep argument is practical, not frivolous: the guide's last host observation did not show a scheduled sweep, existing sweep reports are operator-local, and one manual run can exercise the file join. That supports a useful diagnostic fallback. It does not by itself establish that a manual run satisfies the explicitly scheduled clause in the binding iteration-4 block.

### B

B now has the most compact executable measurement recipe. Its explicit stdout disposal, neutral test content, boundary controls and two-file publication shape reduce opportunities for accidental disclosure and invention. Its Round 2 concessions are substantial: keep both synthetic identity sets, require the person, add a steady phase, settle the Run strategy, test non-consumption first, and remove the circular production-loss comparison. Its record can double as numbered repeat instructions without another document.

B's strongest case against C is also valid: withholding reads and then taking one capped read is a useful source-window probe even when sending is slow. It need not be thrown away merely because it failed to reproduce a normal polling interval. But that measurement must not acquire the stronger label of loss observed in the continuously polling dashboard. B's proposed simultaneous live and one-shot instruments also need a scheduling rule and a corrected message budget; see E1 and E2.

## Response to criticisms of C

### 1. C gives an implementer too little concrete capture and publication guidance

**Conceded.** R1-A's C criticisms 1 and 6 and R1-B's C criticism 3 correctly identify missing filenames, message-content rules and capture instructions. C is a requirements frame, not yet a sufficient run recipe. Adopt B FR-002's explicit stdout disposal, B's neutral controlled content and allowlist/leak checks, and B FR-007's narrative-plus-extract shape. The extract must contain accepted synthetic sender identities as well as observed identities. Logical tables, an action ledger and a defect index can be sections in those two files; C never requires one file per ledger.

Retain only text-free command arguments in the narrative. A's raw argv log is not automatically safe merely because its target is synthetic. Do not keep a body-bearing command log and call it counts-only evidence.

### 2. C discards a tested sender recipe and makes the owner do every write

**Conceded in part, as in Round 1.** R1-A is right about the historical setup record; R1-B is right that owner-only typing is unnecessary. Use the dated creation/binding and question-type sender evidence, then do a current isolated smoke check. C's warning about assuming the semantics of a verb called `ask` does not refute the demonstrated `send` recipe. B's bounded owner go followed by delegated test setup is better than C D2's owner-only work assignment, with A FR-003's terminal isolation retained.

Historical success does not remove the need to confirm current output identities before counted phases. It establishes a tested starting recipe, not today's execution result.

### 3. C can make all sends unresolved if the sender exposes no identity

**The execution risk is real; the proposed exit-code fallback is not a sound loss measurement.** R1-B C criticism 6 and its Round 1 A-009 response would recover apparent completion by counting successful commands. That cannot identify which accepted message was absent, detect retry duplicates reliably, or distinguish an unrelated returned row. R2-A and R2-B now both accept C's stronger accounting.

The acceptance preflight is concrete: the smoke send must establish a supported, text-free way to associate an accepted send with its identity. If that cannot be established, record attempts and exit results as attempts, mark identity-based delivery unresolved, and do not publish a confirmed zero or exact loss. No new sender, automation or source change is authorized by that fallback. A measurement prerequisite failing is not a product pass.

### 4. C's production observation is too thin

**Conceded.** One ordinary read during a 30-minute attendance window cannot substantiate a current rate, peak or sustained reliability. I previously preferred A's long sampling loop. Both other advocates correctly emphasize the unexamined cost of occupying a coordinator terminal; I now prefer B's lighter sampling as the minimum, alongside A's actual interactive-use check.

However, call a peak derived from retained timestamps an **observed-sample peak**, with the covered times, failed reads and truncation limits. Two samples do not establish the whole Run history or the maximum between every actual read. Fixed 15-second buckets also need not align with the observer's intervals. Production sent and lost stay unknown without independent sender evidence. Additional sustained sampling is justified only when needed for the declared rate claim and safe terminal use has been established.

### 5. C's repeated 130-message bursts are less useful than boundary controls

**Conceded.** B's under/exact/over-boundary design exposes more distinct behavior than a required second 130. One valid confirmed loss already triggers iteration 4. Keep a repeat optional and within the approved message budget. Use independent fresh Runs per burst if that is the chosen, approved setup; do not infer returned ordering in advance. The exact-100 flag is a conservative truncation warning, not necessarily a product bug or an erroneous alarm.

R2-B resolves the Run-count ambiguity, but its combined steady-plus-burst budget is inconsistent; E1 gives a small correction that retains all test boundaries.

### 6. C turns a slow sender into an indefinitely incomplete burst check

**Partial concession; change C-010 and X-007 to B.** R1-A, R1-B and both Round 2 rebuttals correctly identify a useful experiment that C D2 excludes too broadly. A post-burst read after deliberately withholding intermediate reads remains a valid **withheld-read source-window probe**, with actual send duration, accepted identities and read outcomes. If it confirms loss, it is evidence for the filing decision; it need not first prove the sender can fill an ordinary interval.

Keep a separate completeness label for the live-loop claim. If normal successful polling continued during the sends, use its actual observations to assess live-loop loss. If the sends did not fit between its reads, do not report a normal-interval 130-burst reproduction. A source-window probe can complete while that stronger timing claim remains untested. This addresses R2-A response 11 and R2-B response 12 without discarding their useful probe or disguising its conditions.

The cap and its selection order remain hypotheses to verify, so “worst case” is a scenario label, not proof of an absolute bound on all failure modes.

### 7. One continuously running observer is unnecessary and can mask source disappearance

**Conceded; change X-008 to A.** R1-A criticism 10, R1-B criticism 4, R2-A E1/E2 and R2-B response 13 are right that a retained row is not proof the source still returned the identity. My Round 1 preference for requiring continuity across all source checks was too broad.

Use A's fresh-store read observations for the source-return question, plus the required attended interactive screen for what the person can see. They need not run concurrently. One-shot observations still use the observer's adapter/parser; call them fresh-store source-return evidence, not infallible independent source truth. A failed or identity-unparseable read is not proof of consumption.

Do not discard retention restart accounting from the interactive part: that process still exists under the agreed witness requirement. Record its restart boundaries only where retained counts are compared, not as extra ceremony around every independent one-shot read. E2 explains why scheduling the instruments matters.

### 8. C's fresh-question witness is not mechanically re-checkable

**Conceded; change C-012 to A.** C FR-004 actually includes identity and ordered display times, not only an unlabelled yes/no; nevertheless, it does not explicitly retain the post-read `inWindow` observations that make A's R0/R1/R2 stronger. Use baseline, accepted identity, read times and statuses, `inWindow` on both successful later reads, and the person's confirmation. Keep the question unanswered, in a below-cap test Run, through the check.

The independent information wanted is independence from the retained store, not an extra invocation of the same source command after already adequate fresh-store observations. R2-B is right to delete its redundant additional count. My Round 1 wording calling that count “independent” was imprecise.

### 9. C's scheduled-only requirement is likely to block a required sweep

**Retain C-013 and X-003, with an explicit owner-ruling escape rather than a silent substitution.** I accept the factual evidence in R2-A E5/E7 and R2-B N7/N8: the binding block contains both “real” and “scheduled,” and the guide's last host observation showed only the ledger job. I reject the inference that those facts settle the interpretation automatically.

A scheduled sweep is also a real sweep; the two clauses can be read together without contradiction. No supplied instruction says a sentence introduced by “Take into account” inside the binding block is nonbinding. The final sentence expressly requires a scheduled sweep in the same session. Likely nonavailability is evidence of an operational prerequisite, not evidence that it was waived. The guide's dated observation is not today's schedule check.

A manual sweep is useful diagnosis and may become accepted evidence if the owner explicitly rules that it satisfies this work. Until that ruling, record manual and scheduled results separately and leave the scheduled part outstanding. Do not install a job here. B R-8's proposed one-line clarification is appropriate; B's automatic manual fallback marked complete is not. Nor does file freshness alone prove a scheduled run occurred during this session: it needs run provenance and collection time, not merely an age below the stale threshold.

### 10. C's privacy gate conflicts with existing operator-local sweep storage

**Narrow C's scope; do not accept “gitignored, therefore safe.”** R1-A concession 6, R1-B C criticism 2, R2-A response 10 and R2-B response 14 offer useful counter-evidence: operator-local sweep storage is established, and the reader drops asks. Seed constrains storage by a fix or record; C NFR-002 should not be read as authority to stop an independently operating host schedule, erase its history, or retrofit all existing sweep behavior in this issue.

The merged gate should distinguish existing source storage from a new validation evidence copy. Existing local reports are not automatically this validation's record. Read only an allowlisted, text-free projection for the validation, keep raw reports out of publication and agent-visible logs, and make the existing storage behavior explicit. If executing this validation would create new question-bearing records contrary to its chosen no-storage scope, establish a supported safe scope or obtain an explicit owner ruling about operator-local source output before taking that step. An unresolved conflict remains a blocker for that step, not permission to rewrite the sweep.

The pre-write check is still needed: the sweep also prints JSON, and its documented schedule redirects output into a log. Neither gitignore nor dropping a parsed key controls stdout, backups, history or log destinations. C's original blanket block is too broad; A/B's unconditional containment claim is too weak. C wins the before-copy check; X-012 is now a tie because the best remedy combines that check with the narrower source-versus-evidence boundary. This is a policy boundary, not a newly verified safe route.

### 11. “Not applicable” cannot close the presentation criterion

**Conceded, unchanged from Round 1.** R1-A C criticism 4 and R2-B response 15 are right. Verified absence can meet a prohibition on presenting a figure as progress. Use B's explicit per-subclaim evidence: met on checked surfaces because no such figure is presented. Unchecked surfaces remain unverified; this promises nothing about future figures. Do not prewrite the live result before inspection.

### 12. C's actors, risk prose and ledgers add bookkeeping without better tests

**Mixed.** On S-004 I change to A: actor labels make the owner-bound acts checkable without forcing the owner to type every setup command. Acceptance conditions remain necessary, but they are not an alternative to responsibility. On S-009 I change to B: an issue/disposition table is more actionable than C's ranked prose. Its subject-text row still needs the corrected disposition described in R2-B, not a predetermined “no bug.”

C's identity reconciliation, action categories, completeness and defect index are not optional large-system scaffolding. They answer whether a lost-id claim can be recounted, whether production was written, which acceptance evidence is absent, and which finding was filed. Keep them as compact tables inside the existing record/extract, not extra documents or services. Use B's risk table with C's uncertainty states. That is smaller than C's unspecified package without deleting its safety checks.

### 13. C's no-loss wording is better, but A records owner confirmation in both branches

**Change C-018 to A.** R2-A and R2-B correctly prefer a directly auditable owner-decision entry. C FR-005 already calls the recurring-loss disposition the owner decision because iteration 4 supplied it conditionally; it does not require the owner to decide that branch again. Still, A's explicit attributed confirmation line is clearer evidence. Carry over C's “no loss observed at the measured rates” wording, and do not turn renewed chat confirmation into a way to override the binding file-a-fix disposition or to stall already-decided filing. The no-loss branch still needs an explicit owner choice.

### 14. C is less precise than A about the allowed diff and less concrete than B about the parent handoff

**Change C-024 and X-011 to A, and C-027 to B.** A's evidence/documentation boundary with named delivery paths is easier to audit than C's general prose; B has withdrawn its test-assertion exception. This is a scope choice for this validation, not a general claim that every tiny test assertion in any issue is #727 work. Here, leave replacement tests to #727 and file product gaps.

For #1171, B's done-record tick list is the cheapest explicit handoff. Retain C's guard that only linked, completed evidence supports ticking the parent. A separate #1171 comment is not intrinsically necessary and should not be silently added to the publication scope. These changes preserve the practical strengths of C without treating its prose as the superior format by default.

## Updated assessment of A and B

A's Round 2 specification direction is materially better than its blind variant: capture and loss arithmetic were wrong originally, but its advocate acknowledges both and accepts recountable identities. Its actor tags, isolated-terminal guard, test-before-production ordering and mechanical-plus-witness fresh check should lead the merge. A's additional runbook can be folded into B's numbered record; a named future consumer does not require a second maintained document.

B's Round 2 direction is the best compact base for capture and investigation. I accept its resolved fresh-Run strategy, smaller publication package, full source-register walk, three-field classification split, and more informative boundary probes. Add C's historical-only evidence state and require a real nonvacuous dispatch join. Do not accept B's original circular production bound, deterministic expected loss as a result, or its new claim that a fresh coordinator report automatically supplies the scheduled same-session check.

Both advocates now support most of C's substantive safeguards. The remaining disagreements should be narrowed to acceptance meaning, not characterized as “blockable by design” versus “cheap enough.” A blocked prerequisite can be a correct outcome. Conversely, bookkeeping is not valuable when it merely duplicates an existing section or instrument.

## New evidence and acceptance consequences

These are independently checked local facts or new cross-clause deductions, not new live results.

### E1. The revised message budget exceeds its own cap

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/debate/round2-B.md:55` adopts at least 20 steady sends. The same file at `:61` keeps bursts of 60, 100 and 130 and a maximum of 300 messages. Those required phases alone total **310**, even if the fresh question is part of steady traffic; separate smoke or retry sends add more.

Acceptance consequence: retain under/exact/over-boundary coverage but reconcile the budget before approval. For example, 40/100/130 plus 20 steady sends totals 290, leaving 10 sends for any additional smoke/fresh/retry attempts. Count attempts conservatively in the load budget, accepted identities separately in delivery accounting. If the budget runs out, preserve the incomplete phase rather than silently exceeding it. The under-boundary size need not be 60 to test the stated boundary.

### E2. The two instruments must not silently become two simultaneous observers

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:170` explicitly says two observers can make Orca slow and to run one. R2-B's response 12 proposes a live screen during the burst while also using the post-burst one-shot instrument. That is not automatically compatible with B's one-observer limit.

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/commands.py:270-272` constructs a fresh `Session()` for a one-shot observation, supporting A's distinction between fresh-store return evidence and retained visibility. `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/questions.py:3-6` says missing questions stay after a successful read and failed reads preserve state. At `:105-118`, successful merges explicitly set `in_window` false or true. Thus a visible retained row alone is insufficient, but a same-process successful re-read with `inWindow` true is useful current-return evidence; restarting is not the only conceivable way to obtain it.

Acceptance consequence: choose and document an instrument schedule. Use sequential fresh-store reads and attended UI phases, or derive explicitly timestamped current-window observations from the one running observer. Do not introduce concurrent extra polling to compare two instruments without acknowledging the changed experiment. Keep A's dual-purpose coverage, not an unnecessary concurrency requirement.

### E3. A final snapshot cannot by itself prove the required sequence

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:125` says the automatic live snapshot is overwritten every cycle. At `:127`, a one-shot writes a snapshot only when requested. Keeping the final file therefore does not by itself retain the first display, later source return, actual read gap or failed intermediate read.

Acceptance consequence: preserve text-free identity/time/status observations for each required checkpoint before overwrite. This belongs in the existing extract, not a new recorder. A timeline must identify which successful observation supports each before/after claim. Merely keeping the observer alive does not create that evidence automatically.

### E4. The binding block does not state the proposed priority rule

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md:58` requires one real sweep in the same session. At `:59`, inside the same iteration-4 block, the final sentence requires one scheduled sweep in that session. There is no supplied instruction that the latter sentence is waived by the former. The narrower condition is compatible with the broader one.

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:139` gives a historical host observation, not a current scheduler inspection. At `:138`, the file's freshness limit is a different property from how and when the run was triggered.

Acceptance consequence: prefer the successful scheduled same-session run; otherwise retain manual diagnostic evidence and record the missing scheduled evidence or an explicit owner ruling permitting substitution. “Fresh” and “scheduled in this session” are not interchangeable acceptance labels.

### E5. The sweep hazard includes options and duplicated output, not only a JSON question key

`/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/sweep/report.py:1001-1012` serializes both the full ask question and option labels/descriptions. `/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:135-136` documents backups and history, and `:143` shows sweep stdout and stderr redirected into a schedule log. `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.gitignore:255-256` establishes operator-local, never-posted reports; it establishes no sanitization guarantee for those destinations.

Acceptance consequence: a top-level field allowlist for published evidence is necessary but cannot alone establish “no question text stored anywhere.” Distinguish existing operator-local source storage from newly created validation copies; include stdout, options, backups and logs in the preflight whenever the validation itself invokes the writer. Do not claim that omitting `asks` at the observer reader proves the writer was text-free.

## Per-point verdicts

The table covers all 67 requested IDs: 11 structural, 33 content, 14 contradictions and 9 shared-assumption points. It intentionally omits U-NNN rows, which the requested verdict table does not ask for. “tie” means equal merit or complementary requirements with no defensible sole winner; it does not mean unresolved evidence can be called complete. Reasons identify qualifications the merge must retain.

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Front matter versus prose has no material effect on test coverage or acceptance. |
| S-002 | C | Absolute, up-front references explicitly distinguish checked source from historical and current-host claims. |
| S-003 | tie | All six questions have a decision and reason; table versus prose is secondary. |
| S-004 | A | Actor tags make owner-bound checks and delegated setup independently auditable. |
| S-005 | C | Safety requirements have explicit acceptance gates rather than only policy or mapping statements. |
| S-006 | B | A per-FR/per-NFR checklist exposes omissions most clearly once the test content is corrected. |
| S-007 | A | The per-artifact committed/posted/never-kept map makes publication boundaries easiest to review. |
| S-008 | B | Natural traffic, controlled bursts and fresh-question evidence have distinct counting purposes. |
| S-009 | B | A debt/disposition table is more actionable than C's ranked prose; correct the subject-text disposition. |
| S-010 | tie | Both local mappings and parent-to-FR tables provide adequate traceability. |
| S-011 | B | Numbered risks and mitigations make operational and scope failures easiest to check. |
| C-001 | B | Narrative plus extract is concrete and sufficient when both synthetic identity sets are retained. |
| C-002 | B | Publish ordinary-traffic counts and peaks, reserving recountable identities for approved test evidence. |
| C-003 | B | Explicit stdout disposal and question-field extraction avoid A's unsafe record premise. |
| C-004 | B | Bounded approval permits delegated setup; retain A's dedicated-terminal guard. |
| C-005 | B | Neutral controlled content, leak scanning and field allowlisting cover complementary disclosure routes. |
| C-006 | B | Lighter production sampling reduces terminal interference, provided rates and peaks are sample-bounded. |
| C-007 | C | Without independent accepted sender evidence, production sent and lost remain unknown. |
| C-008 | C | A successful read between accepted steady sends tests the intended condition even through outages. |
| C-009 | B | Independent under/exact/over-cap controls reveal more than a second 130; reconcile the total budget. |
| C-010 | B | A slow withheld-read probe is valid if labelled separately from ordinary live-loop loss. |
| C-011 | C | Accepted-id intersections, unresolved sends and complete-phase arithmetic prevent invented loss or zero. |
| C-012 | A | Timestamped fresh-store observations with `inWindow` plus a person witnessing visibility cover both claims. |
| C-013 | C | The explicit scheduled same-session clause stays outstanding unless met or changed by an owner ruling. |
| C-014 | C | Check text-bearing output before new validation copies, while distinguishing existing local source storage. |
| C-015 | C | Exact identity comparison, conflicts, time/scope limits and a nonempty actual join prevent vacuous V-8 passes. |
| C-016 | B | Three uncertainty fields and outcome-specific actions prevent filing the wrong sweep defect. |
| C-017 | B | The #706 result plus a conditional #954 update gives the clearest nonduplicating publication rule. |
| C-018 | A | An attributed owner-decision entry in both branches is directly auditable; keep C's rate-bounded no-loss phrase. |
| C-019 | B | Measured loss, observed rate, backoff/outage gaps and paging limits help prioritize the filed remedy. |
| C-020 | B | A notice on each downstream issue preserves both tracking threads. |
| C-021 | B | Verified absence can meet the present prohibition, stated separately for each checked subclaim. |
| C-022 | C | Required live inspection across ledger, question and detail surfaces tests presentation rather than source wording alone. |
| C-023 | B | Walking the entire register and probe-only list minimizes omissions; add C's historical-only state. |
| C-024 | A | A named evidence/documentation scope is easier to audit than a prose preference or test-assertion exception. |
| C-025 | C | Expected/observed behavior, revision/time, repetition and a regression expectation make defects actionable. |
| C-026 | A | Timed interactive use on real and test Runs with named checks directly covers the person-run requirement. |
| C-027 | B | A done-record tick list avoids another write; retain C's completed-linked-evidence condition. |
| C-028 | B | List replaceable human steps for #727 without building its tests or another tracking issue. |
| C-029 | B | A numbered parameterized command section in the record supplies reuse without a schema or second runbook. |
| C-030 | C | Explicit completeness and separate partial attempts preserve meaning; retention epochs apply where a live store is compared. |
| C-031 | B | An explicit total budget and one observer bound impact, but the revised phases must actually fit that budget. |
| C-032 | C | An action ledger separates write classes and stops on production writes without requiring body-bearing argv logs. |
| C-033 | C | Completed, completed-with-defects and blocked distinguish evidence completion from product success. |
| X-001 | B | The record contains subjects, so its explicit stdout disposal is the concrete safe capture correction. |
| X-002 | A | The dated historical record establishes a tested sender/binding recipe; current compatibility still needs a smoke check. |
| X-003 | C | “Real” does not waive the binding block's narrower scheduled requirement; manual substitution needs a ruling. |
| X-004 | B | Absence can satisfy a current prohibition without claiming anything about future figures. |
| X-005 | C | Neither a non-full flag nor another call to the same source supplies the missing sender denominator. |
| X-006 | tie | A and C require the person's witness; mechanical identity evidence complements rather than replaces it. |
| X-007 | B | Keep the delayed-read cap probe valid, but do not relabel it as loss during normal polling. |
| X-008 | A | Fresh-store source-return evidence and the person's live view answer different questions; schedule them safely. |
| X-009 | B | Exact-boundary coverage adds information; one valid over-cap loss already triggers filing. |
| X-010 | tie | A and C retain the owner's no-loss decision; iteration 4 predecides only the recurring-loss branch. |
| X-011 | A | The explicit documentation/evidence boundary excludes B's withdrawn test-assertion exception. |
| X-012 | tie | C supplies the before-copy check; A/B correctly identify existing operator-local storage as a distinct boundary. |
| X-013 | B | Separate comments leave a notice in each required downstream issue. |
| X-014 | B | Approved delegated test writes are sufficient; owner-only typing is not the safety invariant. |
| A-001 | tie | Combine historical setup evidence with independent boundary probes; all need explicit test-Run disposition. |
| A-002 | tie | B limits terminal exposure and A supplies the test-before-production guard; neither proves harmless co-use alone. |
| A-003 | B | Production minimization and stdout disposal correct the contradicted safe-record premise. |
| A-004 | tie | The shared single-call/no-paging model is useful, but cap selection and historical loss must be measured, not assumed. |
| A-005 | tie | B supplies the ordered join recipe; C preserves scheduled acceptance and pre-copy safety; neither alone is sufficient. |
| A-006 | tie | All preserve fork-only filing and the #727 boundary; the approved publication/write scope still needs explicit accounting. |
| A-007 | B | The three-field outcome table best implements the shared correction without asserting an unavailable historical cause. |
| A-008 | tie | No variant proves which package each production terminal and scheduled job actually executes. |
| A-009 | C | Run/message keys, unresolved identities and retained accepted sets make loss independently recountable. |

## Merge recommendation and remaining limits

Take B's compact record/extract and capture mechanics, A's actors/isolation/order/witnessed fresh-store checks, and C's identity accounting/completeness/defect fields. Reconcile the message budget, use one observer at a time, and give withheld-read probes and normal polling separate labels. Preserve the scheduled-sweep clause until an owner ruling changes it; scope the privacy check to source handling and validation-created copies rather than silently authorizing or forbidding all existing host storage.

No live sender, UI, schedule, current issue state, package provenance or performance result was checked. The material remaining risks are unapproved acceptance substitution, question-bearing output outside the published extract, and an experiment whose added readers or message count violate its own limits.
