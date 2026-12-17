# Codebase enrichment (quality_tier: primary)

Source: `mcp__litellm__augment_code-augment_code_search` (repo IronbellyOrg/IronClaude, branch integration, one query) plus direct Read of the live files in this worktree. The index shows pushed code only; the Reads are the authority for line numbers. Codegraph was not needed.

## Findings

1. The paid suite scores a case on a coordinator ASSISTANT line starting `[ASK-RELAY] <id>`: `tests/paid/timing.py:46-69` (`relay_lines`, `delivery_seconds`, `relay_count`), `tests/paid/harness.py:526-533` (`wait_relay`, limit 600 s plus 120 s grace), `tests/paid/test_terminal_asks_real.py:108-136` (`delivered_within_limit`).
2. The message itself is already observable: `timing.mailbox_arrival` (`timing.py:185-202`) finds the coordinator tool result holding both the ask id and "Ask relay". `busy_facts` (`timing.py:353`) and C5's busy verdict already depend on that arrival time, so mailbox arrival is trusted evidence in the suite today.
3. The relay command is run by the harness via a screen-scraped shell (`harness.py:403-411`: `_shell`, `relay_pass`), so the harness already holds the command's screen text (`_run_in` returns `(code, screen)`). `relay_pass()` returns that tuple, and the callers in C1 and C6 ignore it. In C5 the real automation sends, and the harness sees no output of it.
4. `format_body` and `orca_send` (`src/superclaude/cli/asks/relay.py:125-169`); `send()` (`:209-245`) returns a summary dict with `relayed`, `failed`, `skipped` ask ids, and nothing is printed per ask to the person. `superclaude asks relay --send` prints only that summary (summary keys "relayed" and "skipped" are what C0 greps for, `test_terminal_asks_real.py:178-186`).
5. The coordinator brief says "The harness itself never prints the line" (`harness.py:70-72`) and `tests/paid/test_harness.py:583-710` pins the brief parts and the failure text; both change with any option.
6. Contract text that defines the relay: `src/superclaude/core/WORKER-CONTRACT.md:67` (WC-20), `:131` (per type handling of an `[ASK-RELAY]` status), `:139-151` (S14, ask safety net), `:168` (state table).
7. Sweep ask detection is a closed set of three shapes (`src/superclaude/cli/sweep/asks.py:1-31`); no title field exists in `TabMapEntry`; `worker-show` fixture `tests/sweep/fixtures/captured-worker-show-1.json:169` carries `title`.
8. The marker already ships in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:24,35`. `sc-brainstorm-protocol/SKILL.md` Wave 1 step 4 says "Wait for user response if `--interactive`" in prose with no marker.

## Reuse candidates

- `relay_pass()` return value (screen text) for option A or a hybrid.
- `timing.mailbox_arrival` as the delivery clock; a sibling `relay_message_count` would count the same message by ask id.
- `store` ledger row (`delivery == "delivered"` and a `receipt`) already asserted in C1, a second delivery witness independent of the model.

## Risks seen

- Option B's stdout print is not owner-visible in the automation: the job's agent session reports the output to nobody who is a person (`harness.py:453`: "report its output, nothing else"). Printing there proves the script ran, not that a person saw it.
- Changing what counts as "printed" weakens the S14 definition ("a message that only reached a mailbox is not a relay", WORKER-CONTRACT.md:141) unless the suite's claim is worded as inbox delivery.
- Sweep and `observe` files changed in PR 1151 and PR 1178; a title-skip edit starts from today's `origin/integration`.
