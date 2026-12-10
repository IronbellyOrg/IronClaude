# Requirements specification: Observer v0.3 real-traffic validation

## 1. Purpose and completion standard

This work validates the shipped observer against live Orca traffic, not replayed fixtures.
It delivers a dated, reviewable evidence package and linked issue records, not a new dashboard release.
It must distinguish a product defect from missing source evidence, a measurement failure, and an operational setup failure.
A successful validation can find loss or another defect, provided the evidence is sound and the required follow-up is filed.
A blocked or incomplete experiment must never be reported as a successful check.

This specification was prepared on 2026-12-10. It contains requirements, not results of a live run.
No live Orca command, sweep run, host schedule check, or issue write was performed while preparing it.
Codegraph freshness was not supplied for this checkout, so verification used Read, Grep and Glob.

## 2. Authority and verified reference set

The seed constraints and the iteration-4 decisions take precedence over earlier analysis recommendations.
The following references give absolute paths and the exact lines checked for facts used below.
References describe this checkout or historical records, not the current state of the owner's host.

- S1: Seed constraints, success criteria and six open questions: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/seed-brief.md:30-53`.
- S2: Issue requirements and binding iteration-4 decisions: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md:48-64`.
- S3: Fixed read templates and prohibited observer actions: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/adapter.py:29-49`.
- S4: Questions have one read without paging; fenced and unidentified callers receive distinct errors: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/adapter.py:469-488`.
- S5: Retention has no closure source or read marker, a 1,000-record bound and a 100-row window signal: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/questions.py:1-24` and `:40-54`.
- S6: Failed reads preserve retained state; rows without identity are not retained; repeated identities are merged: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/questions.py:81-118`.
- S7: Window-full means exactly 100 returned rows, not measured loss: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/questions.py:140-142`.
- S8: Cycle interval and budget are 15 seconds, backoff is at most 60 seconds, and questions leave four worker-list calls per cycle: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/collector.py:41-47`.
- S9: One-shot, width, fixture, Run, snapshot and question options: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/commands.py:467-514`.
- S10: Sweep directory and positive maximum-age options: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/commands.py:515-531`.
- S11: The question snapshot contains identity, time, window status and counts, not subject or body: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/export.py:167-185`.
- S12: Plain-text export includes each question line's text: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/export.py:96-118`; that text includes the subject: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/view.py:1154-1169`.
- S13: Missing settled, frozen and cost labels, and the enabled dispatch join: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/view.py:127-147` and `:1421-1427`.
- S14: Source gaps, elapsed-time warning and synthetic-capacity warning: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:149-158`.
- S15: File lifecycle, schedule documentation and ledger prerequisite: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/docs/user-guide/observer.md:131-147`.
- S16: Source confirmations, probe-only facts and outstanding contracts: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:5-71`.
- S17: Historical V-8 result, commands and limitations: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/706/v8-runtime-check.md:3-33`.
- S18: Session fallback and forced-unknown conditions: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/sweep/classify.py:459-523`.
- S19: Worktree removal uncertainty is a separate result: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/sweep/classify.py:592-613`.
- S20: Historical missing-contract and kept-copy comparison: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/954/live-run-evidence.md:1-31`.
- S21: Sweep JSON includes full question text, and its report can include blocked questions: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/sweep/report.py:8-16`, `:435-454` and `:1001-1028`.
- S22: Observer sweep-file parsing drops the asks list: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/src/superclaude/cli/observe/sweepfile.py:1-5`.

## 3. Decisions settling the open questions

### D1. Keep both a repository record and issue links

Commit the checked, text-free evidence package under `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/`.
Post a dated summary and permanent package link on #1172. Post the same-session V-8 and scheduled-sweep results on #706.
The repository carries reproducible counts and verdicts; issue comments carry decisions, notifications and links.
The estimate's earlier issue-comment-only assumption does not override this deliverable choice.

### D2. Use controlled live bursts only in a newly created test Run

The owner creates a Run solely for this validation and uses an existing supported question sender within it.
Verify that sender's current interface and that its output is type question before starting counted phases.
Do not assume that a verb named ask produces the required message type; that mapping remains UNVERIFIED in S16.
Send 130 accepted question messages between two successful observer question reads, then allow two successful reads without new sends.
Target two such bursts, separated by recovery reads. Keep the observer running so retained identities remain available.
One valid burst with a confirmed missing identity is enough to trigger the iteration-4 decision to file a fix issue.
The second burst checks repeatability, not permission to disregard the first failure.
If 130 messages cannot fit between reads, report the achieved rate and mark the burst check incomplete.
Controlled live messages and ordinary coordinator traffic must have separate rows in the record. Neither may be called a fixture replay.
Reason: the test must cross the known window boundary without putting artificial load into a production Run (S1, S5, S8).

### D3. A person attends the live session

The story owner, or an explicitly designated person with Orca access, watches the live dashboard and witnesses the fresh-question steps.
An automated helper may calculate identity sets and prepare records. It cannot replace the person's visual observation.
The owner remains accountable for the decision record and the same-session checks required by iteration 4 (S2).
Reason: a one-shot text export does not prove that a person can see the question on the interactive screen.

### D4. Require a scheduled sweep, not merely a manual substitute

Current schedule installation is UNVERIFIED. Read the actual host schedule and record whether it exists and which checkout it targets.
The guide documents a 10-minute schedule but says it does not install one; its historical host note is not current proof (S15).
Observe one successful scheduled sweep and the V-8 comparison during the same attended session.
A manual sweep may assist diagnosis but cannot satisfy the binding scheduled-sweep clause in S2.
If no schedule exists, record an operational blocker and obtain the required host setup separately. This issue does not silently install a job.
Reason: scheduled file freshness is part of the integration being validated, not an assumed prerequisite.

### D5. Leave release 1.105 to #727

The done record shall explicitly say that tests replacing person-run validation remain with #727.
Do not create a duplicate general automation issue or implement those tests here.
Specific newly observed defects still receive their own issues, with regression expectations, under FR-009.
Reason: this is the smaller allowed outcome and does not cross #727's build gate (S1, S2).

### D6. Use not applicable for absent token and subtotal figures

Write: not applicable, no such figure is presented on the checked live surfaces.
Do not write met by absence, because absence does not test correct presentation of a future figure.
Absence alone is not a defect under this scope. A misleading figure, missing caveat or unsupported inference is a gap to file.
The claim remains provisional until the live and source inspection required by FR-006 has checked all named surfaces.
Reason: the two-criterion verdict must distinguish actual observed behavior from a feature that does not exist.

## 4. Functional requirements and acceptance checks

### FR-001. Establish an attended, reproducible session

Maps to REQ-1172001 and REQ-1172004.
Record UTC start and end, checkout revision, operator role, live Run identities, terminal width and observer invocation.
Include at least one ordinary active Run read without injected traffic, plus the separate test Run.
Plan an initial 30-minute attended window covering normal traffic and a scheduled sweep; extend if required evidence is missing.
A quiet ordinary Run is valid context but is not evidence of delivery reliability under load.
Record exact successful read intervals rather than assuming the configured 15 seconds (S8).
Acceptance: the record identifies every source and phase, and at least one ordinary live worker row was inspected by the person.

### FR-002. Measure delivery by independent identities

Maps to REQ-1172001 and REQ-1172002.
For each counted phase, form S from accepted sends with confirmed message identities and R from identities observed during the phase and its drain reads.
Use the pair of Run identity and message identity, never screen row count or question wording, as the key (S5, S6).
Read equals the number of distinct identities in the intersection of S and R.
Lost equals the number of identities in S absent from R after the stated drain reads, provided send and read evidence is complete.
Record attempted sends, accepted sends, failed sends, duplicate observations, unmatched source identities and unresolved sends separately.
A send without an accepted identity is unresolved, not a successful send and not confirmed loss.
Enforce accepted sent equals read plus lost only for phases with complete reconciliation.
For ordinary traffic, require an independent sender-side identity count before claiming sent or lost; otherwise label those values unknown.
Acceptance: recomputing the set differences reproduces all published counts without reading any question text.

### FR-003. Cover steady traffic and the live window boundary

Maps to REQ-1172001 and REQ-1172002.
Send at least 20 accepted steady-phase questions in the test Run, with a successful question read between consecutive sends.
Then perform D2's two bursts, recording actual first and last send times and bracketing read times for each.
The fresh-question case may be one of the steady-phase questions. Keep controlled sends below the 1,000-record bound.
Record window-full observations, source failures and observer restarts for every phase.
A window-full flag alone is possible truncation, not proof of loss (S7).
Acceptance: steady and burst tables have separate counts and the burst timing proves that the intended boundary was crossed.
If interruption prevents a valid burst, retain the partial attempt and rerun a separately identified phase; do not silently combine them.

### FR-004. Prove a fresh unanswered question survives observation

Maps to REQ-1172001.
Confirm the new identity was absent from the baseline, then have the test sender create the question in the dedicated Run.
Before the measured observer read, establish from sender identity metadata and the person's source view that it exists and is unanswered.
Observe it on the dashboard and record its identity and time. Keep it unanswered through a second successful question read.
The person must confirm the same question is still visible after that read; retain only identity metadata and a witnessed yes or no result.
Do not acknowledge, consume or answer the question between the two reads.
Answering after this check is optional and only through the test Run's coordinator path, never the observer.
Acceptance: baseline, send, first display and post-read display are ordered and tied to the same identity, without captured screen text.
An answered question remaining listed is expected, not a failure, because there is no closure source (S5).

### FR-005. Apply and publish the burst-loss decision

Maps to REQ-1172002.
For any valid burst with confirmed loss, record the owner decision as file a fix issue and link that issue.
State in the fix issue that question text must not be persisted and that the remedy must retain a read-only observer.
Notify the owner of #726 and #727, linking the measurement, decision and fix issue on both issues.
If no valid burst loses messages, record no loss observed at the measured rates and obtain an explicit owner decision to accept the bounded behavior for this validation.
Do not infer unlimited reliability or repeal the earlier burst-loss evidence.
Acceptance: #1172 links the decision and both downstream notifications; confirmed loss never ends with an accept-only disposition.

### FR-006. Write criterion (a)'s presentation verdict

Maps to REQ-1172003.
Inspect the live worker ledger, question view, linked-session detail, counts, ages and permitted text-free snapshot fields.
Check that elapsed time is an age or freshness measure, never a completed-work measure.
Check that missing cost, settled and policy-frozen values are unavailable, never numeric zero or inferred progress (S13, S14).
Check for token, subtotal and total-spend figures and apply D6 separately to absent figures.
Name every checked source file and line span, including the guide sentence at its freshly verified location.
Acceptance: each sub-claim has pass, fail or not-applicable with evidence; unchecked surfaces remain UNVERIFIED rather than implied passes.
Any gap has a linked fix or issue before REQ-1172003 is complete.

### FR-007. Write criterion (b)'s source-contract verdict

Maps to REQ-1172003 and REQ-1172004.
Use S16 as a checklist, not as proof that every historical observation holds on the current host.
For each dependency used in the live view, record confirmed here, historical only, unsupported or UNVERIFIED.
Cover worker identity, question identity, Run attribution, available denominators, missing fields and source errors.
Inspect whether unknown coverage and partial reads are labelled rather than reported as complete or empty.
Repeat V-8 against the scheduled sweep and observer rows from overlapping Run scope in the same session.
Compare the exact observer dispatch identity with the sweep key after its literal orca: prefix, without normalizing away differences.
Record matched, observer-only, sweep-only and conflicting identities, plus collection times and coverage limits.
Acceptance: at least one shared live identity joins correctly and unmatched identities have explained scope, timing or source limits, or a linked defect.
The earlier 36-of-36 result is historical support, not a substitute for this run (S17).

### FR-008. Investigate the undetermined sweep result

Maps to REQ-1172004 and REQ-1172003.
Record the scheduled sweep's start, finish, exit status, root, Run scope, report time and classification totals.
Group undetermined session rows by rule and text-free reason category; record unreadable sources and missing contract counts.
Keep session classification separate from safe-to-close or worktree-removal uncertainty (S18, S19).
Inspect whether the observer displays the same class and coverage limits for shared rows.
Compare with #954 before filing another issue; refresh its current issue status during execution, since that status is UNVERIFIED here.
S20 supports a historical missing-contract explanation for specific rows, not a universal explanation of the original 201 sessions.
The issue-summary claim about 344 rows and 194 missing contracts remains UNVERIFIED until its original evidence is checked.
Acceptance: #706 links this session's V-8 and scheduled-sweep record and #954, and #1172 links that comment.
File a separate sweep defect only for a distinct reproducible failure, not merely because the undetermined count is high.

### FR-009. File and link defects separately

Maps to REQ-1172004 and REQ-1172003.
File each distinct high or medium defect as its own issue in IronbellyOrg/IronClaude, linking related work rather than duplicating it.
High includes production safety violations or disclosure; medium includes lost questions or a misleading interpretation affecting supervision.
Each issue contains revision, UTC time, safe reproduction steps, expected and observed result, affected requirement and text-free evidence.
Include a concrete regression expectation and whether it was observed once or repeated.
Lower-severity observations may stay in the evidence record but cannot be hidden inside a passing verdict.
Acceptance: every high or medium finding has its own linked issue or an explicitly identified existing issue for that same defect.

## 5. Non-functional requirements and safety gates

### NFR-001. Keep production and observer paths read-only

Maps to REQ-1172001 through REQ-1172004.
No observer action may send, acknowledge, reply, bind a Run, dispatch, retry, approve, merge or terminate anything (S3).
All test-caused Orca writes must target the Run created for this test; never create a fresh question in a production coordinator Run.
Use an existing correctly bound terminal for production question reads; do not rebind a production coordinator to make the test work.
Ordinary source retention of test messages is not an evidence copy. Do not export their content from Orca.
Acceptance: the action ledger separates source reads, local evidence writes, issue writes and test-Run-only source writes.
Any unexpected production write stops the session and is a high-severity finding.

### NFR-002. Persist no question text

Maps to REQ-1172001 through REQ-1172004.
Evidence may contain counts, identities, timestamps, fixed status labels and reason categories, but no question wording, subjects, options or message payloads.
Do not save screenshots, terminal recordings, question-bearing stdout, raw source replies or copied transcripts.
Use a narrow projection of the snapshot's question identity fields for counted evidence (S11).
Do not assume plain-text export is safe for arbitrary subjects: S12 shows that subject text is included.
A further privacy hazard is verified: sweep reports can contain open-ask and blocked-question text (S21).
Dropping asks in the observer reader does not undo the sweep writer's persisted content (S22).
Before allowing the scheduled sweep in this test, verify a text-free execution scope or an already-supported safe publication route, including history, backup and cron-log outputs.
A safe sweep route for arbitrary question-bearing traffic is UNVERIFIED by this specification.
If it cannot be established, block the scheduled-sweep step and file the privacy gap; do not run first and redact later.
Acceptance: all generated copies pass a field allowlist review before repository or issue publication, and the sweep privacy prerequisite is evidenced.
A privacy blocker is not permission to change source or build #727 functionality.

### NFR-003. Preserve uncertainty and interruption evidence

Maps to REQ-1172001, REQ-1172003 and REQ-1172004.
Fenced callers, missing terminal identity, missing send identities and unsuccessful reads make affected measurements incomplete, not zero (S4, S6).
Record observer restarts as new retention epochs; do not compare their cumulative counts as one uninterrupted store (S5).
Record stale or missing sweep data, differing Run scopes and collection-time skew before interpreting an unmatched join.
Do not deliberately disrupt production services to create negative cases.
Acceptance: every table has a completeness status and reason; outages and partial attempts remain visible in the package.

### NFR-004. Keep evidence reproducible and the scope narrow

Maps to REQ-1172001 through REQ-1172004.
Record exact commands actually used, with question content excluded; retain only commands whose arguments do not reveal that content.
Verify the current sender interface and any unverified source behavior at execution time, not from an invented command recipe.
No source change, new monitoring service, automatic answer path, scheduler installation or dependency is required by this work.
Choose filing over implementation for discovered gaps; later fixes have their own scope and regression checks.
Acceptance: the deliverable diff is evidence and documentation only, with no build work from #727 and no release 1.105 implementation.

## 6. Evidence package, publication and final gate

The committed package shall contain a dated narrative, a text-free measurement table and identity ledger, both criterion verdicts, a defect index and a done record.
All shall live beneath `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/`; raw sweep reports and snapshots are not automatically committed.
The narrative shall include operator witness, test-Run boundary, revision, times, actual invocations, successful read counts and interruptions.
The measurement table shall include phase, source kind, accepted sent, distinct read, confirmed lost, unresolved, window-full count and completeness.
The identity ledger shall support independent recounting without question text or a question-text hash.
The defect index shall distinguish new defects, existing linked defects, operational blockers and remaining UNVERIFIED claims.
The done record shall explicitly leave release 1.105 with #727 and state whether validation completed, completed with filed defects, or is blocked.

| Parent criterion | Required local evidence | Required publication | Completion gate |
|---|---|---|---|
| REQ-1172001 | FR-001 through FR-004; NFR-001 through NFR-004 | Dated record linked on #1172 | Exact counted phases and witnessed fresh-question survival exist |
| REQ-1172002 | FR-002, FR-003, FR-005 | Decision on #1172; #726 and #727 notified | Owner disposition follows measured result and iteration 4 |
| REQ-1172003 | FR-006, FR-007; shared safety checks | Two verdicts linked on #1172 | Files named, unsupported coverage explicit, every gap fixed or filed |
| REQ-1172004 | FR-008, FR-009; shared safety checks | Each defect linked; V-8 and scheduled sweep on #706; #954 linked | Same-session evidence exists and all high or medium defects are accounted for |

Filing a product defect can complete its required disposition. Filing a blocker does not fabricate a missing live measurement or scheduled run.
The parent #1171 may tick its carried-over criteria only from the linked completed evidence, not from this specification.

## 7. Regression risks, exclusions and unchecked claims

Highest risk: copied question text, an accidental production write, or a false zero-loss claim based on incomplete sender evidence.
Next risk: treating all undetermined sweep values as one bug, using stale data for V-8, or substituting a manual sweep for the scheduled check.
Boundary risks: duplicate identities, exactly 100 returned rows, retention eviction, restarts, missing source fields and unreadable contracts.
Inspect naturally encountered boundary behavior, but do not expand this work into a new automated regression suite.
Synthetic fixture capacity, remote fleets, durable message history, token accounting, cost collection and new answer or voting interfaces are out of scope.
No original historical loss figure or undetermined-session total is presumed reproducible on today's host.
Current scheduler installation, current #954 issue status, sender command syntax and a privacy-safe scheduled sweep route remain UNVERIFIED until execution.
No live performance, message delivery or UI result is claimed by this document.
