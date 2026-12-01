#!/usr/bin/env bash
# Assemble the two self-contained reviewer briefs of the second Tier 2 wave (UC-1).
set -u
cd /home/coder/workspaces/worktrees/IronClaude/issue-721 || exit 1
OUT=$(cat /tmp/out2.txt)
ID=TASK-WF-designSpecR1-20261129-002528
PK=.dev/tasks/to-do/$ID
PLAN=$PK/$ID.md
SPEC=$PK/source.md
CARD=$OUT/t1-card.md
MATRIX=$OUT/artifacts/coverage-matrix.json
ROOT=/home/coder/workspaces/worktrees/IronClaude/issue-721
FIRST=.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md

sect() { awk -v h="## $2" '$0==h{p=1;print;next} /^## /{p=0} p' "$1"; }
hunk() { printf '### %s:%s-%s\n\n```text\n' "$1" "$2" "$3"; sed -n "${2},${3}p" "$1"; printf '```\n\n'; }
slice() {
  echo '| Requirement | Scope | Spec citation | Best plan item | Ratio | Status | Quote |'
  echo '|---|---|---|---|---|---|---|'
  jq -r "$1"' | "| \(.requirement_id) | \(.scope) | \(.citation|sub("^.*/";"")) | \(.best_item) | \(.best_ratio) | \(if (.matched_task_ids|length)>0 then "matched (containment)" else "unmapped" end) | \(.quote|gsub("\\|";"\\\\|")) |"' "$MATRIX"; }

common() {
cat <<EOF
# Reviewer brief $1 (persona: $2, model class: $3)

You are reviewer $1 of the Tier 2 ensemble for a UC-1 (pre-execution) review. You are read-only: you return your card as your final reply and write nothing; the orchestrator saves it to \`$ROOT/$OUT/reviewer-cards/reviewer-$1-card.md\`.

What is reviewed: the plan \`$ROOT/$PLAN\` (14 tasks, phase P0 only) against its driving spec \`$ROOT/$SPEC\` (the design for issue 721 in sections 1 to 11, plus section 12, the revision list). Both files are on disk; Read them in full as needed. The plan defers phases P1 to P3 on purpose (plan line 19); judge P1 to P3 content only for whether the statement of the deferral is sound, not as a missing deliverable.

This plan REPLACES an earlier plan whose review (\`$ROOT/$FIRST\`) found 9 Blocking, 9 Medium and 6 HIGH invariant findings; section 12 of the spec lists them. Check that each Blocking finding of section 12.1 is fixed in the plan text, that the findings of section 12.2 are not repeated, and above all look for NEW defects that the repair introduced (a regenerated plan often fixes the listed findings and reintroduces the same classes elsewhere).

Independence: do not assume the Tier 1 card below is right. Verify each claim of it by Reading the cited lines, then look for defects it missed. Ground every finding at a \`path:line\` that you have Read. Rules for this job:
- Grade each finding by the Review severity rule in your agent file: start the description with \`Blocking (Decision):\`, \`Blocking (Missing):\`, \`Blocking (Safety):\`, \`Medium:\` or \`Note:\`, name the affected action for a Blocking grade, and say which limb applies. HIGH, MEDIUM and LOW labels are information only.
- Persona lens: $2.
- Defect classes worth checking in plans of this kind: an acceptance line that cannot fail or cannot be run as written; a field, flag or file that one task writes and no task reads (or the reverse); a task that needs a module, file or value that a later task creates; a global Constraint that a later task contradicts; a verification step that cannot see untracked files, tags or refs, or that fails on state that already existed; a number, name or line in the plan that differs from the spec; a spec requirement for phase P0 that no task delivers; an owner value fixed by an acceptance line.
- Reply format (Markdown, nothing else). Keep the whole reply under 3500 characters if you can, because a longer reply is cut off by the harness: use short cells and repository-relative paths, no repeated absolute prefixes, and put detail in the Evidence cell only where needed.
  1. \`# Reviewer $1 card\` with lines \`Persona: $2\`, \`Model class: $3\`.
  2. \`## Findings\`: a table with columns \`#\`, \`Grade\`, \`Location (path:line)\`, \`What is wrong and the affected action\`, \`Evidence (path:line, quoted)\`, \`Fix\`. Escape any pipe character inside a cell as \`\\|\`.
  3. \`## Coverage verdict\`: for the spec items in your coverage slice, one line each for those you disagree with the matrix on, with the plan line that proves it.
  4. \`## Confirmed T1 findings\`: one line each for G1 to G5 of the T1 card (confirmed, changed grade, or not confirmed with the reason).
  5. \`## Notes\`: anything you could not verify and why.
EOF
}

{
  common 1 analyzer haiku
  echo; echo '## T1 card excerpt'; echo
  sect "$CARD" "Findings and risks" | tail -n +2
  echo; echo '## Grounding hunks'; echo
  echo "codegraph run state: index_state=unlisted checked_at=2026-11-29T00:25:28Z worktree_root=$ROOT projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)"
  echo
  hunk "$PLAN" 17 29; hunk "$PLAN" 33 42; hunk "$PLAN" 56 76; hunk "$PLAN" 80 101
  hunk "$PLAN" 105 135; hunk "$PLAN" 151 162; hunk "$PLAN" 188 198
  hunk "$SPEC" 246 281
  echo '## Coverage slice'; echo
  slice '.matrix[] | select(.scope=="P0")'
} > "$OUT/reviewer-briefs/reviewer-1.md"

{
  common 2 qa opus
  echo
  echo "Extra instruction for the qa persona: Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Walk every row marked unmapped, and every row marked matched whose scope is P1, P2 or P3 (a word overlap is not delivered work)."
  echo; echo '## T1 card excerpt'; echo
  sect "$CARD" "Coverage and acceptance" | tail -n +2
  echo; echo '## Grounding hunks'; echo
  echo "codegraph run state: index_state=unlisted checked_at=2026-11-29T00:25:28Z worktree_root=$ROOT projectPath=not-used (codegraph unavailable; use Read, Grep and Glob only)"
  echo
  printf '### %s:1-%s\n\n````markdown\n' "$SPEC" "$(wc -l < "$SPEC")"
  cat "$SPEC"
  printf '````\n\n'
  hunk "$PLAN" 17 29; hunk "$PLAN" 188 198
  echo '## Coverage slice'; echo
  slice '.matrix[]'
} > "$OUT/reviewer-briefs/reviewer-2.md"
wc -c "$OUT"/reviewer-briefs/*.md
