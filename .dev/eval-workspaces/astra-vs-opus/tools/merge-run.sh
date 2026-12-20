#!/usr/bin/env bash
# usage: merge-run.sh <run_id>
# Merge the VALID report of one run with `superclaude review merge`, exactly as the pilot did (one reviewer R1, round 1).
# The merge refuses a report that has even one bad finding line (no reviewer with a valid block), so a refused merge is
# retried once on a sanitized copy (only the lines the parser accepts); drops.json always counts from the ORIGINAL report.
set -u -o pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
RID=${1:?usage: merge-run.sh <run_id>}
avo_py() { (cd "$AVO_REPO" && uv run python "$AVO_TOOLS/avo.py" "$@"); }
ROW=$(avo_py row "$RID") || avo_die "run id $RID is not in the schedule"
MODEL=$(jq -r .model <<<"$ROW"); PKG=$(jq -r .plan_id <<<"$ROW")
RUN=$AVO_W/runs/$RID; M=$AVO_W/merge/$RID
CAND=$AVO_W/inputs/$PKG/candidate.md

if [ ! -e "$RUN/VALID" ]; then echo "SKIP $RID: no VALID marker"; exit 0; fi
if [ -f "$M/merged-1.md" ]; then echo "SKIP $RID: already merged"; exit 0; fi

# the candidate the reviewer saw must be the candidate the merge anchors against (hash recorded in the run's meta)
want=$(jq -r .candidate_sha256 "$RUN/meta.json"); have=$(sha256sum "$CAND" | cut -d' ' -f1)
[ "$want" = "$have" ] || avo_die "candidate sha256 differs from the one the reviewer saw ($want vs $have)"

mkdir -p "$M"; rm -f "$M/UNMERGED"
jq --arg m "$MODEL" --arg rid "$RID" \
  '.reviewers = [{reviewer_id:"R1", model:$m, model_name:$m, alias:$m, tier:"raw", slot_id:"r1", strategy:"fixed", stand_in:false, fallback_depth:0, fallbacks:[], launch:null, seed:null}] | .run_id = $rid' \
  "$AVO_W/keys/resolution-template.json" > "$M/resolution.json"

do_merge() { # do_merge <report path> <stdout file>
  rm -f "$M/ledger.json" "$M/merged-1.md"
  superclaude review merge --ledger "$M/ledger.json" --doc "$CAND" --round 1 --report "R1=$1" \
    --resolution "$M/resolution.json" --out "$M/merged-1.md" >"$2" 2>&1
}

MERGE_INPUT=original
if do_merge "$RUN/report.md" "$M/merge-stdout.txt"; then
  :
else
  cp "$M/merge-stdout.txt" "$M/merge-stdout-original.txt"
  avo_py sanitize "$RUN/report.md" --out "$M/report-merge.md"
  MERGE_INPUT=sanitized
  if ! do_merge "$M/report-merge.md" "$M/merge-stdout.txt"; then
    { echo "merge of the original report and of the sanitized copy both failed"; echo "--- original:"; cat "$M/merge-stdout-original.txt"
      echo "--- sanitized:"; cat "$M/merge-stdout.txt"; } > "$M/UNMERGED"
    rm -f "$M/ledger.json" "$M/merged-1.md"
  fi
fi

avo_py drops "$RUN/report.md" --out "$M/drops.json" --merge-input "$MERGE_INPUT" --ledger "$M/ledger.json" >/dev/null
if [ -e "$M/UNMERGED" ]; then echo "UNMERGED $RID (see $M/UNMERGED)"; exit 1; fi
echo "MERGED $RID merge_input=$MERGE_INPUT"
