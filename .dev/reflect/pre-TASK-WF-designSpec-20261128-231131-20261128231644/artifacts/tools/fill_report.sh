#!/usr/bin/env bash
# Fill the validator-dependent counts of REPORT.md.
cd /home/coder/workspaces/worktrees/IronClaude/issue-721 || exit 1
F=.dev/reflect/pre-TASK-WF-designSpec-20261128-231131-20261128231644/REPORT.md
sed -i -e 's/@@STATUS@@/partial/' -e 's/@@CITATIONS_TOTAL@@/179/g' -e 's/@@CITATIONS_REVALIDATED@@/178/g' \
  -e 's/@@CITATIONS_DROPPED@@/2/g' -e 's/@@CITATIONS_EXTRAPOLATED@@/2/' -e 's/@@CITATIONS_INFERRED@@/0/g' \
  -e 's/@@INFERRED_FRACTION@@/0.00/' "$F"
grep -c '@@' "$F"
