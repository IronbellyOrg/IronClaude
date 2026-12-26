#!/usr/bin/env bash
# Task 1: read-only fetch of the plugin at tag v2.10.6 into a new temporary folder outside this checkout.
# Nothing fetched is executed, installed or copied into this repository. Prints the folder.
set -u -o pipefail
url=https://github.com/Lum1104/Understand-Anything.git
want=526d0b2a29bb4d63855e4f11e1bb2d9f6d219370
echo "== ls-remote tag"
git ls-remote "$url" refs/tags/v2.10.6 'refs/tags/v2.10.6^{}'
echo "== newest tags"
git ls-remote --tags --refs --sort=-v:refname "$url" | head -8
dir=$(mktemp -d /tmp/ua-review.XXXXXXXX) || exit 1
git -c init.defaultBranch=main init -q "$dir"
git -C "$dir" -c core.hooksPath=/dev/null fetch -q --depth 1 "$url" "$want" || exit 1
git -C "$dir" -c core.hooksPath=/dev/null -c advice.detachedHead=false checkout -q FETCH_HEAD || exit 1
echo "== fetched"
git -C "$dir" rev-parse HEAD
echo "folder: $dir"
