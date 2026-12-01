#!/usr/bin/env bash
# Assemble the two self-contained reviewer briefs of the Tier 2 wave (UC-1).
# Pure text assembly from files already on disk; nothing is executed for the reviewers.
set -u
cd /home/coder/workspaces/worktrees/IronClaude/issue-721 || exit 1
OUT=.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644
PK=.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131
PLAN=$PK/TASK-WF-designSpec-20261128-231131.md
SPEC=$PK/source.md
CARD=$OUT/t1-card.md
MATRIX=$OUT/artifacts/coverage-matrix.json
ROOT=/home/coder/workspaces/worktrees/IronClaude/issue-721

sect() { awk -v h="$2" '$0=="## "h{p=1;print;next} /^## /{p=0} p' "$1"; }
hunk() { # file start end
  printf '### %s:%s-%s\n\n```text\n' "$1" "$2" "$3"; sed -n "${2},${3}p" "$1"; printf '```\n\n'; }
slice() { # jq filter on rows
  echo '| Requirement | Scope | Spec citation | Best plan item | Ratio | Status | Quote |'
  echo '|---|---|---|---|---|---|---|'
  jq -r "$1"' | "| \(.requirement_id) | \(.scope) | \(.citation|sub("^.*/";"")) | \(.best_item) | \(.best_ratio) | \(if (.matched_task_ids|length)>0 then "matched (containment)" else "unmapped" end) | \(.quote|gsub("\\|";"\\\\|")) |"' "$MATRIX"; }

common() { # n persona model_class output_card
cat <<EOF
# Reviewer brief $1 (persona: $2, model class: $3)

You are reviewer $1 of the Tier 2 ensemble for a UC-1 (pre-execution) review. You are read-only: you return your card as your final reply and write nothing; the orchestrator saves it to \`$ROOT/$OUT/reviewer-cards/reviewer-$1-card.md\`.

What is reviewed: the plan \`$ROOT/$PLAN\` (14 tasks, phase P0 only) against its driving spec \`$ROOT/$SPEC\` (design for issue 721; phases P0 to P3). Both files are on disk; Read them in full as needed. The plan defers phases P1 to P3 on purpose (plan line 19); judge P1 to P3 content only for whether the plan's statement of the deferral is sound, not as a missing deliverable.

Independence: do not assume the Tier 1 card below is right. Verify each claim of it by Reading the cited lines, then look for defects it missed. Ground every finding at a \`path:line\` that you have Read. Rules for this job:
- Grade each finding by the Review severity rule in your agent file: start the description with \`Blocking (Decision):\`, \`Blocking (Missing):\`, \`Blocking (Safety):\`, \`Medium:\` or \`Note:\`, name the affected action for a Blocking grade, and say which limb applies. HIGH, MEDIUM and LOW labels are information only.
- Persona lens: $2.
- Defect classes worth checking in plans of this kind: an acceptance line that cannot fail or cannot be run as written; a field, flag or file that one task writes and no task reads (or the reverse); a task that needs a module or file that a later task creates; a global Constraint that a later task contradicts; a verification step that cannot see untracked files, tags or refs; a number or name in the plan that differs from the spec; a spec requirement for phase P0 that no task delivers.
- Reply format (Markdown, nothing else):
  1. \`# Reviewer $1 card\` with lines \`Persona: $2\`, \`Model class: $3\`, \`Plan: <path>\`, \`Spec: <path>\`.
  2. \`## Findings\`: a table with columns \`#\`, \`Grade\`, \`Location (path:line)\`, \`What is wrong and the affected action\`, \`Evidence (path:line, quoted)\`, \`Fix\`. Escape any pipe character inside a cell as \`\\|\`.
  3. \`## Coverage verdict\`: for the spec items in your coverage slice, one line each for those you disagree with the matrix on (matched in the matrix but not delivered, or unmapped in the matrix but delivered in substance), with the plan line that proves it.
  4. \`## Confirmed T1 findings\`: for each of F1 to F7 of the T1 card, one line: confirmed, confirmed with a changed grade (say which), or not confirmed (say why).
  5. \`## Notes\`: anything you could not verify and why.
EOF
}

# ---------- reviewer 1: analyzer ----------
{
  common 1 analyzer haiku
  echo
  echo '## T1 card excerpt'
  echo
  sect "$CARD" "Findings and risks" | tail -n +2
  echo
  echo '## Grounding hunks'
  echo
  echo "codegraph run state: index_state=unlisted checked_at=2026-11-28T23:12:37Z worktree_root=$ROOT projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)"
  echo
  hunk "$PLAN" 17 27
  hunk "$PLAN" 52 61
  hunk "$PLAN" 63 72
  hunk "$PLAN" 76 85
  hunk "$PLAN" 100 109
  hunk "$PLAN" 121 129
  hunk "$PLAN" 133 142
  hunk "$PLAN" 144 154
  hunk "$PLAN" 180 191
  hunk "$SPEC" 61 67
  hunk "$SPEC" 195 211
  printf 'Observed state used by finding F1 (the orchestrator ran these read-only commands; you cannot): HEAD and origin/integration are both 44e877319; `git diff --name-only origin/integration` lists 0 files; `git status --porcelain=v1` lists four untracked folders (`.dev/brainstorms/...`, `.dev/issues/721/`, `.dev/reflect/...`, `.dev/tasks/to-do/TASK-WF-designSpec-20261128-231131/`).\n\n'
  echo '## Coverage slice'
  echo
  slice '.matrix[] | select(.scope=="P0")'
} > "$OUT/reviewer-briefs/reviewer-1.md"

# ---------- reviewer 2: qa ----------
{
  common 2 qa opus
  echo
  echo "Extra instruction for the qa persona: Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Walk every row marked unmapped, and every row marked matched whose scope is P1, P2 or P3 (a word overlap is not delivered work)."
  echo
  echo '## T1 card excerpt'
  echo
  sect "$CARD" "Coverage and acceptance" | tail -n +2
  echo
  echo '## Grounding hunks'
  echo
  echo "codegraph run state: index_state=unlisted checked_at=2026-11-28T23:12:37Z worktree_root=$ROOT projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)"
  echo
  printf '### %s:1-%s\n\n````markdown\n' "$SPEC" "$(wc -l < "$SPEC")"
  cat "$SPEC"
  printf '````\n\n'
  hunk "$PLAN" 17 27
  hunk "$PLAN" 180 191
  echo '## Coverage slice'
  echo
  slice '.matrix[]'
} > "$OUT/reviewer-briefs/reviewer-2.md"

wc -c "$OUT"/reviewer-briefs/*.md
grep -c '^## ' "$OUT"/reviewer-briefs/reviewer-1.md "$OUT"/reviewer-briefs/reviewer-2.md
