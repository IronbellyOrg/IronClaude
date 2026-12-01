# Plan: export a table as CSV

Goal: the export command works.

## Constraints

- REQ-4242004 is handled in a later change.
- keep the export in one module

## Phase 1: Export

## Task 1: Write the CSV rows

In `src/export/cli.py` add `export_table(table, path)`, the function the `export` command calls.
Covers: REQ-4242001, REQ-4242002

Acceptance criteria:
- the command writes one CSV row per record
- the header row lists the column names in table order

## Task 2: Guard the output path

In `src/export/cli.py` check the target path before writing.
Covers: REQ-4242003

Acceptance criteria:
- the command exits with status 1 and prints the path when the output directory is not writable
- an existing file is never overwritten without the --force flag

## Task 3: Log skipped records

In `src/export/cli.py` skip a record that fails validation and log each skipped record.

Acceptance criteria:
- the export log names each skipped record

