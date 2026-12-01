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
index 000000000..7d8448863
--- /dev/null
+++ b/.dev/estimation/evidence/source-survey.md
@@ -0,0 +1,160 @@
+# Other possible time sources (read-only survey)
+
+Snapshot the coverage counts were taken from: `4af79006e845` (62 included records: 55 for `IronbellyOrg/IronClaude`, 7 for non-public repositories; non-public figures are counts only).
+
+Nothing was added to the dataset by this survey. "Identifies an issue" is yes only when the source carries an issue number in a field of its own, not in free text and not in a folder name.
+
+Every number below comes from one run of `source-survey-commands.sh` (this folder), saved as `./artifacts/t9-survey-commands.out` of the plan package; the output file prints each command as `CMD: <text>` before its result. Each command block below is copied from the script, with the script line number after the `#`. The numbers of the watcher files grow while the watcher runs, so a later run prints slightly larger line counts. The snapshot issue lists that the coverage counts compare against are made first:
+
+```text
+jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt    # source-survey-commands.sh:17
+jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt    # source-survey-commands.sh:18
+wc -l < $W/pub.txt    # source-survey-commands.sh:19
+wc -l < $E/local/$SID/dataset.jsonl    # source-survey-commands.sh:20
+```
+
+| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
+|---|---|---|---|---|
+| Orca worker records | yes (local runtime) | dispatches 2026-10-26 to 2026-11-20; runs created 2026-10-20 to 2026-11-25 | 3 of 55 IronClaude (by worktree folder or task text), 0 of 7 non-public | no (a worktree folder name and free task text) |
+| Issue-watcher audit records | yes (three state folders) | 2026-11-25, when the watcher stores were created, to now | 2 of 55 IronClaude, 0 of 7 non-public | yes (`issue` field of `decision` lines, 4 issues) |
+| Pull-request monitor run logs | yes (46 files) | folder stamps 2026-10-23 to 2026-11-30 on 29 of 46 folders; event timestamps 2026-11-24 to 2026-11-30 | 16 of 55 IronClaude by worktree folder name; 0 of 7 non-public | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | headers 2026-10-23 to 2026-11-26 | 41 of 55 IronClaude and 1 of 7 non-public by a text mention | no |
+
+## Orca worker records
+
+- **Reachable:** yes. 53 supervised worker dispatches and 7 runs on this host.
+- **History depth:** `dispatchedAt` runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints it without a zone); all 53 have a `completedAt`; 46 are `completed` and 7 `failed`; 41 of the 53 carry a `lastHeartbeatAt` time and 12 hold null. The 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z.
+- **Issue coverage count:** the dispatch record names no issue. All 53 worker worktrees (`.result.worker.worktreeId`) are IronClaude paths (2 in the main checkout, 51 in worktrees); 40 are in a folder named `issue-<N>`, with 3 distinct numbers (651, 655, 668), 2 of them among the 55 snapshot issues. The 50 orchestration tasks of the 7 runs (48 in `run_bb0ee03bac1f`, 2 in `run_3eaccd9871de`) name 10 distinct issue numbers in their title, display name or spec; 3 of them are among the 55 snapshot issues (450, 651, 668) and none is among the 7 non-public ones. One run objective names issues. Together 3 of the 55 IronClaude snapshot issues are reached.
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
+cut -f6 $W/dispatch.tsv | grep -c IronClaude    # source-survey-commands.sh:36
+cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"    # source-survey-commands.sh:37
+cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt    # source-survey-commands.sh:38
+paste -sd" " - < $W/orca-issues.txt    # source-survey-commands.sh:39
+comm -12 $W/orca-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:40
+jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -    # source-survey-commands.sh:41
+jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"    # source-survey-commands.sh:42
+for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt    # source-survey-commands.sh:43
+for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l    # source-survey-commands.sh:44
+grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt    # source-survey-commands.sh:45
+wc -l < $W/task-issues.txt    # source-survey-commands.sh:46
+comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:47
+comm -12 $W/task-issues.txt $W/priv.txt | wc -l    # source-survey-commands.sh:48
+orca host list    # source-survey-commands.sh:49
+```
+
+## Issue-watcher audit records
+
+- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` (`AuditLog`, line 125; `_ROTATIONS = 4`, line 109) appends `<state_dir>/audit.jsonl` and keeps rotations `.1` to `.4`; `cycle.py` writes the `decision` lines (`approved_at`, line 657-680) and `record.py` keeps the launched and claimed entries in `<state_dir>/dispatch.json` (`STORE_FILE`, line 281; `mark_launched` line 580, `mark_claimed` line 654). State folders on this host: `~/.local/state/superclaude/issue-watch/{IronClaude,<non-public repository>,IronOrca}/`.
+- **History depth:** the watcher stores were created on 2026-11-25 (`dispatch.json` `created_at` 14:40:16Z for IronClaude, 14:40:11Z for <non-public repository>, 14:40:04Z for IronOrca), so no older history ever existed. The oldest IronClaude line is in `audit.jsonl.1` at 2026-11-25T14:40:17Z; only one rotation (`.1`) has happened.
+- **Issue coverage count:** the `decision` lines (12,751 in the IronClaude files at the time of the run, with 7,371 `cycle` lines) name 4 distinct IronClaude issues (326, 409, 517, 837); 2 are among the 55 snapshot issues (326, 517). They record skips (`assigned_other` 12,627, `approval_before_init` 124), none has an `approved_at`, no line says `launched` or `claimed`, and `dispatch.json` holds 0 entries in all three folders. The <non-public repository> folder names no issue (0 of the 7 non-public records).
+- **Identifies an issue:** yes, in the `issue` field of `decision` lines, for 4 issues. It holds no launch or claim time for any snapshot issue.
+- **Commands run** (`A=$HOME/.local/state/superclaude/issue-watch`; the five `wc`, `head`, `tail` and `jq` lines with `$r` run for `r` in IronClaude, <non-public repository>, IronOrca):
+
+```text
+grep -n -E "_ROTATIONS|class AuditLog|def append" src/superclaude/cli/issue_watch/audit.py    # source-survey-commands.sh:52
+grep -n -E "approved_at|decision_line" src/superclaude/cli/issue_watch/cycle.py | head -5    # source-survey-commands.sh:53
+grep -n -E "STORE_FILE|def mark_claimed|def mark_launched" src/superclaude/cli/issue_watch/record.py    # source-survey-commands.sh:54
+find ~ -maxdepth 6 -name "audit.jsonl*" -path "*issue-watch*" | sort    # source-survey-commands.sh:55
+wc -l < $A/$r/audit.jsonl    # source-survey-commands.sh:57
+head -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:58
+tail -1 $A/$r/audit.jsonl | jq -r .ts    # source-survey-commands.sh:59
+jq -r .created_at $A/$r/dispatch.json    # source-survey-commands.sh:60
+jq '.entries | length' $A/$r/dispatch.json    # source-survey-commands.sh:61
+head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts    # source-survey-commands.sh:63
+cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:64
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt    # source-survey-commands.sh:65
+paste -sd" " - < $W/watch-issues.txt    # source-survey-commands.sh:66
+comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -    # source-survey-commands.sh:67
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:68
+cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l    # source-survey-commands.sh:69
+cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"launched\""    # source-survey-commands.sh:70
+cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c "\"claimed\""    # source-survey-commands.sh:71
+cat $A/<non-public repository>/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -un | wc -l    # source-survey-commands.sh:72
+```
+
+## Pull-request monitor run logs
+
+- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` writes `monitor-run-<PR>.jsonl` (line 88) into the default folder `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/` (`default_output_dir`, lines 400-413), and `models.py` defines the event types. 46 such files exist under `/home/coder`: 31 in IronClaude folders (1 in the main checkout, 30 in IronClaude worktrees, 27 of those in folders named `issue-<N>…`), 9 in <non-public repository> folders, 5 in `orca-port-evidence` and 1 in `~/.local/state/pr-monitor/pr-12/`.
+- **History depth:** 29 of the 46 folders carry a stamp in the form `pr-<N>-<YYYYMMDD…>`; those stamps run from 20261023 to 20261130 (the shape command lists every folder name with digits turned into 9: 12 are `pr-<N>-<14 digits>`, 10 are `pr-<N>-<8 digits>T<6 digits>Z`, 7 have another stamp form; the other 17 have no stamp in that form, 8 of them named just `pr-monitor` and 5 with a prefix such as `coder-pr-<N>-<14 digits>`). The first and last event `timestamp` of the IronClaude logs are 2026-11-24T18:21:52Z and 2026-11-30T07:52:11Z (a log without a `timestamp` key is not counted there). The events (401 `poll_result`, 55 `rereview_requested`, 51 `reply_posted`, 47 `thread_resolved`) mark the review-and-merge phase of a pull request, not the working time before it.
+- **Issue coverage count:** the file names a pull request number. The 27 worktree folders named `issue-<N>…` hold 19 distinct IronClaude issue numbers, 16 of them among the 55 snapshot issues. The 9 <non-public repository> files name 2 distinct pull request numbers and none is a pull request linked to the 7 non-public snapshot records (0 of 7).
+- **Identifies an issue:** no; the field is `pr_number`. The issue is reached through the linked pull request, which the dataset records already hold.
+- **Commands run** (`W` as above):
+
+```text
+grep -n -E "monitor-run-|pr-.*YYYYMMDD|def default_output_dir" src/superclaude/pr_submit/run_log.py    # source-survey-commands.sh:75
+grep -n -E "MONITOR_ARMED|ROUND_INCREMENTED|TERMINAL_CLEAN" src/superclaude/pr_submit/models.py | head -3    # source-survey-commands.sh:76
+find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt    # source-survey-commands.sh:77
+wc -l < $W/prmon.txt    # source-survey-commands.sh:78
+sed -E "s#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#; s#^/home/coder/\.local/.*#.local/state#" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:79
+grep -c "/worktrees/IronClaude/" $W/prmon.txt    # source-survey-commands.sh:80
+grep -cE "/worktrees/IronClaude/issue-[0-9]+[^/]*/" $W/prmon.txt    # source-survey-commands.sh:81
+sed -E "s|/monitor-run-[0-9]+\.jsonl\$||; s|.*/||; s/[0-9]/9/g" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:82
+sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt    # source-survey-commands.sh:83
+wc -l < $W/stamps.txt    # source-survey-commands.sh:84
+sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -    # source-survey-commands.sh:85
+grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt    # source-survey-commands.sh:86
+wc -l < $W/prmon-issues.txt    # source-survey-commands.sh:87
+comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l    # source-survey-commands.sh:88
+for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:89
+for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".event_type" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -    # source-survey-commands.sh:90
+jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt    # source-survey-commands.sh:91
+for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -u > $W/coder-prs.txt    # source-survey-commands.sh:92
+wc -l < $W/coder-prs.txt    # source-survey-commands.sh:93
+comm -12 $W/coder-prs.txt $W/priv-prs.txt | wc -l    # source-survey-commands.sh:94
+for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l    # source-survey-commands.sh:95
+for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -    # source-survey-commands.sh:96
+for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -    # source-survey-commands.sh:97
+```
+
+## Plan ledgers (`progress.md` under `.dev/tasks/done/`)
+
+- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
+- **History depth:** the header of each ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a date-time, so a ledger gives a creation time, not task durations.
+- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package, and 1 of the 7 non-public ones is named as `<non-public repository>#<N>`, `<non-public repository>#<N>` (or the `/issues/<N>` and `/pull/<N>` forms). These are mentions, not identifications.
+- **Identifies an issue:** no.
+- **Commands run:**
+
+```text
+ls .dev/tasks/done | wc -l    # source-survey-commands.sh:100
+ls .dev/tasks/done/*/progress.md | wc -l    # source-survey-commands.sh:101
+for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -    # source-survey-commands.sh:102
+grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"    # source-survey-commands.sh:103
+n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:104
+n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n    # source-survey-commands.sh:105
+```
+
+## UNVERIFIED sources
+
+- **Orca servers on other hosts.**
+  - Command tried: `orca host list`
+  - Output: `local       this machine (d1ece4c1dc64)  linux    ->  --host local`
+  - Only this host is listed. Records on a machine that is not paired with this one cannot be listed and are not counted.
+- **Pull-request monitor logs in `orca-port-evidence` folders (5 files) and `~/.local/state/pr-monitor/pr-12/` (1 file).** The `pr_number`, `timestamp` and `event_type` keys name no repository, so their coverage of the snapshot cannot be tied to any record.
+  - Command tried: `for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l`
+  - Output: `3` (three distinct pull request numbers)
+  - Command tried: `for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -`
+  - Output: `12` (the file has no `timestamp` key: the next command printed nothing)
+- **Pull-request monitor logs on other machines.**
+  - Command tried: `find /home/coder -maxdepth 8 -name "monitor-run-*.jsonl" -not -path "*/node_modules/*" | sort > $W/prmon.txt`
+  - Output: `46` files (the line count of `$W/prmon.txt`); the search covers this host only.
+- **Coverage of the 7 non-public snapshot records by plan ledgers and by <non-public repository> monitor logs.** The ledger figure is a text match only, and the monitor figure rests on 2 pull request numbers.
+  - Command tried: `n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n`
+  - Output: `1`
+  - Command tried: `comm -12 $W/coder-prs.txt $W/priv-prs.txt | wc -l`
+  - Output: `0`
diff --git a/.dev/estimation/evidence/source-survey-commands.sh b/.dev/estimation/evidence/source-survey-commands.sh
new file mode 100644
index 000000000..d86d61111
--- /dev/null
+++ b/.dev/estimation/evidence/source-survey-commands.sh
@@ -0,0 +1,105 @@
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
+c 'wc -l < $E/local/$SID/dataset.jsonl'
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
+c 'cut -f6 $W/dispatch.tsv | grep -c IronClaude'
+c 'cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"'
+c 'cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt'
+c 'paste -sd" " - < $W/orca-issues.txt'
+c 'comm -12 $W/orca-issues.txt $W/pub.txt | wc -l'
+c 'jq -r ".result.runs | map(.created_at) | sort | first, last" $W/runs.json | paste -sd" " -'
+c 'jq -r ".result.runs[].objective" $W/runs.json | grep -cE "#[0-9]+|issue[ -][0-9]+"'
+c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | [.task_title, .display_name, .spec] | map(select(. != null) | tostring) | join(\" \")" > $W/tasktext.txt'
+c 'for id in $(jq -r ".result.runs[].id" $W/runs.json); do orca orchestration task-list --run "$id" --json; done | jq -r ".result.tasks[]? | .id" | wc -l'
+c 'grep -oE "(#|issue[ -])[0-9]+" $W/tasktext.txt | grep -oE "[0-9]+" | sort -u > $W/task-issues.txt'
+c 'wc -l < $W/task-issues.txt'
+c 'comm -12 $W/task-issues.txt $W/pub.txt | paste -sd" " -'
+c 'comm -12 $W/task-issues.txt $W/priv.txt | wc -l'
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
+c 'paste -sd" " - < $W/watch-issues.txt'
+c 'comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l'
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
+c 'sed -E "s|/monitor-run-[0-9]+\.jsonl\$||; s|.*/||; s/[0-9]/9/g" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -'
+c 'sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt'
+c 'wc -l < $W/stamps.txt'
+c 'sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -'
+c 'grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt'
+c 'wc -l < $W/prmon-issues.txt'
+c 'comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l'
+c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
+c 'for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".event_type" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -'
+c 'jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt'
+c 'for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -u > $W/coder-prs.txt'
+c 'wc -l < $W/coder-prs.txt'
+c 'comm -12 $W/coder-prs.txt $W/priv-prs.txt | wc -l'
+c 'for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l'
+c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -'
+c 'for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -'
+
+echo "## plan ledgers"
+c 'ls .dev/tasks/done | wc -l'
+c 'ls .dev/tasks/done/*/progress.md | wc -l'
+c 'for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE "created: [0-9T:Z-]+"; done | sort | sed -n "1p;\$p" | paste -sd" " -'
+c 'grep -hE "^T[0-9A-Za-z.-]+: " .dev/tasks/done/*/progress.md | grep -cE "[0-9]{4}-[0-9]{2}-[0-9]{2}T"'
+c 'n=0; for N in $(cat $W/pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
+c 'n=0; for N in $(cat $W/priv.txt); do grep -lE "(<non-public repository>|<non-public repository>)(#|/issues/|/pull/)$N([^0-9]|\$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done; echo $n'
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
new file mode 100644
index 000000000..40c89168f
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
@@ -0,0 +1,193 @@
+## snapshot 4af79006e845
+CMD: jq -r ".issue_number" $E/dataset/$SID/dataset.jsonl | sort > $W/pub.txt
+CMD: jq -r ".issue_number" $E/local/$SID/dataset.jsonl | sort > $W/priv.txt
+CMD: wc -l < $W/pub.txt
+55
+CMD: wc -l < $E/local/$SID/dataset.jsonl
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
+CMD: cut -f6 $W/dispatch.tsv | grep -c IronClaude
+53
+CMD: cut -f6 $W/dispatch.tsv | grep -cE "worktrees/IronClaude/issue-[0-9]+"
+40
+CMD: cut -f6 $W/dispatch.tsv | grep -oE "worktrees/IronClaude/issue-[0-9]+" | sed "s/.*issue-//" | sort -u > $W/orca-issues.txt
+CMD: paste -sd" " - < $W/orca-issues.txt
+651 655 668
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
+CMD: comm -12 $W/task-issues.txt $W/priv.txt | wc -l
+0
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
+885
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
+2026-11-30T13:48:05Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronClaude/audit.jsonl | jq -r .ts
+2026-11-30T20:53:06Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
+2026-11-25T14:40:16Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronClaude/dispatch.json
+0
+CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl
+7380
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
+2026-11-25T14:40:12Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/audit.jsonl | jq -r .ts
+2026-11-30T20:53:03Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
+2026-11-25T14:40:11Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/<non-public repository>/dispatch.json
+0
+CMD: wc -l < /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl
+7371
+CMD: head -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
+2026-11-25T14:40:05Z
+CMD: tail -1 /home/coder/.local/state/superclaude/issue-watch/IronOrca/audit.jsonl | jq -r .ts
+2026-11-30T20:53:09Z
+CMD: jq -r .created_at /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
+2026-11-25T14:40:04Z
+CMD: jq '.entries | length' /home/coder/.local/state/superclaude/issue-watch/IronOrca/dispatch.json
+0
+CMD: head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts
+2026-11-25T14:40:17Z
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r .kind | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+7374 cycle;12757 decision
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.issue != null) | .issue" | sort -u > $W/watch-issues.txt
+CMD: paste -sd" " - < $W/watch-issues.txt
+326 409 517 837
+CMD: comm -12 $W/watch-issues.txt $W/pub.txt | paste -sd" " -
+326 517
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.kind == \"decision\") | .reason" | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+124 approval_before_init;12633 assigned_other
+CMD: cat $A/IronClaude/audit.jsonl* | jq -r "select(.approved_at != null) | .ts" | wc -l
+0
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
+CMD: sed -E "s|/monitor-run-[0-9]+\.jsonl\$||; s|.*/||; s/[0-9]/9/g" $W/prmon.txt | sort | uniq -c | sed "s/^ *//" | paste -sd";" -
+3 coder-pr-999-99999999999999;2 ironorca-pr-9-99999999999999;1 pr-99;1 pr-999;1 pr-999-99999999;1 pr-999-99999999-9999;2 pr-999-99999999-999999;1 pr-999-99999999-issue999;12 pr-999-99999999999999;2 pr-999-99999999T9999;10 pr-999-99999999T999999Z;1 pr-999-run;1 pr-999-run9;8 pr-monitor
+CMD: sed -nE "s#.*/pr-[0-9]+-([0-9]{8}).*#\1#p" $W/prmon.txt | sort > $W/stamps.txt
+CMD: wc -l < $W/stamps.txt
+29
+CMD: sed -n "1p;\$p" $W/stamps.txt | paste -sd" " -
+20261023 20261130
+CMD: grep -oE "worktrees/IronClaude/issue-[0-9]+" $W/prmon.txt | sed "s/.*issue-//" | sort -u > $W/prmon-issues.txt
+CMD: wc -l < $W/prmon-issues.txt
+19
+CMD: comm -12 $W/prmon-issues.txt $W/pub.txt | wc -l
+16
+CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | sort | sed -n "1p;\$p" | paste -sd" " -
+2026-11-24T18:21:52.834089+00:00 2026-11-30T07:52:11.983877+00:00
+CMD: for p in $(grep "/IronClaude/" $W/prmon.txt); do jq -r ".event_type" $p; done | sort | uniq -c | sort -rn | head -4 | sed "s/^ *//" | paste -sd";" -
+401 poll_result;55 rereview_requested;51 reply_posted;47 thread_resolved
+CMD: jq -r ".merged_prs[].number" $E/local/$SID/dataset.jsonl | sort -u > $W/priv-prs.txt
+CMD: for p in $(grep "/<non-public repository>/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -u > $W/coder-prs.txt
+CMD: wc -l < $W/coder-prs.txt
+2
+CMD: comm -12 $W/coder-prs.txt $W/priv-prs.txt | wc -l
+0
+CMD: for p in $(grep "/orca-port-evidence/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | sort -un | wc -l
+3
+CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".pr_number" $p | sort -u; done | paste -sd" " -
+12
+CMD: for p in $(grep "/\.local/state/" $W/prmon.txt); do jq -r ".timestamp // empty" $p | sort | sed -n "1p;\$p"; done | paste -sd" " -
+
+## plan ledgers
+CMD: ls .dev/tasks/done | wc -l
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
deleted file mode 100755
index e6a4715de..000000000
--- a/.dev/estimation/evidence/source-survey-commands.sh
+++ /dev/null
@@ -1,60 +0,0 @@
-#!/bin/bash
-# Read-only commands behind .dev/estimation/evidence/source-survey.md (run from the repository root).
-SID=4af79006e845
-E=.dev/estimation
-jq -r '.issue_number' $E/dataset/$SID/dataset.jsonl | sort -n > /tmp/snap_pub.txt
-jq -r '.issue_number' $E/local/$SID/dataset.jsonl | sort -n > /tmp/snap_priv.txt
-echo "snapshot: public $(wc -l < /tmp/snap_pub.txt), non-public $(wc -l < /tmp/snap_priv.txt)"
-
-echo "== orca"
-orca orchestration worker-list --json > /tmp/orca-workers.json
-orca orchestration run-list --json > /tmp/orca-runs.json
-echo "workers: $(jq '.result.workers|length' /tmp/orca-workers.json); runs: $(jq '.result.runs|length' /tmp/orca-runs.json)"
-: > /tmp/orca-dispatch.tsv
-for id in $(jq -r '.result.workers[].dispatchId' /tmp/orca-workers.json); do
-  orca orchestration worker-show --dispatch "$id" --json | jq -r '[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.worker.worktreeId // "none")] | @tsv' >> /tmp/orca-dispatch.tsv
-done
-echo "dispatches read: $(wc -l < /tmp/orca-dispatch.tsv); earliest dispatchedAt: $(cut -f3 /tmp/orca-dispatch.tsv | sort | head -1); latest: $(cut -f3 /tmp/orca-dispatch.tsv | sort | tail -1)"
-echo "status: $(cut -f2 /tmp/orca-dispatch.tsv | sort | uniq -c | tr '\n' ' ')"
-echo "with completedAt: $(awk -F'\t' '$4!=""' /tmp/orca-dispatch.tsv | wc -l)"
-echo "worktree is an IronClaude path: $(cut -f5 /tmp/orca-dispatch.tsv | grep -c 'IronClaude')"
-echo "worktree folder named issue-N: $(cut -f5 /tmp/orca-dispatch.tsv | grep -cE 'worktrees/IronClaude/issue-[0-9]+')"
-cut -f5 /tmp/orca-dispatch.tsv | grep -oE 'worktrees/IronClaude/issue-[0-9]+' | sed 's/.*issue-//' | sort -un > /tmp/orca-issues.txt
-echo "distinct issue numbers: $(tr '\n' ' ' < /tmp/orca-issues.txt) overlap with public snapshot: $(comm -12 /tmp/orca-issues.txt /tmp/snap_pub.txt | wc -l)"
-echo "run objectives naming issues: $(jq -r '.result.runs[].objective' /tmp/orca-runs.json | grep -cE '#[0-9]+|issue[ -][0-9]+')"
-echo "run created range: $(jq -r '.result.runs|map(.created_at)|sort|first,last' /tmp/orca-runs.json | tr '\n' ' ')"
-
-echo "== watcher"
-A=$HOME/.local/state/superclaude/issue-watch
-for r in IronClaude <non-public repository> IronOrca; do
-  echo "$r: files $(ls $A/$r | tr '\n' ' ') audit.jsonl lines $(wc -l < $A/$r/audit.jsonl) first $(head -1 $A/$r/audit.jsonl | jq -r .ts) last $(tail -1 $A/$r/audit.jsonl | jq -r .ts) dispatch.json created_at $(jq -r .created_at $A/$r/dispatch.json) entries $(jq '.entries|length' $A/$r/dispatch.json)"
-done
-echo "IronClaude oldest line (audit.jsonl.1): $(head -1 $A/IronClaude/audit.jsonl.1 | jq -r .ts)"
-echo "IronClaude kinds: $(cat $A/IronClaude/audit.jsonl* | jq -r '.kind' | sort | uniq -c | tr '\n' ' ')"
-cat $A/IronClaude/audit.jsonl* | jq -r 'select(.issue!=null)|.issue' | sort -un > /tmp/watch-issues.txt
-echo "IronClaude issues in decision lines: $(tr '\n' ' ' < /tmp/watch-issues.txt) overlap with public snapshot: $(comm -12 /tmp/watch-issues.txt /tmp/snap_pub.txt | tr '\n' ' ')"
-echo "IronClaude decision reasons: $(cat $A/IronClaude/audit.jsonl* | jq -r 'select(.kind=="decision")|.reason' | sort | uniq -c | tr '\n' ' ')"
-echo "lines with approved_at: $(cat $A/IronClaude/audit.jsonl* | jq -r 'select(.approved_at!=null)|.ts' | wc -l)"
-echo "launched lines: $(cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c '"launched"') claimed lines: $(cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c '"claimed"')"
-echo "<non-public repository> issues in decision lines: $(cat $A/<non-public repository>/audit.jsonl* | jq -r 'select(.issue!=null)|.issue' | sort -un | wc -l)"
-
-echo "== pr monitor"
-find /home/coder -maxdepth 8 -name 'monitor-run-*.jsonl' -not -path '*/node_modules/*' 2>/dev/null | sort > /tmp/prmon.txt
-echo "files: $(wc -l < /tmp/prmon.txt)"
-echo "by repository folder: $(sed -E 's#^/home/coder/workspaces/(worktrees/)?([^/]+)/.*#\2#' /tmp/prmon.txt | sort | uniq -c | tr '\n' ' ')"
-echo "IronClaude files: $(grep -c '/IronClaude/' /tmp/prmon.txt)"
-echo "folder stamp range: $(grep -oE 'pr-[0-9]+-[0-9]{8}T[0-9]{6}Z' /tmp/prmon.txt | sed -E 's/.*-//' | sort | sed -n '1p;$p' | tr '\n' ' ')"
-grep -oE 'worktrees/IronClaude/issue-[0-9]+' /tmp/prmon.txt | sed 's/.*issue-//' | sort -un > /tmp/prmon-issues.txt
-echo "IronClaude worktree issue numbers: $(wc -l < /tmp/prmon-issues.txt) overlap with public snapshot: $(comm -12 /tmp/prmon-issues.txt /tmp/snap_pub.txt | wc -l)"
-echo "non-public repository files (count only): $(grep -cE '/(<non-public repository>|<non-public repository>)/' /tmp/prmon.txt)"
-
-echo "== ledgers"
-echo "folders: $(ls .dev/tasks/done | wc -l) ledgers: $(ls .dev/tasks/done/*/progress.md | wc -l)"
-echo "created range: $(for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE 'created: [0-9T:Z-]+'; done | sort | sed -n '1p;$p' | tr '\n' ' ')"
-echo "task lines with a date-time: $(grep -hE '^T[0-9A-Za-z.-]+: ' .dev/tasks/done/*/progress.md | grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}T')"
-n=0; for N in $(cat /tmp/snap_pub.txt); do grep -lE "(#|issue[ -])$N([^0-9]|$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md 2>/dev/null | head -1 | grep -q . && n=$((n+1)); done
-echo "public snapshot issues mentioned by a done package: $n of $(wc -l < /tmp/snap_pub.txt)"
-
-echo "== pr monitor event times"
-for p in $(grep '/IronClaude/' /tmp/prmon.txt); do jq -r '.timestamp // empty' $p | sort | sed -n '1p;$p'; done | sort | sed -n '1p;$p' | tr '\n' ' ' | sed 's/^/IronClaude first and last event timestamp: /'; echo
-echo "event types: $(for p in $(grep '/IronClaude/' /tmp/prmon.txt); do jq -r '.event_type' $p; done | sort | uniq -c | sort -rn | head -6 | tr '\n' ' ')"
diff --git a/.dev/estimation/evidence/source-survey.md b/.dev/estimation/evidence/source-survey.md
deleted file mode 100644
index 62683a583..000000000
--- a/.dev/estimation/evidence/source-survey.md
+++ /dev/null
@@ -1,74 +0,0 @@
-# Other possible time sources (read-only survey)
-
-Snapshot the coverage counts were taken from: `4af79006e845` (62 included records: 55 for `IronbellyOrg/IronClaude`, 7 for non-public repositories; counts for non-public records are counts only).
-
-Nothing was added to the dataset by this survey. "Identifies an issue" is yes only when the source carries an issue number in a field of its own, not in free text and not in a folder name. Every number below comes from the script `source-survey-commands.sh` in this folder, run from the repository root; its output is in `./artifacts/t9-survey-commands.out` of the plan package. The commands listed in each section are copied from that script.
-
-| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
-|---|---|---|---|---|
-| Orca worker records | yes (local runtime) | dispatches 2026-10-26 to 2026-11-20; runs created 2026-10-20 to 2026-11-25 | 2 of 55 IronClaude, 0 of 7 non-public | no (a worktree folder name, for 40 of 53 dispatches) |
-| Issue-watcher audit records | yes (three state folders) | 2026-11-25 (when the watcher stores were created) to now | 2 of 55 IronClaude, 0 of 7 non-public | yes (`issue` field of `decision` lines, 4 issues) |
-| Pull-request monitor run logs | yes (46 files) | folders stamped 2026-10-23 to 2026-11-29; event timestamps 2026-11-24 to 2026-11-30 | 16 of 55 IronClaude by worktree folder name; non-public not counted | no (a pull request number; the folder `issue-<N>` that holds the file names an issue) |
-| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | headers 2026-10-23 to 2026-11-26 | 41 of 55 IronClaude by a text mention in a plan or source | no |
-
-## Orca worker records
-
-- **Reachable:** yes. 53 supervised worker dispatches and 7 runs on this host.
-- **History depth:** `dispatchedAt` runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints it without a zone); all 53 have a `completedAt`; 46 are `completed` and 7 `failed`. The 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z. Each dispatch also carries `lastHeartbeatAt`.
-- **Issue coverage count:** the dispatch record names no issue. All 53 worker worktrees (`.result.worker.worktreeId`) are IronClaude paths (2 in the main checkout, 51 in worktrees); 40 of them are in a folder named `issue-<N>`, with 3 distinct numbers (651, 655, 668), of which 2 are among the 55 snapshot issues. The objective of 1 of the 7 runs also names issues. No non-public snapshot record is covered.
-- **Identifies an issue:** no. The only link is the worktree folder name (and one run objective).
-- **Commands run** (all read-only):
-  - `orca --help` and `orca orchestration --help` (the command list)
-  - `orca orchestration worker-list --json > /tmp/orca-workers.json`
-  - `orca orchestration run-list --json > /tmp/orca-runs.json`
-  - `orca orchestration worker-show --dispatch "$id" --json | jq -r '[.result.dispatch.id, .result.dispatch.status, .result.dispatch.dispatchedAt, .result.dispatch.completedAt, (.result.worker.worktreeId // "none")] | @tsv'` for each of the 53 dispatch ids
-  - `cut -f5 /tmp/orca-dispatch.tsv | grep -cE 'worktrees/IronClaude/issue-[0-9]+'` (40)
-  - `jq -r '.result.runs[].objective' /tmp/orca-runs.json | grep -cE '#[0-9]+|issue[ -][0-9]+'` (1)
-
-## Issue-watcher audit records
-
-- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` (`AuditLog`, lines 125-158; `_ROTATIONS = 4`, line 109) appends `<state_dir>/audit.jsonl` and keeps rotations `.1` to `.4`; `src/superclaude/cli/issue_watch/cycle.py` writes the `decision` lines (`approved_at`, `approval_event_id`) and `src/superclaude/cli/issue_watch/record.py` keeps the launched and claimed entries in `<state_dir>/dispatch.json` (`STORE_FILE`, line 281). State folders on this host: `~/.local/state/superclaude/issue-watch/{IronClaude,<non-public repository>,IronOrca}/`.
-- **History depth:** the watcher stores were created on 2026-11-25 (`dispatch.json` `created_at` 14:40:16Z for IronClaude, 14:40:11Z for <non-public repository>, 14:40:04Z for IronOrca), so no older history ever existed. The oldest IronClaude line is in `audit.jsonl.1` at 2026-11-25T14:40:17Z; only one rotation (`.1`) has happened.
-- **Issue coverage count:** the `decision` lines (12,725 in the IronClaude files, with 7,358 `cycle` lines) name 4 distinct IronClaude issues (326, 409, 517, 837); 2 are among the 55 snapshot issues (326, 517). They record skips (`assigned_other` 12,601, `approval_before_init` 124), none has an `approved_at`, no line says `launched` or `claimed`, and `dispatch.json` holds 0 entries in all three folders. The <non-public repository> folder names no issue (0 of the 7 non-public records).
-- **Identifies an issue:** yes, in the `issue` field of `decision` lines, for 4 issues. It holds no launch or claim time for any snapshot issue.
-- **Commands run:**
-  - `grep -n` over `src/superclaude/cli/issue_watch/audit.py` and `cycle.py` for `approved_at|launched|claimed|audit.jsonl|state_dir`
-  - `find ~ -maxdepth 6 \( -name 'audit.jsonl*' -o -name 'run-log*.jsonl' -o -name 'run_log*.jsonl' \)`
-  - `wc -l < $A/$r/audit.jsonl`, `head -1 $A/$r/audit.jsonl | jq -r .ts`, `tail -1 $A/$r/audit.jsonl | jq -r .ts`, `jq -r .created_at $A/$r/dispatch.json` and `jq '.entries|length' $A/$r/dispatch.json` for `r` in IronClaude, <non-public repository>, IronOrca
-  - `cat $A/IronClaude/audit.jsonl* | jq -r '.kind' | sort | uniq -c`
-  - `cat $A/IronClaude/audit.jsonl* | jq -r 'select(.issue!=null)|.issue' | sort -un`
-  - `cat $A/IronClaude/audit.jsonl* | jq -r 'select(.kind=="decision")|.reason' | sort | uniq -c`
-  - `cat $A/IronClaude/audit.jsonl* | jq -r 'select(.approved_at!=null)|.ts' | wc -l`
-  - `cat $A/IronClaude/audit.jsonl* $A/<non-public repository>/audit.jsonl* | grep -c '"launched"'` and the same with `'"claimed"'` (both 0)
-
-## Pull-request monitor run logs
-
-- **Reachable:** yes. `src/superclaude/pr_submit/run_log.py` (lines 82-88) writes `monitor-run-<PR>.jsonl` into `<base>/.dev/pr-monitor/pr-<N>-<stamp>/`, and `src/superclaude/pr_submit/models.py` defines the event types. 46 such files exist under `/home/coder`: 31 in IronClaude folders (1 in the main checkout, 30 in `worktrees/IronClaude/issue-<N>/`), 9 in <non-public repository> folders, 5 in `orca-port-evidence` and 1 in `~/.local/state/pr-monitor/pr-12/`.
-- **History depth:** the folder stamps run from 20261023T160247Z to 20261129T011207Z. The first and last `timestamp` of the IronClaude logs are 2026-11-24T18:21:52Z and 2026-11-30T07:52:11Z (older logs may not carry that key). The events (401 `poll_result`, `pr_created`, `monitor_armed`, `review_detected`, `terminal_clean` and others) mark the review-and-merge phase of a pull request, not the working time before it.
-- **Issue coverage count:** the file names a pull request number. The worktree folders that hold the 30 worktree files name 19 distinct IronClaude issues, 16 of them among the 55 snapshot issues. The 9 <non-public repository> files were counted only (no per-issue coverage was computed for non-public records).
-- **Identifies an issue:** no; the field is `pr_number`. The issue is reached through the linked pull request, which the dataset records already hold.
-- **Commands run:**
-  - `grep -n -E 'RUN_LOG|run-log|\.jsonl|\.dev/|def .*path|Path\(' src/superclaude/pr_submit/run_log.py` and `grep -n -E 'class |log|\.jsonl|monitor|round|timestamp|_at\b|path' src/superclaude/pr_submit/models.py`
-  - `find /home/coder -maxdepth 8 -name 'monitor-run-*.jsonl' -not -path '*/node_modules/*' | sort`
-  - `grep -oE 'pr-[0-9]+-[0-9]{8}T[0-9]{6}Z' /tmp/prmon.txt | sed -E 's/.*-//' | sort | sed -n '1p;$p'`
-  - `grep -oE 'worktrees/IronClaude/issue-[0-9]+' /tmp/prmon.txt | sed 's/.*issue-//' | sort -un` and `comm -12` against the snapshot issue numbers
-  - `jq -r '.timestamp // empty' <file> | sort` and `jq -r '.event_type' <file>` over the 31 IronClaude files
-
-## Plan ledgers (`progress.md` under `.dev/tasks/done/`)
-
-- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
-- **History depth:** the header of each ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a date-time, so a ledger gives a creation time, not task durations.
-- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package; this is a mention, not an identification. No non-public record was checked.
-- **Identifies an issue:** no.
-- **Commands run:**
-  - `ls .dev/tasks/done | wc -l` and `ls .dev/tasks/done/*/progress.md | wc -l`
-  - `for f in .dev/tasks/done/*/progress.md; do head -1 $f | grep -oE 'created: [0-9T:Z-]+'; done | sort | sed -n '1p;$p'`
-  - `grep -hE '^T[0-9A-Za-z.-]+: ' .dev/tasks/done/*/progress.md | grep -cE '[0-9]{4}-[0-9]{2}-[0-9]{2}T'`
-  - `grep -lE "(#|issue[ -])$N([^0-9]|$)" .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md` for each public snapshot issue number `N`
-
-## UNVERIFIED sources
-
-- **Orca task text and task-to-issue links.** Command tried: `orca orchestration task-list --json`. Output: `"code": "run_required"`, `"message": "No Run is bound. A coordinator creates one with orchestration run-create, or resumes its own with orchestration run-use --id <run_id>. No effects were applied."` Binding a run would change this session's state, so no task title or prompt was read; whether task text names an issue is UNVERIFIED.
-- **Orca servers on other hosts.** Command tried: `orca host list`. Output: `local       this machine (d1ece4c1dc64)  linux    ->  --host local`, the only host listed. Records on a machine that is not paired with this one cannot be listed and are UNVERIFIED and not counted.
-- **Pull-request monitor logs of non-public repositories.** The 9 <non-public repository> files and the `orca-port-evidence` files were counted by name only; their events were not read, so their coverage of the 7 non-public snapshot records is UNVERIFIED.
-- **Pull-request monitor logs on other machines.** Command tried: `find /home/coder -maxdepth 8 -name 'monitor-run-*.jsonl'` covers this host only; logs elsewhere are UNVERIFIED.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
deleted file mode 100644
index 9a6564cc9..000000000
--- a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-survey-commands.out
+++ /dev/null
@@ -1,37 +0,0 @@
-snapshot: public 55, non-public 7
-== orca
-workers: 53; runs: 7
-dispatches read: 53; earliest dispatchedAt: 2026-10-26 15:42:07; latest: 2026-11-20 02:47:17
-status:      46 completed       7 failed 
-with completedAt: 53
-worktree is an IronClaude path: 53
-worktree folder named issue-N: 40
-distinct issue numbers: 651 655 668  overlap with public snapshot: 2
-run objectives naming issues: 1
-run created range: 2026-10-20T15:04:44Z 2026-11-25T14:44:03Z 
-== watcher
-IronClaude: files audit.jsonl audit.jsonl.1 dispatch.json first-run.txt lock  audit.jsonl lines 837 first 2026-11-30T13:48:05Z last 2026-11-30T20:37:04Z dispatch.json created_at 2026-11-25T14:40:16Z entries 0
-Coder: files audit.jsonl dispatch.json first-run.txt lock  audit.jsonl lines 7364 first 2026-11-25T14:40:12Z last 2026-11-30T20:37:10Z dispatch.json created_at 2026-11-25T14:40:11Z entries 0
-IronOrca: files audit.jsonl dispatch.json first-run.txt lock  audit.jsonl lines 7355 first 2026-11-25T14:40:05Z last 2026-11-30T20:37:06Z dispatch.json created_at 2026-11-25T14:40:04Z entries 0
-IronClaude oldest line (audit.jsonl.1): 2026-11-25T14:40:17Z
-IronClaude kinds:    7358 cycle   12725 decision 
-IronClaude issues in decision lines: 326 409 517 837  overlap with public snapshot: 326 517 
-IronClaude decision reasons:     124 approval_before_init   12601 assigned_other 
-lines with approved_at: 0
-launched lines: 0 claimed lines: 0
-Coder issues in decision lines: 0
-== pr monitor
-files: 46
-by repository folder:       1 /home/coder/.local/state/pr-monitor/pr-12/monitor-run-12.jsonl       9 <non-public repository>      31 IronClaude       5 orca-port-evidence 
-IronClaude files: 31
-folder stamp range: 20261023T160247Z 20261129T011207Z 
-IronClaude worktree issue numbers: 19 overlap with public snapshot: 16
-non-public repository files (count only): 9
-== ledgers
-folders: 113 ledgers: 112
-created range: created: 2026-10-23T19:01:39Z created: 2026-11-26T18:49:55Z 
-task lines with a date-time: 1
-public snapshot issues mentioned by a done package: 41 of 55
-== pr monitor event times
-IronClaude first and last event timestamp: 2026-11-24T18:21:52.834089+00:00 2026-11-30T07:52:11.983877+00:00 
-event types:     401 poll_result      55 rereview_requested      51 reply_posted      47 thread_resolved      43 draft_guard_settled      43 draft_guard_requested 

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

Saved-probe re-check hit locations (may be empty): probe re-run (old false or placeholder phrases in the survey):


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
