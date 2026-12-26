#!/usr/bin/env bash
# Content digest of the checkout (workflow skill, remediation ref section 3). usage: digest.sh <root>
R="$1"
(git -C "$R" ls-files -z --cached --others --exclude-standard | (cd "$R" && xargs -0 sha256sum 2>/dev/null); git -C "$R" submodule foreach --quiet --recursive 'git rev-parse HEAD; git diff HEAD | sha256sum') | sha256sum
