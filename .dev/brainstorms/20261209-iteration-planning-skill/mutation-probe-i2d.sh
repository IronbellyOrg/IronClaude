#!/bin/bash
# Mutation probe of the I-2d run (Task 16).
# For every phrase that this run added to REF_PHRASES or SKILL_PHRASES, and for the two sentences the verifier found unpinned
# (M10: the default run root sentence of refs/intake.md; M15: the "wait codes print no block" sentence of refs/return-contract.md),
# take the sentence out of the real ref or SKILL.md, run the protocol test's phrase check, and expect it to FAIL. Then put the file back.
# Backups live outside the tree, in a private temp folder; a trap restores every touched file on any exit.
# usage: mutation-probe-i2d.sh [log file]
set -u -o pipefail
umask 077
ROOT=/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2
SK=$ROOT/src/superclaude/skills/sc-iteration-plan-protocol
LOG=${1:-/dev/stdout}
BK=$(mktemp -d /tmp/ironclaude-probe.XXXXXXXX)
cd "$ROOT" || exit 2

restore() {
  for f in "$BK"/*.orig; do
    [ -e "$f" ] || continue
    name=$(basename "$f" .orig)
    target=$(cat "$BK/$name.path")
    cp -- "$f" "$target"
  done
}
cleanup() { restore; rm -rf -- "$BK"; }
trap cleanup EXIT INT TERM

# the list of mutations: "<file relative to the skill>|<phrase>", added phrases only (the HEAD test file is the baseline)
uv run python - "$ROOT" "$BK/mutations.tsv" <<'PY'
import ast, subprocess, sys
root, out = sys.argv[1], sys.argv[2]
def phrases(text):
    tree = ast.parse(text)
    ref, skill = {}, []
    for node in tree.body:
        if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "REF_PHRASES":
            ref = {k.value: [e.value for e in v.elts] for k, v in zip(node.value.keys, node.value.values)}
        if isinstance(node, ast.AnnAssign) and getattr(node.target, "id", "") == "SKILL_PHRASES":
            skill = [e.value for e in node.value.elts]
    return ref, skill
head = subprocess.run(["git", "show", "HEAD:tests/skills/test_iteration_plan_protocol.py"], cwd=root, capture_output=True, text=True).stdout
now = open(f"{root}/tests/skills/test_iteration_plan_protocol.py", encoding="utf-8").read()
hr, hs = phrases(head)
nr, ns = phrases(now)
rows = []
for name, plist in nr.items():
    for p in plist:
        if p not in hr.get(name, []):
            rows.append((f"refs/{name}", p))
for p in ns:
    if p not in hs:
        rows.append(("SKILL.md", p))
with open(out, "w", encoding="utf-8") as fh:
    for f, p in rows:
        assert "\t" not in p and "\n" not in p
        fh.write(f"{f}\t{p}\n")
print(len(rows))
PY

total=0; caught=0; missed=0
{
  echo "mutation probe of the I-2d run, started $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "mutations: $(wc -l < "$BK/mutations.tsv")"
} >> "$LOG"
while IFS=$'\t' read -r rel phrase; do
  target="$SK/$rel"
  cp -- "$target" "$BK/cur.orig"; printf '%s\n' "$target" > "$BK/cur.path"
  total=$((total + 1))
  # take the phrase out (first occurrence only)
  PHRASE="$phrase" TARGET="$target" uv run python - <<'PY'
import os
p = os.environ["TARGET"]
t = open(p, encoding="utf-8").read()
ph = os.environ["PHRASE"]
assert ph in t, "phrase not in the file"
open(p, "w", encoding="utf-8").write(t.replace(ph, "", 1))
PY
  if uv run pytest tests/skills/test_iteration_plan_protocol.py -q -p no:cacheprovider -x \
      -k "test_the_sentences_the_drift_sweep_corrected_are_still_in_their_refs" >/dev/null 2>&1; then
    missed=$((missed + 1))
    echo "NOT CAUGHT  $rel :: ${phrase:0:110}" >> "$LOG"
  else
    caught=$((caught + 1))
  fi
  cp -- "$BK/cur.orig" "$target"
done < "$BK/mutations.tsv"
echo "total=$total caught=$caught not_caught=$missed" >> "$LOG"

# the two named probes of the verifier
for probe in "refs/intake.md|~/.local/state/superclaude/iteration-plan/runs\` when the file names none" "refs/return-contract.md|A stop that is a wait (\`E-ITER-ROLE-UNRESOLVED\`, \`E-ITER-REVIEW-CAP\`) prints one \`DECISION NEEDED:\` line and no block"; do
  rel=${probe%%|*}; phrase=${probe#*|}; target="$SK/$rel"
  cp -- "$target" "$BK/cur.orig"; printf '%s\n' "$target" > "$BK/cur.path"
  PHRASE="$phrase" TARGET="$target" uv run python - <<'PY'
import os
p = os.environ["TARGET"]
t = open(p, encoding="utf-8").read()
ph = os.environ["PHRASE"]
assert ph in t, "phrase not in the file"
open(p, "w", encoding="utf-8").write(t.replace(ph, "", 1))
PY
  if uv run pytest tests/skills/test_iteration_plan_protocol.py -q -p no:cacheprovider -x >/dev/null 2>&1; then
    echo "NAMED PROBE NOT CAUGHT  $rel" >> "$LOG"
  else
    echo "named probe caught      $rel" >> "$LOG"
  fi
  cp -- "$BK/cur.orig" "$target"
done
echo "finished $(date -u +%Y-%m-%dT%H:%M:%SZ)" >> "$LOG"
exit 0
