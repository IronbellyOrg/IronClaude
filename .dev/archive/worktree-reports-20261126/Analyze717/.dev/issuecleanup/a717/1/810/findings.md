# Findings for issue 810 (W2: One plan request from the poll after one quiet hour)

Checked on master f2894fc44f6e68a7dd6a78c75f59683cb0b5acb9, 2026-11-24. Issue state: OPEN. Parent: umbrella #717.

## Relevancy

The need as written is not buildable on master, because every piece it extends is absent, and the question of who plans was reopened by the owner.

- No plan check, no hold state, no wake file, no plan request. `grep` over `src/superclaude/cli/issue_watch/*.py` for `plan_requests`, `held_incomplete`, `plan_stuck`, `plan-check` finds nothing; the only "plan" words are comments and the stage names in `src/superclaude/cli/issue_watch/launch.py:36-43` (a Plan Status claims a plan-stage session, `launch.py:115-125`). The reasons table (`audit.py:51-68`) has no `plan_stuck`.
- No in-flight count of the kind S05-F21 describes: `record.py` has only the 24-hour day cap (`record.py:443`, `:690-699`); the dispatcher stops after one launch per sweep (`dispatch.py:478-489`). UNVERIFIED: whether any other in-flight limit exists outside `issue_watch/`.
- The code that carried this (wake file, one-hour plan request, `plan_stuck`) was in PR #686, CLOSED unmerged; PR #690 (the issue-plan mode the coordinator would run) is CLOSED unmerged. PR #729 (merged 2026-11-23T01:51:59Z) records that the merged watcher (PR #707) is the design.
- Today a person (or the Status field) starts the plan stage: Status Plan runs `/sc:workflow` per `src/superclaude/core/WORKER-CONTRACT.md:297`. Nothing starts planning on a timer.
- The owner's comment on #716 (2026-11-24T20:53:53Z) says the watcher "should be purely on the programmatic side", throwing the information the coordinator needs at it, and asks whether that triggers a skill call or the coordinator is an agent. That is the same watcher-to-coordinator question W2 depends on and it is unanswered.

## Value

- If built: an issue stuck without a plan for an hour would reach the coordinator without a person noticing. That removes one manual watch step (the kind of step #777 wants mapped).
- What depends on it: C15 in #716 (the coordinator side) reads the item W2 would write; the umbrella review (#717, "How the items relate", point 1) says to fix the item format in W2 first.
- Without it: nothing breaks. A person moves the issue to the Plan status; no data is lost. The plan-then-approve ordering trap (a body edit after approval voids it, `spec/SPEC.md:194` FR-04) stays a person's duty.

## Contradictions

- `debates/D15/VERDICT.md:44` (`/home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/debates/D15/VERDICT.md`): row A4, "Plan request after one hour": Defer; "Not built now; if built, ids only and after D07 settles who plans". `spec/SPEC.md:442` repeats it: A4 DEFER. W2 asks to build it now; the condition (D07, who plans) is recorded as settled only for some cases (the issue itself says "settled for ..."). The coordinator issue's review (2026-11-24T14:23, step 1) says C15's plan-request mode must be reconciled because PR #690 is closed as not planned.
- `DECISIONS.md:418` and `spec/SPEC.md:203` (FR-13; SEC-16 at `:305` adds that no GitHub text reaches a prompt, typed line, subject or argv): wake items carry `repo`, `number`, `url` only. W2's own text already keeps that (ids only); the contradiction is with the 655 wording S01-F16 (a title), which the item correctly rejects.
- `spec/SPEC.md:84` and `:203`: FR-13 says the poll writes wakes as part of the PR 686 adaptation (stage S11). That adaptation was never built (PR 686 closed), so W2 would need to build the whole wake transport, not one item. That is a new architecture decision, not a small feature.
- `src/superclaude/core/WORKER-CONTRACT.md:292-303`: the coordinator adopts claims from `dispatch.json` and the issue folder; no wake file is read anywhere in the contract (grep `wake` shows only the `check --wait` meaning at lines 104, 111, 197, 290, 300).

## Conflicts with other open issues

- #716 (C15, plan request handling): a conditional dependency, only for requirements the owner retains. The two share one item format that does not exist. #716's 2026-11-24T14:23 review says not to treat W2-before-C15 as an unconditional dependency because the owner baseline (PR #729) rejected the old wake transport as adopted design, and #717's 2026-11-24T18:12 review says "retain, amend or drop" W2's transport assumptions. Dropping W2 is therefore a live option next to the suggested action.
- #770 (the watcher hands each claim to the coordinator, results come back): overlap. Both need a watcher-to-coordinator channel; building W2's wake file separately would create a second channel. Settle one transport first.
- #772 (stage flow through the watcher: Research, Spec, Plan, Debug): overlap on who moves an issue into the Plan stage; an automatic plan request after a quiet hour is another route into it.
- #757 (coordinator sweep outside the session, wake on change): related; a model-free scheduled check that wakes the coordinator only on change is a possible transport for this wake.
- #761 (potential gaps in watcher and coordinator): related, may already ask whether the plan hold is still wanted (UNVERIFIED: not read in full).

## Recommended priority

P3: nothing breaks without it, the owner deferred the feature (D15 A4), and it cannot start before the watcher-to-coordinator transport (#770, #716) is decided.

## Recommended complexity and size

complex, L: it needs a wake transport, a quiet-time clock stored per issue, a plan check, an in-flight count and a new audit reason, plus a matching coordinator consumer, none of which exist on master.

## Suggested action

keep open with changes: re-scope W2 so it is built only after #770 and #716 settle the watcher-to-coordinator channel, rewrite its acceptance on top of that channel (the Status-based plan stage, not the PR 686 hold state), and mark the old S03/S05/S10/S14 rows as "not adopted" unless the owner re-adopts the one-hour plan request. The owner decides.
