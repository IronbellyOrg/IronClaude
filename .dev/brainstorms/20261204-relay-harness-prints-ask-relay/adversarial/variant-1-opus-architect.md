# Spec variant 1 (architect lens): issue 1142, the relay suite proves delivery, not wording

Lens: keep the product untouched where the test can change instead, put each new rule in one
named place, and leave seams the next change can extend without re-plumbing. All line numbers
were read in this worktree on 2026-12-04.

## 1. Decisions on the open questions

### D1. Relay print: option A (suite-side witness), with the harness printing the line

Decision: the paid suite counts a relay as delivered when the relay message itself (first line
`[ASK-RELAY] <ask id>`) appears in a coordinator tool result, and the harness then prints that
line and body into the case evidence. No product code changes. Option B is rejected.

Reasons:
- The message already reaches the coordinator and is already measured: `timing.mailbox_arrival`
  (`tests/paid/timing.py:185-202`), and C5's busy verdict already trusts that arrival
  (`timing.py:306-350`). A is a re-wiring of existing evidence, not new machinery.
- B changes stdout of `superclaude asks relay --send`, which today prints exactly one JSON
  document (`src/superclaude/cli/asks/commands.py:61`). C0 greps that summary
  (`tests/paid/test_terminal_asks_real.py:178-186`) and the automation agent reports it
  (`tests/paid/harness.py:452-453`). Mixing a body into it breaks a machine-readable output.
- B is not person-visible either: in the real automation the job's agent "report[s] its output,
  nothing else" (`harness.py:453`) to no person. B would prove the script ran, which the ledger
  row (`delivery == "delivered"` plus `receipt`, asserted at `test_terminal_asks_real.py:206`)
  already proves.
- B forces WC-20/S14 text and `tests/asks/test_asks.py` changes for a test-only need; A changes
  no contract.

Rejected hybrid: the harness reading the Run inbox itself. The inbox is one FIFO batch shared by
every waiter and replayed until `--ack` (`src/superclaude/core/WORKER-CONTRACT.md:126`), and Orca
fences terminals to act only as themselves (`harness.py:293-294`); a second reader would race
the coordinator.

### D2. What the paid suite proves, and the wording

Decision: the suite proves the system leg of S14: an ask in a worker terminal is detected,
recorded once, sent once by `superclaude asks relay --send` (stand-in ticker, or the real
automation in C5), and read by the Run's coordinator within the 10 minute limit, including when
the coordinator was busy at send time (C5). It does not prove that a person saw it.

- The S14 relay is "a message to the person"; "a message that only reached a mailbox ... is not
  a relay" (`WORKER-CONTRACT.md:141`). Showing it to the person is the coordinator's job at L5
  (`WORKER-CONTRACT.md:131`). The suite tests the code; the model coordinator is scaffolding.
- No contract carve-out. The contract stays the definition of a relay; the suite's docstrings
  state that they cover the leg up to the coordinator's mailbox and name lines 131 and 141 as the
  untested leg. Changing the contract to fit a test would weaken the product rule.
- C5 still proves something real: the production automation sent while the coordinator sat in a
  long Bash step, and the coordinator read the message only after that step returned
  (`busy_verdict`, `timing.py:306-350`). That is the busy-coordinator delivery claim, unchanged.

### D3. Title source and reserved prefix for the sweep skip

Decision: source is the `title` field of the `worker-show` reply the sweep already fetches
(`src/superclaude/cli/sweep/probes.py:74`, fixture `tests/sweep/fixtures/captured-worker-show-1.json:169`).
Reserved prefix `paid-test:`; the harness sets `paid-test:<run id>:<name>`. The skip applies only
to an ask on an Orca Dispatch row (`row_id` starting `orca:`) whose title carries the prefix AND
whose Run id equals the Run id inside the title.

Reasons:
- No new probe: `ALLOWED_ORCA` (`probes.py:57-82`) is unchanged, so the allow-list and
  read-only tests stay as they are. `worktree ps` fixtures carry no title, and the tab map holds
  only session id, folder and handle (`probes.py:1012-1015`, `models.py:232-236`).
- Harness sessions other than Dispatch workers are already invisible to a person's sweep: they run
  with `HOME` set to the suite's isolated folder (`harness.py:164`, `:249-250`), and the sweep
  reads transcripts only under the real `Path.home()/.claude/projects` (`probes.py:2066-2069`).
  So only Orca rows of the throwaway Run can leak, and those are exactly the rows that have a
  `worker-show` title.
- Run-scoped token: the suite's own relay runs the same sweep (`harness.py:407-411`, `--run`).
  A plain prefix skip would hide the suite's own C4 ask from itself. Embedding the Run id lets the
  relay keep test asks whose Run is its own destination (`relay.single_run`, `relay.py:118-122`)
  without any test-only switch in product code.
- A person-started session is never a Dispatch row, so a person typing `paid-test:` into a title
  cannot hide a real ask (constraint in the seed brief).
- Synthetic traffic stays visible (research finding 3): skipped asks move to a separate JSON key
  and a one-line count in the report; they are not deleted.

### D4. Skills that wait on a person without the marker

Decision: a guard test finds them, then each flagged file is fixed or exempted with a reason.
The test is the list, so the list cannot go stale.

- Scan: every `*.md` under `src/superclaude/skills/` and `src/superclaude/commands/` for
  turn-ending wait phrases (regex set in R11). Each hit file must contain `DECISION NEEDED:` or
  `AskUserQuestion`, or appear in an `EXEMPT` mapping in the test with a one-line reason.
- Seed list from a scan run for this spec (wait/await/stop-and-ask phrasing), to be triaged:
  `commands/coordinator.md:43`, `skills/sc-coordinator-protocol/SKILL.md:31,104`,
  `skills/sc-brainstorm-protocol/SKILL.md:135`, `skills/sc-cli-eval-protocol/SKILL.md:39`,
  `skills/sc-git-protocol/refs/submodule.md:48`, `skills/sc-implement-protocol/refs/commit-step.md:98`,
  `skills/sc-troubleshoot-protocol/refs/report-template.md:171`; likely exempt (text for an issue
  body or a person-facing README, not a turn end): the four `sc-issue-protocol/templates/issue-*.md`
  and `skills/ccsession-tag/README.md:1019`.
- Fix text is one pinned sentence form already used by the launch prompt
  (`sc-issue-protocol/templates/launch-prompt.md:24,35`): end the turn with one line that starts
  exactly `DECISION NEEDED:` followed by the question.

### D5. Pull requests: three, in order

U1 (suite witness) then U2 (marker coverage) and U3 (title skip). They touch disjoint areas
except `tests/paid/harness.py` (U1 and U3), so U3 lands after U1. U2 is independent and can land
in any order. Three small reviews beat one mixed review across test harness, skill text and sweep
code, and U1 alone unblocks the paid suite.

## 2. Requirements

### U1: the suite counts delivery by the relay message (tests/paid only)

- **R1. One parser for relay messages.** Add `timing.relay_messages(path)` returning
  `(time, ask_id, message_id or None, body)` for each coordinator `tool_result` block that holds
  the subject `Ask relay` and a line starting `[ASK-RELAY] <ask id>` (match both raw and
  JSON-escaped text, since the check output is JSON). `mailbox_arrival` becomes a thin call on
  it. Files: `tests/paid/timing.py`.
  AC: free tests feed string content, list content, an escaped body and a replayed batch (same
  message twice) and get one message per message id; a tool result naming the ask id without the
  `[ASK-RELAY]` line yields nothing.
- **R2. Pass rule.** `Suite.wait_relay` waits on the first relay message for the ask id (same limit
  plus grace, `harness.py:526-533`). `delivered_within_limit` (`test_terminal_asks_real.py:108-137`)
  passes when the first message time minus the ask time is at most `DELIVERY_LIMIT_S` and the
  ledger row is `delivered` with a receipt. On failure the message reads
  `no relay message for <id> reached the coordinator's mailbox within the limit and grace` and
  still carries the coordinator text tail. Files: `harness.py`, `test_terminal_asks_real.py`.
  AC: a stub transcript with a message at 300 s passes with no assistant `[ASK-RELAY]` line; one
  with no message fails with that text and the tail.
- **R3. One relay per ask.** Every `relay_count(...) == 1` check (C1 via R2, C4 at
  `test_terminal_asks_real.py:360-362`, C5 at `:436-438`) counts distinct message ids for the ask.
  If the check output carries no message id (see UNVERIFIED U-1), the count falls back to the
  ledger: one successful send for the ask id. Files: `timing.py`, `test_terminal_asks_real.py`.
  AC: free test with two distinct ids fails; the same id replayed twice passes.
- **R4. The harness prints the line.** On the first message for an ask, the harness writes the
  body (first line `[ASK-RELAY] <id>`) to `notes["relay_message"]` and prints it to stdout.
  Files: `harness.py` or `test_terminal_asks_real.py` (inside `delivered_within_limit`).
  AC: the case evidence JSON holds a string that starts `[ASK-RELAY] <id>`.
- **R5. C2 and C3 read the message, not the reply.** C2's option order (`:253-255`) and C3's
  suggestion check (`:285`) read relay message bodies; `relay_text` and `suggestion_relayed`
  (`timing.py:72-78`, `:132-140`) move to R1 data. AC: free tests on fixture transcripts.
- **R6. C4's push is measured structurally.** The push check (`:344-349`) uses the first
  coordinator tool result holding the worker's `question` text, not a `[PUSH-SEEN]` line
  (`timing.push_seen`, `timing.py:148-156`). AC: free test; the 360 s bound is unchanged.
- **R7. Brief without a print rule.** `COORDINATOR_BRIEF` (`harness.py:73-87`) keeps the loop,
  the 600000 ms Bash timeout and `--ack` with the delivery id, and drops the copy-first-line and
  `[PUSH-SEEN]` rules. The comment at `harness.py:70-72` ("The harness itself never prints the
  line") is replaced by one naming issue 1142. AC: the replaced pin test (R9) holds.
- **R8. The claim is worded.** The module docstring (`test_terminal_asks_real.py:1-12`), the
  `delivered_within_limit` docstring and the C5 docstring state the D2 claim and name
  `WORKER-CONTRACT.md:131` and `:141` as the untested leg. AC: a free test asserts the module
  docstring contains "coordinator's mailbox" and "not that a person saw it".
- **R9. Pins follow.** In `tests/paid/test_harness.py`, replace
  `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` (`:622-642`) with a pin of
  the R7 parts, and `test_a_mailbox_arrival_without_a_printed_line_still_fails_and_shows_the_tail`
  (`:675-710`) with the R2 pass and fail pair; update the docstring at `:583-584`.
  AC: `uv run pytest tests/paid/test_harness.py -v` passes with no paid switch.
- **R10. Evidence for U3.** In C4, after the worker starts, the harness saves the
  `orchestration worker-list --run <id> --json` reply and the `worker-show --dispatch <id> --json`
  reply of the C4 worker to the evidence folder. AC: the files exist after the rerun.

### U2: turn-ending waits print the marker (skill and command text)

- **R11. Guard test.** New `tests/skills/test_turn_end_marker.py`: scan as in D4 with the phrase
  set `wait(ing)? for (the )?(user|owner|person|approval|confirmation|go)`,
  `await(ing)? (user|approval|confirmation)`, `stop and (wait|ask)`, `reply \*\*yes\*\*`,
  case-insensitive; fail on any hit file not satisfied and not in `EXEMPT`.
  AC: removing the marker sentence from one fixed file makes the test fail.
- **R12. Fix the flagged files** in `src/superclaude/` only, using the pinned sentence (D4);
  run `make sync-dev` and `make verify-sync`; stage no `.claude/` path. AC: R11 passes;
  `tests/skills/test_worker_contract.py` and `tests/skills/test_launch_prompt_handoff.py` pass.

### U3: paid-test Dispatch rows are kept out of the person-facing ask list

- **R13. Title on the Orca row.** `OrcaObservation` gains `title: str | None`, parsed from the
  existing `worker-show` reply. Files: `src/superclaude/cli/sweep/models.py`, `probes.py`.
  AC: parsing `captured-worker-show-1.json` yields its title; `tests/sweep/test_probes_allowlist.py`
  and `tests/sweep/test_readonly.py` pass unchanged.
- **R14. One reserved prefix constant.** `PAID_TEST_TITLE = re.compile(r"^paid-test:(run_[0-9a-f]{12}):")`
  lives in `src/superclaude/cli/sweep/asks.py` next to `MARKER` (`asks.py:31`); the harness
  imports it to build titles in `_terminal` (`harness.py:314-321`), passing the Run id when known
  (`paid-test:pending:<name>` before `run-create`, which never matches the Run group).
  AC: free test that a harness-built title matches and `paid-test:` typed alone does not.
- **R15. Sweep split.** An ask whose row is an Orca Dispatch row, whose title matches R14 and
  whose Run id equals the title's Run id goes to a new JSON key `test_asks` (same row shape plus
  `title`) instead of `asks` (`src/superclaude/cli/sweep/report.py:970-998`), raises no
  `terminal_ask` row, and the report prints one line `Asks from paid-test sessions not listed: N`.
  AC: free tests: matching row moves; same title on a transcript-only row stays in `asks`;
  mismatched Run id stays in `asks`.
- **R16. Relay keeps its own test asks.** `own_project_asks` (`relay.py:87-115`) also keeps
  `test_asks` rows whose title Run id equals `single_run(payload)`. Files: `relay.py`,
  `tests/asks/test_asks.py`. AC: a relay for Run X relays a test ask titled for X and drops one
  titled for Run Y.
- **R17. Contract sentence.** S14 says it applies to every open worker terminal
  (`WORKER-CONTRACT.md:139`); add one sentence: an Orca Dispatch row whose terminal title starts
  `paid-test:<its own Run id>:` is test traffic, listed separately and relayed only to that Run.
  Pin it in `tests/skills/test_worker_contract.py`. AC: the pin passes and fails when removed.

## 3. Work split, free tests and paid reruns

| Unit | Order | Files | Free tests (no paid switch) | Paid rerun |
|---|---|---|---|---|
| U1 | first | `tests/paid/timing.py`, `harness.py`, `test_terminal_asks_real.py`, `test_harness.py` | `uv run pytest tests/paid/test_harness.py -v`; `--collect-only` on the paid file lists seven cases | C0 to C6 in one run (the suite is module-scoped; expected spend about 10 USD per `EXPECTED_USD`, `harness.py:60-68`) |
| U2 | any | flagged `src/superclaude/skills/**`, `commands/**`, new `tests/skills/test_turn_end_marker.py` | `uv run pytest tests/skills -v`; `make verify-sync` | none (no case exercises skill text) |
| U3 | after U1 | `sweep/models.py`, `probes.py`, `asks.py`, `report.py`, `asks/relay.py`, `WORKER-CONTRACT.md`, `tests/paid/harness.py`, tests under `tests/sweep/`, `tests/asks/`, `tests/skills/` | `uv run pytest tests/sweep tests/asks tests/skills -v` | C0 (pilot gate), C1 (non-Dispatch ask still relayed) and C4 (the Dispatch row with a title is still relayed to its own Run) |

Before U3 starts, read the C4 `worker-show` evidence saved by R10 in the U1 rerun: if the title
does not start with the text given to `terminal create --title`, stop U3 and report (U-2).

## 4. Risks

- The witness still needs the model coordinator to call `check`: a coordinator that never polls
  fails the case. That is a structured action, not wording, and is the right failure.
- Replayed batches: without per-message ids, R3 falls back to the ledger, which proves one send,
  not one arrival. Stated in the evidence when it happens.
- Escaped JSON in tool results: R1 must match the escaped first line; a wrong regex reads as "no
  delivery" (fails loud, never a false pass).
- U3 adds a JSON key; `superclaude observe` and the dashboard read the sweep JSON (PR 1151,
  PR 1178). An added key is backward compatible; U3 starts from today's `origin/integration`.
- U2's phrase regex will miss waits worded otherwise; the EXEMPT list can also grow into a
  dumping ground. Each exemption needs a reason; reviewers check them.
- The rerun costs real money and C5 depends on the five-minute tick (`timing.wait_after_tick_s`).

## 5. Out of scope

- Option B, any change to `superclaude asks relay` output, and any WC-20 or S14 text change in U1.
- Testing the coordinator-to-person leg (L5); a person-visible proof is a separate issue.
- A new sweep probe or allow-list entry; matching titles of non-Dispatch terminals.
- The false Dispatch ask from the coordinator's own `worker-start` command (noted at
  `test_terminal_asks_real.py:312-315`).
- The brainstorm token multiplier contradiction noted in the seed brief.

## 6. Unverified claims

- **U-1 UNVERIFIED:** that `orca orchestration check --json` lists a message id per message in the
  tool result, and in what escaping the body appears. R1 and R3 handle both cases; the U1 rerun
  settles it.
- **U-2 UNVERIFIED:** that the text given to `terminal create --title` survives as the
  `worker-show` `title`. Fixtures show `<name> · Claude Code` (`captured-worker-show-1.json:169`),
  which suggests the terminal name is kept as a prefix, but no capture ties it to `--title`.
- **U-3 UNVERIFIED:** where the fake paid-test asks named in the issue comment were seen. This
  spec reasons that only Orca rows of the throwaway Run can reach a real-HOME sweep; if the C5
  automation's real-HOME sessions (`harness.py:468-488`) were the source, U3 does not cover them.
- **U-4 UNVERIFIED:** the full list of skills that end a turn on a person; R11 produces it.
- **U-5 UNVERIFIED:** whether C4's last failure also involved the `[PUSH-SEEN]` line; R6 removes
  that dependence either way.
