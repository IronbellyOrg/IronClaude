# Observer v0.3 real-traffic record (issue 1172), 2026-12-10

Counts only. No question text, subject, option label or payload body appears in this file. The synthetic marker is written as `<canary prefix>`. Raw files live in a private temp folder `$T` (mode 700, outside the repository) and are removed at the end. Plan: `.dev/tasks/to-do/TASK-WF-designSpecRegen-20261210-193051/TASK-WF-designSpecRegen-20261210-193051.md`.

## Preflight

| Fact | Value |
|---|---|
| UTC start | 2026-12-10T19:33:30Z |
| Host | 4ce1d14f1b3b |
| Checkout revision (`git -C $CK rev-parse HEAD`) | 8ba750f631da73649eb2a96c7ad57ed77edd7308 |
| `orca --version` | 1.4.245-aidev02.5fa1a6608658 |
| Orca reachable (`orca status --json`, `.result.runtime.reachable`) | true (state ready) |
| `crontab -l` lines naming `superclaude` | 2: `issue-watch run-all` every minute; `sweep ledger` every 30 minutes. No `sweep run` job (the 10-minute session sweep is not installed on this host). |
| Agent build prefix | `SC="uv run --project $CK superclaude"`, used only with `observe` and `sweep` (NFR-009) |
| Import path (`uv run --project $CK python -c 'import superclaude; print(superclaude.__file__)'`) | `$CK/src/superclaude/__init__.py` (inside the checkout) |
| `command -v superclaude` | `/usr/local/bin/superclaude` (resolves to `/opt/uv/tools/superclaude/bin/superclaude`) |
| `superclaude --version` | `SuperClaude, version 6.1.0`. The version string 6.1.0 alone does not identify the build: the checkout and the PATH tool both print it. |
| PATH tool `rev` (`/opt/uv/tools/superclaude/uv-receipt.toml`) | 51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998 |
| `git -C $CK log <rev>..HEAD -- src/superclaude/cli/observe src/superclaude/cli/sweep` | empty (0 commits): the PATH build does not differ from the checkout for `observe` and `sweep`, so owner steps run with the PATH build are not marked "different build". |
| Sweep privacy (`git check-ignore -v $CK/.dev/sweeps/latest.json`) | `.gitignore:256:.dev/sweeps/` (ignored) |
| Agent terminal handle (`ORCA_TERMINAL_HANDLE`) | recorded in `$T` only; compared with the test terminal in the test-terminal section |

## Go

Asked once in chat on 2026-12-10 (about 19:41Z), before any Orca write. The owner's answer, quoted: "Yes (Recommended)", the option described as "The agent runs the smoke, steady, fresh-question and three burst phases within those numbers, including one reply to its own test question."

| Go term | Value |
|---|---|
| Test Runs | 4 new throwaway Runs created by the agent: steady, B1, B2, B3 |
| Burst sizes | 60, 100, 130 |
| Fresh message | one synthetic fresh question in the steady Run |
| Message total | 312 synthetic sends (smoke 1 + steady 20 + fresh 1 + 60 + 100 + 130); ceiling 350 for any rerun |
| `reply` | allowed: one reply to one of the agent's own test questions |
| Terminal | one dedicated new terminal `t1172-test`; no write to any production Run |

`$T/write.log` was empty (0 bytes) when the go was recorded.

## Test terminal

| Fact | Value |
|---|---|
| Created | 2026-12-10, `orca terminal create --worktree path:$CK --title t1172-test --json`, from the agent's own shell |
| Test terminal handle | `term_2bc98858-f63f-48c1-af3c-f8742a521df1` (its shell's `ORCA_TERMINAL_HANDLE` prints the same value) |
| Agent's own handle | `term_f8672744-81e9-49c6-b140-07b2e5cdccc9` |
| Differ | yes |
| Command form | every test-Run command is sent with `orca terminal send --terminal <test handle> --text "<cmd> > <out> 2> $T/<step>.err; echo \$? > $T/<step>.rc" --enter`; `<out>` is `/dev/null` for every `observe` read and `$T/<step>.out` otherwise; results are read only from those files with `jq` on named fields |

## Smoke

Steady Run `run_180e5a6a1cf7` (created from the test terminal, objective "t1172 steady").

| Step | Result |
|---|---|
| Empty first read R0 (`observe --once --questions --run <id> --snapshot $T/p0-r0.json`) | exit 0; source OK; questions state OK, `code` null, `windowFull` false, retained 0, observedOpen 0, items 0 (not `consumer_fenced`) |
| One smoke send (`send --to run:<id> --type question --subject <canary prefix>-P0-1 --body <canary prefix>-P0-1 --json`) | exit 0, `ok` true; reply keys `message`, `mutation`; message id `msg_8e4f915c1353` |
| Read R1 | exit 0; state OK; retained 1, observedOpen 1; ids = {`msg_8e4f915c1353`}; item keys `ageSeconds`, `createdAt`, `id`, `inWindow` |

Settled open points (source section 6):
- `--from` is not needed: `send` from the test terminal succeeds without it.
- `send --json` returns the message id at `.result.message.id`.
- Counting method: S is the set of ids returned by `send --json` (`.result.message.id`); a send with a non-zero exit or no id is "unresolved". R is the set of `.questions.items[].id` over the phase's reads.

Completeness: complete (S 1, R 1, read 1, lost 0, unresolved 0).

## Steady

Phase P1 in the steady Run `run_180e5a6a1cf7`: 20 sends one every 30 s (first send 19:51:11Z, last 20:00:41Z), a read 15 s after each send (reads 19:51:27Z to 20:00:57Z).

| Count | Value |
|---|---|
| Attempted sends | 20 |
| Accepted (exit 0 with a message id) | 20 |
| Failed (non-zero exit) | 0 |
| Unresolved (exit 0 without an id) | 0 |
| S (sent id set) | 20 |
| Reads | 20, all exit 0, all source OK and questions state OK, `windowFull` false on every read |
| R (ids over the 20 reads, smoke id included) | 21 |
| read = S ∩ R | 20 |
| lost = S minus R | 0 |
| Gaps between reads | 29 to 31 s; a successful read between every two consecutive sends (no gap missed) |
| Item count per read | 2, 3, ... 21 (one more per read) |
| Message id stability | every id seen in a read is present in every later read (20 reads compared); 0 ids changed |

Completeness: complete (no failed, unresolved or partial read).

## Fresh

Phase P2 in the steady Run `run_180e5a6a1cf7` while it held 21 questions (fewer than 100). Fresh id: `msg_01b280a974b9` (one synthetic send, `<canary prefix>-F1`, accepted at 20:02:57Z).

| Read | UTC time (`generatedAt`) | Items | Fresh id listed | `inWindow` | `delivered_at` (direct `check --all --types question` read, `jq` on that one field) |
|---|---|---|---|---|---|
| R0 (before the send) | 20:02:47Z | 21 | no (not yet sent) | absent before send | absent before send (0 of 21 rows had a non-null `delivered_at`; `acknowledged` null) |
| R1 (after the send) | 20:02:59Z | 22 | yes | true | null |
| Owner screen window 1 | about 20:23Z to 20:24Z | | | | |
| R2 (21 minutes later, after window 1) | 20:24:58Z | 22 | yes | true | null (0 of 22 rows non-null; `acknowledged` null) |
| Owner screen window 2 | about 20:25Z to 20:28Z | | | | |
| Reply | 20:28Z | | | | one `orca orchestration reply --id <fresh id> --run <steady id>` (allowed by the go), exit 0, `ok` true |
| R3 (after the reply) | 20:29:00Z | 22 | yes | true | not read |

The agent sent nothing to the `t1172-test` tab while either owner screen was open; each window ended with the owner's answer that the dashboard was closed.

Owner's confirmation lines (chat, 2026-12-10):
- Window 1: the owner pasted the screen and then answered "Closed". The screen showed the steady Run only (`one Run only: run_180e5a6a1cf7`), `seen, not resolved: 22`, the disclosure line "bounded best effort; coverage unknown; at most 100 rows per read, not 100 questions; bursts over 100 rows between reads may be lost", 22 rows with plain ages (the fresh question at "21m"), `question read: OK 3s`, and "no read marker in source: answered questions stay listed".
- Window 2: the owner pasted the screen and then answered "Closed". Same 22 rows (fresh question at "22m"), `question read: OK 4s`, `collected 0 / reported 0` and `no source: settled, frozen, cost` in the counts strip, `sweep file: none found`, footer `shown 0/0` (the worker list, 0 workers in scope).

Results:
- Non-consuming read: the fresh id is present at R2 after R1, two direct `check --all` reads, one observe read and the owner's first screen session, so these reads did not consume it. No high finding.
- R3: still listed open (documented limit): the answered question stays in the list with no closure evidence (`closureEvidence` "unavailable"), as the screen line "no read marker in source: answered questions stay listed" says.
- `delivered_at` stayed null on every row read, before and after the observer reads; the observer never reads it.

Completeness: complete.

## Bursts

Label: post-burst worst case (one read after the last send of each burst, then one direct `check --all --types question --run <id> --json` read). Each burst ran in a new Run created from the test terminal after every read of the previous Run and the owner's look at it had finished. Sends were one wrapped loop in the test terminal, as fast as the CLI allows. "Rows skipped by the parser" = direct row count minus snapshot item count.

| Burst | Run id | Attempted | Accepted | Failed | Unresolved | S | R | L | Send start | Send end | Direct rows | Snapshot items | Rows skipped by the parser | `windowFull` | Expected | Owner's screen report | Completeness |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B1 (60) | `run_038ae2ab2967` | 60 | 60 | 0 | 0 | 60 | 60 | 0 | 20:31:21Z | 20:31:34Z | 60 | 60 | 0 | false | L 0, `windowFull` false | Owner pasted the screen and answered "Closed, go": 60 rows, `seen, not resolved: 60`, no window-full notice, `question read: OK 3s`; rows sent in the same second are not listed in send order | complete |

| B2 (100) | `run_21d2ec0d1e99` | 100 | 100 | 0 | 0 | 100 | 100 | 0 | 20:44:48Z | 20:45:10Z | 100 | 100 | 0 | true | L 0, `windowFull` true | Owner pasted the screen and answered "Closed, go": notice "window full: older questions may be missing" shown, count `100+ (window full)`, line "questions shown 70 of 100 (oldest first; 30 newer not shown; e exports all)", `question read: OK 3s` | complete |

| B3 (130) | `run_13f200484484` | 130 | 130 | 0 | 0 | 130 | 100 | 30 | 20:51:10Z | 20:51:38Z | 100 | 100 | 0 | true | L 30, `windowFull` true | Owner pasted the screen: notice "window full: older questions may be missing" shown, count `100+ (window full)`, line "questions shown 70 of 100 (oldest first; 30 newer not shown; e exports all)", oldest listed row is send 31 of the burst, `question read: OK 2s` | complete |

First reads of the three new Runs: exit 0, state OK, 0 items each (none `consumer_fenced`).

Expected against measured (expectations, not pass conditions): B1 expected L 0 with `windowFull` false, measured L 0, false. B2 expected L 0 with `windowFull` true, measured L 0, true. B3 expected L 30 with `windowFull` true, measured L 30, true. The 30 lost B3 sends are send positions 1 to 30, the oldest: one direct read returns at most 100 rows, newest first, so a burst of more than 100 between two reads loses its oldest part.

Send totals: `$T/write.log` holds 312 `send` lines (smoke 1, steady 20, fresh 1, B1 60, B2 100, B3 130), 4 `run-create` lines and 1 `reply` line, all against the 4 Run ids of the go; 312 equals the go's total (ceiling 350).

Findings from the bursts (severity proposed by the agent; the owner's screen session in Task 7 may change it):
- Low: rows created in the same second are listed out of send order on screen (B1, B2, B3 screens). Reason: ordering within one second is not a stated requirement; ages are equal.
- Low: on a full window the screen shows "questions shown 70 of 100 (oldest first; 30 newer not shown; e exports all)", so the 30 newest rows are below the fold while the notice warns about older ones. Reason: the line states the count and the export key, and the list scrolls; nothing is lost from the snapshot.
- Not a defect: B3 lost 30 of 130 at the 100-row read cap, as the on-screen disclosure says ("bursts over 100 rows between reads may be lost"). The burst-loss decision is Task 9.

## Production

Asked in chat on 2026-12-10 after the fresh check passed, with copyable commands: two production question reads at least 60 minutes apart from a terminal holding a busy coordinator Run, and one screen session of at least 15 minutes without `--questions`.

Production question reads: not done.
- Attempt 1 (21:07Z): the owner ran the read-1 line in a Claude session's own terminal. Its `orca orchestration run-current` returned no Run, so the read ran with `--run null`. Snapshot: source OK, questions state FAILED, code `exit:1`, 0 items. The read does not count.
- The owner then reported, quoted: "none of my coordinators have a run bound to them apparnelty". No terminal held a busy coordinator Run, so no production question read was possible. Reads 1 and 2 are recorded "not done", with this reason.
- Production sent, read and lost: unknown. The peak per 15 s and per hour, the row counts, `windowFull` and the new-id count: not measured. The 2026-11-17 reference rate (the coordinator's own production Run read on 2026-11-17, 41 questions, `unverified-register.md:33-34`) stands unchanged beside this gap.
- The sent, read and lost figures that meet the record requirement come from the test-Run phases (Steady, Fresh, Bursts).
- No production Run id or message id appears in this record; the failed attempt's snapshot stays in `$T`.

Production screen session: done. The owner ran `superclaude observe --sweep-dir $CK/.dev/sweeps` in a plain terminal (not `t1172-test`, not a coordinator) after the manual sweep, for at least 15 minutes, about 21:15Z to 21:35Z. The PATH build is the same as the checkout for `observe` and `sweep` (Preflight). Owner's answer, quoted: "Done, all fine".

| Check (merged requirements FR-017) | Where checked | Result |
|---|---|---|
| Window-full notice after the 130 burst | B3 test-Run screen (Bursts section) | shown |
| Question text shows on screen | test-Run screens (Fresh and Bursts sections) | shown: synthetic subjects listed; none copied here |
| Sweep columns join | production screen session after the manual sweep | passed ("Done, all fine"); 488 of 500 rows carry a `settled` lifecycle (V-8 section) |
| No-source token shows | production session, and every test-Run screen ("no source: settled, frozen, cost") | passed |
| No `SYNTHETIC FIXTURE` banner | production session | passed |
| Ages read as ages, not progress | production session and every test-Run screen (ages such as "43s", "12m", "35m") | passed |

Owner findings from the production session: none.

Findings from this task (severity by the agent, with a one-line reason):
- Low: `superclaude observe --once` exits 0 when the question read fails. Attempt 1 printed "exit 0" while its snapshot records questions state FAILED, code `exit:1`. The once path returns 0 unless the snapshot write fails (`src/superclaude/cli/observe/commands.py:270-285`). Reason for low: the failure is stated in the snapshot and the record; only a caller that trusts the exit status is misled.
- Not a defect of the observer: no coordinator held a bound Run, so production question reads cannot be taken today. A production read needs a terminal bound to the Run (`consumer_fenced` otherwise, `unverified-register.md:36`).

## Criterion (a): tokens, elapsed time, cost and subtotals are not shown as progress

Files checked: `src/superclaude/cli/observe/view.py`, `render.py`, `export.py`, `parse.py`, `sweepfile.py`, `src/superclaude/cli/sweep/report.py`, `src/superclaude/cli/sweep/classify.py` (the sweep producer files), and `docs/user-guide/observer.md`. Revision 8ba750f63.

Command 1: `grep -n -i -E 'token|subtotal|total spend|spend' <the seven files>`, 45 hits (view.py 23, render.py 21, export.py 1, parse.py 0, sweepfile.py 0, report.py 0, classify.py 0). Classes:
- `NO_SOURCE_TOKEN`: 2 hits, `view.py:127-128`, the dim note "no source: settled, frozen, cost".
- Unavailable markers: 3 hits, `view.py:1421-1423`, the tokens `SETTLED unavailable`, `POLICY FROZEN unavailable` and `cost unavailable`.
- `CountsToken` render type and its layout code: the other 40 hits (`view.py:207-210`, `:385`, `:414-416`, `:1409-1430` minus the five above, `:1507`, `:1536`; `render.py:53`, `:348-420`, `:1207`, `:1269`, `:1281`; `export.py:80`). These name the counts-strip token type, not a token count.
- argv tokens: 0. Real token, subtotal or spend figures: 0.

Command 2: `grep -n -i -E 'progress|percent|eta|remaining' <the seven files>`, 107 hits (view.py 41, render.py 14, export.py 23, parse.py 5, sweepfile.py 10, report.py 8, classify.py 6). Classes:
- Part of another word: 104 hits (`retain`, `retained`, `RETAIN`, `meta`, `SnapshotMeta`, `getattr`, `detail`, `stage_detail`, `_DETAIL_SOURCE`, `metadata`); none is a progress figure.
- Orca outcome label: 3 hits, `src/superclaude/cli/sweep/classify.py:342`, `:349`, `:354`, the dispatch outcome string `in_progress` used to classify a session, not a progress amount.
- Real progress, percent, ETA or remaining figures: 0.

| Sub-claim | Verdict | Evidence |
|---|---|---|
| Tokens are not shown as progress | holds | Command 1: 0 real token figures; every hit is the `CountsToken` type, `NO_SOURCE_TOKEN` or an unavailable marker. |
| Subtotals and total spend are not shown | holds | Command 1: 0 hits for `subtotal`, `total spend` or `spend` as a figure in all seven files. |
| Cost, settled and policy frozen are shown as unavailable | holds | `view.py:127-129` (`NO_SOURCE_TOKEN`, screen counts strip) and `view.py:1421-1423` (`SETTLED unavailable`, `POLICY FROZEN unavailable`, `cost unavailable`, export counts); the guide sentence "Elapsed time is not progress, and a missing cost is not zero cost" is at `docs/user-guide/observer.md:157` (found with `grep -n 'Elapsed time is not progress' docs/user-guide/observer.md`). |
| Elapsed time is not shown as progress | holds (code and live screen) | Ages are plain age text only: `view.py:282` (`age_text: str = ""  # "5s", "unknown" ...`), `:296`, `:1176`, `:1299`; Command 2 finds no progress, percent or ETA figure. The owner's production screen session (Task 7) confirms the live screen. |

Gaps for criterion (a): none.

## Criterion (b): confirmed source contracts and marked unsupported coverage

Register: `.dev/issues/409/bmad/spec-orca-observer/unverified-register.md`, the "Seen on probe Runs" bullets (`:33-37`, under the section at `:29-31`) and the UNVERIFIED table rows (`:43-67`). Outcomes: "confirmed by code or docs", "pending run" (settled by Tasks 5 and 6), "still unconfirmed and marked on screen", "unconfirmed and not marked" (a gap).

| Register line | Item | Outcome | Evidence |
|---|---|---|---|
| `:33` | Envelope and message row keys; `payload` JSON on the coordinator's own Run | still unconfirmed and marked on screen | The parser reads one question row by Run plus `message.id` (`src/superclaude/cli/observe/parse.py:417-434`), but marks those keys "seen on probe Runs only, UNVERIFIED for other Runs" (`parse.py:410`). Seen on the four new test Runs: envelope keys `acknowledged`, `count`, `messages`, `runId` and row keys `body`, `created_at`, `delivered_at`, `delivery_contract`, `from_handle`, `id`, `payload`, `priority`, `run_id`, `subject`, `thread_id`, `to_handle`, `type`, the register's list. Not seen: the synthetic sends carried no `payload`, so the JSON shape of `payload` on the coordinator's own Run was not seen and this row is only partly settled. "Marked on screen" holds only when the observer's question-link switch is on, and then only for the selected question: the parser gives every question a link state (`no payload`, `payload not readable`, `payload has no dispatchId` or `sender mismatch`; `src/superclaude/cli/observe/parse.py:469-472`, `:581-587`), but the list rows do not print it (`render.py:754-774` shows the age and the question text, or the subject when the payload gave none), and the Decision Desk prints it only for the selected question (`view.py:1258-1296`). The export carries `link=<state>` for every question (`export.py:113-114`). With the switch off the payload is never read (`parse.py:581-587`). |
| `:34` | `--types question` filters on the server; the 100-row cap applies after the filter | still unconfirmed and marked on screen | Shown by this run: one question read returns at most 100 rows, newest first (B3: 100 rows of 130 questions, Bursts section). Not shown: the server-side type filter and its order against the cap. The steady Run's R3 read listed 22 questions after the `reply` (stored as type `status`), but the observer drops any non-question row itself (`src/superclaude/cli/observe/parse.py:557-558`), so that read cannot tell a server filter from none, and every burst Run held questions only. On screen: "at most 100 rows per read, not 100 questions" (`view.py:62-63`). |
| `:35` | `check --all` returns at most 100 rows, no total | confirmed by code or docs | `src/superclaude/cli/observe/questions.py:22` (`WINDOW_ROWS = 100`), `:50` (`window_full`); on screen `view.py:62-63` ("at most 100 rows per read, not 100 questions") and `view.py:66` ("window full: older questions may be missing"). |
| `:36` | `consumer_fenced` and `no_active_terminal` answers | confirmed by code or docs | `src/superclaude/cli/observe/adapter.py:67-68` map both codes; `:475` decodes them whatever the exit status. |
| `:37` | `message.id` unique on the probe Runs | confirmed by this run | Steady Run: 21 sends gave 21 distinct ids; every id seen in a read stayed in every later read (20 steady reads, then R0 to R3 of the fresh check); see the Steady and Fresh sections. |
| `:43` | `inbox` shape and reach | confirmed by code or docs | `inbox` is a forbidden argv prefix: `adapter.py:42`. |
| `:44` | Meaning of `result.count` | confirmed by code or docs | No count is derived from it: the search under this table (Command 3) prints nothing; totals come from `page.total` only (`adapter.py:338`, `parse.py:181-198`). |
| `:45` | Proof (a) withdrawn; one-named-Run rule | confirmed by code or docs | The question read is the fixed template plus `--run <runId>`: `adapter.py:31-32`. |
| `:46` | Q-1, a terminal holding no Run is refused (`consumer_fenced`) | confirmed by code or docs | `adapter.py:67`; the first read of each test Run (Tasks 4 to 6) must not return it. |
| `:47` | Whether `check --all` consumes for a non-owner reader | confirmed by this run | The fresh id stayed listed from R1 through R3 across two direct `check --all` reads, observe reads and two owner screen sessions (Fresh section). Scope: every read came from the Run's own terminal, the only reader Orca allows; a reader bound elsewhere is refused (`consumer_fenced`), so it cannot consume. |
| `:48` | Effect of `run-use` | confirmed by code or docs | `run-use` is a forbidden argv prefix: `adapter.py:43`. |
| `:49` | Whether `ask` writes type `question` | confirmed by code or docs | `ask` is a forbidden argv prefix: `adapter.py:46`; no behaviour depends on it. |
| `:50` | Message rate and `message.id` identity on real traffic | still unconfirmed and marked on screen | On-screen label `view.py:62-63`: "bounded best effort; coverage unknown; at most 100 rows per read, not 100 questions; bursts over 100 rows between reads may be lost"; guide `docs/user-guide/observer.md:77`. Rates are measured in Tasks 4 to 7. |
| `:51` | Meaning of `delivered_at` | confirmed by this run | No observer code reads it (`grep -rn delivered_at src/superclaude/cli/observe` hits only test fixtures under `fixtures/`). It was null on every row of every direct read (6 direct reads: steady R0 to R2 with 65 rows, B1, B2 and B3 with 260 rows; 0 non-null of 325), so it carries no delivery or closure signal on these Runs and the observer is right not to read it. |
| `:52` | What identifies a human question | confirmed by code or docs | Coordinator questions only: `QUESTION_TEMPLATE` with `--types question`, `adapter.py:32`. |
| `:53` | Inbox lease and terminal-attribution fields | confirmed by code or docs | `inbox` and plain `check` are forbidden prefixes: `adapter.py:36`, `:42`. |
| `:54` | Value set of `projection.nextAction.kind` | confirmed by code or docs | Shown verbatim, never classified: `src/superclaude/cli/observe/render.py:579`. |
| `:55` | Whether `stage.activity` or `.detail` carry question text | confirmed by code or docs | Labelled `worker-reported` in the inspector (`view.py:845-848`), sanitized (`sanitize.py:31`), withheld from the snapshot (`parse.py:92`). |
| `:56` | Meaning of `evidence.durable` | confirmed by code or docs | Exported as a raw JSON value: `export.py:46`. |
| `:57` | Whether `page.total` counts historical dispatches | confirmed by code or docs | Labelled `reported T` (`view.py:982`); guide `docs/user-guide/observer.md:154`. |
| `:58` | Whether `worker-list` has an active-state filter | still unconfirmed and marked on screen | Rows not seen again carry the flag `not reobserved`: `view.py:113`, `:854`. |
| `:59` | Clock and format of `liveness.observedAt` | confirmed by code or docs | No per-row STALE; plain age text only: `view.py:282`. |
| `:60` | Per-call timeout value | still unconfirmed and marked on screen | The value is 10 s and the code marks it "UNVERIFIED until the first permitted live read measures it" (`adapter.py:60-62`). The run did not measure it: no read reached the 10 s limit. All 32 agent observe reads (smoke 2, steady 20, fresh 4, bursts 6) returned state OK with no `code` (no timeout). The "2 to 4 s" in the owner's five screen sessions is the age shown after `question read: OK`, not a read duration. A timed-out read is shown as a failed read with code `timeout` (`adapter.py:296-298`, `view.py:500-502`). |
| `:61` | Whether `released` and `retained` mean historical | confirmed by code or docs | Only those two values are historical: `view.py:43`. |
| `:62` | Orca parser support for `--opt=value` | confirmed by code or docs | Templates use separate arguments only: `adapter.py:29-32`. |
| `:63` | Which production-integration reading the issue intends | confirmed by code or docs | The register's rule is the stricter reading until the owner confirms (`unverified-register.md:63`); this record's verdicts use it. |
| `:64` | Stack table facts | confirmed by code or docs | Held in `.dev/issues/409/bmad/spec-orca-observer/stack.md` (file exists). |
| `:65` | AC-1 to AC-10 restated | confirmed by code or docs | Clause coverage in `.dev/issues/409/bmad/spec-orca-observer/acceptance-tests.md` (file exists). |
| `:66` | Snapshot key names | confirmed by code or docs | `export.py:167-213` writes the snapshot keys. |
| `:67` | Orca reply sender rule (future stage) | confirmed by code or docs | Deferred to `write-back-future-stage.md` (file exists); `reply` is a forbidden argv prefix for the observer: `adapter.py:47`. |

Read-path facts: fixed command templates at `src/superclaude/cli/observe/adapter.py:29-32` (`WORKER_LIST_TEMPLATE`, `DISCOVERY_TEMPLATE`, `QUESTION_TEMPLATE`), and the refusal list `FORBIDDEN_PREFIXES` at `adapter.py:34-50` (`check`, `--ack`, `--wait`, `--retry-request`, `--peek`, `dispatch`, `inbox`, `run-use`, `run-create`, `send`, `ask`, `reply`, `reset`).

Command 3 (the `:44` row search, written outside the table so its alternation is literal):

```
grep -rn -E 'result\.count|\["count"\]|get\("count"\)' src/superclaude/cli/observe
```

It prints nothing (0 lines).

Gaps for criterion (b): none from the static walk ("unconfirmed and not marked": 0 rows). Six rows were "pending run" after the static walk (`:33`, `:34`, `:37`, `:47`, `:51`, `:60`); Task 5 settled `:37` and `:47`, and Task 6 settled `:51` ("confirmed by this run"), `:33` ("still unconfirmed and marked on screen": the run saw the envelope and row keys but the synthetic sends carried no `payload`, so its JSON shape was not seen), `:34` ("still unconfirmed and marked on screen": the run confirmed the 100-row cap but could not show the server-side type filter) and `:60` ("still unconfirmed and marked on screen": no read reached the 10 s limit, so the value and its enforcement were not measured).

## V-8 and sweep

Run from the agent's own terminal, never from `t1172-test`.

| Step | Command (stdout to `/dev/null`) | Result |
|---|---|---|
| V-8 read before | `$SC observe --once --snapshot $T/v8-before.json --sweep-dir $CK/.dev/sweeps` | exit 0, 21:11:44Z; 500 worker rows of 777 reported (collection PARTIAL, `page.hasMore` true); 26 Runs; `sweepState` none |
| Scheduled sweep usable? | `crontab -l` | No: no `sweep run` job on this host (Preflight), so the manual sweep was used |
| Manual sweep | `timeout 600 $SC sweep run --root $CK --run <id>` × 26 (one per Run of the before set), default 6 h window | exit 0, 21:11:57Z to 21:13:07Z; `$T/sweep-stderr.txt` empty (`grep -c question` printed 0 before it was looked at) |
| V-8 read after | `$SC observe --once --snapshot $T/v8-after.json --sweep-dir $CK/.dev/sweeps` | exit 0, 21:13:16Z; 500 rows, 26 Runs, `sweepState` ok |

V-8 counts (over the Runs in both sets):

| Count | Value |
|---|---|
| Runs in the sweep's `scope.runs` | 26 |
| Runs in the observer's set | 26 |
| Runs in both | 26 |
| Dispatch ids matched (observer `dispatchId` = sweep `orca:<id>`) | 488 |
| Observer only | 12 (their `sweepLifecycle` reads `unknown`) |
| Sweep only | 72 (the sweep read more dispatches than the observer's 500-row partial read) |
| Conflicting (duplicate sweep rows that disagree) | 0 |
| Ids not of the form `ctx_` plus 12 hex digits | 0 (observer), 0 (sweep) |
| Observer rows with `sweepLifecycle` | 500 of 500 (488 `settled`, 12 `unknown`) |
| `bound_reached` | 0 |

V-8 result: the observer's dispatch id has the same text form as the sweep's `orca:<dispatch>` id; 488 shared ids joined.

Sweep result from `$CK/.dev/sweeps/latest.json`. Key list confirmed first with `jq 'keys'`: `ask_coverage`, `asks`, `collected`, `observed_at`, `orca_available`, `report_path`, `rows`, `safety_net`, `schema_version`, `scope`, `sources`, `summary`, `waiting`, `window`, `worktrees`. `asks` was never projected. Three fields, kept apart:

- Session class (947 rows): could not determine 945, finished 1, waiting on a person 1. By rule: `fallback` 945, `finished` 1, `terminal_ask` 1 (no forced rule). The 945 split by source:
  - 559 Orca rows: all 559 carry `NOTE_NO_CONTRACT` ("no contract read for this row; finished needs a parsed contract", `src/superclaude/cli/sweep/classify.py:89`); 364 also "Orca: exited; fenced evidence not readable", 232 "unscanned: contract not readable".
  - 386 transcript rows: "origin unknown: Run not confirmed" 386, "could not join Orca workers to transcripts (tab map empty or stale)" 383, "Orca pane session, not in scoped Runs" 228, "earlier pane session not joinable (tab map keeps only the latest session)" 155; 0 carry `NOTE_NO_CONTRACT`.
- Worktree `removable` (23 worktrees): no 23. Reasons: uncommitted changes 20, unpushed branch 2, unfinished package 1.
- `safe_to_close` (terminal / worktree): no / could not determine 479; could not determine / could not determine 464; no / no 4.

Issue states read before any link or comment: #954 CLOSED ("Keep each worker's return contract before its worktree is removed"), #706 CLOSED, #766 CLOSED, #939 OPEN.

Outcome row selected (merged requirements FR-015): "Reproduced with another cause". The "could not determine" class reproduces (945 of 947). Its Orca part (559 rows) is #954's cause, no contract read, even though #954 is closed. Its transcript part (386 rows) is another cause: the worker-to-transcript join ("tab map empty or stale"). That second cause is filed as one sweep issue in Task 10, linking #954, #766 and #939. No separate comment is posted on #954, because the selected row is not "no contract read" alone; the #954 counts go into the #706 comment and the sweep issue.

Finding from the sweep run (medium, for Task 10): after the manual sweep, `git status --porcelain .dev/sweeps` showed 4 tracked files deleted (`.dev/sweeps/20261117-054100-sweep.md`, `20261117-065633-sweep.md`, `20261117-172715-sweep.md`, `20261121-122656-sweep.md`). The sweep's history pruning removes every report whose name matches its history pattern and is older than the retention period (`src/superclaude/cli/sweep/commands.py:446-477`, `os.unlink(path)` at `:477`) without checking whether git tracks the file. Reason for medium: a sweep run leaves the checkout with deletions of committed files that a later `git add -A` would commit; nothing outside the repository is lost. The agent restored the 4 files with `git checkout -- .dev/sweeps/` (afterwards `git status --porcelain .dev/sweeps` printed nothing).

#706 comment (V-8, the sweep counts, the selected row and the #954 link): https://github.com/IronbellyOrg/IronClaude/issues/706#issuecomment-7600659289 (posted from `$T/drafts/706.md` after its leak gate passed).

## Decision

Rule (merged requirements FR-011, the iteration-4 decision): B3 lost more than 0, so the decision is **file a fix issue**.

| Input | Value |
|---|---|
| B3 (130 in one burst) | L 30 of 130, the oldest 30 sends; `windowFull` true (Bursts section) |
| B1 (60), B2 (100) | L 0 each: no loss at or below the 100-row window, so no separate high bug |
| Production peak | not measured: no coordinator held a bound Run (Production section) |
| Longest gap between reads | live polling every 15 s with backoff up to 60 s (`src/superclaude/cli/observe/collector.py:41-47`), longer during an Orca outage |
| Read shape | one question read is one call with no paging (`src/superclaude/cli/observe/adapter.py:469-486`); `check --all` returns at most 100 rows, newest first |

Owner confirmation (chat, 2026-12-10, about 21:40Z), quoted: "Yes, file it (Recommended)". The question named the decision "file a fix issue", the measured loss, and the two rules the fix must keep. The recorded decision matches the rule; no mismatch.

After the confirmation:
- `orca orchestration check --help` was re-read (Orca 1.4.245-aidev02.5fa1a6608658). It shows no limit, cursor or paging option.
- A duplicate search (`gh issue list --repo IronbellyOrg/IronClaude --search "observer burst lost 100 rows in:title,body" --state open`) found no issue for this defect. Its only hit was #1171, the version roadmap.
- Fix issue: https://github.com/IronbellyOrg/IronClaude/issues/1277 ("[BUG] Observer loses the oldest coordinator questions when more than 100 arrive between two reads"). It was filed from `$T/drafts/fix.md` after the leak gate passed, using the owner's lite backlog template. Its body states:
  - the measured L of 30 of 130;
  - that the production peak was not measured;
  - the 60 s backoff gap;
  - the one-call read with no paging;
  - the rule "stores no question text (ids and counts only, the #781 rule)";
  - the rule "keeps the dashboard read-only".
- #726 comment: https://github.com/IronbellyOrg/IronClaude/issues/726#issuecomment-7601480909
- #727 comment: https://github.com/IronbellyOrg/IronClaude/issues/727#issuecomment-7601481289

Each comment gives the decision, the burst counts, the link to #1277 and the no-question-text rule. Each was posted from its draft after the leak gate passed.

## Findings

Collected from Tasks 2, 4, 5, 6, 7, 8 and 9. Severity rule (merged requirements FR-017): high is a production safety violation or a disclosure; medium is lost questions or a misleading reading that affects supervision; low is anything else. No pre-write check stopped the session.

| # | Source | Finding | Severity and reason | Issue |
|---|---|---|---|---|
| 1 | Task 6 (B3), decided in Task 9 | Questions beyond the 100-row read are lost when more than 100 arrive in one Run between two reads (B3: 30 of 130, the oldest) | medium: lost questions; the screen warns of it | https://github.com/IronbellyOrg/IronClaude/issues/1277 (the fix issue of the decision) |
| 2 | Task 8 | `superclaude sweep run` deleted 4 git-tracked reports under `.dev/sweeps/` while trimming its history (`src/superclaude/cli/sweep/commands.py:436-484`) | medium: a read-only tool left deletions of committed files in the checkout | https://github.com/IronbellyOrg/IronClaude/issues/1278 (duplicate search `"sweep deletes tracked reports history"` found none) |
| 3 | Task 8 (outcome row "Reproduced with another cause") | 386 transcript sessions "could not determine" because the worker-to-transcript join fails (tab map empty or stale; Run not confirmed) | medium: a misleading session class affects supervision | https://github.com/IronbellyOrg/IronClaude/issues/1279, linking #954, #766 and #939 (duplicate search `"sweep tab map transcripts could not join"` found none) |
| 4 | Task 6 screens | Rows created in the same second are listed out of send order | low: ordering within one second is not a stated requirement | record only |
| 5 | Task 6 screens (B2, B3) | On a full window the 30 newest rows sit below the fold ("questions shown 70 of 100 (oldest first; 30 newer not shown; e exports all)") | low: the line states the count and the export key, and the list scrolls | record only |
| 6 | Task 7 | `superclaude observe --once` exits 0 when its question read fails (`src/superclaude/cli/observe/commands.py:270-285`) | low: the failure is in the snapshot and the record; only a caller that trusts the exit status is misled | record only |

Task 2 found no code gap and no document gap for either criterion, so no gap issue was filed. Each new issue was posted from its draft in `$T/drafts/` with `--body-file` after the leak gate passed, using the owner's lite backlog template.

## Action ledger

Built from `$T/actions.log` (Orca reads, evidence-file writes, GitHub writes) and `$T/write.log` (Orca writes only) in Task 11.

| Class | Count | Detail |
|---|---|---|
| Orca reads | 44 | 34 `observe --once` reads by the agent: 32 on the test Runs, 2 V-8 reads without `--questions`; 6 direct `check --all --types question` reads on test Runs; 1 `orca status`; 1 `sweep run` over 26 Runs; 1 `check --help`; 1 owner production read attempt that failed (moved into `$T`). Not counted here: the owner's 6 interactive screen sessions (5 on test Runs, 1 production session) |
| Orca writes | 388 | `write.log`: 4 `run-create`, 312 `send`, 1 `reply`, all against the 4 Run ids of the go (`run_180e5a6a1cf7`, `run_038ae2ab2967`, `run_21d2ec0d1e99`, `run_13f200484484`). Terminal control: 1 `terminal create` (`t1172-test`), 69 `terminal send` into that terminal (each one wrapped command), 1 `terminal close`. No write to any production Run |
| Evidence-file writes | 20 | Edits of this record by section (this count's own correction included) and the one extract file, all under this package's `artifacts/evidence/`. Also 1 repository restore, `git checkout -- .dev/sweeps/`, which put back the 4 tracked reports the sweep had deleted (Findings row 2) |
| GitHub writes | 7 | 3 comments: #706, #726, #727. 3 issues created: #1277, #1278, #1279. 1 issue body edit (#1279, the affected-requirement line). Each was posted with `--body-file` from a draft in `$T/drafts/` after its leak gate passed (7 gate passes logged). The #1172 summary comment follows after the push. GitHub reads, not writes: 5 (issue views and duplicate searches) |

## Procedure

Parameters: `CK` = the checkout; `SC` = `uv run --project $CK superclaude`, used for `observe` and `sweep` only; `T` = a private `mktemp -d` folder (mode 700). Test Runs: one steady Run and one Run per burst. Read gap 15 s in the steady phase. Steady sends 20 (one every 30 s). Bursts B1 = 60, B2 = 100, B3 = 130. Message total 312, ceiling 350. Marker `<canary prefix>`-`<phase>`-`<n>` as subject and body. In the commands below, a send's subject and body are written `<marker>`.

| Step | Actor | Command | Pass condition |
|---|---|---|---|
| Step 1 | agent | Preflight: `git -C $CK rev-parse HEAD`, `orca status --json`, `crontab -l`, `uv run --project $CK python -c 'import superclaude; print(superclaude.__file__)'`, the PATH tool `rev`, `git log <rev>..HEAD -- src/superclaude/cli/observe src/superclaude/cli/sweep` | Orca reachable; import path inside `$CK` |
| Step 2 | agent | Static verdicts: the two `grep -n -i -E` searches of criterion (a) over the seven files; the register walk of `unverified-register.md:33-37` and `:43-67` | every hit classed; every register row has one outcome |
| Step 3 | owner | The go in chat: Run count, burst sizes, message total, `reply` yes or no | quoted answer recorded before any Orca write |
| Step 4 | agent | `orca terminal create --worktree path:$CK --title t1172-test --json` | new handle differs from the agent's own |
| Step 5 | agent, in the test terminal | `orca orchestration run-create --objective 't1172 steady' --json`; `$SC observe --once --questions --run <id> --snapshot $T/p0-r0.json` (stdout to `/dev/null`); one `orca orchestration send --to run:<id> --type question --subject <marker> --body <marker> --json`; read again | first read OK and empty, not `consumer_fenced`; `send --json` returns `.result.message.id` |
| Step 6 | agent, in the test terminal | 20 sends one every 30 s, a read 15 s after each | lost 0, every read OK |
| Step 7 | agent, then owner | Fresh check: R0; one send; R1 plus `check --all --types question --run <id> --json`; owner screen look; R2; owner screen look; one `reply`; R3 | fresh id still listed at R2 |
| Step 8 | agent, then owner | Per burst: `run-create`; an empty read; one wrapped loop of N sends; one read; one direct `check --all` read; the owner looks at the screen and closes it before the next burst | counts recorded; total sends at most the go |
| Step 9 | owner | Production question reads at least 60 min apart, from a terminal bound to a busy coordinator Run (`orca orchestration run-current` must print a `run_` id), and one session of at least 15 min of `superclaude observe --sweep-dir $CK/.dev/sweeps` | two OK reads; the five FR-017 checks |
| Step 10 | agent | `$SC observe --once --snapshot $T/v8-before.json --sweep-dir $CK/.dev/sweeps`; `timeout 600 $SC sweep run --root $CK --run <id>`... (stdout to `/dev/null`); the same read again | at least one shared dispatch id joined; then check `git status --porcelain .dev/sweeps` (Findings row 2) |
| Step 11 | agent, then owner | Decision by the rule; owner confirmation; fix issue; #726 and #727 comments | confirmation recorded before filing |
| Step 12 | agent | File each high or medium finding after a duplicate search | each has an issue link |
| Step 13 | agent | Extract from the test-Run snapshots; final leak gate (`grep -rl <canary prefix> <evidence folder> $T/drafts/` prints nothing; extract key check) | gate passes |

## Done

Done status: **blocked**. The production question reads (merged requirements FR-004, Task 7) were not possible: no coordinator held a bound Run on 2026-12-10, and the plan sets "blocked" for that answer. Every other step completed, with defects filed.

Tasks recorded "not done", with reason:
- Task 7, the two production question reads only. Reason: no coordinator held a bound Run (Production section). Task 7's screen session was done.

Met acceptance lines (issue #1172) and where the record shows them:
- REQ-1172001, a dated record with counts sent, read and lost and a fresh question shown before and after a read: met from the test Runs. See the Steady section (20 sent, 20 read, 0 lost), the Bursts section, and the Fresh section (fresh id absent at R0, listed at R1, R2 and R3). The production counts are "unknown" (Production section).
- REQ-1172002, the burst-loss decision recorded: met. See the Decision section ("file a fix issue", owner confirmation, #1277).
- REQ-1172003, a written verdict for each criterion naming the files checked, with any gap fixed or filed: met. See the Criterion (a) and Criterion (b) sections; no gap was found.
- REQ-1172004, each high or medium bug filed and linked: met. See the Findings section (#1277, #1278, #1279).

#1171 tick list (its "Acceptance criteria carried over from #409"):
- "Tokens are not progress; elapsed time is not completion percentage; missing cost is not zero; a partial subtotal is not total spend; policy-frozen work remains for explicit human handling": can be ticked for v0.3, see Criterion (a).
- "Integration uses confirmed source contracts and identifies unsupported or incomplete coverage": can be ticked for v0.3, see Criterion (b).
- "The observer shows the same facts as the Orchestrator-mode sweep": the V-8 part passed (488 dispatch ids joined, V-8 and sweep section). The row stays with v0.2 (#706).
- The v0.3 deliverable, "a recorded real-traffic run with counts of questions sent, read and lost; a fresh unanswered question shown before and after a read; a written check of each never-assessed criterion": met, except the production question reads above.

Steps a #727 release 1.105 test could replace (using a fake Orca CLI), each with its step number in the Procedure:
- the counting in Steps 5, 6 and 8: sent, read and lost by id against a scripted `check --all`;
- the fresh-id survival across reads in Step 7;
- the window-full flag at 60, 100 and 130 rows in Step 8;
- the V-8 id join in Step 10;
- the leak gate in Step 13.

The owner's screen looks (Steps 7, 8 and 9) and the production reads (Step 9) need a person.

Nothing from #727 was built.

Final leak gate (run 2026-12-10 after the record and the extract were finished; the marker is written here as `<canary prefix>`):
- `grep -rl <canary prefix> <this package>/artifacts/evidence $T/drafts/` printed nothing (exit 1: no file holds the marker).
- `jq '[.. | objects | keys[]] | unique' questions-extract-20261210.json` printed `ageSeconds`, `closureEvidence`, `createdAt`, `evicted`, `id`, `inWindow`, `items`, `observedOpen`, `phase`, `questions`, `retained`, `runId`, `sent`, `state`, `status`, `unresolved`, `windowFull`. All are on the whitelist; no production id is present.

The extract `questions-extract-20261210.json` holds one entry per test phase: smoke, steady, fresh, B1, B2, B3. Each entry gives the Run id, the phase, the status, the accepted sent ids, the unresolved count, and the `questions` group of the phase's last read.

The test terminal `t1172-test` was closed with `orca terminal close` at the end of Task 11. The private folder `$T` stays until the #1172 summary comment is posted after the push. It is removed right after, and that comment states the removal.
