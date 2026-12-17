cd /home/coder/workspaces/worktrees/IronClaude/issue-916
names="backend-architect devops-architect frontend-architect performance-engineer python-expert quality-engineer refactoring-expert security-engineer system-architect business-panel-experts learning-guide requirements-analyst root-cause-analyst self-review socratic-mentor technical-writer debate-orchestrator merge-executor pm-agent repo-index implement-retry-adviser troubleshoot-analyst deep-research deep-research-agent rf-analyst rf-assembler rf-qa-qualitative rf-qa rf-task-builder rf-task-executor rf-task-researcher rf-team-lead"
for n in $names; do
  hits=$(grep -rnE "(subagent_type|agent)[^a-z-]{0,12}[\`\"']?$n[\`\"']?([^a-z-]|$)" src/superclaude/skills src/superclaude/commands --include=*.md 2>/dev/null | grep -v "^src/superclaude/skills/ccsession-tag" || true)
  mh=$(printf '%s\n' "$hits" | grep -iE "model" || true)
  c=$(printf '%s' "$hits" | grep -c . || true)
  echo "== $n: spawn-like hits=$c; hits mentioning model:"
  [ -n "$mh" ] && printf '%s\n' "$mh" | cut -c1-200
done
