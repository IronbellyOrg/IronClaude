ece18653e11b12d10bf0128080e27078f630031d
Review one task for spec compliance.

Task brief: ## Task 3: the Stop-hook guard and the runner (design section 2.2 to 2.4)

Create in `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`: `stop-guard.sh` (design 2.2, both forms behind `GQ1_STOP_FORM`, default `json`; it allows the stop when the stdin JSON has a non-empty `background_tasks` array), `stop-guard-selftest.sh` (a bash test: feeds the guard a temporary output folder with neither file, with one file, with both, and with a non-empty `background_tasks` array; checks exit codes, stdout JSON or stderr text, the counter file, the log lines, the cap at 6 blocks, and that `stop_hook_active` in the input does not change the result), `run-set-h.sh` (design 2.4; copy `run-set-n.sh` as the base (it already exports `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`); do not edit `run-set-n.sh`, `run-set.sh` or `run-set-u.sh`: scripts may be running), and `run-A-panel-trial-3.sh` (wrapper for set AH, 2 runs `h01`, `h02`, status `status-A-panel-trial-3.tsv`). Add the AH schedule to `gq2.py` (runs `h01`, `h02`, arm P) and treat AH like the other A-type sets in `check_run`. Do not start any Claude process; the selftest must not call `claude`.

Acceptance criteria:
- AC1: `bash stop-guard-selftest.sh` exits 0 and prints one PASS line per case.
- AC2: `bash -n` passes for `stop-guard.sh`, `run-set-h.sh` and `run-A-panel-trial-3.sh`; `uv run --frozen python -I gq2.py schedule AH` writes 2 rows.
- AC3: `run-set-h.sh` refuses to start (preflight) when the synced skill copy still has `(g) Run to the end`, and writes the hook settings into the sandbox `.claude/settings.json` before the sandbox snapshot, exports `GQ1_OUT`, `GQ1_STOP_FORM` and `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`, and puts the number of guard blocks into each status line.
- AC4: the guard message text is exactly the one of design section 2.2.
Global constraints: - Contract 1.9.0 and the stable contract fields are unchanged; the default engine stays `legacy`.
- Shadow and legacy manifests must behave exactly as before.
- `SKILL.md` may change only inside section 4.3a (the shadow-confinement test enforces it).
- Only these files may change: `src/superclaude/cli/review/manifest.py`, `tests/review/test_review_manifest.py`, `src/superclaude/skills/sc-reflect-protocol/SKILL.md`, `tests/cli/reflect/test_panel_engine.py`, and new files under `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/`.
Start sha: ece18653e11b12d10bf0128080e27078f630031d
Diff against the start snapshot: diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/gq2.py b/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/gq2.py
deleted file mode 100644
index 6c56e75aa..000000000
--- a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/gq2.py
+++ /dev/null
@@ -1,186 +0,0 @@
-"""Helper for run-set.sh (issue 1007, pilot sets A and B). Standard library only. See
-.dev/research/review-panel-unify/rp-10-gq1-pilot-addendum.md.
-
-  schedule SET             SET A: 10 blocks of (legacy, panel) on input 9 = 20 runs, order from random.Random(20261202).shuffle per block.
-                           SET B: gate run bg, then 10 panel runs b01..b10.  Writes rp-10-gq1-results/set-X/schedule.tsv
-  served FILE              served model ids (brackets stripped) of a claude --output-format json result
-  check-run DIR ARM SET    prints VALID or INVALID <why>; exit 0 or 1
-  anon SET                 copy each valid REPORT.md to set-X/scoring/<random id>.md (arm words removed); write key.json
-"""
-
-import json
-import random
-import re
-import secrets
-import sys
-from pathlib import Path
-
-REPO = Path("/home/coder/workspaces/worktrees/IronClaude/issue-1007")
-G = REPO / ".dev/eval-workspaces/tasklist-review-panel/20261202-gq1"
-RES = REPO / ".dev/research/review-panel-unify/rp-10-gq1-results"
-S1 = ".dev/research/346-review-loop-experiments/p17/spec-original.md"
-PINNED = {"claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"}
-A_CLASSES = {"sonnet", "haiku"}
-B_MODELS = {"muse-wonder-1.0", "gpt-6.1-sol", "muse-ember-1.0"}
-
-
-def result_obj(path):
-    items = json.loads(Path(path).read_text())
-    for it in items if isinstance(items, list) else [items]:
-        if isinstance(it, dict) and it.get("type") == "result":
-            return it
-    return None
-
-
-def served_ids(path):
-    try:
-        res = result_obj(path)
-    except Exception:
-        return []
-    if not res:
-        return []
-    return sorted({re.sub(r"\[.*\]$", "", k) for k in (res.get("modelUsage") or {})})
-
-
-def find_key(obj, key):
-    if isinstance(obj, dict):
-        if key in obj:
-            yield obj[key]
-        for v in obj.values():
-            yield from find_key(v, key)
-    elif isinstance(obj, list):
-        for v in obj:
-            yield from find_key(v, key)
-
-
-def schedule(setname):
-    out = RES / f"set-{setname}"
-    out.mkdir(parents=True, exist_ok=True)
-    rows = []
-    if setname in ("AL", "AP"):
-        # block i pairs l<i> with p<i>; pos is the place of the arm in the coin flip of seed 20261202 for that block (as in set A)
-        rng = random.Random(20261202)
-        arm = "L" if setname == "AL" else "P"
-        for i in range(1, 11):
-            order = ["L", "P"]
-            rng.shuffle(order)
-            rows.append((f"{'l' if arm == 'L' else 'p'}{i:02d}", i, order.index(arm) + 1, arm))
-    elif setname == "AT":
-        rows = [(f"t{i:02d}", i, 1, "P") for i in range(1, 3)]
-    elif setname == "AU":
-        rows = [(f"u{i:02d}", i, 1, "P") for i in range(1, 3)]
-    elif setname == "A":
-        rng = random.Random(20261202)
-        n = 0
-        for block in range(1, 11):
-            order = ["L", "P"]
-            rng.shuffle(order)
-            for pos, arm in enumerate(order, 1):
-                n += 1
-                rows.append((f"a{n:02d}", block, pos, arm))
-    elif setname == "B":
-        rows.append(("bg", 0, 1, "P"))
-        for i in range(1, 11):
-            rows.append((f"b{i:02d}", i, 1, "P"))
-    with open(out / "schedule.tsv", "w") as f:
-        f.write("run\tblock\tpos\tarm\n")
-        for r in rows:
-            f.write("\t".join(str(x) for x in r) + "\n")
-    print(f"schedule {setname}: {len(rows)} runs")
-
-
-def check_run(run_dir, arm, setname):
-    if setname in ("AL", "AP", "AT", "AU"):
-        setname = "A"
-    run = Path(run_dir)
-    out = run / "out"
-    if not list(out.rglob("REPORT.md")):
-        return "no REPORT.md"
-    ids = served_ids(run / "session.json")
-    if not ids:
-        return "no served id observed"
-    panel = out / "panel"
-    if setname == "A":
-        # Session ids may include opus (calibrator and debate are opus in both arms); the REVIEWERS must be sonnet and haiku only.
-        if not set(ids) <= PINNED:
-            return f"session served ids outside the pinned set: {ids}"
-        cards = sorted((out / "reviewer-cards").glob("reviewer-*-card.yaml"))
-        classes = []
-        for c in cards:
-            m = re.search(r"^model_class:\s*(\S+)", c.read_text(), re.M)
-            classes.append(m.group(1) if m else "?")
-        if len(cards) != 2 or not set(classes) <= A_CLASSES or len(set(classes)) != 2:
-            return f"reviewer cards {len(cards)} with model_class {classes}, wanted exactly sonnet and haiku"
-        if arm == "L":
-            return f"legacy run has a panel/ folder" if panel.exists() else ""
-    else:
-        arm = "P"
-    # panel arm (set A) and every set B run
-    man = panel / "manifest.json"
-    if not man.is_file():
-        return "panel run has no panel/manifest.json"
-    m = json.loads(man.read_text())
-    if "panel" not in list(find_key(m, "t2_engine_effective")):
-        return "t2_engine_effective is not panel"
-    rc = [x for x in find_key(m, "reviewers_complete") if isinstance(x, int)]
-    want = 2 if setname == "A" else 3
-    if not rc or max(rc) < want:
-        return f"reviewers_complete {rc}, below {want}"
-    try:
-        res = json.loads((panel / "resolution.json").read_text())
-    except Exception as e:
-        return f"no panel/resolution.json ({e})"
-    models = [r.get("model") for r in (res.get("reviewers") if isinstance(res, dict) else res) or []]
-    if setname == "A":
-        if set(models) != {"claude-sonnet-5-5", "claude-haiku-5-5"}:
-            return f"panel reviewers {models}, wanted sonnet and haiku"
-    else:
-        if set(models) != B_MODELS:
-            return f"panel reviewers {models}, wanted {sorted(B_MODELS)}"
-        short = {i.replace("claude-gw-", "") for i in ids}
-        missing = B_MODELS - short
-        if missing:
-            return f"served ids {ids} lack {sorted(missing)} (substituted or never launched)"
-    return ""
-
-
-def strip_arm(text):
-    return re.sub(r"\b(legacy|panel|shadow|wonsol|t2[_-]engine\w*|reflect-pre|muse-\S+|gpt-6\S*|gateway)\b", "[x]", text, flags=re.I)
-
-
-def anon(setname):
-    d = G / f"set-{setname}"
-    (d / "scoring").mkdir(parents=True, exist_ok=True)
-    key = {}
-    rows = (RES / f"set-{setname}/schedule.tsv").read_text().splitlines()[1:]
-    for line in rows:
-        run, block, pos, arm = line.split("\t")
-        r = d / "runs" / run
-        if not (r / "VALID").exists():
-            continue
-        rep = sorted((r / "out").rglob("REPORT.md"))[0]
-        rid = secrets.token_hex(4)
-        (d / "scoring" / f"{rid}.md").write_text(strip_arm(rep.read_text()))
-        key[rid] = {"run": run, "arm": arm, "block": int(block)}
-    (RES / f"set-{setname}/key.json").write_text(json.dumps(key, indent=1) + "\n")
-    print(f"anon {setname}: {len(key)} reports")
-
-
-def main():
-    c = sys.argv[1] if len(sys.argv) > 1 else ""
-    if c == "schedule":
-        schedule(sys.argv[2])
-    elif c == "served":
-        print(",".join(served_ids(sys.argv[2])))
-    elif c == "check-run":
-        why = check_run(sys.argv[2], sys.argv[3], sys.argv[4])
-        print("VALID" if not why else f"INVALID {why}")
-        sys.exit(0 if not why else 1)
-    elif c == "anon":
-        anon(sys.argv[2])
-    else:
-        print(__doc__)
-        sys.exit(2)
-
-
-main()
diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-1.sh b/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-1.sh
deleted file mode 100644
index 69585a623..000000000
--- a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-1.sh
+++ /dev/null
@@ -1,3 +0,0 @@
-#!/usr/bin/env bash
-# Set A legacy arm, part 1: runs l03 to l06 (l01 and l02 are already VALID). Status: status-A-legacy-1.tsv. Start: bash <this file>
-exec bash "$(dirname "$0")/run-set-n.sh" AL 1 l03 l04 l05 l06
diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-2.sh b/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-2.sh
deleted file mode 100644
index bf5459140..000000000
--- a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-legacy-2.sh
+++ /dev/null
@@ -1,3 +0,0 @@
-#!/usr/bin/env bash
-# Set A legacy arm, part 2: runs l07 to l10. Status: status-A-legacy-2.tsv. Start: bash <this file>
-exec bash "$(dirname "$0")/run-set-n.sh" AL 2 l07 l08 l09 l10
diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-1.sh b/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-1.sh
deleted file mode 100644
index 4e8204512..000000000
--- a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-1.sh
+++ /dev/null
@@ -1,3 +0,0 @@
-#!/usr/bin/env bash
-# Set A panel arm, part 1: runs p01 to p05 (with rule (g) of the panel block). Status: status-A-panel-1.tsv. Start only after trial 2 reports.
-exec bash "$(dirname "$0")/run-set-n.sh" AP 1 p01 p02 p03 p04 p05
diff --git a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-2.sh b/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-2.sh
deleted file mode 100644
index d2176102a..000000000
--- a/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-2.sh
+++ /dev/null
@@ -1,3 +0,0 @@
-#!/usr/bin/env bash
-# Set A panel arm, part 2: runs p06 to p10. Status: status-A-panel-2.tsv. Start only after trial 2 reports.
-exec bash "$(dirname "$0")/run-set-n.sh" AP 2 p06 p07 p08 p09 p10

=== new untracked file .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard.sh (full contents) ===
     1	#!/usr/bin/env bash
     2	# Stop-hook guard for the G-Q1 eval sandbox (issue 1007, departure 6, owner "1007 yes" 2026-12-02). Harness only, same for both arms.
     3	# Claude Code runs this when the main agent is about to stop (hook JSON on stdin). It lets the stop through when the run is done
     4	# (REPORT.md and return-contract.yaml exist in $GQ1_OUT) or when background work is still pending (the platform waits for it:
     5	# CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0). Otherwise it blocks the stop with one fixed message, at most 6 times per run, and logs
     6	# every decision to <run folder>/stop-guard.log (count in stop-guard.count; the run folder is the parent of $GQ1_OUT).
     7	# GQ1_STOP_FORM=json (default): print {"decision":"block","reason":...} and exit 0. GQ1_STOP_FORM=exit2: print the text to stderr, exit 2.
     8	set -u
     9	OUT=${GQ1_OUT:-}
    10	FORM=${GQ1_STOP_FORM:-json}
    11	INPUT=$(cat)
    12	[ -n "$OUT" ] || exit 0
    13	RUN=$(dirname "$OUT")
    14	COUNT=$RUN/stop-guard.count
    15	LOG=$RUN/stop-guard.log
    16	log() { printf '%s %s\n' "$(date -u +%FT%TZ)" "$*" >>"$LOG"; }
    17	MSG="The reflect run is not finished: REPORT.md or return-contract.yaml is missing in the output folder. Continue with the next wave now, and do not stop until both files exist."
    18	
    19	if [ -s "$OUT/REPORT.md" ] && [ -s "$OUT/return-contract.yaml" ]; then
    20	  exit 0
    21	fi
    22	bg=$(printf '%s' "$INPUT" | jq -r '(.background_tasks // []) | length' 2>/dev/null)
    23	active=$(printf '%s' "$INPUT" | jq -r '.stop_hook_active // false' 2>/dev/null)
    24	if [ "${bg:-0}" -gt 0 ] 2>/dev/null; then
    25	  log "allow: ${bg} background task(s) pending, the platform waits for them"
    26	  exit 0
    27	fi
    28	n=$(( $(cat "$COUNT" 2>/dev/null || echo 0) + 1 ))
    29	if [ "$n" -gt 6 ]; then
    30	  log "gave up after 6 blocks: REPORT.md or return-contract.yaml still missing"
    31	  exit 0
    32	fi
    33	echo "$n" >"$COUNT"
    34	log "block $n of 6: REPORT.md or return-contract.yaml missing (stop_hook_active=${active:-unknown})"
    35	if [ "$FORM" = exit2 ]; then
    36	  printf '%s\n' "$MSG" >&2
    37	  exit 2
    38	fi
    39	jq -n --arg r "$MSG" '{decision: "block", reason: $r}'
    40	exit 0

=== new untracked file .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard-selftest.sh (full contents) ===
     1	#!/usr/bin/env bash
     2	# Self test of stop-guard.sh (design 2.2). Calls no claude process. Prints one PASS line per case, exits 0 only if all pass.
     3	set -u
     4	G=$(cd "$(dirname "$0")" && pwd)
     5	GUARD=$G/stop-guard.sh
     6	MSG="The reflect run is not finished: REPORT.md or return-contract.yaml is missing in the output folder. Continue with the next wave now, and do not stop until both files exist."
     7	FAIL=0
     8	T=$(mktemp -d /tmp/gq1-guard-selftest.XXXXXXXX)
     9	trap 'rm -rf "$T"' EXIT
    10	
    11	newrun() { RUN=$T/$1; mkdir -p "$RUN/out"; }
    12	guard() { # guard <form> <stdin json>; sets RC, STDOUT, STDERR
    13	  STDOUT=$(printf '%s' "$2" | GQ1_OUT="$RUN/out" GQ1_STOP_FORM="$1" bash "$GUARD" 2>"$T/err"); RC=$?
    14	  STDERR=$(cat "$T/err")
    15	}
    16	ok() { echo "PASS $1"; }
    17	bad() { echo "FAIL $1: $2"; FAIL=1; }
    18	count() { cat "$RUN/stop-guard.count" 2>/dev/null || echo 0; }
    19	
    20	# 1. neither file, json form: block JSON with the exact message, exit 0, count 1, one log line
    21	newrun c1; guard json '{"stop_hook_active": false, "background_tasks": []}'
    22	[ "$RC" = 0 ] && [ "$(printf '%s' "$STDOUT" | jq -r .decision)" = block ] && [ "$(printf '%s' "$STDOUT" | jq -r .reason)" = "$MSG" ] \
    23	  && [ "$(count)" = 1 ] && grep -q 'block 1 of 6' "$RUN/stop-guard.log" && ok "neither file, json form blocks with the fixed message" || bad c1 "rc=$RC out=$STDOUT count=$(count)"
    24	
    25	# 2. exit2 form: exit 2, message on stderr, nothing on stdout
    26	newrun c2; guard exit2 '{}'
    27	[ "$RC" = 2 ] && [ "$STDERR" = "$MSG" ] && [ -z "$STDOUT" ] && [ "$(count)" = 1 ] && ok "exit2 form blocks with exit 2 and the message on stderr" || bad c2 "rc=$RC err=$STDERR"
    28	
    29	# 3. only one of the two files: still blocks
    30	newrun c3; echo r >"$RUN/out/REPORT.md"; guard json '{}'
    31	[ "$(printf '%s' "$STDOUT" | jq -r .decision 2>/dev/null)" = block ] && ok "only REPORT.md present still blocks" || bad c3 "out=$STDOUT"
    32	newrun c3b; echo r >"$RUN/out/return-contract.yaml"; guard json '{}'
    33	[ "$(printf '%s' "$STDOUT" | jq -r .decision 2>/dev/null)" = block ] && ok "only return-contract.yaml present still blocks" || bad c3b "out=$STDOUT"
    34	
    35	# 4. both files: allowed, silent, count unchanged
    36	newrun c4; echo r >"$RUN/out/REPORT.md"; echo c >"$RUN/out/return-contract.yaml"; guard json '{}'
    37	[ "$RC" = 0 ] && [ -z "$STDOUT" ] && [ -z "$STDERR" ] && [ "$(count)" = 0 ] && ok "both files present: the stop is allowed, nothing printed" || bad c4 "rc=$RC out=$STDOUT"
    38	
    39	# 5. background work pending: allowed even with files missing, no block counted
    40	newrun c5; guard json '{"background_tasks": [{"type": "subagent", "id": "a1"}]}'
    41	[ "$RC" = 0 ] && [ -z "$STDOUT" ] && [ "$(count)" = 0 ] && grep -q 'allow: 1 background' "$RUN/stop-guard.log" && ok "background task pending: allowed and logged, no block" || bad c5 "rc=$RC out=$STDOUT"
    42	
    43	# 6. the cap: 6 blocks, then allowed; the count stays 6
    44	newrun c6; blocks=0; allowed=0
    45	for i in 1 2 3 4 5 6 7 8; do
    46	  guard json '{}'
    47	  if [ -n "$STDOUT" ]; then blocks=$((blocks + 1)); else allowed=$((allowed + 1)); fi
    48	done
    49	[ "$blocks" = 6 ] && [ "$allowed" = 2 ] && [ "$(count)" = 6 ] && grep -q 'gave up after 6 blocks' "$RUN/stop-guard.log" && ok "cap: 6 blocks, then the stop is allowed and logged" || bad c6 "blocks=$blocks allowed=$allowed count=$(count)"
    50	
    51	# 7. stop_hook_active does not change the result
    52	newrun c7; guard json '{"stop_hook_active": true}'
    53	[ "$(printf '%s' "$STDOUT" | jq -r .decision 2>/dev/null)" = block ] && grep -q 'stop_hook_active=true' "$RUN/stop-guard.log" && ok "stop_hook_active true still blocks (recorded, not relied on)" || bad c7 "out=$STDOUT"
    54	
    55	# 8. no GQ1_OUT: the guard is inert
    56	RUN=$T/c8; mkdir -p "$RUN"
    57	STDOUT=$(printf '{}' | env -u GQ1_OUT bash "$GUARD" 2>&1); RC=$?
    58	[ "$RC" = 0 ] && [ -z "$STDOUT" ] && ok "GQ1_OUT unset: inert" || bad c8 "rc=$RC out=$STDOUT"
    59	
    60	# 9. the block count is one per call and the log has one line per decision
    61	newrun c9; guard json '{}'; guard json '{}'
    62	[ "$(count)" = 2 ] && [ "$(grep -c 'block ' "$RUN/stop-guard.log")" = 2 ] && ok "count and log agree" || bad c9 "count=$(count)"
    63	
    64	exit $FAIL

=== new untracked file .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-set-h.sh (full contents) ===
     1	#!/usr/bin/env bash
     2	# Part runner (issue 1007): one script of a set runs a fixed list of run ids, at most 2 at once. Use the run-A-*.sh wrappers.
     3	#   usage: run-set-h.sh <SET AL|AP|AH> <PART 1|2> <run ids...>
     4	# Departure 6 (owner, 2026-12-02, "1007 yes"): every run gets CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 and a Stop-hook guard
     5	# (stop-guard.sh, registered in the sandbox .claude/settings.json; GQ1_OUT = the run's out folder); the guard count and log go
     6	# next to the out folder (stop-guard.count, stop-guard.log) and the number of blocks is printed in each status line.
     7	# Set AH = the second panel trial (runs h01 and h02). Sets AL and AP are the two arms of set A.
     8	# Own sandbox folder (/tmp/gq1-sb-<SET>-<PART>), own home (set-<SET>/home-<PART>), own status file; run folders are set-<SET>/runs/<id>,
     9	# shared with the other part but never the same id. A run that already has a VALID marker is skipped; a run with an invalid first
    10	# attempt in runs/invalid/<id>-a1 starts at attempt 2 (the re-run once rule counts the earlier attempt); a run invalid twice is skipped.
    11	# Same real binary, pinned variables, sandbox, validity check (gq2.py check-run) and no tier-file override as run-set.sh.
    12	# Session persistence is ON (the transcript is kept under the part's home, debug-log H7); the earlier l01 and l02 had it off.
    13	set -u -o pipefail
    14	SET=${1:?set AL, AP or AH}
    15	PART=${2:?part 1 or 2}
    16	shift 2
    17	RUNS=("$@")
    18	[ "${#RUNS[@]}" -gt 0 ] || { echo "no run ids" >&2; exit 2; }
    19	case "$SET" in AL) STBASE=A-legacy ;; AP) STBASE=A-panel ;; AH) STBASE=A-panel-trial-3 ;; *) echo "set must be AL, AP or AH" >&2; exit 2 ;; esac
    20	if [ "$SET" = AH ]; then STNAME=$STBASE; else STNAME=$STBASE-$PART; fi
    21	GUARD=/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard.sh
    22	
    23	REPO=/home/coder/workspaces/worktrees/IronClaude/issue-1007
    24	G=$REPO/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1
    25	D=$G/set-$SET
    26	RES=$REPO/.dev/research/review-panel-unify/rp-10-gq1-results
    27	BIN=/opt/nvm/versions/node/v24.22.2/bin/claude
    28	ST=$G/status-$STNAME.tsv
    29	HOMEDIR=$D/home-$PART
    30	MASTER=/tmp/gq1-sb-$SET-$PART/master
    31	SESSION_MODEL=claude-sonnet-5-5
    32	RUN_TIMEOUT=7200
    33	SPEC=.dev/research/346-review-loop-experiments/p17/spec-original.md
    34	ENVNAME=anthropic-only
    35	NREV=2
    36	PY() { (cd "$REPO" && uv run --frozen python -I "$G/gq2.py" "$@"); }
    37	now() { date -u +%FT%TZ; }
    38	note() { printf '# %s %s\n' "$(now)" "$*" >>"$ST"; }
    39	finish() { note "$1"; printf 'RUNS DONE\n' >>"$ST"; exit "${2:-0}"; }
    40	st() { local IFS=$'\t'; printf '%s\n' "$*" >>"$ST"; }
    41	
    42	mkdir -p "$D/runs/invalid" "$RES/set-$SET" "/tmp/gq1-sb-$SET-$PART"
    43	[ -s "$ST" ] && mv "$ST" "$ST.prev-$(date +%s)"
    44	: >"$ST"
    45	printf '# run\tarm\tset\tstarted\tended\texit\tserved_ids\tverdict\n' >>"$ST"
    46	
    47	cl() { # cl <cwd> <extra env...> -- <claude args...>   (prompt on stdin)
    48	  local cwd=$1; shift
    49	  local envs=()
    50	  while [ "$1" != "--" ]; do envs+=("$1"); shift; done
    51	  shift
    52	  (cd "$cwd" && env -u SUPERCLAUDE_REVIEW_TIERS \
    53	    ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY" \
    54	    ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5 \
    55	    ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-5 \
    56	    ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5 \
    57	    CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 \
    58	    SUPERCLAUDE_REVIEW_ENV="$ENVNAME" SUPERCLAUDE_CODEGRAPH_AUTOINIT=0 PYTHONDONTWRITEBYTECODE=1 \
    59	    HOME="$HOMEDIR" "${envs[@]}" timeout "${CL_TIMEOUT:-1200}" "$BIN" "$@")
    60	}
    61	
    62	# ---------- preflight ----------
    63	[ -n "${LITELLM_API_KEY:-}" ] || finish "PREFLIGHT FAIL: LITELLM_API_KEY is not set" 1
    64	[ -n "${ANTHROPIC_BASE_URL:-}" ] || finish "PREFLIGHT FAIL: ANTHROPIC_BASE_URL is not set" 1
    65	[ -x "$BIN" ] || finish "PREFLIGHT FAIL: $BIN missing" 1
    66	[ -z "${SUPERCLAUDE_REVIEW_TIERS:-}" ] || finish "PREFLIGHT FAIL: SUPERCLAUDE_REVIEW_TIERS is set (no tier-file override allowed)" 1
    67	[ ! -e "$REPO/.superclaude/review-tiers.json" ] || finish "PREFLIGHT FAIL: .superclaude/review-tiers.json exists" 1
    68	grep -q 't2-engine legacy | shadow | panel' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill has no panel engine" 1
    69	if [ "$SET" != AL ]; then
    70	  # the panel text of this branch: no headless-only workaround (g), the attempt pointer (h) present
    71	  ! grep -q '(g) Run to the end' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill still has rule (g); run make sync-dev" 1
    72	  grep -q 'advancing `collected` is refused until every resolved reviewer' "$REPO/.claude/skills/sc-reflect-protocol/SKILL.md" || finish "PREFLIGHT FAIL: the .claude copy of the reflect skill lacks the corrected rule (h); run make sync-dev" 1
    73	fi
    74	[ -x "$GUARD" ] || finish "PREFLIGHT FAIL: $GUARD is missing or not executable" 1
    75	TIER=$REPO/src/superclaude/cli/review/data/review-tiers.default.json
    76	{
    77	  echo "set=$SET part=$PART env=$ENVNAME reviewers=$NREV runs=${RUNS[*]}"
    78	  echo "tier_file_version=$(jq -r .version "$TIER") sha256=$(sha256sum "$TIER" | cut -d' ' -f1)"
    79	  echo "repo_head=$(git -C "$REPO" rev-parse HEAD)"
    80	  echo "session_model=$SESSION_MODEL"
    81	} >"$D/pins-$PART.txt"
    82	(cd "$REPO" && superclaude review panel resolve --template @wonsol --env "$ENVNAME" --strict-distinct --run-id gq1-preflight) >"$D/pins-wonsol-resolve-$PART.txt" 2>&1 \
    83	  || finish "PREFLIGHT FAIL: panel resolve failed, see $D/pins-wonsol-resolve-$PART.txt" 1
    84	note "PREFLIGHT ok: @wonsol in $ENVNAME resolves $(jq -c '[.reviewers[].model]' "$D/pins-wonsol-resolve-$PART.txt")"
    85	
    86	rm -rf "$HOMEDIR"; mkdir -p "$HOMEDIR/.claude"
    87	cp -a "$REPO/.claude/skills" "$REPO/.claude/agents" "$REPO/.claude/commands" "$HOMEDIR/.claude/"
    88	SMOKE=$(mktemp -d /tmp/gq1-smoke.XXXXXXXX)
    89	for pair in "haiku:claude-haiku-5-5" "sonnet:claude-sonnet-5-5" "opus:claude-opus-5-5"; do
    90	  a=${pair%%:*}; want=${pair##*:}
    91	  echo "Reply with the single word OK." | cl "$SMOKE" -- -p --model "$a" --output-format json --no-session-persistence >"$SMOKE/$a.json" 2>"$SMOKE/$a.err"
    92	  got=$(PY served "$SMOKE/$a.json")
    93	  [ "$got" = "$want" ] || finish "PREFLIGHT FAIL: alias $a served [$got], wanted [$want]" 1
    94	done
    95	rm -rf "$SMOKE"
    96	note "PREFLIGHT smoke ok: aliases serve the pinned ids"
    97	
    98	# the schedule file is written once (both parts need it; never rewritten while the other part may read it)
    99	[ -f "$RES/set-$SET/schedule.tsv" ] || PY schedule "$SET" >/dev/null || finish "STOP: schedule failed" 1
   100	for r in "${RUNS[@]}"; do
   101	  grep -q "^$r	" "$RES/set-$SET/schedule.tsv" || finish "STOP: run id $r is not in $RES/set-$SET/schedule.tsv" 1
   102	done
   103	note "SCHEDULE: $RES/set-$SET/schedule.tsv; this part runs ${RUNS[*]}"
   104	
   105	# ---------- sandbox master: HEAD of this checkout, all of .dev removed ----------
   106	rm -rf "$MASTER"; mkdir -p "$MASTER"
   107	git -C "$REPO" archive HEAD | tar -x -C "$MASTER" || finish "STOP: git archive failed" 1
   108	rm -rf "$MASTER/.dev" "$MASTER/.claude/skills" "$MASTER/.claude/agents" "$MASTER/.claude/commands"
   109	find "$MASTER" -name 'ground-truth*' -exec rm -rf {} + 2>/dev/null
   110	mkdir -p "$MASTER/.claude"
   111	printf '{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"%s"}]}]}}\n' "$GUARD" >"$MASTER/.claude/settings.json"
   112	git -C "$MASTER" init -q && git -C "$MASTER" add -A -f \
   113	  && git -C "$MASTER" -c user.name=gq1 -c user.email=gq1@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m snap \
   114	  || finish "STOP: sandbox snapshot failed" 1
   115	PYI=$(head -1 "$(command -v superclaude)" | sed 's/^#!//')
   116	SEEN=$(PYTHONPATH="$MASTER/src" $PYI -c 'import superclaude;print(superclaude.__file__)' 2>&1)
   117	case "$SEEN" in "$MASTER"/*) ;; *) finish "STOP: the superclaude CLI does not load from the sandbox src (saw: $SEEN)" 1 ;; esac
   118	note "SANDBOX master built at $MASTER (HEAD $(git -C "$REPO" rev-parse --short HEAD))"
   119	
   120	JF=$(mktemp /tmp/gq1-jobs.XXXXXXXX)
   121	pool_wait() { while :; do jobs -rp >"$JF"; [ "$(wc -l <"$JF")" -lt 2 ] && break; wait -n; done; }
   122	
   123	run_attempt() { # run arm attempt -> sets VERDICT
   124	  local run=$1 arm=$2 att=$3
   125	  local R=$D/runs/$run SB=/tmp/gq1-sb-$SET-$PART/$run-a$att eng started ended code served blocks
   126	  [ "$arm" = L ] && eng=legacy || eng=panel
   127	  rm -rf "$R" "$SB"; mkdir -p "$R/out"
   128	  cp -a "$MASTER" "$SB"
   129	  mkdir -p "$SB/inputs"; cp "$REPO/$SPEC" "$SB/inputs/spec.md"
   130	  git -C "$SB" add -A -f && git -C "$SB" -c user.name=gq1 -c user.email=gq1@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m inputs
   131	  started=$(now)
   132	  printf '/sc:reflect --mode pre --spec inputs/spec.md --depth deep --reviewers %s --t2-engine %s --output %s\n' "$NREV" "$eng" "$R/out" >"$R/prompt.txt"
   133	  CL_TIMEOUT=$RUN_TIMEOUT cl "$SB" PYTHONPATH="$SB/src" GQ1_OUT="$R/out" GQ1_STOP_FORM=json -- -p --model "$SESSION_MODEL" --output-format json --permission-mode bypassPermissions \
   134	    <"$R/prompt.txt" >"$R/session.json" 2>"$R/session.err"
   135	  code=$?
   136	  ended=$(now)
   137	  served=$(PY served "$R/session.json")
   138	  VERDICT=$(PY check-run "$R" "$arm" "$SET")
   139	  git -C "$SB" status --porcelain --untracked-files=no >"$R/sandbox-status.txt" 2>&1
   140	  git -C "$SB" diff >"$R/sandbox-diff.txt" 2>&1
   141	  if [ "$VERDICT" = VALID ] && [ -s "$R/sandbox-status.txt" ]; then VERDICT="INVALID a tracked file of the sandbox changed: $(head -c 160 "$R/sandbox-status.txt" | tr '\n' ' ')"; fi
   142	  [ "$VERDICT" = VALID ] && : >"$R/VALID"
   143	  blocks=$(cat "$R/stop-guard.count" 2>/dev/null || echo 0)
   144	  st "$run" "$arm" "$SET" "$started" "$ended" "$code" "${served:-none}" "$VERDICT (attempt $att; guard blocks $blocks)"
   145	  # a sandbox that failed a check is kept (56 MB) so the changed file can be read afterwards; its path goes into the run folder
   146	  if [ "$VERDICT" = VALID ]; then rm -rf "$SB"; else echo "$SB" >"$R/sandbox-kept-at.txt"; fi
   147	  [ "$VERDICT" = VALID ]
   148	}
   149	
   150	run_one() { # run
   151	  local run=$1 arm att
   152	  arm=$(awk -F'\t' -v r="$run" '$1==r{print $4}' "$RES/set-$SET/schedule.tsv")
   153	  if [ -e "$D/runs/$run/VALID" ]; then st "$run" "$arm" "$SET" - - - - "SKIPPED already VALID"; return; fi
   154	  if [ -d "$D/runs/invalid/$run-a2" ]; then st "$run" "$arm" "$SET" - - - - "SKIPPED invalid twice already"; return; fi
   155	  if [ -d "$D/runs/invalid/$run-a1" ]; then att=2; else att=1; fi
   156	  if [ "$att" = 1 ]; then
   157	    run_attempt "$run" "$arm" 1 && return
   158	    mv "$D/runs/$run" "$D/runs/invalid/$run-a1"
   159	  fi
   160	  run_attempt "$run" "$arm" 2 && return
   161	  mv "$D/runs/$run" "$D/runs/invalid/$run-a2"
   162	}
   163	
   164	note "RUNS start (set $SET part $PART): session model $SESSION_MODEL, at most 2 at once, timeout ${RUN_TIMEOUT}s each"
   165	for run in "${RUNS[@]}"; do
   166	  pool_wait
   167	  run_one "$run" &
   168	done
   169	wait
   170	finish "RUNS finished (part $PART of set $SET): valid runs among ${RUNS[*]}: $(for r in "${RUNS[@]}"; do [ -e "$D/runs/$r/VALID" ] && printf '%s ' "$r"; done)"

=== new untracked file .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/run-A-panel-trial-3.sh (full contents) ===
     1	#!/usr/bin/env bash
     2	# Second panel trial after the deterministic changes (issue 1007): 2 panel runs (h01, h02), S1 spec, anthropic-only, --reviewers 2.
     3	# Wait ceiling off, Stop-hook guard on, manifest attempt gate in the repo code, rule (g) gone from the skill. Status: status-A-panel-trial-3.tsv.
     4	# Start: bash <this file>
     5	exec bash "$(dirname "$0")/run-set-h.sh" AH 1 h01 h02

Output of `bash .dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard-selftest.sh` (rc 0):
PASS neither file, json form blocks with the fixed message
PASS exit2 form blocks with exit 2 and the message on stderr
PASS only REPORT.md present still blocks
PASS only return-contract.yaml present still blocks
PASS both files present: the stop is allowed, nothing printed
PASS background task pending: allowed and logged, no block
PASS cap: 6 blocks, then the stop is allowed and logged
PASS stop_hook_active true still blocks (recorded, not relied on)
PASS GQ1_OUT unset: inert
PASS count and log agree


Codegraph context
index_state: fresh
checked_at: 2026-12-02T17:45Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1007
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1007
call codegraph only when index_state: fresh, never to widen scope
Q2b: harness shell and Python helper files under .dev/eval-workspaces; no repo code symbol changed. gq2.py is read by running scripts at each call; the new files are not used by any running script.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
