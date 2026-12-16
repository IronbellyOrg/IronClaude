# Fix proposal 3 (from root-cause-analyst, tier2-root-cause-analyst-hypothesis.md; calibrated 0.50)

## Problem statement

The 22 connected Claude terminals of 2026-12-14T16:40 are 21 old Orca tabs restored in bulk plus one launch by coordinator-ensure (tab `c4bce4dd`, P1, `coordinator-ensure:155`); every tab id except that one was created between 2026-11-30 and 2026-12-13 (daemon.log:10587-10662, tier2-root-cause-analyst-hypothesis.md E1, E2). Each P1 launch adds one permanent tab to Orca's saved set, which Orca replays later; the script counts only `connected == true` (`:65`) and cannot see saved tabs. Neither the script nor the owner's rule can name "the previous session" while about 20 saved tabs, each with its own session, exist. The ccsession tab records are history (pruned only when the conversation is gone, `ccsession:734-772`), so they cannot identify the standing session.

## Proposed change

Record a standing coordinator per project in one small file per project (for example `~/.aidev/coordinator-ensure/standing-<repo>`: standing session id, who started it, when) and let the script launch only once, deciding in a read-only `superclaude` verb that the Coder script calls instead of `:117-157`. The record is not derived from ccsession tab records or from the connected count. Verb answers:

- `keep`: the standing session is connected, or exactly one coordinator is connected and no record exists (it then records it);
- `wait`: a record exists and nothing is connected: never launch, log each run, ask a person after a bound;
- `ambiguous <ids with last-activity time and label>`: no record and more than one connected: no launch; a person names one once;
- `create`: no record, no coordinator tab, no launch marker. Only `create` may run P1 or P2, and the script writes the marker then, so the limit is 1.

On the owner's workspace the first record is 2471fb62, as the owner's acceptance names it. Not covered: closing extra tabs stays a person's step (closure clause `src/superclaude/core/WORKER-CONTRACT.md:463`), so a stock of old tabs still replays until closed; resume by id when Orca never restores is not attempted; the `net.py:44` flag and Run ownership are separate cards.

Files: new module under `src/superclaude/cli/` (for example `coordinator_standing.py`) and its registration, new tests, and the Coder script (paired change, outside this repo).

## Evidence

- daemon.log:10587-10662 (17 creations in the 16:39 burst, 5 earlier, total 22), coordinator-ensure.log:369-373, `ebb78f4f` transcript lines 1-14, `coordinator-ensure:65, :123-126, :151-155`, `ccsession:734-772`, tier1-observation O5, O10.

## Risks

- A headless workspace where Orca never restores would have no coordinator at all (`wait`), where today a launch happens after 10 minutes; that trade-off against R38 (one standing coordinator) is the owner's call.
- A stale record (tab closed on purpose, repo renamed) blocks launches; a person needs a clear-record command and a bound for asking.
- The verb must keep the script's exit 1 for `orchestrator-sandbox` meaningful.
- The fix does not remove the saved-tab stock; the card's own falsifier says the real defect may be missing cleanup of saved tabs.

## Test plan

A fake-Orca test of each answer, and one that pins 2026-12-13: nothing connected, a record present, 30 old tab records present gives `wait`, never `create`.

## Documented constraints to honor

- `~/.claude/WORKER-CONTRACT.md:431`: "Each project (repository) has one coordinator".
- `/usr/local/bin/coordinator-ensure:125`: extras are logged, "close the extras by hand"; no automatic close.
- `~/.claude/WORKER-CONTRACT.md:326`: the coordinator never uses the terminal close command (except the post-merge finish order). (The repo copy reads the same rule at `src/superclaude/core/WORKER-CONTRACT.md:330`, the closure clause at `:463`.)
- `~/.claude/WORKER-CONTRACT.md:103`: after restart or resume the coordinator rebinds with `run-current` / `run-use`.
- Owner memory `orca-restart-only-when-all-work-done.md:11`: "We restart once all work is done. Stop asking me about that."

Re-frame signals:
- The design assumes Orca reopens old coordinator tabs within 600 s of boot; when it reopens them later (or a person reopens them), the cron launch and the reopened tabs are both live, and the script only logs it.
- Coder 531 (resume instead of fresh start) and Coder 552 (duplicate sessions, follow-up of 516) are the open issues that own this behaviour.
- Each live coordinator session carries its own session-only wake cron, so duplicates repeat the same wake messages.
