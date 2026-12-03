#!/usr/bin/env bash
# Set A, panel arm only: 10 panel runs, S1 spec, anthropic-only, --reviewers 2. Status: status-A-panel.tsv. Start only after the panel engine is debugged.
exec bash "$(dirname "$0")/run-set.sh" AP
