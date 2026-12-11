#!/usr/bin/env bash
# ARCHIVED, NOT RERUNNABLE: a one-off check of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (A below)
# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
# Task 2 credit linter. Run from the worktree root: bash <this file> [--list]
# Checks every pull-request credit of ./artifacts/evidence-moved.md and of the register rows of the draft that differ from
# the D1 rows (S-255 and later, and the extended rows) against ./artifacts/blame-credit.tsv (git blame --porcelain at pin 2).
# The core is credit-lint.py (its header lists the rules L1 to L6); this wrapper only fixes the paths, prints a
# summary and ends with `failures=<n>`; exit status 1 when n > 0.
# Rebuild the table first with: uv run python -I ./artifacts/blame-credit.py <moved-cited-paths.md> blame-credit.tsv blame-commits.tsv
set -u -o pipefail
A=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804/artifacts
D=.dev/issues/761/gap-coverage-761.draft.md
[ -f "$A/blame-credit.tsv" ] || { echo "missing $A/blame-credit.tsv"; echo "failures=1"; exit 1; }
# rows of the table: one per line of the 25 paths at pin 2
echo "blame table rows: $(wc -l < "$A/blame-credit.tsv"); lines by owner: $(cut -f4 "$A/blame-credit.tsv" | sort | uniq -c | sort -rn | awk '{printf "%s=%s ", $2, $1}')"
uv run python -I "$A/credit-lint.py" "$A/evidence-moved.md" "$D" "$A/register-d1-rows.txt" "$A/blame-credit.tsv" "$@"
