d79cc5bbbd7c1bf29ee659755c8193497f1a29d4
Review one task for spec compliance.

Task brief: ## Task 9: Survey the other possible time sources

Depends on: Task 3, Task 8

Create `.dev/estimation/evidence/source-survey.md` from read-only inspection. For each of the Orca worker records (dispatch and `worker_done` times, found through the read-only `orca` commands listed by `orca --help` and `orca orchestration --help`), the issue-watcher audit records written by `src/superclaude/cli/issue_watch/audit.py` and read by `src/superclaude/cli/issue_watch/cycle.py` (`approved_at`, `launched`, `claimed` events and where the files live), the pull-request monitor log defined in `src/superclaude/pr_submit/models.py`, and the plan ledgers `progress.md` under `.dev/tasks/done/`, state whether the source is reachable from this host, how far back it goes, how many of the issues in the finalized Task 8 snapshot it covers (the snapshot identifier is named in the file), and whether it identifies an issue directly. Nothing is added to the dataset by this task; anything that cannot be read is marked UNVERIFIED with the command that was tried and its output.

Acceptance criteria:
- T9.AC1: `.dev/estimation/evidence/source-survey.md` has one section per source with the fields reachable, history depth, issue coverage count, identifies an issue (yes or no), and the exact commands run; no section is empty.
- T9.AC2: The file lists every source it could not read under a heading `UNVERIFIED sources` with the reason, and names the snapshot identifier its coverage counts were taken from.
Global constraints: ## Constraints

- This plan covers phase P0 only (section 1 and build steps 1 to 3 of ./source.md). Phases P1, P2 and P3 (build steps 4 to 9: the lookup script, filter, estimate agent, guard hook, Wave 4 and Wave 5 edits, the switch commit, adoption, and the promotion of the P0 tools into `src/superclaude/cli/estimate/`) are deferred on purpose, not dropped. The source (section 1, requirement FR-66) forbids any change under `src/` before Clay approves the snapshot and the proposal, and `/sc:implement` cannot wait for an approval. After Clay approves, a second `/sc:workflow` run on ./source.md, with the approval recorded and with the owner revision of 29 Nov 2026 (the last Constraint below) as additional input, plans P1 to P3 (Q-1).
- Every file this plan creates lands under `.dev/estimation/` (tools, tests, policy, registry draft, pre-registration draft, dataset, evidence) or under this package's `./artifacts/`. The only other paths that may change are written by the review tooling, not by a task: `.dev/reflect/` and `docs/memory/reflect/`. No file under `src/`, `tests/`, `plugins/`, `docs/` (except `docs/memory/reflect/`) or `.claude/` changes.
- Tools are stdlib-only Python 3.10 run with `uv run python <script>`. Tests live beside the tools under `.dev/estimation/tools/` and run with `uv run pytest .dev/estimation/tools -q` (the project's `testpaths` is `tests`, so `make test` does not collect them). Step 1 of section 8 of ./source.md names `tests/estimate/`; this plan departs from it for the reason just given, and Task 14 lists the departure as a decision for Clay.
- GitHub access is read-only. Every `gh` call names its repository explicitly (`--repo <owner>/<repo>` or a `repos/<owner>/<repo>/...` path), with two exceptions: `gh repo list IronbellyOrg`, which names the owner, and `gh api graphql`, whose query text names the owner and the repository. Every `gh api repos/...` call carries `--method GET`. No GraphQL text contains `mutation`. No write, no comment, no label, no issue-field change. Only `IronbellyOrg` repositories are queried; no repository of `SuperClaude-Org` is touched.
- Private data stays local. `gh` lists `IronbellyOrg/IronClaude` as PUBLIC while the project instructions call it a private fork; the plan trusts `gh` and treats any repository that is not PUBLIC as private. Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under `.dev/estimation/local/`, which an added `.dev/estimation/.gitignore` excludes; committed outputs for such repositories hold counts and distributions only.
- No transcript body, prompt text, tool output or credential is read into any stored file; only timestamps, session identifiers, `cwd`, `gitBranch` and `type` values are used (requirement FR-71) (Q-4).
- Effort is active working time, never wall-clock time; wall-clock figures are reported only as labelled upper bounds. A projection is working time plus an allowance for overhead (human reply wait, interruptions, downtime); the overhead is measured separately and never folded into the active-time figures, and the allowance is Clay's owner value (R2-2).
- No value that Clay owns (idle threshold, thin-evidence floor, simple versus medium band, range quantile, acceptance margin, confusion cap, minimum evaluable coverage, clock end, retry bound, interruption bound (A-4), standard allowance (A-5)) is chosen. Each is stored in `policy.json` as an object that holds its illustration value next to `"owner_value": true`, and is reported at the illustration value or at several values, labelled as illustration; the acceptance margin, the confusion cap, the minimum evaluable coverage (owner decision O-9) and the standard allowance (A-5) have no illustration chosen here: each is stored with `"owner_value": true`, `illustration: null` and a `reason` ("no source proposes a value") (C-005); the standard allowance also holds an `illustration_rule` (its one `reason` is the one just named) (Q-5), and its illustration is computed by Task 10 from the measured data and shown in the proposal, not chosen here (R2-2). No acceptance line of any task fixes such a value.
- Every stored file ends with exactly one newline and has no trailing spaces, and every stored page is under 1000 KB, so the repository's pre-commit hooks leave it unchanged after its hash is written.
- No live Jev call and no external model service is used in any step.
- The pull request goes to the fork only through `/sc:pr-submit --monitor 3`; nothing is merged; nothing under `.claude/` or `.dev/issues/` is staged.
- Owner revision of 29 Nov 2026 (Clay): R2-1, the evidence and the proposal show how projected time varies by complexity (per-class figures, and the decision on how the claim estimate scales with complexity, added decision A-6, a proposal decision); R2-2, the evidence phase measures from session timestamps only separate overhead components (time waiting for a human reply, interruptions, downtime between sessions), reported per class with sample sizes, and the proposal states a standard allowance for them, Clay's owner value with an illustration (added decision A-5; the interruption bound is added decision A-4), so that a projection is working time plus that allowance. The spec snapshot ./source.md does not contain this revision; this bullet and Tasks 7, 8, 10, 12, 13 and 14 are its record (Q-1).
Start sha: d79cc5bbbd7c1bf29ee659755c8193497f1a29d4
Diff against the start snapshot: diff --git a/.dev/estimation/evidence/source-survey.md b/.dev/estimation/evidence/source-survey.md
new file mode 100644
index 000000000..7f8de8ef8
--- /dev/null
+++ b/.dev/estimation/evidence/source-survey.md
@@ -0,0 +1,182 @@
+# Other possible time sources (read-only survey)
+
+Snapshot the coverage counts were taken from: `4af79006e845` (55 records for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).
+
+Nothing was added to the dataset by this survey. "Identifies an issue" is yes only when the source carries an issue number in a field of its own, not in free text and not in a folder name.
+
+Every number below is copied from one run of `source-survey-commands.sh` (this folder), saved as `./artifacts/t9-survey-commands.out` of the plan package; the output file prints each command as `CMD: <text>` before its result. Each command block below is copied from the script, with the script line number after the `#`. The watcher and monitor files grow while those programs run, so a later run prints larger line counts. The snapshot issue lists that the coverage counts compare against are made first:
+
+```text
+jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt    # source-survey-commands.sh:17
+jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt    # source-survey-commands.sh:18
+wc -l < $W/pub.txt    # source-survey-commands.sh:19
+wc -l < $W/priv.txt    # source-survey-commands.sh:20
+```
+
+| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
+|---|---|---|---|---|
+| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | 3 of 55 IronClaude (by worktree folder or task text), 0 of 7 non-public | no (a worktree folder name and free task text) |
+| Issue-watcher audit records | yes (3 state folders) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | 2 of 55 IronClaude, 0 of 7 non-public | yes (`issue` field of audit lines, 4 issues) |
+| Pull-request monitor run logs | yes (46 files within 8 directory levels) | folder stamps 20261023 to 20261130 on 29 of the 46 files; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | 16 of 55 IronClaude by worktree folder name; 0 of 7 non-public | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | 41 of 55 IronClaude and 1 of 7 non-public by a text mention | no |
+
+## Orca worker records
+
+- **Reachable:** yes. 53 supervised worker dispatches and 7 runs on this host.
+- **History depth:** `dispatchedAt` runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints it without a zone). 53 dispatches have a `completedAt`; 46 are `completed` and 7 `failed`; 41 carry a `lastHeartbeatAt` time and 12 have none. The 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z.
+- **Issue coverage count:** the dispatch fields read here (id, status, dispatch, completion and heartbeat times, worktree) hold no issue number. All 53 worker worktree paths contain `/IronClaude`; 51 are under `worktrees/IronClaude/`; 40 are in a folder named `issue-<N>`, and those folders name 3 distinct numbers (651 655 668), 2 of them snapshot issues (651 668). The 50 tasks of the 7 runs name 10 distinct numbers in their title, display name or spec when written as `#<N>` or `issue <N>`; 3 of them are snapshot issues (450 651 668) and 0 are among the 7 non-public records. 1 run objective names an issue. Counting the worktree folders and the task text together, 3 of the 55 IronClaude snapshot issues are reached.
+- **Identifies an issue:** no. The links are a worktree folder name and free text.
+- **Commands run** (all read-only; `W` is a private scratch folder under `.dev/estimation/local/` that the script removes on exit):
+
+```text
+orca --help | sed -n "1,3p"    # source-survey-commands.sh:23
+orca orchestration --help | sed -n "1,3p"    # source-survey-commands.sh:24
+orca orchestration task-list --help | sed -n "3,3p"    # source-survey-commands.sh:25
+orca orchestration worker-list --json > $W/workers.json    # source-survey-commands.sh:26
+orca orchestration run-list --json > $W/runs.json    # source-survey-commands.sh:27
+jq ".result.workers | length" $W/workers.json    # source-survey-commands.sh:28
+jq ".result.runs | length" $W/runs.json    # source-survey-commands.sh:29
+for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv    # source-survey-commands.sh:30
+wc -l < $W/dispatch.tsv    # source-survey-commands.sh:31
+cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:32
+cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:33
+awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:34
+awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:35
+awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:36
+cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"    # source-survey-commands.sh:37
+cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"    # source-survey-commands.sh:38
+cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"    # source-survey-commands.sh:39
+cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt    # source-survey-commands.sh:40
+wc -l < $W/orca-issues.txt    # source-survey-commands.sh:41
+paste -sd" " - < $W/orca-issues.txt    # source-survey-commands.sh:42
+comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:43
+comm -12 $W/orca-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:44
+jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -    # source-survey-commands.sh:45
+jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"    # source-survey-commands.sh:46
+for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt    # source-survey-commands.sh:47
+for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l    # source-survey-commands.sh:48
+grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt    # source-survey-commands.sh:49
+wc -l < $W/task-issues.txt    # source-survey-commands.sh:50
+comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:51
+comm -12 $W/task-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:52
+comm -12 $W/task-issues.txt $W/priv.txt | wc -l    # source-survey-commands.sh:53
+sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l    # source-survey-commands.sh:54
+orca host list    # source-survey-commands.sh:55
+```
+
+## Issue-watcher audit records
+
+- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` defines `AuditLog` (line 125), `append` (line 132) and `_ROTATIONS = 4` (line 109); `cycle.py` builds `decision` lines with `approved_at` (lines 657 and 671); `record.py` names the store file `dispatch.json` (`STORE_FILE`, line 281) and defines `mark_launched` (line 580) and `mark_claimed` (line 654). The state folders on this host are `~/.local/state/superclaude/issue-watch/<non-public repository>/`, `IronClaude/` and `IronOrca/`; the IronClaude one also holds a rotated `audit.jsonl.1`.
+- **History depth:** `dispatch.json` `created_at` is 2026-11-25T14:40:16Z for IronClaude, 2026-11-25T14:40:11Z for <non-public repository> and 2026-11-25T14:40:04Z for IronOrca, and the oldest IronClaude line (in `audit.jsonl.1`) is 2026-11-25T14:40:17Z, so the files hold nothing older than that. The current IronClaude `audit.jsonl` has 993 lines from 2026-11-30T13:48:05Z to 2026-11-30T21:29:07Z; the <non-public repository> file has 7416 lines (first 2026-11-25T14:40:12Z, last 2026-11-30T21:29:04Z) and the IronOrca file 7407 lines (first 2026-11-25T14:40:05Z, last 2026-11-30T21:29:10Z).
+- **Issue coverage count:** the IronClaude files hold 7410 `cycle` lines and 12829 `decision` lines. The audit lines with an `issue` field name 4 distinct issues (326 409 517 837); 2 of them are snapshot issues (326 517). The `decision` reasons are 124 `approval_before_init` and 12705 `assigned_other`. Every `decision` line carries the keys `approval_event_id approved_at approver_id`, and its `approved_at` value is null in all of them (one command prints `12829 true,false`: the key is present and the value is not set), so 0 lines hold an approval time; 0 lines in the IronClaude and <non-public repository> files contain `"launched"`, 0 contain `"claimed"`, and `dispatch.json` holds 0 entries in all 3 folders. The <non-public repository> files name 0 distinct issues, so 0 of the 7 non-public records are covered.
+- **Identifies an issue:** yes, in the `issue` field of the audit lines, for 4 issues. It holds no launch or claim time for any snapshot issue.
+- **Commands run** (`A=$HOME/.local/state/superclaude/issue-watch`; the `wc`, `head`, `tail` and `jq` lines with a state folder name run once for each of IronClaude, <non-public repository> and IronOrca):
+
+```text
+grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py    # source-survey-commands.sh:58
+grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5    # source-survey-commands.sh:59
+grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py    # source-survey-commands.sh:60
+find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort    # source-survey-commands.sh:61
+wc -l < $A/$r/audit.jsonl    # source-survey-commands.sh:63
+head -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:64
+tail -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:65
+jq -r .created_at $A/$r/dispatch.json    # source-survey-commands.sh:66
+jq '.entries | length' $A/$r/dispatch.json    # source-survey-commands.sh:67
+head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts    # source-survey-commands.sh:69
+cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:70
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt    # source-survey-commands.sh:71
+wc -l < $W/watch-issues.txt    # source-survey-commands.sh:72
+paste -sd" " - < $W/watch-issues.txt    # source-survey-commands.sh:73
+comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:74
+comm -12 $W/watch-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:75
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:76
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l    # source-survey-commands.sh:77
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:78
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -    # source-survey-commands.sh:79
+cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""    # source-survey-commands.sh:80
+cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""    # source-survey-commands.sh:81
+cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l    # source-survey-commands.sh:82
+```
+
+## Pull-request monitor run logs
+
+- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_dir`, lines 400 and 403), and `models.py` defines the event names (for example `MONITOR_ARMED`, line 50). 46 such files are found within 8 directory levels of `/home/coder` (the `find` limit is `-maxdepth 8`; deeper levels were not searched): 31 under IronClaude folders (30 of them in IronClaude worktrees, 27 of those in folders named `issue-<N>...`), 9 under <non-public repository>, 5 under `orca-port-evidence` and 1 under `.local/state`. The files do not share one key set: of the keys the survey reads, the files hold `event event_type pr pr_number repo timestamp ts`. The pull request number is in `pr_number` or in `pr` (a plain number in 11 lines, an object with the keys `base head number repo url` in 178 lines), the event name in `event_type` or `event`, and the time in `timestamp` or `ts`.
+- **History depth:** 29 of the 46 files sit in a folder whose name has a stamp in the form `pr-<N>-<8 digits>...`; those stamps run from 20261023 to 20261130. The first and last event time (read from `timestamp`, else `ts`) in the IronClaude files are 2026-11-24T18:21:52.834089+00:00 and 2026-11-30T07:52:11.983877+00:00. The 4 most common event types in those files are 401 `poll_result`, 55 `rereview_requested`, 51 `reply_posted` and 47 `thread_resolved`; they mark the review-and-merge phase of a pull request, not the working time before it.
+- **Issue coverage count:** the file names a pull request number. The IronClaude worktree folders named `issue-<N>` hold 19 distinct issue numbers, 16 of them among the 55 snapshot issues. The 9 <non-public repository> files name 9 distinct pull request numbers (given as a count only, because this survey treats a repository whose visibility it did not read as non-public). All 15 files outside IronClaude folders (<non-public repository>, `orca-port-evidence` and `.local/state`) name 15 distinct numbers together, and 0 of them equals a merged pull request number of the 7 non-public records (0 of 7). A matching number would only be a lead, because pull request numbers repeat across repositories, so 0 means none of the 7 records can be covered.
+- **Identifies an issue:** no; the number is a pull request number (`pr_number` or `pr`), and 0 keys in any file have a name containing `issue`. The issue is reached through the linked pull request, which the dataset records already hold.
+- **Commands run** (`W` as above):
+
+```text
+grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py    # source-survey-commands.sh:85
+grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3    # source-survey-commands.sh:86
+find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt    # source-survey-commands.sh:87
+wc -l < $W/prmon.txt    # source-survey-commands.sh:88
+sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:89
+grep -c "/worktrees/IronClaude/" $W/prmon.txt    # source-survey-commands.sh:90
+grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt    # source-survey-commands.sh:91
+sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt    # source-survey-commands.sh:92
+wc -l < $W/stamps.txt    # source-survey-commands.sh:93
+sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -    # source-survey-commands.sh:94
+for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -    # source-survey-commands.sh:95
+for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:96
+for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -    # source-survey-commands.sh:97
+for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue    # source-survey-commands.sh:98
+grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt    # source-survey-commands.sh:99
+wc -l < $W/prmon-issues.txt    # source-survey-commands.sh:100
+comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:101
+for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:102
+for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:103
+jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt    # source-survey-commands.sh:104
+for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:105
+for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt    # source-survey-commands.sh:106
+wc -l < $W/other-prs.txt    # source-survey-commands.sh:107
+comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l    # source-survey-commands.sh:108
+for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:109
+for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:110
+for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:111
+for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:112
+for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:113
+```
+
+## Plan ledgers (`progress.md` under `.dev/tasks/done/`)
+
+- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
+- **History depth:** the first line of a ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a date-time, so a ledger gives a creation time, not task durations.
+- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package, and 1 of the 7 non-public ones is named as `<non-public repository>#<N>`, `<non-public repository>#<N>` (or the `/issues/<N>` and `/pull/<N>` forms). These are mentions, not identifications.
+- **Identifies an issue:** no.
+- **Commands run:**
+
+```text
+find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l    # source-survey-commands.sh:116
+ls .dev/tasks/done/*/progress.md | wc -l    # source-survey-commands.sh:117
+for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:118
+grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"    # source-survey-commands.sh:119
+n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:120
+n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:121
+```
+
+## UNVERIFIED sources
+
+- **Orca servers on other hosts.**
+  - Command tried: `orca host list`
+  - Output: `local       this machine (d1ece4c1dc64)  linux    ->  --host local`
+  - Only this host is listed. Records on a machine that is not paired with this one cannot be listed and are not counted.
+- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The 5 `orca-port-evidence` files name 5 distinct pull request numbers in 2 repositories other than IronClaude (counts only, because this survey does not read the visibility of those repositories and treats an unknown one as non-public), and the `.local/state` file names no repository, so neither can be tied to an IronClaude snapshot record, and their event times are not counted.
+  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l`
+  - Output: `5` (5 distinct pull request numbers)
+  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l`
+  - Output: `2` (2 distinct repositories)
+  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l`
+  - Output: `1` (1 pull request number, in a repository that is not named)
+  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l`
+  - Output: `0`
+  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -`
+  - Output: `7 null` (the `timestamp` key is present and holds null in every line, so the file has no event time)
+- **Pull-request monitor logs on other machines.**
+  - Command tried: `find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt`
+  - Output: nothing printed; the list was then counted with `wc -l < $W/prmon.txt`, which printed `46` (files). The search covers this host only, and files deeper than 8 directory levels were not searched.
+- **Coverage of the 7 non-public snapshot records by plan ledgers and by <non-public repository> monitor logs.** The ledger figure is a text match only, and the monitor figure rests on a match of pull request numbers only.
+  - Command tried: `n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n`
+  - Output: `1`
+  - Command tried: `comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l`
+  - Output: `0`
diff --git a/.dev/estimation/evidence/source-survey-commands.sh b/.dev/estimation/evidence/source-survey-commands.sh
new file mode 100644
index 000000000..17bcd28d5
--- /dev/null
+++ b/.dev/estimation/evidence/source-survey-commands.sh
@@ -0,0 +1,121 @@
+#!/bin/bash
+# Read-only commands behind .dev/estimation/evidence/source-survey.md. Run from the repository root:
+#   bash .dev/estimation/evidence/source-survey-commands.sh | sed 's/[[:space:]]*$//'
+# Every command is printed as "CMD: <text>" and then run from the same text, so the survey quotes this file exactly.
+# Scratch lists live in a private folder under .dev/estimation/local/ that the exit trap removes.
+set -u -o pipefail
+umask 077
+cd "$(git rev-parse --show-toplevel)" || exit 1
+E=.dev/estimation
+SID=4af79006e845
+A=$HOME/.local/state/superclaude/issue-watch
+W=$(mktemp -d -p $E/local)
+trap 'rm -rf "$W"' EXIT
+c() { printf 'CMD: %s\n' "$1"; eval "$1" 2>&1; }
+
+echo "## snapshot $SID"
+c 'jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt'
+c 'jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt'
+c 'wc -l < $W/pub.txt'
+c 'wc -l < $W/priv.txt'
+
+echo "## orca worker records"
+c 'orca --help | sed -n "1,3p"'
+c 'orca orchestration --help | sed -n "1,3p"'
+c 'orca orchestration task-list --help | sed -n "3,3p"'
+c 'orca orchestration worker-list --json > $W/workers.json'
+c 'orca orchestration run-list --json > $W/runs.json'
+c 'jq ".result.workers | length" $W/workers.json'
+c 'jq ".result.runs | length" $W/runs.json'
+c 'for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv'
+c 'wc -l < $W/dispatch.tsv'
+c 'cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -'
+c 'cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l'
+c 'awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l'
+c 'awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l'
+c 'cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"'
+c 'cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"'
+c 'cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"'
+c 'cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt'
+c 'wc -l < $W/orca-issues.txt'
+c 'paste -sd" " - < $W/orca-issues.txt'
+c 'comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -'
+c 'comm -12 $W/orca-issues.txt $W/pub.txt | wc -l'
+c 'jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -'
+c 'jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"'
+c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt'
+c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l'
+c 'grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt'
+c 'wc -l < $W/task-issues.txt'
+c 'comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -'
+c 'comm -12 $W/task-issues.txt $W/pub.txt | wc -l'
+c 'comm -12 $W/task-issues.txt $W/priv.txt | wc -l'
+c 'sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l'
+c 'orca host list'
+
+echo "## issue-watcher audit records"
+c 'grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py'
+c 'grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5'
+c 'grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py'
+c 'find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort'
+for r in IronClaude <non-public repository> IronOrca; do
+  c "wc -l < $A/$r/audit.jsonl"
+  c "head -1 $A/$r/audit.jsonl | jq -r .ts"
+  c "tail -1 $A/$r/audit.jsonl | jq -r .ts"
+  c "jq -r .created_at $A/$r/dispatch.json"
+  c "jq '.entries | length' $A/$r/dispatch.json"
+done
+c 'head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt'
+c 'wc -l < $W/watch-issues.txt'
+c 'paste -sd" " - < $W/watch-issues.txt'
+c 'comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -'
+c 'comm -12 $W/watch-issues.txt $W/pub.txt | wc -l'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -'
+c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""'
+c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""'
+c 'cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l'
+
+echo "## pull-request monitor run logs"
+c 'grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py'
+c 'grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3'
+c 'find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt'
+c 'wc -l < $W/prmon.txt'
+c 'sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'grep -c "/worktrees/IronClaude/" $W/prmon.txt'
+c 'grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt'
+c 'sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt'
+c 'wc -l < $W/stamps.txt'
+c 'sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -'
+c 'for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -'
+c 'for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -'
+c 'for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue'
+c 'grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt'
+c 'wc -l < $W/prmon-issues.txt'
+c 'comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l'
+c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
+c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -'
+c 'jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt'
+c 'for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
+c 'for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt'
+c 'wc -l < $W/other-prs.txt'
+c 'comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l'
+c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
+c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l'
+c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l'
+c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l'
+
+echo "## plan ledgers"
+c 'find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l'
+c 'ls .dev/tasks/done/*/progress.md | wc -l'
+c 'for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
+c 'grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"'
+c 'n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
+c 'n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
new file mode 100644
index 000000000..61066f305
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
@@ -0,0 +1,225 @@
+## snapshot 4af79006e845
+CMD: jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt
+CMD: jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt
+CMD: wc -l < $W/pub.txt
+55
+CMD: wc -l < $W/priv.txt
+7
+## orca worker records
+CMD: orca --help | sed -n "1,3p"
+orca
+
+Usage: orca <command> [options]
+CMD: orca orchestration --help | sed -n "1,3p"
+orca orchestration
+
+Usage: orca orchestration <command> [options]
+CMD: orca orchestration task-list --help | sed -n "3,3p"
+Usage: orca orchestration task-list [--status <status>] [--ready] [--brief] [--run <run_id>] [--from <handle>] [--json]
+CMD: orca orchestration worker-list --json > $W/workers.json
+CMD: orca orchestration run-list --json > $W/runs.json
+CMD: jq ".result.workers | length" $W/workers.json
+53
+CMD: jq ".result.runs | length" $W/runs.json
+7
+CMD: for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv
+CMD: wc -l < $W/dispatch.tsv
+53
+CMD: cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -
+2026-10-26 15:42:07 2026-11-20 02:47:17
+CMD: cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+46 completed;7 failed
+CMD: awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l
+53
+CMD: awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l
+41
+CMD: awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l
+12
+CMD: cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"
+53
+CMD: cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"
+51
+CMD: cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"
+40
+CMD: cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt
+CMD: wc -l < $W/orca-issues.txt
+3
+CMD: paste -sd" " - < $W/orca-issues.txt
+651 655 668
+CMD: comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -
+651 668
+CMD: comm -12 $W/orca-issues.txt $W/pub.txt | wc -l
+2
+CMD: jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -
+2026-10-20T15:04:44Z 2026-11-25T14:44:03Z
+CMD: jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"
+1
+CMD: for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt
+CMD: for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l
+50
+CMD: grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt
+CMD: wc -l < $W/task-issues.txt
+10
+CMD: comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -
+450 651 668
+CMD: comm -12 $W/task-issues.txt $W/pub.txt | wc -l
+3
+CMD: comm -12 $W/task-issues.txt $W/priv.txt | wc -l
+0
+CMD: sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l
+3
+CMD: orca host list
+local       this machine (d1ece4c1dc64)  linux    ->  --host local
+## issue-watcher audit records
+CMD: grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py
+109:_ROTATIONS = 4
+125:class AuditLog:
+132:    def append(self, line: dict) -> None:
+152:        for n in range(_ROTATIONS - 1, 0, -1):
+CMD: grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5
+657:        approved_at: datetime | None,
+660:        return audit.decision_line(
+671:            approved_at=None if approved_at is None else format_utc(approved_at),
+678:            ids = (a.approver_id, a.approval_event_id, a.approved_at)
+680:            ids = (e.approver_id, e.approval_event_id, e.approved_at)
+CMD: grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py
+281:STORE_FILE = "dispatch.json"
+356:            data = (self.state_dir / STORE_FILE).read_bytes()
+375:        path = self.state_dir / STORE_FILE
+580:def mark_launched(doc: StoreDoc, n: int, operation_id: str, now: datetime) -> StoreDoc:
+654:def mark_claimed(
+773:    for path in (state_dir / STORE_FILE, lock_path):
+CMD: find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort
+/home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl
+/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl
+/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl.1
+/home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl
+CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl
+993
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
+2026-11-30T13:48:05Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
+2026-11-30T21:29:07Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
+2026-11-25T14:40:16Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
+0
+CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl
+7416
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
+2026-11-25T14:40:12Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
+2026-11-30T21:29:04Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
+2026-11-25T14:40:11Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
+0
+CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl
+7407
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
+2026-11-25T14:40:05Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
+2026-11-30T21:29:10Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
+2026-11-25T14:40:04Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
+0
+CMD: head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts
+2026-11-25T14:40:17Z
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+7410 cycle;12829 decision
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt
+CMD: wc -l < $W/watch-issues.txt
+4
+CMD: paste -sd" " - < $W/watch-issues.txt
+326 409 517 837
+CMD: comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -
+326 517
+CMD: comm -12 $W/watch-issues.txt $W/pub.txt | wc -l
+2
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+124 approval_before_init;12705 assigned_other
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l
+0
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+12829 true,false
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -
+approval_event_id approved_at approver_id
+CMD: cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""
+0
+CMD: cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""
+0
+CMD: cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l
+0
+## pull-request monitor run logs
+CMD: grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py
+3:The append-only ``monitor-run-<PR>.jsonl`` is AUTHORITATIVE; ``state.snapshot.json``
+88:        self.jsonl_path = self.output_dir / f"monitor-run-{pr_number}.jsonl"
+400:    def default_output_dir(
+403:        """Default ``<output-dir>`` = ``<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/`` (§11.2).
+CMD: grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3
+50:    MONITOR_ARMED = "monitor_armed"
+63:    ROUND_INCREMENTED = "round_incremented"
+81:    TERMINAL_CLEAN = "terminal_clean"
+CMD: find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt
+CMD: wc -l < $W/prmon.txt
+46
+CMD: sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+1 .local/state;9 <non-public repository>;31 IronClaude;5 orca-port-evidence
+CMD: grep -c "/worktrees/IronClaude/" $W/prmon.txt
+30
+CMD: grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt
+27
+CMD: sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt
+CMD: wc -l < $W/stamps.txt
+29
+CMD: sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -
+20261023 20261130
+CMD: for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -
+event event_type pr pr_number repo timestamp ts
+CMD: for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+11 number;178 object
+CMD: for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -
+base head number repo url
+CMD: for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue
+0
+CMD: grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt
+CMD: wc -l < $W/prmon-issues.txt
+19
+CMD: comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l
+16
+CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -
+2026-11-24T18:21:52.834089+00:00 2026-11-30T07:52:11.983877+00:00
+CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -
+401 poll_result;55 rereview_requested;51 reply_posted;47 thread_resolved
+CMD: jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt
+CMD: for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l
+9
+CMD: for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt
+CMD: wc -l < $W/other-prs.txt
+15
+CMD: comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l
+0
+CMD: for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l
+5
+CMD: for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l
+2
+CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l
+1
+CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+7 null
+CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l
+0
+## plan ledgers
+CMD: find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l
+113
+CMD: ls .dev/tasks/done/*/progress.md | wc -l
+112
+CMD: for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -
+created: 2026-10-23T19:01:39Z created: 2026-11-26T18:49:55Z
+CMD: grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"
+1
+CMD: n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n
+41
+CMD: n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n
+1

Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/estimation/evidence/source-survey-commands.sh b/.dev/estimation/evidence/source-survey-commands.sh
deleted file mode 100644
index 17bcd28d5..000000000
--- a/.dev/estimation/evidence/source-survey-commands.sh
+++ /dev/null
@@ -1,121 +0,0 @@
-#!/bin/bash
-# Read-only commands behind .dev/estimation/evidence/source-survey.md. Run from the repository root:
-#   bash .dev/estimation/evidence/source-survey-commands.sh | sed 's/[[:space:]]*$//'
-# Every command is printed as "CMD: <text>" and then run from the same text, so the survey quotes this file exactly.
-# Scratch lists live in a private folder under .dev/estimation/local/ that the exit trap removes.
-set -u -o pipefail
-umask 077
-cd "$(git rev-parse --show-toplevel)" || exit 1
-E=.dev/estimation
-SID=4af79006e845
-A=$HOME/.local/state/superclaude/issue-watch
-W=$(mktemp -d -p $E/local)
-trap 'rm -rf "$W"' EXIT
-c() { printf 'CMD: %s\n' "$1"; eval "$1" 2>&1; }
-
-echo "## snapshot $SID"
-c 'jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt'
-c 'jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt'
-c 'wc -l < $W/pub.txt'
-c 'wc -l < $W/priv.txt'
-
-echo "## orca worker records"
-c 'orca --help | sed -n "1,3p"'
-c 'orca orchestration --help | sed -n "1,3p"'
-c 'orca orchestration task-list --help | sed -n "3,3p"'
-c 'orca orchestration worker-list --json > $W/workers.json'
-c 'orca orchestration run-list --json > $W/runs.json'
-c 'jq ".result.workers | length" $W/workers.json'
-c 'jq ".result.runs | length" $W/runs.json'
-c 'for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv'
-c 'wc -l < $W/dispatch.tsv'
-c 'cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -'
-c 'cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l'
-c 'awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l'
-c 'awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l'
-c 'cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"'
-c 'cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"'
-c 'cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"'
-c 'cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt'
-c 'wc -l < $W/orca-issues.txt'
-c 'paste -sd" " - < $W/orca-issues.txt'
-c 'comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -'
-c 'comm -12 $W/orca-issues.txt $W/pub.txt | wc -l'
-c 'jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -'
-c 'jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"'
-c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt'
-c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l'
-c 'grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt'
-c 'wc -l < $W/task-issues.txt'
-c 'comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -'
-c 'comm -12 $W/task-issues.txt $W/pub.txt | wc -l'
-c 'comm -12 $W/task-issues.txt $W/priv.txt | wc -l'
-c 'sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l'
-c 'orca host list'
-
-echo "## issue-watcher audit records"
-c 'grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py'
-c 'grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5'
-c 'grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py'
-c 'find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort'
-for r in IronClaude <non-public repository> IronOrca; do
-  c "wc -l < $A/$r/audit.jsonl"
-  c "head -1 $A/$r/audit.jsonl | jq -r .ts"
-  c "tail -1 $A/$r/audit.jsonl | jq -r .ts"
-  c "jq -r .created_at $A/$r/dispatch.json"
-  c "jq '.entries | length' $A/$r/dispatch.json"
-done
-c 'head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt'
-c 'wc -l < $W/watch-issues.txt'
-c 'paste -sd" " - < $W/watch-issues.txt'
-c 'comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -'
-c 'comm -12 $W/watch-issues.txt $W/pub.txt | wc -l'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -'
-c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""'
-c 'cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""'
-c 'cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l'
-
-echo "## pull-request monitor run logs"
-c 'grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py'
-c 'grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3'
-c 'find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt'
-c 'wc -l < $W/prmon.txt'
-c 'sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'grep -c "/worktrees/IronClaude/" $W/prmon.txt'
-c 'grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt'
-c 'sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt'
-c 'wc -l < $W/stamps.txt'
-c 'sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -'
-c 'for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -'
-c 'for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -'
-c 'for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue'
-c 'grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt'
-c 'wc -l < $W/prmon-issues.txt'
-c 'comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l'
-c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
-c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -'
-c 'jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt'
-c 'for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
-c 'for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt'
-c 'wc -l < $W/other-prs.txt'
-c 'comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l'
-c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l'
-c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l'
-c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l'
-c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
-c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l'
-
-echo "## plan ledgers"
-c 'find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l'
-c 'ls .dev/tasks/done/*/progress.md | wc -l'
-c 'for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
-c 'grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"'
-c 'n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
-c 'n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
diff --git a/.dev/estimation/evidence/source-survey.md b/.dev/estimation/evidence/source-survey.md
deleted file mode 100644
index 6f644c1fe..000000000
--- a/.dev/estimation/evidence/source-survey.md
+++ /dev/null
@@ -1,182 +0,0 @@
-# Other possible time sources (read-only survey)
-
-Snapshot the coverage counts were taken from: `4af79006e845` (55 records for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).
-
-Nothing was added to the dataset by this survey. "Identifies an issue" is yes only when the source carries an issue number in a field of its own, not in free text and not in a folder name.
-
-Every number below is copied from one run of `source-survey-commands.sh` (this folder), saved as `./artifacts/t9-survey-commands.out` of the plan package; the output file prints each command as `CMD: <text>` before its result. Each command block below is copied from the script, with the script line number after the `#`. The watcher and monitor files grow while those programs run, so a later run prints larger line counts. The snapshot issue lists that the coverage counts compare against are made first:
-
-```text
-jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt    # source-survey-commands.sh:17
-jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt    # source-survey-commands.sh:18
-wc -l < $W/pub.txt    # source-survey-commands.sh:19
-wc -l < $W/priv.txt    # source-survey-commands.sh:20
-```
-
-| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
-|---|---|---|---|---|
-| Orca worker records | yes (local runtime) | dispatches 2026-10-26 15:42:07 to 2026-11-20 02:47:17; runs created 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z | 3 of 55 IronClaude (by worktree folder or task text), 0 of 7 non-public | no (a worktree folder name and free task text) |
-| Issue-watcher audit records | yes (3 state folders) | 2026-11-25T14:40:04Z, when the first watcher store was created, to 2026-11-30T21:29:10Z, the last line read | 2 of 55 IronClaude, 0 of 7 non-public | yes (`issue` field of audit lines, 4 issues) |
-| Pull-request monitor run logs | yes (46 files) | folder stamps 20261023 to 20261130 on 29 of the 46 files; event timestamps 2026-11-24T18:21:52.834089+00:00 to 2026-11-30T07:52:11.983877+00:00 in the IronClaude files | 16 of 55 IronClaude by worktree folder name; 0 of 7 non-public | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
-| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | `created:` times 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z | 41 of 55 IronClaude and 1 of 7 non-public by a text mention | no |
-
-## Orca worker records
-
-- **Reachable:** yes. 53 supervised worker dispatches and 7 runs on this host.
-- **History depth:** `dispatchedAt` runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints it without a zone). 53 dispatches have a `completedAt`; 46 are `completed` and 7 `failed`; 41 carry a `lastHeartbeatAt` time and 12 have none. The 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z.
-- **Issue coverage count:** the dispatch fields read here (id, status, dispatch, completion and heartbeat times, worktree) hold no issue number. All 53 worker worktree paths contain `/IronClaude`; 51 are under `worktrees/IronClaude/`; 40 are in a folder named `issue-<N>`, and those folders name 3 distinct numbers (651 655 668), 2 of them snapshot issues (651 668). The 50 tasks of the 7 runs name 10 distinct numbers in their title, display name or spec when written as `#<N>` or `issue <N>`; 3 of them are snapshot issues (450 651 668) and 0 are among the 7 non-public records. 1 run objective names an issue. Counting the worktree folders and the task text together, 3 of the 55 IronClaude snapshot issues are reached.
-- **Identifies an issue:** no. The links are a worktree folder name and free text.
-- **Commands run** (all read-only; `W` is a private scratch folder under `.dev/estimation/local/` that the script removes on exit):
-
-```text
-orca --help | sed -n "1,3p"    # source-survey-commands.sh:23
-orca orchestration --help | sed -n "1,3p"    # source-survey-commands.sh:24
-orca orchestration task-list --help | sed -n "3,3p"    # source-survey-commands.sh:25
-orca orchestration worker-list --json > $W/workers.json    # source-survey-commands.sh:26
-orca orchestration run-list --json > $W/runs.json    # source-survey-commands.sh:27
-jq ".result.workers | length" $W/workers.json    # source-survey-commands.sh:28
-jq ".result.runs | length" $W/runs.json    # source-survey-commands.sh:29
-for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv    # source-survey-commands.sh:30
-wc -l < $W/dispatch.tsv    # source-survey-commands.sh:31
-cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:32
-cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:33
-awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:34
-awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:35
-awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l    # source-survey-commands.sh:36
-cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"    # source-survey-commands.sh:37
-cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"    # source-survey-commands.sh:38
-cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"    # source-survey-commands.sh:39
-cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt    # source-survey-commands.sh:40
-wc -l < $W/orca-issues.txt    # source-survey-commands.sh:41
-paste -sd" " - < $W/orca-issues.txt    # source-survey-commands.sh:42
-comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:43
-comm -12 $W/orca-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:44
-jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -    # source-survey-commands.sh:45
-jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"    # source-survey-commands.sh:46
-for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt    # source-survey-commands.sh:47
-for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l    # source-survey-commands.sh:48
-grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt    # source-survey-commands.sh:49
-wc -l < $W/task-issues.txt    # source-survey-commands.sh:50
-comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:51
-comm -12 $W/task-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:52
-comm -12 $W/task-issues.txt $W/priv.txt | wc -l    # source-survey-commands.sh:53
-sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l    # source-survey-commands.sh:54
-orca host list    # source-survey-commands.sh:55
-```
-
-## Issue-watcher audit records
-
-- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` defines `AuditLog` (line 125), `append` (line 132) and `_ROTATIONS = 4` (line 109); `cycle.py` builds `decision` lines with `approved_at` (lines 657 and 671); `record.py` names the store file `dispatch.json` (`STORE_FILE`, line 281) and defines `mark_launched` (line 580) and `mark_claimed` (line 654). The state folders on this host are `~/.local/state/superclaude/issue-watch/<non-public repository>/`, `IronClaude/` and `IronOrca/`; the IronClaude one also holds a rotated `audit.jsonl.1`.
-- **History depth:** `dispatch.json` `created_at` is 2026-11-25T14:40:16Z for IronClaude, 2026-11-25T14:40:11Z for <non-public repository> and 2026-11-25T14:40:04Z for IronOrca, and the oldest IronClaude line (in `audit.jsonl.1`) is 2026-11-25T14:40:17Z, so the files hold nothing older than that. The current IronClaude `audit.jsonl` has 993 lines from 2026-11-30T13:48:05Z to 2026-11-30T21:29:07Z; the <non-public repository> file has 7416 lines (first 2026-11-25T14:40:12Z, last 2026-11-30T21:29:04Z) and the IronOrca file 7407 lines (first 2026-11-25T14:40:05Z, last 2026-11-30T21:29:10Z).
-- **Issue coverage count:** the IronClaude files hold 7410 `cycle` lines and 12829 `decision` lines. The audit lines with an `issue` field name 4 distinct issues (326 409 517 837); 2 of them are snapshot issues (326 517). The `decision` reasons are 124 `approval_before_init` and 12705 `assigned_other`. Every `decision` line carries the keys `approval_event_id approved_at approver_id`, and its `approved_at` value is null in all of them (one command prints `12829 true,false`: the key is present and the value is not set), so 0 lines hold an approval time; 0 lines in the IronClaude and <non-public repository> files contain `"launched"`, 0 contain `"claimed"`, and `dispatch.json` holds 0 entries in all 3 folders. The <non-public repository> files name 0 distinct issues, so 0 of the 7 non-public records are covered.
-- **Identifies an issue:** yes, in the `issue` field of the audit lines, for 4 issues. It holds no launch or claim time for any snapshot issue.
-- **Commands run** (`A=$HOME/.local/state/superclaude/issue-watch`; the `wc`, `head`, `tail` and `jq` lines with a state folder name run once for each of IronClaude, <non-public repository> and IronOrca):
-
-```text
-grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py    # source-survey-commands.sh:58
-grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5    # source-survey-commands.sh:59
-grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py    # source-survey-commands.sh:60
-find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort    # source-survey-commands.sh:61
-wc -l < $A/$r/audit.jsonl    # source-survey-commands.sh:63
-head -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:64
-tail -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:65
-jq -r .created_at $A/$r/dispatch.json    # source-survey-commands.sh:66
-jq '.entries | length' $A/$r/dispatch.json    # source-survey-commands.sh:67
-head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts    # source-survey-commands.sh:69
-cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:70
-cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt    # source-survey-commands.sh:71
-wc -l < $W/watch-issues.txt    # source-survey-commands.sh:72
-paste -sd" " - < $W/watch-issues.txt    # source-survey-commands.sh:73
-comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:74
-comm -12 $W/watch-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:75
-cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:76
-cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l    # source-survey-commands.sh:77
-cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:78
-cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -    # source-survey-commands.sh:79
-cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""    # source-survey-commands.sh:80
-cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""    # source-survey-commands.sh:81
-cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l    # source-survey-commands.sh:82
-```
-
-## Pull-request monitor run logs
-
-- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_dir`, lines 400 and 403), and `models.py` defines the event names (for example `MONITOR_ARMED`, line 50). 46 such files exist under `/home/coder`: 31 under IronClaude folders (30 of them in IronClaude worktrees, 27 of those in folders named `issue-<N>...`), 9 under <non-public repository>, 5 under `orca-port-evidence` and 1 under `.local/state`. The files do not share one key set: of the keys the survey reads, the files hold `event event_type pr pr_number repo timestamp ts`. The pull request number is in `pr_number` or in `pr` (a plain number in 11 lines, an object with the keys `base head number repo url` in 178 lines), the event name in `event_type` or `event`, and the time in `timestamp` or `ts`.
-- **History depth:** 29 of the 46 files sit in a folder whose name has a stamp in the form `pr-<N>-<8 digits>...`; those stamps run from 20261023 to 20261130. The first and last event time (read from `timestamp`, else `ts`) in the IronClaude files are 2026-11-24T18:21:52.834089+00:00 and 2026-11-30T07:52:11.983877+00:00. The 4 most common event types in those files are 401 `poll_result`, 55 `rereview_requested`, 51 `reply_posted` and 47 `thread_resolved`; they mark the review-and-merge phase of a pull request, not the working time before it.
-- **Issue coverage count:** the file names a pull request number. The IronClaude worktree folders named `issue-<N>` hold 19 distinct issue numbers, 16 of them among the 55 snapshot issues. The 9 <non-public repository> files name 9 distinct pull request numbers (given as a count only, because <non-public repository> is not a public repository). All 15 files outside IronClaude folders (<non-public repository>, `orca-port-evidence` and `.local/state`) name 15 distinct numbers together, and 0 of them equals a merged pull request number of the 7 non-public records (0 of 7). A matching number would only be a lead, because pull request numbers repeat across repositories, so 0 means none of the 7 records can be covered.
-- **Identifies an issue:** no; the number is a pull request number (`pr_number` or `pr`), and 0 keys in any file have a name containing `issue`. The issue is reached through the linked pull request, which the dataset records already hold.
-- **Commands run** (`W` as above):
-
-```text
-grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py    # source-survey-commands.sh:85
-grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3    # source-survey-commands.sh:86
-find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt    # source-survey-commands.sh:87
-wc -l < $W/prmon.txt    # source-survey-commands.sh:88
-sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:89
-grep -c "/worktrees/IronClaude/" $W/prmon.txt    # source-survey-commands.sh:90
-grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt    # source-survey-commands.sh:91
-sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt    # source-survey-commands.sh:92
-wc -l < $W/stamps.txt    # source-survey-commands.sh:93
-sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -    # source-survey-commands.sh:94
-for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -    # source-survey-commands.sh:95
-for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:96
-for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -    # source-survey-commands.sh:97
-for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue    # source-survey-commands.sh:98
-grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt    # source-survey-commands.sh:99
-wc -l < $W/prmon-issues.txt    # source-survey-commands.sh:100
-comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:101
-for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:102
-for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:103
-jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt    # source-survey-commands.sh:104
-for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:105
-for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt    # source-survey-commands.sh:106
-wc -l < $W/other-prs.txt    # source-survey-commands.sh:107
-comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l    # source-survey-commands.sh:108
-for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l    # source-survey-commands.sh:109
-for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:110
-for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:111
-for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:112
-for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l    # source-survey-commands.sh:113
-```
-
-## Plan ledgers (`progress.md` under `.dev/tasks/done/`)
-
-- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
-- **History depth:** the first line of a ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a date-time, so a ledger gives a creation time, not task durations.
-- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package, and 1 of the 7 non-public ones is named as `<non-public repository>#<N>`, `<non-public repository>#<N>` (or the `/issues/<N>` and `/pull/<N>` forms). These are mentions, not identifications.
-- **Identifies an issue:** no.
-- **Commands run:**
-
-```text
-find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l    # source-survey-commands.sh:116
-ls .dev/tasks/done/*/progress.md | wc -l    # source-survey-commands.sh:117
-for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:118
-grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"    # source-survey-commands.sh:119
-n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:120
-n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:121
-```
-
-## UNVERIFIED sources
-
-- **Orca servers on other hosts.**
-  - Command tried: `orca host list`
-  - Output: `local       this machine (d1ece4c1dc64)  linux    ->  --host local`
-  - Only this host is listed. Records on a machine that is not paired with this one cannot be listed and are not counted.
-- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and under `.local/state` (1 file).** The 5 `orca-port-evidence` files name 5 distinct pull request numbers in 2 repositories other than IronClaude (counts only, because those repositories are not public), and the `.local/state` file names no repository, so neither can be tied to an IronClaude snapshot record, and their event times are not counted.
-  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l`
-  - Output: `5` (5 distinct pull request numbers)
-  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l`
-  - Output: `2` (2 distinct repositories)
-  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l`
-  - Output: `1` (1 pull request number, in a repository that is not named)
-  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l`
-  - Output: `0`
-  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -`
-  - Output: `7 null` (the `timestamp` key is present and holds null in every line, so the file has no event time)
-- **Pull-request monitor logs on other machines.**
-  - Command tried: `find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt`
-  - Output: nothing printed; the list was then counted with `wc -l < $W/prmon.txt`, which printed `46` (files). The search covers this host only.
-- **Coverage of the 7 non-public snapshot records by plan ledgers and by <non-public repository> monitor logs.** The ledger figure is a text match only, and the monitor figure rests on a match of pull request numbers only.
-  - Command tried: `n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n`
-  - Output: `1`
-  - Command tried: `comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l`
-  - Output: `0`
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
deleted file mode 100644
index 61066f305..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
+++ /dev/null
@@ -1,225 +0,0 @@
-## snapshot 4af79006e845
-CMD: jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt
-CMD: jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt
-CMD: wc -l < $W/pub.txt
-55
-CMD: wc -l < $W/priv.txt
-7
-## orca worker records
-CMD: orca --help | sed -n "1,3p"
-orca
-
-Usage: orca <command> [options]
-CMD: orca orchestration --help | sed -n "1,3p"
-orca orchestration
-
-Usage: orca orchestration <command> [options]
-CMD: orca orchestration task-list --help | sed -n "3,3p"
-Usage: orca orchestration task-list [--status <status>] [--ready] [--brief] [--run <run_id>] [--from <handle>] [--json]
-CMD: orca orchestration worker-list --json > $W/workers.json
-CMD: orca orchestration run-list --json > $W/runs.json
-CMD: jq ".result.workers | length" $W/workers.json
-53
-CMD: jq ".result.runs | length" $W/runs.json
-7
-CMD: for id in $(jq -r ".result.workers[].dispatchId" $W/workers.json); do orca orchestration worker-show --dispatch "$id" --json | jq -r "[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.dispatch.lastHeartbeatAt // \"none\"), (.result.worker.worktreeId // \"none\")] | @tsv"; done > $W/dispatch.tsv
-CMD: wc -l < $W/dispatch.tsv
-53
-CMD: cut -f3 $W/dispatch.tsv | sort | sed -n "1p;\$p" | paste -sd" " -
-2026-10-26 15:42:07 2026-11-20 02:47:17
-CMD: cut -f2 $W/dispatch.tsv | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-46 completed;7 failed
-CMD: awk -F"\t" "\$4 != \"\"" $W/dispatch.tsv | wc -l
-53
-CMD: awk -F"\t" "\$5 != \"none\"" $W/dispatch.tsv | wc -l
-41
-CMD: awk -F"\t" "\$5 == \"none\"" $W/dispatch.tsv | wc -l
-12
-CMD: cut -f6 $W/dispatch.tsv | grep -c "/IronClaude"
-53
-CMD: cut -f6 $W/dispatch.tsv | grep -c "/worktrees/IronClaude/"
-51
-CMD: cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"
-40
-CMD: cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt
-CMD: wc -l < $W/orca-issues.txt
-3
-CMD: paste -sd" " - < $W/orca-issues.txt
-651 655 668
-CMD: comm -12 $W/orca-issues.txt $W/pub.txt | paste -sd" " -
-651 668
-CMD: comm -12 $W/orca-issues.txt $W/pub.txt | wc -l
-2
-CMD: jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -
-2026-10-20T15:04:44Z 2026-11-25T14:44:03Z
-CMD: jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"
-1
-CMD: for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt
-CMD: for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l
-50
-CMD: grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt
-CMD: wc -l < $W/task-issues.txt
-10
-CMD: comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -
-450 651 668
-CMD: comm -12 $W/task-issues.txt $W/pub.txt | wc -l
-3
-CMD: comm -12 $W/task-issues.txt $W/priv.txt | wc -l
-0
-CMD: sort -u $W/orca-issues.txt $W/task-issues.txt | comm -12 - $W/pub.txt | wc -l
-3
-CMD: orca host list
-local       this machine (d1ece4c1dc64)  linux    ->  --host local
-## issue-watcher audit records
-CMD: grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py
-109:_ROTATIONS = 4
-125:class AuditLog:
-132:    def append(self, line: dict) -> None:
-152:        for n in range(_ROTATIONS - 1, 0, -1):
-CMD: grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5
-657:        approved_at: datetime | None,
-660:        return audit.decision_line(
-671:            approved_at=None if approved_at is None else format_utc(approved_at),
-678:            ids = (a.approver_id, a.approval_event_id, a.approved_at)
-680:            ids = (e.approver_id, e.approval_event_id, e.approved_at)
-CMD: grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py
-281:STORE_FILE = "dispatch.json"
-356:            data = (self.state_dir / STORE_FILE).read_bytes()
-375:        path = self.state_dir / STORE_FILE
-580:def mark_launched(doc: StoreDoc, n: int, operation_id: str, now: datetime) -> StoreDoc:
-654:def mark_claimed(
-773:    for path in (state_dir / STORE_FILE, lock_path):
-CMD: find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort
-/home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl
-/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl
-/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl.1
-/home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl
-CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl
-993
-CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
-2026-11-30T13:48:05Z
-CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
-2026-11-30T21:29:07Z
-CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
-2026-11-25T14:40:16Z
-CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
-0
-CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl
-7416
-CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
-2026-11-25T14:40:12Z
-CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
-2026-11-30T21:29:04Z
-CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
-2026-11-25T14:40:11Z
-CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
-0
-CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl
-7407
-CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
-2026-11-25T14:40:05Z
-CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
-2026-11-30T21:29:10Z
-CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
-2026-11-25T14:40:04Z
-CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
-0
-CMD: head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts
-2026-11-25T14:40:17Z
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-7410 cycle;12829 decision
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt
-CMD: wc -l < $W/watch-issues.txt
-4
-CMD: paste -sd" " - < $W/watch-issues.txt
-326 409 517 837
-CMD: comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -
-326 517
-CMD: comm -12 $W/watch-issues.txt $W/pub.txt | wc -l
-2
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-124 approval_before_init;12705 assigned_other
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l
-0
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | [has(\"approved_at\"), (.approved_at != null)] | @csv" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-12829 true,false
-CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | keys[]" | grep approv | sort -u | paste -sd" " -
-approval_event_id approved_at approver_id
-CMD: cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""
-0
-CMD: cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""
-0
-CMD: cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l
-0
-## pull-request monitor run logs
-CMD: grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py
-3:The append-only ``monitor-run-<PR>.jsonl`` is AUTHORITATIVE; ``state.snapshot.json``
-88:        self.jsonl_path = self.output_dir / f"monitor-run-{pr_number}.jsonl"
-400:    def default_output_dir(
-403:        """Default ``<output-dir>`` = ``<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/`` (§11.2).
-CMD: grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3
-50:    MONITOR_ARMED = "monitor_armed"
-63:    ROUND_INCREMENTED = "round_incremented"
-81:    TERMINAL_CLEAN = "terminal_clean"
-CMD: find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt
-CMD: wc -l < $W/prmon.txt
-46
-CMD: sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-1 .local/state;9 <non-public repository>;31 IronClaude;5 orca-port-evidence
-CMD: grep -c "/worktrees/IronClaude/" $W/prmon.txt
-30
-CMD: grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt
-27
-CMD: sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt
-CMD: wc -l < $W/stamps.txt
-29
-CMD: sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -
-20261023 20261130
-CMD: for p in $(cat $W/prmon.txt); do jq -r "keys[]" $p; done | sort -u | grep -xE "pr|pr_number|repo|timestamp|ts|event_type|event" | paste -sd" " -
-event event_type pr pr_number repo timestamp ts
-CMD: for p in $(cat $W/prmon.txt); do jq -r "select(has(\"pr\")) | .pr | type" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-11 number;178 object
-CMD: for p in $(cat $W/prmon.txt); do jq -r "select((.pr | type) == \"object\") | .pr | keys[]" $p; done | sort -u | paste -sd" " -
-base head number repo url
-CMD: for p in $(cat $W/prmon.txt); do jq -r ".. | objects | keys[]" $p; done | grep -ci issue
-0
-CMD: grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt
-CMD: wc -l < $W/prmon-issues.txt
-19
-CMD: comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l
-16
-CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.timestamp // .ts // empty)" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -
-2026-11-24T18:21:52.834089+00:00 2026-11-30T07:52:11.983877+00:00
-CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r "(.event_type // .event // empty)" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -
-401 poll_result;55 rereview_requested;51 reply_posted;47 thread_resolved
-CMD: jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt
-CMD: for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l
-9
-CMD: for p in $(grep -v "/IronClaude/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u > $W/other-prs.txt
-CMD: wc -l < $W/other-prs.txt
-15
-CMD: comm -12 $W/other-prs.txt $W/priv-prs.txt | wc -l
-0
-CMD: for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -un | wc -l
-5
-CMD: for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r "(.repo // (if (.pr | type) == \"object\" then .pr.repo else empty end)) // empty" $p; done | sort -u | wc -l
-2
-CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r "(.pr_number // (if (.pr | type) == \"object\" then .pr.number else .pr end)) // empty" $p; done | sort -u | wc -l
-1
-CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp" $p; done | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
-7 null
-CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".repo // empty" $p; done | sort -u | wc -l
-0
-## plan ledgers
-CMD: find .dev/tasks/done -mindepth 1 -maxdepth 1 -type d | wc -l
-113
-CMD: ls .dev/tasks/done/*/progress.md | wc -l
-112
-CMD: for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -
-created: 2026-10-23T19:01:39Z created: 2026-11-26T18:49:55Z
-CMD: grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"
-1
-CMD: n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n
-41
-CMD: n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n
-1

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:45 anchor=/home/coder/workspaces/IronClaude/.dev/pr-monitor/pr-286-20261023T160247Z/monitor-run-286.jsonl:1 chk=n,y,n,n family=pr-monitor-reachability first=A1 origin=unknown: the survey said no PR monitor run log exists on this host; 46 monitor-run-*.jsonl files exist
F1.2 sev=blocking trigger=B2 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:71 anchor=src/superclaude/cli/issue_watch/audit.py:109 chk=n,y,n,n family=watcher-history-cause first=A1 origin=unknown: rotation keeps four files; the watcher stores were created 2026-11-25, so no older history existed
F1.3 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:18 anchor="orca orchestration worker-show --dispatch <id> --json: .result.worker.worktreeId is an IronClaude path for 53 of 53; 40 of 53 are under worktrees/IronClaude/issue-<N>*" chk=n,y,n,n family=orca-link-counts first=A1 origin=unknown: wrong counts of Orca dispatches linked to issue folders
F1.4 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:48 anchor="identifies an issue (yes or no)" chk=y,n,n,n family=pr-monitor-identifies first=A1 origin=unknown: not a yes or no
F1.5 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:62 anchor="the exact commands run" chk=y,n,n,n family=inexact-commands first=A1 origin=unknown: commands with placeholders and paraphrases
F1.6 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:51 anchor=src/superclaude/pr_submit/run_log.py:88 chk=n,y,n,n family=pr-monitor-reachability first=A1 origin=unknown: the search patterns never match monitor-run-<PR>.jsonl
F1.7 sev=blocking trigger=B4 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:69 anchor="anything that cannot be read is marked UNVERIFIED with the command that was tried and its output" chk=n,n,n,y family=unverified-without-command first=A1 origin=unknown: UNVERIFIED entries with no command and output
F2.1 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:35 anchor="the exact commands run" chk=y,n,n,n family=inexact-commands fix=Replace the paraphrases at lines 35 and 54 and the <file> placeholder at line 55 with the literal commands (for line 55, copy source-survey-commands.sh:59-60 word for word). Then either add the commands of lines 21, 35, 36 and 51 to source-survey-commands.sh or drop the line-5 sentence "The commands listed in each section are copied from that script" covers="the exact commands run" first=A2 origin=fix-induced: commands still not exact (line 35 "grep -n over ... cycle.py for <pattern>", line 54 "comm -12 against the snapshot issue numbers", line 55 <file>); line 5 says every command is copied from the script but those at lines 21, 35, 36 and 51 are not
F2.2 sev=blocking trigger=B4 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:73 anchor="anything that cannot be read is marked UNVERIFIED with the command that was tried and its output" chk=n,n,n,y family=unverified-without-command fix=For the 9 <non-public repository> logs and the 5 orca-port-evidence logs, either run a counts-only read (jq -r '.pr_number' <exact path> matched against the pull-request links in the local snapshot, committing counts only) or record the command tried and its output. Also add two unlisted gaps under the heading, each with its command and output: the non-public ledger coverage (line 61 says "No non-public record was checked") and ~/.local/state/pr-monitor/pr-12/monitor-run-12.jsonl (repository unknown, never counted) covers="anything that cannot be read is marked UNVERIFIED with the command that was tried and its output" first=A2 origin=fix-induced: the entry has no command and no output; the files are readable
F2.3 sev=blocking trigger=B2 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:71 anchor="orca orchestration task-list --help: Usage: orca orchestration task-list [--status <status>] [--ready] [--brief] [--run <run_id>] [--from <handle>] [--json]; orca orchestration task-list --run run_bb0ee03bac1f --json returned ok:true with 48 tasks and bound no Run" chk=n,y,n,n family=orca-task-text fix=Run orca orchestration task-list --run <id> --json for each of the 7 run ids from run-list. Count the snapshot issues named in task_title, display_name and spec (counts only), add them to the Orca coverage count at line 18 and in the table at line 9, and remove this UNVERIFIED entry first=A2 origin=fix-induced: the stated reason that binding a run would change session state is false; the --run flag reads tasks without binding (48 tasks in run_bb0ee03bac1f, 2 in run_3eaccd9871de) and they name issues 651, 655, 665, 668 and #442, #450, #649, #650, #658, #662; issue 450 is in the snapshot
F2.4 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:47 anchor=src/superclaude/pr_submit/run_log.py:403 chk=n,y,n,n family=pr-monitor-history-depth fix=Read the folder dates with a pattern that accepts every stamp form present, including the default pr-<N>-<YYYYMMDDHHMMSS> and the dashed and short forms. Say how many of the 46 folders carry a stamp, correct the end date at line 47 and in the table at line 11, and cite run_log.py:400-413 for the default folder instead of lines 82-88 first=A2 origin=fix-induced: the claim that folder stamps run 20261023T160247Z to 20261129T011207Z is false; the pattern matches 10 of 46 paths; later folders exist (pr-936-20261129044622, pr-947-20261130)
F2.5 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:46 anchor=/home/coder/workspaces/worktrees/IronClaude/planning-protocol/.dev/pr-monitor/pr-893-20261126T171651Z/monitor-run-893.jsonl:1 chk=n,y,n,n family=pr-monitor-folder-count fix=At line 46 say "30 in IronClaude worktrees, 27 of them in folders named issue-<N>", and at line 48 refer to the 27 files first=A2 origin=fix-induced: only 27 of the 30 worktree files are in folders named issue-<N>
F2.6 sev=blocking trigger=B3 ac=scope at=.dev/estimation/evidence/source-survey-commands.sh:6 anchor=.dev/estimation/evidence/source-survey-commands.sh:6 chk=n,n,y,y family=tmp-private-write fix=Drop line 6 and count with wc -l < $E/local/$SID/dataset.jsonl; keep the other scratch lists in pipes or in a mktemp -d folder that a cleanup trap removes, and remove the > /tmp/... forms from survey lines 22-23 covers="Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under .dev/estimation/local/" first=A2 origin=fix-induced: the script writes the issue numbers of the non-public records to /tmp/snap_priv.txt (world readable) and eight more scratch files outside the allowed locations
F2.7 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out:5 anchor="Every stored file ends with exactly one newline and has no trailing spaces" chk=n,n,n,y family=trailing-spaces fix=Strip the trailing spaces (regenerate the file through sed 's/ *$//') first=A2 origin=fix-induced: 10 lines of t9-survey-commands.out end in a space (the script's tr '\n' ' ' joins)
F3.1 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:95 anchor=.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out:151 chk=n,y,n,n family=pr-monitor-folder-count fix=At survey line 95, write "The 27 files in worktree folders named issue-<N>... (19 distinct folders) hold 19 distinct IronClaude issue numbers" first=A3 origin=new: line 95 says "The 27 worktree folders named issue-<N>..."; the 27 counts file paths, which sit in 19 distinct folders
F3.2 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:65 anchor=.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out:118 chk=n,y,n,n family=watcher-count-provenance fix=Copy the saved run's figures from t9-survey-commands.out:118 and :125 (7,374 cycle, 12,757 decision, 12,633 assigned_other) covers="the exact commands run" first=A3 origin=new: the survey gives 12,751 decision, 7,371 cycle and 12,627 assigned_other, which appear nowhere in the saved output (7374 cycle;12757 decision; 124 approval_before_init;12633 assigned_other); survey line 7 says every number comes from the saved run
F3.3 sev=blocking trigger=B1 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:27 anchor="the exact commands run" chk=y,n,n,n family=orca-split-no-command fix=Either add two commands to source-survey-commands.sh and to the Orca command block, then rerun and copy the output, or drop the two splits (the main checkout versus worktree split of column 6 of dispatch.tsv; the task count per run id) covers="the exact commands run" first=A3 origin=new: the splits "2 in the main checkout, 51 in worktrees" and "48 in run_bb0ee03bac1f, 2 in run_3eaccd9871de" come from no command in the script or its saved output
F4.1 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:103 anchor=/home/coder/workspaces/<non-public repository>/.dev/plans/top9-issues-20261001/aienv-t2/pr-monitor/monitor-run-288.jsonl:1 chk=n,y,n,n family=pr-monitor-key-schema fix=Count <non-public repository> and orca-port-evidence PR numbers from the keys those files hold (`pr`, or `payload.number` in the orca-port files, plus `pr_number` in `pr-540`), not from `.pr_number` alone. Correct "2 distinct pull request numbers" to the real figure (9 in the <non-public repository> files, range redacted: counts only). Rerun the script and save the new output. Add the key variants to the "Identifies an issue" line. covers="how many of the issues in the finalized Task 8 snapshot it covers" first=A4 origin=new: line 103 says the <non-public repository> files name 2 distinct pull request numbers. 8 of the 9 <non-public repository> files hold `pr` (8 pull request numbers, redacted: counts only) and `pr_number` is null there, so the script's `jq -r ".pr_number"` counted `null` plus 540. The "0 of 7" overlap stays true (a live check gave 0), but the stated basis is wrong.
F4.2 sev=blocking trigger=B2 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:155 anchor=/home/coder/workspaces/<non-public repository>/.dev/plans/top9-issues-20261001/aienv-t2/pr-monitor/monitor-run-288.jsonl:1 chk=n,y,n,n family=pr-monitor-key-schema fix=Rewrite the entry at lines 155-161. The 5 `orca-port-evidence` files hold PRs 5 numbers, redacted: counts only (`jq -r ".pr_number"` returned null for 3 of them). The `repo` key (<non-public repository> files) and `payload.repo` (orca-port files) do name a repository. In the `.local/state/pr-monitor/pr-12` file `timestamp` exists with a null value, so "has no `timestamp` key" is wrong. covers="anything that cannot be read is marked UNVERIFIED with the command that was tried and its output" first=A4 origin=new: line 155 says the keys "name no repository", line 157 reads the output `3` as "3 distinct pull request numbers", and line 161 says the file has no `timestamp` key. All three are false against the live files.
F4.3 sev=blocking trigger=B4 ac=scope at=.dev/estimation/evidence/source-survey.md:103 anchor="committed outputs for such repositories hold counts and distributions only" chk=n,n,n,y family=nonpublic-pr-numbers fix=At line 103 replace the list "(<9 pull request numbers of a non-public repository, redacted: counts only>)" with the count only. At line 164 replace the output `<5 pull request numbers of non-public repositories, redacted: counts only>` with a count. In `source-survey-commands.sh` lines 103, 107, 109 and 111 pipe the numbers through `wc -l` instead of `paste`. Rerun the script and regenerate `t9-survey-commands.out`, which also prints the numbers at its lines 536 and 543. covers="Per-record data, raw JSON and transcript-derived figures of a non-public repository are written only under .dev/estimation/local/" first=A4 origin=fix-induced: `gh repo view <non-public repository>` reports PRIVATE. The committed survey and the saved output list the PR numbers found in <non-public repository>'s monitor logs, and line 3 of the survey says "non-public figures are counts only".
F4.4 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:71 anchor=/home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl:1 chk=n,y,n,n family=watcher-approved-at-null fix=At line 71 write "every decision line carries an `approved_at` key (with the keys `approval_event_id` and `approver_id`), and its value is null in all of them, so no line holds an approval time". Keep the command output of 0 as the count of non-null values. covers="the issue-watcher audit records ... (`approved_at`, `launched`, `claimed` events and where the files live)" first=A4 origin=late: line 71 says "0 lines have an `approved_at`". The first line of `audit.jsonl` holds `"approved_at": null`, and all 12817 decision lines hold that key. The command `select(.approved_at != null)` counts non-null values only.
F5.2 sev=blocking trigger=B2 ac=T9.AC1 at=.dev/estimation/evidence/source-survey.md:103 anchor=/home/coder/workspaces/IronClaude/.dev/research/crash-recovery-cleanup-20260618/pr173/wf_3cd03e8d-30a-12/.dev/pr-monitor/pr-173-augment-remediation-2026-06-12/monitor-run-173.jsonl:1 chk=n,y,n,n family=pr-monitor-reachability fix=Either rerun with a deeper limit and pruning (`find /home/coder -maxdepth 16 ( -name node_modules -o -name .git ) -prune -o -name "monitor-run-*.jsonl" -print`) and count distinct files by checksum, or word line 103 as "46 files within 8 levels". Then add that 127 paths exist in total, which are the 46 plus 81 deeper copies (40 copies of 8 <non-public repository> logs, 41 copies of one tracked pr-173 research file from 2026-06-12 with no timestamp). covers="reachable ... how far back it goes" first=A5 origin=new: line 103 says "46 such files exist under `/home/coder`". A deeper find returns 127. The `-maxdepth 8` limit appears in the command but not as a limit in the claim.
F5.3 sev=blocking trigger=B2 ac=T9.AC2 at=.dev/estimation/evidence/source-survey.md:164 anchor="gh repo view IronbellyOrg/IronOrca --json visibility: PUBLIC; <non-public repository>: PRIVATE" chk=n,y,n,n family=orca-port-visibility fix=Reword line 164 to say the 5 files name 5 numbers in 2 repositories other than IronClaude, one of them public (IronOrca) and one private (<non-public repository>), and that the figures are given as counts only. covers="UNVERIFIED sources ... with the reason" first=A5 origin=new: line 164 says "counts only, because those repositories are not public". The second repository (IronOrca) is public by `gh`.

Saved-probe re-check hit locations (may be empty): probe re-run (hit locations of the saved probe):
.dev/estimation/evidence/source-survey.md:3
.dev/estimation/evidence/source-survey.md:20
.dev/estimation/evidence/source-survey.md:104
.dev/estimation/evidence/source-survey.md:164


Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
