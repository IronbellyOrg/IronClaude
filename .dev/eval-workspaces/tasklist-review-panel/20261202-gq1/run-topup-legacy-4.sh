#!/usr/bin/env bash
# Set A legacy arm top-up, part 4: runs l13 and l14. Status: status-A-legacy-4.tsv.
# Top-up (owner ruling 2026-12-02): same rules as the main set, departures 7 to 9 in force, same check for both arms. Start: bash <this file>
exec bash "$(dirname "$0")/run-set-h.sh" AL 4 l13 l14
