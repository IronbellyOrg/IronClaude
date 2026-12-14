# Analyze: ask relay, sweep ask detection and the paid relay suite (issue 1142)

Depth: deep. Scope: `src/superclaude/cli/asks/`, `src/superclaude/cli/sweep/asks.py`, `tests/paid/`, `tests/asks/`, `tests/sweep/test_asks.py`, and the skill and contract text that names the `DECISION NEEDED:` marker. Read against `origin/integration` at 94f406cbd.

Codegraph: index_state=not checked (the worker read files with git grep and git show on `origin/integration`, not the working tree); degraded: graph:disabled. Findings below come from Grep and Read and carry file and line.

## What exists today

1. **Detection.** `src/superclaude/cli/sweep/asks.py:31` defines `MARKER = "DECISION NEEDED:"`. An ask exists in three shapes only: a marker line in the last assistant text, an `AskUserQuestion` tool use with no result, and a Bash `orca orchestration ask` tool use with no answer (module docstring, lines 1-22). Free text is never matched. `WORKER-CONTRACT.md:67` (WC-20) says the same: "nothing else counts as an ask".
2. **Relay.** `src/superclaude/cli/asks/relay.py` runs the sweep, drops asks from other projects (`own_project_asks`), records each ask once in the ledger, and sends one `status` message with subject `Ask relay` to `run:<id>` (`orca_send`). `format_body` (line 128) builds the body whose first line is `[ASK-RELAY] <ask id>`. The printing step belongs to the coordinator model: `WORKER-CONTRACT.md:141` defines the relay as a message to the person whose first line is `[ASK-RELAY] <ask id>`.
3. **Paid suite.** `tests/paid/harness.py` starts a model coordinator with `COORDINATOR_BRIEF` (lines 70-90) and `wait_relay` (line 527) waits for the first coordinator assistant line that starts `[ASK-RELAY] <ask id>`, using `tests/paid/timing.py`. `tests/paid/test_terminal_asks_real.py:106-125` fails a case when that line is missing. The comment above the brief states "The harness itself never prints the line".
4. **Terminal titles.** `tests/paid/harness.py:314-316` creates every terminal with `--title <name>`. The sweep source tree has no title field (`TabMapEntry` in `models.py` holds name, session id, folder and handle only), but `worker-show` fixtures carry `title` (`tests/sweep/fixtures/captured-worker-show-1.json:169`).

## Findings

### F1 (Medium): the suite's delivery proof depends on a model's wording

C1, C2, C4, C5 and C6 fail because the model coordinator does not print the line, even after the brief was rewritten (commit 606ee13e3). This tests the model, not delivery. The decision (owner, 2026-12-03, option b) is that the harness prints the line.

Options for the change, smallest first:
- **A. Harness-side print.** In `tests/paid/harness.py`, have the suite's own polling code read the relay message from the coordinator mailbox (the message reaches it: `timing.mailbox_arrival` already measures this) and treat the arrival of a message whose first line starts `[ASK-RELAY] <ask id>` as the owner-visible relay. The suite then proves delivery to the coordinator's inbox; the docstring in `test_terminal_asks_real.py` must say so. No product code changes.
- **B. Relay-script print.** `superclaude asks relay --send` prints the `[ASK-RELAY]` body to stdout after a successful send (`relay.py`, near `orca_send`), and the paid suite reads that output. This also changes what the real automation shows, so `WORKER-CONTRACT.md:151` and `tests/asks/test_asks.py:288` need a matching change.
- Option A is smaller and keeps the product untouched; option B proves the real production path. The issue's Done-when ("the harness or relay script itself prints") allows both. Which one is a design choice for the plan.

### F2 (Medium): the paid suite has no tolerance rule once the model no longer prints

`delivered_within_limit` (`test_terminal_asks_real.py:108-140`) asserts on `printed` and records `coordinator_tail` only on failure. After F1, the `tail` capture, `GRACE_S`, and the brief text that tells the model to print become dead weight; `tests/paid/test_harness.py:583-710` pins the old behaviour (a missing line fails the case, the brief contains the first-line rule) and must change with it.

### F3 (Medium): marker coverage depends on each skill printing the marker

The sweep detector matches only `DECISION NEEDED:` (`asks.py:31`). The skills and commands searched do not contain the issue's example phrases ("Waiting for approval", "Approve the plan") as literals. The marker already appears in `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:24,35`. Skills that pause use `AskUserQuestion` (detected as a `selection` ask) or prose such as `sc-brainstorm-protocol/SKILL.md:135` "Wait for user response". The smallest fix, as the comment says, is to make those skills print the marker. The list of skills to edit is not known yet: a pass over every `SKILL.md` and command that ends a turn waiting for a person is required, and each edit must go in `src/superclaude/` and be synced with `make sync-dev`. Any added marker text needs a test in the style of `tests/skills/test_worker_contract.py:311`.

### F4 (Medium): the sweep cannot skip paid-harness sessions

No code under `src/superclaude/cli/sweep/` reads a terminal title. To skip harness sessions "by terminal title" the sweep must get the title from an Orca probe it already makes (`worker-show` carries `title`; `worktree ps --json` is on the allow list, `probes.py:77`) or from the tab map. Risks: the probes list is fixed by an allow-list test (`tests/sweep/test_probes_allowlist.py`) and a read-only test (`tests/sweep/test_readonly.py`); a title is user-typed text, so the skip must match an exact reserved prefix the harness sets (for example a fixed `paid-test:` prefix) and the match must not hide a real ask of a person-started session. The harness must set that prefix in `_terminal` (`harness.py:314`). The sweep files were changed by PR #1151 and PR #1178, so the work starts from today's `origin/integration`.

### F5 (Low): precondition in the issue is already met

The Pick-up note's "wait for #1118's pull request" is satisfied: PR #1145 merged 2026-12-03T15:28Z.

## Impact (blast radius)

- `src/superclaude/cli/sweep/` (`probes.py`, `models.py`, `classify.py`, `asks.py`) if F4 is built; the sweep report JSON consumers (`superclaude observe`, PR #1151 and #1178) if a field is added.
- `src/superclaude/cli/asks/relay.py`, `src/superclaude/core/WORKER-CONTRACT.md`, `tests/asks/test_asks.py` only for F1 option B.
- `tests/paid/` (`harness.py`, `timing.py`, `test_terminal_asks_real.py`, `test_harness.py`).
- Skill and command text under `src/superclaude/skills/` and `src/superclaude/commands/` for F3, plus the `plugins/superclaude/` mirror and `.claude/` sync output (not staged).

## Recommendations

1. Settle F1 option A or B in the plan before any edit; it decides the size of F2.
2. Keep F3 and F4 as separate tasks: they touch different areas (skills text; sweep code) and can land in separate pull requests.
3. A rerun of C1 to C6 is part of the plan (live model runs in a plan are approved); budget caps in `tests/paid/budget.py` apply.
4. Not checked: a live paid run, and a full list of waiting-for-approval skills (F3).
