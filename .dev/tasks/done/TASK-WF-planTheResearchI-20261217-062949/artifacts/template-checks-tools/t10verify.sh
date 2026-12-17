#!/bin/bash
# Task 10: run the re-stated consumer assertions on the recommended copy and on the incumbent; apply the diff to a scratch copy of the incumbent and compare bytes.
set -u -o pipefail
W=$(ls -d /tmp/t10-recommended.* | head -1)
HERE=$(cd "$(dirname "$0")" && pwd)  # <package>/artifacts/template-checks-tools
cd "$(git -C "$HERE" rev-parse --show-toplevel)" || exit 1
PK=$(realpath --relative-to=. "$HERE/../..")
ART=$PK/artifacts
OUT=$ART/template-checks-tools/consumer-assertions-output.txt
{
  echo "== recommended copy (variant C template text) =="
  uv run python $ART/template-checks-tools/consumer_assertions.py $W/PULL_REQUEST_TEMPLATE.md
  echo "== incumbent (.github/PULL_REQUEST_TEMPLATE.md at the working tree) =="
  uv run python $ART/template-checks-tools/consumer_assertions.py .github/PULL_REQUEST_TEMPLATE.md
} > $OUT 2>&1
echo "script exit: $?"
cat $OUT
S=$(mktemp -d /tmp/t10-scratch.XXXXXXXX)
mkdir -p $S/.github
cp .github/PULL_REQUEST_TEMPLATE.md $S/.github/PULL_REQUEST_TEMPLATE.md
D="$PWD/$ART/recommended-template.diff"
( cd $S && git apply -p0 -v "$D" ) 2>&1 | tail -3
cmp $S/.github/PULL_REQUEST_TEMPLATE.md $W/PULL_REQUEST_TEMPLATE.md && echo "SCRATCH APPLY == RECOMMENDED COPY (byte for byte)"
echo "diff sha256: $(sha256sum $ART/recommended-template.diff | cut -c1-16)  size: $(wc -c < $ART/recommended-template.diff)"
echo "changes outside .dev (git status --short): $(git status --short | grep -v ' \.dev/' | wc -l)"
rm -rf $S
