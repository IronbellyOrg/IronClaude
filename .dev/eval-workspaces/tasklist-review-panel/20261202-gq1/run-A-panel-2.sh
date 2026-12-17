#!/usr/bin/env bash
# Set A panel arm, part 2: runs p06 to p10. Status: status-A-panel-2.tsv. Start after trial 3 (run-A-panel-trial-3.sh) has reported.
exec bash "$(dirname "$0")/run-set-h.sh" AP 2 p06 p07 p08 p09 p10
