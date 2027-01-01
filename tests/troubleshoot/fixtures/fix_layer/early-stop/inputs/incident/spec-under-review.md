# Reconstructed spec handed to the scripted review run

## Goal

Add a `--since <date>` option to the report export command, so that only entries created on or after that date are written.

## Requirements

- The date is given as YYYY-MM-DD; any other form is refused with a clear message.
- Without the option the export writes every entry, as it does today.
- The export header states the date that was applied.
- A date in the future gives an empty export and exit status 0.
