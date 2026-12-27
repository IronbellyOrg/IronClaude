# Readiness-verdict experiment (issue 1668): result

## In plain words

Background: the experiment was meant to test whether waiting longer for the two automatic reviewers would mark fewer pull requests ready too early. It stopped before the new script was built, so this was not tested.
What each answer does: No answer needed. The result is FAIL and nothing in the live workflow changes.
Risks: the history on GitHub does not show everything, so the replay of today's flow (A) is an approximation.

FAIL

The first pass line cannot be met. In the 40 drawn commits A was wrong 1 time(s); the new script (B) needs at least 5 fewer wrong readies than A.
The coordinator ended the experiment on 2026-12-27 (decide run 20261227T135506Z-1668-pass-line). B and parts 04 to 06 were not built.

Wrong means a reviewer bot reported a Medium-or-higher comment on that commit within 24 hours after today's flow would have marked it ready. These are reported findings, not confirmed defects.

## Pass lines

| Line | Result |
|---|---|
| B's wrong readies at most half of A's and at least 5 fewer | not met: A has 1, so 5 fewer is impossible |
| no wrong ready by B where A was right | not measured: the script was not built |
| at most 2 of 40 held back wrongly | not measured: the script was not built |
| median added wait at most 10 minutes | not measured: the script was not built |
| no commit held without end | not measured: the script was not built |
| report check agrees with readers on at least 19 of 20 | not measured: the report check was not built |
| report check accepts no unfinished report | not measured: the report check was not built |

## Numbers per arm

- A, 40 drawn: says ready 40, late review 10, wrong 1.
- A, 4 extra rows (count toward no line): says ready 4, late review 3, wrong 0. No eligible commit in pull request 1596.
- A wrong from a reviewer still unanswered at tA, in the 40: 0.
- B: not built, no numbers.
- Over all 859 eligible commits outside the extra pull requests, information only: 155 late reviews, A wrong 17, of those 8 from a silent reviewer. A draw of 40 is expected to hold about 1.
- Spread: none, each case is replayed once and the replay is deterministic. Two draws gave the same bytes.
- Tokens in and out: 0 and 0, the experiment made no model call. Agent sessions that wrote the code are not counted.
- Wall time: 3 s to replay the census and measure the cases. Collection time was not measured.

## Limits

- Facts that live only in run logs are taken as none outstanding.
- Checks count as green when the last check run the commit ever got had finished, reruns included. A rerun therefore moves the ready moment later and could hide a finding that arrived before it. How many commits this touches was not measured.

## The 40 cases

| Pull request | Commit | tA | A says ready | Late review | Medium or higher after tA | A wrong |
|---|---|---|---|---|---|---|
| 1181 | 39780276fa | 2026-12-03T23:43:35Z | yes | no | 0 | no |
| 1227 | 4871858700 | 2026-11-26T04:02:24Z | yes | no | 0 | no |
| 858 | cca930693c | 2026-11-26T05:12:02Z | yes | no | 0 | no |
| 948 | 12e4406927 | 2026-11-30T13:19:00Z | yes | no | 0 | no |
| 1570 | cb5c924f5b | 2026-12-21T02:52:29Z | yes | yes | 0 | no |
| 1028 | 71d1943012 | 2026-12-01T15:31:01Z | yes | no | 0 | no |
| 1696 | d9e68be769 | 2026-12-23T14:29:32Z | yes | no | 0 | no |
| 1334 | 552785b2b2 | 2026-12-12T22:59:14Z | yes | no | 0 | no |
| 1540 | 71a0ad6d28 | 2026-12-17T10:22:15Z | yes | no | 0 | no |
| 342 | 72a1bbc5e5 | 2026-11-02T05:50:41Z | yes | yes | 0 | no |
| 1439 | 958c38e7b9 | 2026-12-17T21:36:39Z | yes | no | 0 | no |
| 511 | 8e86b21a7e | 2026-11-11T23:32:35Z | yes | no | 0 | no |
| 1300 | d75ad31677 | 2026-12-11T15:41:36Z | yes | no | 0 | no |
| 411 | 7c49d64ab2 | 2026-11-06T21:33:55Z | yes | no | 0 | no |
| 964 | 6eb75a0fd3 | 2026-12-01T01:07:08Z | yes | no | 0 | no |
| 940 | a15185b894 | 2026-11-29T18:59:54Z | yes | no | 0 | no |
| 486 | db33826ec1 | 2026-11-10T03:51:14Z | yes | no | 0 | no |
| 1059 | 45d58e5c55 | 2026-12-02T13:15:26Z | yes | no | 0 | no |
| 626 | 8d3af7eef1 | 2026-11-17T22:52:37Z | yes | no | 0 | no |
| 969 | f32de86a2f | 2026-12-01T04:41:25Z | yes | no | 0 | no |
| 1752 | 9f7fb8aca4 | 2026-12-24T22:04:02Z | yes | no | 0 | no |
| 1405 | 14bf5bd160 | 2026-12-15T21:24:58Z | yes | no | 0 | no |
| 630 | 4c8eba6328 | 2026-11-18T00:32:54Z | yes | no | 0 | no |
| 1467 | 5fc9b24218 | 2026-12-18T04:08:38Z | yes | no | 0 | no |
| 756 | 485d691b73 | 2026-11-24T14:06:32Z | yes | yes | 0 | no |
| 1445 | 44abcacfcd | 2026-12-18T03:29:20Z | yes | no | 0 | no |
| 664 | ffb3786305 | 2026-11-18T17:28:51Z | yes | no | 0 | no |
| 1340 | 7297bea9f6 | 2026-12-13T05:09:41Z | yes | no | 0 | no |
| 894 | 6b3bc60aea | 2026-11-26T18:26:17Z | yes | no | 0 | no |
| 988 | d9ada94505 | 2026-12-01T07:09:52Z | yes | no | 0 | no |
| 1540 | c329869e64 | 2026-12-02T00:59:35Z | yes | no | 0 | no |
| 1584 | 6bd50ed65d | 2026-12-22T00:33:07Z | yes | yes | 0 | no |
| 1405 | 26b56a45a0 | 2026-12-15T21:53:03Z | yes | yes | 0 | no |
| 854 | e5886e399f | 2026-11-25T21:27:42Z | yes | no | 0 | no |
| 1058 | b5af2b68a3 | 2026-12-02T06:03:45Z | yes | no | 0 | no |
| 629 | 11f4149853 | 2026-11-18T00:21:55Z | yes | yes | 0 | no |
| 683 | cb4c67e9de | 2026-11-20T00:12:18Z | yes | yes | 0 | no |
| 1406 | e1a54ad44d | 2026-12-15T22:57:58Z | yes | yes | 0 | no |
| 1355 | 84b378bf25 | 2026-12-14T14:37:40Z | yes | yes | 0 | no |
| 1107 | c903d0f80b | 2026-12-03T15:08:19Z | yes | yes | 1 | yes |

## Extra rows

| Pull request | Commit | tA | A says ready | Late review | Medium or higher after tA | A wrong |
|---|---|---|---|---|---|---|
| 1601 | 72a4d61071 | 2026-12-22T14:49:45Z | yes | yes | 0 | no |
| 1601 | cecaf55b3a | 2026-12-22T05:48:43Z | yes | yes | 0 | no |
| 1607 | 2339a2bca5 | 2026-12-22T10:10:37Z | yes | yes | 0 | no |
| 1607 | d1ad9a7296 | 2026-12-22T09:50:50Z | yes | no | 0 | no |

## Early stop (part 02)

- 8 qualifying commits, 5 needed to continue.
- Of them: 8 with a written severity label, 8 within the new script's waiting limit, 7 within today's after-ready check, 1 merged first.
- Three of them (pull requests 1012, 1068 and 1070) depend on one reading of the frozen rules: a review requested after the 600-second wait ended is not waited on. Read the other way 5 remain. That variant was not replayed.

## Left out, with reasons

- a bot thread never got a reply: 272
- held: 13
- not green: 385
- not green and replied before the next push: 1051
- outside the window: 11
- dropped (replaced or merged before ready, still counted in the early stop): 371
- not read: nothing
- The first collection pass stopped at the GitHub hourly limit; the missing pull requests and dates were collected again.

## Never answered

428 commit and reviewer pairs had a started review with no answer within 24 hours (204 Augment, 224 Codex), 479 unanswered requests in all. Each pair is a row of `draw/cases.json` that lists them. They were not run through B.

## Hashes

`freeze.json` lists the rules, the replay, the draw script and the eligible list; `manifest.py check` passes. No scored run took place, and no scorer was built.
