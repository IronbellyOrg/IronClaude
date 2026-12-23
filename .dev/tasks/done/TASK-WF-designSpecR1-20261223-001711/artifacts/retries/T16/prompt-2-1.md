1cf0970803139abefbce6bea10e3e914e7ca2a4c
Review one task for spec compliance.

Task brief: 
## Task 16: Document the progress band, the contract and the open owner decisions

Depends on: Task 15

Edit `docs/user-guide/observer.md` (the file exists): describe the project row and the worktree rows as the user sees them, the meaning of stage 1 of 3 (specification, task execution, review or closeout) and that stage 3 does not mean merged or released, how done, open, blocked and unknown are counted and why a plan edited after work began shows `plan changed` instead of a number, the KPI labels and what each one measures, that spec-stage progress is a count of four brainstorm artifacts for the brainstorm route only and other routes show unknown, how fresh the numbers are (one sweep run plus one observer poll, with the age on screen) and that this depends on a host cron line running the sweep tick, which this repository does not install, the `--sweep-dir` worktree case, where the contract lives (`src/superclaude/contracts/progress.schema.json`, `schemaVersion` 1, the additive compatibility rule and the closed-enum rule) and that it needs no report entry and no work report skill. Record the storage comparison outcome in a short table (derive at read time from the ledger and plan: chosen; a new per-task status write; a polled status record; a central PostgreSQL database; an embedded SQLite file; an observer-side derivation; a file watcher) with one line each on freshness and new services, and list the owner decisions that stay open (central database, new per-task write, spec-record writer, host timer, other services, item scope, stage meaning, activity, orphan completion, nonconforming lines, rollout coverage, spec-route scope).

Covers: REQ-1099005, REQ-1099006

Acceptance criteria:
- T16.AC1: `docs/user-guide/observer.md` contains a section on progress with the project row, the worktree rows, the KPI list, the freshness promise with the host-timer dependency, and the contract location and version rule.
- T16.AC2: The storage comparison table lists all seven options and marks exactly one as chosen, and the page names the central PostgreSQL database as an open owner decision, not as a plan.
- T16.AC3: The page states that no percent is stored and that unknown is shown as unknown.
- T16.AC4: The diff of `src/superclaude/skills/sc-implement-protocol/` is empty and nothing under `.claude/` is changed by this plan (a search of the final change list for those two prefixes finds nothing).
Global constraints: 
## Constraints

- The design in `./source.md` is the contract for this plan: section 3 (components), section 4 (algorithms), section 5 (data flow), section 6 (dashboard), section 8 (tests) and section 9 (work packages), and its closing "Revision 1" section, which is the newer decision where it differs from an older line. Work package order is kept: the pure producer comes first, then two lanes (sweep side, observer side), then rendering and documentation.
- No central PostgreSQL database, no new running service, no new per-task write by `/sc:implement`, no spec-record writer and no file watcher. These are owner decisions listed in section 11 of `./source.md` and none is answered by this plan. Where a task needs a stated default (stage meaning, activity rule, orphan completion, nonconforming ledger lines, spec-route scope), it uses the default named in section 11 and the code keeps that choice in one small place.
- Freshness depends on a host cron line that runs the sweep tick and that exists outside this repository. Tasks never install, edit or start it; the documentation task states the dependency.
- Do not change `src/superclaude/skills/sc-implement-protocol/` or its `plugins/superclaude/` mirror, and write nothing under `.claude/`. The producer module imports nothing from `src/superclaude/cli/`, from any skill folder or from the observer.
- Python work uses UV only: `uv run pytest ...`, never `python -m` or bare `pip`.
- Test fixtures are built in `tmp_path`: a managed package is `<id>.md` with front matter `schema: workflow-plan/1.2`, `source.md`, `return-contract.yaml` and `progress.md`. The example package named in the issue was removed on 2026-12-17 and is never used.
- Existing behavior stays byte-for-byte unchanged when the new data is absent: existing keys of the sweep JSON, the sweep-off observer screen and every existing assertion. The one deliberate exception is `tests/sweep/test_cli_contract.py`, which drives the real collect and pins the exact top-level key set; Task 9 edits it on purpose (see there). No other existing assertion is edited.
Start sha: 1cf0970803139abefbce6bea10e3e914e7ca2a4c
Diff against the start snapshot: 
diff --git a/docs/user-guide/observer.md b/docs/user-guide/observer.md
index 75631c324..ff9a841e6 100644
--- a/docs/user-guide/observer.md
+++ b/docs/user-guide/observer.md
@@ -138,8 +138,8 @@ The observer shows facts from the sweep (`superclaude sweep run`, see [Orchestra
 
 - **The file.** Every successful `sweep run`, and every engine tick whose `sweep` module ran, rewrites `latest.json` in the sweep folder in place with the same JSON it prints, after copying the old content to `latest.json.bak` (the first run creates the file). The file keeps its identity, so a tab kept open on it updates. The sweep holds a lock while it writes and the observer takes a shared lock to read, so it waits out a rewrite (up to half a second, then shows `busy`) and, if a read still does not parse, reads once more after a quarter second. A viewer that does not lock can still catch the file mid-write; the new text is written first and the file is then cut to length, so the file is complete JSON at every moment except during the one write call. The observer opens only that file and never lists the folder, so the folder's size does not matter. Until the first `sweep run` after you upgrade there is no `latest.json`, and the screen says so.
 - **History.** The sweep keeps one hour of its own timestamped reports in that folder and deletes its own older ones after each successful run. The hour is one constant in the sweep code, `HISTORY_RETENTION_SECONDS`, which can be raised when you want more history for debugging. The engine tick keeps the newest report pair whatever its age, because a quiet tick publishes no new pair for up to 30 minutes and `latest.json` still names that one. The first run after the upgrade also removes the older timestamped files. This applies to the default folder `<checkout>/.dev/sweeps` only; a folder given with `--output` is never trimmed and gets no `latest.json`.
-- **Where the observer looks.** In the sweep folder of the checkout it runs in (`.dev/sweeps` of the nearest parent folder), or in the folder you give with `--sweep-dir <checkout>/.dev/sweeps`. A replay (`--fixture`) reads only its own fixture file.
-- **How old is too old.** The sweep line shows the file's age and says `stale` once it is older than `--sweep-max-age`. The default is 1200 seconds (20 minutes): four intervals of the engine tick's 300 second sweep, or two of the 10 minute `sweep run` job shown below (the text of `observe --help` still names only the 10 minute job). The limit cannot be switched off (0 is refused); give a larger number to raise it.
+- **Where the observer looks.** In the sweep folder of the checkout it runs in (`.dev/sweeps` of the nearest parent folder), or in the folder you give with `--sweep-dir <checkout>/.dev/sweeps`. Run inside a linked worktree that has no `.dev/sweeps` of its own, it also tries the main checkout's `.dev/sweeps`, found by reading the worktree's `.git` pointer file (at most 4096 bytes; no process and no git). A pointer file that is longer or of another shape gives `not configured`, not an error. A replay (`--fixture`) reads only its own fixture file.
+- **How old is too old.** The sweep line shows the file's age and says `stale` once it is older than `--sweep-max-age`. The default is 1200 seconds (20 minutes): four intervals of the engine tick's 300 second sweep, or two of the 10 minute `sweep run` job shown below. The limit cannot be switched off (0 is refused); give a larger number to raise it.
 - **The schedule.** Nothing in the package installs a crontab. The supported way to keep the file fresh is `superclaude engine tick --root <checkout>`, started every minute by a cron line you add: its `sweep` module runs every 300 seconds and writes `latest.json` (see [`superclaude engine`](cli-groups.md#superclaude-engine), [Sweep Engine](../developer-guide/sweep-engine.md) and its [runbook](../developer-guide/sweep-engine-runbook.md) for the line). The hand-written `sweep run` job below is the way it was done before the engine, and still works. It follows the pattern of the ledger job in the [Run ledger guide](run-ledger.md), with its own lock and log file so the two jobs never make each other skip a run, and the same explicit `PATH` (the folder of `superclaude` and of the Orca CLI shim, because the sweep calls Orca):
 
 ```text
@@ -150,6 +150,66 @@ PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/b
 - **`--root` is needed.** `sweep run` finds its checkout from the current folder, and a cron job has none, so the line names the checkout.
 - **A Run is needed.** Without `--run`, a cron job has no terminal-bound Run and reads the Run ledger instead, so the ledger job (`superclaude sweep ledger`) must exist first; without it the sweep stops with `run "superclaude sweep ledger" first`.
 
+## Progress: the project row and the worktree rows
+
+When the sweep group is shown (the live screen), the observation pane gains a **progress band** under the changes line: one project row and one row per worktree. It reads the `progress` object that the sweep publishes inside `latest.json`; it stores nothing and adds no write. With the sweep group off, or with no believed `progress` object, the screen is the one it was before.
+
+```text
+PROJECT 3 active +?  [#####-----]  5/10 known tasks  open 5  blocked 1
+  issue-1374              stage 2/3      [######----]   3/5 tasks
+  issue-1301              stage ?        plan changed
+  issue-1099              stage 1/3      [#####-----]   2/4 milestones
+```
+
+The example is the 80 column form. From 116 columns the bars are 14 cells (20 from 160) and the project row also holds `known`, `awaiting final` and `age`; the worktree rows add their signals (for example `1 blocked  retries 1  20m`).
+
+- **The project row** counts what the sweep could measure. `active` is the number of worktrees that have work in progress; `+?` is added when the coverage is partial or some worktree is unknown. The fraction is done over total tasks, summed over the packages that could be counted once each, and it is labelled `known tasks` when coverage is partial. `open` is total minus done (it includes blocked and not-started tasks); `blocked` is a part of `open`, not an addition to it. At 80 columns the row shows active, the fraction, open and blocked; from 116 columns it also shows `known`, `awaiting final` and `age`. When the screen has no room for every worktree row the rest is counted as `+k more` on the project row; that text and the fraction are never the part that is cut.
+- **A worktree row** shows its label (24 cells, cut with `>`), `stage N/3`, a bar with its count (`3/5 tasks`, or `2/4 milestones` for a specification run), and, from 116 columns, `blocked`, `retries` and the time of the last change (`last change 20m` at 160 columns). The bar's filled cells are the floor of its width times done over total. Rows are ordered blocked first, then by stage, then by the worktree's own key; they never move because a ratio changed. A row that is cut to the width keeps its fraction and state word, and drops the signals first.
+- **No percent.** No percent is stored anywhere in the data and none is shown; the bar and the numbers are counts. There is no velocity, no estimate of the finish time and no effort figure, because the inputs do not measure them.
+- **Unknown is shown as unknown.** A package or worktree the sweep could not count shows its reason in words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`, `no evidence`) or the single word `unknown`, never `0`. A worktree row that has one counted and one uncounted package draws its bar from the counted one only; the project row's `+?` and the `known tasks` label are the warning that the sums cover the known packages. A ledger line that names a task which is not in the plan marks the package as a conflict with no counts. A project with no active worktree shows `0 active` and no bar; a project whose task total is 0 while worktrees are active shows the active count and no bar.
+- **Why `plan changed`.** Each package's ledger records a hash of its plan and of its source when work starts. If the plan or source file is edited after work began, the old completions no longer belong to the new text, so the row shows `plan changed` or `source changed` instead of a number.
+
+### What the stages mean
+
+`stage 1/3` is specification (research, spec or a brainstorm run), `stage 2/3` is task execution (a bound plan with a task not done), and `stage 3/3` is review and closeout (every task of the plan done). Stage 3 does not mean merged or released. A worktree whose stage file says `plan`, `implement` or `debug` but has no bound package has no stage number and shows `package unbound`. Specification progress is a count of four brainstorm artifacts (`seed-brief.md`, one regular file in `enrichment/`, `merged-requirements.md`, `return-contract.yaml`) and exists for the brainstorm route only; a skipped earlier artifact shows `missing` in the data and is not counted. Other specification routes show unknown sub-progress.
+
+### The numbers on the row
+
+| Label | What it measures |
+|---|---|
+| `active` | Worktrees with a bound unfinished package or a specification run whose four artifacts are not all present; `+?` when coverage is partial or a worktree is unknown |
+| `done/total tasks` | Completed tasks over the tasks of the plan headings, summed over counted packages (`known tasks` when coverage is partial) |
+| `open` | Total minus done, including blocked and not-started tasks |
+| `blocked` | Tasks whose last ledger record is a blocked verdict or a halt (a part of `open`) |
+| `known n/m` | Fully measurable active worktrees over active plus unknown worktrees; a finished or idle worktree is in neither number |
+| `awaiting final` | Bound packages whose tasks are all done but whose final review line is not written yet |
+| `age` | Time since the document's own `observedAt`; it is a freshness label, not a productivity score |
+| `retries`, `last change` | On worktree rows only: the count of retry attempts (the ledger's `retry` lines with `step=open`) and the time of the ledger's last change |
+
+### How fresh the numbers are
+
+A number is as old as one sweep run plus one observer poll, and the age is on the screen. The sweep rebuilds the progress each time the sweep module ticks (every 300 seconds); a quiet tick that publishes no new report pair still rewrites `latest.json` with the new progress. That depends on a host cron line that runs the sweep tick (`superclaude engine tick`, see above); this repository does not install it. Without the line the numbers are as fresh as your last manual `sweep run`, and the screen says `stale` once the file is older than `--sweep-max-age`. Inside one observer session an object whose `observedAt` is older than the last believed one is not shown as newer: the last one stays, marked stale, and keeps its own age. A document dated more than 30 seconds ahead of the observer's clock is not believed, and no band is drawn.
+
+### Where the contract lives
+
+The data contract is `src/superclaude/contracts/progress.schema.json` (`schemaVersion` 1, marked as proposed, not an Orca contract) with its producer in `src/superclaude/contracts/progress.py`. Two rules keep it stable: **additive compatibility** (a new optional field is allowed inside a major version; a reader ignores fields it does not know, and keeps them in the snapshot copy) and **closed enums** (the values of `phase`, `state`, step state and worktree `reason` are closed lists; a value outside the list is an error for the producer and is shown as raw text by a reader). An unknown major version is refused for the progress object only: the rest of the sweep file is read as before. The producer derives the numbers from each package's ledger (`progress.md`) and plan; it needs no report entry and no work report skill, and `/sc:implement` is not changed. The snapshot export (`snapshot.json`) carries the same document, unchanged, under an optional root key `progress`; the snapshot `schemaVersion` stays 1.
+
+### Where the numbers are stored: the options compared
+
+| Option | Freshness | New services | Outcome |
+|---|---|---|---|
+| Derive at read time from the ledger and plan, publish in `latest.json` | Next sweep plus next observer poll | None | **Chosen** |
+| A new per-task status write by `/sc:implement` | Next poll after the write | None | Not chosen; a second record that can disagree with the ledger |
+| A polled status record | Writer plus poll | None if it is `latest.json`; a second timer would be new | Not chosen; `latest.json` already is this record |
+| A central PostgreSQL database | Each publication plus refresh | Database server, credentials, a client library | Not chosen; an open owner decision, not a plan |
+| An embedded SQLite file | Next transaction plus poll | None | Not chosen; another state store beside the ledger |
+| The observer derives it on its own cycle | Observer interval | None | Not chosen; the observer reads one local file and has no worktree list |
+| A file watcher on the ledgers | Sub-second | A watcher per machine | Not chosen; platform specific |
+
+### Owner decisions that stay open
+
+The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brainstorm artifacts only), the **host timer** (assumed present, stated as a dependency), **other services** such as an observer-side derivation (no), the **item scope** (plan tasks only, not issues or pull requests), the **stage meaning** (1 specification, 2 tasks, 3 review and closeout), the **activity rule** (a stage file alone, or finished work, counts as finished or idle), **orphan completion** (a `complete` line for a task that has no `start` line: it counts as done and is recorded as `unstarted`, which is the design's default; the strict alternative would show the package as `orphan-complete`), **nonconforming ledger lines** (unknown, not ignored), **rollout coverage** (legacy and unsupported plans show unknown) and the **specification route scope** (brainstorm only; a skipped artifact is not counted).
+
 ## What the screen will not tell you
 
 The observer is built so that missing data is shown as missing:


Codegraph context (context only):
index_state: fresh
checked_at: 2026-12-23T00:28:00Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1099
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1099
call codegraph only when index_state: fresh, never to widen scope
Second review of Task 16 (one fix pass). The first review found five findings that the orchestrator graded blocking (a false claim with a live-source anchor): F1.1 orphan completion described wrongly, F1.2 the example row, F1.3 the "never a smaller total" promise, F1.4 an "invalid" word that the screen never shows, F1.5 retries. The delta diff above is what changed, in docs/user-guide/observer.md only. PKG = .dev/tasks/to-do/TASK-WF-designSpecR1-20261223-001711.
Facts for the re-check: orphan completion is a `complete` line for a task with no `start` line; the code counts it done and records it as `unstarted` (src/superclaude/contracts/progress.py lines 235 to 243), which is the design default (OD-9), so the page now says so and keeps the unknown-task-id conflict as a separate case in the unknown bullet. The example block is now the 80 column form with `stage ?` for the plan changed row, with a sentence on the 116 and 160 column forms. A row with one counted and one uncounted package draws its bar from the counted one, which the page now says. The page says an object dated more than 30 seconds ahead is not believed and no band is drawn. Retries are the `retry` ledger lines with `step=open`.
No source file changed in this task or in this fix pass; the scope evidence (PKG/artifacts/t16-scope-check.txt) is unchanged.

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/docs/user-guide/observer.md b/docs/user-guide/observer.md
index 8edd4aabc..ff9a841e6 100644
--- a/docs/user-guide/observer.md
+++ b/docs/user-guide/observer.md
@@ -155,16 +155,18 @@ PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/b
 When the sweep group is shown (the live screen), the observation pane gains a **progress band** under the changes line: one project row and one row per worktree. It reads the `progress` object that the sweep publishes inside `latest.json`; it stores nothing and adds no write. With the sweep group off, or with no believed `progress` object, the screen is the one it was before.
 
 ```text
-PROJECT 2 active +?  [#######-------]  5/10 known tasks  open 5  blocked 1  known 2/3  awaiting final 0  age 40s
-  issue-1374              stage 2/3      [########------]   3/5 tasks    1 blocked  retries 1  20m
-  issue-1301              stage 2/3      plan changed
+PROJECT 3 active +?  [#####-----]  5/10 known tasks  open 5  blocked 1
+  issue-1374              stage 2/3      [######----]   3/5 tasks
+  issue-1301              stage ?        plan changed
   issue-1099              stage 1/3      [#####-----]   2/4 milestones
 ```
 
+The example is the 80 column form. From 116 columns the bars are 14 cells (20 from 160) and the project row also holds `known`, `awaiting final` and `age`; the worktree rows add their signals (for example `1 blocked  retries 1  20m`).
+
 - **The project row** counts what the sweep could measure. `active` is the number of worktrees that have work in progress; `+?` is added when the coverage is partial or some worktree is unknown. The fraction is done over total tasks, summed over the packages that could be counted once each, and it is labelled `known tasks` when coverage is partial. `open` is total minus done (it includes blocked and not-started tasks); `blocked` is a part of `open`, not an addition to it. At 80 columns the row shows active, the fraction, open and blocked; from 116 columns it also shows `known`, `awaiting final` and `age`. When the screen has no room for every worktree row the rest is counted as `+k more` on the project row; that text and the fraction are never the part that is cut.
 - **A worktree row** shows its label (24 cells, cut with `>`), `stage N/3`, a bar with its count (`3/5 tasks`, or `2/4 milestones` for a specification run), and, from 116 columns, `blocked`, `retries` and the time of the last change (`last change 20m` at 160 columns). The bar's filled cells are the floor of its width times done over total. Rows are ordered blocked first, then by stage, then by the worktree's own key; they never move because a ratio changed. A row that is cut to the width keeps its fraction and state word, and drops the signals first.
 - **No percent.** No percent is stored anywhere in the data and none is shown; the bar and the numbers are counts. There is no velocity, no estimate of the finish time and no effort figure, because the inputs do not measure them.
-- **Unknown is shown as unknown.** A package or worktree the sweep could not count shows its reason in words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`, `no evidence`) or the single word `unknown`, never `0` and never a smaller total that hides it. A project with no active worktree shows `0 active` and no bar; a project whose task total is 0 while worktrees are active shows the active count and no bar.
+- **Unknown is shown as unknown.** A package or worktree the sweep could not count shows its reason in words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`, `no evidence`) or the single word `unknown`, never `0`. A worktree row that has one counted and one uncounted package draws its bar from the counted one only; the project row's `+?` and the `known tasks` label are the warning that the sums cover the known packages. A ledger line that names a task which is not in the plan marks the package as a conflict with no counts. A project with no active worktree shows `0 active` and no bar; a project whose task total is 0 while worktrees are active shows the active count and no bar.
 - **Why `plan changed`.** Each package's ledger records a hash of its plan and of its source when work starts. If the plan or source file is edited after work began, the old completions no longer belong to the new text, so the row shows `plan changed` or `source changed` instead of a number.
 
 ### What the stages mean
@@ -182,11 +184,11 @@ PROJECT 2 active +?  [#######-------]  5/10 known tasks  open 5  blocked 1  know
 | `known n/m` | Fully measurable active worktrees over active plus unknown worktrees; a finished or idle worktree is in neither number |
 | `awaiting final` | Bound packages whose tasks are all done but whose final review line is not written yet |
 | `age` | Time since the document's own `observedAt`; it is a freshness label, not a productivity score |
-| `retries`, `last change` | On worktree rows only: the count of retry lines in the ledger and the time of its last change |
+| `retries`, `last change` | On worktree rows only: the count of retry attempts (the ledger's `retry` lines with `step=open`) and the time of the ledger's last change |
 
 ### How fresh the numbers are
 
-A number is as old as one sweep run plus one observer poll, and the age is on the screen. The sweep rebuilds the progress each time the sweep module ticks (every 300 seconds); a quiet tick that publishes no new report pair still rewrites `latest.json` with the new progress. That depends on a host cron line that runs the sweep tick (`superclaude engine tick`, see above); this repository does not install it. Without the line the numbers are as fresh as your last manual `sweep run`, and the screen says `stale` once the file is older than `--sweep-max-age`. Inside one observer session an object whose `observedAt` is older than the last believed one is not shown as newer: the last one stays, marked stale, and keeps its own age. A document dated more than 30 seconds ahead of the observer's clock is shown as invalid and no band is drawn.
+A number is as old as one sweep run plus one observer poll, and the age is on the screen. The sweep rebuilds the progress each time the sweep module ticks (every 300 seconds); a quiet tick that publishes no new report pair still rewrites `latest.json` with the new progress. That depends on a host cron line that runs the sweep tick (`superclaude engine tick`, see above); this repository does not install it. Without the line the numbers are as fresh as your last manual `sweep run`, and the screen says `stale` once the file is older than `--sweep-max-age`. Inside one observer session an object whose `observedAt` is older than the last believed one is not shown as newer: the last one stays, marked stale, and keeps its own age. A document dated more than 30 seconds ahead of the observer's clock is not believed, and no band is drawn.
 
 ### Where the contract lives
 
@@ -206,7 +208,7 @@ The data contract is `src/superclaude/contracts/progress.schema.json` (`schemaVe
 
 ### Owner decisions that stay open
 
-The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brainstorm artifacts only), the **host timer** (assumed present, stated as a dependency), **other services** such as an observer-side derivation (no), the **item scope** (plan tasks only, not issues or pull requests), the **stage meaning** (1 specification, 2 tasks, 3 review and closeout), the **activity rule** (a stage file alone, or finished work, counts as finished or idle), **orphan completion** (a ledger line for a task that is not in the plan marks the package as a conflict with no counts; the design's default was to count it done), **nonconforming ledger lines** (unknown, not ignored), **rollout coverage** (legacy and unsupported plans show unknown) and the **specification route scope** (brainstorm only; a skipped artifact is not counted).
+The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brainstorm artifacts only), the **host timer** (assumed present, stated as a dependency), **other services** such as an observer-side derivation (no), the **item scope** (plan tasks only, not issues or pull requests), the **stage meaning** (1 specification, 2 tasks, 3 review and closeout), the **activity rule** (a stage file alone, or finished work, counts as finished or idle), **orphan completion** (a `complete` line for a task that has no `start` line: it counts as done and is recorded as `unstarted`, which is the design's default; the strict alternative would show the package as `orphan-complete`), **nonconforming ledger lines** (unknown, not ignored), **rollout coverage** (legacy and unsupported plans show unknown) and the **specification route scope** (brainstorm only; a skipped artifact is not counted).
 
 ## What the screen will not tell you
 

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B2 ac=scope at=docs/user-guide/observer.md:209 anchor=src/superclaude/contracts/progress.py:235-243 chk=n,y,n,n family=open-decision-orphan fix=describe orphan completion as a complete line for a task with no start line, counted done and recorded as unstarted (the design default OD-9), and keep the unknown-task-id conflict apart as another case covers="list the owner decisions that stay open (... orphan completion ...)" first=A1 origin=new: The page described orphan completion as a ledger line for a task not in the plan and said the code differs from the design default; the code follows the default and unknown-task-id is a separate case.
F1.2 sev=blocking trigger=B2 ac=scope at=docs/user-guide/observer.md:160 anchor=src/superclaude/contracts/progress.py:567-570 chk=n,y,n,n family=example-row fix=show stage ? for the plan changed row and draw the example at one width class first=A1 origin=new: A plan changed worktree has no valid package, so its stage index is null and the row reads stage ?; the example also mixed bar widths of two width classes.
F1.3 sev=blocking trigger=B2 ac=T16.AC3 at=docs/user-guide/observer.md:167 anchor=src/superclaude/cli/observe/render.py:1249-1253 chk=n,y,n,n family=unknown-wording fix=say that a row with one counted and one uncounted package draws its bar from the counted one and that the project row's +? and known tasks label carry the warning first=A1 origin=new: The page promised never a smaller total that hides an unknown package; a worktree row sums its known packages only.
F1.4 sev=blocking trigger=B2 ac=scope at=docs/user-guide/observer.md:189 anchor=src/superclaude/cli/observe/view.py:676 chk=n,y,n,n family=invalid-wording fix=say the document is not believed and no band is drawn first=A1 origin=new: build_view discards the invalid state and the screen shows no invalid word.
F1.5 sev=blocking trigger=B2 ac=scope at=docs/user-guide/observer.md:185 anchor=src/superclaude/contracts/progress.py:214-215 chk=n,y,n,n family=kpi-retries fix=write retry attempts, the ledger retry lines with step=open first=A1 origin=new: Only retry lines with step=open are counted as retries.

Saved-probe re-check hit locations (may be empty): 
grep -n -E -e 'orphan completion|smaller total|shown as invalid|count of retry lines|stage 2/3      plan changed' -- docs/user-guide/observer.md
211:The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a spe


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
