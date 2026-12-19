# Findings for issue 811 (W3: Configurable poll interval)

Checked on master f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9, 2026-11-24. Issue state: OPEN. Parent: umbrella #717.

## Relevancy

The need (change the cadence without hand-editing the cron line) is real but small, and the surface it touches is outside this repository. The live cadence is itself unsettled.

- No interval setting exists in the watcher code: grep for `interval`, `poll_interval`, `crontab` in `src/superclaude/cli/issue_watch/*.py` finds nothing (only "cron has no PATH" comments, `dispatch.py:371`, `cli.py:462`). `issue-watch status` has no interval field (the returned dict at `src/superclaude/cli/issue_watch/cycle.py:1457-1475`: healthy, last-cycle age, disabled_since, next_permitted_at, counts, day_cap_used, stale, retry).
- The cadence is one cron line owned by the Coder image. This repo's documents say `*/5 * * * *` (`docs/designs/issue-watcher-zero-setup-coder-handoff.md:23`) and "installed once per boot by the image" (`spec/SPEC.md:200`, FR-10, in `/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/spec/SPEC.md`). Open issue #774 (item 8 and line 88) says Coder PR #526, merged 2026-11-23 ("run the issue-watcher cron entry every minute"), changed the managed entry to every minute, and #450's closing comment says the watcher is "polling every minute". #774 itself marks the live host UNVERIFIED until `crontab -l` is read. So the real cadence today is 1 minute or 5 minutes: UNVERIFIED. I could not read the Coder repository (only `IronbellyOrg/IronClaude` is allowed).
- Under the zero-setup design nobody hand-edits the line (the image installs and rewrites it on every boot). The older runbook still says `0 */5 * * * *` (`docs/designs/issue-watcher-setup.md:281`, `:669`).
- The code is sized for a 5-minute tick: `LOOP_CAP_S = 270` (`dispatch.py:54`), a child may run 255 s, so a sweep can last 270 + 255 s and `flock -n` then skips a tick (`dispatch.py:467-469`). At a 1-minute tick that skipping already happens whenever a sweep runs long.

## Value

- Gives the owner one named place to slow down (for example to stay under GitHub limits) or speed up the poll. Today that means changing the Coder template line, a rare, small edit in another repository.
- Nothing depends on it. Without it nothing breaks; the cadence stays whatever the template sets. The item itself says "low value".
- It is the manual form of what #812 (W4, backoff) does automatically.

## Contradictions

- `spec/SPEC.md:200` (FR-10) and `:171`: one cron entry installed once per boot by the image, "no stage installs it before S17"; the 270 s cap is built around a 5-minute tick. A configurable interval needs a Coder-template change, or an IronClaude command that writes the crontab; the second contradicts the zero-setup rule that nothing is installed by hand or by a stage (`docs/designs/issue-watcher-zero-setup-coder-handoff.md:10-17`, R6, R21).
- `debates/D02/VERDICT.md:67`: a sweep can last about 525 s against a 300 s tick, lost ticks "can be routine; not measured". The issue's "a floor is needed" follows from it, but the floor value is not decided: if the live tick is already 1 minute (per #774, Coder PR #526), a 5-minute floor would reject the value in use. The floor must be set after the live cadence is read from `crontab -l`.
- The plan documents record 5 minutes (SPEC FR-10) while Coder PR #526 (as reported in #774, not read by me) moved it to 1 minute: a contradiction between the recorded design and the merged template, owned by #774.
- No contradiction with `src/superclaude/core/WORKER-CONTRACT.md` (its "5 minutes" at line 111 is the coordinator's own sweep clock).

## Conflicts with other open issues

- #774 (docs refresh for watcher and coordinator): overlap, and it blocks this item's numbers. #774 asks for the real cadence (5 min or 1 min) to be settled by `crontab -l` and the stale `*/5` and `0 */5 * * * *` text corrected; W3's floor and default depend on that answer.
- #757 (coordinator sweep outside the session): related, not a duplicate; a second cron-driven clock (the coordinator's, every 5 minutes) that could share a setting convention.
- #812 (W4, exponential backoff): overlap in purpose (reacting to throttling); independent to build.
- #813 (W5) and #814 (W6): the shadow run is sized for 5-minute cycles (`docs/designs/issue-watcher-setup.md:191`); a different interval changes that sizing.

## Recommended priority

P3: low value by the item's own words, nothing depends on it, and the line can already be changed in the Coder template.

## Recommended complexity and size

medium, S in this repository (a config key, a status field, a floor), but it needs a matching Coder-template change, so medium overall because of the second repository.

## Suggested action

keep open with changes: first wait for #774 to settle the live cadence, then re-scope W3 as (1) `issue-watch status --json` reports the interval in use and refuses a value below a floor chosen from the measured sweep time (not a fixed 5 minutes), and (2) a request to the Coder template (IronbellyOrg/Coder, issue 515) to read the interval from the watcher config; drop the wording "instead of hand-editing the cron line". The owner decides.
