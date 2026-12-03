#!/usr/bin/env bash
# Second panel trial after the deterministic changes (issue 1007): 2 panel runs (h01, h02), S1 spec, anthropic-only, --reviewers 2.
# Wait ceiling off, Stop-hook guard on, manifest attempt gate in the repo code, rule (g) gone from the skill. Status: status-A-panel-trial-3.tsv.
# Start: bash <this file>
exec bash "$(dirname "$0")/run-set-h.sh" AH 1 h01 h02
