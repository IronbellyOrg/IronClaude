# Findings: issue 819 (W11, one retry of an unknown launch outcome, FU-8, owner question Q2)

## Relevancy
Real as a problem, but the live evidence points at a different first step than a retry.
- Built (manual): an `unknown` outcome marks the entry `unknown`, keeping the operation id only if one was parsed (`src/superclaude/cli/issue_watch/cycle.py:1200-1204`; `record.mark_unknown` at `record.py:599`). `status` prints the full retry argv, the launch argv with `--retry-launch <id>` before `--json` (`launch.py:160-173`; `cycle.py:1446-1458`; `issue-watcher.md:748`; `setup.md:523-526`), but only when the entry has an operation id (`cycle.py:1445`). Production caller of `retry_argv`: `status_report` only (codegraph).
- Self-heal exists: an `unknown` or `launched` entry becomes `claimed` when the claim marker comment appears (`cycle.py:983-994`, T-10). A stale `unknown` older than 24 h shows in `status` (`cycle.py:1343-1357`); `reset` is the manual exit.
- Not built: any automatic retry. FU-8 "After FU-1 confirms the retry command" (`setup.md:675`, `issue-watcher.md:867`). The operation-id key paths in Orca's reply are `[PROPOSAL, UNVERIFIED]` (`launch.py:67-73`); 20 `_assumed_shape` fixtures remain (counted by the reviewer, matching the #450 closing comment).
- Live evidence (read-only, `~/.local/state/superclaude/issue-watch/IronClaude/`, checked 2026-11-24): `dispatch.json` holds two entries, issues 597 and 751, both `claimed`, `launches: 1`, `operation_id: null`. `audit.jsonl` has `launch_unknown` for 597 (2026-11-23T22:12:11Z) and 751 (22:13:13Z), then `claimed` for 751 (22:19:10Z) and 597 (22:28:06Z), and no decision with reason `launched`. So both real launches ended `unknown` with no parsed id, both sessions had in fact started, and T-10 settled them in 6 and 16 minutes with no person acting. Cycle exits in the audit: 1373 exit 0, 2 exit 6, 2 exit 7. (The "284 cycles" figure in the #450 closing comment is an earlier count; the audit grows by about 60 cycles an hour.)
- `launch.py:372-395` (`outcome_of`) returns `unknown` for an exit-0 reply with no recognised operation id, not only for a lost reply. The two live cases are therefore consistent with the assumed reply shape not matching Orca's real reply (the FU-1 problem). UNVERIFIED: Orca's real reply was not captured; this is an inference.
- PR 759 (merged, retry of first-run setup) is not W11; the backlog review on #717 says the same.
- Q2 ("accept the full-argv retry form (C20)", `issue-watcher.md:873`): the code already prints the full-argv form, so the form was in effect chosen by implementation. No recorded owner answer found. UNVERIFIED whether one exists in chat.

## Value
- Gives: an automatic retry would remove a person from a stuck `unknown` launch. In the two live cases nobody was needed and nothing went stale, and a retry would have started a second session because the first had already started. That is the item's own watch-out.
- The real value is upstream: capturing Orca's real launch reply and fixing the id parse, so that `unknown` is rare, carries an id when the reply was lost, and `status` can print a manual retry at all (it prints none with a null id).
- Depends on it: nothing; the W12 numbers (#820) are affected by the same parse problem.
- Without it: a lost-reply `unknown` with no marker waits for a person after 24 h; no live case of that has happened.
- Risk if built wrongly: a second session. UNVERIFIED that Orca's retry is idempotent.

## Contradictions
- With "never relaunches" (FR-021) and AC-9 at `docs/designs/issue-watcher.md:889` ("No automatic retry; `status` lists the full retry argv", FR-015, FR-021; `tests/issue_watch/test_cli.py:953`): an automatic retry changes them unless Orca's retry is proven idempotent. A real constraint the item itself names.
- With `docs/designs/sc-issue-claim-pipeline-flag.md:387` D9 "No automatic retry of a launch and no `--retry-launch` in version 1" ("a silent second launch is not predictable"). D9 governs the `/sc:issue` claim's own launch, not the watcher; it states the same principle, so W11 needs an explicit owner reversal for the watcher path.
- With the adopted design: the item cites unification-plan rows S11-F18, S11-F24, which PR 729 did not adopt (`.dev/releases/backlog/issue-watcher-zero-setup/design-comparison-655.md`). The requirement itself stands as FU-8, so this is a wording conflict only.
- `issue-watcher.md:41` uses "Q2" for a different decision (D2 option 3); do not confuse it with the W11 Q2 at `:873`.
- WORKER-CONTRACT.md: none found (WC-6, lines 73-75, forbids `worker-start --retry-of`, which is about coordinator Tasks, not `agent launch --retry-launch`).

## Conflicts with other open issues
- #818 (W10), W5/W6 of #717: all wait on the same live-test capture; no duplicate.
- #788 (Coordinator C7) designs the same rule for `worker-start` ("unknown outcome: ask Orca once, retry only with the same request id, escalate on the second failure"; also in #716). Different launch path, but one owner decision on Orca idempotency should serve both: overlap.
- #820 (W12): the SLO numbers depend on `launched` decisions, which the parse problem currently prevents (see #820).
- #823 (W15, real captured steps), #774 (docs refresh, which lists replacing the 20 assumed fixtures as excluded work "carried by #717") and #813 (W5): the fixture and real-reply capture duty is already assigned to #717's W4, W10, W11 and W15 (#450 closing comment). The "capture Orca's real launch reply" step must be owned by exactly one item, W11 or W15, not a new issue: overlap.
- #817 (W9) and #812 (W4): independent. #770 (watcher hands claims to the coordinator): after `claimed`, no overlap.
- #761 (gap list) and #777 (map of manual pieces): overlap in motive only.
- Checked with `gh issue list --state open`; no duplicate of W11.

## Recommended priority
P3 as written (an automatic retry nobody has needed). If the item is reframed as "capture Orca's real launch reply and fix the parse", that reframed step is P2: it affects every launch and #820.

## Recommended complexity and size
medium, M: first a live capture of a real success reply and one lost-reply/retry reply and replacement of the `_assumed_shape` fixtures; then a small cycle change plus tests; the risk is proving "exactly one session".

## Suggested action
keep open with changes: (1) lead with the finding that every real launch so far ended `unknown` with a null id and self-healed, so the first step is to capture Orca's real launch reply and fix the id parse (do not open a new issue for it: settle first whether W11 or W15 (#823) owns the fixture and real-reply capture, together with #774 and #813, so it is one item, not two); (2) state that the manual retry via `status` exists and works only when an id was parsed; (3) turn the retry into a later step, gated on proof that Orca's `--retry-launch` makes at most one session, and one chat decision (manual only, or one automatic retry) that also covers #788; (4) amend AC-9 at `docs/designs/issue-watcher.md:889` only if the automatic retry is chosen; (5) rename the unification-plan row references to FU-8. The owner decides.
