779382b526d32182391135a50fa3e215a5281ad0 aeb6348e382fad6785c9c0d8d108cca1bf692b33
# Spec compliance review: Task 7 (starter, export, two search gates)

No earlier blocking findings, so there are no status lines.

## Acceptance criteria

Paths: E = .dev/eval-workspaces/exp-finding-followups, A = .dev/tasks/to-do/TASK-WF-planSource0708-20261227-064227/artifacts.

- T7.AC1 met. A/t7-trial.md:17 and E/local/rows/usage-trial.json:1: the reply file equals the reply in the session record byte for byte, the usage row says `failed:leak tool SendMessage`, and the fault is written down for Task 8 (A/t7-trial.md:27-29).
- T7.AC2 met. A/t7-trial.md:18-25: the search record holds one Read of the packet and one Grep of /tmp/exp-1674-export, `collect.leak` returns empty, and `def fill_prompt` is at cards.py:235 in the export.
- T7.AC3 met. A/t7-trial.md:11: re-run on E/local/known-match.json gives checked 5, missing none, passed True; the five texts are paraphrases, not copied issue titles.
- T7.AC4 unmet (F1.3). A/t7-trial.md:18. Statuses, served models, token counts and all five sha256 values match the live files.
- T7.AC5 met. A/t7-trial.md:39: the only difference of pass-rule.json from origin/integration is the second reader's model name.

## Findings





## Checked and found correct

- The coordinator's message msg_8f4342521193 with "run Task 7, the trial, now" is in the main session record.
- The counts 735 issues, 4335 export files and 3 packets are consistent with the live folders (packets: 3 answering plus the search packet).
- The answering call's reads and searches are all inside the export and its own packet; the only refused tool is SendMessage.

Not checked: cases.json was not rebuilt, no test suite was run, and the retries folder was not read.


F1.1 sev=blocking trigger=B4 first=A1 origin=new ac=scope at=E/PLAN.md:59 anchor="then record the sha256 of the three helper definition files with `sha256sum`" chk=n,n,n,y family=trial-helper-hashes fix=Record the sha256 of the three helper definition files now, say in A/t7-trial.md that they were taken after the two calls and not before, and record them before and after every further batch in Task 8: The brief says to run the trial's hand steps as far as the first helper call, which includes this record. No artifact, row file or command of the implementing session since 07:00 holds it, and the check of step 9 (PLAN.md:70) after the search and known-match steps was not done either.
F1.2 sev=blocking trigger=B2 first=A1 origin=new ac=scope at=A/t7-trial.md:29 anchor=/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1674/5cb5f5fe-e036-42c6-ad55-77f6c076549d/subagents/agent-atrial-ans-32-eb8530de5359e935.jsonl:68 chk=n,y,n,n family=trial-evidence-accuracy fix=Say that the first send was rejected as a badly formed input (InputValidationError) and the second was blocked by the launch guard: The evidence says "the launch guard refused both". Only the second (record line 75) was refused by the launch guard.
F1.3 sev=blocking trigger=B1 first=A1 origin=new ac=T7.AC4 at=A/t7-trial.md:18 anchor="it holds no reply text and no finding text" chk=y,n,n,n family=trial-evidence-reply-text fix=Remove the path and line from the lib search row and say only that it found `fill_prompt` in a file below `lib/` of the export: The row quotes the search helper's whole reply (the file path and line 235), and the criterion says the file holds no reply text.
F1.4 sev=blocking trigger=B2 first=A1 origin=new ac=scope at=E/trial.json:12 anchor=/home/coder/.claude/projects/-home-coder-workspaces-worktrees-IronClaude-issue-1674/5cb5f5fe-e036-42c6-ad55-77f6c076549d/subagents/agent-a41f44c2a8559c85c.jsonl:35 chk=n,y,n,n family=trial-evidence-accuracy fix=Write 6.9 in E/trial.json and A/t7-trial.md:18: The search call is recorded as 6.8 seconds. The project's own measure (`collect.wall_seconds`, first line to last line of the record, which gave the 36.8 of the other call) gives 6.928. 6.8 is the time to the last reply line only, so the two calls are measured differently.
