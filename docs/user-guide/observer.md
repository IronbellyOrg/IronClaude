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
| `e` | Export: write the plain-text record to a new file. It does not write the JSON snapshot, which a live session rewrites by itself (see [Files](#files-it-writes)). The file name carries the time to the whole second, so two exports in the same second overwrite each other. |
| `q` or Ctrl-C | Quit. The terminal is restored; Ctrl-Z then `fg` also repaints correctly. |

There is no refresh key. The observer reads Orca once every 15 seconds, with at most 5 Orca calls per read, and repaints at least twice a second so ages move.

The shown key list is shortened to the most used keys; the others still work.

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

The record and the snapshot hold ids, times and counts. They never hold question text, message bodies, prompts, tokens or secrets.

## Keeping the sweep file fresh

The observer shows facts from the sweep (`superclaude sweep run`, see [Orchestrator mode](orchestrator-mode.md)) in the row detail: the sweep's class and rule, its evidence, its own "next inspection" sentence and the state of the ask relay. It only **reads** one local file and never runs the sweep.

- **The file.** Every successful `sweep run`, and every engine tick whose `sweep` module ran, rewrites `latest.json` in the sweep folder in place with the same JSON it prints, after copying the old content to `latest.json.bak` (the first run creates the file). The file keeps its identity, so a tab kept open on it updates. The sweep holds a lock while it writes and the observer takes a shared lock to read, so it waits out a rewrite (up to half a second, then shows `busy`) and, if a read still does not parse, reads once more after a quarter second. A viewer that does not lock can still catch the file mid-write; the new text is written first and the file is then cut to length, so the file is complete JSON at every moment except during the one write call. The observer opens only that file and never lists the folder, so the folder's size does not matter. Until the first `sweep run` after you upgrade there is no `latest.json`, and the screen says so.
- **History.** The sweep keeps one hour of its own timestamped reports in that folder and deletes its own older ones after each successful run. The hour is one constant in the sweep code, `HISTORY_RETENTION_SECONDS`, which can be raised when you want more history for debugging. The engine tick keeps the newest report pair whatever its age, because a quiet tick publishes no new pair for up to 30 minutes and `latest.json` still names that one. The first run after the upgrade also removes the older timestamped files. This applies to the default folder `<checkout>/.dev/sweeps` only; a folder given with `--output` is never trimmed and gets no `latest.json`.
- **Where the observer looks.** In the sweep folder of the checkout it runs in (`.dev/sweeps` of the nearest parent folder), or in the folder you give with `--sweep-dir <checkout>/.dev/sweeps`. A replay (`--fixture`) reads only its own fixture file.
- **How old is too old.** The sweep line shows the file's age and says `stale` once it is older than `--sweep-max-age`. The default is 1200 seconds (20 minutes): four intervals of the engine tick's 300 second sweep, or two of the 10 minute `sweep run` job shown below (the text of `observe --help` still names only the 10 minute job). The limit cannot be switched off (0 is refused); give a larger number to raise it.
- **The schedule.** Nothing in the package installs a crontab. The supported way to keep the file fresh is `superclaude engine tick --root <checkout>`, started every minute by a cron line you add: its `sweep` module runs every 300 seconds and writes `latest.json` (see [`superclaude engine`](cli-groups.md#superclaude-engine), [Sweep Engine](../developer-guide/sweep-engine.md) and its [runbook](../developer-guide/sweep-engine-runbook.md) for the line). The hand-written `sweep run` job below is the way it was done before the engine, and still works. It follows the pattern of the ledger job in the [Run ledger guide](run-ledger.md), with its own lock and log file so the two jobs never make each other skip a run, and the same explicit `PATH` (the folder of `superclaude` and of the Orca CLI shim, because the sweep calls Orca):

```text
PATH=<folder of superclaude>:<folder of the Orca CLI shim>:/usr/local/bin:/usr/bin:/bin
3-59/10 * * * * flock -n "$HOME/.local/state/superclaude/sweep-run.cron.lock" superclaude sweep run --root <checkout> >> "$HOME/.local/state/superclaude/sweep-run.cron.log" 2>&1
```

- **`--root` is needed.** `sweep run` finds its checkout from the current folder, and a cron job has none, so the line names the checkout.
- **A Run is needed.** Without `--run`, a cron job has no terminal-bound Run and reads the Run ledger instead, so the ledger job (`superclaude sweep ledger`) must exist first; without it the sweep stops with `run "superclaude sweep ledger" first`.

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
- **Per-session plain-English summaries, issue and pull-request links, named steps, and opening a session from the view:** not built. The observer shows the facts Orca reports and navigation only.
- **Any action.** The observer never approves, retries, terminates, dispatches, merges or messages. It also never sends anything through the issue watcher or a workspace listener.
