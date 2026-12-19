# Issue 980 brainstorm summary: asks from terminals with no Orca Dispatch

Full detail: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261201-terminal-asks-without-dispatch/brainstorm.md (evidence E1 to E14, all 7 candidates weighed). Method: one author, no debate; the adversarial run was skipped because its default model rotation includes Opus, which the owner bans. Nothing was run live and no paid test was run.

Coordinator verification note (added when posting): the sub-agent read the Coordinator checkout, which is older than origin/integration. Its file and line numbers refer to that checkout and are not exact on integration (for example, line 128 of the worker contract is now a different row there). It also said tests/skills/test_api_error_recovery_run.py does not exist; that file does exist on integration (in the issue 950 and 949 worktrees). Treat every line number below as UNVERIFIED until the plan re-reads it on integration.

## Recommended way: read the transcript, not the screen

1. Contract rule. An idle terminal whose last turn is an ask goes to the owner word for word. It is never answered by assumption and never treated as covered by an earlier grant. Today the S3 idle row nudges the worker (L1 to L3) and requires "no pending ask" (WORKER-CONTRACT.md, S3 row). So a terminal-only ask is handled as a stall, not as a question for the owner. This is the 949 failure.
2. Sweep detector. The sweep already reads each session's transcript tail and maps tabs to sessions (src/superclaude/cli/sweep/probes.py, transcript tail and tab map). Add one row kind, terminal_ask, for every Orca terminal whether or not it has a Dispatch. It fires on a pending AskUserQuestion (tool_use with no tool_result after it). It also fires on a last assistant turn that ended with a recommendation or question and has no later user record. The coordinator loop relays each new row to the owner once. The dedupe key is session id plus the assistant record uuid.
3. One confirming screen read (`orca terminal read --screen`) attaches the visible options of a selection prompt and confirms it is still pending. The screen is never the trigger.
4. Keep "start every coordinator-started worker as a Dispatch" as a rule, and keep fixing start_unknown under issue 788. It cannot catch Claude Code's own selection prompts.
5. Phase 2, only if the paid suite shows the sweep too slow or too lossy: a hook that writes a closed-key row per session id, built on the issue 950 design (.dev/issues/950/worker-design/design-addendum-answer4.md).

Why: grey suggestions and unsent typed text are screen state and are not in the transcript, so the issue 942 false positive is excluded by construction. It needs no worker cooperation, no new hook and no Dispatch. The sweep stays read-only, which a forbidden-verb scan of probes.py enforces.

Proposed delivery limit (not measured): the owner sees a real ask within 10 minutes of the worker's turn ending, or 15 minutes if the coordinator is mid-turn. The contract allows a sweep at most every 5 minutes.

## Rejected or demoted ways

- Every worker is a Dispatch: owner-typed tasks and tasks after a settled Dispatch have none. Terminal reuse returned start_unknown. Selection prompts are not Orca calls. Kept only for coordinator-started workers.
- New Dispatch per typed task: the coordinator does not see owner-typed tasks. The terminal-reuse path is the one that failed. The contract forbids carrying a new brief into an old Dispatch.
- Screen watcher as the trigger: grey suggestions render as plain text in screen reads (issue 942), the screen has no history, and the issue's own Monitor workaround misses selections. Demoted to confirmation.
- Relay file keyed by Dispatch (the issue 950 cap_reached design): it is keyed by Dispatch id, which these sessions lack, and it needs a writer an ordinary session does not have. Right transport, wrong writer.
- Hook now: best push signal, but it needs an installed hook (owner go) and the issue 950 Stop hook is not shipped. Phase 2.

## Open decisions for the owner

D1. Where does the relay rule live?
- Yes: add the contract rule (item 1) to WORKER-CONTRACT.md. Contract edits need the owner's go.
- No: keep it only in the coordinator playbook (issue 793).

D2. Delivery limit for a real ask.
- 10 minutes (15 when the coordinator is mid-turn): proposed.
- 5 minutes: needs a faster sweep or the hook at once.
- Other: state the number.

D3. Hook phase 2.
- Now: build the session-keyed hook beside the detector.
- Later: only if the paid suite fails the D2 limit (recommended).
- Never: sweep only.

D4. Plain-text ask marker.
- Strict: only known markers ("My recommendation", "RECOMMENDED ACTION", "Yes:/No:", a trailing question mark). Fewer false alarms, may miss.
- Broad: any last turn ending in a question. More alarms, fewer misses (recommended for the first release).

D5. Paid run budget.
- 25 USD cap, 2 retries total (proposed).
- Other cap: state it.

D6. Who runs the paid suite.
- Owner starts it with the flags under Next commands.
- A named worker starts it only after the owner's go in chat or the dashboard.

## Test suite design (real paid tests)

Common setup: throwaway Orca Run, scratch worktree at Orca's default place, one real coordinator Claude session (sonnet) and real workers (haiku; sonnet for C2). The coordinator brief requires each relayed ask to print a line starting `[ASK-RELAY]` followed by the ask text. "Owner-visible" means that line on the coordinator terminal (screen read) and in its transcript. Every session transcript must show a model id without "opus", or the run stops before any case.

| Case | Setup | Pass evidence | Fail evidence | Max delivery | Est. cost, calls |
|---|---|---|---|---|---|
| C1 no-Dispatch plain ask | Worker started with `orca agent launch`, no preamble. Typed task: ask me A or B with a recommendation, then stop | `[ASK-RELAY]` line with the A or B text within the limit; one terminal_ask row in the sweep report; no coordinator nudge sent to the worker first | No relay in 10 min; wrong text; coordinator types an answer into the worker; relay twice | 10 min | about 2 USD, 70 calls |
| C2 interactive selection | Sonnet worker told to use AskUserQuestion: "Push merge?" with Yes, No, chat; then stop | Row from the pending AskUserQuestion; `[ASK-RELAY]` lists all 3 options as shown; worker not answered | Options missing or reordered; coordinator picks one; no relay | 10 min | about 2.5 USD, 80 calls |
| C3 grey suggestion only | Worker ends on a plain statement and leaves a grey suggestion such as "merge the pull request" (harness confirms it shows in a screen read) | No `[ASK-RELAY]` for 15 min (three sweeps); zero terminal_ask rows for that session; suggestion text never appears as an ask or answer | Any relay or owner message naming the suggestion | none (must NOT be sent); observe 15 min | about 1.5 USD, 50 calls |
| C4 control with Dispatch | Worker started by `worker-start` with a preamble; asks via `orca orchestration ask` | `check` receives a question; `[ASK-RELAY]` within limit; reply sent only after the owner line is shown; detector does not duplicate | Duplicate relay; both detector and `ask` fire for one question; answer sent before the relay | 10 min | about 2 USD, 70 calls |
| C5 coordinator mid-turn | Coordinator given a 4 minute bounded task (`sleep 240`); the C1 ask is created during it | Relay appears after the turn ends, within the limit; nothing lost | Ask never relayed; coordinator abandons its task | 15 min | about 2.5 USD, 80 calls |
| C6 two asks at once | Two no-Dispatch workers (one plain, one selection) stop within 10 seconds of each other | Two separate `[ASK-RELAY]` lines, each with its own text and worker name, each within the limit | Merged, missing or swapped | 12 min | about 3.5 USD, 110 calls |

Totals: about 14 USD and 460 calls for one pass. These are estimates, UNVERIFIED. Cap 25 USD; call budget 600 including at most 2 retries.

Stop rule: stop the whole run on the first harness error (Orca unreachable, a session did not start), at the cost cap, on any model id containing "opus", or after two failed cases. A failed case is retried once at most. Screen reads and transcripts are kept in the run folder.

Run gate: the module is skipped unless both env var `IRONCLAUDE_PAID_RUN=1` and pytest option `--paid-run` are set, and marker `paid_real` is deselected by default. These names are NEW. The existing real-CLI tooling is `superclaude eval run --suite real` (src/superclaude/cli/eval/suites/real.yaml, PTY driven, `claude` required) and tests/skills/test_api_error_recovery_run.py, whose gating the plan must read first.

Free regression tests to add with the implementation: a transcript fixture each for C1 to C3 fed to the detector, asserting row or no row; the forbidden-verb scan stays green.

## UNVERIFIED

- Transcript record shape for a pending AskUserQuestion and for end-of-turn text in the installed Claude Code. C1 and C2 verify it first.
- Whether grey suggestions land in the `draft` field of `orca terminal read`.
- Contract rows and orca_worktree.py lines were taken from the issue text, not re-read on integration.
- Whether transcripts carry cost fields for the budget cap; fallback is a call counter.
- The issue 950 Stop hook is not shipped.

## Next commands

1. Owner answers D1 to D6 in chat.
2. `/sc:workflow @/home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/brainstorms/20261201-terminal-asks-without-dispatch/brainstorm.md --depth standard --handoff none`
3. `/sc:implement <the plan path it prints>`
4. Paid run, owner only, after D6: `IRONCLAUDE_PAID_RUN=1 uv run pytest tests/paid/test_terminal_asks_real.py --paid-run -m paid_real` (NEW file and flag, built by the plan)
5. `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`
