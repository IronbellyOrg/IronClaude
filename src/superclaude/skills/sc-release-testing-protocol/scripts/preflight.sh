#!/bin/bash
# preflight.sh: every check of Wave 0 and of the prep check of Wave 1, in one call.
#
# Usage   : preflight.sh [--commit <sha>]     (run from the repository root)
# Output  : one stdout line, exit 0:
#   PREFLIGHT repo=<R> development=<role> staging=<role> release=<role> version=<V> commit=<40 hex> work=<dir>
#           or one line, exit 1:  REFUSE <token>: <what to do>
#           usage text on stderr only, exit 2
# Tokens  : no_origin upstream_origin (origin_repo), no_role gh_auth no_jq, not_on_development,
#           gh_failed, prep (the merged prep pull request is not ready: the RELEASE_PREP line follows).
# Contract: reads origin, the identity file of the branch roles, gh auth status, the version of
#           pyproject.toml, and runs release_prep.py propose and check --pr as the commit holds
#           it (prep_at in common.sh, a private detached checkout, never the working tree's copy).
#           It writes only the remote-tracking refs that git fetch --no-tags origin brings, the
#           temporary prep checkouts that prep_at removes again, and the private work folder,
#           which stays for the session to use and to remove at the end.
# Site    : works only in a checkout of the IronbellyOrg/IronClaude repository and on its Coder site.

set -u -o pipefail

SELF_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# shellcheck source=common.sh
. "$SELF_DIR/common.sh"
USAGE_LINES=('usage: preflight.sh [--commit <sha>]')
SUBCMD=preflight

# read_role <name> <variable>: the plain branch name of roles.<name>, else refuse no_role.
read_role() {
    local v
    v=$(git config -f "$TOP/.github/branch-roles.conf" --get "roles.$1" </dev/null 2>/dev/null) || v=""
    [[ "$v" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$v" != -* ]] && [[ "$v" != *..* ]] ||
        refuse no_role "roles.$1 is missing or is not a plain branch name in .github/branch-roles.conf: add it, then run again."
    printf -v "$2" '%s' "$v"
}

parse_flags "commit" "$@"
origin_repo
TOP=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || refuse gh_failed "this is not a git checkout"
read_role development DEV
read_role staging STG
read_role release REL
gh auth status </dev/null >/dev/null 2>&1 || refuse gh_auth "gh is not logged in: run gh auth login, then run again."
command -v jq >/dev/null 2>&1 || refuse no_jq "jq is not installed: install it, then run again."
git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"

C=""
BASE="origin/$DEV"
if [ -n "$COMMIT" ]; then
    C=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
    git merge-base --is-ancestor "$C" "origin/$DEV" </dev/null 2>/dev/null ||
        refuse not_on_development "${C:0:7} is not on the development branch ($DEV): pass a commit that a merged pull request put there."
    BASE=$C
fi
V=$(git show "$BASE:pyproject.toml" </dev/null 2>/dev/null | sed -n '/^version = "/{s/^version = "\([^"]*\)".*/\1/p;q}')
[ -n "$V" ] || refuse prep "pyproject.toml at ${BASE:0:12} has no version line."

# The prep pull request. With --commit it is the merged pull request into the development branch
# whose merge commit is that commit (so a merged fix pull request is checked too); otherwise propose finds it.
export PREP_WITH_GH=1
N=""
ARGS=(propose "$V")
if [ -n "$C" ]; then
    N=$(gh api "repos/$R/commits/$C/pulls" </dev/null 2>/dev/null |
        jq -r --arg b "$DEV" '[.[]? | select(.merged_at != null and .base.ref == $b)][0].number // empty' 2>/dev/null)
    [[ "$N" =~ ^[0-9]+$ ]] ||
        refuse prep "${C:0:7} is not the merge commit of a merged pull request into the development branch ($DEV)."
    ARGS+=(--pr "$N")
fi
line=$(prep_at "$BASE" "${ARGS[@]}")
case "$line" in
    "RELEASE_PREP PREP_PR_MERGED "*) N=$(sed -n 's/.* pr=\([0-9][0-9]*\).*/\1/p' <<<"$line") ;;
    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
esac
[[ "$N" =~ ^[0-9]+$ ]] || refuse prep "the prep line names no pull request: $(clip "$line")"

# The checker that runs is the copy in the merged prep commit.
M=$(gh pr view "$N" --repo "$R" --json mergeCommit </dev/null 2>/dev/null | jq -r '.mergeCommit.oid // empty' 2>/dev/null)
[[ "$M" =~ ^[0-9a-f]{40}$ ]] || refuse prep "cannot read the merge commit of pull request $N."
line=$(prep_at "$M" check "$V" --pr "$N")
case "$line" in
    "RELEASE_PREP PREP_MERGED "*) T=$(sed -n 's/.* commit=\([0-9a-f]\{40\}\).*/\1/p' <<<"$line") ;;
    *) refuse prep "$(clip "${line:-release_prep.py printed no result line}")" ;;
esac
[ -n "$C" ] || C=$T
[[ "$C" =~ ^[0-9a-f]{40}$ ]] || refuse prep "the prep check named no commit to test: $(clip "$line")"

WORK=$(mktemp -d "${TMPDIR:-/tmp}/release-testing.XXXXXXXX" 2>/dev/null) || refuse gh_failed "cannot make a temporary folder"
printf 'PREFLIGHT repo=%s development=%s staging=%s release=%s version=%s commit=%s work=%s\n' \
    "$R" "$DEV" "$STG" "$REL" "$V" "$C" "$WORK"
