#!/usr/bin/env bash
# Panel arm trial for debugging: 2 panel runs (t01, t02), S1 spec, anthropic-only, --reviewers 2, same checks as set A.
# Status: status-A-panel-trial.tsv. Start: bash <this file>
exec bash "$(dirname "$0")/run-set.sh" AT
