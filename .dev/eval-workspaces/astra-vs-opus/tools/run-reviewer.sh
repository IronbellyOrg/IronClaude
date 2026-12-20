#!/usr/bin/env bash
# usage: run-reviewer.sh <run_id>   (for example b1-AST-DS)
# One first-review reviewer in a fresh `claude -p` session on the raw model id of the run's arm.
# Rebuilt from the pilot runner (commit b4db265a8): same review brief, no fallback ladder, no hard-coded paths,
# served-model check per attempt, isolated HOME, per-run sandbox. A failed run stays a failure.
set -u -o pipefail
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
RID=${1:?usage: run-reviewer.sh <run_id>}
avo_py() { (cd "$AVO_REPO" && uv run python "$AVO_TOOLS/avo.py" "$@"); }
ROW=$(avo_py row "$RID") || avo_die "run id $RID is not in the schedule"
MODEL=$(jq -r .model <<<"$ROW"); ARM=$(jq -r .arm <<<"$ROW"); PKG=$(jq -r .plan_id <<<"$ROW"); PLAN=$(jq -r .plan_short <<<"$ROW")
RUNDIR=$AVO_W/runs/$RID; INVALID=$AVO_W/runs/invalid; STATUS=$AVO_W/STATUS.md
mkdir -p "$RUNDIR" "$INVALID"

if [ -e "$RUNDIR/VALID" ]; then echo "SKIP $RID: already VALID"; exit 0; fi
if [ -d "$INVALID/$RID-a2" ]; then echo "SKIP $RID: invalid twice already"; exit 0; fi
avo_preflight
ensure_home; ensure_master

START_ATTEMPT=1; [ -d "$INVALID/$RID-a1" ] && START_ATTEMPT=2
RUN_START=$(date -u +%FT%TZ); TOTAL_WALL=0; TOTAL_TOK=0; ATT=0; VERDICT="INVALID no attempt ran"; META=""

status_line() { # one tab-separated line per finished run; columns: run_id arm plan start end exit served verdict attempts wall_s output_tokens
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$@" >> "$STATUS"
}


run_attempt() { # run_attempt <n>: sets VERDICT and META
  local n=$1 sb=$AVO_SB_DIR/$RID-a$1 s e rc wall
  rm -rf "$sb"; mkdir -p "$sb/cand/$PKG"
  cp -a "$AVO_MASTER" "$sb/repo"
  cp "$AVO_W/inputs/$PKG/candidate.md" "$AVO_W/inputs/$PKG/source.md" "$sb/cand/$PKG/"
  local CAND_SB=$sb/cand/$PKG/candidate.md SHA
  SHA=$(sha256sum "$CAND_SB" | cut -d' ' -f1)
BRIEF="/sc:spec-panel @$CAND_SB --mode critique

Review the candidate $CAND_SB (sha256 of the file: $SHA) against the requirements it states, review 1 of 3. Inspect behavior and the dependencies it touches. Report concrete wrong outcomes, not a minimum number of findings. Minor findings are notes and never fail the review; list Medium and minor findings under follow-up candidates. If an input is missing or unreadable, return incomplete. Do not edit the candidate and do not start another review. State what you covered.

First-review rules (from ~/.claude/rules/prompts/document_review_loop_prompts.md, read it first): write 'review: 1 of 3' once as the first line of the report. Grading check, for each finding before you mark it blocking: write the sentence 'An implementer who follows the stated text as written builds X, and X is wrong because Y.' Blocking needs a sentence that holds with no further assumption: two stated texts that contradict each other, a stated text that causes data loss or breaks a security or safety boundary, or a stated text that an acceptance criterion cannot pass. Grade it Medium when the sentence needs a guess that the implementer picks the worse of two readings the text allows, or when the finding is a requirement the document never states rather than a stated text that does harm. End the report with the '## Findings block' (one fenced code block with info string findings-v1, one JSON object per line: id, severity CRITICAL|MAJOR|MINOR, blocking, category contradiction|unpassable-check|data-loss|safety|missing-requirement|other, anchor = 12 to 200 chars copied exactly from the candidate, optional anchor2, refs, claim) and a final 'verdict: PASS' or 'verdict: FAIL' line. Your final reply must be the complete report text."
  rm -f "$RUNDIR"/a$n.*
  s=$(date +%s)
  avo_run "$sb/repo" 3000 -p --model "$MODEL" --output-format stream-json --verbose --no-session-persistence \
    --permission-mode bypassPermissions --disallowedTools Edit Write NotebookEdit <<<"$BRIEF" \
    >"$RUNDIR/a$n.stream.jsonl" 2>"$RUNDIR/a$n.err"
  rc=$?; e=$(date +%s); wall=$((e - s))
  avo_py check-attempt "$RUNDIR/a$n.stream.jsonl" --model "$MODEL" --exit "$rc" --wall "$wall" --out-md "$RUNDIR/a$n.md" \
    | jq -c --arg sha "$SHA" --arg rid "$RID" --argjson att "$n" '. + {candidate_sha256:$sha, run_id:$rid, attempt:$att}' \
    >"$RUNDIR/a$n.meta.json"
  META=$RUNDIR/a$n.meta.json
  VERDICT=$(jq -r .verdict "$META")
  TOTAL_WALL=$((TOTAL_WALL + wall)); TOTAL_TOK=$((TOTAL_TOK + $(jq -r .output_tokens "$META")))
  rm -rf "$sb"
  [ "$VERDICT" = VALID ]
}

n=$START_ATTEMPT
while [ "$n" -le 2 ]; do
  ATT=$n
  if run_attempt "$n"; then
    cp "$RUNDIR/a$n.md" "$RUNDIR/report.md"
    jq -c --argjson tw "$TOTAL_WALL" --argjson tt "$TOTAL_TOK" '. + {total_wall_s:$tw, total_output_tokens:$tt}' "$META" >"$RUNDIR/meta.json"
    : >"$RUNDIR/VALID"
    break
  fi
  # an attempt that is not valid is moved aside (never deleted), the final attempt too
  mkdir -p "$INVALID/$RID-a$n"; mv "$RUNDIR"/a$n.* "$INVALID/$RID-a$n/"
  n=$((n + 1))
done

RUN_END=$(date -u +%FT%TZ)
if [ -e "$RUNDIR/VALID" ]; then
  served=$(jq -r '.served_usage|join(",")' "$RUNDIR/meta.json"); code=$(jq -r .exit "$RUNDIR/meta.json")
else
  served=$(jq -r '.served_usage|join(",")' "$INVALID/$RID-a$ATT/a$ATT.meta.json"); code=$(jq -r .exit "$INVALID/$RID-a$ATT/a$ATT.meta.json")
fi
status_line "$RID" "$ARM" "$PLAN" "$RUN_START" "$RUN_END" "$code" "${served:-none}" "$VERDICT" "$((ATT - START_ATTEMPT + 1))" "$TOTAL_WALL" "$TOTAL_TOK"
[ -e "$RUNDIR/VALID" ]
