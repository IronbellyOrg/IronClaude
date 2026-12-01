#!/usr/bin/env bash
# Issue 916, second part: which callers pass a per-call `model` for one of the 12 agents moved to claude-gw-tier1b.
# A per-call model beats the agent's frontmatter, so such a caller defeats the new line.
# Method: plain-text match of each agent name in the five trees, keep a hit when the word "model" appears
# within 3 lines of it. Read-only. Run it with its path from any folder, for example from the checkout
# root: bash .dev/issues/916/sweep-callers-tiers.sh. It first moves to its own folder, then to the checkout root.
set -u -o pipefail
cd "$(dirname "${BASH_SOURCE[0]}")" && cd "$(git rev-parse --show-toplevel)" || exit 1
names="audit-analyzer audit-comparator audit-consolidator audit-scanner audit-validator confidence-calibrator eval-docs-loader eval-run-reporter evidence-validator reflect-reviewer reuse-auditor workflow-reviser"
trees="src/superclaude/skills src/superclaude/commands src/superclaude/cli plugins/superclaude/skills plugins/superclaude/commands"
for n in $names; do
  echo "== $n"
  total=0
  near=0
  # shellcheck disable=SC2086
  while IFS=: read -r file line _; do
    [ -n "$file" ] || continue
    total=$((total + 1))
    lo=$((line > 3 ? line - 3 : 1))
    if sed -n "${lo},$((line + 3))p" "$file" | grep -qiE '\bmodel\b|"model"|model:'; then
      near=$((near + 1))
      echo "  ${file}:${line}: $(sed -n "${line}p" "$file" | cut -c1-150)"
    fi
  done < <(grep -rnF --include='*.md' --include='*.py' --include='*.json' --include='*.yaml' --include='*.yml' --include='*.sh' -- "$n" $trees 2>/dev/null)
  echo "  -- name hits: $total, within 3 lines of 'model': $near"
done
