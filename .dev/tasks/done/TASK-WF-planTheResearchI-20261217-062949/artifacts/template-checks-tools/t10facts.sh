#!/bin/bash
# Task 10: record the facts of the recommended copy and of the diff in one file, and keep the scripts in the package.
set -u -o pipefail
W=$(ls -d /tmp/t10-recommended.* | head -1)
HERE=$(cd "$(dirname "$0")" && pwd)  # <package>/artifacts/template-checks-tools
cd "$(git -C "$HERE" rev-parse --show-toplevel)" || exit 1
PK=$(realpath --relative-to=. "$HERE/../..")
ART=$PK/artifacts
T=.github/PULL_REQUEST_TEMPLATE.md
C=$W/PULL_REQUEST_TEMPLATE.md
OUT=$ART/template-checks-tools/build-facts.txt
{
  echo "copy file: system temp directory (removed after the run), name PULL_REQUEST_TEMPLATE.md"
  echo "mode incumbent: $(stat -c %a $T)  mode copy: $(stat -c %a $C)"
  echo "last byte incumbent: $(tail -c1 $T | xxd -p)  last byte copy: $(tail -c1 $C | xxd -p)"
  echo "lines incumbent: $(wc -l < $T)  lines copy: $(wc -l < $C)"
  echo "marker lines left in copy: $(grep -c 'TEMPLATE TEXT BEGINS' $C)"
  echo "numstat (added deleted): $(git diff --no-index --numstat $T $C | cut -f1,2)"
  echo "hunks in the saved diff: $(grep -c '^@@' $ART/recommended-template.diff)"
  echo "files named in the saved diff: $(grep -c '^diff --git' $ART/recommended-template.diff)"
  echo "temp path left in the saved diff: $(grep -c 't10-recommended' $ART/recommended-template.diff)"
  echo "checkbox lines incumbent: $(grep -cE '^- \[ \]' $T)  copy: $(grep -cE '^- \[ \]' $C)"
  echo "checklist group headings copy: $(grep -cE '^### (Git Workflow|Code Quality|Security|Documentation)$' $C)"
  echo "repository template changed: $(git diff --stat -- $T | wc -l) diff lines"
  echo "changes outside .dev (git status --short): $(git status --short | grep -v ' \.dev/' | wc -l)"
  echo "saved diff size in bytes: $(wc -c < $ART/recommended-template.diff)"
} > $OUT
cat $OUT
cp /tmp/reflect-961/t10build.sh /tmp/reflect-961/t10check.sh /tmp/reflect-961/t10verify.sh /tmp/reflect-961/t10facts.sh $ART/template-checks-tools/
ls $ART/template-checks-tools
