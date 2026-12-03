#!/usr/bin/env bash
# Part runner (issue 1007): one script of a set runs a fixed list of run ids, at most 2 at once. Use the run-A-*.sh wrappers.
#   usage: run-set-h.sh <SET AL|AP|AH> <PART 1|2> <run ids...>
# Departure 6 (owner, 2026-12-02, "1007 yes"): every run gets CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 and a Stop-hook guard
# (stop-guard.sh, registered in the sandbox .claude/settings.json; GQ1_OUT = the run's out folder); the guard count and log go
# next to the out folder (stop-guard.count, stop-guard.log) and the number of blocks is printed in each status line.
# Set AH = the second panel trial (runs h01 and h02). Sets AL and AP are the two arms of set A.
# Own sandbox folder (/tmp/gq1-sb-<SET>-<PART>), own home (set-<SET>/home-<PART>), own status file; run folders are set-<SET>/runs/<id>,
# shared with the other part but never the same id. A run that already has a VALID marker is skipped; a run with an invalid first
# attempt in runs/invalid/<id>-a1 starts at attempt 2 (the re-run once rule counts the earlier attempt); a run invalid twice is skipped.
# Same real binary, pinned variables, sandbox, validity check (gq2.py check-run) and no tier-file override as run-set.sh.
# Session persistence is ON (the transcript is kept under the part's home, debug-log H7); the earlier l01 and l02 had it off.
set -u -o pipefail
SET=${1:?set AL, AP or AH}
PART=${2:?part number}
case "$PART" in ''|*[!0-9]*) echo "part must be a number" >&2; exit 2 ;; esac  # PART builds the paths that are deleted below
shift 2
RUNS=("$@")
[ "${#RUNS[@]}" -gt 0 ] || { echo "no run ids" >&2; exit 2; }
case "$SET" in AL) STBASE=A-legacy ;; AP) STBASE=A-panel ;; AH) STBASE=A-panel-trial-3 ;; *) echo "set must be AL, AP or AH" >&2; exit 2 ;; esac
if [ "$SET" = AH ]; then STNAME=$STBASE; else STNAME=$STBASE-$PART; fi
GUARD=/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard.sh

REPO=/home/coder/workspaces/worktrees/IronClaude/issue-1007
G=$REPO/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1
D=$G/set-$SET
RES=$REPO/.dev/research/review-panel-unify/rp-10-gq1-results
BIN=/opt/nvm/versions/node/v24.22.2/bin/claude
ST=$G/status-$STNAME.tsv
HOMEDIR=$D/home-$PART
MASTER=/tmp/gq1-sb-$SET-$PART/master
SESSION_MODEL=claude-sonnet-5-5
RUN_TIMEOUT=7200
SPEC=.dev/research/346-review-loop-experiments/p17/spec-original.md
ENVNAME=anthropic-only
NREV=2
PY() { (cd "$REPO" && uv run --frozen python -I "$G/gq2.py" "$@"); }
now() { date -u +%FT%TZ; }
note() { printf '# %s %s\n' "$(now)" "$*" >>"$ST"; }
finish() { note "$1"; printf 'RUNS DONE\n' >>"$ST"; exit "${2:-0}"; }
st() { local IFS=$'\t'; printf '%s\n' "$*" >>"$ST"; }

mkdir -p "$D/runs/invalid" "$RES/set-$SET" "/tmp/gq1-sb-$SET-$PART"
[ -s "$ST" ] && mv "$ST" "$ST.prev-$(date +%s)"
: >"$ST"
printf '# run\tarm\tset\tstarted\tended\texit\tserved_ids\tverdict\n' >>"$ST"

cl() { # cl <cwd> <extra env...> -- <claude args...>   (prompt on stdin)
  local cwd=$1; shift
  local envs=()
  while [ "$1" != "--" ]; do envs+=("$1"); shift; done
  shift
  (cd "$cwd" && env -u SUPERCLAUDE_REVIEW_TIERS \
    ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY" \
    ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5 \
    ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-5 \
    ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5 \
    CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 \
    SUPERCLAUDE_REVIEW_ENV="$ENVNAME" SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 PYTHONDONTWRITEBYTECODE=1 \
    HOME="$HOMEDIR" "${envs[@]}" timeout "${CL_TIMEOUT:-1200}" "$BIN" "$@")
}

# ---------- preflight ----------
[ -n "${LITELLM_API_KEY:-}" ] || finish "PREFLIGHT FAIL: LITELLM_API_KEY is not set" 1
[ -n "${ANTHROPIC_BASE_URL:-}" ] || finish "PREFLIGHT FAIL: ANTHROPIC_BASE_URL is not set" 1
[ -x "$BIN" ] || finish "PREFLIGHT FAIL: $BIN missing" 1
[ -z "${SUPERCLAUDE_REVIEW_TIERS:-}" ] || finish "PREFLIGHT FAIL: SUPERCLAUDE_REVIEW_TIERS is set (no tier-file override allowed)" 1
[ ! -e "$REPO/.superclaude/review-tiers.json" ] || finish "PREFLIGHT FAIL: .superclaude/review-tiers.json exists" 1
grep -q 't2-engine legacy | shadow | panel' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill has no panel engine" 1
if [ "$SET" != AL ]; then
  # the panel text of this branch: no headless-only workaround (g), the attempt pointer (h) present
  ! grep -q '(g) Run to the end' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill still has rule (g); run make sync-dev" 1
  grep -q 'advancing `collected` is refused until every resolved reviewer' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill lacks the corrected rule (h); run make sync-dev" 1
fi
[ -x "$GUARD" ] || finish "PREFLIGHT FAIL: $GUARD is missing or not executable" 1
TIER=$REPO/src/superclaude/cli/review/data/review-tiers.default.json
{
  echo "set=$SET part=$PART env=$ENVNAME reviewers=$NREV runs=${RUNS[*]}"
  echo "tier_file_version=$(jq -r .version "$TIER") sha256=$(sha256sum "$TIER" | cut -d' ' -f1)"
  echo "repo_head=$(git -C "$REPO" rev-parse HEAD)"
  echo "session_model=$SESSION_MODEL"
} >"$D/pins-$PART.txt"
(cd "$REPO" && superclaude review panel resolve --template @wonsol --env "$ENVNAME" --strict-distinct --run-id gq1-preflight) >"$D/pins-wonsol-resolve-$PART.txt" 2>&1 \
  || finish "PREFLIGHT FAIL: panel resolve failed, see $D/pins-wonsol-resolve-$PART.txt" 1
note "PREFLIGHT ok: @wonsol in $ENVNAME resolves $(jq -c '[.reviewers[].model]' "$D/pins-wonsol-resolve-$PART.txt")"

rm -rf "$HOMEDIR"; mkdir -p "$HOMEDIR/.claude"
cp -a "$REPO/.claude/skills" "$REPO/.claude/agents" "$REPO/.claude/commands" "$HOMEDIR/.claude/"
SMOKE=$(mktemp -d /tmp/gq1-smoke.XXXXXXXX)
for pair in "haiku:claude-haiku-5-5" "sonnet:claude-sonnet-5-5" "opus:claude-opus-5-5"; do
  a=${pair%%:*}; want=${pair##*:}
  echo "Reply with the single word OK." | cl "$SMOKE" -- -p --model "$a" --output-format json --no-session-persistence >"$SMOKE/$a.json" 2>"$SMOKE/$a.err"
  got=$(PY served "$SMOKE/$a.json")
  [ "$got" = "$want" ] || finish "PREFLIGHT FAIL: alias $a served [$got], wanted [$want]" 1
done
rm -rf "$SMOKE"
note "PREFLIGHT smoke ok: aliases serve the pinned ids"

# the schedule file is written once (both parts need it; never rewritten while the other part may read it)
[ -f "$RES/set-$SET/schedule.tsv" ] || PY schedule "$SET" >/dev/null || finish "STOP: schedule failed" 1
for r in "${RUNS[@]}"; do
  grep -q "^$r	" "$RES/set-$SET/schedule.tsv" || finish "STOP: run id $r is not in $RES/set-$SET/schedule.tsv" 1
done
note "SCHEDULE: $RES/set-$SET/schedule.tsv; this part runs ${RUNS[*]}"

# ---------- sandbox master: HEAD of this checkout, all of .dev removed ----------
rm -rf "$MASTER"; mkdir -p "$MASTER"
git -C "$REPO" archive HEAD | tar -x -C "$MASTER" || finish "STOP: git archive failed" 1
rm -rf "$MASTER/.dev" "$MASTER/.claude/skills" "$MASTER/.claude/agents" "$MASTER/.claude/commands"
find "$MASTER" -name 'ground-truth*' -exec rm -rf {} + 2>/dev/null
mkdir -p "$MASTER/.claude"
printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"%s"}]}]}}\n' "$GUARD" >"$MASTER/.claude/settings.json"
git -C "$MASTER" init -q && git -C "$MASTER" add -A -f \
  && git -C "$MASTER" -c user.name=gq1 -c user.email=gq1@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m snap \
  || finish "STOP: sandbox snapshot failed" 1
PYI=$(head -1 "$(command -v superclaude)" | sed 's/^#!//')
SEEN=$(PYTHONPATH="$MASTER/src" $PYI -c 'import superclaude;print(superclaude.__file__)' 2>&1)
case "$SEEN" in "$MASTER"/*) ;; *) finish "STOP: the superclaude CLI does not load from the sandbox src (saw: $SEEN)" 1 ;; esac
note "SANDBOX master built at $MASTER (HEAD $(git -C "$REPO" rev-parse --short HEAD))"

JF=$(mktemp /tmp/gq1-jobs.XXXXXXXX)
pool_wait() { while :; do jobs -rp >"$JF"; [ "$(wc -l <"$JF")" -lt 2 ] && break; wait -n; done; }

run_attempt() { # run arm attempt -> sets VERDICT
  local run=$1 arm=$2 att=$3
  local R=$D/runs/$run SB=/tmp/gq1-sb-$SET-$PART/$run-a$att eng started ended code served blocks
  [ "$arm" = L ] && eng=legacy || eng=panel
  rm -rf "$R" "$SB"; mkdir -p "$R/out"
  cp -a "$MASTER" "$SB"
  mkdir -p "$SB/inputs"; cp "$REPO/$SPEC" "$SB/inputs/spec.md"
  git -C "$SB" add -A -f && git -C "$SB" -c user.name=gq1 -c user.email=gq1@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m inputs
  started=$(now)
  printf '/sc:reflect --mode pre --spec inputs/spec.md --depth deep --reviewers %s --t2-engine %s --output %s\n' "$NREV" "$eng" "$R/out" >"$R/prompt.txt"
  CL_TIMEOUT=$RUN_TIMEOUT cl "$SB" PYTHONPATH="$SB/src" GQ1_OUT="$R/out" GQ1_STOP_FORM=json -- -p --model "$SESSION_MODEL" --output-format json --permission-mode bypassPermissions \
    <"$R/prompt.txt" >"$R/session.json" 2>"$R/session.err"
  code=$?
  ended=$(now)
  served=$(PY served "$R/session.json")
  VERDICT=$(PY check-run "$R" "$arm" "$SET")
  git -C "$SB" status --porcelain --untracked-files=no >"$R/sandbox-status.txt" 2>&1
  git -C "$SB" diff >"$R/sandbox-diff.txt" 2>&1
  if [ "$VERDICT" = VALID ] && [ -n "$(PY tracked-bad "$R/sandbox-status.txt")" ]; then VERDICT="INVALID a tracked file of the sandbox changed: $(PY tracked-bad "$R/sandbox-status.txt" | head -c 160 | tr '\n' ' ')"; fi
  # frozen rule section 4: a killed or timed-out process is invalid. Added 2026-12-03 after a review finding; all 34 VALID rows
  # of the status files of the runs already made have exit 0, so no counted run is affected.
  if [ "$VERDICT" = VALID ] && [ "$code" -ne 0 ]; then VERDICT="INVALID the claude process exited with $code"; fi
  [ "$VERDICT" = VALID ] && : >"$R/VALID"
  blocks=$(cat "$R/stop-guard.count" 2>/dev/null || echo 0)
  st "$run" "$arm" "$SET" "$started" "$ended" "$code" "${served:-none}" "$VERDICT (attempt $att; guard blocks $blocks)"
  # a sandbox that failed a check is kept (56 MB) so the changed file can be read afterwards; its path goes into the run folder
  if [ "$VERDICT" = VALID ]; then rm -rf "$SB"; else echo "$SB" >"$R/sandbox-kept-at.txt"; fi
  [ "$VERDICT" = VALID ]
}

run_one() { # run
  local run=$1 arm att
  arm=$(awk -F'\t' -v r="$run" '$1==r{print $4}' "$RES/set-$SET/schedule.tsv")
  if [ -e "$D/runs/$run/VALID" ]; then st "$run" "$arm" "$SET" - - - - "SKIPPED already VALID"; return; fi
  if [ -d "$D/runs/invalid/$run-a2" ]; then st "$run" "$arm" "$SET" - - - - "SKIPPED invalid twice already"; return; fi
  if [ -d "$D/runs/invalid/$run-a1" ]; then att=2; else att=1; fi
  if [ "$att" = 1 ]; then
    run_attempt "$run" "$arm" 1 && return
    mv "$D/runs/$run" "$D/runs/invalid/$run-a1"
  fi
  run_attempt "$run" "$arm" 2 && return
  mv "$D/runs/$run" "$D/runs/invalid/$run-a2"
}

note "RUNS start (set $SET part $PART): session model $SESSION_MODEL, at most 2 at once, timeout ${RUN_TIMEOUT}s each"
for run in "${RUNS[@]}"; do
  pool_wait
  run_one "$run" &
done
wait
finish "RUNS finished (part $PART of set $SET): valid runs among ${RUNS[*]}: $(for r in "${RUNS[@]}"; do [ -e "$D/runs/$r/VALID" ] && printf '%s ' "$r"; done)"
