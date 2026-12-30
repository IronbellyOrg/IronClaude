#!/usr/bin/env bash
# Load the running Orca's orchestration guide for the coordinator (Wave 0 of sc-coordinator-protocol).
# The guide goes to standard output only; it is never written to a file here.
# Exit 0: guide printed. Exit 3: the command failed, reached the time limit or is missing. Exit 4: empty or whitespace-only text.
# The wait ends at the limit even if a child of the command still holds its output open; such a child may stay running.
# shortcut: output is held in a shell variable, so trailing newlines are normalised; fine for a text guide, revisit if the guide ever needs byte-exact handling.
set -u -o pipefail

# Only a positive whole number is a limit: GNU timeout reads 0 as "no limit", which would let a hung command block startup.
limit=${LOAD_GUIDE_TIMEOUT:-60}
case "$limit" in
  '' | *[!0-9]* | 0*)
    echo "E-COORD-NO-GUIDE: invalid LOAD_GUIDE_TIMEOUT ($limit)" >&2
    exit 3
    ;;
esac

# This substitution reads from `cat` only, and the second timeout ends `cat` at the limit. So the bound does not depend
# on the first timeout killing the command's children: GNU timeout does, uutils timeout does not.
SECONDS=0
out=$({ timeout -s KILL "$limit" orca skills get orchestration | timeout -s KILL "$limit" cat; } 2>/dev/null)
rc=$?

if [ "$rc" -ne 0 ]; then
  # Judged by elapsed time: the exit number at the limit differs between timeout programs.
  # shortcut: SECONDS counts whole seconds, so a failure in the last second before the limit can read as the limit.
  if [ "$SECONDS" -ge "$limit" ]; then
    echo "E-COORD-NO-GUIDE: time limit reached" >&2
  else
    echo "E-COORD-NO-GUIDE: command failed (exit $rc)" >&2
  fi
  exit 3
fi

case "$out" in
  *[![:space:]]*)
    printf '%s\n' "$out"
    ;;
  *)
    echo "E-COORD-NO-GUIDE: empty guide text" >&2
    exit 4
    ;;
esac
