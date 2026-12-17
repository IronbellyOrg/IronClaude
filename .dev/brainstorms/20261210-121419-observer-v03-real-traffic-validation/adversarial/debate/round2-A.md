# Round 2 rebuttal: Variant A (architect: maintainability and extension scaffolding)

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
