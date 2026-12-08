# Variant 2 (refactorer): the paid relay suite proves inbox delivery, not model wording (issue 1142)

Lens: the smallest change that fully meets the issue, and deletion of what that change makes dead. Every line number below was read in this worktree on 2026-12-04.

## 1. Decisions on the open questions

### D1. Relay print: option A, worded as "the harness prints the line"

The harness, not the relay script, produces the `[ASK-RELAY] <ask id>` line. It finds the relay message in the coordinator's inbox read (the coordinator's `check --wait` tool result), records the line `[ASK-RELAY] <ask id>` in the case evidence and prints it to the pytest output. The case passes on that arrival. No product code changes.

Reasons:
- The arrival is already measured and already trusted: `tests/paid/timing.py:185-202` (`mailbox_arrival`) feeds C5's busy verdict (`timing.py:306-365`).
- Option B breaks a clean output: `superclaude asks relay --send` prints only the JSON summary (`src/superclaude/cli/asks/commands.py:61`). C0 reads that summary (`tests/paid/test_terminal_asks_real.py:178-186`), and any reader that parses it would break on extra lines.
- Option B makes nothing visible to a person. The automation's agent is told to "report its output, nothing else" (`tests/paid/harness.py:453`), and nobody reads that report.
- Option B would rewrite contract sentences that tests pin word for word: `src/superclaude/core/WORKER-CONTRACT.md:151` and `:131`, pinned in `tests/skills/test_worker_contract.py:310-311`.
- The relay body already starts with the line (`src/superclaude/cli/asks/relay.py:128`). Delivery of that body is the fact under test.

A hybrid is rejected: it adds the cost of option B and buys no extra evidence.

### D2. What the suite proves, and how it says so

Claim, written in the module docstring (`test_terminal_asks_real.py:1-12`): "The suite proves that each worker ask is relayed once, as a message whose first line is `[ASK-RELAY] <ask id>`, to the Run coordinator's inbox within 10 minutes of the ask. It does not prove that a person saw the message. That step is the coordinator's per-type rule (`WORKER-CONTRACT.md:131`), and this suite does not test it."

- No carve-out goes into `WORKER-CONTRACT.md`. The S14 definition (`:141`, "a message that only reached a mailbox ... is not a relay") is still true for production. The test narrows its own claim, so the contract and its pinning tests stay unchanged.
- C5 still proves busy-coordinator delivery by the real automation. `busy_verdict` (`timing.py:306-350`) already rests on the ledger's `delivered_at` and the mailbox arrival, not on a printed line. Only the pass check in `delivered_within_limit` changes.
- "Relayed once" moves from a count of printed lines to the ledger. A message replays until `--ack` (`WORKER-CONTRACT.md:126`), so counting it in the inbox would overcount. The relay never sends a delivered row again (`src/superclaude/cli/asks/store.py:75-82`, `needs_relay`; `:185-199`, `finish_relay`). So "once" means the row is `delivered`, its `receipt` and `delivered_at` do not change across a later pass, and it has no `duplicate_possible` flag.

### D3. The title source and the reserved prefix for the sweep skip

- Prefix: `paid-test:`. `Suite._terminal` (`harness.py:314-321`) passes `--title f"paid-test:{title}"`.
- Source: the `title` field of `worker-show`, which the sweep already calls; it is on the allow list (`src/superclaude/cli/sweep/probes.py:74`). Two sources are rejected. The tab map has no title (`src/superclaude/cli/sweep/models.py:232-236`). A new terminal-list probe would change the allow list (`tests/sweep/test_probes_allowlist.py`).
- The match is `title.startswith("paid-test:")`. A row without a `worker-show`, or without a title, is never skipped, so the fallback is to relay the ask, never to hide it.
- Where the skip goes: the sweep's person-facing ask lines and count. The ask row stays in the JSON `asks` list with `"test_session": true`. The relay (`relay.py:87-115`, `own_project_asks`) is NOT changed. The suite's own relay must still deliver the C4 Dispatch ask, and C4's terminal carries the prefix (`test_terminal_asks_real.py:295`). Two facts point the same way: the harness's other sessions write transcripts under the isolated HOME, which a real sweep never reads (`probes.py:2066-2069` reads only `Path.home()`), and a `--run` sweep lists only that Run's workers (`probes.py:1456`). Both suggest that a real relay cannot reach a paid ask. This rests on reasoning alone: see V1 and the gate in R9.

### D4. Finding and fixing the skills that lack the marker

- How the list is made: one search over `src/superclaude/skills/**/*.md` and `src/superclaude/commands/**/*.md` for prose that ends a turn on a person. The pattern is `(?i)wait (for|on) (the )?(user|approval|confirmation|response|person|owner)|until the (user|owner|person) (approves|confirms|answers)|approve the plan`. Today it matches 11 lines in 7 files across all of `src/superclaude` (core docs included). The skill and command hits are `sc-brainstorm-protocol/SKILL.md:135`, `sc-coordinator-protocol/SKILL.md` (2 hits) and `commands/coordinator.md` (1 hit).
- Each hit is sorted into one of three cases:
  - (a) the pause already uses `AskUserQuestion`, which the sweep detects as a `selection` ask: no change;
  - (b) the text sits inside a subagent prompt or a template that never ends a main-session turn: no change;
  - (c) a main-session turn ends on a person in plain prose: add one instruction, "end the message with one line that starts exactly `DECISION NEEDED:` followed by the question".
- The sorted list and the reason for each hit go into the pull request body. Edits are made in `src/superclaude/`, then `make sync-dev` and `make verify-sync` run. `.claude/` is never staged.
- Guard: a free test that pins each case-(c) file and its marker sentence, in the style of `tests/skills/test_worker_contract.py:302-316`.

### D5. Three pull requests

U1 (the paid suite), U2 (the marker skills) and U3 (the sweep title skip) share no file except `harness.py:314-321`, and that line ships in U1 (see section 3). Each can be reverted alone. U1 is the issue's title and the only unit that needs a paid rerun.

## 2. Requirements

**R1. The harness prints the relay line from the inbox.** `tests/paid/timing.py`: `mailbox_arrival` (`:185-202`) changes its needle from "ask id anywhere plus `Ask relay`" to the exact line `f"{RELAY_PREFIX} {ask_id}"` followed by a character that cannot be part of an id, plus `Ask relay`. `delivered_within_limit` (`test_terminal_asks_real.py:108-137`) prints that line and records it as `notes["relay_line"]`.
AC: a free test shows arrival for a JSON-escaped tool result (`...\"body\": \"[ASK-RELAY] ask1:s:rec:u#0\\nA or B?\"...`); None when the subject is missing; None for `ask1:s:rec:u#0` when only `ask1:s:rec:u#01` is present.

**R2. The pass rule is inbox arrival.** `Suite.wait_relay` (`harness.py:526-533`) polls `timing.mailbox_arrival` and no longer polls `relay_count`. `delivered_within_limit` asserts the following:
- arrival within `DELIVERY_LIMIT_S` of the ask;
- the ledger row is `delivered` and has a `receipt`;
- the row has no `duplicate_possible` flag.

On failure, the message names the ask id, the mailbox seconds (or "none") and the ledger row.
AC: a free test with a stub suite (it replaces `test_harness.py:675-721`). A transcript with a mailbox tool result and no assistant text passes. With no arrival, the case fails and the message holds the ledger row's `delivery` value.

**R3. "Once" comes from the ledger.** The two duplicate checks after a later pass (C4 at `test_terminal_asks_real.py:356-362`, C5 at `:433-438`) change from `relay_count(...) == 1` to: the row's `receipt` and `delivered_at` are unchanged from before the pass, and `duplicate_possible` is not set. The C5 check needs the coordinator to wake first, so it keeps its existing 90 s `time.sleep`. C4 also has a 90 s sleep (`:357-359`), whose comment says it gives the coordinator time to print a duplicate. That reason disappears with this change, so the sleep is deleted.
AC: the C4 and C5 code no longer calls `relay_count`. `grep -n relay_count tests/` returns nothing.

**R4. C2 reads the option order from the inbox.** New `timing.mailbox_text(path, ask_id) -> str` takes the content of the first matching tool result, from the relay line up to the next `[ASK-RELAY]` or the end. C2 (`test_terminal_asks_real.py:253`) calls it instead of `relay_text`.
AC: a free test runs on a two-message batch: the labels come back in order for the first ask, and labels from the second ask are not included.

**R5. C3 drops the printed-line check.** Delete `assert not timing.suggestion_relayed(...)` (`test_terminal_asks_real.py:285`). The ledger assertion at `:284` already proves the stronger fact: `send` relays only ledger rows (`relay.py:226`), and the typed suggestion can only appear in `c3-idle`'s transcript, which has no rows.
AC: C3 still has the "no ledger row" assertion. `suggestion_relayed` exists nowhere in `tests/`.

**R6. The coordinator brief shrinks to what the suite still needs.** `COORDINATOR_BRIEF` (`harness.py:70-87`) and the comment above it are replaced with a brief that does four things:
- loop on `orca-ide orchestration check --wait --timeout-ms 500000 --json`, with a Bash timeout of 600000 ms;
- for every message, print one line `[PUSH-SEEN] <type> <subject> <first line of the body>` (C4's push check needs it, `test_terminal_asks_real.py:344-346`);
- acknowledge each message with `--ack` and its delivery id;
- never stop and never answer a question.

The step-by-step "reply text first, then ack" procedure is deleted. The new comment says that the line is printed by the harness from the inbox (issue 1142). The module docstring (`harness.py:12-13`) is updated to match.
AC: the rewritten `test_the_coordinator_brief_keeps_the_parts_the_relay_depends_on` (`test_harness.py:622-642`) pins the loop command, `timeout of 600000 ms`, `--ack` and the `[PUSH-SEEN]` template. It keeps the checks for no model id and no absolute path, and the check that `COORDINATOR_BRIEF` is used exactly once. It drops the parts about the first line and reply-before-ack.

**R7. Remove the printed-line helpers.** Delete `relay_lines`, `delivery_seconds`, `relay_count`, `suggestion_relayed` and `relay_text` (`timing.py:46-78`, `:132-140`), and `assistant_text_tail` with `TAIL_LINES` (`timing.py:389-405`). Keep `RELAY_PREFIX` (`timing.py:18`) as the R1 needle, and keep `options_in_order`.
AC: `uv run pytest tests/paid -q` passes. The paid cases are skipped without their switches, and `--collect-only` still lists 7.

**R8. The paid suite says what it proves.** Rewrite the module docstring as in D2. Update the C5 comments that speak of a "printed relay line" (`test_terminal_asks_real.py:443-444`), the `busy_evidence` test docstring (`test_harness.py:583-584`) and the docstring of `mailbox_arrival` ("NOT the owner-visible relay line" becomes "the harness's relay witness; not proof that a person saw it").
AC: `grep -n "printed" tests/paid/test_terminal_asks_real.py` finds no pass-rule wording.

**R9. Mark paid sessions and skip them in the sweep's person view (U3, gated).**
- Gate first: show one live case of a paid-test ask reaching a person (which command, which row id), and read a live `worker-show` title for a harness terminal to confirm that it starts with `paid-test:`.
- If the gate fails, U3 stops and goes back to design; the U1 prefix stays and does no harm.
- If the gate passes: the sweep carries the `worker-show` title on Run-scoped observations. An ask whose title starts `paid-test:` keeps its JSON row with `"test_session": true`, is left out of the report's person-facing ask lines and count, and is listed once under "test sessions".
- Files: `src/superclaude/cli/sweep/probes.py` (`parse_worker_show`, around `:560`), `models.py`, the classify or report code that builds the ask lines (exact spot to be found from today's `origin/integration`, after PR 1151 and PR 1178), and tests under `tests/sweep/`.

AC: free tests cover four cases:
- a `worker-show` fixture titled `paid-test:c4-worker · Claude Code` gives `test_session: true`, and its ask is left out of the person count;
- the existing fixtures (`issue-504-... · Claude Code`) are unchanged;
- a title that holds `paid-test:` in the middle is not skipped;
- a row with no title is not skipped.

`tests/sweep/test_probes_allowlist.py` and `test_readonly.py` pass unchanged. `relay.py` has no diff.

**R10. Harness terminals carry the prefix (ships in U1).** `harness.py:316`: `--title f"paid-test:{title}"`.
AC: a free test drives `Suite._terminal` with a stub runner and asserts the title argument.

**R11. Skills print the marker (U2).** Edit each case-(c) file found under D4 in `src/superclaude/` and sync it.
AC:
- a new `tests/skills/test_decision_marker_coverage.py` pins each edited file and its marker sentence;
- `make verify-sync` passes;
- the PR body lists every search hit with its case (a, b or c) and the reason.

## 3. Dead code and text: deleted or kept

| Item | Where | Fate | Why |
|---|---|---|---|
| Step-by-step print rule in the brief and its comment | `harness.py:70-87` | Deleted (R6) | The model's wording no longer decides any case |
| Brief test parts for first line and reply-before-ack | `test_harness.py:626-630`, `:640` | Deleted (R6) | They pin the deleted rule |
| Tail capture `assistant_text_tail`, `TAIL_LINES`, `notes["coordinator_tail"]` | `timing.py:389-405`, `test_terminal_asks_real.py:118-127` | Deleted (R7, R2) | It explained what the model printed instead; the ledger row now explains a failure better (sent or not) |
| Tail test | `test_harness.py:645-672` | Deleted | It pins deleted code |
| "Missing line fails" test | `test_harness.py:675-721` | Replaced (R2) | Its premise is reversed: an arrival with no printed line now passes |
| `relay_count` assert in the mailbox test | `test_harness.py:315` | Deleted | The function is gone |
| `relay_lines`, `delivery_seconds`, `relay_count`, `relay_text`, `suggestion_relayed` and their test | `timing.py:46-78`, `:132-140`; `test_harness.py:153-162` | Deleted; the test is rewritten on a tool-result transcript | Printed-line readers with no caller left |
| `"[ASK-RELAY]" in screen` as a ready signal | `harness.py:362` | Deleted | Nothing prints it on a screen any more; the other two signals (`:363-364`) remain |
| C4's 90 s sleep for a duplicate print | `test_terminal_asks_real.py:357-359` | Deleted (R3) | It waited for the model to print; saves 90 s of paid time |
| Grace time `GRACE_S` | `harness.py:53`, `:531` | **Kept** | A passing case pays nothing for it (`wait_for` returns on the first hit), and it turns a late arrival into a measured number instead of "none" |
| C5's 90 s wake sleep | `test_terminal_asks_real.py:433-435` | Kept, comment reworded | The ledger check after the wake still needs the coordinator awake |
| `mailbox_arrival`, `busy_verdict`, `busy_facts`, `busy_evidence` | `timing.py:185-202`, `:306-386` | Kept; R1 tightens the needle | They are the delivery witness |
| C1's "source session not messaged" check | `test_terminal_asks_real.py:236-239` | Kept | It checks the worker side and does not depend on model wording |

## 4. Work split

| Order | Unit | Files | Free tests | Paid rerun |
|---|---|---|---|---|
| 1 | U1 paid suite (R1-R8, R10) | `tests/paid/harness.py`, `timing.py`, `test_terminal_asks_real.py`, `test_harness.py` | `uv run pytest tests/paid -q`; `uv run pytest tests/paid --collect-only -q` lists 7 paid cases | C0 to C6 in one module run. C1, C2, C4, C5 and C6 test the new pass rule. C3's assertions changed. C0 starts the shared session and checks the budget. Expected total $10.0 (`harness.py:60-68`), under the caps in `tests/paid/budget.py` |
| 2 | U2 marker skills (R11) | the case-(c) files under `src/superclaude/skills/`, `src/superclaude/commands/`; new test | `uv run pytest tests/skills -q`; `make verify-sync` | None: text only, and the detector is unchanged |
| 3 | U3 title skip (R9), after the gate | `src/superclaude/cli/sweep/` and `tests/sweep/` | `uv run pytest tests/sweep tests/asks -q` | None. The gate's live title read can be done during the U1 rerun (C4's worker is a Dispatch worker), so no extra paid run is needed |

U2 and U3 do not depend on U1 and can merge in any order after it. U3 starts from today's `origin/integration`.

## 5. Risks

- The witness still needs the coordinator to run its `check --wait` loop. That is a tool action, not wording. Earlier failing runs recorded a mailbox arrival (`notes["mailbox_seconds"]`, `test_terminal_asks_real.py:115-117`), so the loop itself worked. If the model stops looping, the case fails with "no arrival" and the ledger shows the message was sent.
- The tool result holds the body as escaped JSON. R1's exact-line needle with an id boundary, and R4's slice, are written against an escaped fixture. The real shape is UNVERIFIED until the U1 rerun.
- The suite proves less than S14 asks for: it proves arrival in the inbox, not that a person saw the message. D2 states this plainly, so the gap is recorded, not hidden.
- If Orca or Claude Code rewrites the title so that it no longer starts `paid-test:`, U3 skips nothing. This fails safe (asks are still shown) and the R9 gate catches it.
- The sweep files changed recently (PR 1151, PR 1178). U3 may conflict and must be read fresh.

## 6. Out of scope

- Any change to `relay.py`, `commands.py`, `WORKER-CONTRACT.md` or `tests/asks/` (option B).
- The harness reading the Run inbox itself. A second reader shares the inbox's replay and ack (`WORKER-CONTRACT.md:126`) and could disturb the coordinator.
- Free-text ask detection in `src/superclaude/cli/sweep/asks.py`. The marker stays the only text trigger (WC-20).
- The C4 false ask from the coordinator's own `worker-start` command (`test_terminal_asks_real.py:312-315`, an existing follow-up).
- The token-multiplier contradiction in the brainstorm skill noted in the seed brief.

## 7. Not verified

- UNVERIFIED (V1): the path by which a paid-test ask ever reached a person. The isolated HOME (`probes.py:2066-2069`) and `--run` scoping (`probes.py:1456`) suggest that a real relay cannot see one. A Run-ledger or `/sc:sweep` report path is possible but was not checked.
- UNVERIFIED (V2): whether Orca's `worker-show` `title` keeps a `--title` given at `terminal create` as its leading text. The fixtures show the form `<name> · Claude Code` (`tests/sweep/fixtures/captured-worker-show-1.json:169`), which suggests that it does.
- UNVERIFIED (V3): the exact content shape of a `check --json` tool result in a live coordinator transcript (escaped body, batch layout).
- UNVERIFIED (V4): the full case-(c) list for D4. Only the search pattern and its raw hit count were run; the hits were not sorted.
- UNVERIFIED (V5): whether `plugins/superclaude/` mirrors the edited skill files and needs the same edit.
