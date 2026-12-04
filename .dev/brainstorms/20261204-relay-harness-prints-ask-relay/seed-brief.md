---
topic: "Relay harness prints the [ASK-RELAY] line itself so the relay suite tests delivery @.dev/issues/1142/issue-summary.md"
domain: code
strategy: systematic
depth: deep
proposals_target: 3
handoff_target: none
created: 2026-12-04T09:40:00Z
---

# Seed Brief: relay-harness-prints-ask-relay

Dialogue mode: non-interactive (`--interactive` not set). The deep-tier questions (clarify, validate, adversarial probe) were answered by the orchestrator from the issue summary, the accuracy check, the analysis file and the live source. Every answer below carries a path; nothing was asked of a person.

## Problem Statement

The paid test of the worker-question relay (`tests/paid/test_terminal_asks_real.py`, cases C0 to C6) fails five of seven cases (C1, C2, C4, C5, C6) because the model coordinator does not print the `[ASK-RELAY] <ask id>` line, even after the coordinator brief was hardened (`tests/paid/harness.py:70-90`). The message does reach the coordinator's mailbox (`timing.mailbox_arrival`); the failure is the model's wording, not delivery. The owner decided on 2026-12-03 (option b) that the harness or the relay script prints the line itself, so the suite proves delivery. Two ask-detection gaps ride along (issue comment): skills that wait for approval without the `DECISION NEEDED:` marker are missed, and fake asks from paid-test sessions should be skipped by terminal title.

## Known Context

- `format_body` (`src/superclaude/cli/asks/relay.py:125`) builds the body whose first line is `[ASK-RELAY] <ask id>`; `orca_send` (line 141) sends it as a `status` message, subject `Ask relay`, to `run:<id>`. Nothing prints it to a person.
- `Suite.wait_relay` (`tests/paid/harness.py:526`) polls `timing.relay_count`, which reads only coordinator ASSISTANT text lines (`tests/paid/timing.py:46-69`). `delivered_within_limit` (`test_terminal_asks_real.py:108-136`) fails on a missing printed line; `timing.mailbox_arrival` (`timing.py:185`) already measures arrival in the coordinator's tool results.
- The relay is run by the harness ticker (`harness.py:419`, `relay_pass`, typed into a Run-bound shell, screen-scraped through `_run_in`) and, in C5, by the real automation (`install_real_net`), where the harness relays nothing.
- WC-20 and S14 (`src/superclaude/core/WORKER-CONTRACT.md:67`, `:139-151`) define the relay as a message to the person whose first line is `[ASK-RELAY] <ask id>`; line 131 says a coordinator that sees such a `status` shows it to the person word for word. A message that only reached a mailbox is "not a relay" (line 141).
- Sweep detection (`src/superclaude/cli/sweep/asks.py:31`) matches only the `DECISION NEEDED:` marker, `AskUserQuestion` and the Bash `orchestration ask` shape. No sweep code reads a terminal title; `worker-show` fixtures carry a `title` field. `tests/paid/harness.py:314-316` sets `--title <name>` on every terminal.
- `tests/paid/test_harness.py:583-710` pins the current brief and the missing-line failure text. Issue 1118 and PR 1145 are merged; the "wait for 1118" precondition is met.
- Not yet known: the list of skills that end a turn waiting for approval without the marker (a literal search for "Waiting for approval" and "Approve the plan" found none).

## Constraints

- Python only through `uv run`; edit `src/superclaude/` and sync, never stage `.claude/`; no commit or PR in this stage (spec stage only, brainstorm then design).
- Paid runs are budget-capped (`tests/paid/budget.py`); live reruns of C1 to C6 are in the plan and approved, but cost real money, so the design must say which cases a rerun needs.
- The sweep stays read-only and keeps its probe allow list (`tests/sweep/test_probes_allowlist.py`, `test_readonly.py`); a title match must use an exact reserved prefix and never hide a real ask of a person-started session.
- Any changed relay output or contract text needs matching test and contract changes (`tests/asks/test_asks.py`, `WORKER-CONTRACT.md`); a test keeps the launch prompt and contract marker sentence equal.
- The suite must not claim to prove more than it does: if delivery is proven only to the inbox, its docstring says so.

## Success Criteria

- C1, C2, C4, C5, C6 pass on a rerun with no dependence on the model's reply wording; C0 and C3 still pass.
- The suite states plainly what it proves (delivery of the relay line to the coordinator side), and the test that pins the old "the harness never prints the line" behaviour is replaced.
- Missing-marker skills print `DECISION NEEDED:` and a test keeps them from regressing; paid-test sessions are skipped by title without changing real asks.
- The three requested changes are separable into landable units (relay print, marker coverage, title skip).

## Enrichment Context

Full artifacts: `enrichment/codebase-context.md` (quality_tier primary) and `enrichment/research-deep.md` (quality_tier primary, snippet-level).

- Codebase: the suite's pass signal is a coordinator ASSISTANT line; the mailbox arrival of the same message is already measured and trusted by C5's busy verdict (`timing.py:185`, `:306-350`). `relay_pass()` already returns the relay command's screen text, which C1 and C6 ignore. Option B's stdout print is not person-visible when the real automation runs it (the job's agent only reports output back).
- Research: deterministic agent testing guidance says assert on structured actions, not model wording (about 5 percent exact-text match across identical tool sequences); split plumbing tests from live-model scenarios; mark synthetic traffic with a reserved identifier, exclude it from person-facing reporting, and keep it visible in backend telemetry.
- Tooling note (contradiction marker): `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md:240` sets the deep token multiplier at 350K per proposal, but `.dev/eval-workspaces/sc-brainstorm/SPEC.md:236` (the stated authority) and `refs/agent-spec-builder.md:146` both say 35K. This run follows SPEC.md and the ref (estimate about 115K, under the 250K downgrade threshold). Not fixed here: out of scope for issue 1142.

## Open Questions

- Option A (suite reads the relay message from the coordinator mailbox; no product change) versus option B (`superclaude asks relay --send` prints the `[ASK-RELAY]` body to stdout after a successful send; changes real automation output, WC-20 and S14 text, `tests/asks/test_asks.py`) versus a hybrid. Which proves the real production path, and what does "owner-visible" mean once the model is out of the loop?
- If the harness reads the mailbox, the printed-line check in `timing.relay_count` no longer measures the model. Does C5 (real automation, harness relays nothing) still prove anything about busy-coordinator delivery, and does the S14 rule "a mailbox alone is not a relay" need an explicit carve-out for the test?
- Where does the title come from for the sweep skip (Orca `worker-show` or `worktree ps` fields already probed, versus the tab map), and what reserved prefix does the harness set in `_terminal`?
- Which skills need the marker, how is the list produced (a pass over every `SKILL.md` and command that ends a turn on a person), and does it ship in the same pull request?
- Smallest sound split: one pull request or three?
