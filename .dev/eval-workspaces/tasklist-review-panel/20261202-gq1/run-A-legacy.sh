#!/usr/bin/env bash
# Set A, legacy arm only: 10 legacy runs, S1 spec, anthropic-only, --reviewers 2 (reviewers sonnet and haiku). Status: status-A-legacy.tsv. Start: bash <this file>
exec bash "$(dirname "$0")/run-set.sh" AL
