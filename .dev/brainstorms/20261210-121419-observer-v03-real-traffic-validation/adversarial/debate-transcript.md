# Adversarial Debate Transcript

## Metadata

- Depth: standard
- Rounds completed: 2 (Round 1 parallel, Round 2 sequential), plus Round 2.5 invariant probe and Round 2.6 targeted invariant-resolution round
- Convergence achieved: 100% (67 of 67 points with a 2-of-3 majority after Round 2; Round 1 was 83.6%, 56 of 67)
- Convergence threshold: 75%
- Focus areas: All
- Advocate count: 3 (blind labels Variant A, B, C)
- Taxonomy coverage: L1 3, L2 26, L3 58 tags in diff-analysis.md (all levels covered; no forced round)
- Invariant gate: Round 2.5 found 4 HIGH UNADDRESSED (INV-001 to INV-004); Round 2.6: all three advocates ACCEPT all four, with required spec wording; the merge must carry it (refactor-plan.md)

## Round 1: Advocate Statements

### Variant A Advocate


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


### Variant B Advocate


Advocate lens: technical debt, simplification, minimal-risk transformation paths.
Files read in full before writing: `blind/variant-B.md`, `blind/variant-A.md`, `blind/variant-C.md`, `diff-analysis.md`, `../seed-brief.md`, `.dev/issues/1172/issue-summary.md`.
Code spot-checked on 2026-12-10 (Read and Grep only, no codegraph, no write command): `src/superclaude/cli/observe/adapter.py` (only `WORKER_LIST_TEMPLATE` carries `--limit 100`, line 29; the questions template at line 32 carries none), `src/superclaude/cli/observe/questions.py:1-24`, `src/superclaude/cli/sweep/report.py:1-25`, `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md`.

## 1. Position summary

Variant B is the cheapest design that still produces every artifact the four REQs name. It replaces a timing race with one deterministic post-burst read, keeps question text out by discarding stdout, adds no script and no runbook, and files anything bigger than a doc sentence. It is weakest where the issue says "a person": it makes the human look optional, has no steady-traffic phase on the test Run, and lets a no-loss decision be made by rule instead of by the owner. I concede those three to A and C and defend the rest.

## 2. Steelman

### Variant A (architect)

Strongest version: the evidence run is a small pipeline with one-way data flow (instruments, an isolated test Run, a counts-only store, publishing surfaces), and every step is named with an actor (O, A, O/A). That makes the owner-versus-agent question (OQ-3) answerable per step instead of by a general paragraph. A is the only variant that read `t17-sample.md` and used it: K-23 says the only tested way to feed questions to a Run the reader holds is `run-create` in the reading terminal and then `send --to run:<id> --type question`, and `t17-sample.md:19-20` confirms exactly that ("creates and binds the Run"; 5 question and 2 status messages; the 2 status messages were not returned by the `--types question` read). A also adds the guard that the test terminal must not be the agent's own or a coordinator's (FR-003), the ordering guard (the production loop starts only after the fresh-question test passes, FR-008 flags a vanishing id as "check --all consumes"), a 90-message control burst that separates window loss from other loss (PR 586 had 26 of 30 losses nobody could attribute, `.dev/analysis/20261117-issue-review/drafts/409.md:10` as cited in OQ 2), a 20-question steady phase, and a hybrid sweep rule (use the scheduled `latest.json` if the job exists, else one manual run). It correctly refuses to print a production "sent" number (FR-005).

What A genuinely gets right: X-002 (the send path was already tested), the steady phase (C-008), the required human witness of the fresh question (C-012, X-006), the hybrid sweep rule (X-003), the doc-only PR boundary (X-011), and the terminal-separation guard.

### Variant C (requirements-analyst, prose)

Strongest version: the most dangerous failure in this work is a false pass. C therefore makes every number carry a completeness status, treats a send with no returned id as "unresolved" (neither sent nor lost), keys by (Run id, message id), enforces sent = read + lost only for complete phases, counts a restart of the observer as a new retention epoch, and never lets a blocker stand in for a missing measurement (three-way done status: completed, completed with filed defects, blocked). It found a real privacy fact that A and B both missed: `src/superclaude/cli/sweep/report.py:8-11` says the JSON key `asks` holds `question` "(sanitized, never cut)", and `report.py:450` puts `blocked_question` in the Markdown report, so a sweep writes question text to disk. It also states that a person's visual observation cannot be replaced by a helper (D3), and it requires the V-8 id comparison without normalising away differences.

What C genuinely gets right: the unresolved-send category (C-011, U-017), the privacy disclosure (U-016), the witnessed yes/no (X-006), the owner decision when nothing is lost (X-010), and the severity link to "lost questions" (C-025).

## 3. Strengths claimed for Variant B

1. **A deterministic test replaces a timing race (OQ-2, section 1 item 2).** B's cause is a fixed 100-row read: `questions.py:22` (`WINDOW_ROWS = 100  # one read returning exactly this many rows may have lost older ones`) and one call without paging (`adapter.py:469-512`). A single `--once` read after a burst is the exact worst case of a burst landing inside one 15-second interval (`collector.py:41`). No terminal, key handling or timing race is needed. A and C both try to bracket sends between two live reads (A FR-010; C D2), which makes the result depend on whether 130 sends fit in 15 seconds. B records the send wall time (R-4) and does not let the result hinge on it. C's rule "if 130 messages cannot fit between reads ... mark the burst check incomplete" turns a speed limit of the sender into a failed experiment, which is a worse test, not a stricter one (X-007).
2. **Question text is kept out by construction (FR-002, NFR-002, X-001).** B sends stdout to `/dev/null` and keeps only the `questions` group of the snapshot, whitelisted with `jq 'keys'`. The code agrees: `export.py:110-111` writes `f"{q.qid} | {q.text}"` and `view.py:1164` builds that text from the subject. A's capture line ("record text, no question text", K-8) is the wrong reading that diff-analysis marks CONTRADICTED (A-003.c). Of the three variants, only B makes the safe step a visible command in the spec, so an implementer cannot follow it wrongly.
3. **Smallest artifact set (FR-007, OQ-1, C-001, C-029).** Two committed files: `real-traffic-record-<YYYYMMDD>.md` and `questions-extract-<YYYYMMDD>.json`. "No new script is committed" (section 1). A adds `schemaVersion: 1` JSON groups, a parameterised runbook (`live-run-guide.md`, FR-021, FR-022) and a #727 comment naming them as 1.105 input. That is speculative scaffolding for a version nobody asked for, and it edges toward the #727 gate that all variants promise not to cross. CLAUDE.md rule 7 (scope discipline) points the same way.
4. **Cheapest honest rate evidence (FR-003, C-006).** Bucketing `createdAt` from one read gives rate and peak per 15 seconds and per hour for the whole Run history up to 100 rows (U-009), so two reads 60 minutes apart suffice. A needs an owner terminal running a 15-second loop for 60 to 120 minutes (about 240 to 480 reads), which is both heavier and an unexamined load on a live coordinator terminal (A-002.b).
5. **A boundary burst at exactly 100 (FR-004, U-008, section 8).** B1 = 60, B2 = 100, B3 = 130. B2 shows `windowFull` true with nothing lost (`questions.py:140-142` sets the flag at exactly 100 rows), which is the false alarm the product will show. Neither A (90 and 130) nor C (130 twice) exercises the boundary. This is the cheapest way to learn whether the only in-product loss signal means anything.
6. **An owner gate before any Orca write (FR-001, C-004, X-014).** The write set is named in advance (create one Run, bind one terminal, send synthetic questions) and the owner's go is quoted in the record header. This matches the seed constraint ("Sending a fresh question into a Run is an Orca write") and the standing rule that approvals go through chat. A lets the agent open the terminal and write with no go (FR-002).
7. **Three meanings of "could not determine" kept apart, with an outcome table (FR-013, C-016, U-011).** Session class, worktree `removable`, `safe_to_close`. The four-row table (not reproduced after #1207 and #1211; reproduced with "no contract read"; reproduced with another cause; only `removable`) tells the implementer what to do for each finding. A names the same split (K-14, K-15) but has no outcome table; C has no table either and no #954 comment rule.
8. **Smallest safe fix path for gaps (FR-011, NFR-005).** A gap fix is limited to one doc sentence or one test assertion with no behaviour change, never touches `view.py` or `render.py` logic, and runs `make lint` and `uv run pytest tests/observe/ -q`. Everything else is filed. (See concession 4: I now think the test-assertion half should be dropped.)
9. **No host change (OQ-4).** B installs no crontab, in line with "read-only validation" and with the guide (`docs/user-guide/observer.md:139`, nothing installs the job). (See concession 1: B should still prefer the scheduled `latest.json` when one exists.)
10. **Debt table (section 8).** B is the only variant that lists the debt it found while specifying: the moved guide line (138 to 157), one phrase for three fields, no test pinning "no token figure exists", the `windowFull` false alarm, the subject in the record. Each has a disposition and none is silently built. That is what keeps this a validation and not a refactor.

## 4. Weaknesses identified in the other variants

### Variant A

1. **Wrong claim about the record text (K-8, section 3 correction).** A states the plain-text record carries no question text and builds its capture method on `--once --questions ... --snapshot` with stdout not redirected. `export.py:110-111` and `view.py:1164` show each record line carries the subject. A's own NFR-001 ("no kept temp file holds question text") is therefore violated by its own method if stdout is logged by the terminal or the agent harness.
2. **Speculative scaffolding.** `schemaVersion`, a closed key list and a parameterised runbook (FR-021, FR-022) are built "so a later run changes parameters, not steps". Nobody asked for that in the four REQs, and the 1.105 tests it feeds are explicitly #727's. Cost: two more files to review and keep honest. A also posts on #1171 and names the runbook on #727, more surface than needed.
3. **Overclaims on ordinary traffic (FR-005).** "`lost`: 0 when no read had `windowFull` true" assumes that reads never consume (A's own FR-008 treats that as unverified) and that no read was missed over a 60 to 120 minute loop. `questions.py:22` only says a full read "may have lost older ones"; `windowFull` false rules out truncation inside one read and nothing else (diff-analysis, X-005).
4. **Heavy and open-ended production read.** A 15-second loop for 60 to 120 minutes on a production coordinator terminal (FR-004) has no stop condition if the Run is quiet beyond "extend to 120", and no check that it does not disturb the coordinator session (A-002.b).
5. **No gate before Orca writes (FR-002).** The agent creates the Run and sends with no owner go. A's write log helps afterwards, but the point of a gate is before.
6. **No boundary test.** A's control burst is 90, below 100. The behaviour that matters for the product signal (exactly 100) is never exercised.

### Variant C

1. **Turns a sender speed limit into a failed test.** "If 130 messages cannot fit between reads, report the achieved rate and mark the burst check incomplete" (D2). The cause of the loss is a fixed read cap, not time; a post-burst read already covers the worst case. Marking it incomplete risks never producing the decision REQ-1172002 needs.
2. **The privacy gate blocks a binding decision.** D4 and NFR-002 block the sweep until a text-free route is proven and say a manual sweep "cannot satisfy" the clause. `report.py:8-11` confirms the fact, but this is existing sweep behaviour that the documented cron job already produces in a gitignored folder (`.dev/issues/706/v8-runtime-check.md:24`). The iteration-4 block binds the owner to run V-8 and one real sweep. A blocker turns the whole REQ-1172004 sweep half into "operational blocker" on day one, on the strength of a hazard this work does not create. The right move is to disclose the fact and keep the folder out of the commit, not to stop.
3. **No concrete commands, files or numbers.** C gives no file names for the package (C-001), no capture command (C-003), no burst sizes other than 130, and no count of messages. An implementer would have to invent all of that. Several decisions are left "at execution time" (sender syntax, sweep route). It is a requirements frame more than a plan an implementer can start from.
4. **Requires a continuously running observer for retention (X-008, NFR-003).** This adds a long-lived process, restart accounting and "retention epochs" to answer a question (does Orca keep returning the row?) that two separate `--once` reads answer.
5. **Obsessive on bookkeeping at the cost of scope.** Identity ledger, action ledger, defect index, completeness status on every table: all useful in a big system, all extra files for a validation that has four acceptance lines.
6. **Starts from U-016's fact but assumes sender-side ids exist.** FR-002 requires "accepted sends with confirmed message identities"; whether `send` prints the id is UNVERIFIED (A U11 and B U11 flag it) and C's only fallback is to call everything "unresolved", which would make the burst check inconclusive. B and A at least say what to do (count by `send` exit status).

## 5. Concessions

1. **Sweep (X-003, C-013).** B's pure-manual reading of "one real sweep" is weaker than A's hybrid. The decided block says "one real sweep" and a second note says "one scheduled sweep". B should prefer the scheduled `latest.json` when the crontab shows a job (B already reads the crontab, OQ-4) and fall back to a manual run only when there is none. A is better here. C's hard block is too strong.
2. **The human witness (X-006, C-012, C-026).** B made "a human look at the interactive screen" optional and not part of acceptance (OQ-3, FR-006). The issue says "A person uses the observer dashboard" and REQ-1172001 says "one fresh question shown before and after a read". A text-free witnessed yes or no (C) or an owner confirmation line (A) should be required. I drop B's "optional" and adopt the A and C rule.
3. **A steady phase on the test Run (C-008).** B has none; its only steady evidence is real traffic E1. REQ-1172001 asks for counts "sent, read and lost" and PR 586 reported steady 0 of 181. A (20 at 30 s) is better; C's "read between consecutive sends" is also fine.
4. **PR boundary (X-011, C-024).** B's "or one test assertion" widens the diff beyond evidence and docs, and B's own debt table says no such test is added. A's boundary (only `.dev/issues/1172/` and `docs/user-guide/observer.md`) is the safer one.
5. **Owner decision on no loss (X-010, C-018).** B's "accept, not reproduced" by rule has no owner step. REQ-1172002 says "an owner decision recorded". A and C require the owner to confirm; one chat line is enough.
6. **Unresolved sends (C-011, U-017).** C's "unresolved" category and "reconcile only complete phases" is stricter and cheaper than B's S, R, L alone. B should adopt it.
7. **X-002.** B listed U1 and U3 (send accepted; `run-create` binds) as UNVERIFIED. `t17-sample.md:15,19-20` records both on 2026-11-11. They are verified once, not unverified; what remains open is whether they still hold on today's host. A is right.
8. **B's mechanism is not verified (U7, U9).** The questions template has no `--limit` (checked: `adapter.py` line 29 is the only `--limit`), so "Orca returns the newest 100 and drops the oldest" is an inference from a code comment, shared by all variants (A-001.b). My expected L = 30 for the 130 burst is a check on understanding, not a result, and B says so (FR-004).
9. **C's disclosure on sweep asks (U-016).** B did not know that `report.py:8-11` writes question text into the sweep JSON. B must add a disclosure line and keep `latest.json` and `.dev/sweeps/` out of any commit, comment or log (B already keeps them out, but did not say why).

## 6. Shared-assumption responses

- **A-001** QUALIFY: (a) accept, `t17-sample.md:19-20`; (b) accept only as a hypothesis, no `--limit` is passed in `adapter.py:32`, so each burst record must say which ids were missing (oldest or newest) instead of only how many; (c) accept with a closing line in the record naming the throwaway Run so nobody mistakes it for a production Run in a later worker-list or sweep read.
- **A-002** QUALIFY: (a) accept (`consumer_fenced`, `unverified-register.md:36,46`); (b) qualify, B's two reads are the lightest load, A's 15-second loop for 60 to 120 minutes needs the owner to confirm the terminal is not disturbed; (c) accept, to be settled by the E3 and FR-005 reads.
- **A-003** QUALIFY: (a) accept (`export.py:167-189`); (b) accept, since the origin repo is a private fork, but keep real Run ids out (B FR-003) and limit crontab lines to those naming `superclaude`; (c) REJECT, the record text carries the subject (`export.py:110-111`, `view.py:1164`), so stdout goes to `/dev/null`.
- **A-004** ACCEPT (a, b); QUALIFY (c): the sends must finish before the read and the wall time must be recorded.
- **A-005** QUALIFY: (a) accept, read #954 first; (b) accept, and add that `latest.json` holds sweep `asks` text (`report.py:8-11`), so it is never committed, posted or logged; (c) accept; (d) accept, with an explicit `--sweep-dir` (`commands.py:515-531` per C S10) so the join points at the folder the sweep wrote to.
- **A-006** QUALIFY: (a) the GitHub writes are a longer list than the plan's Orca writes (comments on #1172, #706, #726, #727, #954 or a new issue, plus bug issues); one chat approval that lists them is enough and cheap, so state it; (b) accept; (c) accept.
- **A-007** ACCEPT: (a) `classify.py:592-613` is `removable()`; (b) accept.
- **A-008** QUALIFY: (a) record `git rev-parse HEAD` and `superclaude --version` in the terminal that runs the observer; if that is not this checkout's code, say which checkout it is; (b) accept.
- **A-009** QUALIFY: (a) if `send` prints no id, S is the count of exit-0 sends and L is a count only (marked as such); (b) accept (`t17-sample.md:33-34`); (c) accept (`t17-sample.md:32` shows server filtering, the cap after the filter is checked by B2).

## 7. Per-point verdicts

Judged on merit for the owner's four REQs, not on authorship. "tie" means the variants are equal or the best answer is a mix; the reason names the mix.

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Header format does not change what is built. |
| S-002 | A | Facts and the two corrections sit at the start, where the implementer needs them. |
| S-003 | tie | Table or prose, the answers are what matter. |
| S-004 | tie | A's actor tags answer OQ-3; C's per-FR acceptance line is tidy; B's size is smallest. |
| S-005 | B | A compact table with a "maps to" column is cheapest to check. |
| S-006 | B | One acceptance row per FR and NFR is the most complete and checkable. |
| S-007 | tie | A's "never kept" column and B's "never" row say the same. |
| S-008 | B | E1 to E3 with counting rules is the clearest model of what is counted. |
| S-009 | tie | B's debt table, A's UNVERIFIED list and C's risk prose each add something. |
| S-010 | tie | Either table form is enough. |
| S-011 | B | A ten-row table beats one prose paragraph. |
| C-001 | B | Two files and no runbook meet the REQs without extra surface. |
| C-002 | B | Keeping real-Run ids out is the lower-risk default. |
| C-003 | B | Stdout to `/dev/null` plus `jq` extraction, backed by `export.py:110-111`. |
| C-004 | B | An owner go naming the Run, burst sizes and message before any Orca write. |
| C-005 | B | A fixed token plus a counter, and a grep plus a `jq 'keys'` whitelist, is a superset of the others. |
| C-006 | B | Two reads 60 minutes apart plus `createdAt` bucketing is the cheapest valid rate evidence (concession: no live-loop read). |
| C-007 | tie | B and C both say "bounded or unknown"; A's "lost: 0" overclaims. |
| C-008 | A | A steady phase (20 at 30 s) is needed for "sent, read and lost" under steady traffic. |
| C-009 | B | 60, 100 and 130 covers under, exactly at and over the cap; A's 90 misses the boundary. |
| C-010 | B | A slow burst still counts when the read is made after all sends; wall time is recorded. |
| C-011 | C | The "unresolved" category and the complete-phase rule are stricter and cheap. |
| C-012 | A | R0, R1, R2 with the owner watching meets "a person" and the before/after wording. |
| C-013 | A | Scheduled `latest.json` if the job exists, else manual: meets both texts of iteration 4. |
| C-014 | tie | C's fact is right (`report.py:8-11`); disclose it, keep it local, but do not block. |
| C-015 | B | The four-step method with odd id forms, `sweepLifecycle` rows and `bound_reached` is the most complete (add C's conflicting-id count). |
| C-016 | B | Three fields and a four-row outcome table, including "not reproduced". |
| C-017 | B | A #954 comment when the no-contract note reproduces is a precise rule. |
| C-018 | A | The owner confirms the decision in chat and the agent records it. |
| C-019 | B | The fix issue carries measured L, real peak, longest read gap and the no-paging note. |
| C-020 | tie | One comment or two, the same facts reach the same owner. |
| C-021 | B | "Met by absence", per sub-claim, naming the grep, tests and goldens. |
| C-022 | B | The static check at named lines plus a search for progress words is reproducible. |
| C-023 | B | Walking every row of the register leaves no unmarked contract. |
| C-024 | A | A doc-only PR boundary keeps the diff to evidence and docs. |
| C-025 | C | Severity ties "lost questions" to medium and adds a once-or-repeated field. |
| C-026 | A | The owner uses the interactive screen on both Runs, which meets "a person uses the dashboard". |
| C-027 | A | One list on #1171 of what it can tick closes the loop cheaply. |
| C-028 | B | Listing replaceable steps in the record needs no extra artifact. |
| C-029 | B | No new script and no schema is the smaller change. |
| C-030 | tie | Per-step status (B), phase checkpoints (A) and completeness columns (C) all work. |
| C-031 | B | A cap of 300 messages and one observer process is a safe load limit. |
| C-032 | tie | A's write log and B's gate plus command list each verify the write set. |
| C-033 | tie | `/sc:pr-submit --monitor 3` (B) and the three-way done status (C) are both needed. |
| X-001 | B | `export.py:110-111` and `view.py:1164` show the record carries the subject. |
| X-002 | A | `t17-sample.md:19-20` shows the send path was tested on 2026-11-11. |
| X-003 | A | The hybrid rule meets both iteration-4 texts; C's block is too strong, B's manual-only too weak. |
| X-004 | B | "Met by absence" says the claim was checked; "not applicable" hides that. |
| X-005 | tie | B and C say "bounded or unknown"; B's bound is circular (same Orca command) and says so. |
| X-006 | tie | A and C both require a witness; B's "optional" is the weak point. |
| X-007 | B | The post-burst read is the worst case, so a slow sender must not void the test. |
| X-008 | tie | `--once` is enough for the burst; a running observer is better for the retention mark (`questions.py:23`). |
| X-009 | B | One over-cap burst decides the rule; the boundary burst at 100 adds information, a second 130 does not. |
| X-010 | tie | A and C agree on an owner decision; B's by-rule is the weak point. |
| X-011 | A | A doc-only PR is the minimal-risk path. |
| X-012 | tie | C's fact is right; disclose and keep local (A, B) but do not block (C). |
| X-013 | B | Separate comments give each issue its own notification and thread. |
| X-014 | B | An owner go before any Orca write, as the seed constraint requires. |
| A-001 | tie | Accept with a record of which ids were dropped and a closing note on the throwaway Run. |
| A-002 | tie | B's two reads are the lightest; others need an owner check on terminal disturbance. |
| A-003 | B | Only B discards stdout and keeps real-Run ids out; A-003.c is contradicted. |
| A-004 | tie | Accept, with send wall time recorded. |
| A-005 | tie | Accept, with an explicit `--sweep-dir` and a note that `latest.json` holds ask text. |
| A-006 | tie | Qualify: one chat approval listing all GitHub writes. |
| A-007 | tie | Accept; all three agree and the code backs them. |
| A-008 | tie | Qualify: record the revision in the terminal that runs the observer. |
| A-009 | tie | Qualify: count by exit status when `send` returns no id. |


### Variant C Advocate


## Position summary

Variant C is the strongest safety and measurement base because it distinguishes confirmed loss from missing evidence, requires the scheduled integration check that iteration 4 actually specifies, and prevents the sweep itself from creating a prohibited question-text copy (C FR-002, D4, NFR-002; Authority, iteration 4). It needs concrete improvements from A's production sampling and isolation guards and B's exact-boundary control, independent source recheck and smaller publication shape; those are real coverage gains, not reasons to weaken C's completion gates.

Citation key, with all input files read in full:

- **A**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-A.md`.
- **B**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-B.md`.
- **C**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/blind/variant-C.md`.
- **Diff**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/adversarial/diff-analysis.md`.
- **Seed**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/brainstorms/20261210-121419-observer-v03-real-traffic-validation/seed-brief.md`.
- **Authority**: `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/issues/1172/issue-summary.md`, especially “Decided for this work (iteration 4)”.

Section and requirement references below use these aliases. No fresh Codegraph envelope was supplied, so I used Read and Glob rather than Codegraph. I independently read the relevant export, question-store, question-view and sweep-report source excerpts and the historical T17 sample; I ran no live command, test, Orca or GitHub operation.

## Steelman

### Variant A

A's strongest argument is that a validation should leave a repeatable trail, not a collection of impressions: its four-part architecture separates instruments, the isolated Run, evidence and publication (A §3), and its actor tags make responsibilities explicit (A §5). Its sustained 60-minute sampling, failed-read counts and interval peaks give substantially better ordinary-traffic coverage than C's minimum of one ordinary read (A FR-004 versus C FR-001). A also protects the live coordinator from accidental rebinding by requiring a separate terminal and stopping if none is available (A FR-003), and explicitly runs the fresh-question test before the production loop (A §9).

Those are valuable safeguards. In particular, A is right to distinguish a below-cap control from an overloaded burst (A OQ 2, FR-010), and it correctly cites historical evidence for creating and binding a test Run and sending question-type messages (A K-23; Diff X-002). These strengths survive even though its output-safety claim, loss arithmetic and schedule fallback need correction, as discussed below.

### Variant B

B's strongest argument is to remove machinery that does not improve the answer: reuse the existing identity-only question snapshot, keep a canonical record and a small extract, and use issue comments as pointers (B §1, FR-002, FR-007). It is the most concrete about discarding question-bearing stdout (B FR-002), and its 60/100/130 controls directly test both sides of the window boundary, including exactly 100 returned rows with no confirmed loss (B OQ-2, FR-004, §8).

B also gets an important distinction right: separate one-shot processes can test whether the source still returns an identity without relying on the observer's in-memory retention (B FR-005). Its third source-side check is stronger evidence of non-consumption than a retained screen row alone. Its split of session classification, worktree removability and safe-to-close fields is more explicit than either competitor's treatment (B FR-013). These are substantive QA contributions, even though one-shot source checks cannot replace the required live dashboard exercise or scheduled sweep.

## Strengths claimed

1. **C defines a defensible loss calculation, including failures of the measuring instrument.** C FR-002 counts read identities as the intersection of accepted sender identities and observed identities, keeps unmatched observations separate, and says “A send without an accepted identity is unresolved.” This prevents a successful-looking command, a duplicate observation or an unrelated old question from changing the loss count. The accepted-sent = read + lost equality applies only after complete reconciliation, not to uncertain sends. C §6 preserves an identity ledger for independent recounting; that is stronger than checking whether two summary fields agree.

2. **C does not turn a warning flag into a delivery guarantee.** C FR-002 requires an independent sender-side identity count before claiming ordinary-traffic sent or lost values, and C FR-003 says a full window is possible truncation, not proof of loss. Its checked reference S7 describes the exact-100 equality used for the warning. This handles both a full window with no loss and an incomplete experiment that never observed a full window. Neither case licenses a zero-loss claim without a denominator.

3. **C exercises the running observer rather than only a source query.** C D2 keeps the observer running, brackets the burst with successful reads, includes two drain reads and marks a burst incomplete when the sends cannot fit between reads. C FR-001 requires actual successful intervals, rather than assuming the configured interval was achieved. C NFR-003 treats restarts as new retention epochs. These requirements separate loss under the measured live polling conditions from loss induced by withholding all reads until sending finishes.

4. **C preserves the binding schedule requirement.** Authority, iteration 4, explicitly says “The owner does the V-8 check and one scheduled sweep in the same session as the real-traffic run.” C D4 accepts a manual sweep for diagnosis but not as a substitute, and records missing scheduling as an operational blocker rather than silently installing a job. This is an acceptance dependency, not a preference for more infrastructure.

5. **C catches a cross-component privacy failure that a clean observer snapshot does not prevent.** C NFR-002 and references S21/S22 distinguish the sweep writer from the observer reader: dropping the asks list when reading does not undo its earlier persistence. The independently read sweep-report module describes its JSON question field as “sanitized, never cut” and puts the blocked question in the waiting-on-person table; these are the behaviors cited in C S21 and Diff X-012. C's gate covers report history, backups and schedule logs before execution. Gitignored output and deletion after capture do not establish that no prohibited copy was created (Seed, Constraints; C NFR-002).

6. **C tests what the person can actually see.** C D3 and FR-004 require a witnessed, identity-linked first display and display after another successful read, without retaining screenshots or wording. That addresses Authority's “A person uses the observer dashboard” and REQ-1172001's “shown before and after a read,” which a machine-readable identity extract alone cannot demonstrate. This is a visibility test; it still needs B's independent after-read source check to prove non-consumption, as conceded below.

7. **C makes a live join failure explainable rather than merely countable.** C FR-007 compares exact dispatch identities after the literal prefix and records conflicting identities, time skew and Run-scope differences. It also requires at least one shared live identity to join. A table with no common identities is therefore not a vacuous V-8 pass. C FR-008 separately checks whether the observer displays the sweep's class and coverage limitations, rather than assuming identity equality proves correct presentation.

8. **C separates a successful validation from a successful product.** C §1 allows completion with evidenced defects; C §6 distinguishes completed, completed with filed defects and blocked, and says “Filing a blocker does not fabricate a missing live measurement or scheduled run.” C FR-009 requires expected versus observed behavior, a concrete regression expectation and whether the observation repeated. This prevents either a defect from invalidating sound evidence or a filed blocker from standing in for evidence that was never obtained.

## Weaknesses identified in other variants

1. **A's capture premise is unsafe for subjects, not just payload bodies.** A §2 calls the no-width record “no question text,” and A K-8 generalizes screen-only handling to the record. B FR-002 and C S12 correctly identify the distinction: the record writes each question line's text, and that text includes the subject. Diff X-001 gives the checked source chain, which I independently read. B's explicit stdout disposal is the better concrete capture instruction; avoiding width alone does not make A's output text-free.

2. **A overstates ordinary-traffic completeness.** A FR-005 publishes lost = 0 whenever no read reports a full window, while A K-22 still calls non-consuming behavior unverified. C FR-002 correctly labels loss unknown without sender-side identities. B §3 at least admits its bound comes from the same source command, but agreement between two reads of that source is not an independent count of questions that were sent. Diff X-005 documents the extra assumptions A needs; they should be checked, not hidden inside zero.

3. **A can calculate apparent loss without proving which messages were accepted.** A FR-006 uses sends exiting successfully as sent and only optionally matches returned message identities. In contrast, C FR-002 requires confirmed accepted identities and explicitly records unresolved sends. Example of the resulting test risk: if one accepted question lacks a recoverable sender identity and an unrelated old identity appears in a snapshot, aggregate subtraction cannot establish which test question was delivered. C's intersection and unmatched-identity categories prevent that ambiguity; B's sender-id sets are also better than A's exit-code denominator (B §3).

4. **A's disappearance check proves a symptom, not its claimed root cause.** A FR-008 says that if an identity is missing after the later read below 100 questions, “the read consumed it.” That conclusion skips other gates: unsuccessful source reads, parse/identity failures and display limits. C NFR-003 already treats unsuccessful reads and missing identities as incomplete; B FR-005 adds an independent source-side check. A's test-first ordering guard is good, but its issue should initially describe disappearance, not assert consumption without source evidence.

5. **Both A and B replace a decided scheduled check with a convenient manual check.** A OQ 4 allows a manual fallback; B OQ-4 says “Manual” and treats the scheduled requirement as something the owner could confirm away. Authority's final sentence in the #706 iteration-4 note explicitly requires one scheduled sweep. No new ruling is supplied here. C D4 is therefore correct, while both competitors are right that this validation must not install the missing schedule itself.

6. **Both sweep recipes lack a before-write privacy gate.** A FR-014 writes to the default report directory; B FR-012 calls the report writes local and notes that the directory is gitignored. Neither addresses the question-bearing report fields identified in C NFR-002, C S21 and Diff X-012. The safe outcome is not “run and keep the report uncommitted”; it is prove a safe existing scope or route first, otherwise block that step and file the gap. This does not authorize modifying the sweep, cancelling an existing host schedule or implementing #727.

7. **B's smaller measurement is not equivalent to the required live exercise.** B OQ-3 and FR-006 make the human screen check optional; B FR-005 explicitly limits its claim to source non-consumption, not retention. That is useful evidence but leaves Authority's person-run dashboard requirement and the fresh visible-question requirement untested. C D3/FR-004 and A FR-007/FR-017 preserve those acceptance checks.

8. **B's deferred read can create a different experiment.** B R-4 counts a slow post-burst one-shot as the worst case even when the live observer could have read part of the burst in the meantime. A §9 similarly permits deferring the read when sending exceeds the configured interval. C D2/FR-001/FR-003 require bracketing actual successful reads and recording partial attempts. A send duration above 15 seconds is not automatically invalid if it still lies between actual live reads; deliberately preventing those reads is the difference. A manual cap probe can be recorded separately, but cannot be silently substituted for observed live-loop loss.

9. **B discards part of its claimed recounting evidence.** B §3 derives loss from sender identities, but B FR-007 excludes the sender-id log while committing observer question extracts. Those extracts alone cannot independently reconstruct the set of accepted identities that never appeared. C FR-002 and §6 correctly retain a text-free identity ledger supporting the set differences. A's acceptance check that each record number equals its evidence-file field (A §8) is likewise weaker than independently recomputing those numbers.

10. **B has an avoidable Run-count conflict.** B FR-001 authorizes creating one Run, while B FR-004 prefers a fresh Run per burst. That affects both the approved write set and which phases share retention. C D2's single continuing test Run is internally clearer. B's boundary sizes remain valuable; choose one declared Run strategy before execution and reconcile each phase by identity, not by cumulative row counts.

11. **B's no-loss branch skips a required owner decision.** B FR-008 automatically records “accept, not reproduced.” Authority REQ-1172002 requires an owner decision, and iteration 4 supplies a conditional decision for recurring loss, not an automatic acceptance rule for its absence. C FR-005 records the bounded observation and obtains the owner's acceptance; A FR-012 also retains owner confirmation.

## Concessions

1. **C underspecifies ordinary-traffic sampling.** C FR-001's one ordinary read during an initial 30-minute window is insufficient to estimate a live peak between reads. A FR-004's continuous sampling, successful/failed-read counts and extension when quiet are better. I would adopt that sampling shape, conditional on non-disruptive terminal access, while retaining C's unknown sent/lost values when no independent denominator exists. B FR-003's peak from up to 100 historical rows is a peak of the observed sample, not evidence that the complete Run history or a fresh observation window was covered.

2. **C's repeated overloaded burst is not the best marginal test.** C D2 already says one valid loss triggers filing. B OQ-2/FR-004's below-boundary, exact-boundary and over-boundary probes reveal more distinct failures than a mandatory second 130 burst. Prefer that boundary coverage using C's live bracketing and drain rules; make a second over-cap reproduction optional. B's exact-100 flag is a conservative warning, not necessarily an erroneous product alarm (C S7; B §8).

3. **C does not independently prove source non-consumption after the read.** C FR-004 checks source existence and unanswered state before observation, then screen visibility after a later read. C S5/S6 says the store retains questions missing from later source reads, so cached visibility could mask source consumption. B FR-005's after-read source identity check should be required alongside the witnessed display. A's separate one-shot reads also provide source-return evidence, although its specific consumption diagnosis is too strong.

4. **C should not require the owner to type every setup operation.** C D2 assigns creation and sending to the owner; that is safer than unauthorised setup but not required by Seed's test-Run-only boundary. B FR-001's explicit, bounded approval followed by delegated setup is a better division of work, provided A FR-003's separate-terminal guard is retained and the story owner performs the binding same-session checks (Authority, iteration 4). Approval of this document itself is not assumed to exist.

5. **A has genuine historical sender evidence.** The independently read `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md`, sections “What was run” and “Measured,” records creation/binding, question-type sends and stable identities on two reads. A K-23 is therefore stronger than B's blanket U1/U3 uncertainty. C should keep that historical result and perform a current smoke check, not treat the historical interface as wholly unknown. It remains a five-question synthetic sample, not proof of today's production completeness, as its own limitations section says.

6. **C's mandatory “not applicable” wording is not intrinsically more accurate.** C D6 argues that absence cannot test a future figure. The actual criterion is a prohibition on present presentation, not a demand to validate future features (Authority, “What the issue asks for”; Seed, Success Criteria). A OQ 6 and B OQ-6 correctly observe that verified absence can satisfy that current prohibition. I favor B's explicit per-subclaim evidence with wording such as “met on checked surfaces because no such figure is presented,” while retaining C FR-006's rule that unchecked surfaces are UNVERIFIED and no future behavior is guaranteed. Absence alone is not a defect under any variant.

7. **C should name a smaller concrete publication shape.** C §6 describes logical contents but not file boundaries. B FR-007's narrative plus structured extract is simpler than A's additional reusable runbook/schema scaffolding. Use two files if they can hold C's accepted and observed identity sets, completeness states, witness, decisions and defect index; B's omission of the accepted sender set must not carry over. A's publication table and B's field-by-field acceptance table are easier to audit than C's prose alone (A §7; B §7).

8. **C's risk list and cleanup story are incomplete.** A §9 and B §9 attach a mitigation to each risk; C §7 mainly ranks them. No variant fully resolves post-test Run noise, safe terminal co-use, publication sensitivity of host/Run metadata or proof of the actually executed package revision (Diff A-001.c, A-002.b, A-003.b, A-008.a). Those are explicit preflight conditions and final accounting requirements, not reasons to add a cleanup service, new automation or unapproved production writes.

## Shared-assumption responses

- **A-001 — QUALIFY.** Accept test-Run-only writes (Seed, Constraints; C NFR-001), with A K-23's historical sender evidence plus C D2's current smoke check; verify returned ordering/selection rather than assume newest-100, and record test-Run effects and final disposition without silently authorizing cleanup or claiming production views are unaffected (Diff A-001.b/c; C FR-002/FR-007).
- **A-002 — QUALIFY.** Fencing and non-consuming behavior require the current isolated test checks (A K-22, B FR-005, C FR-004); do not run a repeated loop in the live coordinator's terminal until safe concurrent use is established. Existing Run binding is necessary but does not prove terminal co-use is harmless (Diff A-002.b; A FR-003).
- **A-003 — QUALIFY.** Accept the narrow identity/time/count snapshot projection (C S11/NFR-002; B FR-002), reject subcondition c that default record text is question-free (A §2 is contradicted by B FR-002, C S12 and Diff X-001), and review publication sensitivity of ids/host/schedule metadata for the actual audience before committing. Prefer B FR-003's production-data minimization; counts-only does not itself authorize every identifier.
- **A-004 — QUALIFY.** Accept the single-read/no-paging observation and filing rather than building (A K-3; C NFR-004), but treat cap mechanism, server selection and recurring historical loss as hypotheses to measure, not predetermined 30-loss outcomes. If the measured live interval cannot contain the burst, preserve it as incomplete rather than declaring the same experiment passed (C D2, FR-003; B §11 U7/U9).
- **A-005 — QUALIFY.** Require the scheduled sweep, overlapping scope, correct checkout/report route, same-session V-8, current #954 status and #706 publication (Authority, iteration 4; C D4/FR-007/FR-008); first prove the text-free route. Gitignore is not a privacy gate and a blocked sweep is not completed evidence (C NFR-002, §6).
- **A-006 — QUALIFY.** Accept one linked issue per distinct high/medium finding and leaving 1.105 to #727 (Authority, iteration 4; C FR-009/D5), but no execution or publication approval is inferred from this debate. Use only the approved plan's write scope and the fork explicitly; new or unapproved writes require the applicable approval, not assumptions about plan consent (Diff A-006.a; B FR-001/NFR-004).
- **A-007 — ACCEPT.** Keep session classification separate from removal/safe-to-close uncertainty and use a new sweep rather than assert an unavailable historical output was reproduced (A §2 correction, B FR-013, C FR-008). B's three-field breakdown is the clearest implementation; a fresh result still must not be presented as the original run's proven cause (C FR-008).
- **A-008 — QUALIFY.** A worktree SHA and version label are necessary but do not prove which package the production terminal executed (Diff A-008.a; A FR-001; B FR-007; C FR-001). Record the actual invocation and establish its package/revision provenance in each terminal and the scheduled job without changing production configuration; otherwise mark that revision attribution unverified.
- **A-009 — QUALIFY.** Use (Run id, message id), confirm sender acceptance/identity and stability, retain duplicate/unresolved categories, and verify filter/cap placement for the current probe rather than generalize the five-message historical sample (C FR-002; B FR-010; A K-23). Without sender identities, completeness is unknown, not loss inferred from row counts.

## Per-point verdicts

A winner identifies the best approach to that point only, not approval of every requirement in that variant. A tie means no substantive superiority or that the winning result needs equally important complementary pieces. Citations refer to the absolute-path key above.

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Front matter versus prose has no material acceptance advantage; all disclose preparation context (A header; B introduction; C §1). |
| S-002 | C | Up-front absolute references and explicit historical/current boundaries make evidence easier to audit (C §2). |
| S-003 | tie | Tables and decision subsections both identify all six questions and reasons (A §4; B §2; C D1–D6). |
| S-004 | C | Each requirement couples parent mapping with its own observable acceptance condition (C FR-001–FR-009). |
| S-005 | C | Safety requirements include their own acceptance gates rather than only policy statements (C NFR-001–NFR-004). |
| S-006 | B | The per-FR/per-NFR table gives the clearest checklist for detecting omissions, subject to correcting its test content (B §7). |
| S-007 | A | The committed/posted/never-kept table most clearly exposes every publication surface (A §7). |
| S-008 | B | E1/E2/E3 explicitly separate natural traffic, controlled writes and fresh-question evidence (B §3). |
| S-009 | C | Ranked failure risks and explicit unchecked claims support honest completion boundaries (C §7). |
| S-010 | tie | Parent-to-FR tables and local mappings both give usable requirement traceability (A §12; B §12; C §6). |
| S-011 | A | Risk/effect/mitigation rows plus the isolated-test-before-production ordering guard are stronger than C's prose list (A §9). |
| C-001 | B | A canonical narrative and structured extract are the smallest concrete file shape; retain C's sender sets in that shape (B FR-007; C FR-002). |
| C-002 | B | Excluding ordinary-Run identities from publication minimizes unnecessary disclosure; test identities still support reconciliation (B FR-003/FR-007). |
| C-003 | B | Explicitly discarding question-bearing stdout is more actionable than A's false safe-record premise or C's general projection rule (B FR-002; C S12). |
| C-004 | B | Bounded approval and confirmed test-terminal ownership permit delegation without requiring the owner to type all setup operations (B FR-001). |
| C-005 | B | Neutral controlled content plus both leak scanning and field allowlisting give complementary publication checks (B FR-004/NFR-002). |
| C-006 | A | Continuous ordinary-traffic samples reveal actual intervals and failures better than two snapshots or one minimum read (A FR-004). |
| C-007 | C | An independent sender denominator is required before sent or lost can be measured (C FR-002). |
| C-008 | C | Successful reads between accepted steady sends establish the intended steady condition instead of assuming fixed sleeps suffice (C FR-003). |
| C-009 | C | A running observer with successful bracketing and drain reads tests the live retention/delivery path (C D2/FR-003). |
| C-010 | C | Bursts that do not fit between actual live reads remain incomplete rather than being converted into deferred-read experiments (C D2/FR-001). |
| C-011 | C | Accepted-id intersection, unresolved sends, unmatched identities and complete-phase arithmetic prevent false loss (C FR-002). |
| C-012 | C | Witnessed identity-linked visibility is required; supplement it with B's independent after-read source check (C FR-004; B FR-005). |
| C-013 | C | The binding iteration-4 text explicitly requires one scheduled sweep, not a manual fallback (Authority, iteration 4; C D4). |
| C-014 | C | Question-bearing sweep output must be gated before persistence, not merely excluded from a commit (C NFR-002). |
| C-015 | C | Exact identity equality, conflicts, time/scope limits and at least one real join prevent misleading V-8 passes (C FR-007). |
| C-016 | B | Explicitly separating all three uncertainty fields and providing outcome-specific disposition improves diagnostic coverage (B FR-013). |
| C-017 | tie | All provide #706 evidence and #954 linkage; C additionally makes the #1172-to-#706 chain explicit (A FR-016; B FR-012; C FR-008). |
| C-018 | C | No-loss observations stay rate-bounded and acceptance still requires the owner's decision (C FR-005). |
| C-019 | tie | B's rate/backoff context helps prioritization; C's read-only invariant protects the remedy's safety (B FR-008; C FR-005). |
| C-020 | tie | B and C explicitly notify both issues; one person owning both does not erase either tracking surface (B FR-008; C FR-005). |
| C-021 | B | Verified absence can meet the present prohibition; C's argument about future figures adds an unnecessary wording constraint (B OQ-6; C D6). |
| C-022 | C | Live ledger, question, detail and age surfaces are checked rather than deriving a blanket verdict from source search alone (C FR-006). |
| C-023 | C | Historical/current evidence states plus partial-read and denominator checks make unsupported coverage explicit (C FR-007). |
| C-024 | C | Evidence/documentation only and filing product gaps best preserve the validation and #727 boundary (C NFR-004; Authority, iteration 4). |
| C-025 | C | Defect records include expected/observed results, revision/time, repetition and a regression expectation (C FR-009). |
| C-026 | A | Required timed interactive use with named checks, including the fixture distinction, is more concrete than C's general attendance (A FR-017). |
| C-027 | C | Parent criteria may be ticked only from completed linked evidence, not merely a done-record assertion (C §6). |
| C-028 | B | Listing replaceable validation steps gives #727 useful input without building its tests or a reusable framework (B OQ-5). |
| C-029 | B | Reuse the existing snapshot; a versioned evidence interface and parameterized runbook are not required to validate this release (B §1; A FR-021/FR-022). |
| C-030 | C | Restart epochs and per-table completeness preserve partial-state meaning as well as interruption evidence (C NFR-003). |
| C-031 | B | An explicit total load cap and one observer process bound test impact more directly than staying below retention capacity (B NFR-007). |
| C-032 | C | The action ledger separates read/local/issue/test writes and stops on an unexpected production write without retaining body-bearing argv (C NFR-001/NFR-004). |
| C-033 | C | Completed, completed-with-defects and blocked accurately distinguish evidence status; repository PR rules still apply separately (C §6). |
| X-001 | tie | B and C correctly identify subject text in the record; A's no-width recipe is not text-free (B FR-002; C S12; Diff X-001). |
| X-002 | A | Historical test-Run creation/binding and question sends are documented; only their applicability today needs a fresh check (A K-23; Diff X-002). |
| X-003 | C | The final scheduled-sweep clause is binding, so neither manual interpretation satisfies it (Authority, iteration 4; C D4). |
| X-004 | B | Present verified absence satisfies a prohibition; retain explicit scope and do not predeclare unchecked live results (B OQ-6; C FR-006). |
| X-005 | C | Neither a non-full flag nor comparison with the same source supplies an independent sent denominator (C FR-002; A FR-005; B §3). |
| X-006 | tie | A and C require a person to witness visibility before and after a read; B makes required dashboard evidence optional (A FR-007; C FR-004; B FR-006). |
| X-007 | C | Actual live bracketing, not artificially deferred reads, determines whether the burst validates the live-loop claim (C D2/FR-001). |
| X-008 | C | Keep retention continuity for the live dashboard test, while separately using B's source check for non-consumption (C D2/NFR-003; B FR-005). |
| X-009 | B | Below-cap/exact-cap/over-cap probes expose more distinct boundaries than repeating 130; one valid loss already triggers filing (B OQ-2; C D2). |
| X-010 | C | Iteration 4 predecides the loss branch, not owner acceptance of a no-loss observation (C FR-005; Authority REQ-1172002). |
| X-011 | tie | A and C keep this validation evidence/documentation-only; B's test-assertion exception risks crossing the separate automation boundary (A NFR-007; C NFR-004; Authority, iteration 4). |
| X-012 | C | Sweep JSON and Markdown can persist questions even though the observer discards asks; check safety before allowing the step (C NFR-002/S21/S22). |
| X-013 | tie | B and C explicitly leave a notice on each downstream issue, preserving both consumers' tracking (B FR-008; C FR-005). |
| X-014 | B | Approved agent setup in an isolated confirmed terminal is sufficient; owner-only typing is not the underlying safety invariant (B FR-001; A FR-003; Seed, Constraints). |
| A-001 | tie | All isolate writes, but none resolves server selection order or post-test Run effects without additional preflight conditions (Diff A-001; C D2). |
| A-002 | tie | All recognize fencing, but none establishes harmless repeated use of the production coordinator terminal (Diff A-002; A FR-004; B FR-003; C NFR-001). |
| A-003 | B | Production-data minimization and explicit stdout disposal best narrow disclosure, though metadata publication still needs review (B FR-002/FR-003; Diff A-003). |
| A-004 | C | Actual live intervals, unresolved measurements and incomplete-burst handling avoid treating the assumed cap mechanism as a result (C D2/FR-002/FR-003). |
| A-005 | C | C preserves both the binding scheduled check and the independent report-privacy gate (C D4/NFR-002; Authority, iteration 4). |
| A-006 | tie | All follow the fork/defect/#727 direction, but no draft or debate itself establishes approval for the planned writes (A NFR-004; B NFR-004; C FR-009; Diff A-006). |
| A-007 | B | B's three-field outcome table most clearly avoids confusing uncertainty in different sweep fields (B FR-013). |
| A-008 | tie | All record a revision, but none proves that the production terminal and scheduled job execute that exact package (Diff A-008). |
| A-009 | C | Run/message keys, unresolved identities and accepted-set intersections make identity uncertainty explicit rather than forcing row-count arithmetic (C FR-002). |

Scope not checked: no live UI, sender, schedule, GitHub state or performance result was tested in this round. Residual risk: safe scheduled-sweep publication and execution provenance remain preflight blockers unless established during execution (C NFR-002, §7; Diff A-008).


## Round 2: Rebuttals

### Variant A Rebuttal


I re-read these sources on 2026-12-10 with Read, grep and sed. I did not use codegraph, because no fresh index envelope was given. Nothing outside this file was written.

- `debate/round1-A.md`, `round1-B.md` and `round1-C.md`
- `diff-analysis.md`
- `blind/variant-A.md`
- the B and C clauses cited below
- `.dev/issues/1172/issue-summary.md:1-64`
- `docs/user-guide/observer.md:70-80,130-160`
- `src/superclaude/cli/observe/commands.py:259-285,500-535`
- `src/superclaude/cli/observe/questions.py:1-30`
- `src/superclaude/cli/sweep/report.py:1-14`
- `.gitignore:256`
- `.dev/issues/409/live-test-guide.md:1-15`
- `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md:10-40`

## Steelman, before the rebuttal

**B's best case after Round 1.** B was the only variant that got the capture step right: send stdout to `/dev/null` and keep the snapshot's `questions` group. Its 60, 100 and 130 boundary bursts carry the most information per message. Its two reads with `createdAt` bucketing are the least intrusive way to measure production traffic. B's advocate also gave six honest concessions: the hybrid sweep rule, a required human witness, a steady phase, a PR limited to documents, an owner decision when nothing is lost, and unresolved sends. With those concessions, B is a lean, correct measurement plan.

**C's best case after Round 1.** C is the only variant that will not let a missing measurement pass as a result. Its key rules are:

- Unresolved sends are counted on their own.
- The (Run id, message id) key matches #726.
- The arithmetic sent = read + lost is enforced only for complete phases.
- Every table carries a completeness status.

It found a real privacy fact: `report.py:8-11` stores the sweep's `asks[].question` "(sanitized, never cut)". It also reads the binding text literally, which is a defensible position for a QA advocate.

## 1. Response to criticisms of Variant A

| # | Criticism (source) | Response |
|---|---|---|
| 1 | The record text carries question subjects, so A's capture command is unsafe (B weakness 1, C weakness 1) | **Conceded in Round 1 and kept.** `commands.py:276-279` prints `record_text(view)` when `--width` is unset, and `export.py:110-111` writes `qid \| text`. A takes B's `> /dev/null` plus `jq` on the `questions` group. |
| 2 | Schema and runbook are speculative scaffolding (B weakness 2, B C-029, C C-029) | **Partial concession.** I drop `schemaVersion: 1` and the closed group list (FR-021): B's extract, extended with C's sender-id sets, carries the same counts. I keep the runbook (FR-022) as one document, for three reasons. (a) It has a named consumer: "#727 releases 1.1 and 1.105 are these same bug-filing and test steps" (`issue-summary.md:59`), so #727 release 1.1 repeats this procedure. (b) It follows an existing house pattern rather than inventing one: `.dev/issues/409/live-test-guide.md:3-4` ("Every step has a pass line") was the person-run guide for PR #503. (c) The traps this run found (stdout carries subjects, terminal rebinding, the order of phases, sweep `--output` producing no `latest.json`) are the facts most expensive to rediscover. They belong in numbered steps, not in narrative prose. It builds nothing for 1.105: `issue-summary.md:62` keeps 1.105 out of #1172, and A's FR-023 says so in the done record. |
| 3 | "`lost: 0` when no read was full" overclaims (B weakness 3, C weakness 2) | **Conceded.** Production sent and lost are "unknown" without a sender-side count (C). |
| 4 | A 60- to 120-minute loop in a coordinator terminal is heavy (B weakness 4) | **Conceded to B's two reads.** C's advocate prefers A's continuous sampling (C concession 1). I still side with B: what drives loss is arrivals between reads (`observer.md:77`), and `createdAt` bucketing measures arrivals without loading the live terminal (A-002.b). |
| 5 | No owner go before Orca writes (B weakness 5) | **Conceded.** B's FR-001 go comes first; A's FR-003 terminal isolation is kept after it. |
| 6 | No boundary burst at exactly 100; the control burst is contaminated (B weakness 6) | **Conceded** (Round 1, concession 2). Use B's 60, 100 and 130. |
| 7 | An exit-code denominator cannot prove acceptance (C weakness 3) | **Conceded.** Use C's accepted-id intersection with an unresolved category. A's NFR-003 ("every count can be recomputed") is kept as the check, with recomputation from id sets rather than from summary fields. |
| 8 | A's FR-008 asserts consumption from a symptom (C weakness 4) | **Partial concession, with a counter-fact.** R2 in A is a fresh `--once` process, and `run_once` builds an empty `Session()` every time (`commands.py:271`). So R2's missing id is what the source returned, not something hidden by a retained screen row. That is the source-side check C wants. C is right that the read status and the parse result must be recorded. The bug should say "the source stopped returning the id below the 100-row window; consumption suspected", not "consumes", until a second occurrence confirms it. |
| 9 | The scheduled sweep was replaced by a manual one (C weakness 5) | **Rejected; see the new evidence in section 3, points E5 to E7.** The binding "Decided" line says "one real sweep" (`issue-summary.md:58`). "One scheduled sweep" appears in the "Take into account" note quoting #706 (`:59`). A runs the scheduled job's `latest.json` when the job exists, and otherwise one manual run. B's advocate moved to this position (B concession 1). |
| 10 | No privacy gate before the sweep (C weakness 6) | **The fact is conceded; the block is rejected.** A's NFR-001 and FR-014 were inconsistent with each other. The fix: the sweep's own output stays in the gitignored `.dev/sweeps/` (`.gitignore:256`). The agent extracts only counts and reason categories with `jq` on named keys and never reads `asks`. The hazard is recorded for the #781 owner. A block cannot help, because C's own required scheduled job writes the same file every 10 minutes (E6). |
| 11 | A permits deferring the read when sends are slow (C weakness 8) | **Partly accepted.** A deferred read measures the cap mechanism, which the fix issue needs. C is right that it does not show what the live loop lost at the rate actually achieved. A already has the owner's interactive screen running during FR-010 (FR-017: "the window-full notice appears after the 130 burst"), so A can report both numbers. The record must label them separately. |
| 12 | Record numbers equal evidence-file fields, which is not an independent recount (C weakness 9) | **Conceded.** Recount from the committed id sets. |

## 2. Updated assessment of the other variants

- **B** is now the strongest source of measurement mechanics: capture, bursts, production rate, the owner go, and the three-field split of "could not determine". Its concessions removed its main gaps. What remains weak:
  - It has no repeatable procedure, so #727 release 1.1 has to reverse-engineer the steps from prose.
  - B FR-001 approves one Run, while B FR-004 prefers a fresh Run per burst. C caught this conflict, and B has not resolved it. The owner's go should name the number of Runs.
  - Its ledger step is probably a no-op, because the ledger job already ran on 2026-12-03 (`observer.md:139`). It is harmless.
- **C** stays the best source of accounting and completeness rules. Two of its positions undermine each other:
  - It requires a scheduled sweep (D4, C:73-80). It also blocks any sweep step until a text-free route is proven (C:223-225). A scheduled sweep run is exactly the thing that writes `asks` text (E6). So if the privacy gate fails, the scheduled requirement can never be met, and REQ-1172004's #706 record is blocked by design.
  - C's X-008 position (keep one observer running for retention) conflicts with its own concession 3: retention can hide consumption on the screen (`questions.py:3-6`).

## 3. New evidence (not cited in Round 1)

- **E1.** `src/superclaude/cli/observe/commands.py:271`: `session = apply_cycle(Session(), result, clock)`. Each `--once` process starts with an empty store, so `inWindow` from a `--once` read is pure source truth, with no retention at all.
- **E2.** `src/superclaude/cli/observe/questions.py:3-6`: in a running observer, a question that a later read no longer returns "stays, marked `no longer in source window`". `docs/user-guide/observer.md:77`: "The questions are in this process's memory only; they are reset when the observer restarts." E1 and E2 together settle X-008. Separate `--once` reads are the right instrument for whether Orca still returns a question. A running interactive screen is the right instrument for what a person sees. A's FR-007 and FR-017 already do both at once.
- **E3.** `docs/user-guide/observer.md:136`: "a folder given with `--output` is never trimmed and gets no `latest.json`". The earlier V-8 run wrote to a temporary output folder (A K-20), so it never exercised the live join. A's FR-014 and B's OQ-4 both require the default folder for this reason; C does not say. This bears on A-005.d.
- **E4.** `docs/user-guide/observer.md:137` and `commands.py:516-522`: `observe --sweep-dir` exists. Without it, the observer reads `.dev/sweeps` of the nearest parent folder of its working directory. A production coordinator terminal's working directory may be another checkout (A-008.a), so every observer read in the join step should pass `--sweep-dir <this checkout>/.dev/sweeps`. All three variants should add this.
- **E5.** `docs/user-guide/observer.md:139`: "Nothing in this change installs a crontab. On the owner's host on 2026-12-03 the crontab ran only `superclaude sweep ledger`." As of the last recorded state there was no scheduled `sweep run`, and C forbids installing one. C's D4 would most likely make REQ-1172004 "blocked" on day one.
- **E6.** `docs/user-guide/observer.md:135-136`: every sweep run copies the old file to `latest.json.bak` and keeps one hour of history in the default folder. A scheduled job therefore writes the same `asks` text six times an hour. Running the sweep once more for this validation adds no new kind of exposure, while C's gate blocks the scheduled sweep C itself requires.
- **E7.** `.dev/issues/1172/issue-summary.md:58` against `:59`. The bold "Decided:" sentence says "one real sweep". The "scheduled" wording is in the "Take into account" note, which quotes #706 and describes the 10-minute schedule as #706's business. The decided text outranks context. A's hybrid satisfies both texts when a job exists and the decided text when none does. The record states which case applied, so the owner can act on #706.
- **E8.** `.dev/issues/1172/issue-summary.md:62`: "The 1.105 part ... is not in #1172, so the owner of #1172 files the follow-up for it or leaves it to #727 and says so in the done record." This supports done-record statements (C-027, C-028) over extra comments. It also limits A's scaffolding to a runbook that repeats human steps (#727 release 1.1), with nothing built for 1.105.
- **E9.** `.dev/issues/1172/issue-summary.md:16`: the worker estimate assumed "evidence is recorded in issue comments rather than repository files". It is an estimate assumption, not a decision, but it weighs against A's three committed files. This is why I move C-001 to B.
- **E10.** `.dev/issues/409/live-test-guide.md:1-4`: the repository already uses a person-run live-test guide with a pass line on every step. A's runbook follows this pattern; it does not invent a new artifact type.
- **E11.** `t17-sample.md`, Measured table: `delivered_at` was "all null" on both reads 6 s apart. This is weak evidence that a `check --all` read does not mark delivery, and it fits A's ordering guard (test non-consumption on the throwaway Run before any production read).
- **E12.** `.dev/issues/1172/issue-summary.md:58`: "The owner of this story runs the V-8 check and one real sweep". The binding block assigns acts to a named actor, and line 7 says the work "needs a person-run live session". This is the case for actor tags on each requirement (S-004).

## 4. The points still split after Round 1

| Point | Round 1 split | My Round 2 position and why |
|---|---|---|
| S-004 | A / tie / C | **A.** The binding text assigns acts to "the owner of this story" (E12). X-006 and X-014 are both about who does what, so an actor tag on every FR is what makes them checkable. C's acceptance line per FR is a strength, but it belongs to S-006, where B wins. |
| S-009 | B / tie / C | **B.** The debt table gives each found item a disposition. One example: "no test pins the absence → candidate input for #727 1.105" agrees with A's OQ 6 and E8. |
| C-008 | tie / A / C | **C (changed).** C's invariant (a successful read between consecutive accepted sends) holds even through an Orca outage, which A's own NFR-006 names as a risk. A's fixed schedule (20 sends, one every 30 s) does not. Use A's parameters as the method that meets C's invariant. |
| C-013 | B / A / C | **A (changed).** E5, E6 and E7. B's advocate moved to A. |
| C-018 | tie / A / C | **A (changed from tie).** A records an owner confirmation line in both branches, which makes REQ-1172002 ("has an owner decision recorded") checkable in the record itself. C has no owner step in the loss branch (C:148). Adopt C's no-loss phrase, "no loss observed at the measured rates". |
| C-024 | B / A / C | **A (changed).** NFR-007 names the exact paths (`.dev/issues/1172/`, `docs/user-guide/observer.md`), so `git diff --name-only` checks it mechanically. B's advocate conceded, and C's rule is the same in substance. |
| C-027 | B / A / C | **B (kept).** #1172 is a sub-issue of #1171, so a tick list in the linked done record reaches #1171's owner without an extra GitHub write (A-006.a). `issue-summary.md:62` makes the done record the place for handoff statements. A's #1171 comment is the weaker option. |
| X-003 | B / A / C | **A (changed).** E5 and E7: the decided text says "real". The hybrid meets both readings, and C's reading most likely blocks. |
| X-008 | B / tie / C | **A (changed).** E1 and E2. `--once` gives source truth without retention masking, and the running interactive screen gives the person's view. A's FR-007 and FR-017 specify both. B has only the first, and C has only the second. |
| X-011 | B / A / tie(A,C) | **A (changed).** Same reasons as C-024. A test assertion is what #727 1.105 will build (B's own debt table says so). |
| A-005 | B / tie / C | **B (kept, with additions).** B gives the most complete ordered recipe: default folder, ledger if missing, a 10-minute limit, a fallback to an explicit `--run` list, and `bound_reached`. Add E4's `--sweep-dir` to every observer read in the join, and E6's local-only handling of `latest.json`. C's privacy block is not adopted. |

## 5. Per-point verdicts

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Changed from A: the header format does not change what gets built, and all three disclose their context |
| S-002 | A | Facts K-1 to K-24 up front with file:line, cited by id in each FR, give one place to maintain them |
| S-003 | tie | Table or prose, all six questions are answered with reasons |
| S-004 | A | The binding text assigns acts to "the owner of this story" (`issue-summary.md:58`); actor tags make X-006 and X-014 checkable |
| S-005 | B | The NFR table with a "Maps to" column is the easiest to trace |
| S-006 | B | Acceptance per FR and NFR is finer than A's per REQ |
| S-007 | A | The "Never kept" column makes deletion an explicit boundary |
| S-008 | B | Evidence classes E1 to E3, with counting rules, separate the write-carrying classes from real traffic |
| S-009 | B | The debt table gives each found item a disposition |
| S-010 | tie | Either traceability form works |
| S-011 | B | Ten numbered risks with mitigations, including the sweep-wording conflict |
| C-001 | B | Changed from A: B's record plus extract, extended with C's sender-id sets, is enough (E9); the runbook is judged under C-029 |
| C-002 | B | Counts only for production Runs; ids only for the test Run |
| C-003 | B | `> /dev/null` plus `jq` on `questions` is the only capture the code proves safe (`commands.py:276-279`, `export.py:110-111`) |
| C-004 | B | An owner go before Orca writes; keep A's FR-003 separate-terminal rule |
| C-005 | B | Changed from tie: a fixed token plus a counter, with grep and a `jq 'keys'` whitelist, is a superset of A's check |
| C-006 | B | Two reads plus `createdAt` bucketing measure arrivals between reads with the least load on the coordinator's terminal |
| C-007 | C | Without a sender-side count, production sent and lost are "unknown" |
| C-008 | C | Changed from tie: the invariant of a successful read between sends survives outages; A's 30 s schedule is the way to meet it |
| C-009 | B | 60, 100 and 130 cover below, at and above the cap; the owner's go must name the number of Runs |
| C-010 | B | A post-burst read is the defining case (`observer.md:77`); record the send time, and label separately what the live screen showed |
| C-011 | C | Accepted-id intersection, unresolved sends, and reconciliation only on complete phases |
| C-012 | A | A fresh-store `--once` R0, R1 and R2 (`commands.py:271`) plus the owner's witness are both re-checkable and "shown" |
| C-013 | A | Changed from B: the decided text says "one real sweep" (`issue-summary.md:58`); no job existed on 2026-12-03 (`observer.md:139`); the hybrid meets both readings |
| C-014 | C | Fact verified (`report.py:8-11`); remedy: keep the output local and gitignored, extract counts only, and record the hazard rather than block |
| C-015 | B | Ordered steps, default folder, `bound_reached` and odd id forms; add C's conflicting-id count and E4's `--sweep-dir` |
| C-016 | B | Three fields kept apart, with an outcome table that includes "not reproduced" |
| C-017 | B | A #706 comment, plus a #954 comment when the no-contract note reproduces |
| C-018 | A | Changed from tie: an owner confirmation line in both branches; adopt C's no-loss phrase |
| C-019 | B | L, the real peak, the 60 s worst-case gap and the no-paging fact; add C's read-only rule |
| C-020 | B | One comment on each issue keeps each issue's thread complete |
| C-021 | B | Changed from tie: "met by absence" per sub-claim, naming the grep, the tests and the goldens |
| C-022 | B | Code lines for ages plus a search for progress words, with A's live look added |
| C-023 | B | Walking every register row is what "marks unsupported coverage" requires |
| C-024 | A | Changed from B: an exact path list is mechanically checkable; B's advocate conceded the test-assertion route |
| C-025 | C | Changed from B: expected versus observed, revision, seen once or repeated, and a regression expectation make defect issues actionable |
| C-026 | A | Timed interactive use on both Runs with five named checks matches "a person uses the dashboard" |
| C-027 | B | The done record lists what #1171 can tick, with no extra GitHub write (`issue-summary.md:62`) |
| C-028 | B | Changed from tie: `issue-summary.md:62` names the done record as the place for the #727 handoff |
| C-029 | A | Narrowed: one runbook in the `.dev/issues/409/live-test-guide.md` pattern, consumed by #727 release 1.1 (`issue-summary.md:59`); the `schemaVersion` JSON is dropped |
| C-030 | C | Completeness status per table, retention epochs, and partial attempts kept |
| C-031 | B | An explicit cap of 300 messages |
| C-032 | C | An action ledger by write class; A's write log is its mechanical source |
| C-033 | C | The three-way done status, keeping B's `/sc:pr-submit --monitor 3` |
| X-001 | B | Record lines carry the subject; B's `/dev/null` is the concrete fix |
| X-002 | A | `t17-sample.md` records `run-create` binding and question sends on 2026-11-11 |
| X-003 | A | Changed from B: the decided text outranks the context note (E7); C's reading blocks by design (E5, E6) |
| X-004 | B | Changed from tie: absence meets a prohibition, stated per sub-claim with its evidence |
| X-005 | C | `windowFull` false does not rule out a consuming read or a missed read |
| X-006 | tie | A and C both require the person's witness; A also keeps mechanical evidence (adopt both) |
| X-007 | B | Loss is defined per read interval; a post-burst read models it, and the live screen's result is recorded beside it |
| X-008 | A | Changed from B: `--once` is source truth with no retention (`commands.py:271`), and the running screen is the person's view; A specifies both |
| X-009 | B | The 100 boundary adds information; a second 130 burst does not |
| X-010 | tie | A and C both require an owner decision on the no-loss branch |
| X-011 | A | Changed from B: a PR of documents only, with named paths; test assertions belong to #727 1.105 |
| X-012 | C | The sweep stores question text; record and contain it, do not block |
| X-013 | B | One comment on each issue |
| X-014 | B | An owner go first, then the agent writes from an isolated terminal (A FR-003) |
| A-001 | tie | Changed from B: all isolate writes, but none settles which end the cap drops or what happens to leftover Runs; record both |
| A-002 | B | Two reads are the lightest use of a production terminal; A's ordering guard runs first |
| A-003 | B | Stdout to `/dev/null` and counts only for production Runs |
| A-004 | tie | All agree on the single read with no paging, and all file the fix |
| A-005 | B | The most complete sweep recipe; add `--sweep-dir` (E4) and local-only `latest.json` (E6) |
| A-006 | tie | None gates GitHub writes one by one; plan approval covers only the listed writes |
| A-007 | B | Three fields kept apart |
| A-008 | tie | None proves which `superclaude` the production terminal runs; record `command -v` and the version there |
| A-009 | C | The unresolved-send category handles the unverified send-id precondition |

Not checked here: today's crontab on the owner host, the current state of #954, and whether `send` prints message ids. All three stay UNVERIFIED until the live run.


### Variant B Rebuttal


Written 2026-12-10. I went second, after `debate/round2-A.md`.

Read in full: `debate/round1-A.md`, `round1-B.md`, `round1-C.md`, `round2-A.md`, `diff-analysis.md`, `blind/variant-B.md`, and `.dev/issues/1172/issue-summary.md`. I read `blind/variant-A.md` and `blind/variant-C.md` only through the quotes in the debate files and the diff analysis.

Code and docs re-read this round with Read, Grep and sed (no codegraph, no index envelope was given; no Orca, GitHub or write command was run):

- `docs/user-guide/observer.md:77,129,134-139,157`
- `src/superclaude/cli/observe/commands.py:259-285,500-535`
- `src/superclaude/cli/observe/export.py:100-125`
- `src/superclaude/cli/observe/view.py:1154-1172`
- `src/superclaude/cli/observe/adapter.py:27-34`
- `src/superclaude/cli/observe/questions.py:1-30`
- `src/superclaude/cli/observe/sweepfile.py:1-8,286-292`
- `src/superclaude/cli/sweep/report.py:1-16`
- `.gitignore:255-256`
- `.dev/tasks/done/TASK-WF-release2OfTheOrc-20261111-203306/artifacts/t17-sample.md:11-40`
- `docs/designs/orchestrator-mode.md:13`
- `docs/user-guide/orchestrator-mode.md:66`

## Position in one paragraph

After two rounds, B is still the cheapest plan that produces every artifact the four REQs name, and it still has the only capture step the code proves safe. But B has five real defects that I found when I re-read it against the other two variants' attacks. I fix four of them by adopting another variant's rule, and I fix the fifth by deleting a step. The defects:

1. No owner witness.
2. No steady phase.
3. A sender-id set that cannot be recounted.
4. A one-Run versus fresh-Run conflict between FR-001 and FR-004.
5. An unordered non-consumption test.

The final merged spec should take B's mechanics, A's actor split and ordering guard, and C's accounting rules. It should adopt none of the extra scaffolding and none of C's blocks.

## 1. Response to criticisms of Variant B

### Steelman first

**A's best case.** A is the only variant that grounded the test-Run write path in a dated record (`t17-sample.md:15,19-20`: `run-create` "creates and binds the Run"; 5 `--type question` sends read back 5 of 5). It adds three things I lack: the actor tag on each requirement, the rule that the test terminal must never be the agent's or a coordinator's (rebinding is a production write by side effect), and an ordering guard that tests non-consumption on the throwaway Run before any production read. It also gives the person a timed, named-check use of the live screen, which is what the issue's first sentence asks for ("A person uses the observer dashboard", `issue-summary.md:24`).

**C's best case.** C is the only variant that will not let a missing measurement pass as a result. Its rules are sound and cheap:

- "Unresolved" sends are counted on their own.
- The key is (Run id, message id), the same key #726 uses.
- Sent = read + lost is enforced only for complete phases.
- Every table carries a completeness status.

C also found a real privacy fact: the sweep file stores question text (`report.py:8-11`, `asks[].question` "sanitized, never cut").

### Table of criticisms and my response

| # | Criticism (source) | Response |
|---|---|---|
| 1 | The human look is optional, so B skips "a person uses the dashboard" and the "shown" in REQ-1172001 (A R1 weakness 1; C R1 weakness 7; A R2) | **Conceded in Round 1 and kept.** B's OQ-3 and FR-006 are wrong. Required: the owner uses the live screen for at least 15 minutes on one real Run and on the test Run (A's FR-017 shape), and confirms the fresh question showed before and after a read. B's `--once --width N` captures stay, but only as renderer checks. They do not stand in for a person. |
| 2 | B lists U1 and U3 (send accepted; `run-create` binds) as UNVERIFIED, but `t17-sample.md:15,19-20` already records both (A R1 weakness 2; X-002) | **Conceded.** `t17-sample.md:19-20` is a dated result. Move U1 and U3 to "verified 2026-11-11; one smoke send confirms it still holds today". |
| 3 | No steady phase on the test Run (A, C; C-008) | **Conceded.** Adopt a steady phase. A's parameters (20 sends, one per 30 s) are the procedure; C's rule is the pass condition. Every accepted send must have a successful read between it and the next send. A phase that fails the rule is marked incomplete, not stitched. |
| 4 | The "bounded" production loss compares `check --all` with the snapshot, which is the same Orca command (A R1 weakness 4; C R1 weakness 2) | **Conceded, and it is worse than I said.** The observer's question read is `QUESTION_TEMPLATE = ("orchestration", "check", "--all", "--types", "question")` (`adapter.py:31-32`). B's extra `check --all ... --json` is the identical read, so it is not independent evidence. If `check` consumes (UNVERIFIED), it is an additional consuming read. Delete the step. Production sent and lost are "unknown". Report row counts, `windowFull`, and rate only (C-007, X-005). |
| 5 | The no-loss branch is decided by rule with no owner step (A R1 weakness 3; C R1 weakness 6) | **Conceded.** REQ-1172002 says "has an owner decision recorded". Iteration 4 pre-decides only the loss branch ("record 'file a fix issue' if bursts lose messages again", `issue-summary.md:58`). In the no-loss branch, record the counts, the phrase "no loss observed at the measured rates" (C's wording), and one owner confirmation line from chat. The loss branch also gets the confirmation line, because it costs one chat message. |
| 6 | The sweep is read as manual-only (A R1; C R1 weakness 5; A R2 point 9) | **Conceded in Round 1; the evidence now fixes the rule (section 3, N3 and N7).** Rule: read the age of `latest.json` first. If a scheduled or coordinator-driven run is fresh, use it. If not, run `superclaude sweep run --root <this checkout>` once into the default folder, and say which case applied. C's reading that a manual sweep "cannot satisfy" the clause is not adopted. |
| 7 | The PR may include "one test assertion" (A R1; C R1; X-011) | **Conceded.** The PR diff is `.dev/issues/1172/` and, if a document gap needs it, `docs/user-guide/observer.md`. `git diff --name-only` checks it mechanically. A test assertion is what #727 release 1.105 will build, and B's own debt table says so. |
| 8 | B discards the sender-id log while committing only the observer extract, so a recount is impossible (C R1 weakness 9) | **Conceded; this is a real defect in B.** `variant-B.md:40` defines S as the sender's ids, but `variant-B.md:86` excludes the id log from commit and `:84` extracts only observer ids. Fix: the extract carries both id sets for the throwaway Run only. Those ids are synthetic and are not question text. C-002 still holds for real Runs: counts and peaks only. |
| 9 | FR-001 approves one Run, FR-004 prefers a fresh Run per burst (C R1 weakness 10; A R2) | **Conceded; I choose.** One fresh Run per burst (three Runs for 60, 100 and 130, plus the steady Run, plus the fresh-question Run, which may be the steady Run). Reason: with one Run, the 130 burst lands in a Run already holding 160 ids, and the result depends on which end Orca's cap drops. That is exactly what nobody has verified (A-001.b). The owner's go names the number of Runs and the message budget (at most 300 in total, NFR-007). |
| 10 | No ordering guard: nothing stops the production reads running before non-consumption is tested (A R1 strength 3, U-004) | **Conceded; B's evidence table lists E1 first and orders nothing** (`variant-B.md:34-36`). Adopt A's guard. The throwaway-Run fresh-question test (E3) runs first. If an id disappears while the Run holds fewer than 100 questions, stop, file it as a High bug in neutral words ("the source stopped returning an id below the 100 window; consumption suspected"), and do not read any production Run. |
| 11 | The terminal for the test Run is left to the owner without a rule (A R1 strength 2, U-003) | **Conceded and adopted.** The test terminal is never the agent's own and never a coordinator's. If no separate terminal can be opened, the test-Run steps stop and the record says so. |
| 12 | Post-burst deferred read is a different experiment from the live loop (C R1 weakness 8; C-010; X-007) | **Partly conceded.** `observer.md:77` defines the loss per interval: "a burst of more than 100 rows between reads may be lost". A post-burst read is the upper bound for the cap, which is what the fix issue needs. But it does not show what the live loop lost. If the owner's live screen runs during the 130 burst (the 15-minute session in item 1), the record labels two numbers separately: "post-burst worst case" and "live loop observed". C's rule "mark the burst incomplete if it does not fit between reads" is still wrong. It turns a sender speed limit into a failed test and may never produce the decision REQ-1172002 needs. |
| 13 | One-shot `--once` reads are not the live exercise (C R1 weakness 7; X-008) | **Partly conceded.** Item 1 covers the person's live use. But `commands.py:271` (`apply_cycle(Session(), ...)`) shows that every `--once` process starts with an empty store, so a `--once` read is source truth with no retention. A retained live screen would show a vanished question as `[no longer in source window]`, not hide it (`questions.py:3-5`). So the two instruments answer different questions. Use `--once` to ask whether Orca still returns the id, and the live screen to ask what a person sees. A's R2 reconciliation (X-008 to A) is right. |
| 14 | The privacy fact about the sweep: B has no disclosure and no gate (C R1 weakness 6; X-012) | **Fact conceded; block rejected** (section 3, N2 to N4). B adds a disclosure line and a preflight. It needs no gate, because the repo already treats the sweep file as operator-local, and the observer drops the `asks` key right after parsing. |
| 15 | "Met by absence" for the token and subtotal sub-claims might read as a gap | **Not conceded.** A, B and C's advocates all moved to B's position in Round 1 (C R1, concession 6). Verified absence meets a prohibition. Keep per-sub-claim wording and the named grep. |
| 16 | B has no repeatable procedure for #727 release 1.1 (A R2 point 2) | **Partly conceded, without a second file.** B's record already lists "every command run" with date, time and tool versions (NFR-003, FR-007). Write that section as numbered steps with named parameters (Run id, burst sizes, duration). The record then doubles as the procedure. A separate runbook is a second document to keep in sync, and #727 holds the gate "do not build anything from this issue before the owner says go" (`issue-summary.md:62`). I keep it as one file. |
| 17 | B's ledger step is probably a no-op (A R2) | **Harmless and already conditional.** FR-012 step 2 reads "`superclaude sweep ledger` if no Run ledger exists". The guide says the ledger job ran on 2026-12-03 (`observer.md:139`), so the step will be skipped. It costs one sentence. |
| 18 | The "debt" table disposes of the subject-in-record row as "follow-up note, not filed" (my own inconsistency, found this round) | **Conceded; see N5.** It conflicts with B's own severity scale (`variant-B.md:150`: High is "any question text found in a record or snapshot"). Disposition changed: during the run, put the record-subject question to the owner as a ruling. If the owner rules that a subject is question text, file it as its own bug. If not, it is a guide wording gap (`observer.md:129`) fixed by one sentence. |

Held positions (not conceded):

- Stdout goes to `/dev/null`, and only the snapshot `questions` group is kept (X-001, C-003).
- The boundary burst at exactly 100 (C-009, X-009). It is the only way to learn whether `windowFull` can fire with nothing lost.
- B's commit shape: two files, no schema.

## 2. Updated assessment of the other variants

- **A** is now my main source for governance: actor tags, the owner go followed by terminal isolation, the ordering guard, the person's timed use, and the hybrid sweep rule. A's R2 concessions removed most of its defects (capture command, `lost: 0`, 120-minute loop, test-assertion PR). What remains:
  - A's runbook is justified by a consumer that does not need a second file (item 16).
  - FR-021's JSON schema is dropped, and A agreed.
  - A's 24-row fact table is useful. Its line numbers will drift, as the issue's own line 138 did, so every verdict must cite the sentence by its words and not only by number.
- **C** is my main source for accounting: unresolved sends, the (Run id, message id) key, complete-phase arithmetic, a completeness status per table, a three-way done status, and the defect-issue fields. Two of C's positions do not survive:
  - The scheduled-sweep requirement plus the privacy block make REQ-1172004 blockable by design (A R2, E5 and E6, which I verified).
  - The "mark the burst incomplete" rule fails for the same reason as item 12.
  C's observer-retention epochs are only needed if one long-running observer is kept (X-008). With separate `--once` reads they are not needed, so I do not adopt them.

## 3. New evidence (file:line, all read 2026-12-10)

| # | Evidence | What it settles |
|---|---|---|
| N1 | `src/superclaude/cli/observe/adapter.py:31-32`: `QUESTION_TEMPLATE = ("orchestration", "check", "--all", "--types", "question")`. B's `variant-B.md:71` adds `check --all --types question --run <id> --json` | B's extra read is the observer's own read. It adds no independence, and if `check` consumes, it adds a consuming read. Delete it. Strengthens C-012 for A (R0, R1, R2 through the observer's own template) and X-005 for C. |
| N2 | `.gitignore:255-256`: "superclaude sweep reports: dated, operator-local, never posted (WC-16). Never tracked." then `.dev/sweeps/` | The repo already treats the sweep file as operator-local and text-bearing. A gate that blocks the sweep is not needed. Local handling plus a disclosure is the house rule. |
| N3 | `docs/designs/orchestrator-mode.md:13` and `docs/user-guide/orchestrator-mode.md:66`: the coordinator runs `/sc:sweep` on every wake (rule WC-16), at most once every 5 minutes; a run leaves one dated report under `<root>/.dev/sweeps/` | Sweeps that write `asks` text already run routinely. A validation sweep adds no new kind of exposure (X-012). It also means a fresh `latest.json` may already exist. The age of the file is the first read, before any manual run. UNVERIFIED: whether the coordinator's sweep writes into this checkout's `.dev/sweeps/`. |
| N4 | `src/superclaude/cli/observe/sweepfile.py:5,291`: "the `asks` list (question text) is dropped right after parsing" and `doc.pop("asks", None)` | The observer never holds the sweep's question text. The hazard sits only in the on-disk file, which the agent must not read. Extract counts and reason categories with `jq` on named keys. |
| N5 | `docs/user-guide/observer.md:129`: "The record and the snapshot hold ids, times and counts. They never hold question text..." against `src/superclaude/cli/observe/export.py:110-111` (record line `f"{q.qid} \| {q.text}"`) and `view.py:1164` (`text` = age, `q.subject`, reason) | A real guide-versus-code mismatch. The payload question is screen-only (`export.py:108-109` comment; `commands.py:509-513`), so the guide is right about the payload and loose about the subject. A candidate finding for REQ-1172003 or REQ-1172004. The owner rules whether a subject counts as question text (item 18). |
| N6 | `docs/user-guide/observer.md:136-137`: a folder given with `--output` gets no `latest.json`; `--sweep-dir <checkout>/.dev/sweeps` exists. `commands.py:516-522` | Confirms A's E3 and E4. B's FR-012 already uses the default folder. Add `--sweep-dir <this checkout>/.dev/sweeps` to every observer read that joins, in case the terminal's working directory is another checkout (A-008.a). |
| N7 | `.dev/issues/1172/issue-summary.md:58` ("one real sweep") against `:59` ("one scheduled sweep", in the quoted #706 context) | Two texts in the same iteration-4 block. A's hybrid satisfies both when a job exists and the decided text when none does. B's R-8, which asks the owner in one line, stays as the record of the conflict. |
| N8 | `docs/user-guide/observer.md:139`: "Nothing in this change installs a crontab. On the owner's host on 2026-12-03 the crontab ran only `superclaude sweep ledger`." | As of the last record there was no scheduled `sweep run`. C's scheduled-only reading would most likely give "blocked" on day one (X-003). |
| N9 | `variant-B.md:50` (FR-001, "create one Run") against `:62` (FR-004, "each burst gets its own fresh Run") | A real internal conflict in B. Resolved in item 9. |
| N10 | `variant-B.md:150` (severity scale) against `:220` (debt row for the subject) | Item 18. |
| N11 | `docs/user-guide/observer.md:77` | The loss is defined per read interval. This supports the post-burst read as an upper bound, and the two-number labelling in item 12. |

## 4. The points still split after Round 1

| Point | Round 1 split | My position and why |
|---|---|---|
| S-004 | A / tie / C | **A (changed from tie).** The actor tag is orthogonal to granularity and costs nothing to add to B's 15 FRs. The binding text assigns acts to "the owner of this story" (`issue-summary.md:58`) and says the work "needs a person-run live session" (`:7`). It makes X-006 and X-014 checkable. A's 23 FRs include the scaffolding ones that A dropped. Granularity itself: B's 15 is about right. C's acceptance line per FR belongs under S-006. |
| S-009 | B / tie / C | **B.** N5 shows the debt table caught a real guide-versus-code mismatch that A and C only treated as a hazard. A's list of UNVERIFIED items is covered by B's U1 to U11. C's "unchecked claims" is the same idea in prose. The table's weak rows (file sizes) are noise. The subject row's disposition was wrong (item 18) and is fixed. |
| C-008 | tie / A / C | **C (changed from A).** C states the invariant: a successful read between consecutive accepted sends. It holds through an Orca outage (the outage on 2026-12-09, `variant-B.md:169`). A's fixed 30 s cadence does not. Use A's parameters to meet C's rule. |
| C-013 | B / A / C | **A (changed from B).** N7 and N8. B's pure-manual reading was weaker. C's reading blocks by design. |
| C-018 | tie / A / C | **A.** An owner confirmation line in both branches makes REQ-1172002 checkable in the record itself. Adopt C's no-loss phrase. |
| C-024 | B / A / C | **A (changed from B).** Named paths are mechanically checkable by `git diff --name-only`. B's test-assertion route is what #727 1.105 will build. |
| C-027 | B / A / C | **B (changed from A).** In Round 1 I voted A because one list on #1171 "closes the loop cheaply". The comment is a GitHub write that no decided text lists (`issue-summary.md:58-64` names #706, #726, #727, #954). The done record is the place the summary already points to (`:62`). Adopt C's guard: #1171 ticks only from linked, completed evidence. |
| X-003 | B / A / C | **A.** N7 and N8. |
| X-008 | B / tie / C | **A (changed from tie).** `commands.py:271` plus `questions.py:3-5`. A specifies both instruments (`--once` for source truth, the running screen for the person), and each answers a different question. B alone lacks the person (item 1). C alone lacks the source check (C's own concession 3). |
| X-011 | B / A / tie(A,C) | **A.** Same reasons as C-024. |
| A-005 | B / tie / C | **B.** B has the most complete ordered recipe: default folder, conditional ledger, time limit, an explicit `--run` fallback, `bound_reached`, odd id forms. Add N6 (`--sweep-dir`), N2 to N4 (local-only handling and disclosure), and C's conflicting-id count. C's privacy block is not adopted. |

## 5. Per-point verdicts

Judged on merit. "tie" means the best answer is a mix, and the reason names the mix.

| Point | Superior approach (A, B, C or tie) | One-line reason |
|---|---|---|
| S-001 | tie | Header format changes nothing that gets built; all three disclose their context |
| S-002 | A | Facts up front with ids that each FR cites; cite sentences by words, since line numbers drift (issue line 138 moved to 157) |
| S-003 | tie | Table or prose, all six questions are answered with reasons |
| S-004 | A | Actor tags make the owner's binding duties checkable (`issue-summary.md:58`); B's 15-FR size is right, so add the tag |
| S-005 | B | The NFR table with a "Maps to" column is the easiest to trace |
| S-006 | B | One acceptance row per FR and NFR is the most complete checklist |
| S-007 | A | A per-artifact "never kept" column makes each deletion an explicit boundary; B's single row says the same less structurally |
| S-008 | B | Evidence classes E1 to E3 with counting rules; add C's unresolved category and the key (Run id, message id) |
| S-009 | B | The debt table found a real guide-versus-code mismatch (N5); fix the disposition of that row |
| S-010 | tie | Either REQ-to-FR table form works |
| S-011 | B | Ten numbered risks with mitigations, including the sweep-wording conflict (R-8) |
| C-001 | B | Record plus extract is enough once the extract carries both synthetic id sets; the runbook is judged under C-029 |
| C-002 | B | Real Runs: counts and peaks only; throwaway Run: ids may be committed (they are synthetic) |
| C-003 | B | `> /dev/null` plus `jq` on the `questions` group is the only capture the code proves safe (`export.py:110-111`, `commands.py:273-279`) |
| C-004 | B | An owner go that names the Runs, burst sizes and message budget comes first; then A's separate-terminal rule |
| C-005 | B | A fixed neutral token plus a counter, a grep over committed files, and a `jq 'keys'` whitelist cover both leak routes |
| C-006 | B | Two reads plus `createdAt` bucketing measure arrivals with the least load on a live coordinator terminal; the person's live use is covered by C-026 |
| C-007 | C | Without a sender-side count, production sent and lost are "unknown" (drop B's circular `check --all` bound, N1) |
| C-008 | C | The invariant of a successful read between accepted sends survives outages; A's 20-at-30 s is the method |
| C-009 | B | 60, 100 and 130 in fresh Runs show both sides of the cap and which end is dropped; the go must name the Run count |
| C-010 | B | A post-burst read is the defining upper bound (`observer.md:77`); label it apart from what the live screen showed |
| C-011 | C | Accepted-id intersection, an unresolved category, and reconciliation only on complete phases |
| C-012 | A | R0, R1, R2 through the observer's own read plus the owner's witness; B's extra `check --all` is the same command and is dropped (N1) |
| C-013 | A | The decided text says "one real sweep" (`issue-summary.md:58`); the hybrid meets both texts; no job existed on 2026-12-03 (`observer.md:139`) |
| C-014 | C | C is the only variant with a check before the sweep; adopt it as a preflight that the repo's own evidence satisfies (N2 to N4), not as a block (see X-012) |
| C-015 | B | Ordered steps, default folder, `bound_reached`, odd id forms; add C's conflicting-id count and `--sweep-dir` (N6) |
| C-016 | B | Three fields kept apart with a four-row outcome table that includes "not reproduced" |
| C-017 | B | A #706 comment plus a #954 comment when the no-contract note reproduces |
| C-018 | A | An owner confirmation line in both branches makes REQ-1172002 checkable; adopt C's no-loss phrase |
| C-019 | B | Measured loss, real peak, the 60 s worst read gap and the no-paging fact; add C's read-only rule |
| C-020 | B | One comment on each issue keeps both threads complete; one comment cannot sit on two issues |
| C-021 | B | "Met by absence" per sub-claim, with the named grep, tests and goldens; verified absence meets a prohibition |
| C-022 | B | Named code lines for ages plus a progress-word search name the files REQ-1172003 needs; add a live look (A, C) at no cost |
| C-023 | B | Walking every register row is what "marks unsupported coverage" needs; add C's fourth state, "historical only" |
| C-024 | A | An exact path list is mechanically checkable; a test assertion is #727 1.105 work |
| C-025 | C | Expected versus observed, revision and time, once or repeated, and a regression expectation make a defect issue actionable |
| C-026 | A | Timed interactive use on a real Run and the test Run with five named checks matches "a person uses the dashboard" |
| C-027 | B | The done record lists what #1171 can tick; no extra GitHub write; adopt C's "linked, completed evidence only" guard |
| C-028 | B | `issue-summary.md:62` names the done record as the place for the #727 handoff |
| C-029 | B | The record already lists every command (NFR-003); write it as numbered steps with parameters so it doubles as the procedure; no schema and no second file |
| C-030 | C | A completeness status per table plus kept partial attempts is the superset; B's step status is a subset |
| C-031 | B | An explicit cap of 300 messages and one observer process at a time |
| C-032 | C | An action ledger by write class with a stop on an unexpected production write; A's write log is its raw source |
| C-033 | C | The three-way done status stops a blocker passing as done; keep B's `/sc:pr-submit --monitor 3` |
| X-001 | B | Record lines carry the subject (`export.py:110-111`, `view.py:1164`); B's `/dev/null` is the concrete fix |
| X-002 | A | `t17-sample.md:15,19-20` records the route tested on 2026-11-11; only "still true today" is open |
| X-003 | A | Decided text says "real"; the hybrid meets both; C's reading blocks by design (N7, N8) |
| X-004 | B | Absence meets a prohibition; stated per sub-claim; "not applicable" hides that the claim was checked |
| X-005 | C | `windowFull` false does not rule out a consuming read or a missed read; "unknown" is cleaner than B's circular bound |
| X-006 | tie | A and C both require the person's witness; A adds mechanical evidence; adopt both; B's "optional" is out |
| X-007 | B | Loss is defined per read interval; a post-burst read is the upper bound; label the live-screen result beside it |
| X-008 | A | `--once` is source truth with no retention (`commands.py:271`); the running screen is the person's view; both are needed |
| X-009 | B | The boundary at 100 adds information; a second 130 burst does not; one valid loss already triggers filing |
| X-010 | tie | A and C both require an owner decision in the no-loss branch; B's by-rule is out |
| X-011 | A | A document-only PR with named paths; a test assertion belongs to #727 1.105 |
| X-012 | tie | C's fact is right and the others missed it; the right remedy is disclose-and-contain (A and B's no-block plus N2 to N4), not C's block |
| X-013 | B | One comment on each issue; one comment cannot sit on two threads |
| X-014 | B | An owner go first, then the agent writes from an isolated terminal (A's rule) |
| A-001 | tie | A has the best evidence for (a) (t17); B's fresh Runs best expose (b), which end the cap drops; none settles (c), leftover test Runs |
| A-002 | tie | B's two reads are the lightest load for (b); A's ordering guard is the best answer to (c); take both |
| A-003 | B | Stdout to `/dev/null`; counts only for real Runs; (c) is contradicted by `export.py:110-111` |
| A-004 | tie | All agree on the single read with no paging and all file the fix; record the send time and mark the PR #586 mismatch if any |
| A-005 | B | The most complete ordered sweep recipe; add `--sweep-dir` (N6) and local-only `latest.json` with a disclosure (N2 to N4) |
| A-006 | tie | None gates the GitHub writes one by one; one chat approval that lists them is cheap and should be stated |
| A-007 | B | Three fields kept apart with an outcome table is the best execution of the shared correction |
| A-008 | tie | None proves which `superclaude` runs in the production terminal; record `command -v` and the version there |
| A-009 | C | Unresolved sends and the (Run id, message id) key handle the unverified send-id precondition better than "count exit codes" |

## 6. What I would carry into the merge

This list is the minimum-risk merge, ordered by cost. Each item is a small edit to one variant's text. None of them adds a file.

1. Take B's capture (`> /dev/null`, `jq` on `questions`), B's boundary bursts, and B's two production reads.
2. Add A's actor tags, the owner go followed by the isolated terminal, the ordering guard, and the timed live use.
3. Add C's accounting (unresolved, key, complete-phase arithmetic, status per table) and C's done status and defect-issue fields.
4. Sweep: read `latest.json` age first; otherwise one manual run into the default folder; `--sweep-dir` on joined reads; disclosure of the `asks` text, no block.
5. PR: `.dev/issues/1172/` and, if needed, `docs/user-guide/observer.md`. Nothing else.
6. Put one question to the owner during the run: does a question subject in the record count as question text (N5)?

Not checked this round: today's crontab on the owner host, the current state of #954, whether `send` prints message ids, whether `check` consumes, and whether the coordinator's `/sc:sweep` writes into this checkout's `.dev/sweeps/`. All stay UNVERIFIED until the live run.


### Variant C Rebuttal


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


## Round 2.5: Invariant Probe

Full table: `invariant-probe.md` (34 findings; UNADDRESSED HIGH 4, MEDIUM 13, LOW 3).

## Round 2.6: Invariant Resolution (targeted, convergence gate)

### Variant A Advocate


Checked on 2026-12-10 against the checkout at 8ba750f63 with Read, Grep and these read-only commands: `uv run superclaude sweep run --help`, `ls -l /usr/local/bin/superclaude`, `cat /opt/uv/tools/superclaude/uv-receipt.toml`, `git merge-base --is-ancestor`, `git log <rev>..HEAD -- src/superclaude/cli`. No codegraph envelope was given, so codegraph was not used. Nothing was run against Orca or GitHub.

| INV | ACCEPT/REJECT | Required spec wording or counter-evidence |
|---|---|---|
| INV-001 | ACCEPT | Confirmed: with no `--run`, `sweep run` calls `run-current` and reads only the bound Run; the ledger is used only when that raises `BindingError` (`src/superclaude/cli/sweep/commands.py:548-566`, `src/superclaude/cli/sweep/probes.py:472-482`; `--help`: "Default: the Run bound to this terminal"). Required wording: "The V-8 sweep runs with one `--run <id>` per production Run that appears in the step-1 observer snapshot, and never names a throwaway test Run; if no explicit list is used, it runs from a terminal where no Run is bound, so the ledger applies. The record states `scope.runs` from the sweep JSON beside the observer's Run set, counts matched and one-sided ids only over workers of Runs in both sets, and treats the 201-of-201 comparison as 'not comparable' unless the original run's Run scope is known." |
| INV-002 | ACCEPT (narrowed) | Confirmed: `/usr/local/bin/superclaude` points at a uv tool install pinned to `IronbellyOrg/IronClaude` rev `51f0c9a13` (2026-12-08, from `/opt/uv/tools/superclaude/uv-receipt.toml`), and both builds print version 6.1.0 (`pyproject.toml:7`). Today the gap has no effect: `51f0c9a13` is an ancestor of 8ba750f63 and `git log 51f0c9a13..HEAD -- src/superclaude/cli` lists 1 commit (none under `cli/observe` or `cli/sweep`). The tool install can change without notice, so the finding stands. Required wording: "Every observer and sweep step runs as `uv run --project <this checkout> superclaude ...`, and the record lists that command form, the checkout commit, and, for any step run with the PATH `superclaude` (such as the owner's interactive screen), `command -v superclaude` plus the `rev` from its `uv-receipt.toml`. A step run from a build whose revision differs in `src/superclaude/cli/observe` or `src/superclaude/cli/sweep` from the checkout commit is marked as such and its verdict cites files at that revision." |
| INV-003 | ACCEPT | Confirmed: `sweep run` ends with `click.echo(payload)` (`src/superclaude/cli/sweep/commands.py:612`), and the payload's `asks` group carries `question`, sanitized and never cut, plus option labels (`src/superclaude/cli/sweep/report.py:8-11`, `:1001-1007`). B's NFR-002 routes only "every questions read" to `/dev/null`, which does not cover the sweep. Required wording: "Stdout of `sweep run` goes to `/dev/null`; stderr is kept. Counts are taken only by `jq` on named keys of `latest.json` (for example `counts`, `scope.runs`, summary fields and row ids), never by printing the file or any `asks` element, and no tool transcript, record or comment may hold the sweep's raw JSON." |
| INV-004 | ACCEPT | Confirmed: the binding line says the owner "records both on #706, and links #954 for the 'could not determine' result", with no condition (`.dev/issues/1172/issue-summary.md:58`), while B's posting map says "link to #954 where it applies" (`blind/variant-B.md:181`) and the "not reproduced" and "by design" rows carry no #954 link (`blind/variant-B.md:139`, `:142`). Required wording: "The #706 comment links #954 in every outcome of FR-013, including 'not reproduced' and 'by design (`classify.py:613`)'; only the comment posted on #954 itself, or a new sweep issue, depends on the outcome row." |

## Notes for the merge

- INV-001 and INV-003 change the same recipe step (FR-012 step 3), so the merged command should read: `uv run --project <this checkout> superclaude sweep run --root <this checkout> --run <id> [--run <id> ...] > /dev/null`, followed by `jq` reads of named keys.
- INV-002's narrowing is about evidence of present harm, not about whether the requirement is needed: the pinned tool install is updated outside this checkout, so the record must name the build each time.


### Variant B Advocate


Read 2026-12-10 in the worktree (read-only). Code read: `src/superclaude/cli/sweep/commands.py:505-623`, `src/superclaude/cli/sweep/probes.py:472-482`, `src/superclaude/cli/sweep/report.py:5-12`. Commands run: `command -v superclaude`, `superclaude --version`, `uv run superclaude --version`, `uv run superclaude sweep run --help`, `ls -la /usr/local/bin/superclaude`. All four findings are right. B's FR-012 step 3, FR-013 outcome table and NFR-002 each carry the fault, and B conceded none of them in Round 2.

| INV | ACCEPT/REJECT | Required spec wording or counter-evidence |
|---|---|---|
| INV-001 | ACCEPT. `commands.py:548-553` calls `probes.bind_run` (`run-current`) first and uses the ledger only in the `except probes.BindingError` branch (`:553-566`). `sweep run --help` says "Default: the Run bound to this terminal". B's FR-012 step 3 (`variant-B.md:125`) passes no `--run`, and it cites `commands.py:547-568` only as "needs a Run source". Run from a bound terminal, the sweep reads one Run, not the whole host. | "The V-8 and 'could not determine' sweep MUST be run as `superclaude sweep run --root <this checkout> --run <id>` with one `--run` per production Run whose workers the observer showed in step 1, and never with a throwaway Run id. It MUST NOT be run from the isolated test terminal (which `run-create` binds) and MUST NOT rely on the default binding. The record MUST list `scope.runs` from the sweep JSON next to the observer's Run set, and every 'only on one side' count and every 'not reproduced' row MUST be stated over the Runs both sides share; a row of 'matched 0 of 0' is not a V-8 result." (The ledger fallback in FR-012 step 2 then becomes optional.) |
| INV-002 | ACCEPT. `/usr/local/bin/superclaude` is a symlink to `/opt/uv/tools/superclaude/bin/superclaude`, a separate uv tool install. `superclaude --version` and `uv run superclaude --version` both print 6.1.0, the same as `pyproject.toml:7`. B's FR-007 records "the observer version string", which cannot tell the builds apart. | "Every observer and sweep command MUST be run as `uv run --project <absolute path of this checkout> superclaude ...`, so the code that runs is this checkout at the recorded `git rev-parse HEAD`. The record MUST show the exact command prefix, `command -v superclaude` and the version string, and MUST state that the version string alone does not identify the build. If the owner's production terminal uses the installed tool instead, the record MUST name that as a separate build and the verdicts MUST say they were checked against the checkout SHA only." |
| INV-003 | ACCEPT. `commands.py:612` does `click.echo(payload)`, and the payload is `to_json(...)`, which carries the `asks` key with `question` and option labels (`report.py:8-12`). B's FR-012 step 3 has no redirect, so the agent's tool output keeps ask text. B's NFR-002 names "a terminal log" and then FR-012 breaks it. FR-002's `/dev/null` covers only the observer. | "Every `sweep run` call MUST send stdout to `/dev/null` (the report and `latest.json` are written by the command itself, `commands.py:591-604`) and stderr to a private file that is checked for the absence of question text before it is read. Counts MUST be taken only with `jq` on named keys of `latest.json` (the whitelist is `scope`, `counts`, `summary`, and the worktree `removable` fields); the `asks` key MUST never be projected, printed or copied. NFR-002 MUST list sweep stdout beside observer stdout." |
| INV-004 | ACCEPT. The decided line reads: "records both on #706, and links #954 for the 'could not determine' result", with no condition (`issue-summary.md:58`). B's FR-013 outcome rows "Session class is not 201 of 201 any more" and "Only the `removable` field is ... by design" (`variant-B.md:139,142`) carry no #954 link, and `variant-B.md:181` says "where it applies". The 'could not determine' result exists in all four outcomes, so the link does too. (A weaker reading is that "links #954 for the result" only means rows where the result is seen. I do not defend it: the plain text is unconditional and a reviewer will check the plain text.) | "The #706 comment MUST link #954 in every FR-013 outcome, including 'not reproduced' and 'by design', each time with the per-class counts. A comment on #954 itself is still posted only where FR-013 says so. The phrase 'where it applies' MUST be removed from the posting map." |


### Variant C Advocate


All four findings are accepted after checking the cited local code and decision text. Verification used Read, Glob and read-only executable-location and UV-help checks; no fresh codegraph envelope was supplied, so codegraph was not used, and no live sweep, Orca or GitHub operation was performed.

| INV | ACCEPT/REJECT | Required spec wording or counter-evidence |
|---|---|---|
| INV-001 | ACCEPT | The comparison sweep shall use repeated explicit `--run` arguments for the ordinary production Runs represented in the observer comparison, excluding throwaway test Runs, rather than rely on the calling terminal's default binding. Record the sweep JSON's actual `scope.runs` beside the observer Run set and collection times, distinguish unmatched scope from a join defect, and permit a historical “not reproduced” verdict only when the compared populations are demonstrably comparable; otherwise mark the comparison incomplete or limited in scope. |
| INV-002 | ACCEPT | Every observer and sweep invocation used as validation evidence, including any scheduled invocation, shall select this checkout explicitly through `uv run --project /home/coder/workspaces/worktrees/IronClaude/issue-1172 superclaude ...`, after verifying that the selected environment imports this checkout's package. Record the actual invocation, resolved executable and imported package paths, checkout revision and local source changes; a PATH lookup and matching version string alone shall not establish which build produced the evidence. |
| INV-003 | ACCEPT | Every sweep invocation shall discard stdout with `> /dev/null`, and retained counts shall come only from an explicit named-key allowlist projection of `/home/coder/workspaces/worktrees/IronClaude/issue-1172/.dev/sweeps/latest.json`, never from `asks`, question text, option wording or a raw report read into the agent transcript. Before execution, independently verify that report publication, history, backups, stderr and scheduled-job logs cannot create question-text copies under the chosen execution scope; if no supported text-free route is established, block the sweep step rather than run it and redact later. |
| INV-004 | ACCEPT | The same-session comment on #706 shall record both V-8 and sweep results and link #954 for the “could not determine” analysis in every outcome, including “not reproduced” and worktree-removal uncertainty that is “by design.” This unconditional link does not require an unconditional update to #954 or a duplicate issue; those actions remain dependent on the verified cause. |


## Scoring Matrix

| Diff Point | Winner | Confidence | Evidence Summary |
|------------|--------|------------|-----------------|
| S-001 | tie (no superior approach) | 92% | Changed from A: the header format does not change what gets built, and all three disclose their context |
| S-002 | Variant A | 75% | Facts K-1 to K-24 up front with file:line, cited by id in each FR, give one place to maintain them |
| S-003 | tie (no superior approach) | 92% | Table or prose, all six questions are answered with reasons |
| S-004 | Variant A | 92% | The binding text assigns acts to "the owner of this story" (`issue-summary.md:58`); actor tags make X-006 and X-014 checkable |
| S-005 | Variant B | 75% | The NFR table with a "Maps to" column is the easiest to trace |
| S-006 | Variant B | 92% | Acceptance per FR and NFR is finer than A's per REQ |
| S-007 | Variant A | 92% | The "Never kept" column makes deletion an explicit boundary |
| S-008 | Variant B | 92% | Evidence classes E1 to E3, with counting rules, separate the write-carrying classes from real traffic |
| S-009 | Variant B | 92% | The debt table gives each found item a disposition |
| S-010 | tie (no superior approach) | 92% | Either traceability form works |
| S-011 | Variant B | 92% | Ten numbered risks with mitigations, including the sweep-wording conflict |
| C-001 | Variant B | 92% | Changed from A: B's record plus extract, extended with C's sender-id sets, is enough (E9); the runbook is judged under C-029 |
| C-002 | Variant B | 92% | Counts only for production Runs; ids only for the test Run |
| C-003 | Variant B | 92% | `> /dev/null` plus `jq` on `questions` is the only capture the code proves safe (`commands.py:276-279`, `export.py:110-111`) |
| C-004 | Variant B | 92% | An owner go before Orca writes; keep A's FR-003 separate-terminal rule |
| C-005 | Variant B | 92% | Changed from tie: a fixed token plus a counter, with grep and a `jq 'keys'` whitelist, is a superset of A's check |
| C-006 | Variant B | 92% | Two reads plus `createdAt` bucketing measure arrivals between reads with the least load on the coordinator's terminal |
| C-007 | Variant C | 92% | Without a sender-side count, production sent and lost are "unknown" |
| C-008 | Variant C | 92% | Changed from tie: the invariant of a successful read between sends survives outages; A's 30 s schedule is the way to meet it |
| C-009 | Variant B | 92% | 60, 100 and 130 cover below, at and above the cap; the owner's go must name the number of Runs |
| C-010 | Variant B | 92% | A post-burst read is the defining case (`observer.md:77`); record the send time, and label separately what the live screen showed |
| C-011 | Variant C | 92% | Accepted-id intersection, unresolved sends, and reconciliation only on complete phases |
| C-012 | Variant A | 92% | A fresh-store `--once` R0, R1 and R2 (`commands.py:271`) plus the owner's witness are both re-checkable and "shown" |
| C-013 | Variant A | 75% | Changed from B: the decided text says "one real sweep" (`issue-summary.md:58`); no job existed on 2026-12-03 (`observer.md:139`); the hybrid meets both readings |
| C-014 | Variant C | 92% | Fact verified (`report.py:8-11`); remedy: keep the output local and gitignored, extract counts only, and record the hazard rather than block |
| C-015 | Variant B | 75% | Ordered steps, default folder, `bound_reached` and odd id forms; add C's conflicting-id count and E4's `--sweep-dir` |
| C-016 | Variant B | 92% | Three fields kept apart, with an outcome table that includes "not reproduced" |
| C-017 | Variant B | 92% | A #706 comment, plus a #954 comment when the no-contract note reproduces |
| C-018 | Variant A | 92% | Changed from tie: an owner confirmation line in both branches; adopt C's no-loss phrase |
| C-019 | Variant B | 92% | L, the real peak, the 60 s worst-case gap and the no-paging fact; add C's read-only rule |
| C-020 | Variant B | 92% | One comment on each issue keeps each issue's thread complete |
| C-021 | Variant B | 92% | Changed from tie: "met by absence" per sub-claim, naming the grep, the tests and the goldens |
| C-022 | Variant B | 75% | Code lines for ages plus a search for progress words, with A's live look added |
| C-023 | Variant B | 92% | Walking every register row is what "marks unsupported coverage" requires |
| C-024 | Variant A | 92% | Changed from B: an exact path list is mechanically checkable; B's advocate conceded the test-assertion route |
| C-025 | Variant C | 92% | Changed from B: expected versus observed, revision, seen once or repeated, and a regression expectation make defect issues actionable |
| C-026 | Variant A | 92% | Timed interactive use on both Runs with five named checks matches "a person uses the dashboard" |
| C-027 | Variant B | 92% | The done record lists what #1171 can tick, with no extra GitHub write (`issue-summary.md:62`) |
| C-028 | Variant B | 92% | Changed from tie: `issue-summary.md:62` names the done record as the place for the #727 handoff |
| C-029 | Variant B | 75% | The record already lists every command (NFR-003); write it as numbered steps with parameters so it doubles as the procedure; no schema and no second file |
| C-030 | Variant C | 92% | Completeness status per table, retention epochs, and partial attempts kept |
| C-031 | Variant B | 92% | An explicit cap of 300 messages |
| C-032 | Variant C | 92% | An action ledger by write class; A's write log is its mechanical source |
| C-033 | Variant C | 92% | The three-way done status, keeping B's `/sc:pr-submit --monitor 3` |
| X-001 | Variant B | 92% | Record lines carry the subject; B's `/dev/null` is the concrete fix |
| X-002 | Variant A | 92% | `t17-sample.md` records `run-create` binding and question sends on 2026-11-11 |
| X-003 | Variant A | 75% | Changed from B: the decided text outranks the context note (E7); C's reading blocks by design (E5, E6) |
| X-004 | Variant B | 92% | Changed from tie: absence meets a prohibition, stated per sub-claim with its evidence |
| X-005 | Variant C | 92% | `windowFull` false does not rule out a consuming read or a missed read |
| X-006 | tie (no superior approach) | 92% | A and C both require the person's witness; A also keeps mechanical evidence (adopt both) |
| X-007 | Variant B | 92% | Loss is defined per read interval; a post-burst read models it, and the live screen's result is recorded beside it |
| X-008 | Variant A | 92% | Changed from B: `--once` is source truth with no retention (`commands.py:271`), and the running screen is the person's view; A specifies both |
| X-009 | Variant B | 92% | The 100 boundary adds information; a second 130 burst does not |
| X-010 | tie (no superior approach) | 92% | A and C both require an owner decision on the no-loss branch |
| X-011 | Variant A | 92% | Changed from B: a PR of documents only, with named paths; test assertions belong to #727 1.105 |
| X-012 | tie (no superior approach) | 75% | C's fact is right and the others missed it; the right remedy is disclose-and-contain (A and B's no-block plus N2 to N4), not C's block |
| X-013 | Variant B | 92% | One comment on each issue |
| X-014 | Variant B | 92% | An owner go first, then the agent writes from an isolated terminal (A FR-003) |
| A-001 | tie (no superior approach) | 92% | Changed from B: all isolate writes, but none settles which end the cap drops or what happens to leftover Runs; record both |
| A-002 | tie (no superior approach) | 75% | B's two reads are the lightest load for (b); A's ordering guard is the best answer to (c); take both |
| A-003 | Variant B | 92% | Stdout to `/dev/null` and counts only for production Runs |
| A-004 | tie (no superior approach) | 92% | All agree on the single read with no paging, and all file the fix |
| A-005 | Variant B | 75% | The most complete sweep recipe; add `--sweep-dir` (E4) and local-only `latest.json` (E6) |
| A-006 | tie (no superior approach) | 92% | None gates GitHub writes one by one; plan approval covers only the listed writes |
| A-007 | Variant B | 92% | Three fields kept apart |
| A-008 | tie (no superior approach) | 92% | None proves which `superclaude` the production terminal runs; record `command -v` and the version there |
| A-009 | Variant C | 92% | The unresolved-send category handles the unverified send-id precondition |

Points won after Round 2: {'tie': 11, 'A': 12, 'B': 34, 'C': 10}. Points whose vote changed between Round 1 and Round 2: 43 (S-001, S-004, S-007, S-009, S-011, C-001, C-005, C-006, C-007, C-008, C-009, C-010, C-012, C-013, C-014, C-017, C-018, C-019, C-020, C-021, C-023, C-024, C-025, C-027, C-028, C-030, C-032, C-033, X-001, X-003, X-004, X-005, X-007, X-008, X-010, X-011, X-012, X-013, A-001, A-004, A-005, A-007, A-009).

## Convergence Assessment

- Points resolved: 67 of 67
- Alignment: 100%
- Threshold: 75%
- Status: CONVERGED (taxonomy covered; the 4 HIGH invariant findings were accepted unanimously in Round 2.6 and become mandatory merge changes)
- Unresolved points: none
- MEDIUM invariant warnings (not blocking): INV-005 to INV-017
