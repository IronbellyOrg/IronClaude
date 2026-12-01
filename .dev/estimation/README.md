# Claim-estimate evidence (issue 721, phase P0)

This folder holds the evidence work for the claim effort estimate. It is project data and tools, not product code. Nothing here is read when a claim runs.

## What lives where

- `policy.json`: the measurement rules fixed before any figure is computed. Values that belong to Clay are stored as objects with `"owner_value": true` and an `illustration` (or `null` and a reason). They are shown as illustrations, never chosen.
- `policy-hash.txt`: one line per version of `policy.json`, `<sha256> <reason>`. A build refuses to run when the file does not match the last line.
- `tools/`: stdlib-only Python scripts and their tests. Run the tests with `uv run pytest .dev/estimation/tools -q`.
- `dataset/<snapshot id>/`: committed data for public repositories (raw pages, `dataset.jsonl`, `rejects.jsonl`, `manifest.json`, table files).
- `evidence/`: the written findings and the proposal for Clay.
- `subsystems.json`, `preregistration.draft.json`: drafts that Clay reviews.

## Local only (never committed)

Everything under `local/` is excluded by `.gitignore`. It holds per-record data of any repository that is not public, raw JSON of such repositories, and the session-transcript interval and coverage files (transcripts are private to this host). Per-record active hours and table figures of public repositories are committed under `dataset/<snapshot id>/`. Committed files for a non-public repository hold counts and distributions only.

## Rules in short

- Effort is active working time. Wall-clock time appears only as a labelled upper bound.
- Overhead (waiting for a human reply, interruptions, downtime) is measured separately and never folded into active time.
- GitHub access is read-only and every call names its repository.
- No message text is ever read from a transcript.
