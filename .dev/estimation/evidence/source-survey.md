# Other possible time sources (read-only survey)

Snapshot the coverage counts were taken from: `4af79006e845` (55 records for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).

Nothing was added to the dataset by this survey. "Identifies an issue" is yes only when the source carries an issue number in a field of its own, not in free text and not in a folder name.

Every number below is copied from one run of `source-survey-commands.sh` (this folder), saved as `./artifacts/t9-survey-commands.out` of the plan package; the output file prints each command as `CMD: <text>` before its result. Each command block below is copied from the script, with the script line number after the `#`. The watcher and monitor files grow while those programs run, so a later run prints larger line counts. The snapshot issue lists that the coverage counts compare against are made first:

```text
jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt    # source-survey-commands.sh:17
jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt    # source-survey-commands.sh:18
wc -l < $W/pub.txt    # source-survey-commands.sh:19
wc -l < $W/priv.txt    # source-survey-commands.sh:20
```

| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
|---|---|---|---|---|
| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | 3 of 55 IronClaude (by worktree folder or task text), 0 of 7 non-public | no (a worktree folder name and free task text) |
| Issue-watcher audit records | yes (3 state folders) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | 2 of 55 IronClaude, 0 of 7 non-public | yes (`issue` field of audit lines, 4 issues) |
| Pull-request monitor run logs | yes (46 files within 8 directory levels) | folder stamps 20261023 to 20261130 on 29 of the 46 files; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | 16 of 55 IronClaude by worktree folder name; 0 of 7 non-public | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | 41 of 55 IronClaude and 1 of 7 non-public by a text mention | no |

## Orca worker records

- **Reachable:** yes. 53 supervised worker dispatches and 7 runs on this host.
- **History depth:** `dispatchedAt` runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints it without a zone). 53 dispatches have a `completedAt`; 46 are `completed` and 7 `failed`; 41 carry a `lastHeartbeatAt` time and 12 have none. The 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z.
- **Issue coverage count:** the dispatch fields read here (id, status, dispatch, completion and heartbeat times, worktree) hold no issue number. All 53 worker worktree paths contain `/IronClaude`; 51 are under `worktrees/IronClaude/`; 40 are in a folder named `issue-<N>`, and those folders name 3 distinct numbers (651 655 668), 2 of them snapshot issues (651 668). The 50 tasks of the 7 runs name 10 distinct numbers in their title, display name or spec when written as `#<N>` or `issue <N>`; 3 of them are snapshot issues (450 651 668) and 0 are among the 7 non-public records. 1 run objective names an issue. Counting the worktree folders and the task text together, 3 of the 55 IronClaude snapshot issues are reached.
- **Identifies an issue:** no. The links are a worktree folder name and free text.
- **Commands run** (all read-only; `W` is a private scratch folder under `.dev/estimation/local/` that the script removes on exit):

```text
orca --help | sed -n "1,3p"    # source-survey-commands.sh:23
orca orchestration --help | sed -n "1,3p"    # source-survey-commands.sh:24
orca orchestration task-list --help | sed -n "3,3p"    # source-survey-commands.sh:25
orca orchestration worker-list --json > $W/workers.json    # source-survey-commands.sh:26
orca orchestration run-list --json > $W/runs.json    # source-survey-commands.sh:27
jq ".result.workers | length" $W/workers.json    # source-survey-commands.sh:28
jq ".result.runs | length" $W/runs.json    # source-survey-commands.sh:29
for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv    # source-survey-commands.sh:30
wc -l < $W/dispatch.tsv    # source-survey-commands.sh:31
cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:32
cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:33
awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:34
awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:35
awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:36
cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"    # source-survey-commands.sh:37
cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"    # source-survey-commands.sh:38
cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"    # source-survey-commands.sh:39
cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt    # source-survey-commands.sh:40
wc -l < $W/orca-issues.txt    # source-survey-commands.sh:41
paste -sd" " - < $W/orca-issues.txt    # source-survey-commands.sh:42
comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:43
comm -12 $W/orca-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:44
jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -    # source-survey-commands.sh:45
jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"    # source-survey-commands.sh:46
for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt    # source-survey-commands.sh:47
for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l    # source-survey-commands.sh:48
grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt    # source-survey-commands.sh:49
wc -l < $W/task-issues.txt    # source-survey-commands.sh:50
comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:51
comm -12 $W/task-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:52
comm -12 $W/task-issues.txt $W/priv.txt | wc -l    # source-survey-commands.sh:53
sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l    # source-survey-commands.sh:54
orca host list    # source-survey-commands.sh:55
```

## Issue-watcher audit records

- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` defines `AuditLog` (line 125), `append` (line 132) and `_ROTATIONS = 4` (line 109); `cycle.py` builds `decision` lines with `approved_at` (lines 657 and 671); `record.py` names the store file `dispatch.json` (`STORE_FILE`, line 281) and defines `mark_launched` (line 580) and `mark_claimed` (line 654). The state folders on this host are `~/.local/state/superclaude/issue-watch/<non-public repository>/`, `IronClaude/` and `IronOrca/`; the IronClaude one also holds a rotated `audit.jsonl.1`.
- **History depth:** `dispatch.json` `created_at` is 2026-11-25T14:40:16Z for IronClaude, 2026-11-25T14:40:11Z for <non-public repository> and 2026-11-25T14:40:04Z for IronOrca, and the oldest IronClaude line (in `audit.jsonl.1`) is 2026-11-25T14:40:17Z, so the files hold nothing older than that. The current IronClaude `audit.jsonl` has 993 lines from 2026-11-30T13:48:05Z to 2026-11-30T21:29:07Z; the <non-public repository> file has 7416 lines (first 2026-11-25T14:40:12Z, last 2026-11-30T21:29:04Z) and the IronOrca file 7407 lines (first 2026-11-25T14:40:05Z, last 2026-11-30T21:29:10Z).
- **Issue coverage count:** the IronClaude files hold 7410 `cycle` lines and 12829 `decision` lines. The audit lines with an `issue` field name 4 distinct issues (326 409 517 837); 2 of them are snapshot issues (326 517). The `decision` reasons are 124 `approval_before_init` and 12705 `assigned_other`. Every `decision` line carries the keys `approval_event_id approved_at approver_id`, and its `approved_at` value is null in all of them (one command prints `12829 true,false`: the key is present and the value is not set), so 0 lines hold an approval time; 0 lines in the IronClaude and <non-public repository> files contain `"launched"`, 0 contain `"claimed"`, and `dispatch.json` holds 0 entries in all 3 folders. The <non-public repository> files name 0 distinct issues, so 0 of the 7 non-public records are covered.
- **Identifies an issue:** yes, in the `issue` field of the audit lines, for 4 issues. It holds no launch or claim time for any snapshot issue.
- **Commands run** (`A=$HOME/.local/state/superclaude/issue-watch`; the `wc`, `head`, `tail` and `jq` lines with a state folder name run once for each of IronClaude, <non-public repository> and IronOrca):

```text
grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py    # source-survey-commands.sh:58
grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5    # source-survey-commands.sh:59
grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py    # source-survey-commands.sh:60
find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort    # source-survey-commands.sh:61
wc -l < $A/$r/audit.jsonl    # source-survey-commands.sh:63
head -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:64
tail -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:65
jq -r .created_at $A/$r/dispatch.json    # source-survey-commands.sh:66
jq '.entries | length' $A/$r/dispatch.json    # source-survey-commands.sh:67
head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts    # source-survey-commands.sh:69
cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:70
cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt    # source-survey-commands.sh:71
wc -l < $W/watch-issues.txt    # source-survey-commands.sh:72
paste -sd" " - < $W/watch-issues.txt    # source-survey-commands.sh:73
comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:74
comm -12 $W/watch-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:75
cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:76
cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l    # source-survey-commands.sh:77
cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:78
cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -    # source-survey-commands.sh:79
cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""    # source-survey-commands.sh:80
cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""    # source-survey-commands.sh:81
cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l    # source-survey-commands.sh:82
```

## Pull-request monitor run logs

- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_dir`, lines 400 and 403), and `models.py` defines the event names (for example `MONITOR_ARMED`, line 50). 46 such files are found within 8 directory levels of `/home/coder` (the `find` limit is `-maxdepth 8`; deeper levels were not searched): 31 under IronClaude folders (30 of them in IronClaude worktrees, 27 of those in folders named `issue-<N>...`), 9 under <non-public repository>, 5 under `orca-port-evidence` and 1 under `.local/state`. The files do not share one key set: of the keys the survey reads, the files hold `event event_type pr pr_number repo timestamp ts`. The pull request number is in `pr_number` or in `pr` (a plain number in 11 lines, an object with the keys `base head number repo url` in 178 lines), the event name in `event_type` or `event`, and the time in `timestamp` or `ts`.
- **History depth:** 29 of the 46 files sit in a folder whose name has a stamp in the form `pr-<N>-<8 digits>...`; those stamps run from 20261023 to 20261130. The first and last event time (read from `timestamp`, else `ts`) in the IronClaude files are 2026-11-24T18:21:52.834089+00:00 and 2026-11-30T07:52:11.983877+00:00. The 4 most common event types in those files are 401 `poll_result`, 55 `rereview_requested`, 51 `reply_posted` and 47 `thread_resolved`; they mark the review-and-merge phase of a pull request, not the working time before it.
- **Issue coverage count:** the file names a pull request number. The IronClaude worktree folders named `issue-<N>` hold 19 distinct issue numbers, 16 of them among the 55 snapshot issues. The 9 <non-public repository> files name 9 distinct pull request numbers (given as a count only, because this survey treats a repository whose visibility it did not read as non-public). All 15 files outside IronClaude folders (<non-public repository>, `orca-port-evidence` and `.local/state`) name 15 distinct numbers together, and 0 of them equals a merged pull request number of the 7 non-public records (0 of 7). A matching number would only be a lead, because pull request numbers repeat across repositories, so 0 means none of the 7 records can be covered.
- **Identifies an issue:** no; the number is a pull request number (`pr_number` or `pr`), and 0 keys in any file have a name containing `issue`. The issue is reached through the linked pull request, which the dataset records already hold.
- **Commands run** (`W` as above):

```text
grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py    # source-survey-commands.sh:85
grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3    # source-survey-commands.sh:86
find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt    # source-survey-commands.sh:87
wc -l < $W/prmon.txt    # source-survey-commands.sh:88
sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:89
grep -c "/worktrees/IronClaude/" $W/prmon.txt    # source-survey-commands.sh:90
grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt    # source-survey-commands.sh:91
sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt    # source-survey-commands.sh:92
wc -l < $W/stamps.txt    # source-survey-commands.sh:93
sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -    # source-survey-commands.sh:94
for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -    # source-survey-commands.sh:95
for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:96
for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -    # source-survey-commands.sh:97
for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue    # source-survey-commands.sh:98
grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt    # source-survey-commands.sh:99
wc -l < $W/prmon-issues.txt    # source-survey-commands.sh:100
comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:101
for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:102
for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:103
jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt    # source-survey-commands.sh:104
for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:105
for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt    # source-survey-commands.sh:106
wc -l < $W/other-prs.txt    # source-survey-commands.sh:107
comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l    # source-survey-commands.sh:108
for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:109
for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:110
for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:111
for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:112
for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:113
```

## Plan ledgers (`progress.md` under `.dev/tasks/done/`)

- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
- **History depth:** the first line of a ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a date-time, so a ledger gives a creation time, not task durations.
- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package, and 1 of the 7 non-public ones is named as `<non-public repository>#<N>`, `<non-public repository>#<N>` (or the `/issues/<N>` and `/pull/<N>` forms). These are mentions, not identifications.
- **Identifies an issue:** no.
- **Commands run:**

```text
find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l    # source-survey-commands.sh:116
ls .dev/tasks/done/*/progress.md | wc -l    # source-survey-commands.sh:117
for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:118
grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"    # source-survey-commands.sh:119
n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:120
n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:121
```

## UNVERIFIED sources

- **Orca servers on other hosts.**
  - Command tried: `orca host list`
  - Output: `local       this machine (d1ece4c1dc64)  linux    ->  --host local`
  - Only this host is listed. Records on a machine that is not paired with this one cannot be listed and are not counted.
- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The 5 `orca-port-evidence` files name 5 distinct pull request numbers in 2 repositories other than IronClaude (counts only, because this survey does not read the visibility of those repositories and treats an unknown one as non-public), and the `.local/state` file names no repository, so neither can be tied to an IronClaude snapshot record, and their event times are not counted.
  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l`
  - Output: `5` (5 distinct pull request numbers)
  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l`
  - Output: `2` (2 distinct repositories)
  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l`
  - Output: `1` (1 pull request number, in a repository that is not named)
  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l`
  - Output: `0`
  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -`
  - Output: `7 null` (the `timestamp` key is present and holds null in every line, so the file has no event time)
- **Pull-request monitor logs on other machines.**
  - Command tried: `find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt`
  - Output: nothing printed; the list was then counted with `wc -l < $W/prmon.txt`, which printed `46` (files). The search covers this host only, and files deeper than 8 directory levels were not searched.
- **Coverage of the 7 non-public snapshot records by plan ledgers and by <non-public repository> monitor logs.** The ledger figure is a text match only, and the monitor figure rests on a match of pull request numbers only.
  - Command tried: `n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n`
  - Output: `1`
  - Command tried: `comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l`
  - Output: `0`
