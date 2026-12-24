#!/usr/bin/env bash
# Issue 1420, trial S-08 as a pair. The change is already in 668d9cc01, so it is measured in reverse:
# before = 668d9cc01 with S-08 taken out (temporary branch trial/S-08), after = 668d9cc01 as it is.
# Nothing is merged; the temporary branch is deleted after the pair. Run it after run-trials.sh is done,
# from your own clean checkout of IronbellyOrg/IronClaude:
#   bash run-s08.sh
set -euo pipefail

REPO=IronbellyOrg/IronClaude
BASE=668d9cc0135317b426874d18ded31e0902937fba
# Paths come from this script's own place. The patch is copied out first, because the checkout is
# switched to BASE below; results go to .dev/issues/1420/trials of the checkout that holds the script.
HERE=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
ROOT=$(cd "$HERE/../../../../../.." && pwd)
OUT=$ROOT/.dev/issues/1420/trials
PATCH=$(mktemp)
trap 'rm -f "$PATCH"' EXIT
cp "$HERE/../trials/S-08.patch" "$PATCH"
s=S-08
branch=trial/$s

[ -z "$(git status --porcelain --untracked-files=no)" ] || { echo "this checkout has uncommitted changes"; exit 1; }
git fetch -q origin
[ "$(git ls-remote origin refs/heads/measure/ci-1420 | cut -f1)" = "$BASE" ] || { echo "measure/ci-1420 is not at $BASE"; exit 1; }
[ -z "$(git ls-remote origin "refs/heads/$branch")" ] || { echo "$branch already exists on origin: delete it first"; exit 1; }
[ ! -e "$OUT/$s" ] || { echo "$OUT/$s already exists: move it away first"; exit 1; }
start=$(git symbolic-ref -q --short HEAD || git rev-parse HEAD)

newest() { gh run list --repo "$REPO" --workflow ci-trial.yml --branch "$1" --limit 1 --json databaseId -q '.[0].databaseId // 0'; }

dispatch() { # <ref> <arm>; prints the new run id
    local before id
    before=$(newest "$1")
    gh workflow run ci-trial.yml --repo "$REPO" --ref "$1" -f strategy="$s" -f arm="$2" -f manifest="tests/ci_support/trials/$s.txt" >&2
    for _ in $(seq 60); do
        sleep 5
        id=$(newest "$1")
        if [ "$id" != "$before" ]; then echo "$id"; return 0; fi
    done
    echo "no new run appeared on $1" >&2
    return 1
}

collect() { # <arm> <run id>
    local dir=$OUT/$s/$1
    mkdir -p "$dir"
    gh run watch "$2" --repo "$REPO" >/dev/null || true
    gh run view "$2" --repo "$REPO" --json databaseId,headSha,conclusion,jobs > "$dir/run.json"
    gh run download "$2" --repo "$REPO" --dir "$dir" || echo "no record for $s $1 (run $2)"
}

git switch -q -c "$branch" "$BASE"
git apply -R --index "$PATCH"
uv run python scripts/ci_selection.py trials --verify >/dev/null
git commit -q -m "trial $s taken out, never merged"
git push -q origin "$branch"
before_id=$(dispatch "$branch" baseline)
after_id=$(dispatch measure/ci-1420 candidate)
echo "$s: before run $before_id (without S-08), after run $after_id (with it)"
collect baseline "$before_id"
collect candidate "$after_id"
git checkout -q "$start"
git branch -qD "$branch"
git push -q origin --delete "$branch"
echo "done: results are in $OUT/$s"
