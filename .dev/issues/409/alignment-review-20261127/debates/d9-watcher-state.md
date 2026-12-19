# D9 debate: should the dashboard show the issue watcher's state? (issue 409 item 9, also item 7 of issue 706)

Written 2026-11-27. Read-only work: files, `git show origin/integration:<path>`, `gh pr view`. No Orca or superclaude command was run.

## Facts checked
- The watcher (`superclaude issue-watch`, `src/superclaude/cli/issue_watch/`) keeps state per login, per host, in `state_dir` (default `~/.local/state/superclaude/issue-watch/`): `dispatch.json` (one entry per issue it examined or launched), `audit.jsonl` (append-only, rotated), a `lock`, an optional `DISABLED` file (`docs/designs/issue-watcher.md` section 7.1).
- `issue-watch status --json` already exists: read-only, takes no lock, changes no file time. Fields: `healthy`, `last_completed_cycle_age_seconds`, `disabled_since`, `next_permitted_at`, `counts` (entries per state), `day_cap_used`, `stale`, `retry` (design section 10.2). It carries no issue titles or text.
- The watcher does NOT store a backlog. It asks GitHub each cycle. "What is waiting" exists only as GitHub reads (labels, the Approved field, Project Status). The store knows only issues it already examined.
- Since PR 591, the claim session ends, and a coordinator starts the worker. The claim session and the gap before `worker-start` are not in `worker-list` (`.dev/issues/409/pr-591-relevance.md`, consideration 1). Whether a claim session shows in `worker-list` is UNVERIFIED.
- Issue 727: architecture, state and storage evaluation comes first (per-project Postgres, shared question syntax); dashboard, watcher and coordinator are developed in lockstep. Nothing built. PR 907 (sweep Run ledger) merged 2026-11-26 (verified with `gh`). Observer release 3 parked (D-50).
- "Q21 accepted for Phase 2" is as stated in the brief; I found no Q21 text in the local evidence (UNVERIFIED).

## Positions
- **A (no watcher state; coordinator reports in chat or sweep).** Advocate Ada: zero new sources; Q17 already says no sweep facts. Costs nothing.
- **B (read-only panel from the watcher's own output).** Advocate Ben: `status --json` is bounded, lock-free and documented; it shows stalled cycles, stale entries and retry needs, which no other surface shows.
- **C (watcher-started sessions as an ordinary row with a marker).** Advocate Cy: reuses the existing row; no new reader.
- **D (defer to the 727 architecture work).** Advocate Dee: the owner put storage and architecture first; a panel built now may be thrown away.
- **E (backlog count and oldest waiting from GitHub reads).** Advocate Eve: the only option that answers the owner's literal question.

## Round 1 (attacks)
- Ben on A: owner direction 2026-11-25 makes the dashboard the place for decisions; a stalled watcher is invisible there until a coordinator happens to say so.
- Dee on B: `dispatch.json` and `audit.jsonl` live on one host per login. The observer would read a file or run a subprocess outside its three allowed Orca commands, and the store may be replaced by 727's shared storage.
- Ada on C: the claim session ends within minutes and the dangerous gap has no session row at all. C shows the wrong thing.
- Ben on E: the observer would need a GitHub login, rate budget and Project read scope. The watcher itself caps at 35 calls per cycle for this reason.
- Eve on B/D: neither answers "what is waiting".

## Round 2 (rebuttals)
- Ben: `status --json` costs one local call, and the shape is already pinned by design. Dee: pinned for the watcher's CLI, not for the dashboard's trust model or Q16's shared grant vocabulary.
- Eve concedes: a GitHub reader needs a credential and a budget decision that belongs in 727.
- Ada concedes: chat-only fails the 2026-11-25 direction once the dashboard carries decisions.
- Cy concedes: C is worth little after PR 591.

## Verdict
**D: defer to the 727 architecture work, with one recorded constraint.** Confidence 68%.
Why: nothing is scheduled to carry it (release 3 parked, 727 not started), Q17 blocks sweep facts now, and the real question (where watcher state lives and who may read it) is a storage and trust decision 727 already owns. Building a panel first risks a second reader to rework.
Constraint to record: when built, the dashboard source is the watcher's `status --json` output (or whatever 727 replaces it with), never raw `dispatch.json`, and never live GitHub reads from the observer. Backlog-waiting needs a separate decision.
Runner-up B was right that `status --json` is cheap and gives a unique health signal.
What flips it: (1) 727 concludes without a shared store, then do B; (2) the first live watcher run shows operators cannot tell a stalled watcher, then do B early; (3) owner asks for the backlog line, then E needs its own credential decision.

## Consequences
**(a) Issue 409 text.** Item 9: mark "deferred to the 727 architecture work; source, if shown, is `issue-watch status --json`; backlog-waiting is a separate GitHub-read decision". Fix the diagram arrow and the #394 sentence per pr-591-relevance.md. No acceptance criterion changes.
**(b) Related issues.** #706 item 7: close the watcher half as deferred to 727. #727: add "watcher state source and the claim-to-worker gap" to the evaluation list. #726, #604 (remote fleet: per-login, per-host state will need the cross-host join), #339, #534, #423, Coder#477: no change. #716 (coordinator follow-ups): the gap before `worker-start` is a coordinator duty, so the coordinator should report it in chat until a dashboard source exists. #717 (watcher follow-ups): add the same note. #718: unaffected (parked).
**(c) Broader context.** `docs/designs/issue-watcher.md` naming a "TUI dashboard" as an approval surface is now consistent with the 2026-11-22 owner ruling; update 409's Out of Scope text under item 2, not here.
**(d) Next action.** Agent (the coordinator): after the owner's go, post the item 9 wording to #409 and one line to #727. Nothing to build.
