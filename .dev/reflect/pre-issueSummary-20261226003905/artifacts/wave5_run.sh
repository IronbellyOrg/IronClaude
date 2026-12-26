#!/usr/bin/env bash
# Wave 5 of the reflect run: kept clusters, stage advances, publication, metrics.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
O=.dev/reflect/pre-issueSummary-20261226003905
step() { echo "== $1"; shift; "$@"; rc=$?; echo "rc=$rc"; [ "$rc" -eq 0 ] || exit "$rc"; }
step kept superclaude review cluster "$O/panel/cards" --snapshot "$O/artifacts/input-snapshot.yaml" --out "$O" --kept "$O/panel/kept-ids.txt"
step validated superclaude review manifest advance --out "$O" --stage validated
step draft cp "$O/artifacts/report-draft-src.md" "$O/REPORT.md.draft"
step writers uv run --no-project python -I "$O/artifacts/wave5_write.py" "$O"
step published superclaude review manifest advance --out "$O" --stage published --report-draft "$O/REPORT.md.draft"
step metrics uv run --no-project python -I "$O/artifacts/wave5_write.py" "$O" --runs
step yamlcheck uv run --no-project --with pyyaml python -I -c "import yaml,sys; d=yaml.safe_load(open(sys.argv[1])); print(d['status'], d['finding_counts'], d['telemetry']['reviewers_requested'])" "$O/return-contract.yaml"
ls "$O"
