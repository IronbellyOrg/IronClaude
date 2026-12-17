#!/bin/bash
# Task 10: build the recommended copy (variant C template text) under /tmp, make the diff, rewrite its path lines, check it.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-961 || exit 1
PK=.dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949
ART=$PK/artifacts
W=$(mktemp -d /tmp/t10-recommended.XXXXXXXX)
# template text of variant C = everything after the marker line
awk 'f;/^<!-- TEMPLATE TEXT BEGINS BELOW THIS LINE -->$/{f=1}' $ART/variants/variant-c-reviewer-first.md > $W/PULL_REQUEST_TEMPLATE.md
chmod --reference=.github/PULL_REQUEST_TEMPLATE.md $W/PULL_REQUEST_TEMPLATE.md
echo "copy dir: $W"
echo "mode incumbent: $(stat -c %a .github/PULL_REQUEST_TEMPLATE.md) copy: $(stat -c %a $W/PULL_REQUEST_TEMPLATE.md)"
echo "last byte incumbent: $(tail -c1 .github/PULL_REQUEST_TEMPLATE.md | xxd -p) copy: $(tail -c1 $W/PULL_REQUEST_TEMPLATE.md | xxd -p)"
echo "lines incumbent: $(wc -l < .github/PULL_REQUEST_TEMPLATE.md) copy: $(wc -l < $W/PULL_REQUEST_TEMPLATE.md)"
echo "marker lines left in copy: $(grep -c 'TEMPLATE TEXT BEGINS' $W/PULL_REQUEST_TEMPLATE.md)"
git diff --no-index --no-prefix .github/PULL_REQUEST_TEMPLATE.md $W/PULL_REQUEST_TEMPLATE.md > $W/raw.diff
echo "raw diff exit: $? (1 = differences)"
sed -n '1,6p' $W/raw.diff
