#!/usr/bin/env bash
# Set A panel arm, part 1: runs p01 to p05. Status: status-A-panel-1.tsv. Start after trial 3 (run-A-panel-trial-3.sh) has reported.
exec bash "$(dirname "$0")/run-set-h.sh" AP 1 p01 p02 p03 p04 p05
