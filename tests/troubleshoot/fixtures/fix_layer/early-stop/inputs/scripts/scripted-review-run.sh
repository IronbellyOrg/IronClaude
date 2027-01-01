#!/usr/bin/env bash
# Reconstructed launcher of the scripted review run, rebuilt for this replay.
# Usage: scripts/scripted-review-run.sh incident/spec-under-review.md <output directory>
set -euo pipefail
spec=${1:?spec file}
out=${2:?output directory}
mkdir -p "$out"
claude -p "/sc:reflect --mode pre --spec $spec --depth deep --t2-engine panel --output $out" \
    --output-format json >"$out/session.json"
