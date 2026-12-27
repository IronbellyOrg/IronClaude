# Task 8: round 1 of the collection

Round 1 ran twice. The values of the last run come first; the first run is kept under its own heading below.

## The last run (rerun after the collector repair)

Run by the coordinator (message `msg_3d2404c63204`), after `git fetch origin`, in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`:

```
uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25
```

- Start: 2026-12-27T05:08:35Z
- End: 2026-12-27T05:30:59Z
- Exit code: 0
- Last lines printed: the heading `labels to remove and read again:`, 37 issue numbers (339, 590, 611, 695, 753, 757, 773, 774, 775, 792, 799, 917, 998, 1000, 1001, 1002, 1003, 1004, 1006, 1007, 1009, 1010, 1011, 1041, 1077, 1188, 1402, 1469, 1470, 1471, 1472, 1476, 1479, 1554, 1671, 1766, 1779) and the note to append a line to `reader-cases.sha256` once a listed claim is read again.
- Files: `cases.jsonl` 380 lines, `prs.jsonl` 598, `raw.sha256` 5371, `reader-cases.sha256` 343; `raw/collection.json` (380 claims) and `raw/integration-tips.json` exist.
- The collector line of `raw.sha256` is `0d7a6678f86193be2a48e5c05dc1ac7cb2b2bf854a1dbcc1fc16b9dbe2d90e56  collect.py`, the "after" value of the repair's change list in `.dev/tasks/done/TASK-WF-issue1673Part03C-20261227-042706/artifacts`. It is no longer the value in `./artifacts/change-list.md` of this package: the coordinator ordered the repair (`msg_bbd2d36dafdc`).
- `sha256sum -c raw.sha256` in the experiment folder: exit 0, 5371 lines `OK`, no other line. sha256 of `raw.sha256`: `2f70cc1046708b6080c7bee630362b6dcd1781d9eb665a94c336337aa6fef258`.
- `plan.md`: `d19121c390a26b3cb2c1f6c9620b6186376542005fa646844f061098b6add18f`, equal to `plan.sha256` of the repair package and to the file in commit `8c6bf93752ff1f81f996b6b93f315e015e22f47b` (`approval-freeze.md` of that package).
- Copy of the first run made before this run: `/home/coder/.local/state/exp-backups/1673-round1/` (holds `raw/`, `cases.jsonl`, `prs.jsonl`, `raw.sha256` and `reader-cases.sha256` of the first run; made by the coordinator, never written by the worker).

## The first run of round 1

Run by the coordinator, not by the worker. The results below are copied from the coordinator's message `msg_4a55590123cf` (subject "Re: Part 03: Task 7 recorded (5 of 5 came back); Task 8 command line (issue 1673)"; the same text came a second time as `msg_f6fcb271cd1d`). The worker read both on 2026-12-27 at 03:06 UTC. The command ran once; there was no rerun.

### The command

Run in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`:

```
uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25
```

- Start: 2026-12-27T02:43:44Z
- End: 2026-12-27T03:06:18Z
- Exit code: 0
- The coordinator's check before the start, in its words: "with collect.py and plan.md at the frozen sha256 (f363a969..., 8f28df8c..., checked right before the start)".

### The last lines the command printed

Standard output, complete (2 lines), word for word as the coordinator sent it:

```
labels to remove and read again:
none changed
```

Standard error: empty (the coordinator's words: "Standard error: empty (0 bytes).").

### The files round 1 wrote

Read locally by the worker at 03:07 UTC, in `.dev/eval-workspaces/exp-claim-preflight/`:

| File or folder | Exists | Size |
|---|---|---|
| `cases.jsonl` | yes | 380 lines |
| `prs.jsonl` | yes | 592 lines |
| `raw.sha256` | yes | 5199 lines |
| `reader-cases.sha256` | yes | 380 lines |
| `raw/collection.json` | yes | |
| `raw/integration-tips.json` | yes | |
| `raw/reader-cases/` | yes | 380 files |

`raw/reader-cases/` holds one file per line of `cases.jsonl`: the 380 file names (`<issue number>.md`) are exactly the 380 issue numbers of `cases.jsonl` (compared as sets).

### The collector that ran is the frozen one

`raw.sha256` holds one line for `collect.py` (its line 5199):

```
f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb  collect.py
```

That hash equals the "after" sha256 of `collect.py` in `./artifacts/change-list.md`.

### The checksum check of the saved files

Command, run in the experiment folder at 03:07 UTC: `sha256sum -c raw.sha256`. Exit code 0. It printed 5199 lines, every one ending in `: OK`; 0 lines report a mismatch or a missing file. `sha256sum` prints no summary line when nothing is wrong; its last line was `collect.py: OK`.

The sha256 of `raw.sha256` itself: `74a3c9d732502f4ee356d8baf92f50697d144fea4caf4799503b7462d0194875`.

### The plan is the frozen one

| What | sha256 |
|---|---|
| `plan.md` in the working folder, after round 1 | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| The line in `./artifacts/plan.sha256` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| `plan.md` as stored in commit `61270085f03ecd53b2fa25e345103fb23864603f` (the commit named in `./artifacts/approval-freeze.md`; read locally with `git show`) | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |

The three values are equal.

### One thing to know

Round 1 found 380 first claims (the lines of `cases.jsonl`). The failed reads and the six counts will be in `./artifacts/t9-counts.md`, the record of Task 9, which is not written yet.
