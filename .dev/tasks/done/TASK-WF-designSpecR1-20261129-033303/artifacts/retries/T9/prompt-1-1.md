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
index 000000000..6f9d96fb3
--- /dev/null
+++ b/.dev/estimation/evidence/source-survey.md
@@ -0,0 +1,72 @@
+# Other possible time sources (read-only survey)
+
+Snapshot the coverage counts were taken from: `4af79006e845` (62 included records: 55 for `IronbellyOrg/IronClaude`, 7 for non-public repositories; the private counts below are counts only).
+
+Nothing was added to the dataset by this survey. A source marks "identifies an issue" yes only when it carries an issue number or key in a field of its own, not in free text.
+
+| Source | Reachable | History depth | Snapshot issues covered | Identifies an issue |
+|---|---|---|---|---|
+| Orca worker records | yes (local runtime) | dispatches 2026-10-26 to 2026-11-20; runs 2026-10-20 to 2026-11-25 | 2 of 55 IronClaude, 0 of 7 non-public | no (3 workers name one in a worktree folder) |
+| Issue-watcher audit records | yes (three state folders) | 2026-11-25 to now (older lines rotated away) | 2 of 55 IronClaude, 0 of 7 non-public | yes, in the `issue` field of `decision` lines (4 issues) |
+| Pull-request monitor run log | no run log exists on this host | none | 0 | would be (the file name holds the pull request number) |
+| Plan ledgers `progress.md` under `.dev/tasks/done/` | yes | headers 2026-10-23 to 2026-11-26 | 41 of 55 IronClaude by a text mention, not by a field | no |
+
+## Orca worker records
+
+- **Reachable:** yes. `orca orchestration worker-list --json` returns 53 supervised worker dispatches and `orca orchestration run-list --json` 7 runs on this host.
+- **History depth:** `dispatchedAt` of the 53 dispatches runs from 2026-10-26 15:42:07 to 2026-11-20 02:47:17 (the runtime prints these without a zone); the 7 runs were created from 2026-10-20T15:04:44Z to 2026-11-25T14:44:03Z. All 53 have a `completedAt`; 46 are `completed` and 7 `failed`. Each dispatch also carries `lastHeartbeatAt`.
+- **Issue coverage count:** the dispatch record names no issue. The only link is the worker's worktree folder inside `processIncarnation`: 25 of the 53 are in an IronClaude worktree, and only 3 of those folders are named `issue-<N>` (3 distinct numbers; 2 of them are among the 55 snapshot issues). The other dispatches sit in worktrees with other names or have none. No non-public record is covered.
+- **Identifies an issue:** no, except through those 3 worktree folder names.
+- **Why it matters:** `dispatchedAt` and `completedAt` are the only sources of worker start and end times, but they cover work after 2026-10-26 and for a handful of issues only.
+- **Commands run:**
+  - `orca --help`
+  - `orca orchestration --help`
+  - `orca orchestration worker-list --json`
+  - `orca orchestration run-list --json`
+  - `orca orchestration worker-show --dispatch <dispatchId> --json` (once per dispatch, 53 calls)
+  - `orca orchestration task-list --json` (refused: no run is bound; see UNVERIFIED sources)
+
+## Issue-watcher audit records
+
+- **Reachable:** yes. `src/superclaude/cli/issue_watch/audit.py` writes `<state_dir>/audit.jsonl` with rotations `.1` to `.4` (the class `AuditLog`, lines 125-158); `src/superclaude/cli/issue_watch/cycle.py` writes the `decision` lines with `approved_at`, and the states `launched` and `claimed` come from its record module. On this host the state folders are `~/.local/state/superclaude/issue-watch/{IronClaude,<non-public repository>,IronOrca}/`.
+- **History depth:** the oldest line of the IronClaude folder is in `audit.jsonl.1` at 2026-11-25T14:40:17Z; the current file starts 2026-11-30T13:48:05Z and both run to now. Only the file `.1` exists, so nothing older than 2026-11-25 is kept. <non-public repository> has 7,357 lines from 2026-11-25T14:40:12Z.
+- **Issue coverage count:** of the line kinds, `decision` (12,711 lines in the IronClaude files) and `cycle` (7,351); only the `decision` lines carry an `issue` field. Those lines name 4 distinct IronClaude issues (2 are among the 55 snapshot issues), and none carries an `approved_at`. The <non-public repository> folder names no issue (0 of the 7 non-public snapshot records).
+- **Identifies an issue:** yes, in the `issue` field of `decision` lines, but for 4 issues only.
+- **Commands run:**
+  - `grep -n` over `audit.py`, `cycle.py` (field names, state folder, rotation)
+  - `find ~ -maxdepth 6 -name 'audit.jsonl*'`
+  - `wc -l`, `head -1`, `tail -1` and `jq -r '.ts'` on each `audit.jsonl`
+  - `cat <folder>/audit.jsonl* | jq -r '.kind' | sort | uniq -c`
+  - `cat <folder>/audit.jsonl* | jq -r 'select(.issue!=null)|.issue' | sort -un`
+  - `cat <folder>/audit.jsonl* | jq -r 'select(.approved_at!=null)|.issue' | sort -un`
+
+## Pull-request monitor run log
+
+- **Reachable:** no. `src/superclaude/pr_submit/run_log.py` (lines 82-88) writes `monitor-run-<PR>.jsonl` into `<base>/.dev/pr-monitor/pr-<N>-<YYYYMMDDHHMMSS>/`, and `src/superclaude/pr_submit/models.py` defines the event types (`MONITOR_ARMED`, `ROUND_INCREMENTED`, `TERMINAL_MAX_ROUNDS` and others). No such folder or file exists on this host.
+- **History depth:** none.
+- **Issue coverage count:** 0 of 62.
+- **Identifies an issue:** the pull request number only; an issue would be reached through the linked pull request, which the dataset records already hold.
+- **Commands run:**
+  - `grep -n` over `models.py` and `run_log.py`
+  - `find / -xdev ( -name '*run-log*' -o -name 'run_log*.jsonl' -o -name '*.runlog' )` outside `src/` and `tests/` (no result)
+  - `find .dev -maxdepth 3 -name pr-monitor` (no result)
+
+## Plan ledgers (`progress.md` under `.dev/tasks/done/`)
+
+- **Reachable:** yes. 112 `progress.md` files in 113 folders under `.dev/tasks/done/`.
+- **History depth:** the header of each ledger holds a `created:` time, from 2026-10-23T19:01:39Z to 2026-11-26T18:49:55Z. Only 1 task line in all the ledgers holds a timestamp, so a ledger gives a creation time, not task durations.
+- **Issue coverage count:** a ledger holds no issue number in a field. By text, 41 of the 55 IronClaude snapshot issues are named (`#<N>` or `issue <N>`) in the plan or source of a done package; this is a mention, not an identification, and no non-public record was checked.
+- **Identifies an issue:** no.
+- **Commands run:**
+  - `ls .dev/tasks/done | wc -l`, `ls .dev/tasks/done/*/progress.md | wc -l`
+  - `head -1 .dev/tasks/done/*/progress.md | grep -o 'created: ...' | sort`
+  - `grep -hE '^T<id>: ' .dev/tasks/done/*/progress.md | grep -cE '<date>T'`
+  - `grep -lE '(#|issue[ -])<N>' .dev/tasks/done/*/source.md .dev/tasks/done/*/TASK-*.md` for each snapshot issue number
+
+## UNVERIFIED sources
+
+- **Orca task text and task-to-issue links.** `orca orchestration task-list --json` answered `run_required` (no run is bound to this session), and binding one with `run-use` would change the session's state, so no task title or prompt was read. Whether the task text names an issue is UNVERIFIED. Command tried: `orca orchestration task-list --json`; output: `"code": "run_required"`.
+- **Orca servers on other hosts.** `orca host list` was not run; any worker records on a paired server are UNVERIFIED and not counted.
+- **Pull-request monitor run logs.** None exist on this host (see above); a log on another machine is UNVERIFIED.
+- **Watcher audit lines older than 2026-11-25.** The rotation keeps `.1` only; older history may have been deleted and cannot be checked.
+- **Any launch or claim time in the watcher records.** The `decision` lines of the 4 issues record skips (`reason` `assigned_other` for #326, #409 and #837, `approval_before_init` for #517), the `approved_at` field is empty in every line, and the states `launched` and `claimed` appear in no line of the IronClaude or <non-public repository> folders (a `grep -c '"launched"'` and `grep -c '"claimed"'` over `audit.jsonl*` both print 0). Whether older, rotated lines held any is UNVERIFIED.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-test.log b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-test.log
new file mode 100644
index 000000000..4d3f62fc9
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpecR1-20261129-033303/artifacts/t9-test.log
@@ -0,0 +1,2 @@
+
+============================= 179 passed in 1.65s ==============================

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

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
