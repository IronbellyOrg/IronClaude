#!/usr/bin/env bash
# Rebuild the docs and open a pull request with the result.
set -euo pipefail

source "$(dirname "$0")/lib/common.sh"

VERSION="${1:?usage: release-docs.sh <version>}"
BRANCH="docs/${VERSION}"

git checkout -b "${BRANCH}"
make -C docs html
git add docs/build
git commit -m "docs: rebuild for ${VERSION}"
git push origin "${BRANCH}"
gh pr create --repo IronbellyOrg/IronClaude --base integration --head "${BRANCH}" --title "Docs ${VERSION}" --body "Docs rebuild"
