# Round 1 opening statement: Variant A (architect: maintainability and extension scaffolding)

Code and records re-read for this statement on 2026-12-10, with Read and sed (codegraph not used):

- `src/superclaude/cli/observe/export.py:96-125`
- `src/superclaude/cli/observe/view.py:1154-1172`
- `src/superclaude/cli/observe/commands.py:259-285`
- `src/superclaude/cli/observe/questions.py:18-23`
- `src/superclaude/cli/observe/adapter.py:28-34`
- `src/superclaude/cli/sweep/report.py:1-20,435-456`
- `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md:10-40`
- `docs/user-guide/observer.md:75-78`
- `.dev/issues/1172/issue-summary.md:56-64`

## Position summary

Variant A treats the validation as a small, repeatable pipeline: read-only instruments, one isolated test Run, a counts-only evidence store, and the places it is published. It grounds the test-Run write path in the only dated test of it (t17). It separates owner and agent duties step by step, and it leaves a parameterised runbook and a versioned evidence file that a later run and #727 release 1.105 can reuse. A has real defects in its capture command, its control burst and its production-traffic method. The best final spec keeps A's skeleton and takes B's capture and burst mechanics and C's accounting and privacy rules.

## Steelman

### Variant B (refactorer)

Strongest version: B makes the measurement deterministic and cheap. Loss comes from one fixed 100-row read with no paging (`adapter.py:469-512`, `questions.py:22`). So a single `--once` read after a burst models exactly the worst case of a live loop (B section 1 item 2, R-4). No terminal timing race is involved.

What B gets right:

- **Stdout to `/dev/null`.** B is the only variant that sends every question-read's stdout to `/dev/null` and pulls only the `questions` group out with `jq` (FR-002). The code backs this: `export.py:110-111` writes `f"{q.qid} | {q.text}"`, and `view.py:1164` builds `text` from the age, `q.subject` and the reason.
- **Boundary bursts.** Bursts of 60, 100 and 130 (FR-004) show both sides of the boundary, including the `windowFull` false alarm at exactly 100 (U-008). A fresh Run for each burst removes cross-burst contamination.
- **Peak rate from one read.** B gets the peak rate by bucketing `createdAt` from a single read (section 3), so nobody has to sit in a production coordinator's terminal for an hour.
- **Owner go before writes.** B asks for the owner's go in chat before any Orca write, naming the Run, the bursts and the message (FR-001).
- **Thorough analysis.** B walks every row of the unverified register (FR-010), keeps three "could not determine" fields apart with an outcome table that includes "not reproduced" (FR-013), and writes a fix issue that names the 60 s backoff gap and the absence of paging (FR-008).
- **Debt table.** B adds a debt table (section 8) and opens the PR with `/sc:pr-submit --monitor 3`, as CLAUDE.md requires.

Critique:

1. **The person's look at the dashboard becomes optional.** B makes the interactive screen "optional and not part of any acceptance check" (OQ-3, FR-006). The issue's first sentence is "A person uses the observer dashboard ... on real Orca Runs" (`issue-summary.md:24`), and REQ-1172001 asks for a question "shown before and after a read". Width-bound `--once` captures at 160, 116 and 80 (FR-014) exercise the renderer, not a person's use of the live screen.
2. **Facts already tested are marked UNVERIFIED.** B lists U1 ("`send --type question --to run:<id>` is accepted into a throwaway Run") and U3 ("whether `run-create` binds the terminal") as UNVERIFIED. `t17-sample.md:19-20` records both as done on 2026-11-11: "`run-create` ... (creates and binds the Run)", and 5 `--type question` messages sent with `send --to run:<id>` came back as 5 of 5 question rows. B therefore plans a smoke step (R-2) and owner terminal handling for something already established.
3. **The production "lost" bound is circular.** B's bound for production loss compares the snapshot ids with a `check --all` count taken in the same terminal. B itself admits the bound "comes from the same Orca command the observer uses" (section 3). It adds a write-free read but no independent evidence.
4. **No owner step when nothing is lost.** "Accept, not reproduced" is applied by rule with no owner step (FR-008). REQ-1172002 says "has an owner decision recorded". The iteration-4 rule decides only the loss branch ("record 'file a fix issue' if bursts lose messages again", `issue-summary.md:58`), so the no-loss branch is not pre-decided.
5. **Fresh Runs leave debris.** A fresh Run per burst (FR-004) multiplies the test Runs left in Orca, which is shared assumption A-001.c, and B names no cleanup.

### Variant C (QA)

Strongest version: C is the most epistemically careful variant.

- **Unresolved sends.** A send without an accepted identity is "unresolved, not a successful send and not confirmed loss" (FR-002). Sent = read + lost is enforced only for complete phases, keyed by (Run id, message id), which is the #726 key.
- **No zero loss without a sender.** C refuses to report sent or lost for ordinary traffic without an independent sender-side count. That is the honest reading of X-005.
- **Sweep privacy.** C found a verified privacy hazard nobody else saw. `report.py:8-11` documents the JSON key `asks` with `question` "(sanitized, never cut)", and `report.py:450` puts `blocked_question` into the Markdown table.
- **Run bookkeeping.** C records observer restarts as new retention epochs and gives every table a completeness status (NFR-003). It has a three-way done status, and a filed blocker never stands in for a missing measurement (section 6).
- **V-8 join.** C joins V-8 on the exact id without normalising it (FR-007).

Critique:

1. **No concrete artifacts.** C names no file, no command and no message body (C-001, C-003, C-005). An implementer must invent the capture recipe. That recipe is exactly where A went wrong (X-001), so leaving it unspecified moves the risk instead of removing it.
2. **The sweep is probably blocked from the start.** D4 makes a scheduled sweep mandatory and "a manual sweep ... cannot satisfy" it. NFR-002 also blocks the sweep step until a text-free route is proven, and C itself says that route is UNVERIFIED. The guide says nothing installs the job (`docs/user-guide/observer.md:139`), and C forbids installing one. So REQ-1172004's #706 record is likely blocked before the run starts. The binding Decided line says "one real sweep" (`issue-summary.md:58`); "scheduled" appears only in the Take-into-account note (`:59`).
3. **The burst rule may never fire.** C requires 130 sends to fit between two reads of a running observer, or "mark the burst check incomplete" (D2). A-004.c (send rate) is unverified. If the CLI cannot send 130 in 15 s, the iteration-4 rule can never fire, although loss is defined by more than 100 arrivals between reads (`observer.md:77`: "a burst of more than 100 rows between reads may be lost"), not by wall-clock seconds.
4. **"Not applicable" leaves #1171 nothing to tick.** D6 says "not applicable" for the token and subtotal sub-claims. The criterion is a prohibition, and #1171 must tick it (`issue-summary.md:64`). "Not applicable" reads as unchecked.
5. **The fresh-question evidence is thin.** In FR-004 the evidence is a "witnessed yes or no" with no `inWindow` value or read times, so it cannot be re-checked mechanically. A keeps both the mechanical evidence (R0, R1, R2 with `inWindow`) and the person's confirmation.

## Strengths claimed

1. **The test-Run write path is grounded in the only dated test of it (K-23, X-002).** A cites `t17-sample.md:19-20`; the record shows `run-create` "creates and binds the Run" and `send --to run:<id>` with `--type question` read back 5 of 5 as question rows, with only `question` types returned (t17 table). B (U1, U3) and C (D2, "verify that sender's current interface") treat this as open. The diff analysis rules X-002 for A.
2. **Terminal isolation as a hard rule (FR-003, U-003, rated High).** Because `run-create` binds the calling terminal, A forbids running it in the agent's own terminal or any coordinator's terminal, and stops the test-Run steps if no separate terminal exists. B leaves the terminal to the owner (R-2) and C to "the owner creates a Run". Neither states the failure mode: rebinding a live coordinator terminal is a production write by side effect.
3. **Ordering guard that protects production (FR-008 and the risk row "production loop starts only after FR-007 passes", U-004, rated High).** Whether `check --all` consumes is UNVERIFIED (register lines 46-47). A tests non-consumption on the throwaway Run before any production read, and files a high bug if an id vanishes below 100 rows. Neither B nor C orders the phases this way. If the read did consume, B's E1 and C's FR-001 would take production questions away from a live coordinator. (t17's two reads 6 s apart returned "identical, same order" ids, which is weak prior support, but from the creating terminal only.)
4. **Extension scaffolding with a named consumer, not speculation (FR-021, FR-022, C-029, U-002).** #727 release 1.105 is "tests that remove the need for human validation" (`issue-summary.md:62`). A gives it an input shape: an evidence file with `schemaVersion: 1` and closed groups. It also gives a runbook in the shape of the existing `.dev/issues/409/live-test-guide.md` (present in the checkout), with Run ids, duration and burst sizes as named parameters, so "a later run changes parameters, not steps". B commits a record and an extract but no repeatable procedure. C commits neither. A repeat for v0.4 or for 1.105 otherwise means reverse-engineering prose.
5. **Owner and agent split per requirement (S-004).** Every FR carries O, A or O/A. The binding block assigns specific acts to "the owner of this story" (`issue-summary.md:58-59`). A's tags make that split checkable in the record ("the record names the actor of every step", OQ 3). B and C have no per-requirement actor.
6. **A live person's use of the dashboard with concrete checks (FR-017, C-026).** The owner uses the dashboard interactively for at least 15 minutes on a production Run and on the test Run, with five named checks: window-full notice after 130, question text shown on screen, sweep columns joined, the no-source token, and no `SYNTHETIC FIXTURE` banner (`view.py:1349-1353`). This matches the issue text better than B's optional look and is more specific than C's "watches throughout".
7. **The fresh-question evidence is both mechanical and witnessed (FR-007, C-012).** A records ids, three read times and `inWindow` at R0, R1 and R2, plus the owner's confirmation. The record is reproducible (NFR-003) and also satisfies "shown".
8. **Correction of the seed brief's pointer (K-15).** A states first that `classify.py:593-613` is `removable()`, the worktree column, which "ends in 'could not determine' by design". It requires the record to say which field carried 201-of-201 before filing (FR-015). All three agree (A-007), but A makes it a precondition to filing.
9. **Committed, posted and never kept (section 7).** A's map has a third column for what is never kept: raw snapshots, the write log, and question or screen text. Deletion becomes an explicit architectural boundary. NFR-005 adds temp folders with mode 700 and files with mode 600, removed at the end.
10. **Phase checkpoints (NFR-006).** Each phase writes its counts before the next starts, and a cut phase is "rerun whole, never stitched". This is the same principle as C's separately identified rerun, stated as a pipeline invariant.

## Weaknesses identified in other variants

1. **B, interactive use made optional** (OQ-3, FR-006). This conflicts with "A person uses the observer dashboard" (`issue-summary.md:24`) and with the "shown" in REQ-1172001.
2. **B, settled facts re-opened** (U1, U3). This contradicts `t17-sample.md:19-20`.
3. **B, the no-loss branch decided by rule with no owner** (FR-008). This conflicts with "has an owner decision recorded" (REQ-1172002). The iteration-4 rule covers only the loss branch (`issue-summary.md:58`).
4. **B, "bounded" production loss is circular** (section 3, admitted in its own text).
5. **B, more test Runs left behind.** It adds Runs per burst with no cleanup or closing statement (FR-004; A-001.c).
6. **C, the specification is not executable as written.** It names no files, commands or message content (C-001, C-003, C-005). "Verify the current sender interface ... not from an invented command recipe" (NFR-004) throws away the dated t17 recipe.
7. **C, a likely self-inflicted block on REQ-1172004.** It requires a scheduled sweep (D4) when the guide says nothing installs one (`observer.md:139`), forbids installing it, and adds a privacy gate whose route C itself calls UNVERIFIED (NFR-002).
8. **C, the burst may stay incomplete forever** (D2, X-007). Loss is defined per read interval, not per wall-clock second (`observer.md:77`). A post-burst read is the defining case.
9. **C, "not applicable" for a prohibition** (D6). #1171 cannot tick an item that reads as unchecked.
10. **C, keeping one observer running (D2, X-008).** For an agent this needs a TTY or PTY (`commands.py:401-404` exits 2 without one). It tests the observer's in-memory retention rather than whether Orca drops rows, which is what the burst decision is about.
11. **C, the fresh-question acceptance keeps only a witnessed yes or no** (FR-004). It is not mechanically re-checkable.

## Concessions

1. **X-001, A is wrong.** `run_once` prints `record_text(view)` whenever `--width` is unset (`commands.py:273-279`). Each record line is `f"{q.qid} | {q.text}"` (`export.py:110-111`), and `text` includes `text_of(q.subject)` (`view.py:1164`). A's claim "record text, no question text" (section 2 correction) and the unredirected capture command (section 3 item 1, FR-004) would put every production question subject on the owner's terminal and in its scrollback. Adopt B's `> /dev/null` and `jq` extraction of the `questions` group. Contradicted assumption A-003.c falls on A.
2. **The control burst does not isolate anything as designed.** By FR-010 the test Run already holds the 20 steady questions and the fresh one, about 21. A 90 control burst takes it to about 111, so the control read returns 100 rows with `windowFull` true. It cannot "separate cap loss from any other loss" cleanly. Adopt B's fresh Run per burst (or a fresh Run before the steady phase), and B's 100 burst to show the false alarm.
3. **Production reads (C-006, A-002.b).** A 60- to 120-minute loop every 15 s in a live coordinator's terminal is the most intrusive of the three plans. B's two reads 60 minutes apart, with `createdAt` bucketing, give the rate and the peak from Orca's own history at a fraction of the exposure. Adopt B.
4. **X-005.** "`lost: 0` when no read had `windowFull` true" overclaims. As the diff analysis shows, it also depends on reads not consuming and on no read being missed. Adopt C: "sent" and "lost" are unknown without a sender-side count. Report "read" and `windowFull` counts only.
5. **C-011 and U-017.** A's "sent = send calls that exited 0" has no unresolved category. Adopt C's unresolved sends, (Run id, message id) key, and reconciliation enforced only on complete phases.
6. **X-012.** A's NFR-001 says no "kept temp file holds question text". Yet FR-014 deliberately writes the sweep's `latest.json`, whose `asks` key holds the question (`report.py:8-11`), into the default `.dev/sweeps/`. A is internally inconsistent here. C found a real hazard. I qualify C's remedy below.
7. **X-003.** A's "scheduled if the job exists, else manual" silently resolves a conflict in the binding text ("one real sweep" at `issue-summary.md:58`, "one scheduled sweep" at `:59`). B's R-8, which asks the owner in one line, is the better handling.
8. **X-014.** The agent making the `run-create` and `send` writes with no explicit owner go is weaker governance than B's FR-001. Keep A's FR-003 isolation rule, and put B's go in front of it.
9. **C-002.** Committing production message ids in `productionReads` (FR-021) is unnecessary disclosure. Adopt B: counts and peaks only for real Runs, and ids only for the test Run.
10. **C-023.** A's criterion (b) table covers only the register entries "touched by this run". B's walk over every row of `unverified-register.md:41-67` is complete, and completeness is what "marks unsupported coverage" needs.
11. **C-015, C-016, C-019.** B's V-8 steps (ledger prerequisite, `sweepLifecycle` count, odd-form ids, `bound_reached`), its three-field outcome table and its fix-issue content (60 s backoff gap, no paging) are more specific than A's.

## Shared-assumption responses

- **A-001: QUALIFY.**
  - (a) is backed by `t17-sample.md:19-20`.
  - (b), "newest 100 kept", is not established. `questions.py:22` only says a full read "may have lost older ones". The first burst must record which ids were dropped (oldest or newest) before any expectation is used, and the fresh-question check must run in a Run well below 100 rows.
  - (c) needs one explicit line: leftover test Runs are listed in the record, and the owner states whether they need closing.
- **A-002: QUALIFY.**
  - (a) is accepted.
  - (b) holds only for a small number of reads (B's two), not for A's 60-minute loop.
  - (c) must be tested on the throwaway Run before any production read (A's FR-008 ordering). The two t17 reads with identical ids, 6 s apart, are weak support from the creating terminal only.
- **A-003: QUALIFY.**
  - (a) is accepted (`export.py:167-189`).
  - (b) should be limited: test-Run ids may be committed, production Runs get counts only, and crontab lines are filtered to `superclaude` lines (A's FR-001).
  - (c) is CONTRADICTED and conceded: stdout of every questions read goes to `/dev/null`.
- **A-004: ACCEPT** (a), with conditions:
  - (b): the record must state any mismatch with PR #586's "30 lost" rather than assume it.
  - (c): if the CLI cannot exceed 100 sends inside one interval, the burst still counts as "more than 100 between reads" (`observer.md:77`), and the send duration is recorded.
- **A-005: QUALIFY.**
  - (a), (b) and (d) are accepted.
  - (c) needs B's `sweep ledger` prerequisite step.
  - The sweep's local `latest.json` holds question text (`report.py:8-11,450`). It must stay gitignored and unread by the agent, only counts and text-free reason categories are extracted, and the hazard is recorded as a finding for the #781 owner. It must not be blocked: the binding decision requires the sweep.
- **A-006: QUALIFY.** Owner approval of this spec covers the comments it names (#1172, #706, #726, #727, #954) and bug issues filed under the stated severity scale. Any GitHub write outside that list (for example A's #1171 comment) needs its own go.
- **A-007: ACCEPT.** Both (a) and (b) hold. B's three-field split is the best execution of it.
- **A-008: QUALIFY.** Record `command -v superclaude` and `superclaude --version` in the terminal that actually runs each read, not just in the agent's shell. If the production terminal runs another copy, the record names it. No variant does this today.
- **A-009: QUALIFY.**
  - (a) stays UNVERIFIED until the first send. A send with no returned id is "unresolved" (C).
  - (b) is supported for 5 messages (`t17-sample.md`).
  - (c) is confirmed as server-side filtering for types (t17: "only `question`"), but the cap-after-filter order is checked by B's 100 and 130 bursts.

## Per-point verdicts

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | A | Front matter records the base SHA, persona and codegraph note in a machine-readable form |
| S-002 | A | Facts K-1 to K-24 up front with file:line, then cited by id in every FR, give single-point maintenance |
| S-003 | tie (A, B) | Both settle the open questions in a compact decision table; C's prose is harder to scan |
| S-004 | A | Actor tags (O, A, O/A) make the owner's binding duties checkable; C's per-FR acceptance is covered under S-006 |
| S-005 | B | The NFR table with a "Maps to" column is traceable |
| S-006 | B | Acceptance per FR and NFR is finer than A's per REQ |
| S-007 | A | The "Never kept" column makes deletion an explicit boundary |
| S-008 | B | Three evidence classes with counting rules separate the write-carrying classes from real traffic more clearly than A's architecture section |
| S-009 | B | The debt table gives each found item a disposition |
| S-010 | tie (A, B) | Same REQ-to-FR table in both |
| S-011 | B | Ten numbered risks, including the sweep-wording conflict (R-8) |
| C-001 | A | Named record, versioned evidence file and parameterised runbook make the run repeatable; take B's extract shape inside it |
| C-002 | B | Production Runs: counts only; test-Run ids only |
| C-003 | B | `> /dev/null` plus `jq` on the `questions` group is the only capture the code (`export.py:110-111`) proves safe |
| C-004 | B | An explicit owner go before Orca writes; add A's separate-terminal rule |
| C-005 | tie (A, B) | Both pair a fixed synthetic token grep with a key whitelist; C has no rule |
| C-006 | B | Two reads plus `createdAt` bucketing give the rate with minimal exposure of the coordinator's terminal |
| C-007 | C | Without a sender-side count, production sent and lost are honestly "unknown" |
| C-008 | tie (A, C) | Both give an exact steady-phase sent count in the test Run; B has none |
| C-009 | B | 60, 100 and 130 in fresh Runs show both sides of the cap and the false alarm without contamination |
| C-010 | B | A post-burst read is the defining worst case (`observer.md:77`); record the duration and still count it |
| C-011 | C | Unresolved sends and reconciliation only on complete phases avoid false loss and false zero |
| C-012 | A | Mechanical R0, R1 and R2 with `inWindow`, plus the owner's confirmation, satisfy "shown" and stay re-checkable |
| C-013 | B | Manual sweep with the conflict put to the owner (R-8); C's requirement likely blocks |
| C-014 | C | The sweep holds question text (`report.py:8-11,450`); C is the only one to see it, though its block is too strong |
| C-015 | B | Ordered steps with ledger prerequisite, `sweepLifecycle` count, odd-form ids and `bound_reached` |
| C-016 | B | Three fields kept apart, with a four-row outcome table including "not reproduced" |
| C-017 | B | #706 comment plus a #954 comment when the no-contract note reproduces |
| C-018 | tie (A, C) | An owner decision is recorded in both branches; B applies the no-loss branch without the owner |
| C-019 | B | The fix issue carries L, the peak, the 60 s worst gap and the no-paging fact |
| C-020 | B | One comment on each issue keeps each issue's history complete |
| C-021 | tie (A, B) | A prohibition met by absence, with the grep evidence, is tickable for #1171 |
| C-022 | B | Code lines for ages plus a search for progress terms; add A's live look |
| C-023 | B | Walking every register row is what "marks unsupported coverage" needs |
| C-024 | B | One doc sentence or one test assertion, with lint and tests run, is the smallest real fix path |
| C-025 | B | The most concrete severity scale |
| C-026 | A | A real person on the interactive screen with five named checks matches the issue text |
| C-027 | B | The done record names what #1171 can tick without an extra unapproved GitHub write |
| C-028 | tie (A, B) | A hands #727 a reusable artifact; B hands it the list of steps a test could replace; both are needed |
| C-029 | A | A named consumer (#727 1.105) justifies a versioned evidence file and runbook |
| C-030 | C | Completeness status per table, retention epochs, partial attempts kept |
| C-031 | B | An explicit 300-message cap and one observer process |
| C-032 | C | An action ledger by write class; A's argv write log is a good mechanical source for it |
| C-033 | C | The three-way done status stops a blocker from passing as done (keep B's `/sc:pr-submit --monitor 3`) |
| X-001 | B | Code confirms record lines carry the subject; B's `/dev/null` is the concrete fix (C states the hazard only) |
| X-002 | A | `t17-sample.md:19-20` records the route tested on 2026-11-11 |
| X-003 | B | "One real sweep" is the decided text; B reads it as manual and asks the owner about the conflict |
| X-004 | tie (A, B) | The criterion is a prohibition; absence meets it and #1171 can tick it |
| X-005 | C | `windowFull` false does not rule out a consuming read or a missed read |
| X-006 | tie (A, C) | The issue's "a person uses" and "shown" need the person; A adds mechanical evidence, C a strict witness rule |
| X-007 | B | Loss is defined per read interval; a post-burst read models it exactly |
| X-008 | B | The decision is about Orca's window, not the observer's in-memory store; separate `--once` reads suffice |
| X-009 | B | Three boundary bursts in fresh Runs carry more information than A's contaminated control or C's repeat |
| X-010 | tie (A, C) | The no-loss branch is not pre-decided, so the owner must decide |
| X-011 | B | A one-assertion test fix is within "a gap found is fixed or filed" |
| X-012 | C | The fact is verified; keep the sweep (binding), keep its output local, publish counts only, and record the hazard instead of blocking |
| X-013 | B | One comment per issue |
| X-014 | B | An owner go first; keep A's FR-003 terminal isolation |
| A-001 | B | Fresh Runs per burst plus the 100 and 130 boundary bursts reveal which end the cap drops |
| A-002 | B | Two reads in the coordinator's terminal is the least intrusive; A's ordering guard should precede them |
| A-003 | B | Stdout to `/dev/null` and counts only for production Runs meet the precondition that A broke |
| A-004 | tie | All three agree on the one-read, no-paging cause and file the fix |
| A-005 | B | The ledger prerequisite and ordered steps make the same-session join reliable |
| A-006 | tie | None gates GitHub writes per write; plan approval covers the listed writes only |
| A-007 | B | Three fields kept apart, the best execution of the shared correction |
| A-008 | tie | None verifies which `superclaude` runs in the production terminal |
| A-009 | C | The unresolved-send category handles the unverified send-id precondition |
