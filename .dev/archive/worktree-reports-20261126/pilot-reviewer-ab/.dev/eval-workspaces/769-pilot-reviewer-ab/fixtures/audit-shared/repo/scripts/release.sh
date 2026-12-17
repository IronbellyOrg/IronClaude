#!/usr/bin/env bash
# Tag the current branch and open the release pull request.
set -euo pipefail

VERSION="${1:?usage: release.sh <version>}"
BRANCH="release/${VERSION}"

git checkout -b "${BRANCH}"
git tag "v${VERSION}"
git push origin "${BRANCH}" --tags
gh pr create --base integration --head "${BRANCH}" --title "Release ${VERSION}" --body "Release ${VERSION}"
