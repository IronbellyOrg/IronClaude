#!/usr/bin/env bash
# Set A panel arm top-up, part 3: runs p11 and p12. Status: status-A-panel-3.tsv.
# Top-up (owner ruling 2026-12-02): same rules as the main set, departures 7 to 9 in force, same check for both arms. Start: bash <this file>
exec bash "$(dirname "$0")/run-set-h.sh" AP 3 p11 p12
