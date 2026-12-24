#!/usr/bin/env bash
# Issue 1420: measure each trial as a pair of "CI trial" runs on its own batch.
# Before: commit 668d9cc01 (branch measure/ci-1420). After: the same commit plus the trial patch.
# Nothing here is merged; S-03 to S-07 are only measured. Each trial branch is deleted after its pair.
#
# Run from your own clean checkout of IronbellyOrg/IronClaude, never from a worker's folder:
#   bash run-trials.sh              # all eight
#   bash run-trials.sh S-03 S-04    # only these
set -euo pipefail

REPO=IronbellyOrg/IronClaude
BASE=668d9cc0135317b426874d18ded31e0902937fba
# Paths come from this script's own place. The patches are copied out first, because the checkout is
# switched to BASE below; results go to .dev/issues/1420/trials of the checkout that holds the script.
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "$HERE/../../../../../.." && pwd)
OUT=$ROOT/.dev/issues/1420/trials
PATCHES=$(mktemp -d)
trap 'rm -rf "$PATCHES"' EXIT
cp "$HERE"/../trials/*.patch "$PATCHES"/
# The S-04.patch that ran is over 1,000 lines: it is rebuilt from the older one and a small difference.
patch -s "$PATCHES/S-04.patch" "$HERE/../trials/S-04-refresh.diff"

trials=("$@")
[ ${#trials[@]} -gt 0 ] || trials=(S-01 S-03 S-04 S-05 S-06 S-07 S-09 S-10)

[ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "this checkout has uncommitted changes"; exit 1; }
git fetch -q origin
[ "$(git ls-remote origin refs/heads/measure/ci-1420 | cut -f1)" = "$BASE" ] || { echo "measure/ci-1420 is not at $BASE"; exit 1; }
start=$(git symbolic-ref -q --short HEAD || git rev-parse HEAD)

newest() { gh run list --repo "$REPO" --workflow ci-trial.yml --branch "$1" --limit 1 --json databaseId -q '.[0].databaseId // 0'; }

dispatch() { # <ref> <strategy> <arm>; prints the new run id
    local before id
    before=$(newest "$1")
    gh workflow run ci-trial.yml --repo "$REPO" --ref "$1" -f strategy="$2" -f arm="$3" -f manifest="tests/ci_support/trials/$2.txt" >&2
    for _ in $(seq 60); do
        sleep 5
        id=$(newest "$1")
        if [ "$id" != "$before" ]; then echo "$id"; return 0; fi
    done
    echo "no new run appeared on $1" >&2
    return 1
}

collect() { # <strategy> <arm> <run id>
    local dir=$OUT/$1/$2
    mkdir -p "$dir"
    gh run watch "$3" --repo "$REPO" >/dev/null || true
    gh run view "$3" --repo "$REPO" --json databaseId,headSha,conclusion,jobs > "$dir/run.json"
    gh run download "$3" --repo "$REPO" --dir "$dir" || echo "no record for $1 $2 (run $3)"
}

for s in "${trials[@]}"; do
    branch=trial/$s
    [ -z "$(git ls-remote origin "refs/heads/$branch")" ] || { echo "$branch already exists on origin: delete it first"; exit 1; }
    [ ! -e "$OUT/$s" ] || { echo "$OUT/$s already exists: move it away first"; exit 1; }
    git switch -q -c "$branch" "$BASE"
    git apply --index "$PATCHES/$s.patch"
    uv run python scripts/ci_selection.py trials --verify >/dev/null
    git commit -q -m "trial $s, never merged"
    git push -q origin "$branch"
    before_id=$(dispatch measure/ci-1420 "$s" baseline)
    after_id=$(dispatch "$branch" "$s" candidate)
    echo "$s: before run $before_id, after run $after_id"
    collect "$s" baseline "$before_id"
    collect "$s" candidate "$after_id"
    git checkout -q "$start"
    git branch -qD "$branch"
    git push -q origin --delete "$branch"
done
echo "done: results are in $OUT"
