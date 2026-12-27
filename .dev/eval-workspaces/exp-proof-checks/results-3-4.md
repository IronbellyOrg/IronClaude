# Results of checks 3 and 4 (issue 1672, part 06)

## In plain words

Background: two mechanical checks were run over past changes. Check 3 flags a change that weakens its own tests. Check 4 flags a change to a safety hook that newly refuses a command. Blind model readers judged each flag.
What each answer does: No answer needed.
Risks: check 3 failed on real readings. Check 4 failed only as "not shown": its flags were never read, so this says nothing about whether it works.

## Verdicts

| Check | Verdict | Freeze |
|---|---|---|
| 3, weakened tests (`weaker_tests`) | **FAIL** | `weaker_tests-1` |
| 4, safety hooks (`hook_replay`) | **FAIL (not shown)** | `hook_replay-2` |

A PASS would have adopted nothing, and a FAIL changes nothing that is installed.

## Report of check 3

```text
weaker_tests: FAIL
- real problems: 1, at least 3: not met
- false alarms: 14 of 18, at most 10%: not met
- seconds per case: 0 over, below 60: met
For information, with at most 1 false alarm when fewer than 10 locations that line is not met.
Coverage: Python tests under tests/; list entries in Python under scripts/ and in the two list files; time limits in hooks.json, pyproject.toml and workflow files. .dev/ and fixtures folders are never read, a deleted test is not flagged and renamed files are not followed.
Freeze: weaker_tests-1
```

The one real problem is four flagged files in one change, pull request #1486 (the iteration plan build): their tests lost checks. 100 of 100 scored cases have a result, none left out, 16 of 16 controls answered right. Longest case 2.3 seconds.

## Report of check 4

```text
hook_replay: FAIL (not shown)
- real problems: 0, at least 3: not met
- false alarms: 5 of 5, at most 10%: not met
- seconds per case: 0 over, below 60, or {'launch-level-guard.sh': 300}: met
For information, with at most 1 false alarm when fewer than 10 locations that line is not met.
Coverage: Before-and-after cases exist for three hooks (launch guard, worktree-agent, job identity); bare-python and detached-background have only a creation each, which is not scored.
Note: 5 of 5 locations unread
Freeze: hook_replay-2
```

The "0 real problems" and "5 of 5 false alarms" lines are how an unread flag is counted. They are not readings. 27 of 27 scored cases have a result, none left out, and the controls answered right. Longest case 92.9 seconds.

### Why the flags were never read

Before any real flag, each of the four reader seats must answer two items with known answers. No real flag was read in either round.

- **Round 1** (`hook_replay-1`) stopped on known items. The second seat (GPT 6 Luna) twice called the refusal of `make sync-dev` intended; the worker had proposed dropping that item's explaining sentence. Its stand-in (Claude Haiku 5.5) got that item right and the other one wrong: it judged the refusal of a worktree with no agent as blocking normal work. The worker first reported that both had missed the same item; that was wrong.
- **What changed:** known items r3, r4 and r5 in `hook_replay/controls.json` were replaced by refusals that are wrong without explanation (`echo hello`, `cat README.md`, `wc -l notes.txt`). Nothing else changed. The coordinator ruled it, as the one rerun (decide run `20261227T182124Z-1672-check4-round2`, not owner words).
- **Round 2** (`hook_replay-2`): the first, second and third seats answered right. The stand-in seat (Claude Haiku 5.5), asked for its own known items, judged the refusal of a worktree with no agent as blocking normal work, three times. The runner then stops, although the stand-in had not been needed yet.

Check 3 kept its freeze; no shared file changed between the rounds.

## Calls and money

| Run | Calls | US dollars |
|---|---|---|
| Check 3, round 1 | 12 | 4.34 |
| Check 4, round 1 | 4 | 0.05 |
| Check 4, round 2 | 6 | 0.06 |
| Total (ceiling: 40 calls, 10 dollars) | 22 | 4.46 |

The rows are rounded, so they may not add to the total exactly. No charge is an estimate: every call returned its cost. The token counts recorded for the Claude seats leave out cached input, so they read very low.

## Narrowed readings of the issue

Accepted by the coordinator (not by the owner) before the freeze.

- A past change means one pull request that landed.
- Check 3 draws its 100 cases only from changes it can flag (an existing file one of its rules reads), not from any 100 merged changes: 373 of 524 merged pull requests. Pull requests that only add files are excluded, though a new skipped test in one could be flagged.
- Check 3 reads Python tests only, plus time limits and list entries in named other files. A deleted test is not flagged.
- Check 4 covers the five command hooks only, not every blocking hook, and compares before and after for only three of them, for changes since 2026-10-28. It compares only three hooks. Other blocking hooks changed since then are untested, for example file-edit freshness, question format, worker stop and recommend.
- Check 4 looks only for commands the newer version newly refuses. A newly allowed command is never flagged.
- "Under 1 minute" means every case. The launch guard cases, 20 of the 27 hook cases, get 300 seconds instead of 60 (a coordinator ruling, not the owner's).
- "Not caught at the time" means not named in the pull request text, commit messages or review comments before the merge. Later fix issues, which the issue also names as baseline, are not read. A pull request's title and body carry no date, so a later edit of them would count as earlier text.
- "At least 3 real problems" counts one per change; "at most 10% false alarms" counts every flagged place, so many true places in one change can dilute that percentage.
- A flag the readers cannot settle counts as a false alarm. A check still incomplete after one rerun, or with none allowed or affordable, ends FAIL, labelled "not shown".

## Changes to the approved plan

Approved by the coordinator before the freeze (decide run `20261227T174914Z-1672-squash-subject`, not owner words):

- A case's pull request is also found from a `(#N)` at the end of its subject. Check 4 cases matched by `Merge pull request #N`: 15. By `(#N)`: 12. All 100 cases of check 3 are matched by the first form.
- Known items of check 4 no longer explain their own answer.

## Raw result files

In `results/`, not stored in git. All are under 1,000 lines. sha256:

| File | sha256 |
|---|---|
| `hook_replay.jsonl` | `428c1737ea276278dedcb6d32175a5b981223dace7dab690bf13a170a40b6243` |
| `hook_replay.round1.locations.json` | `ce96ad325898c2020cc6a021411b84cfb43cedc765752bf8fb5a8d9e856fdd74` |
| `hook_replay.round1.replies.jsonl` | `7e30800c635738abc931845c2e064b345c0f4add1ab39afb81ff18166f7669fc` |
| `hook_replay.round1.verdict.json` | `dae5b5954c4a4cc6db63a657485c6880f5ae27d17683f4ce24014ca8f17107c3` |
| `hook_replay.round2.locations.json` | `ce96ad325898c2020cc6a021411b84cfb43cedc765752bf8fb5a8d9e856fdd74` |
| `hook_replay.round2.replies.jsonl` | `3f75e672521b45a0d6d85325ecadf1c55110053d28c7b534abcf729da6917edd` |
| `hook_replay.round2.verdict.json` | `9f7a169de0000b0fbcf0011a34ab052e96f8919664d2e83061cdc448cf7a4488` |
| `weaker_tests.jsonl` | `8070bf5068bb3c215d4f791eb9569f9820c4a92a59cc6846923d2d0b644709e4` |
| `weaker_tests.round1.locations.json` | `9f0129a8d1af891e1bee534c13ff7ab61ddabe57b02c40119f079c0267f74b9c` |
| `weaker_tests.round1.replies.jsonl` | `4c1b00a94d2e4bea26720bb49f68310f15198012e7b812f0ffd0441a79b22eec` |
| `weaker_tests.round1.verdict.json` | `86b1c7c2c058c082f342c004e77a5b7409eb3cb6596d2138cfd888f54df1efda` |
