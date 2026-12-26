#!/usr/bin/env bash
# Wave 4 close and Wave 5 of the reflect run: stage advances, drift check, kept clusters, publication, metrics.
set -u -o pipefail
cd /home/coder/workspaces/worktrees/IronClaude/issue-1418 || exit 1
O=.dev/reflect/pre-issueSummary-20261226013500
step() { echo "== $1"; shift; "$@"; rc=$?; echo "rc=$rc"; [ "$rc" -eq 0 ] || exit "$rc"; }
step debated superclaude review manifest advance --out "$O" --stage debated
step drift uv run --no-project python -I "$O/artifacts/wave0_1b.py" "$O" --check
step kept superclaude review cluster "$O/panel/cards" --snapshot "$O/artifacts/input-snapshot.yaml" --out "$O" --kept "$O/panel/kept-ids.txt"
step validated superclaude review manifest advance --out "$O" --stage validated
step draft cp "$O/artifacts/report-draft-src.md" "$O/REPORT.md.draft"
step make uv run --no-project python -I "$O/artifacts/make_wave5.py"
step writers uv run --no-project python -I "$O/artifacts/wave5_write.py" "$O"
step published superclaude review manifest advance --out "$O" --stage published --report-draft "$O/REPORT.md.draft"
step metrics uv run --no-project python -I "$O/artifacts/wave5_write.py" "$O" --runs
step yamlcheck uv run --no-project --with pyyaml python -I -c "import yaml,sys; d=yaml.safe_load(open(sys.argv[1])); print(d['status'], d['finding_counts'], d['telemetry']['reviewers_requested'])" "$O/return-contract.yaml"
ls "$O"
