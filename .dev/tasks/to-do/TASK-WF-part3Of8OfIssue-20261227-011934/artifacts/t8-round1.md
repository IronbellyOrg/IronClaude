# Task 8: round 1 of the collection

Run by the coordinator, not by the worker. The results below are copied from the coordinator's message `msg_4a55590123cf` (subject "Re: Part 03: Task 7 recorded (5 of 5 came back); Task 8 command line (issue 1673)"; the same text came a second time as `msg_f6fcb271cd1d`). The worker read both on 2026-12-27 at 03:06 UTC. The command ran once; there was no rerun.

## The command

Run in `/home/coder/workspaces/worktrees/IronClaude/issue-1673`:

```
uv run python .dev/eval-workspaces/exp-claim-preflight/collect.py round1 --collection-date 2026-12-25
```

- Start: 2026-12-27T02:43:44Z
- End: 2026-12-27T03:06:18Z
- Exit code: 0
- The coordinator's check before the start, in its words: "with collect.py and plan.md at the frozen sha256 (f363a969..., 8f28df8c..., checked right before the start)".

## The last lines the command printed

Standard output, complete (2 lines), word for word as the coordinator sent it:

```
labels to remove and read again:
none changed
```

Standard error: empty (the coordinator's words: "Standard error: empty (0 bytes).").

## The files round 1 wrote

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

## The collector that ran is the frozen one

`raw.sha256` holds one line for `collect.py` (its line 5199):

```
f363a9693dc03870aa3b826a5ab517ac437051b4dd87e012b65d6e234fecedfb  collect.py
```

That hash equals the "after" sha256 of `collect.py` in `./artifacts/change-list.md`.

## The checksum check of the saved files

Command, run in the experiment folder at 03:07 UTC: `sha256sum -c raw.sha256`. Exit code 0. It printed 5199 lines, every one ending in `: OK`; 0 lines report a mismatch or a missing file. `sha256sum` prints no summary line when nothing is wrong; its last line was `collect.py: OK`.

The sha256 of `raw.sha256` itself: `74a3c9d732502f4ee356d8baf92f50697d144fea4caf4799503b7462d0194875`.

## The plan is the frozen one

| What | sha256 |
|---|---|
| `plan.md` in the working folder, after round 1 | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| The line in `./artifacts/plan.sha256` | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |
| `plan.md` as stored in commit `61270085f03ecd53b2fa25e345103fb23864603f` (the commit named in `./artifacts/approval-freeze.md`; read locally with `git show`) | `8f28df8c911f39fa7d15f4652b8d4b4ccb7c40393bd23bb83322e64cc92573e1` |

The three values are equal.

## One thing to know

Round 1 found 380 first claims (the lines of `cases.jsonl`). The failed reads and the six counts will be in `./artifacts/t9-counts.md`, the record of Task 9, which is not written yet.
