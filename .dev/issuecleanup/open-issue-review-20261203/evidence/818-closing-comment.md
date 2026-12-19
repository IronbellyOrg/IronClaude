Evidence for the close of #818 (gathered 2026-12-03)

Checked against `origin/integration` at commit `36b2f9e068009793966e433c735665c9ebf93c34` (fetched 2026-12-03). The issue was closed on the owner's acceptance of the live-test record as it stands, with the live-evidence requirement overridden for the three unobserved rows. This comment lists what the merged work proves and what it does not.

## Merged work

All three pull requests are merged into `integration` on `IronbellyOrg/IronClaude`. The checks listed are those on each pull request's head commit, read with `gh pr view N --json mergeCommit,mergedAt,statusCheckRollup`. All six checks passed on all three: Test on Python 3.10, Swarm imm acceptance lane, Swarm inv acceptance lane, Lint Plugin Sync and Dependency Checks, SuperClaude Doctor Check, Test Summary.

| PR | What it delivered | Merge commit | Merged (UTC) | Head commit checked | Checks |
|---|---|---|---|---|---|
| 1016 | Brainstorm and design notes for the permission-mode record and the second-approver rule (files only under `.dev/brainstorms/`). No code, test or record change. | `2869ba66f7e78dd8594a8a69d738066697b4d5b5` | 2026-12-01 11:42 | `b5ca0343a30c34148e6bca4e3ce4521325ff58b1` | 6 of 6 SUCCESS |
| 1027 | Dropped the second-approver rule (removed the sentence "Do not add a second approver before FU-6" and the "Before a second approver" wording of the FU-6 row) and added the permission-mode record rules to `docs/designs/issue-watcher-setup.md`, `docs/designs/issue-watcher.md` and `docs/designs/issue-pipeline-fu1.md`. | `51fc6270156bf7cb090c991ecc562a51bb6bcb80` | 2026-12-01 21:11 | `f5160958349c31ba084ba5a637d5815cbb8ffb28` | 6 of 6 SUCCESS |
| 1061 | Added the partial live-test record `docs/designs/issue-watcher-live-test.md` with the permission-mode table (worker observed, claim hand, claim poll and coordinator unobserved with what was tried). Four review fixes and the owner decision d7 (the coordinator amends the issue text) went in before the merge. | `e7f7f4635d25f5922cd2def0d0bc979795e78b16` | 2026-12-02 16:41 | `f8aee24e3c710eb5a060d25419d8143619cce6b0` | 6 of 6 SUCCESS |

No other merged pull request that delivers this issue's own scope was found by the commit search `git log origin/integration --grep='#818\|issue 818\|PR 1061'`; it returns only the commits inside PR 1027 and PR 1061 and the merge commits of 1016, 1027 and 1061. Later commits on the same record file (`031198561` and `7396e53d2`, 2026-12-02) belong to issue 819 (retry live test); they append sections and do not change the permission-mode table.

## Criteria

The issue's Done-when, as amended on 2026-12-02 on the owner's typed instruction: "`docs/designs/issue-watcher-live-test.md` names the observed permission mode of the launched sessions (the claim hand, claim poll, worker and coordinator rows, each observed or marked unobserved with what was tried). The second-approver half of this item is dropped by the owner's decision of 2026-12-01 and needs no code."

| Done-when item | Proof | Status |
|---|---|---|
| The record file exists and has a row for each of the claim hand, claim poll, worker and coordinator kinds | `git show origin/integration:docs/designs/issue-watcher-live-test.md` shows the table "Permission-mode table" with four rows: worker (hand), claim (hand), claim (poll), coordinator (hand). Added by PR 1061 (merge commit `e7f7f4635d25f5922cd2def0d0bc979795e78b16`). | Met |
| Each row is observed or marked unobserved with what was tried | Worker row: observed, verdict `bypass (at launch)`. The other three rows: verdict `unobserved`, each with a "Tried:" and "Would observe:" text (see "Live record"). | Met as worded; three rows unobserved |
| The second-approver half is dropped, no code needed | PR 1027 (merge commit `51fc6270156bf7cb090c991ecc562a51bb6bcb80`, 2026-12-01) removed the sentence from the runbook. `git diff -U0 2869ba66f 51fc62701 -- docs/designs/issue-watcher-setup.md` shows the removed line "Do not add a second approver before FU-6. Per-actor permission checks inside the launched session are not built." and the FU-6 row wording "Before a second approver". The search on `origin/integration` for the text in the runbook is empty (command below). The record itself states the drop in its section "Second-approver gate: dropped by owner decision". | Met |

Exact search commands for the second-approver text, run from a checkout after `git fetch origin`:

```text
git grep -n -i -e "second approver" -e "second-approver" -e "second_approver" origin/integration -- docs/designs/issue-watcher-setup.md
git grep -n -i -e "second approver" -e "second-approver" -e "second_approver" origin/integration -- docs/designs/issue-watcher.md
```

Both print nothing (exit code 1, no match). The same search over all of `docs/designs` finds only the record file `docs/designs/issue-watcher-live-test.md` (lines 87, 89 and 93), where the text states that the gate was dropped. A wider search for `FU-6` in the runbook finds one line, the follow-up row `| FU-6 | Per-actor permission checks in the launched session | After #722 gives agents their own login |` (line 799 of `docs/designs/issue-watcher-setup.md`); it no longer ties FU-6 to a second approver.

Scope note: the issue body also copies the text of W11 to W15. Those are tracked by their own issues (819, closed 2026-12-03, and 820, 821, 822, 823), not by this one.

## Live record

The table below is copied as recorded in `docs/designs/issue-watcher-live-test.md` on `origin/integration` at `36b2f9e068009793966e433c735665c9ebf93c34` (the table is unchanged since PR 1061; the process read was taken from read-only observation on 2026-12-02 at about 06:05 UTC; versions read then: Orca CLI 1.4.245-aidev02.5fa1a6608658, agent CLI 2.1.334). The record states: "No row is a pass for the gate of section 14.2." The seven fields of runbook section 14.1.2 are: kind, session id, timestamp, launch method, evidence reference, acceptance reference, verdict.

| Session kind | Session id | Timestamp | Launch method | Evidence reference (what was observed or tried) | Acceptance reference | Verdict |
|---|---|---|---|---|---|---|
| `worker` | unavailable | 2026-11-17, date only; time and timezone not recorded | `hand` | Observed: the argv held `--dangerously-skip-permissions` and `--allowedTools=Grep` and a `--settings` value (elided), quoted from the `RECORDED: a` line (line 152) of `docs/designs/issue-pipeline-fu1.md` | none recorded | `bypass (at launch)` |
| `claim` | unavailable | 2026-12-02T06:07:57Z | `hand` | Tried: counts only of live agent process argv lines holding the launch marker `[sc-launch:v1:` and of lines holding `launch-prompt.md and follow it`, and `orca terminal list --json` (carries no process id). No test launch was made, so no argv of a test hand launch was read. Would observe: the filtered read of the new process within seconds of a hand launch of the test, tied to the terminal handle in the launch reply | none | `unobserved` |
| `claim` | unavailable | not applicable, the row cannot exist yet | `poll` | Tried: nothing, because the watcher's first real poll launch has not happened. Would observe: the filtered read of the new process within seconds of that first launch, tied to its terminal handle | none | `unobserved` |
| `coordinator` | unavailable | 2026-12-02T06:08:25Z | `hand` | Tried: a count of live processes whose folder is the Coordinator worktree (8) and of terminals whose title starts with `COORD-` (2); nothing ties any process to `COORD-<RepoName>`. Would observe: the filtered read of the process whose terminal title is `COORD-IronClaude-...`, tied by a demonstrated process-to-terminal link (a terminal record that carries a pid, or a read at the moment the coordinator is started) | none | `unobserved` |

Other content of the record that bears on the permission question (all quoted or summarised from the same file):

- Six live claim-launcher sessions (marker `[sc-launch:v1:`) were counted at 06:07:57Z; each carried `--dangerously-skip-permissions` twice and no other mode token. The record does not count this as a claim row, because it does not demonstrate whether any of them is a `hand` or a `poll` launch. It leaves that to the owner and the coordinator.
- A second process read at 2026-12-02T06:10:18Z (27 processes: 0 with no bypass flag, 12 with it once, 15 with it two or more times) is filed under "Context observations (not live-test rows)" and is not used as a verdict.
- "Launch code that sets the argv": `launch_argv` in `src/superclaude/cli/issue_watch/launch.py` builds a 12-element argv with no permission flag, and the claim launcher in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` also adds none. The record says this is mechanism, not a verdict source; the mode of a poll launch comes from Orca's agent command, its environment and settings.

## Tests

Pinned by tests: no test pins the permission-mode table or its wording. `git grep -n "permission mode" origin/integration -- tests` finds only unrelated hits (terminal fixtures and the issue-estimate and issue-worker tests). The one test that reads the live-test record is `tests/issue_watch/test_auto_retry_gate.py` (it requires recorded PASS lines for steps U1, U2 and U9 before the retry gate may be switched on, and it is about issue 819's retry gate, not about permission modes). The launch argv with no permission flag is pinned by `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` (threat T10), as named in the earlier accuracy check; this agent did not re-read those two files line by line, so the line numbers are not repeated here (UNVERIFIED as to exact lines).

Fresh run, done 2026-12-03 on an extracted copy of `origin/integration` at `36b2f9e068009793966e433c735665c9ebf93c34` (no git worktree, no change to the repository; `uv.lock` is not tracked, so the run was not frozen):

```text
git archive origin/integration | tar -x -C <scratch dir>
uv run pytest tests/issue_watch -q -p no:cacheprovider
```

Result: 3769 passed in 42.95 seconds, exit code 0, no failures, no errors, no skips reported in the summary line.

CI on the head commit of each of the three pull requests passed all six checks (see "Merged work").

## Not observed

These are NOT proven by the merged work and were accepted as unobserved by the owner at the close:

- The claim `hand` row: no test hand launch was made and no argv of one was read. Needed: a filtered read of the new process within seconds of a hand launch, tied to the terminal handle in the launch reply.
- The claim `poll` row: the watcher's first real poll cycle has not happened, so the row cannot exist yet. Needed: a read of the process the first real poll launch starts.
- The coordinator row: nothing demonstrated a link between a process and the `COORD-<RepoName>` terminal. Needed: a terminal record that carries a pid, or a read at the moment the coordinator is started.
- The live test of runbook section 14.1 (`docs/designs/issue-watcher-setup.md`, section 14.1, line 673) has NOT been run, so the gates of sections 8.5 and 14.2 stay closed and the record passes none of them. The record says so in its first paragraph and in its last sentence: "Until the live test is run and each kind has a `hand` row that passes the section 14.2 rule, the gates stay closed."
- Runbook section 14.2 (line 753) requires, before `enabled` becomes `true`, that each session kind has a `hand` row with verdict `default`, or `bypass (at launch)` or `other: <mode>` together with the owner's acceptance for that kind. The unobserved claim hand and coordinator rows leave that requirement open for those kinds. The poll row is not part of that condition (it stays `unobserved` until the first real cycle).
- The worker row's `bypass (at launch)` mode has no recorded owner acceptance. Its acceptance reference is "none recorded"; lines 16 to 18, 150, 152 and 163 of `docs/designs/issue-pipeline-fu1.md` name the acceptance as given in chat but do not record it. Runbook section 14.2 asks for the owner's acceptance for that kind, recorded in that file. The close of #818 does not record it either. The runbook also notes an owner acceptance of 2026-11-14 that names only the first test session and is "not assumed to cover" the worker.
- The in-session indicator of any session kind, any new worker row, whether Orca applies its own default arguments to a launched agent (runbook follow-up FU-1), and the cause of a process carrying the bypass flag twice: none was observed (record section "Not observed").
- The first real poll cycle in general. Also still proposed and awaiting the owner's acceptance: runbook risk row R19 (approval trusted by login only, section 15.1, line 772).
