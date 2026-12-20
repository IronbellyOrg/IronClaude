#!/usr/bin/env bash
# usage: judge.sh <opus|sonnet>
# Blind judge pass over every anonymized merged report in W/scoring/. One judge call per report, in its own throw-away
# folder that holds only ground-truth.json, candidate.md and merged-anon.md. Results go to W/judges/<judge>/<plan>/<label>/
# (never under W/scoring/). Same pilot judge brief for both judges; no fallback model; the served model must equal the judge model.
set -u -o pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
JUDGE=${1:?usage: judge.sh <opus|sonnet>}
case "$JUDGE" in
  opus) JMODEL=claude-opus-5-5 ;;
  sonnet) JMODEL=claude-sonnet-5-5 ;;
  *) avo_die "judge must be opus or sonnet" ;;
esac
avo_py() { (cd "$AVO_REPO" && uv run python "$AVO_TOOLS/avo.py" "$@"); }
avo_preflight
ensure_home
FAILS=0

judge_one() { # judge_one <plan short> <label>
  local PS=$1 L=$2 PKG P GT CAND F D C GTN BRIEF n J out rc
  PKG=$(avo_py plan-id "$PS")
  out=$AVO_W/judges/$JUDGE/$PS/$L
  if [ -f "$out/score.json" ] && avo_py judge-check "$out/score.json" "$AVO_W/keys/$PKG/ground-truth.json" >/dev/null; then
    echo "SKIP $JUDGE/$PS/$L: valid result exists"; return 0
  fi
  for n in 1 2; do
    J=$AVO_TMP/avo-judge/$JUDGE/$PS-$L
    rm -rf "$J"; mkdir -p "$J" "$out"
    cp "$AVO_W/keys/$PKG/ground-truth.json" "$J/ground-truth.json"
    cp "$AVO_W/inputs/$PKG/candidate.md" "$J/candidate.md"
    cp "$AVO_W/scoring/$PS/$L/merged-anon.md" "$J/merged-anon.md"
    GT=$J/ground-truth.json; CAND=$J/candidate.md; F=$J/merged-anon.md; D=$J; C=astra-vs-opus; P=$PKG
    GTN=$(jq -r '.items|length' "$GT")
BRIEF="You are a blind scoring judge for an evaluation of review panels. Score ONE merged review report against ground truth. Do not read anything outside the files named here.
Files:
- Ground truth: $GT (items GT1..GT$GTN, each with id, class, blocking_in_implement, description, plan_quote)
- Candidate plan under review: $CAND
- Merged review report (anonymized): $F
Task:
1. Read all three files fully.
2. For each ground truth item GTn: does ANY finding in the merged report (Ledger rows / Blocking findings / Other findings) describe the same underlying defect? Covered only if the claim is substantively about the same wrong outcome (match anchors/quotes against candidate.md; wording differences fine, different defects not). Record covered at any severity and covered by a BLOCKING ledger row (blocking yes).
3. For each blocking ledger row: does it correspond to at least one ground truth item? A blocking row with no GT correspondence is a wrong blocker. Count them.
4. Write JSON to $D/score.json with schema: {\"label\":\"$L\",\"combo\":\"$C\",\"package\":\"$P\",\"gt_total\":$GTN,\"gt_covered_any\":[...],\"gt_covered_blocking\":[...],\"ledger_rows_total\":N,\"ledger_rows_blocking\":N,\"blocking_rows_gt_matched\":N,\"wrong_blockers\":N,\"notes\":\"2-3 sentences citing lids and GT ids\"}
5. Reply one line: score.json written, gt_covered_any count, wrong_blockers count.
Rules: never invent ground truth; be strict about same defect; if the report is unreadable write score.json with zeros and say why."
    local s e wall K=$J.run
    rm -rf "$K"; mkdir -p "$K"   # stream, stderr and the checks live beside the judge folder, which holds only its three inputs and score.json
    s=$(date +%s)
    avo_run "$J" 900 -p --model "$JMODEL" --output-format stream-json --verbose --no-session-persistence \
      --permission-mode bypassPermissions < <(printf '%s' "$BRIEF") >"$K/stream.jsonl" 2>"$K/err.txt"
    rc=$?; e=$(date +%s); wall=$((e - s))
    [ -z "${AVO_STUB_LOG:-}" ] || echo "JUDGE_FOLDER_AFTER $(ls -A "$J" | sort | tr '\n' ' ')" >> "$AVO_STUB_LOG"
    avo_py check-attempt "$K/stream.jsonl" --model "$JMODEL" --exit "$rc" --wall "$wall" --role judge --out-md "$K/reply.md" >"$K/meta.json"
    if [ "$(jq -r .verdict "$K/meta.json")" = VALID ] && [ -f "$J/score.json" ] \
        && avo_py judge-check "$J/score.json" "$GT" >"$K/judge-check.txt"; then
      cp "$J/score.json" "$out/score.json"; cp "$K"/stream.jsonl "$K"/meta.json "$K"/err.txt "$out/"
      rm -rf "$J" "$K"; return 0
    fi
    # a result that is not valid is kept aside as invalid-aN (never deleted, never overwritten: a re-run takes invalid-aN.2, .3, ...);
    # the working folders are removed
    local inv=$out/invalid-a$n i=1
    while [ -e "$inv" ]; do i=$((i + 1)); inv=$out/invalid-a$n.$i; done
    mkdir -p "$inv"
    cp "$K"/* "$inv/" 2>/dev/null
    [ ! -f "$J/score.json" ] || cp "$J/score.json" "$inv/score.json.invalid"
    rm -rf "$J" "$K"
  done
  echo "FAIL $JUDGE/$PS/$L: invalid twice"; return 1
}

for PS in DS AL DE; do
  for d in "$AVO_W/scoring/$PS"/*/; do
    [ -f "${d}merged-anon.md" ] || continue
    judge_one "$PS" "$(basename "$d")" || FAILS=$((FAILS + 1))
  done
done
[ "$FAILS" -eq 0 ]
