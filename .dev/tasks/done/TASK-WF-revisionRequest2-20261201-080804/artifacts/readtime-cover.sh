#!/usr/bin/env bash
# ARCHIVED, NOT RERUNNABLE: a one-off check of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
# It reads the draft .dev/issues/761/gap-coverage-761.draft.md, which was never committed, and its package path (PKG below)
# names the old to-do folder of a package that now sits under .dev/tasks/done/. Kept as a record only; do not run it.
# Task 2 read-time cover script. Run from the worktree root: bash <this file>
# Part 1 and Part 2 checks are in readtime-cover.py (see its header); this wrapper adds the section check:
# every section of the draft except `register` (and the `whole` hash) equals its D1 hash.
# Prints one line per finding and ends with `failures=<n>`; exit status 1 when n > 0.
set -u -o pipefail
PKG=.dev/tasks/to-do/TASK-WF-revisionRequest2-20261201-080804
A=$PKG/artifacts
D=.dev/issues/761/gap-coverage-761.draft.md

out=$(uv run python -I "$A/readtime-cover.py" "$A/evidence-moved.md" "$A/read-log.tsv" "$D" "$A/register-d1-rows.txt")
printf '%s\n' "$out" | grep -v '^failures='
py_fail=$(printf '%s\n' "$out" | sed -n 's/^failures=//p')
py_fail=${py_fail:-1}

cur=$(bash "$A/section-hashes.sh" "$D")
d1=$(grep '^D1 ' "$A/draft-hashes.txt" | cut -d' ' -f2-)
sec_fail=0
n=0
for tok in $cur; do
  key=${tok%%=*}
  case "$key" in whole|section:register) continue ;; esac
  n=$((n + 1))
  want=""
  for t in $d1; do
    [ "${t%%=*}" = "$key" ] && want=$t
  done
  if [ "$tok" != "$want" ]; then
    echo "FAIL section $key differs from D1"
    sec_fail=$((sec_fail + 1))
  fi
done
echo "SECTIONS compared with D1 (all but register and whole)=$n differences=$sec_fail"
total=$((py_fail + sec_fail))
echo "failures=$total"
[ "$total" -eq 0 ]
