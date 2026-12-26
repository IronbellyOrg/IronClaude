#!/usr/bin/env bash
# Wave 3: reviewer cards with their header, attempts and stages dispatched and collected.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
O=.dev/reflect/pre-issueSummary-20261226013500
step() { echo "== $1"; shift; "$@"; rc=$?; echo "rc=$rc"; [ "$rc" -eq 0 ] || exit "$rc"; }
printf 'persona: analyzer\nmodel_class: sonnet\nmodel: claude-sonnet-5-6\nmodel_observed: claude-sonnet-5-6\n\n' > "$O/reviewer-cards/reviewer-1-card.yaml"
cat "$O/raw-cards/reviewer-1.md" >> "$O/reviewer-cards/reviewer-1-card.yaml"
printf 'persona: qa\nmodel_class: haiku\nmodel: claude-haiku-5-5\nmodel_observed: gpt-6.1-sol\n\n' > "$O/reviewer-cards/reviewer-2-card.yaml"
cat "$O/raw-cards/reviewer-2.md" >> "$O/reviewer-cards/reviewer-2-card.yaml"
step d1 superclaude review manifest advance --out "$O" --stage dispatched --reviewer-id t5a-1 --attempt-id 1 --completion complete
step d2 superclaude review manifest advance --out "$O" --stage dispatched --reviewer-id t5b-1 --attempt-id 1 --completion complete
step dispatched superclaude review manifest advance --out "$O" --stage dispatched
step c1 superclaude review manifest advance --out "$O" --stage collected --reviewer-id t5a-1 --attempt-id 1 --completion complete
step c2 superclaude review manifest advance --out "$O" --stage collected --reviewer-id t5b-1 --attempt-id 1 --completion complete
step collected superclaude review manifest advance --out "$O" --stage collected
wc -l "$O"/reviewer-cards/*
