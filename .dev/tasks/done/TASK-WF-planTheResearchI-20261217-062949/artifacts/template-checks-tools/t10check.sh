#!/bin/bash
# Task 10: rewrite the path lines of the raw diff, save it into the package, run the apply check from the repository root, record the output.
set -u -o pipefail
W=$(ls -d /tmp/t10-recommended.* | head -1)
HERE=$(cd "$(dirname "$0")" && pwd)  # <package>/artifacts/template-checks-tools
cd "$(git -C "$HERE" rev-parse --show-toplevel)" || exit 1
PK=$(realpath --relative-to=. "$HERE/../..")
ART=$PK/artifacts
T=.github/PULL_REQUEST_TEMPLATE.md
WP=${W#/}/PULL_REQUEST_TEMPLATE.md
sed -e "s|^diff --git $T $WP\$|diff --git $T $T|" -e "s|^+++ $WP\$|+++ $T|" $W/raw.diff > $ART/recommended-template.diff
echo "lines containing the temp path after rewrite: $(grep -c "t10-recommended" $ART/recommended-template.diff)"
head -4 $ART/recommended-template.diff
echo "--- check, run from $(pwd), package path $PWD/$ART/recommended-template.diff"
git apply --check -p0 -v "$PWD/$ART/recommended-template.diff" > $ART/apply-check-output.txt 2>&1
RC=$?
echo "exit: $RC" | tee -a $ART/apply-check-output.txt
cat $ART/apply-check-output.txt
echo "Skipped patch lines: $(grep -c 'Skipped patch' $ART/apply-check-output.txt)"
echo "--- status outside .dev:"
git status --short | grep -v ' \.dev/' || echo "(none)"
echo "--- template file unchanged: $(git diff --stat -- $T | wc -l) diff lines"
exit $RC
