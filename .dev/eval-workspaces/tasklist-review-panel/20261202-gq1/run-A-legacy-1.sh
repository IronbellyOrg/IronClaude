#!/usr/bin/env bash
# Set A legacy arm, part 1: runs l07 and l08. Already settled before this script: l01, l02, l04, l05, l06 VALID; l03 invalid twice.
# Status: status-A-legacy-1.tsv. Start: bash <this file>
exec bash "$(dirname "$0")/run-set-h.sh" AL 1 l07 l08
