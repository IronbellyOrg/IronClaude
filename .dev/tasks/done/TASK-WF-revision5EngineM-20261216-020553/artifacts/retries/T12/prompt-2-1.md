e013c1aaea7d8fdeb20289d3e5e5e76fc51f0687
Review one task for spec compliance.

Task brief: ## Task 12: Update the release-testing documents and sync the installed copies

Depends on: Task 8, Task 9, Task 10, Task 11

Files: `docs/testing/release/G08-coordination.md` (the `cli: asks` step at about lines 45 to 51: its command names, its expected result at line 49 and the exit parenthetical; and, as a one-line fold-in, the `cli: engine` expected result at about line 90, which names two modules where three print), `docs/testing/release/G11-code-quality-audit.md` and `src/superclaude/skills/sc-release-testing-protocol/templates/catalogue.md` (read only: G11 holds no text for `asks`, and the catalogue holds only the coverage key `cli:asks` and a path glob, so no edit is expected there unless a search finds the old command names), and `src/superclaude/core/HOW-WE-WORK.md` with its plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` only if a search finds the old wording there (then the copy rules of `CLAUDE.md` apply: copy byte for byte and re-run the level-table copy). Historical reports under `docs/testing/master-51f0c9a1/` are records and are not edited.

The `cli: asks` step lists the leaves `relay`, `retire-net` and `net-status` and keeps the leaf count the document states (three); its expected result for `net-status` is the net-status statement of the Constraints (the keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at`, `lapsed` and `problem` when the list cannot be read; exit 1 for an enabled or unknown-state old job, a scan older than 10 minutes, no scan recorded or an unreadable list, which is the likely result under the step's empty `HOME`). The `cli: engine` expected result names `sweep`, `asks` and `coord_watch`. After the edits run `make sync-dev` so the `.claude/` copies match.

Acceptance criteria:
- A search of `docs/testing/release/` finds no `install-net`, `--reuse-session`, `session_model` or the key `installed` in the `net-status` step, and finds `engine_module` and `legacy_job` in it.
- `make verify-sync` passes, and `uv run pytest tests/skills tests/recommend tests/docs tests/commands tests/cli -q` passes except the two known `ruff` module failures of `tests/cli/eval/test_claude_process_adapter.py`.
- `uv run ruff check src tests`, `uv run ruff format --check src tests` and `make lint-architecture` pass, and `uv run pytest tests/asks tests/engine tests/lifecycle tests/sweep tests/paid -q` passes.

AC ids (source order): T12.AC1, T12.AC2, T12.AC3
Global constraints: ## Constraints

- This is a delta plan on top of the finished package `TASK-WF-planSource-20261215-190732`: only the ask-net parts change. The `coordinator-standing` verb group, the `/sc:handoff` command and the restart and closure rules stay as they are. The `## Revision 2` section of `./source.md` lists the corrections that win over the earlier text of the source.
- A first draft of most source and test changes is already in the working tree (a direct edit made before the order to plan). Each task starts from the files it names, reads them in full, corrects them to its acceptance criteria and adds what is missing; no task throws the draft away wholesale. Because the draft is part of each task's start snapshot, a reviewer reads the named files in full, not only the increment.
- Edit `src/superclaude/`, `tests/` and the documents named in the tasks only. The `.claude/` copies come from `make sync-dev` and are never staged. Use `uv run` for every Python command. Nothing in this plan stages, commits or pushes.
- No task runs a live Orca call, and no task edits the Coder repository or its script `coordinator-ensure`. The removal command is tested with fakes only. No secret is printed or written.
- Text written into an installed primitive (`src/superclaude/core/WORKER-CONTRACT.md`, commands, skills) names installed paths only, never a `src/superclaude/...` path.
- The paid-run case C5 keeps its own copy of the old create argv (`LEGACY_NET_CREATE` in `tests/paid/harness.py`); a new paid case that drives a live engine tick needs a paid run and the owner's go, and is not built here.
- Two failures in `tests/cli/eval/test_claude_process_adapter.py` ("No module named ruff") fail without this branch and are not caused by it; every other failure is a defect.
- The net-status statement, written once and copied word for word by Task 8, Task 10, Task 11 and Task 12: `superclaude asks net-status` prints one JSON object with the keys `engine_module` ("asks"), `legacy_job` ("present", "absent", or null when the Orca list cannot be read), `enabled` (true when any listed job of the name is enabled, false when every listed job is disabled, null when none is listed or the state is unknown), `last_scan_at`, `lapsed`, and `problem` only when the Orca list cannot be read. It exits 0 only when the list was read, no old job that is enabled or of unknown state is listed, and a complete scan is recorded that is 600 seconds old or less. It exits 1 for an enabled or unknown-state old job, for a scan older than 10 minutes, for no scan recorded, and for an unreadable list.
- Order of removal, copied by Task 8 and Task 10: the old job is removed with `retire-net` only after the engine build that holds this branch is installed on the host and `superclaude engine status` shows `asks` with trigger `engine-tick` and a recent complete scan; before that, the old job is the only relay.
Start sha: e013c1aaea7d8fdeb20289d3e5e5e76fc51f0687
Diff against the start snapshot: --- a/docs/testing/release/G08-coordination.md
+++ b/docs/testing/release/G08-coordination.md
@@ -46,9 +46,9 @@
 find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
 ```
 
-**Expected result:** no `FAIL` line and `help exit=0` (3 leaves on 12 Dec); `net-status` prints one JSON object with the keys `installed`, `enabled`, `last_scan_at` and `lapsed`, and `net-status exit=` is `0` or `1` (1 means no automation or a lapse); the last line is `0`.
+**Expected result:** no `FAIL` line and `help exit=0` (3 leaves on 12 Dec); `net-status` prints one JSON object with the keys `engine_module`, `legacy_job`, `enabled`, `last_scan_at` and `lapsed`, and also `problem` when the Orca list cannot be read, and `net-status exit=` is `0` or `1` (1 means an old job that is enabled or of unknown state is listed, a scan older than 10 minutes, no scan recorded, or an Orca list that could not be read; the last is the likely result under this step's empty `HOME`); the last line is `0`.
 
-`net-status` only reads. `install-net` (creates an Orca automation) and `relay --send` (sends messages to a Run) are never run here. A traceback, or a file under `$T/home`, is a FAIL.
+`net-status` only reads. `retire-net` (removes an old Orca automation) and `relay --send` (sends messages to a Run) are never run here. A traceback, or a file under `$T/home`, is a FAIL.
 
 **Result:** (the runner fills this in)
 
@@ -87,7 +87,7 @@
 find "$T/home" -type f -not -path "$T/home/.cache/*" | wc -l
 ```
 
-**Expected result:** no `FAIL` line and `help exit=0` (2 leaves on 14 Dec: `status` and `tick`); `status` prints one line per module (`sweep`, `asks`) and `status exit=0`; the `--json` call prints the start of one JSON object; the listing of the scratch root shows only `.git`; the last line is `0`.
+**Expected result:** no `FAIL` line and `help exit=0` (2 leaves on 14 Dec: `status` and `tick`); `status` prints one line per module (`sweep`, `asks`, `coord_watch`) and `status exit=0`; the `--json` call prints the start of one JSON object; the listing of the scratch root shows only `.git`; the last line is `0`.
 
 `status` writes nothing. `tick` is never run here: it runs every due module, and the sweep module reads the running Orca. A traceback, or any file under the scratch root other than `.git` or under `$T/home` outside `.cache`, is a FAIL.
 

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T12.AC2 at=artifacts/t12-searches.log:1 anchor="`make verify-sync` passes" chk=y,n,n,n family=evidence-missing fix=add the `make sync-dev` and `make verify-sync` output to an artifact file and cite it: nothing on disk showed `make verify-sync` was run or passed.

F1.2 ac=T12.AC3 at=artifacts/t12-lint.log:5 anchor="`uv run ruff format --check src tests` ... pass" chk=y,n,n,n family=evidence-missing fix=record the names of the 6 files that `ruff format --check src tests` lists and show they are not touched by this branch, or format them: the log said "6 files would be reformatted" and named none.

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
