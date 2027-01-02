# Observer Guide: the `superclaude observe` Dashboard

`superclaude observe` is a read-only terminal dashboard for the person who supervises AI worker sessions running under Orca. It answers three questions at a glance: is anything waiting on me, can I trust what I am looking at, and which worker does a question belong to. It reads Orca and shows what Orca reports. It never writes to Orca: no key and no option maps to an Orca call.

For the one-line option table see [CLI groups](cli-groups.md#superclaude-observe). For the agent-facing half of supervision (the coordinator session, the sweep report and `/sc:closeout`) see the [Orchestrator mode guide](orchestrator-mode.md).

## What you need

- Orca installed, with `orca-ide` or `orca` on your `PATH`. The observer tries `orca-ide` first, then `orca`, and uses the first one that answers `skills list` and lists the `orca-cli` topic, so a program that merely has the name `orca` (for example a screen reader) is never used. (`superclaude sweep run` is different: it uses `orca-ide`, or the program named by the `ORCA_CLI_COMMAND` environment variable, and never a bare `orca`.)
- A terminal at least 80 columns wide. Below 80 it prints `terminal too narrow (min 80)` and still shows the gap notice.
- For the questions screen: the terminal that already holds the Orca Run (see [Coordinator questions](#coordinator-questions)).

No Orca? Replay a synthetic fixture instead. Its first line always says `SYNTHETIC FIXTURE <name>, not Orca data`:

```bash
superclaude observe --once --fixture base --width 116
```

## Quick start

| You want | Run |
|---|---|
| The live dashboard | `superclaude observe` |
| One Run only | `superclaude observe --run <runId>` |
| The live dashboard with the coordinator's questions | `superclaude observe --questions --run <runId>` |
| One plain-text record on standard output | `superclaude observe --once` |
| One screen as text, at a fixed width | `superclaude observe --once --width 116` (160, 116 or 80) |
| ASCII only (no box-drawing or dot glyphs) | add `--ascii` (also chosen for a terminal that is not UTF-8) |
| No colour | set `NO_COLOR=1` (any non-empty value) |
| The JSON snapshot in a file you choose | add `--snapshot FILE` |

The live screen needs a terminal on standard input. Without one it prints `interactive mode needs a terminal on standard input; use --once`.

## The screens

The observer has two screens. You do not switch between them: the questions screen appears when you start with `--questions --run <runId>`, and replaces the plain ledger.

### The worker ledger (default)

One row per worker that Orca reports. Under the header you see:

- **The gap notice.** `Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"` means the observer is not reading questions. It does not mean there are none.
- **The observation window.** `worker-list OK 0s` is the age and state of the last read of Orca's worker list (`OK`, `STALE` after about 45 seconds, or `NOT AVAILABLE`). `collected 80 / reported 80` is how many rows the observer got against how many Orca says exist. If these differ the list is partial and the screen says so. A line such as `no source: settled, frozen, cost` lists the three things Orca does not report, so the observer does not guess them.
- **The ledger table.** Columns at 116 and 80 columns: the worker's next-action kind exactly as Orca gives it (`kind`), the dispatch id, whether the worker is alive, its status and the age of the evidence. The 160-column table adds the Run and the worker state.
  - A worker shows one green `ACTIVE` badge only when its dispatch status, terminal state and outcome are `active`, `active` and `none`. Any other combination, including a missing value, is shown as three separate raw values (for example `blocked/active/none`). A value Orca did not send is shown as `unknown`, never as `0` or `none`.
  - Liveness is a dot (`o` in ASCII mode). Any state other than alive is spelled out next to the dot.
  - The frozen marker appears in a status cell only when you replay a fixture (`--fixture`); a live run never shows it, because Orca does not report a policy-frozen state. A worker that changed since you marked a baseline carries a star.
- **The footer.** The key list and `shown 8/54`: rows on screen against rows collected. Historical rows are hidden until you press `h`; the hidden count is shown first (`26 historical hidden (h)`).

Example, 116 columns, ASCII (from `--fixture base`, synthetic data):

```text
ORCA OBSERVER  SYNTHETIC FIXTURE base, not Orca data  scope=all                                            READ ONLY
+- COORDINATOR QUESTIONS ----------------------------------------------------------------------------------------+
| Human questions: source UNVERIFIED, 0 rows interpreted, not "no questions"  26 historical hidden (h)             |
+------------------------------------------------------------------------------------------------------------------+
+- OBSERVATION WINDOW -------------------------------------------------------------------------------------------+
| worker-list OK 0s  messages UNVERIFIED (not read)  sweep file: age 731h, stale                                   |
| collected 80 / reported 80  no source: settled, frozen, cost                                                     |
| source counts: active 54 / reclaimable 0 / retained 13 / released 13                                             |
| new baseline at 23:21 (observer started) | changed since 23:21 (0)                                               |
+------------------------------------------------------------------------------------------------------------------+
```

In this fixture the sweep file is the fixture's own old file, so its age (731h here; it grows each day) and `stale` always show. The `source counts` line shows the four counts the snapshot carries (active, reclaimable, retained, released); one that is missing reads `unknown`. The baseline line is the `m` mark described under [Keys](#keys); the observer sets one when it starts.

### Coordinator questions

`--questions` lists the messages of type `question` that workers sent to the coordinator in **one named Run**. Start the observer from the terminal that already holds that Run: it never runs `run-use` and never binds to a Run.

```bash
superclaude observe --questions --run run_0123456789ab
```

The screen is one stack of panes (at 160 and 116 columns; the same content without the extra panes at 80):

1. **A count strip.** `SEEN IS NOT RESOLVED` with the number of questions the observer has seen and the words `closed by evidence: unavailable`. Seen is not the same as resolved: Orca has no read marker, so an answered question stays listed. At 80 columns the strip is one line, `seen !done: N | proof-done: unavailable`.
2. **The question list.** Oldest first. Each row is the age (amber), then the question text. The title says `reasons: none in source`; a row shows a reason only when the source gave one. Rows lead; the caveats sit under them. A question that left the source window is marked `[no longer in source window]`.
3. **A `RETAIN CONTEXT` pane.** The Run the list covers, the note that answered questions stay listed, and the retention note (`retention reset at HH:MM; questions observed before this start are not retained`). When the terminal is short, this pane and then the count strip are dropped and their lines move back into the list pane, so no caveat disappears.

The list is bounded best effort: coverage is unknown, at most 100 rows are read at a time, and a burst of more than 100 rows between reads may be lost. The observer says so on screen. The questions are in this process's memory only; they are reset when the observer restarts.

### The Decision Desk

Press `n` (next) or `p` (previous) on the questions screen to select a question. The Decision Desk opens for it:

- **The question pane** (amber): the question's age and its full text, up to four lines, cut with `...` if longer. Any 32-character or longer hexadecimal run (such as a plan hash) is removed from the text on screen. Nobody reads or compares a 64-character hash, and the full text is not kept. The question text appears **only on screen**: it is never written to the plain-text record or the JSON snapshot.
- **The linked session pane** (`LINKED SESSION`): the one worker the question belongs to, if the observer can verify the link: session id, state, whether it is alive (with the age of that evidence), its next action, its status badge and its worktree. The worktree line says `(this session only)`: other sessions in the same worktree are not assumed to be affected. If the question cannot be linked to a worker, the pane says why instead of guessing.
- **The question list** stays beside or under it with the selected row marked `▸` (`>` in ASCII).

At 160 and 116 columns the desk is two columns (question and list on the left, linked session on the right at 160; question across the top over linked session and list at 116). At 80 columns the three panes are stacked. Press `Esc` to clear the selection.

If the height is too small for the desk, the desk is replaced by a one-line notice instead of a cut-off pane.

## Keys

| Key | What it does |
|---|---|
| `j` / `k` (or Down / Up) | Move the selection through the worker rows. The selection follows the worker, not the line number, when rows reorder. |
| `Enter` | Open the inspector for the selected worker: every id in full, wrapped, and `unknown (absent in source)` for any field Orca did not send. |
| `d` / `u` (in the inspector) | Scroll down and up. A line says `n more fields below (d)`. |
| `r` / `w` / `x` (in the inspector, when the sweep group is shown) | `r` opens or closes the sweep's recommendation text for the row, `w` the watcher state (the ask relay's last complete scan and whether delivery was on time when the sweep ran), `x` closes both. Both are closed by default and stay as you set them when you move to another row. |
| `Esc` | Close the inspector (or clear the selected question). |
| `/` | Filter rows by text. `Enter` applies, counts show filtered against global totals (`k of n`). |
| `h` | Show or hide historical rows. |
| `m` | Mark now. Workers that change afterwards are starred and `changed since HH:MM (n)` appears. |
| `n` / `p` | Select the next or previous question (questions screen only). |
| `y` / `x` (with a question selected) | Record whether answering it was the right call: `y` yes, `x` no. After a vote the question pane of the Decision Desk shows it as its last line, and pressing the other key changes it. The desk is hidden on a short terminal; the status message still names the vote. |
| `v` | Switch between the worker list and the [one-line view](#the-one-line-view). |
| `e` | Export: write the plain-text record to a new file. It does not write the JSON snapshot, which a live session rewrites by itself (see [Files](#files-it-writes)). The file name carries the time to the whole second, so two exports in the same second overwrite each other. |
| `q` or Ctrl-C | Quit. The terminal is restored; Ctrl-Z then `fg` also repaints correctly. |

There is no refresh key. The observer reads Orca once every 15 seconds, with at most 5 Orca calls per read, and repaints at least twice a second so ages move.

The shown key list is shortened to the most used keys; the others still work.

## Session fields and the one-line view

With the sweep group shown, the row detail also says what each session is doing: `task`, `done`, `left` and `needs you`, its `pull request` (number and address, `(draft)` when it is one), each plan step by name with its state word (`done`, `running`, `failed`, `open`) and the `next step`. A step line is coloured by that word. A value with no source reads `unknown`; old data is marked `stale`. A package lists at most 40 step names, each cut to 80 characters, and a worktree with several packages lists each under its key. Sources are in [Where each session field comes from](#where-each-session-field-comes-from).

### The one-line view

`v` draws one line per session: dispatch id, `#<issue>`, `PR#<number>`, lifecycle, phase, state and `stale` when the data is old. A missing issue or pull request shows `-`. The full addresses are in the row detail. The state is the first that applies:

| State | When |
|---|---|
| `blocked` | the session waits on a person, its plan has a blocked task, or Orca reports it `failed` or `stopped` |
| `stuck` | the sweep marked it `hung` or `helper_hung` |
| `at-pr` | an open pull request is linked |
| `done` | it settled with a `succeeded` or `partial` result |
| `running` | its lifecycle is `running` |
| `unknown` | none of the above |

## Widths, colour and ASCII

- **Widths.** The layout depends on the terminal width: 160 columns and wider gets the full table, 116 to 159 the line form, 80 to 115 the short form, and anything below 80 the `terminal too narrow` notice. `--width 160|116|80` pins one of the three, mostly for `--once`.
- **Colour.** The observer detects colour depth from `NO_COLOR`, `TERM` and `COLORTERM`: no colour, 16 colours, 256 colours, or truecolor (`COLORTERM=truecolor` or `24bit`). In 16 colours the eight roles (amber for what needs you, cyan for counts, slate for frames, and so on) keep eight different colours.
- **`NO_COLOR`.** With `NO_COLOR` set to any non-empty value the output holds no escape codes, and the text is the same as in colour. Bold and dim are not used either, so nothing depends on colour or weight.
- **`--ascii`.** The frames become `+ - |`, the liveness dot becomes `o` and the big figure uses `#`. The output is pure ASCII.
- **Piped output.** `--once --width N` prints plain text with no escape codes when output is not a terminal.
- There is no blinking, no mouse support and no animation.

## Files it writes

| Trigger | File | Mode |
|---|---|---|
| `e` in the live screen | `observe-<timestamp>.txt`, the plain-text record only, under `${XDG_STATE_HOME:-~/.local/state}/superclaude/observe/`. The time in the name is to the whole second, so two exports in the same second overwrite each other | 600 |
| A live session (automatic, no key) | `snapshot.json` in that same folder, or at the path given by `--snapshot FILE`. It is overwritten once per read cycle, so it is the latest state, not a copy saved at export time | 600 |
| A `--fixture` session | A snapshot only when you pass `--snapshot FILE`; no automatic file | 600 |
| `--once` | The plain-text record on standard output; a snapshot only when you add `--snapshot` | n/a |
| `y` or `x` on a selected question | `votes.jsonl` in `${XDG_STATE_HOME:-~/.local/state}/superclaude/observe/`: one appended line per vote with `runId`, `id` (the message id), `rightCall` (true or false) and `at` (UTC time). The latest line for a question wins. Saved votes are read when the observer starts. A vote answers nothing and permits nothing; no question text is saved | 600 |

The record and the snapshot hold ids, times and counts. They never hold question text, message bodies, prompts, tokens or secrets. A question line in the record holds the question's id and age, not its subject.

## Keeping the sweep file fresh

The observer shows facts from the sweep (`superclaude sweep run`, see [Orchestrator mode](orchestrator-mode.md)) in the row detail: the sweep's class and rule, its evidence, its own "next inspection" sentence and the state of the ask relay. It only **reads** one local file and never runs the sweep.

- **The file.** Every successful `sweep run`, and every engine tick whose `sweep` module ran, rewrites `latest.json` in the sweep folder in place with the full JSON object (the one `sweep run --json-version 1` prints; by default `sweep run` prints a compact one), after copying the old content to `latest.json.bak` (the first run creates the file). The file keeps its identity, so a tab kept open on it updates. The sweep holds a lock while it writes and the observer takes a shared lock to read, so it waits out a rewrite (up to half a second, then shows `busy`) and, if a read still does not parse, reads once more after a quarter second. A viewer that does not lock can still catch the file mid-write; the new text is written first and the file is then cut to length, so the file is complete JSON at every moment except during the one write call. The observer opens only that file and never lists the folder, so the folder's size does not matter. Until the first `sweep run` after you upgrade there is no `latest.json`, and the screen says so.
- **History.** The sweep keeps one hour of its own timestamped reports in that folder and deletes its own older ones after each successful run. The hour is one constant in the sweep code, `HISTORY_RETENTION_SECONDS`, which can be raised when you want more history for debugging. The engine tick keeps the newest report pair whatever its age, because a quiet tick publishes no new pair for up to 30 minutes and `latest.json` still names that one. The first run after the upgrade also removes the older timestamped files. This applies to the default folder `<checkout>/.dev/sweeps` only; a folder given with `--output` is never trimmed and gets no `latest.json`.
- **Where the observer looks.** In the sweep folder of the checkout it runs in (`.dev/sweeps` of the nearest parent folder), or in the folder you give with `--sweep-dir <checkout>/.dev/sweeps`. Run inside a linked worktree that has no `.dev/sweeps` of its own, it also tries the main checkout's `.dev/sweeps`, found by reading the worktree's `.git` pointer file (at most 4096 bytes; no process and no git). A pointer file that is longer or of another shape gives `not configured`, not an error. A replay (`--fixture`) reads only its own fixture file.
- **How old is too old.** The sweep line shows the file's age and says `stale` once it is older than `--sweep-max-age`. The default is 1200 seconds (20 minutes): four intervals of the engine tick's 300 second sweep, or two of the 10 minute `sweep run` job shown below. The limit cannot be switched off (0 is refused); give a larger number to raise it.
- **The schedule.** Nothing in the package installs a crontab. The supported way to keep the file fresh is `superclaude engine tick --root <checkout>`, started every minute by a cron line you add: its `sweep` module runs every 300 seconds and writes `latest.json` (see [`superclaude engine`](cli-groups.md#superclaude-engine), [Sweep Engine](../developer-guide/sweep-engine.md) and its [runbook](../developer-guide/sweep-engine-runbook.md) for the line). The hand-written `sweep run` job below is the way it was done before the engine, and still works. It follows the pattern of the ledger job in the [Run ledger guide](run-ledger.md), with its own lock and log file so the two jobs never make each other skip a run, and the same explicit `PATH` (the folder of `superclaude` and of the Orca CLI shim, because the sweep calls Orca):

```text
PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/bin:/bin
3-59/10 * * * * flock -n "$HOME/.local/state/superclaude/sweep-run.cron.lock" superclaude sweep run --root <checkout> >> "$HOME/.local/state/superclaude/sweep-run.cron.log" 2>&1
```

- **`--root` is needed.** `sweep run` finds its checkout from the current folder, and a cron job has none, so the line names the checkout.
- **A Run is needed.** Without `--run`, a cron job has no terminal-bound Run and reads the Run ledger instead, so the ledger job (`superclaude sweep ledger`) must exist first; without it the sweep stops with `run "superclaude sweep ledger" first`.

## Progress: the project row and the worktree rows

When the sweep group is shown (the live screen), the observation pane gains a **progress band** under the changes line: one project row and one row per worktree. It reads the `progress` object that the sweep publishes inside `latest.json`; it stores nothing and adds no write. With the sweep group off, or with no believed `progress` object, the screen is the one it was before.

```text
PROJECT 2 active +?  [######----]  3/5 known tasks  open 2  blocked 0
  issue-1099              stage 1/3      [#####-----]   2/4 milestones
  issue-1374              stage 2/3      [######----]   3/5 tasks
  issue-1301              stage ?        plan changed
```

The example is the 80 column form, with two active worktrees (a specification run and a plan under way) and one worktree whose plan changed: that one is unknown, not active, so the sums cover the counted plan only (`known tasks`) and the `+?` says so. Rows are ordered by stage and the unknown one comes last. From 116 columns the bars are 14 cells (20 from 160) and the project row also holds `known`, `awaiting final` and `age`; the worktree rows add their signals (for example `1 blocked  20m`).

- **The project row** counts what the sweep could measure. `active` is the number of worktrees that have work in progress; `+?` is added when the coverage is partial or some worktree is unknown. The fraction is done over total tasks, summed over the packages that could be counted once each, and it is labelled `known tasks` when coverage is partial. `open` is total minus done (it includes blocked and not-started tasks); `blocked` is a part of `open`, not an addition to it. At 80 columns the row shows active, the fraction, open and blocked; from 116 columns it also shows `known`, `awaiting final` and `age`. When the screen has no room for every worktree row the rest is counted as `+k more` on the project row; that text and the fraction are never the part that is cut.
- **A worktree row** shows its label (24 cells, cut with `>`), `stage N/3`, a bar with its count (`3/5 tasks`, or `2/4 milestones` for a specification run), and, from 116 columns, `blocked` and the time of the last change (`last change 20m` at 160 columns). The bar's filled cells are the floor of its width times done over total. Rows are ordered blocked first, then by stage, then by the worktree's own key; they never move because a ratio changed. A row that is cut to the width keeps its fraction and state word, and drops the signals first. Milestones show only while no plan is bound to the worktree; once one is, the row shows that plan's tasks, or why they cannot be counted.
- **No percent.** No percent is stored anywhere in the data and none is shown; the bar and the numbers are counts. There is no velocity, no estimate of the finish time and no effort figure, because the inputs do not measure them.
- **Unknown is shown as unknown.** A package or worktree the sweep could not count shows its reason in words (`plan changed`, `source changed`, `ledger too large`, `ledger nonconforming`, `package unbound`, `no evidence`) or the single word `unknown`, never `0`. A worktree row that has one counted and one uncounted package draws its bar from the counted one only; the project row's `+?` and the `known tasks` label are the warning that the sums cover the known packages. A ledger line that names a task which is not in the plan marks the package as a conflict with no counts. A project with no active worktree shows `0 active` and no bar; a project whose task total is 0 while worktrees are active shows the active count and no bar.
- **Why `plan changed`.** Each package's ledger records a hash of its plan and of its source when work starts. If the plan or source file is edited after work began, the old completions no longer belong to the new text, so the row shows `plan changed` or `source changed` instead of a number.

### What the stages mean

`stage 1/3` is specification (research, spec or a brainstorm run), `stage 2/3` is task execution (a bound plan with a task not done), and `stage 3/3` is review and closeout (every task of the plan done). Stage 3 does not mean merged or released. A worktree whose stage file says `plan`, `implement` or `debug` but has no bound package has no stage number and shows `package unbound`. Specification progress is a count of four brainstorm artifacts (`seed-brief.md`, one regular file in `enrichment/`, `merged-requirements.md`, `return-contract.yaml`) and exists for the brainstorm route only; a skipped earlier artifact shows `missing` in the data and is not counted. Other specification routes show unknown sub-progress.

### The numbers on the row

| Label | What it measures |
|---|---|
| `active` | Worktrees with a bound unfinished package or a specification run whose four artifacts are not all present; `+?` when coverage is partial or a worktree is unknown |
| `done/total tasks` | Completed tasks over the tasks of the plan headings, summed over counted packages (`known tasks` when coverage is partial) |
| `open` | Total minus done, including blocked and not-started tasks |
| `blocked` | Tasks whose last ledger record is a blocked verdict or a halt (a part of `open`) |
| `known n/m` | Fully measurable active worktrees over active plus unknown worktrees; a finished or idle worktree is in neither number |
| `awaiting final` | Bound packages whose tasks are all done but whose final review line is not written yet |
| `age` | Time since the document's own `observedAt`; it is a freshness label, not a productivity score |
| `last change` | On worktree rows only: the time of the ledger's last change |

### How fresh the numbers are

A number is as old as one sweep run plus one observer poll, and the age is on the screen. The sweep rebuilds the progress each time the sweep module ticks (every 300 seconds); a quiet tick that publishes no new report pair still rewrites `latest.json` with the new progress. That depends on a host cron line that runs the sweep tick (`superclaude engine tick`, see above); this repository does not install it. Without the line the numbers are as fresh as your last manual `sweep run`, and the screen says `stale` once the file is older than `--sweep-max-age`. Inside one observer session an object whose `observedAt` is older than the last believed one is not shown as newer: the last one stays, marked stale, and keeps its own age. A document dated more than 30 seconds ahead of the observer's clock is not believed, and no band is drawn.

### Where the contract lives

The data contract is `src/superclaude/contracts/progress.schema.json` (`schemaVersion` 1, marked as proposed, not an Orca contract) with its producer in `src/superclaude/contracts/progress.py`. Two rules keep it stable: **additive compatibility** (a new optional field is allowed inside a major version; a reader ignores fields it does not know, and keeps them in the snapshot copy) and **closed enums** (the values of `phase`, `state`, step state and worktree `reason` are closed lists; a value outside the list is an error for the producer and is shown as raw text by a reader). An unknown major version is refused for the progress object only: the rest of the sweep file is read as before. The producer derives the numbers from each package's ledger (`progress.md`) and plan; it needs no report entry and no work report skill, and `/sc:implement` is not changed. The snapshot export (`snapshot.json`) carries the same document, without the plan step names (`taskSteps`), under an optional root key `progress`; the snapshot `schemaVersion` stays 1.

### Where the numbers are stored: the options compared

| Option | Freshness | New services | Outcome |
|---|---|---|---|
| Derive at read time from the ledger and plan, publish in `latest.json` | Next sweep plus next observer poll | None | **Chosen** |
| A new per-task status write by `/sc:implement` | Next poll after the write | None | Not chosen; a second record that can disagree with the ledger |
| A polled status record | Writer plus poll | None if it is `latest.json`; a second timer would be new | Not chosen; `latest.json` already is this record |
| A central PostgreSQL database | Each publication plus refresh | Database server, credentials, a client library | Not chosen; an open owner decision, not a plan |
| An embedded SQLite file | Next transaction plus poll | None | Not chosen; another state store beside the ledger |
| The observer derives it on its own cycle | Observer interval | None | Not chosen; the observer reads one local file and has no worktree list |
| A file watcher on the ledgers | Sub-second | A watcher per machine | Not chosen; platform specific |

### Owner decisions that stay open

The design uses a default for each of these and nothing here has been decided by the owner: a **central database** (default no), a **new per-task write** by the executor (no), a **writer for a specification record** (no; brainstorm artifacts only), the **host timer** (assumed present, stated as a dependency), **other services** such as an observer-side derivation (no), the **item scope** (plan tasks only, not issues or pull requests), the **stage meaning** (1 specification, 2 tasks, 3 review and closeout), the **activity rule** (a stage file alone, or finished work, counts as finished or idle), **orphan completion** (a `complete` line for a task that has no `start` line: it counts as done and is recorded as `unstarted`, which is the design's default; the strict alternative would show the package as `orphan-complete`), **nonconforming ledger lines** (unknown, not ignored), **rollout coverage** (legacy and unsupported plans show unknown) and the **specification route scope** (brainstorm only; a skipped artifact is not counted).

## Where each session field comes from

No new transcript reading, no new model call and no new hosting-service call is added for these fields. `needs you` and `stuck` rest on values the sweep already derives partly from session transcripts.

| Field | Source | `unknown` when |
|---|---|---|
| what the task is | the open pull request's title, else the issue number from the branch name | neither is known |
| what is done | the matched plan package's task counts and step names | no worktree match or no counted package |
| what is left | the same counts and names | the same |
| needs you | the sweep row's `waiting_kind` and class | the session has no sweep row, or nothing is waiting and the class is missing or `could not determine` |
| issue link | the branch name (`detail.links.issue`) | the branch has no issue number; the address is left out for a repository that is not linkable |
| pull request link | the sweep's open pull request list, matched by branch | no open pull request, several on one branch, an unknown branch, a repository that is not linkable, or the list was not read |
| step names and states | plan task headings and ledger records, published by the sweep | no worktree match, facts unknown or in conflict, or the names were dropped to fit the sweep file's size limit |
| next step | the first open step after the last done or running one, in plan order | no such step, or the plan has more tasks than the published names |
| lifecycle | the sweep row's `lifecycle` | the session has no sweep row |
| phase | the `phase` of the matched progress package | no package, or several that differ |
| stuck | the sweep row's `retry` mark | the session has no sweep row |

Limits:

- Only open pull requests are listed; a merged or closed one disappears.
- A manual `sweep run` reads no pull requests; only the scheduled tick does.
- Sessions that share one worktree show the same steps.
- A worktree package with no usable facts is left out of done, left and next step, and a `packages not counted below` line says how many.
- A finished plan moved to the done folder is not measured, so its steps show `unknown`.
- Step names are stored under `.dev/sweeps` and printed by `sweep run --json-version 1`. Pull request titles are stored there by the scheduled tick, which is the only run that reads them. The observer's export leaves both out.

## What the screen will not tell you

The observer is built so that missing data is shown as missing:

- `unknown` is not `0`, `false` or `none`. A field Orca omits is printed `unknown`.
- A partial list is not a complete list. `collected n / reported T` is always on screen.
- Stale is not failed. After about 45 seconds the freshness cell says `STALE` and the values are kept as last read, with the time.
- A dirty or shared worktree is not conflict evidence. The observer never infers failure, conflict or approval from missing evidence.
- Elapsed time is not progress, and a missing cost is not zero cost. Settled, policy-frozen and cost figures are shown as unavailable because Orca does not report them.
- Synthetic Run counts are not real capacity. The fixtures and tests that draw 5, 8 and 10 Runs with 50, 80 and 100 sessions check that the screens stay readable and keep every row at those sizes. They do not measure how many Runs or sessions an orchestrator or Orca can really carry, and no size here has been tried live.

## Troubleshooting

| You see | Meaning and fix |
|---|---|
| `worker-list NOT AVAILABLE (no Orca CLI validated)` and `collected unknown / reported unknown` | Neither `orca-ide` nor `orca` is on `PATH`, or neither validated. Install Orca or fix `PATH`. |
| `worker-list STALE` | The last read is older than about 45 seconds. Orca may be busy or stopped. The values shown are the last good ones. It recovers by itself. |
| `--questions needs --run <runId>: it reads the questions of one named Run only` | Add `--run`. |
| `--questions needs a live source; it cannot be combined with --fixture` | Remove `--fixture`. |
| `terminal too narrow (min 80)` | Widen the terminal to at least 80 columns. |
| A question you answered is still listed | Expected. There is no read marker, so answered questions stay listed until the observer restarts. |
| Two observers make Orca slow | The poll caps are per observer process. Run one. |

## Not built

- **Remote fleet** (`--include-remote`, rows grouped by host): not built. It is tracked as a backlog item in issue [#604](https://github.com/IronbellyOrg/IronClaude/issues/604). Every count the observer shows covers the local host only.
- **Opening a session from the view:** not built. Orca has a command for switching tabs, but it is not verified to move anything you see in a Coder workspace; see [the review record](../developer-guide/observer-session-opening-and-zellij-review.md).
- **A written summary of what a session has said or done:** not built. The task, done, left and needs-you lines are assembled from the data in [Where each session field comes from](#where-each-session-field-comes-from).
- **Any action.** The observer never approves, retries, terminates, dispatches, merges or messages. It also never sends anything through the issue watcher or a workspace listener.
