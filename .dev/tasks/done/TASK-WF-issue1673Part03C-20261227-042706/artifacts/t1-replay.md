# Task 1: replay of the saved timelines (local files only)

Command: `uv run python ./artifacts/replay.py` (run from the repository root with its full path, `PYTHONDONTWRITEBYTECODE=1`).

## Before the change

```
issue: folders 380, events 10061, refused 57
  refused blocked_by_added, missing field 'blocker': 45
  refused blocked_by_removed, missing field 'blocker': 12
blocker: folders 0, events 0, refused 0
pr: folders 592, events 22220, refused 0
```

## After the change

```
issue: folders 380, events 10061, refused 0
blocker: folders 0, events 0, refused 0
pr: folders 592, events 22220, refused 0
```
