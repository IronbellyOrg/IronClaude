# Codegraph grounding note

## Run state

- index_state: unavailable (codegraph MCP server disconnected; token graph:unlisted)
- access mode: Grep, Glob and Read only

## Resolved symbols

Resolved by Grep and Read in this run: NEXT_INSPECTION and _NEXT_DEFAULT (src/superclaude/cli/sweep/report.py), to_json and _row_detail, SweepRead and SweepRowFacts (src/superclaude/cli/observe/sweepfile.py), Session, apply_key, build_view, _inspector (src/superclaude/cli/observe/view.py), the Orca dispatchId readers (sweep probes and classify, observe parse).

## Dependents

Readers of the sweep JSON: stage 1 file sweep-json-readers.md. Snapshot readers: to be listed by Task 5.

## Pre-check

Not run as a separate step; the cited files and symbols were read while writing the source.
