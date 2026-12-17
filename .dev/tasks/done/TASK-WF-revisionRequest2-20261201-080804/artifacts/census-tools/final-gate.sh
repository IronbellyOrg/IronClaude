#!/usr/bin/env bash
# ARCHIVED, NOT RERUNNABLE: a one-off tool of the revision package TASK-WF-revisionRequest2-20261201-080804 (issue 1081).
# It reads the draft .dev/issues/761/gap-coverage-761.draft.md (DRAFT below), which was never committed. Kept as a record only;
# do not run it.
# Final gate of a task (read-only on the draft; writes only to the scratch folder it is given).
# Usage: bash final-gate.sh <start copy> <scratch folder> <previous hash label, e.g. D4> <allowed sections, comma separated>
# Prints: (a) register rows that differ from the start copy and their pipe counts (header count 10),
#         (a2) table rows whose cell count differs from their own header, compared with the start copy,
#         (e) sections that differ from the previous hash line and are not in the allowed list,
#         the census field gate. Run it again after every later edit.
set -u
START=$1; SCR=$2; PREV=$3; ALLOWED=$4
HERE=$(cd "$(dirname "$0")" && pwd)
PKG=$(cd "$HERE/../.." && pwd)
ROOT=$(git -C "$PKG" rev-parse --show-toplevel)
DRAFT=$ROOT/.dev/issues/761/gap-coverage-761.draft.md
case "$SCR" in /tmp/*) ;; *) echo "scratch must be under /tmp"; exit 2;; esac
f='/^<!-- section:register -->$/{f=1;next} /^<!-- \/section:register -->$/{f=0} f && /^\|/{l=$0; gsub(/\\\|/,"",l); n=gsub(/\|/,"",l); print n "\t" $0}'
awk "$f" "$START" | sort > "$SCR/rs.txt"; awk "$f" "$DRAFT" | sort > "$SCR/re.txt"
echo "(a) register rows that differ from the start copy, by pipe count (expect only 10):"
comm -13 "$SCR/rs.txt" "$SCR/re.txt" | cut -f1 | sort | uniq -c
chk='function cnt(s){gsub(/\\\|/,"",s); return gsub(/\|/,"",s)} /^\|/{ if(!intab){intab=1; h=cnt($0)} n=cnt($0); if(n!=h) print "got " n, "header " h, substr($0,1,40); next} {intab=0}'
awk "$chk" "$START" | sort > "$SCR/t_start"; awk "$chk" "$DRAFT" | sort > "$SCR/t_now"
echo "(a2) table rows off their own header, new compared with the start copy (expect nothing after <):"
diff "$SCR/t_start" "$SCR/t_now" | grep '^>' || echo "none new"
echo "(e) sections that differ from the $PREV line and are not allowed:"
bash "$PKG/artifacts/section-hashes.sh" "$DRAFT" | tr ' ' '\n' > "$SCR/h_now.txt"
grep "^$PREV " "$PKG/artifacts/draft-hashes.txt" | tr ' ' '\n' | sed 1d > "$SCR/h_prev.txt"
diff "$SCR/h_now.txt" "$SCR/h_prev.txt" | grep '^<' | cut -d= -f1 | sed 's/^< //; s/^section://' | while read -r s; do
  case ",$ALLOWED,whole," in *",$s,"*) ;; *) echo "NOT ALLOWED: $s";; esac
done
echo "(census) added fragments:"
uv run python -I "$HERE/census.py" "$START" "$DRAFT" "$SCR/census.tsv" "$ALLOWED"
uv run python -I "$HERE/gate.py" "$SCR/census.tsv"
