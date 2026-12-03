#!/usr/bin/env bash
# Load the running Orca's orchestration guide for the coordinator (Wave 0 of sc-coordinator-protocol).
# The guide goes to standard output only; it is never written to a file here.
# Exit 0: guide printed. Exit 3: the command failed, timed out or is missing. Exit 4: empty or whitespace-only text.
# shortcut: output is held in a shell variable, so trailing newlines are normalised; fine for a text guide, revisit if the guide ever needs byte-exact handling.
set -u -o pipefail

out=$(timeout "${LOAD_GUIDE_TIMEOUT:-60}" orca skills get orchestration 2>/dev/null)
rc=$?

if [ "$rc" -ne 0 ]; then
  echo "E-COORD-NO-GUIDE: command failed (exit $rc)" >&2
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
