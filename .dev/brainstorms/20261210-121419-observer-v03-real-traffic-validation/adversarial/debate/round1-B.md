# Round 1 opening statement: Variant B (refactorer)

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
