# Self-review of the merged fix proposal for issue 1399 (troubleshoot-analyst, lens self-review; persisted by the parent on receipt)

Reviewed file: /home/coder/workspaces/worktrees/IronClaude/issue-1399/.dev/troubleshoot/deployment-issue-1399-coordinator-restart-20261215150125/adversarial/merged-output.md

**Verdict: FAIL.** There are 5 BLOCKING findings and 5 MINOR ones. (Outcome mapping for Wave 4: FAIL with a documented blocker.)

The merged text is an honest, well-sourced proposal and it states most of its own gaps. But its central promise (only one creation, ever) has a hole, and its "done when" check does not match the owner's acceptance.

## Findings

**B1 (BLOCKING): the one-creation gate misses the second launch path.**
- The merged text says "Only `create` may run P1 or P2" (line 24). It also says the paired change replaces `coordinator-ensure:117-157`.
- The reviewer read the script. P2 is the `orca worktree create ... --agent claude --prompt` call at `/usr/local/bin/coordinator-ensure:102`. It sits in the block at `:81-109`, before the early checks at `:113` and before the replaced range. `producers.md` row P2 confirms the line.
- When `coord_row` finds no Coordinator worktree, the script creates a worktree and a new Claude session with no record, no marker and no verb call.
- A workspace with a standing record whose Coordinator worktree has gone missing therefore gets a second creation. That breaks the limit of 1 that REQ-1399004 asks for.
- If corrected: the paired change must also consult the verb before `:102`, or the text must say P2 stays ungated. Add a test for it.

**B2 (BLOCKING): the owner check does not match the owner's acceptance or the proposal's own scope.**
- The check at merged lines 76-77 says "exactly one coordinator terminal". Line 32 says closing extra tabs "stays a person's step, so a stock of old tabs still replays". The log shows 22 connected terminals on 2026-12-14. As written, the check cannot pass on the owner's workspace without a manual step the check does not name.
- The check also leaves out "owning all worktrees and everything consolidated under its run" (the owner's acceptance, REQ-1399003). The ownership section discloses that this is a separate card, but "done when" can still be reported as met while the owner's acceptance fails, and no open decision asks the owner to accept that narrowing.
- Line 30 asserts "the first record is 2471fb62". With many replayed tabs the verb answers `ambiguous`, and "a person names one once". No set-record command is defined; only a clear command exists (line 21).
- If corrected: make the person's tab-closing step an explicit precondition. Add a set-record command, or say how 2471fb62 gets recorded. List the narrowed acceptance as an owner decision.

**B3 (BLOCKING): there is no stated way to know that "the standing session is connected".**
- The `keep` and `wait` answers depend on matching the recorded session id to a connected terminal. The text forbids deriving the record from ccsession tab records (merged line 15).
- The only terminal-to-session link the reviewer found is the tab record. Its line 3 is the terminal handle (`src/superclaude/skills/ccsession-tag/ccsession:791` and `:824`). No session-id field in the terminal list was found in the evidence folder (not a proof of absence).
- This input is not in the "Unverified inputs" list (merged lines 107-113).
- If corrected: state the matching rule and mark it unverified. Otherwise `keep` can only mean "some Claude terminal is connected", which is the 2026-12-13 weakness. Add a test.

**B4 (BLOCKING): the fail-closed rule on a missing verb has no test.**
- The Coder script obeys the missing-verb and non-zero-exit rule, and that script is outside this repo. The test plan puts all tests in `tests/cli/` (merged lines 74 and 37), which cannot exercise the script.
- Only "an unparseable Orca answer yields no launch" is listed. That tests the verb, not the script.
- This is the one place that actually enforces the fix. The text names no Coder-side test, no stub-verb shell test and no deploy order.
- If corrected: name a shell-level test in the Coder repo, or list it as an open follow-up.

**B5 (BLOCKING): the 2026-12-13 test does not reproduce 2026-12-13.**
- The listed test is "nothing connected, a record present, 30 old tab records present gives `wait`" (merged line 71).
- On 2026-12-13 no record existed. The script launched after the 600 s wait (log line 369 at 20:40:02Z, per `producers.md` row P1).
- The real shape is "no record, nothing connected, saved evidence present". That is the CH-01 block, and it is not in the test list. A regression that removed CH-01 would pass the listed test.
- Also untested: the marker being written before the launch, a failed launch keeping the marker spent, a failed identity check giving `ambiguous`, the extras report, and the clear command.
- "Create once, then `wait`" has no defined expected answer: there is no record until a session is seen connected, and the text leaves `wait` or `ambiguous` open (merged lines 117-118).
- If corrected: add those cases and fix the expected answer.

**M1 (MINOR): the `:113` early return is never discussed.**
- `coordinator-ensure:113` calls `bad` and returns when the Coordinator worktree is not on `refs/heads/Coordinator`. The verb is not reached. This is real: `/home/coder/.aidev/logs/coordinator-ensure.log` shows `FAIL orchestrator-sandbox ... ironbelly/Coordinator, not Coordinator (Orca renamed it)` every 5 minutes from 2026-12-13T11:05Z, and tier1-observation.md O11 shows it still running at 2026-12-15T14:55Z, exit code 1 each run.
- It is safe: nothing launches and nothing is recorded; it does not hit the owner's IronClaude Coordinator worktree, whose HEAD is `refs/heads/Coordinator`.
- If corrected: state that `:113` stays upstream of the verb and that the exit 1 there is unchanged.

**M2 (MINOR): the exit-code contract is incomplete.** No mapping from the answers to the script exit status is given (the script header says 0 for fine or left alone and 1 for a project failed). Line 27 says a missing verb or non-zero exit means no launch; line 59 says exit 1 must stay meaningful; `merge-log.md` N-3 flags the conflict, but it is missing from the merged text's open list.

**M3 (MINOR): the replacement drops two safeguards without saying so.** The 600 s grace (`:128-143`) and the re-read of the terminal list right before the launch (`:144-153`) disappear with `:117-157`; the text does not say whether the verb keeps either. The lock claim is verified: `/usr/local/bin/aidev-startup:188` defines the lock, `:191` is the cron line under `flock -n`, and `:198` is the boot run under the same lock; that lock covers only those two entry points, not a hand run or a person-run clear command.

**M4 (MINOR): REQ-1399005 is not named as out of scope or open.** The sub-issues Coder 516, 531 and 552 and their joint closure are not mentioned; only 531 and 552 appear, in a re-frame note at merged line 132, and 516 does not appear. How one branch fixes three issues in the Coder repo is not addressed.

**M5 (MINOR): two citations are loose.** `ccsession:734-772` should be `:744-773` for the prune function. `WORKER-CONTRACT.md:447` and `:453` do not state "one agent per worktree" literally (line 447 says the worktree is "never left without one or used by anyone else"; line 453 says "The only agent allowed is the claim session."). The other citations read match: `coordinator-ensure:65, :125, :155, :156`, `ccsession-orca:164-190`, `net.py:44`, `sweep-engine.md:125,149`, and `WORKER-CONTRACT.md:103, :330, :463`.

## The four answers

1. **Tests.** Partly. The answer-by-answer fake-Orca tests would fail if an answer broke. The 2026-12-13 test has the wrong shape (B5). The one-creation limit is covered only by "create once, then `wait`", whose expected answer is undefined. The missing-verb case is not covered (B4). The unparseable-answer case is covered at the verb level.
2. **Edge cases.** First run on an existing workspace: handled by the CH-01 block, but the record never gets set without a "name one" command (B2). Stale record: handled by the clear command and the alert bound, an open owner decision. Several candidates: `ambiguous` plus the identity check. Failed launch: the marker stays spent, an open owner decision. Overlapping boot and cron runs: safe because both are under the same lock, with the hand-run gap (M3). Early return at `:113`: not discussed (M1). Exit codes: unspecified (M2). Also found: the P2 gap (B1).
3. **Requirements.** REQ-1399001: partly satisfied. REQ-1399002: partly satisfied (resume is not performed by the fix, and that is disclosed; ownership and consolidation go to a separate card, also disclosed; the P2 gap affects the "no new session" part). REQ-1399003 (owner's acceptance): not satisfied as designed (B2). REQ-1399004 (existing coordinator resumed, at most one created and reused): partly satisfied (the P2 gap B1 and the missing session match B3 weaken it; reuse means resume, which is not attempted). REQ-1399005 (Coder sub-issues linked and closed together): not addressed and not named (M4).
4. **Follow-up.** The merged text names the owner decisions (alert bound, failed-launch marker, L3, the headless-workspace trade-off) and the unverified inputs (resume by id, tab visibility, restore trigger, the pending tasklist rows), the paired Coder change and the manual tab closing. It does not name: the acceptance narrowing (B2); the set-record command; Coder-side tests and deploy order; the Coder sub-issue linkage; the session-matching rule; the P2 path. Filing the ownership card is implied but not stated as a to-do.

## Self-Audit (by the reviewer)
- Read in full or in part: the merged text, issue-summary.md, refactor-plan.md and merge-log.md; `/usr/local/bin/coordinator-ensure` in full; `/usr/local/bin/aidev-startup:170-219`; the cited lines of ccsession, ccsession-orca, net.py, sweep-engine.md and WORKER-CONTRACT.md; the coordinator-ensure log lines for the `orchestrator-sandbox` failure and the IronClaude warnings; the Coordinator worktree's HEAD file; producers.md rows P1 and P2.
- Not checked: the advocate-reported 301 saved files and 206 tab records (the parent's addendum later counted 207 output lines for the folder); the cites to relay.py and ledger.py; the probe files; Orca terminal-list fields (no live Orca access); the Coder repo; debate-transcript.md, base-selection.md and the three variant files (read only through grep matches). Nothing was executed.
