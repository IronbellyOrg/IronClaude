# SPEC variant 2 (refactorer): Observer v0.3 real-traffic validation (issue 1172)

Persona: refactorer. Lens: technical debt, simplification, minimal-risk transformation paths.
Written 2026-12-10 against `origin/integration` at 8ba750f63 (the worktree base). Codegraph index state: none, so every code fact below was read with Read, Grep or the real `--help` output. Nothing in this document was run against Orca, GitHub or the sweep.

## 1. Purpose and the shape of the work

Show, on real Orca traffic, what the observer dashboard (`superclaude observe`, v0.1 plus the v0.2 sweep join) does with coordinator questions, and write down the evidence, two verdicts and the decisions the issue asks for. The work changes no observer code. It produces one committed evidence file, several issue comments, and issues for any bug found.

Refactorer stance, applied throughout:

1. Reuse what exists. The observer already writes a snapshot of ids, times and counts and never question text (`src/superclaude/cli/observe/export.py:167-184`; guide `docs/user-guide/observer.md:129`). Every count in the record comes from that snapshot or from the sender's own id list. No new script is committed.
2. Replace a timing-dependent test with a deterministic one. A burst is "lost" because one read returns at most 100 rows (`src/superclaude/cli/observe/questions.py:22,140-142`; the adapter makes one call and never pages, `src/superclaude/cli/observe/adapter.py:469-512`). So a single `--once` read taken after a burst is the exact worst case the live loop would see when the burst lands inside one 15 second interval (`src/superclaude/cli/observe/collector.py:41`). No terminal, key handling or timing race is needed for the main measurement.
3. One source of truth. The committed file is canonical; comments are short pointers with the headline numbers.
4. Smallest fix path. A gap found in the verdicts is fixed in this work only when the fix is a documentation sentence or one test assertion with no behaviour change. Anything else is filed.

## 2. The six open questions, settled

| ID | Open question | Answer | Reason |
|---|---|---|---|
| OQ-1 | Where does the dated record live? | Both. The canonical record is a committed file `.dev/issues/1172/evidence/real-traffic-record-<YYYYMMDD>.md` (plus a small extract file, FR-007). The issue comment carries the headline counts, the two verdicts, the decision, and a link to that file at the pushed commit. | The pull request needs something to carry, and a comment can be edited or deleted. The effort estimate assumed comments only (`.dev/issues/1172/issue-summary.md`, line "p5 ... assume evidence is recorded in issue comments rather than repository files"); this spec overrides that assumption. The file holds only ids and counts, so it meets the no-question-text rule. |
| OQ-2 | How is a burst produced without writing to a production Run, and is one burst enough? | Create one throwaway Run for the test and send synthetic `question` messages into it only. Run three bursts of 60, 100 and 130 messages, each read once with `observe --once --questions` after the burst. One over-cap burst (130) is enough to trigger the iteration-4 rule; the other two show the boundary (60: nothing lost, flag off; 100: flag on, nothing lost). | The cause is a fixed 100-row read, not chance. The PR 586 figure fits the arithmetic: a 130-message burst lost 30, which is 130 minus 100 (UNVERIFIED that this is the whole mechanism; the harness of PR 586 was not re-read). A single reproduction is "again" in the sense of the rule. Real traffic cannot make a burst safely (a production Run must not receive test writes), and its peak rate is far below 100 per interval (`.dev/issues/409/bmad/spec-orca-observer/release-gates.md:66`). |
| OQ-3 | Can the agent act as "the person" for the live session? | The agent can run every capture step (all steps use `--once`, `--snapshot` and read-only Orca calls, no keyboard input). The owner must be present for two things only: giving the chat go for the Orca writes into the throwaway Run (FR-001), and opening or confirming the terminal that holds that Run. The one judgement that needs a human eye (does the interactive screen look right) is optional and not part of any acceptance check (FR-006). | The interactive loop needs a terminal and exits 2 without one (`src/superclaude/cli/observe/commands.py:56,401-404`), but `--once` does not. The observer must run in the terminal that holds the Run, because a terminal bound to another Run is refused (`consumer_fenced`, `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:36,46`), and the observer never runs `run-use` (`src/superclaude/cli/observe/adapter.py:34-50`). That binding is an owner act. |
| OQ-4 | Is the sweep cron job installed, and does "one real sweep" mean scheduled or manual? | Manual. "One real sweep" is one `superclaude sweep run` on this host, using the default report folder so that `latest.json` exists for the observer to read. Whether a 10 minute job exists is recorded by one read-only look at the host crontab, and no job is installed by this work. If a job is found, its next report is recorded as an extra row, not required. | The guide says nothing installs the job and that on 2026-12-03 only `sweep ledger` ran (`docs/user-guide/observer.md:139`); today's state is UNVERIFIED. Installing a crontab is a lasting host change, which does not fit "read-only validation", and issue 706 owns the schedule. The iteration-4 block says "one real sweep"; its second note says "one scheduled sweep". This spec reads the stronger text as satisfied by the manual run and records the conflict for the owner (Section 9, R-8). |
| OQ-5 | File the 1.105 follow-up now or leave it to #727? | Leave it to #727. The done record names release 1.105 of #727 as the owner of tests that remove the need for human validation. No ticket is filed. Any step of this run that a test could replace is listed in the record as input to #727. | The issue summary allows either, and #727 holds its own gate ("do not build anything from this issue before the owner says go"). A second ticket would duplicate a release item and risks looking like a build start. Fewer tickets, no gate crossing. |
| OQ-6 | Token and subtotal sub-claims: "not applicable" or "met by absence"? Is it a gap? | "Met by absence", stated per sub-claim. It is not a gap. The verdict names the grep that proves the absence and the existing tests that pin the unavailable tokens. | "Not applicable" hides the fact that the claim was checked. The claim "tokens and subtotals are not shown as progress" is true because no such figure exists: a search of `src/superclaude/cli/observe/` for token, subtotal, spend, usage returns only argv tokens, the render type `CountsToken` and the time budget (read 2026-12-10). Cost, settled and frozen are shown as unavailable (`src/superclaude/cli/observe/view.py:127-128,1421-1423`) and goldens and view tests pin them (`tests/observe/test_view.py`, `tests/observe/test_render.py`, `tests/observe/golden_release1_surface.json`). A gap would exist only if a figure appeared. |

## 3. Evidence model (what is counted and how)

Three evidence classes, kept separate because only one of them can carry a write.

| Class | Source | Writes to Orca | Used for |
|---|---|---|---|
| E1 steady real traffic | One or two read-only `observe --once --questions --run <real Run>` reads, taken from the terminal that already holds that Run (the owner's coordinator terminal) | None | Real rate, peak per interval, whether the read window ever fills |
| E2 controlled bursts | Throwaway Run, synthetic messages, `observe --once --questions --run <throwaway>` after each burst | Yes, into the throwaway Run only | Sent, read and lost counts under bursts |
| E3 fresh question | Same throwaway Run, one message, three separate `--once` reads, one read-only Orca-side count | Yes, one message, same Run | Survival across a read |

Counting rules (all by message id, never by text):

- Sent S: the ids the sender received when it sent (E2, E3), written to a private file under `/tmp`, never committed raw.
- Read R: ids in the snapshot `questions.items[].id` (`src/superclaude/cli/observe/export.py:177-184`).
- Lost L: S minus R, counted per burst. Also record `questions.windowFull`, `retained`, `evicted`, `observedOpen` (`export.py:172-175`).
- For E1 there is no independent sender list. "Lost" there is bounded, not measured: the owner-side id count from a read-only `check --all` in the same terminal is compared with the snapshot ids, and `windowFull` false means the window was not truncated. The record says plainly that this bound comes from the same Orca command the observer uses (`adapter.py:32`).
- Peak rate: bucket the snapshot `createdAt` values into 15 second intervals and into hours (the whole Run history up to 100 rows is in one read, so no long watch is needed to get the rate).

## 4. Functional requirements

### FR-001 Gate before any Orca write (REQ-1172001)

Before the first Orca write, the owner gives a go in chat that names: the throwaway Run to be created, the three burst sizes, and the single fresh message. The write set is exactly: create one Run, bind the test terminal to it, send synthetic `question` messages into it. Nothing is sent to any other Run. The agent records the Run id in the record. The test Run is never a production coordinator's Run (seed-brief constraint; the observer's own write verbs stay forbidden, `adapter.py:34-50`).

### FR-002 Capture method (REQ-1172001)

Every observer capture is `superclaude observe --once --questions --run <id> --snapshot <private file> > /dev/null`. The standard output is discarded because the plain-text record holds one `id | text` line per question (`export.py:110-118`, `QuestionLine.text` at `src/superclaude/cli/observe/view.py:269`). Only the snapshot file is kept, and only its `questions` group is extracted with `jq`. `--questions` needs `--run` and a live source (`commands.py:198-212`). No snapshot or screen text from a production Run is committed.

### FR-003 E1 steady real traffic (REQ-1172001)

Read one real Run twice, at least 60 minutes apart, from the terminal that holds it. Record per read: row count, `windowFull`, peak per 15 second interval and per hour from `createdAt`, and the number of new ids between the two reads. Record only counts and peak figures for the real Run in the committed file (ids of real Runs stay out). State the 2026-11-17 reference (41 questions, about 66 hours, at most 6 per hour, `release-gates.md:66`) next to the new figures. If no new question arrives in the 60 minutes, say so; the whole-history peak still stands as the rate evidence.

### FR-004 E2 controlled bursts (REQ-1172001, REQ-1172002)

On the throwaway Run, send bursts B1 = 60, B2 = 100, B3 = 130 synthetic questions, one `--once` read after each, with the sends finished before that read. The read after B3 is the over-cap case. For each burst record S, R, L, `windowFull`. Expected from the code (not a pass condition, a check on understanding): B1 L = 0 and flag off; B2 L = 0 and flag on; B3 L = 30 and flag on. A different result is recorded as found and treated under FR-011. Message text is a fixed neutral token plus a counter, carries no real content, and is never copied into any file. Each burst gets its own fresh Run so reconciliation does not depend on older messages crowding the window; if that costs too many Run creations, one Run may be used with the sets for each burst taken before the next burst starts (the record says which).

### FR-005 E3 fresh question survives a read (REQ-1172001)

Three states, all from `--once` snapshots and one Orca-side count:

1. Before: a read with the throwaway Run empty or holding only earlier synthetic ids; note the count.
2. Send one fresh question; record its id.
3. After read 1: the id is in `questions.items`, `inWindow` true.
4. After read 2, taken after the observer process from read 1 has exited: the id is still there. A read-only `check --all --types question --run <id> --json` by the Run's owner terminal returns it too, counted with `jq length`, text not printed.

The pass statement is: two separate observer reads did not remove the question from what Orca returns. The record also notes that `--once` has no retention across processes (`docs/user-guide/observer.md:77`), so this test is about Orca not consuming, not about the observer store.

### FR-006 Optional corroboration (not acceptance) (REQ-1172001)

SHOULD, only with the owner present and only if time remains: one live session on the throwaway Run in a real terminal for the 130 burst, with `--snapshot` set, to see `retained` and the `no longer in source window` mark (`questions.py:23,115`); and one `reply` to the fresh question to show that an answered question stays listed (guide line 169). The `reply` is a second Orca write kind and needs its own mention in the FR-001 go. A human look at the interactive screen (flicker, keys) follows the existing guide `.dev/issues/409/live-test-guide.md` section 3 and is recorded as seen or not seen, never as a pass condition. Skipping FR-006 is allowed and is written down with the reason.

### FR-007 The dated record and its files (REQ-1172001)

Committed under `.dev/issues/1172/evidence/`:

- `real-traffic-record-<YYYYMMDD>.md`: date and time of each step, `git rev-parse HEAD`, the observer version string, `orca --version` output, every command run, the Run ids of the throwaway Run, S, R, L per burst, E1 counts and peaks, E3 three states, step status (PASS, FAIL, SKIPPED with reason, or SOURCE UNAVAILABLE), the two verdicts, the burst-loss decision, the sweep section, the bug list, the done record.
- `questions-extract-<YYYYMMDD>.json`: the `questions` group of each throwaway-Run snapshot only (ids, createdAt, ageSeconds, inWindow, counts).

Not committed: raw snapshots, `latest.json` and any other file in `.dev/sweeps/` (gitignored, `.dev/issues/706/v8-runtime-check.md:24`), screen captures, the sender id log, anything from a production Run beyond counts and peaks.

### FR-008 Burst-loss decision and notices (REQ-1172002)

Apply the iteration-4 rule exactly:

- If any over-cap burst loses ids (L greater than 0), record the decision "file a fix issue", file one issue on `IronbellyOrg/IronClaude`, and write in it that the fix must store no question text (ids and counts only, the #781 rule). The issue carries the measured L, the real peak from FR-003 and the longest gap between reads that the observer can have (backoff reaches 60 seconds, `collector.py:43`, and longer during an Orca outage), so the owner can rank it.
- If no over-cap burst loses ids, record "accept, not reproduced" with the counts, and say what changed.
- In both cases post one comment on #726 and one on #727 (same owner) with the decision and the counts. #726 needs it because a vote keyed by (Run id, message id) can be complete only if the retained list is complete.

Design of the fix is out of scope. For the fix issue only, note: the observer cannot page this read (single call, no cursor in the register, `unverified-register.md:20,35`), so a real fix is likely an Orca-side or a read-cadence change; re-read `orca orchestration check --help` when filing (UNVERIFIED now).

### FR-009 Verdict for criterion (a): tokens, elapsed time, cost and subtotals are not progress (REQ-1172003)

One written verdict per sub-claim, each naming the files read:

| Sub-claim | Verdict to write | Files to name |
|---|---|---|
| Tokens | Met by absence: no token figure exists | `src/superclaude/cli/observe/view.py`, `render.py`, `export.py`, `parse.py` (search result) |
| Subtotals and total spend | Met by absence | same, plus `docs/user-guide/observer.md:157` |
| Cost, settled, policy frozen | Met: shown as unavailable | `view.py:127-128`, `view.py:1421-1423`, `view.py:1427`; tests and goldens named in OQ-6 |
| Elapsed time is not progress | Met: ages are shown only as ages of data or questions (`view.py:282,296,1176,1299`), and a search for progress, percent, ETA and remaining in `view.py`, `render.py`, `export.py`, `parse.py` finds no figure presented as progress | the same files; guide `docs/user-guide/observer.md:157` |

The verdict cites the guide sentence by its words ("Elapsed time is not progress, and a missing cost is not zero cost"), not by line number alone, because the issue text points at line 138 and the sentence is at line 157 (verified 2026-12-10). The same applies to `view.py` line 128, which still holds `NO_SOURCE_TOKEN`.

### FR-010 Verdict for criterion (b): integration uses confirmed source contracts and marks unsupported coverage (REQ-1172003)

The verdict has three parts:

1. Read paths are fixed templates: worker-list and the one question read (`adapter.py:29-32`), and every other argv is refused before any call (`adapter.py:136-155`).
2. Walk every row of the UNVERIFIED table in `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md:41-67` and the "seen on probe Runs only" list (`:33-37`). For each row write one of: confirmed by this run (with the evidence line), still unconfirmed and marked on screen (with the on-screen wording, copied from the snapshot or the guide, not question text), or unconfirmed and not marked (that is a gap, FR-011). Items this run can confirm: message `id` form and stability on real traffic (E1), the payload shape for the real Run (counted as "n of m have a parsable payload", no content), `--types question` server filtering and the 100-row cap after the filter (E2).
3. The dispatch-id join: confirmed live 36 of 36 on 2026-12-08 (`.dev/issues/706/v8-runtime-check.md`), and `JOIN_ENABLED` is True (`view.py:147`). FR-012 repeats it with the real sweep.

### FR-011 Gap handling (REQ-1172003)

A gap is any claim of the two criteria that the evidence does not support, or any unconfirmed source contract that the screen does not mark. Rule: if the fix is one documentation sentence or one test assertion, with no behaviour change, make it in this branch and name it in the record; otherwise file an issue and link it from the verdict. A gap fix never touches `view.py` or `render.py` logic here.

### FR-012 V-8 re-check and the real sweep, recorded on #706 (REQ-1172004)

In one session, in this order: (1) `superclaude observe --once --width 160 --snapshot <private file>` for the whole host; (2) `superclaude sweep ledger` if no Run ledger exists (the default sweep needs a Run source, `src/superclaude/cli/sweep/commands.py:547-568`; guide line 147); (3) one `superclaude sweep run --root <this checkout>` with the default report folder and a time limit of 10 minutes (UNVERIFIED how long a host-wide run takes; if cut, record it as partial and fall back to an explicit `--run` list of the Runs in the snapshot, as V-8 did); (4) a second `observe --once --snapshot` that reads `latest.json`. Record on #706 and in the committed file: observer rows, sweep rows, ids equal on both sides, ids only on one side, ids not of the form `ctx_` plus 12 hex digits, rows of the snapshot that carry `sweepLifecycle` (`export.py:162-163`) against total, and `bound_reached` from the sweep summary (`src/superclaude/cli/sweep/classify.py:1140-1146`), because a cut changes how many rows have detail. These two local writes (ledger file, report folder) are not Orca writes; the report folder is gitignored.

### FR-013 The 201 "could not determine" result (REQ-1172004)

From the same `latest.json`, count rows per session class (`counts` at `classify.py:1135-1137`, classes at `src/superclaude/cli/sweep/models.py:113-122`) and, separately, worktrees by `removable` and `removable_reason` (`src/superclaude/cli/sweep/report.py:986-988`). The verdict must keep three meanings apart, because the same words appear in three fields:

- Session class "could not determine" (class 8 of 8).
- Worktree `removable`: `removable()` returns "could not determine" at its last line for any worktree with no blocking condition and never returns "yes" (`classify.py:592-613`, reasons at `:93-96`). Inside that field, 201 of 201 would be by design.
- `safe_to_close` values (`classify.py:616-634`).

Outcome rule, written in the record:

| Finding | Action |
|---|---|
| Session class is not 201 of 201 any more (changed by #1207 and #1211, `.dev/issues/1172/accuracy-check.md` rows) | Record "not reproduced", with counts per class; no new issue |
| Reproduced, and the notes are "no contract read" (`classify.py:89`) | Comment on #954 with the counts and reason strings; no new issue |
| Reproduced with another cause | File one sweep issue, link #954, #766 and #939 |
| Only the `removable` field is all "could not determine" | Record "by design (`classify.py:613`)"; if the guide or report wording lets a reader mistake it for a failure, that wording is a FR-011 gap |

The current state of #954 and its "343 could not determine" statement are UNVERIFIED (no copy exists under `.dev/issues/954/`); the issue is read before the comment is posted.

### FR-014 Dashboard exercise on real Runs and bug filing (REQ-1172004)

Run the dashboard against real Runs at 160, 116 and 80 columns with `--once --width N`, once without `--questions` (needs no Run binding) and once with it per FR-003. Anything wrong is logged with its command and output location. Severity (PROPOSED, no rubric exists in the sources):

- High: a wrong figure or label shown as fact, a crash or unusable screen, any Orca write, any question text found in a record or snapshot.
- Medium: a documented claim the screen does not back up, a missing or misleading coverage label, a failed join on a form that is live.
- Low: wording, layout, cosmetic. Listed in the record, not filed.

Each High or Medium becomes its own issue on `IronbellyOrg/IronClaude`, titled with the symptom, holding the command and counts and no question text, then linked from the record and from #1172.

### FR-015 Done record and posting (REQ-1172001 to REQ-1172004)

The record ends with a done section that says: which acceptance lines are met and where; that #727 release 1.105 is left to #727 (OQ-5); that nothing from #727 was built; that #1171's carried-over list can now tick from the named lines. Posting map is Section 6.

## 5. Non-functional requirements

| ID | Requirement | Maps to |
|---|---|---|
| NFR-001 | Read-only observer. No observer option, key or verb writes to Orca (`adapter.py:34-50` forbids `send`, `run-create`, `run-use`, `reply`, `ask`, `dispatch` and more). Orca writes happen only through the owner-approved commands of FR-001, only into the throwaway Run. | REQ-1172001, 1172002 |
| NFR-002 | No question text is stored anywhere: not in a committed file, a comment, an issue, a screenshot, a terminal log or a fix. Stdout of every questions read goes to `/dev/null`. Test messages carry neutral synthetic text. Counts and ids only. A grep of every committed file for the synthetic token must return nothing, and each extract passes a `jq 'keys'` whitelist (id, createdAt, ageSeconds, inWindow, counts). | all |
| NFR-003 | Dated and reproducible. Each step lists date, time, command, working tree commit and tool versions, so another person can repeat it. | REQ-1172001 |
| NFR-004 | GitHub writes go to `IronbellyOrg/IronClaude` only, each with the repo named explicitly. No `--issue` or `--pr` Orca link flags. Nothing is sent to the upstream project. The pull request is opened with `/sc:pr-submit --monitor 3`. | REQ-1172002, 1172004 |
| NFR-005 | No source change required. If a gap fix is made, it is limited by FR-011 and runs through `make lint` and the observer tests (`uv run pytest tests/observe/ -q`). | REQ-1172003 |
| NFR-006 | A failed read is not a pass. If Orca is unavailable (an unexplained outage happened on 2026-12-09), the snapshot `source.status` is recorded (`export.py:196`), the step is SOURCE UNAVAILABLE, and it is repeated later. A partial run is committed as partial. | REQ-1172001 |
| NFR-007 | Bounded load. At most 300 synthetic messages in total, one observer process at a time (guide line 170), per-call limits as built (`adapter.py:57-63`). | REQ-1172001 |
| NFR-008 | The #727 gate is not crossed: nothing from #727 is built, no #727 test is written. | REQ-1172002 |
| NFR-009 | Plain English, no em dashes, no model or vendor names in any committed file. | all |

## 6. Repository versus issue comments

| Artifact | Committed (branch, then PR) | Posted |
|---|---|---|
| Dated record and extract (FR-007) | Yes, `.dev/issues/1172/evidence/` | #1172 comment: headline counts, verdicts, decision, link at the pushed commit |
| Two verdicts (FR-009, FR-010) | Yes, inside the record | #1172 comment: the verdict table |
| Burst-loss decision (FR-008) | Yes | #1172, #726, #727: one comment each |
| V-8 and sweep result (FR-012) | Counts only, inside the record | #706 comment with counts and link to #954 where it applies |
| "Could not determine" analysis (FR-013) | Counts and reason strings only | #954 comment, or a new sweep issue |
| Each High or Medium bug | Listed in the record | Own issue each, linked from #1172 |
| Gap fix (doc line or test) | Yes, if FR-011 allows | Named in the #1172 comment |
| Raw snapshots, `latest.json`, sender id log, screen output | Never | Never |

The existing untracked `.dev/issues/1172/` files and this brainstorm folder follow the repository's normal staging rules; this spec adds only the `evidence/` folder.

## 7. Acceptance checks per requirement

| Req | Check | Pass when | Maps |
|---|---|---|---|
| FR-001 | Read the record header | Owner go quoted with date, throwaway Run id named, no other Run id appears in any Orca write command | 1172001 |
| FR-002 | List the commands in the record | Every observer command has `--once --snapshot` and discards stdout; none uses `--fixture` | 1172001 |
| FR-003 | Open the E1 section | Two dated reads, row counts, `windowFull`, peak per 15 seconds and per hour, new ids between reads (or "none arrived") | 1172001 |
| FR-004 | Open the E2 table | Three bursts, S, R, L and `windowFull` per burst, sender wall time shorter than the 15 second interval or the reason it was not | 1172001, 1172002 |
| FR-005 | Open the E3 section | Three states, the id in both later reads, the Orca-side count of 1 | 1172001 |
| FR-006 | Look for the SKIPPED line or the evidence | Either done with counts, or skipped with a reason | none (optional) |
| FR-007 | `ls .dev/issues/1172/evidence/`, `jq 'keys'` on the extract, grep for the synthetic token | Both files exist, keys are in the whitelist, grep finds nothing | 1172001 |
| FR-008 | Compare decision with S, R, L | Decision text matches the rule; fix issue filed (or "not reproduced"); comments on #726 and #727 exist; fix issue states "no question text" | 1172002 |
| FR-009 | Read the four-row verdict | Each row has a verdict word and named files; guide sentence cited by words | 1172003 |
| FR-010 | Read the register walk | Every row of `unverified-register.md:41-67` has one of the three outcomes; join cited | 1172003 |
| FR-011 | Read the gap list | Each gap is fixed (diff shown) or linked to an issue | 1172003 |
| FR-012 | Read the #706 comment and the record | Counts present: observer rows, sweep rows, equal ids, one-sided ids, odd-form ids, rows with `sweepLifecycle`, `bound_reached` | 1172004 |
| FR-013 | Read the outcome table | One row selected, three field meanings kept apart, #954 linked | 1172004 |
| FR-014 | List the bug entries | Each High or Medium has its own issue number, linked in the record and on #1172 | 1172004 |
| FR-015 | Read the done section | All four statements present | 1172001 to 1172004 |
| NFR-002 | Run the grep and `jq` guards on every committed file | No hit, no key outside the whitelist | all |
| NFR-004 | `gh issue view` and `gh pr view` URLs | Each starts with `https://github.com/IronbellyOrg/IronClaude/` | 1172002, 1172004 |
| NFR-005 | `git diff --stat origin/integration` | Only `.dev/issues/1172/`, the brainstorm folder, and any FR-011 doc or test line | 1172003 |

## 8. Debt found while specifying (disposition, no code change)

| Item | Disposition |
|---|---|
| The issue cites a guide line by number and that number moved (138 to 157) | Verdict cites the sentence, not the number (FR-009) |
| "Could not determine" is one phrase for three fields in the sweep | Keep apart in the verdict (FR-013); a wording gap, if found, is a FR-011 fix |
| No test asserts that no token or spend figure exists | Not added here; the goldens already pin the three unavailable tokens. Candidate input for #727 release 1.105 |
| The only in-product loss signal is `windowFull`, which also fires when exactly 100 rows came back with none lost (`questions.py:140-142`) | Shown by burst B2; recorded as a known false alarm, not a bug |
| The record lists a subject per question (`export.py:110-118`) while the snapshot does not | The record is never kept from questions reads (FR-002); an owner decision on whether the record should drop it is a follow-up note for the #781 owner, not filed |
| `view.py` (1702 lines) and `render.py` (1463 lines) are large | No change; out of scope |

## 9. Risks

| ID | Risk | Mitigation |
|---|---|---|
| R-1 | Orca is interrupted mid-run (outage seen 2026-12-09) | NFR-006; steps are independent and dated; partial record committed |
| R-2 | The terminal that holds the throwaway Run cannot also send into it, or `run-create` needs `run-use` to bind (UNVERIFIED) | First step is a smoke read (`--once --questions --run <id>`, expecting an empty OK state, not `consumer_fenced`); the owner opens the terminal; the finding is recorded either way |
| R-3 | `send --type question` is accepted but the message shape differs from a worker question (Q-3 UNVERIFIED, `unverified-register.md:49`) | The burst result depends on the read cap, not the shape; the record states this limit |
| R-4 | The burst takes longer than one interval, so a live loop would not lose anything | Method is a post-burst `--once` read, which models the worst case; wall time of the sends is recorded |
| R-5 | Question text lands somewhere durable (terminal scrollback, Orca terminal transcript, shell history) | Stdout to `/dev/null`; synthetic text is neutral; real-Run reads are made by the owner on screen only; whether Orca keeps terminal text is UNVERIFIED and is asked of the owner |
| R-6 | Real traffic holds no burst, so E1 only shows the quiet case | Said in the record; severity of the burst loss is argued from rate and gap, not from a real burst |
| R-7 | Host-wide sweep is slow or cut by its caps (`bound_reached`) | 10 minute limit, partial status, fallback to an explicit Run list |
| R-8 | Iteration-4 text says "one real sweep" and also "one scheduled sweep" | Read as manual (OQ-4); the owner is asked in chat to confirm in one line |
| R-9 | A gap fix grows beyond a doc line | FR-011 limit; otherwise filed |
| R-10 | Estimate (9 hours) assumed comments only and no committed files | The committed file adds little work, since the counts are already needed |

## 10. Out of scope

- Any change to observer or sweep behaviour, including a burst-loss fix (filed, not built).
- Building any part of #727 (two-way answering, release 1.105 tests) or #781.
- Installing the sweep cron job.
- Writes to any production Run, or use of `run-use` on a live coordinator.
- Storing question text in any form, including an export or redaction scheme.
- Capacity measurement of Runs or sessions (guide line 158 stays as written, unless a run contradicts it, which would be a FR-011 gap).
- Remote hosts, other branches' observer work, Orca upgrades.
- Pulling or pushing to the upstream project; Orca link flags.

## 11. Verified facts (read 2026-12-10) and UNVERIFIED items

| Fact | Source |
|---|---|
| Question read argv template is `orchestration check --all --types question`, then `--run <id> --json` | `src/superclaude/cli/observe/adapter.py:32,111-117` |
| Worker list template, limit 100; at most 5 calls per cycle | `adapter.py:29`, `:57` |
| Forbidden prefixes include `send`, `run-create`, `run-use`, `reply`, `ask`, `dispatch`, `check`, `--ack` | `adapter.py:34-50` |
| One question call, no paging; `consumer_fenced` and `no_active_terminal` get their own codes | `adapter.py:469-512`, `:66-69` |
| Retention bound 1,000; window 100; `window_full` is exactly 100 rows; no read marker; a missing question stays marked "no longer in source window" | `questions.py:1-12,21-23,98-137,140-142` |
| Interval 15 s, cycle budget 15 s, backoff cap 60 s, 4 worker-list pages plus 1 message call | `collector.py:41-47` |
| Interactive mode exits 2 without a terminal; `--once` has no such need; `--questions` needs `--run` and a live source | `commands.py:56,401-404,198-212` |
| Snapshot after `--once` only with `--snapshot`; live mode writes it every new cycle | `commands.py:259-285,423-426` |
| Snapshot `questions` group holds run id, state, observedOpen, windowFull, retained, evicted, items with id, createdAt, ageSeconds, inWindow | `export.py:167-184` |
| Plain-text record holds one line per question, the id followed by the line text | `export.py:96-125` |
| Unavailable tokens and `JOIN_ENABLED` | `view.py:127-128,147,1421-1423,1427` |
| Guide: burst-loss disclosure, retention in memory only | `docs/user-guide/observer.md:77` |
| Guide: "Elapsed time is not progress..." sentence | `docs/user-guide/observer.md:157` |
| Guide: nothing installs the sweep job; crontab ran only `sweep ledger` on 2026-12-03; sweep needs a ledger or `--run` | `docs/user-guide/observer.md:139,147` |
| `removable()` falls through to "could not determine" and never returns "yes" | `src/superclaude/cli/sweep/classify.py:592-613` |
| Eight classes, the last "could not determine" | `src/superclaude/cli/sweep/models.py:113-122` |
| Sweep counts and `bound_reached` | `classify.py:1135-1146` |
| Sweep default Run source is the ledger | `src/superclaude/cli/sweep/commands.py:547-568` |
| Real rate 41 questions over about 66 hours, at most 6 per hour | `.dev/issues/409/bmad/spec-orca-observer/release-gates.md:66` |
| Observer must run in the terminal that holds the Run (Q-1 FAIL) | `release-gates.md:54`; `unverified-register.md:36,46` |
| Dispatch-id join 36 of 36 on 2026-12-08, temp output folder, `.dev/sweeps/` gitignored | `.dev/issues/706/v8-runtime-check.md:5-24` |
| Real option surface of `observe` and `sweep run` | `uv run superclaude observe --help`, `uv run superclaude sweep run --help` |

UNVERIFIED: (U1) `send --type question --to run:<id>` is accepted into a throwaway Run; (U2) which terminal can both send to and read it; (U3) whether `run-create` binds the terminal; (U4) that `check --all` has no cursor today; (U5) the current text of #954; (U6) host-wide sweep run time; (U7) how PR 586 produced its burst and whether 130 minus 100 is its whole mechanism; (U8) today's crontab; (U9) whether Orca keeps more than the newest 100 question rows; (U10) whether Orca or the shell keeps terminal text; (U11) the exact path of the sender's returned message id in `send --json` output.

## 12. Traceability

| REQ | Requirements |
|---|---|
| REQ-1172001 | FR-001 to FR-007, FR-015, NFR-001 to NFR-003, NFR-006, NFR-007 |
| REQ-1172002 | FR-004, FR-008, FR-015, NFR-001, NFR-004, NFR-008 |
| REQ-1172003 | FR-009 to FR-011, FR-015, NFR-005 |
| REQ-1172004 | FR-012 to FR-015, NFR-004 |
