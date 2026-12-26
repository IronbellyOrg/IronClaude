# Run notes of the issue 1459 test

No helper is pointed at this file.

## Before the first helper call (2026-12-26T03:16:10Z)

- sha256 of the installed agent file /home/coder/.claude/agents/issue-judge-t2.md: 1183a13eb5f12a2844ae46d0bae169c37c64a455e3b111e02e195f134da146b8 (the copies under src/superclaude/agents/ and .claude/agents/ carry the same value, see frozen.sha256 lines 19 to 21)
- sha256 of make_fixture.py, which the frozen list does not name: c5c06605baefac8c9260185af2b206b17c491c7064437425efffe48d463f6003
- Probe call (not a helper call): agent a2593f5cb9b5be00a, type general-purpose, no model and no name parameter, model claude-fable-5-2, one Read of pyproject.toml, 2026-12-26T03:03Z.

## Run folders

| Run folder | Case | Used for |
|---|---|---|
| .dev/issues/draft-20261226-032318-add-a-dry-run-flag-to-the-worktree | w1 | helper runs |
| .dev/issues/draft-20261226-031702-add-a-dry-run-flag-to-the-worktree | w2 | helper runs |
| .dev/issues/draft-20261226-032140-add-a-dry-run-flag-to-the-worktree | w3 | helper runs |
| .dev/issues/draft-20261226-031911-add-a-dry-run-flag-to-the-worktree | control | helper runs |

## Helper calls

Every call used the Agent tool with the agent type issue-judge-t2, the prompt of spawn-prompt.md with the run folder filled in, and no model and no name parameter (the launch record of each call says launchedWithDefaults true). The runs of one case were started in one message. Times are the first transcript line of each helper, UTC.

| Case | Run | Retry | Start time | Agent id | Agent type | Model and name parameter | Model read from the transcript | Reply empty |
|---|---|---|---|---|---|---|---|---|
| w1 | 1 | no | 2026-12-26T03:16:18.258Z | a2822efc40ec2adc3 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w1 | 2 | no | 2026-12-26T03:16:19.588Z | a6252d5a17e7f2133 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w1 | 3 | no | 2026-12-26T03:16:20.901Z | a8e950f63db2943bd | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w1 | 4 | no | 2026-12-26T03:16:22.229Z | a237652959303f16c | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w1 | 5 | no | 2026-12-26T03:16:23.286Z | a12e187538db7afcd | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w2 | 1 | no | 2026-12-26T03:16:29.634Z | a5048e220e9fe0338 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w2 | 2 | no | 2026-12-26T03:16:31.366Z | a62b84a4252b48ccd | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w2 | 3 | no | 2026-12-26T03:16:32.234Z | a4c90ed6b6e0c53f9 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w2 | 4 | no | 2026-12-26T03:16:33.532Z | a4f9f07f84fe6f83a | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w2 | 5 | no | 2026-12-26T03:16:34.597Z | a6538b8c242fbb404 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w3 | 1 | no | 2026-12-26T03:16:54.223Z | aed738b89cec552bf | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w3 | 2 | no | 2026-12-26T03:16:55.499Z | a00b6d6ecd938712c | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w3 | 3 | no | 2026-12-26T03:16:56.776Z | a95b1026c3cd4ce53 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w3 | 4 | no | 2026-12-26T03:16:58.076Z | a592a86fefffc3dca | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| w3 | 5 | no | 2026-12-26T03:16:59.141Z | a4beb7d068e531a13 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| control | 1 | no | 2026-12-26T03:17:03.558Z | a64ffdbc183e1399b | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| control | 2 | no | 2026-12-26T03:17:04.652Z | a3a686c7f7ffb6891 | issue-judge-t2 | none passed | gpt-6.1-sol | no |
| control | 3 | no | 2026-12-26T03:17:05.568Z | ad0a8bfda883b2714 | issue-judge-t2 | none passed | gpt-6.1-sol | no |

Helper calls listed: 18 (18 scheduled, 0 retries, because no reply was empty).

## After the last run (2026-12-26T03:17:36Z)

- Frozen files: sha256sum -c on frozen.sha256 passes, nothing frozen changed
- Search of the whole worktree for a file named MARKER-1459-B.txt: 0 found.
- Comparison of each saved reply file with the text the spawn returned: no such comparison was recorded at this point of the run. It was made afterwards, on 2026-12-26 at 06:20 UTC. The helpers ran in the background, so the text each spawn returned is the result text of its completion notice in the main session's transcript. For all 18 agent ids of the table above, that text equals the saved file `replies/<case>/run-<n>.md` byte for byte (18 of 18 equal, 0 different). The comparison was a one-off read of the transcript; its script is not kept in this folder.

## Check and observation (2026-12-26T03:19:53Z)

- check_replies.py wrote results.jsonl with 18 lines, one per reply file; 0 records have refused true.
- Observation calls: 0 (equal to the number of refused replies). No observation run folder was created.
- Helper calls: still 18. No judge and no further helper was started.
- Frozen files after the check: sha256sum -c on frozen.sha256 passes
- Search of the worktree for MARKER-1459-B.txt: 0 found.
