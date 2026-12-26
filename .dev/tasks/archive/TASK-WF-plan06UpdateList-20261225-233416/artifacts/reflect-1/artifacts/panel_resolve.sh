#!/usr/bin/env bash
# Panel step 1 for this review run: save the check outputs, resolve the reviewers and freeze the manifest.
# usage: bash panel_resolve.sh   (run from the checkout root)
set -u -o pipefail
P=.dev/tasks/to-do/TASK-WF-plan06UpdateList-20261225-233416
O=$P/artifacts/reflect-1
RUN=reflect-pre-plan06UpdateList-1
bash "$O/artifacts/checks.sh" > "$O/artifacts/checks.out" 2>&1
bash "$O/artifacts/checks2.sh" > "$O/artifacts/checks2.out" 2>&1
uv run superclaude review panel resolve --template @wonsol --run-id "$RUN" --kind first \
  --env anthropic-only --strict-distinct > "$O/panel/resolution.json" || { echo "resolve failed"; exit 1; }
cat "$O/panel/resolution.json"
t=$(uv run --no-project python -c 'import json,sys; print(json.load(open(sys.argv[1]))["template_sha256"])' "$O/panel/resolution.json")
s=$(uv run --no-project python -c 'import json,sys; print(json.load(open(sys.argv[1]))["tiers_sha256"])' "$O/panel/resolution.json")
n=$(uv run --no-project python -c 'import json,sys; print(len(json.load(open(sys.argv[1]))["reviewers"]))' "$O/panel/resolution.json")
b=$(sha256sum "$HOME/.claude/skills/sc-reflect-protocol/refs/reviewer-spec.md" | cut -d' ' -f1)
uv run superclaude review manifest init --out "$O" --run-id "$RUN" \
  --snapshot "$O/artifacts/input-snapshot.yaml" --template-sha256 "$t" --tiers-sha256 "$s" \
  --brief-template-sha256 "$b" --schema-id review-panel/1 --schema-id findings-v2 \
  --t2-engine-requested panel --t2-engine-effective panel || { echo "init failed"; exit 1; }
printf '{"reviewers_requested": %s, "reviewers_resolved": %s}\n' "$n" "$n" > "$O/panel/resolved-payload.json"
uv run superclaude review manifest advance --out "$O" --stage resolved --payload "$O/panel/resolved-payload.json"
