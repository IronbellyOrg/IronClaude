VERDICT: PASS
#809: PASS (no blocking defect; 3 notes)
#810: PASS (no blocking defect; 1 note)
#811: PASS (no blocking defect; 3 notes)

Checked on master f2894fc44 (git HEAD matches the findings). Read-only: `gh issue view` and `gh pr view` against IronbellyOrg/IronClaude only; scratch copies of issue JSON went to /tmp, nothing else was written.

What I checked, with the result:

Structure. All three files have the seven required headings in the required order, with no placeholders. Each ends with a concrete suggested action, a priority, and complexity plus size.

Absence claims, each grepped over src, docs, tests (and plugins where noted):
- `would_baseline`: no hits anywhere. True.
- `sc:coordinator`: no hits in src, docs, tests or plugins, and `src/superclaude/commands` has no coordinator file. True.
- `plan_requests`, `held_incomplete`, `plan_stuck`, `plan-check`, `plan_check`: no hits. True.
- `in flight` in issue_watch and core: no hits (only the batching policy's English use). The only limits are the 24-hour day cap and one launch per sweep. True.
- `interval`, `poll_interval`, `crontab` in `src/superclaude/cli/issue_watch/*.py`: no hits. True.
- The word `wake` in `WORKER-CONTRACT.md` appears only at lines 104, 111, 197, 290, 300, all about `check --wait` and the sweep. True.

Code facts that carry the argument:
- `predicates.py:268-269` is the `approval_before_init` refusal, and `audit.py:68` has it as a closed skip reason. The test is at `tests/issue_watch/test_predicates.py:253-263`. `cycle.py:949` and `:1082` pass `store_created_at=self.doc.created_at` into `approval_of`, so the guard is live. `approval_of` takes `appr_on[-1]`, the latest approval event (predicates.py:249), which backs the value claim in #809.
- `record.py:init_state` sets `created_at=now` only when the store is created. `first_run.py` creates the store before enabling and keeps an existing store.
- `dispatch.py`: `LOOP_CAP_S=270`, `CHILD_TIMEOUT_S=255`, and the comment at 465-469 about `flock -n` skipping a tick are as quoted. `record.py:443` has `DAY_CAP_WINDOW`. The `cycle.py` status dict has the listed fields and no interval field.

Issues and PRs, live:
- #809, #810, #811, #716, #717, #770, #772, #757, #761, #812, #813, #814, #822 are OPEN. #450 is CLOSED.
- PR #686 is CLOSED unmerged (closed 2026-11-23T01:45:37Z) and its closing note names #707 as the design and #716 to #718 for the rest. PR #690 is CLOSED unmerged. PR #707 is MERGED 2026-11-20T22:09:24Z. PR #729 is MERGED 2026-11-23T01:51:59Z. All four match the findings.
- #774: item 8 and line 88 say Coder PR #526, merged 2026-11-23, "run the issue-watcher cron entry every minute", and mark the live host UNVERIFIED pending `crontab -l`. The #811 finding reports this correctly and correctly says it could not read the Coder repository. #450's closing comment (2026-11-24T13:00:43Z) says "polling every minute". Both quotes are accurate.
- #716 comment of 2026-11-24T14:23: it says not to treat #717's W2-before-C15 order as an unconditional dependency, and to reconcile C15's plan-request mode, because #690 is closed. That supports the #810 claim of a conditional dependency, not a hard one.
- #717 comment of 2026-11-24T18:12: it says to retain, amend or drop W1/W2's baseline and transport assumptions, to settle any retained W1/W2 interface with #716 first, and that W3 and W8 are "bounded candidates after scope reconciliation". All of that agrees with the actions in the three findings.
- #716 comment of 2026-11-24T20:53:53 (owner): the watcher should be purely programmatic and the question "does that trigger a skill call, or is the coordinator an agent" is open. The #810 finding quotes this accurately.

Plan-file citations (read-only under /home/coder/workspaces/IronClaude/.dev/brainstorms/20261120-pr686-unify/): `DECISIONS.md:162`, `:418`; `spec/SPEC.md:84` (D08), `:171`, `:194` (FR-04), `:200` (FR-10), `:203` (FR-13), `:226-227` (FR-24, FR-25), `:305` (SEC-16), `:442` (A4 DEFER); `debates/D15/VERDICT.md:44`; `debates/D02/VERDICT.md:67`; `debates/D01/VERDICT.md:59`. Each says what the findings say it says.

Docs: `docs/designs/issue-watcher-zero-setup-coder-handoff.md:23` has `*/5`. `docs/designs/issue-watcher-setup.md:281` and `:669` have `0 */5 * * * *`, and `:191` sizes the shadow run to 5-minute cycles. Rows R6, R17 and R21 of the hand-off doc are at lines 10-15.

Do the actions, priorities and sizes follow?
- #809, merge into #716, P3. The first half is met by `approval_before_init`. The second half needs a `/sc:coordinator` command that does not exist, and #717 itself says the `--take` check waits for it. P3 follows.
- #810, keep open with changes, P3, complex L. Nothing it extends exists, D15 A4 defers it, and #716, #717 and the owner comment leave the transport open. This follows. L is justified by the listed missing parts.
- #811, keep open with changes, P3, medium. It agrees with #717's "bounded candidate after scope reconciliation". The point that the floor must come after the live cadence is read (1 minute per Coder PR #526 against 5 minutes in the docs) follows from #774 and `dispatch.py`.

Missed or overstated conflicts: none that changes a conflict claim. The listed overlaps (#716, #770, #772, #757, #761, #774, #812 to #814, #822) are the right set. The "UNVERIFIED" tags on #761 and on whether a reset moves `created_at` are honest and not load-bearing.

Notes (do not fail):
1. #809 says `approval_before_init` "was shipped in PR #707". `git log -S` finds it first in commit 4c93b6c73, the original poller PR #447 (2026-11-08). PR #707 is the merged design, but the guard predates it. The action does not change.
2. #809 calls the dangerous case "already blocked". The guard compares the approval time with the store's creation time, not with the enable time. If a first run fails and is retried hours later (PR #759 retry, `first_run.py` keeps an existing store), an approval made in between is not baselined. This is a narrow edge and arguably a legitimate new approval, so it does not change P3 or the action, but it is worth one clause in the note posted to #716.
3. #809 complexity line is muddled: it says the `--take` part is medium and then "overall simple, S". Read as the residual after merging into #716, simple, S holds. Say so.
4. #809 does not point out that #717's own text says W1's baseline part is "independent" and that a spot check found none of the rows already covered. The finding contradicts that for the baseline half, and should say so in its Contradictions section. The recommended action already carries the correction.
5. #811 describes #757's second clock as "every 5 minutes". #757's body says the current session cron fires every 10 minutes. `WORKER-CONTRACT.md` says "at most once every 5 minutes". Neither changes the overlap claim.
6. #811 gives "medium, S in this repository" and then "medium overall", with no single overall size. Add one (S or M).
7. Line-number drift on true statements: `launch.py:36-43` (the `STAGE_OF_STATUS` table starts at about line 41), `WORKER-CONTRACT.md:292-303` (the section runs about 292 to 303, fine), and the `cycle.py` status dict is at 1464-1475. No fact is affected.
8. #450's "284 real cycles since 2026-11-23" fits either cadence, so it does not settle the cadence question. The finding is right to keep this UNVERIFIED.
