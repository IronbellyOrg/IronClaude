# Round 2 rebuttal: Variant B (refactorer: technical debt, simplification, minimal-risk transformation)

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
