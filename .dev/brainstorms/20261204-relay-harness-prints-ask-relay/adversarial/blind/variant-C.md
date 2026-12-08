# Issue 1142 requirements — delivery evidence and regression safety

## Outcome

The paid suite must measure relay delivery to the coordinator side without requiring the coordinator model to repeat a line. The harness prints the received relay body itself. This is not proof that a person saw it.
Separate changes cover missing decision markers and exclusion of synthetic asks by terminal title. Do not weaken real-session safety to make the paid cases green.

## Source key

All paths below are absolute. Requirement change lists use these keys. Line ranges describe the source inspected for this specification, not proposed locations.

| Key | File and verified evidence |
|---|---|
| H | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/harness.py`:70–87 coordinator wording; 314–330 terminal titles; 407–426 ticker; 438–465 real automation; 526–533 wait rule. |
| T | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/timing.py`:46–78 assistant-only counting; 132–140 body extraction; 185–202 loose mailbox matching; 306–365 busy verdict and facts. |
| P | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_terminal_asks_real.py`:108–137 pass rule; 149–194 C0; 197–285 C1–C3; 292–363 C4; 366–462 C5; 465–547 C6. |
| F | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/paid/test_harness.py`:141–165 timing tests; 622–642 brief pin; 675–710 mailbox-only failure pin. |
| R | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/relay.py`:125–169 relay body and transport; 209–245 send and receipt lifecycle. |
| RC | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/asks/commands.py`:44–62 command prints a JSON summary. |
| A | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/asks.py`:1–20 detection boundary; 76–108 human replies and marker fences. |
| Q | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/probes.py`:57–82 allowed reads; 560–606 worker parsing; 984–1021 tab map; 1841–1862 existing worktree listing. |
| M | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/models.py`:150–170 observation fields; 232–236 tab-map fields; 239–265 session asks. |
| J | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/cli/sweep/classify.py`:979–1043 joins both Dispatch and transcript-only rows. |
| W | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/core/WORKER-CONTRACT.md`:67–70 marker contract; 131 coordinator presentation; 139–151 S14 and safety net. |
| L | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`:24–26 marker and delivery rules; 35 approval boundary. |
| B | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/skills/sc-brainstorm-protocol/SKILL.md`:130–135 interactive question batch waits without a local marker instruction. |
| V | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`:341–350 conditional offer, findings decision and execution sign-off. |
| AT | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/asks/test_asks.py`:215–243 precheck; 258–305 send, body order, deduplication and retry. |
| ST | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/test_terminal_ask.py`:70–105 marker, selection and negative cases through report output. |
| SA | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/test_asks.py` — existing detector test surface. |
| SQ | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/test_probes_allowlist.py`:7–18 fake process seams and pinned probe contract. |
| SR | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/test_readonly.py` — existing read-only regression surface. |
| RT | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/test_report.py` — existing report regression surface. |
| CF | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/fixtures/captured-worker-show-1.json`:159–169 terminal handle and actual title field. |
| PF | `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/sweep/fixtures/captured-worktree-ps.json`:46–86 agents have pane keys and nullable display names; no title is established by that excerpt. |

## Decisions settling the seed questions

### D1. Choose option A, with deterministic harness printing

Read the actual relay body from the coordinator's received mailbox batch, validate it, then print that body from the harness. Use the same received-message reader for the ticker and C5. Do not print a body reconstructed from the ask ledger, and do not count harness printing as another delivery.
Reason: R:125–169 already sends the correct body. RC:56–62 has a machine-readable summary that need not change. H:419–426 disables the ticker for C5, so scraping ticker output cannot cover the production automation path. Option B would add output in the automation's agent session, not guarantee presentation to a person (H:451–454).
Production changes to R or RC are not required. Production owner-visible delivery remains a separate obligation.

### D2. Name the paid claim narrowly; retain the production contract

Use this wording in the suite description and evidence: “The real relay path delivers the exact ask body to the coordinator-side mailbox; the harness prints the received body. The suite does not verify presentation to the owner.”
C5 still proves that the real automation sends during a measured busy interval and that the coordinator subsequently reads the message. It does not prove arrival while the coordinator is executing its long tool call, immediate human notification, or model compliance.
Reason: T:185–202 observes a check result, not the mailbox's internal enqueue timestamp; T:306–350 explicitly requires reading after the busy call finishes. W:141 says a mailbox alone is not an owner-visible relay. Keep that sentence and W:131 unchanged; add only a paid-test scope clarification near S14. No production carve-out.

### D3. Use Orca terminal metadata, not tab-map text, for title exclusion

Reserve the exact, case-sensitive prefix `[IC-PAID] `, including its trailing space. H's terminal factory must prepend it, followed by a suite token and role. A title containing the text elsewhere, a partial prefix or a different case does not match.
Authoritative title source: Orca terminal metadata, joined by terminal identity. CF:159–169 verifies `worker-show`'s `terminal.title`. Q:984–1021 and M:232–236 show that the tab map supplies session identity, directory and handle, not title. Do not reinterpret a pane key or an agent display name as a terminal title.
For sessions without a Dispatch, require a captured title-bearing field from the existing `worktree ps` read before implementing that adapter. Its presence is UNVERIFIED; PF:46–86 does not establish it. If that read cannot supply the title, the title unit is blocked under the unchanged probe allowlist, not silently reduced to Dispatch-only support. This is a release gate, not permission to invent a field or suppress unknown sessions.
Unknown, missing, conflicting or ambiguously joined titles retain their asks. A production sweep excludes only positively matched synthetic asks and reports the exclusion reason while retaining the session row and raw evidence.
The harness's isolated sweep must still include its own synthetic asks. Use a harness-only inclusion token passed to every sweep invocation, including C0 and the real automation. It admits only the matching suite token in the exact scratch root and isolated HOME; it is absent by default. No global “include all tests” switch.
Reason: H:314–330 owns titles, H:430–454 supplies the real automation's environment, and J:989–1043 has both row paths. Filtering only Dispatch rows would miss the suite's main no-Dispatch cases.

### D4. Produce a branch-level inventory; fix verified pause sites

Audit every shipped skill entry point, its delegated references/templates, and command entry point for turns that stop for a person's answer. Search approval, confirmation, choice, sign-off, question and wait language; then read each candidate's surrounding branch. A literal search for two phrases is not an inventory.
Confirmed initial sites are B:130–135 and V:341–350. Fix only branches actually awaiting a decision: interactive questions, optional remediation acceptance and explicit sign-off. Non-interactive auto-proceed and ordinary completed reports must not acquire false asks. L:24–26 is already the canonical positive example.
Record each discovered pause as fixed, already compliant or excluded with a reason; record its exact source span and required marker output. The complete list is UNVERIFIED until that audit finishes. Do not claim these two sites are exhaustive.
Reason: A:4–10 deliberately recognizes three shapes, and W:67 requires marker production rather than free-text detection. Keep the detector's scope unchanged.

### D5. Ship three pull requests in this order

1. Relay harness and its free tests, paid claim wording and contract clarification.
2. Audited marker coverage and its free regression tests.
3. Title propagation, synthetic exclusion, isolated-suite inclusion and their free tests.
Reason: these have independent rollback surfaces. H/T/P/F define a test change; B/V/L define authoring changes; Q/M/J define production classification changes. The unknown title source must not delay the verified relay correction or be hidden in it.
The title pull request cannot land incomplete. Issue completion requires all three units, including its source-data gate.

## Numbered requirements and acceptance criteria

### R1. Extract received messages, not text coincidences

Changes: T, F.
Acceptance: one pure reader returns each validated incoming relay's transport identity, exact ask id, full body and first observation time. It accepts captured structured and JSON-encoded check-result forms. It requires a successful coordinator check result, exact subject `Ask relay`, status type and exact first body line `[ASK-RELAY] <ask id>`.
Reject matching substrings in prompts, assistant summaries, unrelated tool output, failed checks and malformed envelopes. Do not combine a subject in one message with an id in another. An id that merely prefixes another id must not match.
Replay of the same transport message counts once; distinct transport messages for one ask count twice. Do not deduplicate by ask id and thereby hide duplicate sends. Capture the actual message identity field before implementation; its current live schema is UNVERIFIED. Missing identity means unverified evidence, never a pass.

### R2. Print only verified bodies and measure the correct clock

Changes: H, T, P, F.
Acceptance: the harness prints each validated received body once, byte-for-byte apart from the output newline, and saves its origin as `coordinator_mailbox`. No message means no marker printed. No transcript injection or assistant-record fabrication is permitted.
Delivery duration uses worker marker/tool-use time to first observed received-message time, not harness wall-clock printing or ledger timestamp. Accept only `0 <= seconds <= 600`; the existing 120-second grace allows observing lateness, not extending the pass threshold (H:50–54).
A boundary fixture at 600 seconds passes; negative duration, 600 seconds plus a fraction, missing time and an unreadable transcript do not pass. Distinguish missing, late, malformed and duplicate evidence in failure notes.

### R3. Remove model wording from every relay assertion

Changes: H, T, P, F, W.
Acceptance: `wait_relay`, delivery time, relay count, C2 option-body extraction and C3 negative-relay checks all consume R1 messages. A valid received relay with no assistant echo passes; an assistant echo without receipt evidence fails.
Replace F's obsolete mailbox-only-fails fixture and brief pin. Keep the check/ack loop; remove the exact-echo demand. Preserve C4's separate Dispatch push observation as a separately named observation, not a relay-delivery prerequisite dependent on reply wording; measure that push from its received question message instead.
Suite, case docstrings and saved evidence use D2's claim. W keeps the owner-visible obligation and adds only the test limitation. Existing unrelated assistant-text helpers may remain if still used.

### R4. Keep independent delivery and settlement checks

Changes: P, F, AT.
Acceptance: for each positive relay case, require the matching delivered ledger row and nonempty receipt as well as the received body. A ledger-only success and a body-only success both fail. C0 must verify its own ask was accepted, not just find summary keys that exist on empty/failing sends (P:177–186).
Retain one-row checks, option order, source-session non-injection, real-answer versus nudge behavior, and independent settlement of simultaneous asks. A second distinct received relay fails even when the model echoes neither message. A replayed check batch is not a duplicate send.

### R5. Preserve C5's real-automation experiment

Changes: H, T, P, F.
Acceptance: no harness `relay_pass` executes during C5, even when a received message is missing. The only harness addition is read-and-print observation. Keep the closed busy window, ledger send time plus margin, arrival after window end, automation-run evidence, budget accounting and teardown.
Missing/open busy windows, missing receipt, unknown time or no automation run fail or block; they never become a pass. A free stub test makes `relay_pass` raise if C5 calls it. Another proves the same received-message observer works with the ticker disabled. Preserve busy evidence on assertion failure.

### R6. Audit and repair marker-producing pause sites

Changes: B, V, every additional audited noncompliant skill/reference/command, and a new free marker-coverage test under `/home/coder/workspaces/worktrees/IronClaude/issue-1142/tests/skills/`.
Acceptance: inventory covers every entry point and delegated pause template, with a disposition per site. Each actual decision branch explicitly ends its outgoing message with an unfenced, unindented `DECISION NEEDED:` line carrying the question and choices. Dispatch asks retain the preamble's ask channel. No invented ask id.
Tests check the instruction adjacent to each pause branch, not mere marker presence anywhere in a large file. Include mutation fixtures removing one branch's instruction while leaving another marker elsewhere; the coverage test must fail. Feed representative resulting messages through A and retain negative fenced-quote/non-interactive fixtures. Preserve L/W marker-sentence parity.
No paid relay case validates a skill's actual obedience: P:41–48 directly supplies the marker/selection prompts. State that limitation rather than claiming runtime skill coverage from C1.

### R7. Preserve title identity and fail open

Changes: Q, M, J, H, ST, SQ, RT, SR.
Acceptance: positively joined terminal titles reach both Dispatch and transcript-only session rows. Reserve the prefix only for harness terminals. Exclude matching synthetic asks from actionable ask reporting and relay input, while retaining their session rows and an explicit synthetic exclusion reason.
Free fixtures must cover both row types, missing/null/non-string titles, conflicting handles, ambiguous joins, two sessions in one worktree, exact prefix versus lookalikes, and a real person-started ask beside a synthetic one. A worktree title must never suppress all sessions in that worktree. Unknown title evidence must leave the real ask actionable.
Do not modify A's pure transcript detector to query titles. Do not add write-capable probes or broaden the probe allowlist. The non-Dispatch title capture in D3 is mandatory before this unit is declared implementable.
Filtering must not turn a previously observed ask into `reply_observed` merely because title exclusion removed it. Prove this with an existing pending ledger row; add a narrow eligibility handling change in R only if needed, without changing human-answer semantics.

### R8. Test the suite's synthetic inclusion exception end to end

Changes: H, Q, M, J, F, ST, SQ.
Acceptance: default production sweep excludes the tagged fixture. With the matching harness inclusion token, scratch root and isolated HOME, that same fixture reaches the real detector, classifier and relay input. Wrong token, another suite's token, ordinary HOME or another root cannot enable inclusion.
The prefix and token reach every harness terminal and every sweep environment: ticker, explicit passes, C0 sender, C4 worker and C5 automation. A stubbed sweep-to-relay test must fail if the title filter accidentally removes C1/C2 fixtures. No paid case may pass with an empty ask list.

## Per-case acceptance and adversarial checks

The free-test column names required tests or extensions, not tests claimed to have run. File keys resolve above.

| Case | What a passing case proves after the change | False-pass risk | False-fail risk | Required free guard |
|---|---|---|---|---|
| C0 | Costs/models resolve; pending ask enables precheck; fresh sender accepts this ask within startup bound. It is a pilot, not owner presentation. | Seeing `relayed`/`skipped` keys on failure or no-op. | Permission/startup failure mistaken for relay failure; title filter drops fixture. | AT precheck and refusal tests; F fresh-sender result tied to ask id, empty/failed summary rejected; R8 inclusion fixture. |
| C1 | No-Dispatch marker reaches coordinator mailbox once; receipt exists; nudge does not settle; real reply settles; source is not messaged. | Ledger alone passes; substring id matches wrong ask; exclusion falsely settles row. | Model fails to echo; check-batch replay counted twice; harness marker contaminates source. | F no-echo success, echo-only failure, replay and exact-id fixtures; AT/ST marker lifecycle and title exclusion with pending ledger row. |
| C2 | Pending selection body arrives once with every option in original order and remains pending. | Labels checked against ledger rather than received body; substring ordering masks duplicate/lost option. | Body split among transcript blocks; assistant paraphrase used as body. | F received-body extraction with split blocks and missing/reordered/duplicate options; ST selection fixture; SA long-pending fixture. |
| C3 | Unsent suggestion and fenced marker quote produce no row or received relay over three scans. | Empty/broken sweep or title exclusion makes all negative cases vacuously pass. | Matching quoted or tool-result marker text as an ask. | SA/ST negatives plus a positive control in the same sweep; F suggestion search uses received bodies only; unknown coverage cannot count as clean negative evidence. |
| C4 | Real Dispatch question arrives; polling delivery is one ask/receipt with no second send. Lost-push recovery remains unproved live. | Assistant push claim counted as transport; duplicates hidden by ask-id dedupe. | Coordinator never writes push-seen text; repeated FIFO delivery treated as new send. | F received question versus status distinction and replay identity; AT repeated-pass dedupe; SA Dispatch/marker identity join. |
| C5 | Real scheduled automation sends while coordinator is busy; coordinator reads after the window; body is printed by harness once; job is removed. | Ticker rescues automation; ledger start time misrepresented as exact network send time; missing busy facts accepted. | Busy timing overruns, receipt body unavailable until check, or schema drift classified as delivery failure. | F ticker-disabled observer and forbidden harness send; existing busy verdict negative fixtures; automation accounting/removal fixtures; R8 net environment fixture. |
| C6 | Simultaneous asks have distinct received identities and independent settlement; separate local crash/concurrency fixtures retain their guarantees. | Notes overwrite one ask; count unique ask ids rather than messages; local fixtures described as live process crashes. | Replay raises count; one malformed body causes the other ask to disappear. | F two asks/two times and per-id evidence; AT crash-retake/refusal tests plus two simultaneous callers; explicit duplicate-message fixture. |

## Landable work and paid reruns

1. **Relay unit:** implement R1–R5 and the free case-table guards. First capture the real check envelope without a model rerun if existing evidence is available. Land only after no-echo success and echo-only failure tests pass. R/RC retain their production output format.
2. **Marker unit:** complete R6 inventory and fixes. Run its free coverage checks and detector fixtures. No paid relay rerun is required solely for this unit: those cases do not execute the audited skills.
3. **Title unit:** first satisfy D3's non-Dispatch title-source gate, then implement R7–R8. Do not substitute invented fixtures for missing source evidence. Run all affected sweep read-only, probe, report and relay free tests.
4. After the relay unit, rerun C0 through C6 once within the existing budget and stop rules. All positive cases change their witness; C0 is the prerequisite and C3 guards accidental overmatching. Mandatory previously failing cases are C1, C2, C4, C5 and C6; C0 and C3 must remain green.
5. After the title unit, rerun C0 through C6 against the combined changes: every session's title and every relay invocation's eligibility changes, including the real automation. Do not rerun repeatedly to obtain green output. A stopped/skipped case is an open blocker, not a pass.
6. Preserve per-case timestamps, transport ids, received bodies, ledger receipts, busy facts, overlay identity, costs and cleanup outcomes. Compare the old missing-echo failure with the new no-echo delivery success without claiming historical failures proved a transport defect.

## Risks, exclusions and unverified claims

- **UNVERIFIED:** the complete list of missing-marker pause branches; D4/R6 define the required completion evidence.
- **UNVERIFIED:** exact live mailbox envelope/message-id fields. T:185–202 currently searches strings, which is insufficient for R1. Capture before coding; report schema mismatch separately from delivery failure.
- **UNVERIFIED:** an existing allowed read exposes terminal titles for sessions without a Dispatch. This blocks title-unit completion until demonstrated; unknown titles remain actionable meanwhile.
- **UNVERIFIED:** title persistence after session startup/renaming. Check the observed title for each harness session before paying for a case, or stop as a harness error.
- C5's `delivered_at` is the relay-pass timestamp, not a transport-server enqueue timestamp (T:314–317). Keep its margin-based claim; do not advertise exact network timing.
- Print received content only into the isolated paid evidence/output. Do not print unrelated mailbox messages or credentials, and do not echo test traffic into real source sessions.
- No arbitrary free-text ask detection, automated approval, changed answer semantics, generic terminal management, new notification channel, budget relaxation or automation cadence change.
- No proof that a person read a relay, no guarantee of exactly-once delivery across an actual process crash, and no live lost-push or 94-minute pending-selection experiment. P:262–265 and 335–337 already distinguish those fixture-only or unexercised claims.
- External research in the enrichment is snippet-only and was not independently verified here. No numerical external claim is required by this specification.
- This stage writes a specification only. No code changes, tests, paid sessions, commits or pull requests were run.
