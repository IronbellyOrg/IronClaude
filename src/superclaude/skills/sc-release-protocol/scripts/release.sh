#!/bin/bash
# release.sh: the readers and the writers of /sc:release (state, open, before, merge, tag, wait, publish, back, close).
#
# Usage   : release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]
# Output  : one line per check, "CHECK <name> pass|fail|stop code=<CODE> key=value ...".
#           A stop or a fail exits 1; an act that is already done prints "CHECK already_final pass"
#           and exits 0. The script writes no file in the checkout. A bad subcommand, version or
#           flag prints the usage line only and exits 2.
# Wait    : `wait <X.Y.Z> --pr <n>` reads the pull request with branch-landed.sh until it is merged
#           or approved, and merges nothing. RELEASE_WAIT_SECONDS (default 60) is the pause between
#           reads, so a test can run the loop at once. The wait ends why=wait_timeout after
#           RELEASE_WAIT_MAX_SECONDS (default 86400), and why=wait_unreadable after 30 unreadable
#           reads in a row.
# Site    : this script works only in a checkout of the IronbellyOrg/IronClaude repository.
# Roles   : the three branch roles (development, staging, release) are read from
#           .github/branch-roles.conf; no branch name is typed here. The remote is the typed
#           word origin, and it must be the fork (stop ORIGIN, the first check of every run).
# Prep    : the prep checks of the record commit (version, changelog, tag, retire data, notes)
#           are not coded here: before, merge and tag run the scripts/release_prep.py that the
#           record commit holds (check --at, through uv, in a private detached checkout of it
#           that is removed again) and act on its last line.
# Record  : the record of the tested candidate is read through record.sh check (the
#           sc-release-testing-protocol skill; installed copy first, project copy second).
#
# Publish : `publish <X.Y.Z>` creates the GitHub release of the tag from the notes of the tag's
#           commit and the title of the tag message; it is a no-op when the release exists.
# Back    : `back <X.Y.Z>` makes the one pinned merge of the open merge-back pull request when it is
#           approved and its CI checks are clean (the same do_merge); an unapproved one stops REVIEW.
# Close   : `close <X.Y.Z>` fills templates/result.md, posts it once on the parent issue (a marker
#           comment says it was), reads it back, closes the open row issues as "not planned" and
#           then the parent with the tag link; each step reads what is left first, so it reruns.
#
# Writes: the script holds these writer functions: do_merge (the one pinned merge command),
# do_tag (create, compare, push, prove), do_release (create the GitHub release) and do_comment and
# do_close (the evidence comment and the issue closes); `open` also adds and removes its own temporary
# worktree, and so does each prep check (prep_check). Everything else is a read.

set -u -o pipefail

REPO="IronbellyOrg/IronClaude"
FORK_LC="ironbellyorg/ironclaude"
UPSTREAM_LC="superclaude-org"

SUB=""
VERSION=""
TITLE=""
KIND=""
PR_ARG=""
ROOT=""
DEV=""
STG=""
REL=""
RC_COMMIT=""
RC_VERSION=""
RC_PARENT=""
RC_WHY=""
ST_WORD=""  # what cmd_state found: the word, the pull request, its head and the merge commit
ST_PR=""
ST_HEAD=""
ST_MERGE=""
MP_NUM=""  # the merged pull request of the state key: number, merge commit, head
MP_COMMIT=""
MP_HEAD=""
MP_BY_MERGE=""  # set by a caller to find the merged pull request by its merge commit, not by the staging tip
MP_ANY_TIP=""  # set by `state` for NO_PR only: any merged pull request of this version, whatever the staging tip is
MP_RAW=""  # the merged list the last find_merged_pr read, so the by-version pass needs no second read
ST_UNTAGGED=""  # the untagged release merge `state` found in NO_PR (its commit, pull request and head)
ST_UNTAGGED_PR=""
ST_UNTAGGED_HEAD=""
TG_PARENT=""  # the parent issue number read from the end of the remote tag message
TG_TITLE=""  # the release title read from the start of the remote tag message
WORK_FILE=""  # the one private temporary file of a run, removed when the script ends

usage() {
    printf 'Usage: release.sh <state|open|before|merge|tag|wait|publish|back|close> <X.Y.Z> [--kind release|back] [--pr <n>]\n'
    exit 2
}

# The one table of check names and their stop codes (nine names, eight codes).
code_of() {
    case "$1" in
        origin | roles) printf 'ORIGIN' ;;
        record) printf 'RECORD' ;;
        ancestor) printf 'NOT_ANCESTOR' ;;
        prep) printf 'PREP' ;;
        review) printf 'REVIEW' ;;
        checks) printf 'CHECKS' ;;
        select) printf 'PR_SELECT' ;;
        shape) printf 'MERGE_SHAPE' ;;
        *) printf 'UNKNOWN_CHECK' ;;
    esac
}

emit() { # emit <name> <pass|fail> [key=value ...]
    local name=$1 status=$2
    shift 2
    printf 'CHECK %s %s' "$name" "$status"
    [ $# -eq 0 ] || printf ' %s' "$@"
    printf '\n'
}

pass() { # pass <name> [key=value ...]
    local name=$1
    shift
    emit "$name" pass "$@"
}

fail() { # fail <name> [key=value ...]: a failed read or git act, not a broken rule
    local name=$1
    shift
    emit "$name" fail "$@"
    exit 1
}

stop() { # stop <name> [key=value ...]: prints the code of the name and exits 1
    local name=$1
    shift
    printf 'CHECK %s stop code=%s' "$name" "$(code_of "$name")"
    [ $# -eq 0 ] || printf ' %s' "$@"
    printf '\n'
    [ "$name" != origin ] || printf 'release.sh works only in a checkout of the %s repository\n' "$REPO" >&2
    exit 1
}

already_final() {
    printf 'CHECK already_final pass\n'
    exit 0
}

# True when one remote URL is the fork (https, ssh or scp form), compared case-insensitively
# and anchored at both ends, so a longer owner or repository name never matches. The URL is
# never printed: it can carry a token.
is_fork_url() {
    local lc=${1,,}
    case "$lc" in
        https://github.com/"$FORK_LC" | https://github.com/"$FORK_LC".git | https://github.com/"$FORK_LC"/) return 0 ;;
        ssh://git@github.com/"$FORK_LC" | ssh://git@github.com/"$FORK_LC".git) return 0 ;;
        git@github.com:"$FORK_LC" | git@github.com:"$FORK_LC".git) return 0 ;;
    esac
    # https with credentials: https://<user>[:<token>]@github.com/<fork>[.git]
    [[ "$lc" =~ ^https://[^/@]+@github\.com/${FORK_LC}(\.git)?/?$ ]]
}

origin_ok() {
    local fetch push name url
    fetch=$(git remote get-url origin 2>/dev/null) || stop origin why=no_origin
    push=$(git remote get-url --push origin 2>/dev/null) || stop origin why=no_origin
    is_fork_url "$fetch" || stop origin why=fetch_url_not_fork
    is_fork_url "$push" || stop origin why=push_url_not_fork
    # A push to origin goes to every push URL it has, so each one must be the fork.
    while IFS= read -r url; do
        [ -z "$url" ] || is_fork_url "$url" || stop origin why=push_url_not_fork
    done < <(git remote get-url --push --all origin 2>/dev/null)
    while IFS= read -r name; do
        [ -n "$name" ] || continue
        while IFS= read -r url; do
            case "${url,,}" in
                *"$UPSTREAM_LC"*) stop origin why=upstream_remote "remote=$name" ;;
            esac
        done < <(git remote get-url --all "$name" 2>/dev/null; git remote get-url --push --all "$name" 2>/dev/null)
    done < <(git remote 2>/dev/null)
    pass origin
}

roles() {
    local file=.github/branch-roles.conf
    [ -f "$file" ] || stop roles why=roles_missing "file=$file"
    DEV=$(git config -f "$file" --get roles.development 2>/dev/null) || DEV=""
    STG=$(git config -f "$file" --get roles.staging 2>/dev/null) || STG=""
    REL=$(git config -f "$file" --get roles.release 2>/dev/null) || REL=""
    [ -n "$DEV" ] || stop roles why=role_missing role=development "file=$file"
    [ -n "$STG" ] || stop roles why=role_missing role=staging "file=$file"
    [ -n "$REL" ] || stop roles why=role_missing role=release "file=$file"
}

# record <head-sha>: runs record.sh check for the staging role and the fork. Returns 0 and
# sets RC_COMMIT, RC_VERSION and RC_PARENT from a "RECORD ok" line, and nothing else from the
# output. Returns 1 and sets RC_WHY otherwise: a missing script, any exit but 0 and output with
# no "RECORD ok" line are refusals.
record() {
    local head=$1 script="" candidate out rc line
    RC_COMMIT=""
    RC_VERSION=""
    RC_PARENT=""
    RC_WHY=""
    for candidate in \
        "${HOME:-/nonexistent}/.claude/skills/sc-release-testing-protocol/scripts/record.sh" \
        "$ROOT/.claude/skills/sc-release-testing-protocol/scripts/record.sh"; do
        if [ -f "$candidate" ]; then
            script=$candidate
            break
        fi
    done
    if [ -z "$script" ]; then
        RC_WHY=missing_script
        return 1
    fi
    out=$(cd "$ROOT" && bash "$script" check --staging "$STG" --repo "$REPO" --head "$head" 2>/dev/null)
    rc=$?
    line=$(printf '%s\n' "$out" | grep -E '^RECORD ok( |$)' | head -n 1)
    if [ "$rc" -eq 0 ] && [ -n "$line" ]; then
        local -a words
        local word
        read -r -a words <<<"$line"
        for word in "${words[@]}"; do
            case "$word" in
                commit=*) RC_COMMIT=${word#commit=} ;;
                version=*) RC_VERSION=${word#version=} ;;
                parent=*) RC_PARENT=${word#parent=} ;;
            esac
        done
        if [[ "$RC_COMMIT" =~ ^[0-9a-f]{40}$ && "$RC_VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ && "$RC_PARENT" =~ ^[0-9]+$ ]]; then
            return 0
        fi
        RC_COMMIT=""
        RC_VERSION=""
        RC_PARENT=""
        RC_WHY=unreadable
        return 1
    fi
    RC_WHY=$(printf '%s\n' "$out" | sed -nE 's/^RECORD refuse why=(none|head_moved|not_go|unreadable)$/\1/p' | head -n 1)
    [ -n "$RC_WHY" ] || RC_WHY=unreadable
    return 1
}

# shape <M> <C>: the merge commit check, defined once. M has exactly two parents, M^2 is C,
# M^1 is an ancestor of C, the trees of M and C are equal, and M is reachable from the release
# tip (origin/<release>, fetched by the caller). A squash or a rebase has no M^2, so it fails.
shape() {
    local m=$1 c=$2 words p1 p2 cc
    git cat-file -e "$m^{commit}" 2>/dev/null || stop shape why=merge_unreadable "merge=${m:0:8}"
    git cat-file -e "$c^{commit}" 2>/dev/null || stop shape why=commit_unreadable "commit=${c:0:8}"
    words=$(git rev-list --parents -n 1 "$m" 2>/dev/null | wc -w)
    [ "$words" -eq 3 ] || stop shape why=not_two_parents "merge=${m:0:8}"
    p1=$(git rev-parse "$m^1")
    p2=$(git rev-parse "$m^2")
    cc=$(git rev-parse "$c^{commit}")
    [ "$p2" = "$cc" ] || stop shape why=second_parent_differs "merge=${m:0:8}" "commit=${cc:0:8}"
    git merge-base --is-ancestor "$p1" "$cc" || stop shape why=first_parent_not_ancestor "merge=${m:0:8}"
    [ "$(git rev-parse "$m^{tree}")" = "$(git rev-parse "$cc^{tree}")" ] ||
        stop shape why=tree_differs "merge=${m:0:8}" "commit=${cc:0:8}"
    git merge-base --is-ancestor "$m" "origin/$REL" 2>/dev/null || stop shape why=not_on_release "merge=${m:0:8}"
    pass shape "merge=${m:0:8}" "second_parent=${cc:0:8}"
}

state_pass() { # state_pass <WORD> [key=value ...]: sets ST_WORD and prints the state line
    ST_WORD=$1
    shift
    pass state "word=$ST_WORD" "$@"
}

# state <version>: prints the first word that fits, in the order DONE, TAGGED, PR_OPEN, MERGED,
# NO_PR, read from git and GitHub and never from a file. It makes reads only.
cmd_state() {
    local tag_ref="refs/tags/v$VERSION" ls tag_obj="" tag_commit="" prs n="" pr_head=""
    local sha ref tagged_line tagged_version peeled=""
    ST_UNTAGGED=""
    MP_RAW=""
    command -v jq >/dev/null 2>&1 || fail state why=jq_missing
    git fetch --no-tags origin >/dev/null 2>&1 || fail state why=fetch_failed
    ls=$(git ls-remote origin "$tag_ref" "$tag_ref^{}" 2>/dev/null) || fail state why=ls_remote_failed
    while read -r sha ref; do
        case "$ref" in
            "$tag_ref") tag_obj=$sha ;;
            "$tag_ref^{}")
                tag_commit=$sha
                peeled=yes
                ;;
        esac
    done <<<"$ls"
    [ -n "$tag_commit" ] || tag_commit=$tag_obj
    if [ -n "$tag_commit" ]; then
        git cat-file -e "$tag_commit^{commit}" 2>/dev/null || fail state why=tag_commit_unreadable "tag=v$VERSION"
        ST_MERGE=$tag_commit
        if [ "$(git rev-list --parents -n 1 "$tag_commit" | wc -w)" -eq 3 ]; then
            # An annotated tag lists a peeled `^{}` line as well; a lightweight tag lists one line
            # only. The tag is permanent, so a lightweight one on the release merge never reads as
            # TAGGED or DONE.
            [ -n "$peeled" ] || stop shape why=remote_tag_not_annotated "tag=v$VERSION" "merge=${tag_commit:0:8}"
            # The tag must name this release: the merge it points at carries version X.Y.Z, so a
            # tag of this name on an older release merge is never TAGGED or DONE.
            tagged_line=$(git show "$tag_commit:pyproject.toml" 2>/dev/null | grep -m1 '^version = ') || tagged_line=""
            tagged_version=${tagged_line#version = \"}
            tagged_version=${tagged_version%\"}
            [ "$tagged_version" = "$VERSION" ] ||
                stop shape why=tag_version_differs "tag=v$VERSION" "merge=${tag_commit:0:8}" "pyproject=${tagged_version:-unreadable}"
            if git merge-base --is-ancestor "$tag_commit" "origin/$DEV" 2>/dev/null; then
                # DONE sends the skill straight to the issue closeout, so the tagged commit must be
                # the tested release merge: shape stops here when it is some other merge commit.
                state_pass DONE "tag_commit=${tag_commit:0:8}"
                shape "$tag_commit" "$(git rev-parse "$tag_commit^2")"
            else
                state_pass TAGGED "tag_commit=${tag_commit:0:8}"
            fi
        else
            # A leftover tag on an ordinary commit (a rehearsal), also one the development branch
            # already holds, fits no word: the PREP tag leg of `before` must see it, so the word is
            # NO_PR, and a release that is not a two-parent merge is never DONE.
            state_pass NO_PR "stray_tag=v$VERSION" "tag_commit=${tag_commit:0:8}"
        fi
        return 0
    fi
    # shortcut: the newest 50 open pull requests of the pair are read; the first decides PR_OPEN.
    prs=$(gh pr list --repo "$REPO" --state open --base "$REL" --head "$STG" --limit 50 \
        --json number,headRefOid,isCrossRepository 2>/dev/null) || fail state why=gh_failed
    prs=$(own_repo_only <<<"$prs")
    n=$(jq -r 'if type == "array" then length else -1 end' <<<"$prs" 2>/dev/null) || fail state why=gh_unreadable
    [ "$n" -ge 0 ] || fail state why=gh_unreadable
    if [ "$n" -ge 1 ]; then
        pr_head=$(jq -r '.[0].headRefOid // ""' <<<"$prs")
        ST_PR=$(jq -r '.[0].number' <<<"$prs")
        ST_HEAD=$pr_head
        # An untagged release merge whose merge-back is still outstanding is named here too: the
        # word stays PR_OPEN (merge and tag read it), but `before` skips and wave 5 comes first.
        if find_untagged state; then
            state_pass PR_OPEN "pr=$ST_PR" "open_prs=$n" "head=${pr_head:0:8}" \
                "untagged_merge=${ST_UNTAGGED:0:8}" "untagged_pr=$ST_UNTAGGED_PR"
        else
            state_pass PR_OPEN "pr=$ST_PR" "open_prs=$n" "head=${pr_head:0:8}"
        fi
        return 0
    fi
    if find_merged_pr state; then
        ST_PR=$MP_NUM
        ST_HEAD=$MP_HEAD
        ST_MERGE=$MP_COMMIT
        state_pass MERGED "pr=$MP_NUM" "merge=${MP_COMMIT:0:8}" "head=${MP_HEAD:0:8}"
        # A squash or a rebase has no second parent: shape then fails on the merge itself.
        shape "$MP_COMMIT" "$(git rev-parse --verify -q "$MP_COMMIT^2" || printf '%s' "$MP_COMMIT")"
        return 0
    fi
    # A tag step that failed after the merge leaves the release merge on the release branch with no tag. When staging has
    # moved on, MERGED (tied to the staging tip) no longer fits, but the merge-back still does: the
    # state line names that merge, so the skill goes to wave 5 and `before` is skipped.
    if find_untagged state; then
        state_pass NO_PR "untagged_merge=${ST_UNTAGGED:0:8}" "pr=$ST_UNTAGGED_PR"
        return 0
    fi
    state_pass NO_PR
}

# find_untagged <check-name>: sets ST_UNTAGGED, ST_UNTAGGED_PR and ST_UNTAGGED_HEAD and returns 0
# when a release merge of this version sits on the release branch with no tag and its merge-back is
# still outstanding (origin/<release> is not yet in origin/<development>); returns 1 otherwise.
# Once the merge-back is done a same-version fix-forward is a new run, so nothing is named. The caller
# has found no tag. A failed ancestry read counts as outstanding, the safe direction.
find_untagged() {
    ST_UNTAGGED=""
    ST_UNTAGGED_PR=""
    ST_UNTAGGED_HEAD=""
    ! git merge-base --is-ancestor "origin/$REL" "origin/$DEV" 2>/dev/null || return 1
    MP_ANY_TIP=yes
    if find_merged_pr "$1"; then
        MP_ANY_TIP=""
        ST_UNTAGGED=$MP_COMMIT
        ST_UNTAGGED_PR=$MP_NUM
        ST_UNTAGGED_HEAD=$MP_HEAD
        return 0
    fi
    MP_ANY_TIP=""
    return 1
}

# find_merged_pr <check-name>: the merged pull request of the state key (design section 7): the
# newest merged pull request from staging into release whose merge commit holds
# `version = "<version>"` in pyproject.toml and whose head EQUALS the current staging tip (a
# fresh ls-remote). Sets MP_NUM, MP_COMMIT and MP_HEAD
# and returns 0, or returns 1 when none fits. A failed read is a `fail` named after the caller.
# With MP_BY_MERGE set (the TAGGED path), the merge commit replaces the staging-tip test and the
# staging branch is not read at all, so a moved or removed staging branch changes nothing.
find_merged_pr() {
    local who=$1 tip="" merged num mc head pyproject
    MP_NUM=""
    MP_COMMIT=""
    MP_HEAD=""
    if [ -z "$MP_BY_MERGE" ] && [ -z "$MP_ANY_TIP" ]; then
        tip=$(git ls-remote origin "refs/heads/$STG" 2>/dev/null | awk 'NR == 1 {print $1}')
        [ -n "$tip" ] || fail "$who" why=staging_missing
    fi
    # shortcut: gh lists merged pull requests newest first and the release pull request of a run is
    # always near the front, so only the newest 50 are read; upgrade to paging if a staging-to-release
    # pair ever merges more than 50 pull requests between a merge and its tag.
    if [ -n "$MP_ANY_TIP" ] && [ -n "$MP_RAW" ]; then
        merged=$MP_RAW # the by-version pass of `state` reads the list the staging-tip pass just read
    else
        merged=$(gh pr list --repo "$REPO" --state merged --base "$REL" --head "$STG" --limit 50 \
            --json number,headRefOid,mergeCommit,mergedAt 2>/dev/null) || fail "$who" why=gh_failed
        MP_RAW=$merged
    fi
    merged=$(jq -r --arg tip "$tip" --arg by "$MP_BY_MERGE" --arg any "$MP_ANY_TIP" '
        if type != "array" then error("not a list") else . end
        | [ .[] | select((.mergeCommit.oid // "") != ""
                         and (if $by != "" then .mergeCommit.oid == $by
                              elif $any != "" then true
                              else .headRefOid == $tip end)) ]
        | sort_by(.mergedAt) | reverse | .[]
        | "\(.number) \(.mergeCommit.oid) \(.headRefOid)"' <<<"$merged" 2>/dev/null) || fail "$who" why=gh_unreadable
    while read -r num mc head; do
        [ -n "$num" ] || continue
        if ! git cat-file -e "$mc^{commit}" 2>/dev/null; then
            # By version (any staging tip) an unreadable merge belongs to some other pull request.
            [ -z "$MP_ANY_TIP" ] || continue
            fail "$who" why=merge_commit_unreadable "pr=$num"
        fi
        pyproject=$(git show "$mc:pyproject.toml" 2>/dev/null) || pyproject=""
        if grep -qxF "version = \"$VERSION\"" <<<"$pyproject"; then
            MP_NUM=$num
            MP_COMMIT=$mc
            MP_HEAD=$head
            return 0
        fi
    done <<<"$merged"
    return 1
}

prep_stop() { # prep_stop <why> [key=value ...]: every PREP stop names the command that fixes it
    local why=$1
    shift
    stop prep "why=$why" "$@" "msg=run /sc:release-prep $VERSION, merge its pull request, then rerun this command"
}

# record_gate <head>: the RECORD checks, shared by `before`, `merge` and `tag`: record.sh check OK
# for this head and its version equals the argument. RC_COMMIT is the commit all later steps use.
record_gate() {
    if ! record "$1"; then
        if [ "$RC_WHY" = none ]; then
            stop record why=none "msg=no open candidate for this login, or none at all"
        fi
        stop record "why=$RC_WHY"
    fi
    [ "$RC_VERSION" = "$VERSION" ] || stop record why=version_differs "record_version=$RC_VERSION"
    pass record "commit=${RC_COMMIT:0:8}" "version=$RC_VERSION" "parent=$RC_PARENT"
}

# prep_check [--skip-tag]: the PREP checks of the record commit (RC_COMMIT) are coded once, in
# scripts/release_prep.py (check --at). This runs the copy that the record commit itself holds,
# in a private detached checkout of it that is removed afterwards, never the working tree's copy
# (a later commit of the checkout must not run with this operator's environment), with GH_TOKEN
# and GITHUB_TOKEN withheld (its checks use git only; a sandbox is not built here), and reads its
# last line: CHECKED_OK passes, anything else is the PREP stop, with the failing leg (or token)
# as the why. Design line 109: the tag and the public release page are permanent, so a stale
# changelog, retire data or notes file stops before the merge and before the tag. `before` runs
# every leg; `merge` and `tag` (in MERGED, before the permanent push) pass --skip-tag.
prep_check() {
    local tmp line="" why
    tmp=$(mktemp -d "${TMPDIR:-/tmp}/release-prep.XXXXXXXX" 2>/dev/null) || prep_stop checkout_failed
    if git worktree add --detach "$tmp/checkout" "$RC_COMMIT" >/dev/null 2>&1; then
        line=$(cd "$tmp/checkout" && env -u GH_TOKEN -u GITHUB_TOKEN uv run --no-project python scripts/release_prep.py check "$VERSION" --at "$RC_COMMIT" "$@" </dev/null 2>/dev/null | tail -n 1)
        # never forced, as in `open`: the check writes nothing, and a checkout that stays is named
        git worktree remove "$tmp/checkout" >/dev/null 2>&1 || printf 'warning: the prep checkout %s stays; remove it with git worktree remove\n' "$tmp/checkout" >&2
    fi
    rmdir "$tmp" 2>/dev/null
    case "$line" in
        "RELEASE_PREP CHECKED_OK "*) pass prep "commit=${RC_COMMIT:0:8}" ;;
        *)
            why=$(sed -n 's/.* \(leg\|token\)=\([a-z_]*\) .*/\2/p' <<<"$line")
            prep_stop "${why:-no_result}"
            ;;
    esac
}

# ancestor_gate: a fresh release tip must be an ancestor of the record commit (NOT_ANCESTOR).
ancestor_gate() {
    local rel_tip
    rel_tip=$(git ls-remote origin "refs/heads/$REL" 2>/dev/null | awk 'NR == 1 {print $1}')
    [ -n "$rel_tip" ] || fail ancestor why=release_missing
    if ! git cat-file -e "$rel_tip^{commit}" 2>/dev/null; then
        git fetch --no-tags origin >/dev/null 2>&1 || fail ancestor why=fetch_failed
    fi
    git cat-file -e "$rel_tip^{commit}" 2>/dev/null || stop ancestor why=release_tip_unreadable "release_tip=${rel_tip:0:8}"
    git merge-base --is-ancestor "$rel_tip" "$RC_COMMIT" 2>/dev/null ||
        stop ancestor why=release_tip_not_in_record "release_tip=${rel_tip:0:8}" "commit=${RC_COMMIT:0:8}"
    pass ancestor "release_tip=${rel_tip:0:8}"
}

# before <version>: the reads that must pass before any write. Only in NO_PR or
# PR_OPEN; in MERGED, TAGGED or DONE it prints the skip line and exits 0.
cmd_before() {
    local head count=""
    cmd_state
    case "$ST_WORD" in
        MERGED | TAGGED | DONE)
            printf 'CHECK before skip state=%s\n' "$ST_WORD"
            return 0
            ;;
    esac
    if [ -n "$ST_UNTAGGED" ]; then
        # NO_PR or PR_OPEN after a tag step that failed after the merge: the release merge is already on the release branch,
        # and the record check would stop head_moved against the new staging tip. The merge-back
        # comes first (a new candidate cannot pass the ancestor check before it).
        printf 'CHECK before skip state=%s untagged_merge=%s\n' "$ST_WORD" "${ST_UNTAGGED:0:8}"
        return 0
    fi
    # RECORD: bound to the pull request head when one exists, else to a fresh staging tip.
    head=$ST_HEAD
    if [ -z "$head" ]; then
        head=$(git ls-remote origin "refs/heads/$STG" 2>/dev/null | awk 'NR == 1 {print $1}')
        [ -n "$head" ] || fail before why=staging_missing
    fi
    record_gate "$head"
    ancestor_gate
    # PREP: the version, tag, changelog, retire data and notes file, all read at the record commit.
    prep_check
    # Information only, never a stop: the open pull requests into staging.
    # shortcut: the count is capped at the 100 of the window and never decides anything.
    if count=$(gh pr list --repo "$REPO" --state open --base "$STG" --json number --limit 100 2>/dev/null); then
        count=$(jq -r 'if type == "array" then length else "unknown" end' <<<"$count" 2>/dev/null) || count=unknown
    else
        count=unknown
    fi
    pass staging_prs "count=$count"
}
# The folder of a worktree as git prints it (symlinks resolved), for a path that may not exist.
real_path() {
    local dir base
    dir=$(dirname "$1")
    base=$(basename "$1")
    dir=$(cd "$dir" 2>/dev/null && pwd -P) || return 1
    printf '%s/%s' "$dir" "$base"
}

# worktree_remove <folder>: removes the script's own temporary checkout, and never forced: a dirty one stays.
# A caller whose current folder is inside it would be left in a folder that no longer exists, so
# that case stops first.
worktree_remove() {
    case "$(pwd -P)/" in
        "$1"/*) fail open why=inside_checkout "folder=$1" "msg=change to your project folder, then run this command again; it removes this checkout" ;;
    esac
    git worktree remove "$1" >/dev/null 2>&1 || fail open why=checkout_failed "folder=$1"
}

# The folder name of every temporary checkout of `open` starts with this prefix, then the kind and the version.
FOLDER_PREFIX="ironclaude-release-"

# own_leftover <path> <temp root>: succeeds only for a checkout this script makes: a direct child of
# the temp root whose name starts with the folder prefix. Both halves count: a folder with the prefix
# in another place is not ours.
own_leftover() {
    case "$(basename "$1")" in
        "$FOLDER_PREFIX"*) ;;
        *) return 1 ;;
    esac
    [ "$(dirname "$1")" = "$2" ]
}

# open <version> --kind release|back: makes the checkout `/sc:pr-submit` needs and prints the
# two commands for the session; with an open pull request it only reports it. It never opens a
# pull request itself. Writes: its own `git worktree add` and `git worktree remove` under
# ${TMPDIR:-/tmp}, plus `git fetch` and `git worktree prune`, which write only git's metadata.
# It also removes (never forced, a dirty one stays and is named) the script's own older leftover
# checkouts that hold the wanted branch, which a finished release leaves behind under another
# version's folder; a holder that is not its own stops `branch_checked_out_elsewhere` with
# `folder=<holder>` and nothing removed.
cmd_open() {
    local head base wanted folder pr list n title body here tip holders holder root
    case "$KIND" in
        release)
            head=$STG
            base=$REL
            wanted="NO_PR PR_OPEN"
            title="Release v$VERSION"
            body="Merge $STG into $REL for release v$VERSION as a merge commit of the tested head. The head is frozen: pr-submit records findings and changes nothing."
            ;;
        back)
            head=$REL
            base=$DEV
            # MERGED too: when the merge is right but the tag step failed, the merge-back is still
            # done (design line 203), or the next release stops at NOT_ANCESTOR.
            wanted="MERGED TAGGED"
            title="Merge release v$VERSION back into $DEV"
            body="Bring the tagged release v$VERSION from $REL back into $DEV as a merge commit. The head is frozen: pr-submit records findings and changes nothing."
            ;;
        *) usage ;;
    esac
    git fetch origin >/dev/null 2>&1 || fail open why=checkout_failed step=fetch
    git worktree prune >/dev/null 2>&1 || fail open why=checkout_failed step=prune
    cmd_state
    if [ "$KIND" = back ] && { [ "$ST_WORD" = NO_PR ] || [ "$ST_WORD" = PR_OPEN ]; } && [ -n "$ST_UNTAGGED" ]; then
        # After a failed tag step staging may have moved on, and `state` then prints NO_PR
        # because MERGED is tied to the live staging tip. The merge-back needs only the release
        # merge that origin/<release> already holds, found by its version with no tag of this name
        # while its merge-back is outstanding (the same shape check applies). Only `open --kind
        # back` reads it this way: the tag step still needs the staging tip, so no tag is made for it.
        ST_WORD=MERGED
        ST_PR=$ST_UNTAGGED_PR
        ST_HEAD=$ST_UNTAGGED_HEAD
        ST_MERGE=$ST_UNTAGGED
        pass open_merged_by_version "pr=$ST_PR" "merge=${ST_MERGE:0:8}" "head=${ST_HEAD:0:8}"
        shape "$ST_MERGE" "$(git rev-parse --verify -q "$ST_MERGE^2" || printf '%s' "$ST_MERGE")"
    fi
    case " $wanted " in
        *" $ST_WORD "*) ;;
        *) fail open why=wrong_state "state=$ST_WORD" "kind=$KIND" ;;
    esac
    folder=$(real_path "${TMPDIR:-/tmp}/${FOLDER_PREFIX}$KIND-$VERSION") || fail open why=checkout_failed step=tmpdir
    if [ "$KIND" = back ] && [ "$ST_WORD" = MERGED ]; then
        # Without a tag, `state` keeps printing MERGED after the merge-back lands, so a rerun must
        # not prepare an empty pull request for a head that development already holds. The
        # checkout of this version is no longer needed either, so it goes.
        if git merge-base --is-ancestor "origin/$REL" "origin/$DEV" 2>/dev/null; then
            [ ! -e "$folder" ] || worktree_remove "$folder"
            emit open skip why=merge_back_done
            return 0
        fi
        body="Bring release v$VERSION from $REL back into $DEV as a merge commit; no tag was made. The head is frozen: pr-submit records findings and changes nothing."
    fi
    # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one,
    # so 20 is far beyond need; upgrade if that ever changes.
    list=$(gh pr list --repo "$REPO" --state open --base "$base" --head "$head" --json number,isCrossRepository --limit 20 2>/dev/null) ||
        fail open why=gh_failed
    list=$(own_repo_only <<<"$list")
    n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail open why=gh_unreadable
    [ "$n" -ge 0 ] || fail open why=gh_unreadable
    if [ "$n" -ge 1 ]; then
        [ ! -e "$folder" ] || worktree_remove "$folder"
        pass open "pr=$(jq -r '.[0].number' <<<"$list")"
        return 0
    fi
    if ! grep -qs -e '--frozen-head' "${HOME:-/nonexistent}/.claude/commands/sc/pr-submit.md" "$ROOT/.claude/commands/sc/pr-submit.md"; then
        fail open why=frozen_head_missing
    fi
    tip=$(git rev-parse --verify -q "origin/$head^{commit}") || fail open why=checkout_failed step=head_missing "head=$head"
    # A leftover checkout is reused only when it holds the head branch at origin/<head> and is clean.
    if [ -e "$folder" ]; then
        here=$(git -C "$folder" symbolic-ref -q --short HEAD 2>/dev/null) || here=""
        if [ "$here" = "$head" ] && [ "$(git -C "$folder" rev-parse HEAD 2>/dev/null)" = "$tip" ] &&
            [ -z "$(git -C "$folder" status --porcelain 2>/dev/null)" ]; then
            :
        else
            worktree_remove "$folder"
        fi
    fi
    if [ ! -e "$folder" ]; then
        # Every checkout that holds the head branch. One that is not this script's own stops the run
        # first and is named; the script's own leftovers (an earlier release's folder) are removed.
        holders=$(git worktree list --porcelain 2>/dev/null | awk -v b="refs/heads/$head" '$1 == "worktree" {p = substr($0, 10)} $1 == "branch" && $2 == b {print p}')
        root=$(dirname "$folder")
        while IFS= read -r holder; do
            [ -z "$holder" ] || own_leftover "$holder" "$root" ||
                fail open why=branch_checked_out_elsewhere "head=$head" "folder=$holder"
        done <<<"$holders"
        while IFS= read -r holder; do
            [ -z "$holder" ] || worktree_remove "$holder"
        done <<<"$holders"
        # -B resets an existing local branch to origin/<head>: that loses nothing only when the local
        # branch is already contained in it, so a local branch with unpublished commits stops here.
        if git show-ref -q --verify "refs/heads/$head" && ! git merge-base --is-ancestor "refs/heads/$head" "$tip"; then
            fail open why=local_branch_ahead "head=$head" "msg=the local branch $head holds commits that origin/$head lacks; push or move them by hand, this script never resets it"
        fi
        git worktree add -B "$head" "$folder" "origin/$head" >/dev/null 2>&1 || fail open why=checkout_failed step=add
    fi
    printf 'NEXT open_pr\n'
    printf 'cd %s\n' "$folder"
    printf '/sc:pr-submit --monitor 3 --frozen-head --head %s --base %s --title "%s" --body "%s" --timeout 1800 --output-dir %s-log\n' \
        "$head" "$base" "$title" "$body" "$folder"
    exit 1
}
# skill_script <skill> <script>: a script of another skill, installed copy first and the project
# copy second.
skill_script() {
    local candidate
    for candidate in \
        "${HOME:-/nonexistent}/.claude/skills/$1/scripts/$2" \
        "$ROOT/.claude/skills/$1/scripts/$2"; do
        if [ -f "$candidate" ]; then
            printf '%s' "$candidate"
            return 0
        fi
    done
    return 1
}

# poll_script: the pr-submit CI poller.
poll_script() { skill_script sc-pr-submit-protocol poll-ci-checks.sh; }

# own_repo_only: a pull request list on standard input without the pull requests of other
# repositories; anything that is not a list passes through, so the caller's own check refuses it.
own_repo_only() {
    local raw
    raw=$(cat)
    jq -c 'if type == "array" then map(select(.isCrossRepository == false)) else . end' <<<"$raw" 2>/dev/null ||
        printf '%s\n' "$raw"
}

# wait <version> --pr <n>: reads the pull request with branch-landed.sh until it is merged, or is
# open and approved (the caller then reruns `merge` or `back`, which make the pinned merge; this
# merges nothing and writes nothing). It prints one CHECK line when it ends. A closed or missing
# pull request, or a lasting branch-landed.sh reason, ends it with a fail line; any other reason is
# read again, 30 in a row at most. RELEASE_WAIT_SECONDS (default 60, any form sleep takes) is the
# pause between reads; RELEASE_WAIT_MAX_SECONDS (default 86400) bounds the whole wait.
cmd_wait() {
    local script out view review reason bad=0 began=$SECONDS
    local max=${RELEASE_WAIT_MAX_SECONDS:-86400} pause=${RELEASE_WAIT_SECONDS:-60}
    [[ "$max" =~ ^[0-9]+$ && "$pause" =~ ^([0-9]+([.][0-9]*)?|[.][0-9]+)[smhd]?$ ]] ||
        fail wait why=wait_unreadable "pr=$PR_ARG" reason=bad_setting
    max=$((10#$max)) # a leading zero is not octal
    script=$(skill_script sc-closeout-protocol branch-landed.sh) ||
        fail wait why=wait_unreadable "pr=$PR_ARG" reason=missing_script
    while :; do
        out=$(cd "$ROOT" && bash "$script" "$PR_ARG" 2>/dev/null)
        case "$out" in
            MERGED*)
                pass wait "pr=$PR_ARG" ended=merged
                return 0
                ;;
            OPEN*)
                if view=$(gh pr view "$PR_ARG" --repo "$REPO" --json reviewDecision 2>/dev/null) &&
                    review=$(jq -r '.reviewDecision // ""' <<<"$view" 2>/dev/null) && [ -n "$view" ]; then
                    bad=0
                    if [ "$review" = APPROVED ]; then
                        pass wait "pr=$PR_ARG" ended=approved
                        return 0
                    fi
                else
                    bad=$((bad + 1))
                fi
                ;;
            CLOSED* | NONE*) fail wait why=pr_closed "pr=$PR_ARG" ;;
            UNKNOWN*)
                reason=${out#*reason=}
                case "$reason" in
                    usage | no_origin | foreign_repo | no_jq)
                        fail wait why=wait_unreadable "pr=$PR_ARG" "reason=$reason"
                        ;;
                esac
                bad=$((bad + 1))
                ;;
            *) bad=$((bad + 1)) ;;
        esac
        [ "$bad" -lt 30 ] || fail wait why=wait_unreadable "pr=$PR_ARG" reason=no_answer
        ((SECONDS - began < max)) || fail wait why=wait_timeout "pr=$PR_ARG"
        sleep "$pause"
    done
}

# checks <pr> <expected-head>: CHECKS reads the one JSON line of poll-ci-checks.sh. It stops when
# the script is missing, exits non-zero or prints no JSON, lists no check, reports `polling` or
# `findings`, or reports a head other than the expected one. A skipped check counts as passed in
# the script's own classifier, so `clean` with a non-empty list and the right head passes.
checks() {
    local pr=$1 want=$2 script out n state got
    script=$(poll_script) || stop checks why=missing_script
    out=$(cd "$ROOT" && bash "$script" --pr "$pr" --repo "$REPO" 2>/dev/null) || stop checks why=poll_failed
    n=$(jq -r '.checks | if type == "array" then length else -1 end' <<<"$out" 2>/dev/null) || stop checks why=poll_failed
    state=$(jq -r '.state // ""' <<<"$out" 2>/dev/null) || stop checks why=poll_failed
    got=$(jq -r '.head_sha // ""' <<<"$out" 2>/dev/null) || stop checks why=poll_failed
    [ "$n" -ge 0 ] || stop checks why=poll_failed
    [ "$n" -gt 0 ] || stop checks why=none_listed "pr=$pr"
    case "$state" in
        clean) ;;
        polling) stop checks why=pending "pr=$pr" ;;
        findings) stop checks why=failed "pr=$pr" ;;
        *) stop checks why=poll_failed "state=$state" ;;
    esac
    [ "$got" = "$want" ] || stop checks why=head_differs "pr=$pr" "expected=${want:0:8}" "got=${got:0:8}"
    pass checks "pr=$pr" "count=$n" "head=${want:0:8}"
}

# do_merge <pr> <commit>: THE ONE merge command of this script (writer 1 of 2). It is a merge
# commit pinned to the record commit; no other merge form is typed anywhere in this file, and a
# refused merge is never retried.
do_merge() {
    gh pr merge "$1" --repo IronbellyOrg/IronClaude --merge --match-head-commit "$2" >/dev/null 2>&1 ||
        fail merge why=merge_refused "pr=$1"
}

# merge <version>: merges the approved release pull request, pinned to the record commit, then
# checks the shape of the merge commit.
cmd_merge() {
    local list n pr head draft cross review m
    cmd_state
    case "$ST_WORD" in
        MERGED)
            printf 'CHECK already_final pass\n'
            return 0
            ;;
        TAGGED | DONE)
            shape "$ST_MERGE" "$(git rev-parse --verify -q "$ST_MERGE^2" || printf '%s' "$ST_MERGE")"
            printf 'CHECK already_final pass\n'
            return 0
            ;;
        PR_OPEN) ;;
        *) stop select why=no_open_pr "state=$ST_WORD" ;;
    esac
    # shortcut: the newest 50 open pull requests of the pair are read; any count but exactly one
    # stops, so a longer list changes only the number printed (it stops at 50).
    list=$(gh pr list --repo "$REPO" --state open --base "$REL" --head "$STG" --limit 50 \
        --json number,headRefOid,isDraft,isCrossRepository,reviewDecision 2>/dev/null) || fail merge why=gh_failed
    n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail merge why=gh_unreadable
    [ "$n" -ge 0 ] || fail merge why=gh_unreadable
    [ "$n" -eq 1 ] || stop select why=not_exactly_one "open_prs=$n"
    pr=$(jq -r '.[0].number' <<<"$list")
    head=$(jq -r '.[0].headRefOid // ""' <<<"$list")
    draft=$(jq -r '.[0].isDraft' <<<"$list")
    cross=$(jq -r '.[0].isCrossRepository' <<<"$list")
    review=$(jq -r '.[0].reviewDecision // ""' <<<"$list")
    [ "$draft" = false ] || stop select why=draft "pr=$pr"
    [ "$cross" = false ] || stop select why=other_repository "pr=$pr"
    record_gate "$head"
    [ "$RC_COMMIT" = "$head" ] || stop select why=head_not_record_commit "pr=$pr" "head=${head:0:8}" "commit=${RC_COMMIT:0:8}"
    ancestor_gate
    prep_check --skip-tag
    if [ "$review" != APPROVED ]; then
        stop review why="${review:-none}" "pr=$pr" "head=${head:0:8}" \
            "msg=the pull request waits for an approval or for a merge in GitHub"
    fi
    pass review "pr=$pr" decision=APPROVED
    checks "$pr" "$head"
    do_merge "$pr" "$RC_COMMIT"
    git fetch --no-tags origin >/dev/null 2>&1 || fail merge why=fetch_failed "pr=$pr"
    m=$(gh pr view "$pr" --repo "$REPO" --json mergeCommit 2>/dev/null) || fail merge why=gh_failed "pr=$pr"
    m=$(jq -r '.mergeCommit.oid // ""' <<<"$m" 2>/dev/null) || m=""
    [[ "$m" =~ ^[0-9a-f]{40}$ ]] || fail merge why=merge_commit_unreadable "pr=$pr"
    pass merge "pr=$pr" "merge=${m:0:8}" "commit=${RC_COMMIT:0:8}"
    shape "$m" "$RC_COMMIT"
}
# do_tag <merge-commit> <parent-issue> <local-tag-exists>: THE tag writer (writer 2 of 2), in this
# order: create, compare, push, prove. The script never deletes or moves a tag, and a refused
# push is never retried.
do_tag() {
    local m=$1 parent=$2 have_local=$3 peel remote_peel
    if [ "$have_local" != yes ]; then
        git tag -a "v$VERSION" "$m" -m "Release v$VERSION - $TITLE (parent issue #$parent)" >/dev/null 2>&1 ||
            fail tag why=tag_create_failed
    fi
    peel=$(git rev-parse "v$VERSION^{commit}" 2>/dev/null) || fail tag why=tag_compare_failed
    [ "$peel" = "$m" ] || stop shape why=tag_peel_differs "peel=${peel:0:8}" "merge=${m:0:8}"
    git push origin "v$VERSION" >/dev/null 2>&1 || fail tag why=push_failed
    remote_peel=$(git ls-remote origin "refs/tags/v$VERSION^{}" 2>/dev/null | awk 'NR == 1 {print $1}')
    [ "$remote_peel" = "$m" ] || stop shape why=remote_peel_differs "peel=${remote_peel:0:8}" "merge=${m:0:8}"
    [ "$(git cat-file -t "v$VERSION" 2>/dev/null)" = tag ] || fail tag why=tag_not_annotated
    pass tag "name=v$VERSION" kind=annotated "merge=${m:0:8}" "peel=${remote_peel:0:8}" "parent=$parent"
}

# fill_result <merge> <tag kind>: the fenced yaml block of templates/result.md with the values of the
# `path=value` lines on stdin; every key that has no line is null, and the `coder` sentence of the
# template keeps its own text with the merge sha and the tag filled in.
fill_result() {
    awk -v m="${1:0:8}" -v ver="$VERSION" '
        NR == FNR { i = index($0, "="); v[substr($0, 1, i - 1)] = substr($0, i + 1); next }
        /^```yaml/ { on = 1; print; next }
        /^```$/ { if (on) print; on = 0; next }
        !on { next }
        {
            match($0, /^ */); ind = substr($0, 1, RLENGTH); d = RLENGTH / 2
            k = substr($0, RLENGTH + 1); sub(/:.*/, "", k); path[d] = k
            p = path[0]; for (j = 1; j <= d; j++) p = p "." path[j]
            if ($0 ~ /:$/) { print; next }
            if (p in v) print ind k ": " v[p]
            else if (k == "coder") { gsub(/<merge-sha>/, m); gsub(/vX\.Y\.Z/, "v" ver); print }
            else print ind k ": null"
        }' - "$(dirname "${BASH_SOURCE[0]}")/../templates/result.md"
}

# do_comment <issue> <body-file> and do_close <issue> <comment> [reason]: the issue writers.
do_comment() {
    gh issue comment "$1" --repo "$REPO" --body-file "$2" >/dev/null 2>&1 || fail close why=post_failed "issue=$1"
}
do_close() {
    if [ -n "${3:-}" ]; then
        gh issue close "$1" --repo "$REPO" --reason "$3" --comment "$2" >/dev/null 2>&1
    else
        gh issue close "$1" --repo "$REPO" --comment "$2" >/dev/null 2>&1
    fi || fail close why=close_failed "issue=$1"
}

# close <version>: in state DONE, posts the evidence block on the parent issue once (the marker
# says it was posted), reads it back, closes the open row issues as "not planned" and then the
# parent with the tag link. Safe to rerun: each step reads what is left first.
cmd_close() {
    local parent view marker rows n k=0 m c p1 kind url mpr block
    cmd_state
    [ "$ST_WORD" = DONE ] || fail close why=wrong_state "state=$ST_WORD"
    tag_message_parent && [ -n "$TG_PARENT" ] || fail close why=tag_message_unreadable
    parent=$TG_PARENT
    kind=null
    [ "$(git cat-file -t FETCH_HEAD 2>/dev/null)" != tag ] || kind=annotated
    m=$ST_MERGE
    c=$(git rev-parse "$m^2") && p1=$(git rev-parse "$m^1") || fail close why=merge_commit_unreadable
    MP_BY_MERGE=$m
    find_merged_pr close || MP_NUM=null MP_HEAD=""
    MP_BY_MERGE=""
    url=$(release_url) || fail close why=release_failed
    # The merge-back of this release is the oldest merged REL to DEV pull request whose merge commit
    # holds the release merge; a later release's merge-back also holds it but is never the oldest.
    mpr=$(gh pr list --repo "$REPO" --state merged --base "$DEV" --head "$REL" --limit 1000 --json number,mergeCommit 2>/dev/null) ||
        fail close why=gh_failed
    mpr=$(printf '%s' "$mpr" | jq -r 'sort_by(.number)[] | "\(.number) \(.mergeCommit.oid // "")"' 2>/dev/null |
        while read -r n oid; do
            [ -n "$oid" ] && git merge-base --is-ancestor "$m" "$oid" 2>/dev/null && { echo "$n"; break; }
        done)
    mpr=${mpr:-null}
    marker="<!-- sc:release evidence v$VERSION -->"
    block=$(fill_result "$m" <<EOF
release.status=complete
release.stop=null
release.version=$VERSION
release.record.parent=$parent
release.record.commit=${c:0:8}
release.release_pr.number=$MP_NUM
release.release_pr.head=${MP_HEAD:0:8}
release.last_good_pin=${p1:0:8}
release.merge_commit.sha=$m
release.merge_commit.first_parent=${p1:0:8}
release.merge_commit.second_parent=${c:0:8}
release.shape=pass
release.tag.name=v$VERSION
release.tag.kind=$kind
release.tag.peel=${m:0:8}
release.release_url=$url
release.merge_back.pr=$mpr
release.merge_back.state=merged
release.next=none
EOF
    )
    read_issue "$parent"
    view=$VIEW
    rows=$(gh api "repos/$REPO/issues/$parent/sub_issues" --paginate 2>/dev/null |
        jq -r '.[] | select(.state == "open") | .number') || fail close why=gh_unreadable "issue=$parent"
    if [ "$(jq -r '.state' <<<"$view")" = OPEN ] && ! has_marker "$view" "$marker"; then
        WORK_FILE=$(mktemp "${TMPDIR:-/tmp}/sc-release-evidence.XXXXXX") || fail close why=post_failed "issue=$parent"
        printf '%s\n\n%s\n' "$block" "$marker" >"$WORK_FILE"
        do_comment "$parent" "$WORK_FILE"
        read_issue "$parent"
        view=$VIEW
        has_marker "$view" "$marker" || fail close why=evidence_not_read_back "issue=$parent"
    fi
    for n in $rows; do
        do_close "$n" "left open when v$VERSION was released (tag v$VERSION)" "not planned"
        k=$((k + 1))
    done
    if [ "$(jq -r '.state' <<<"$view")" = OPEN ]; then
        do_close "$parent" "Released as v$VERSION: https://github.com/$REPO/releases/tag/v$VERSION"
    fi
    pass close "parent=$parent" "rows_closed=$k"
    printf '%s\n' "$block"
}

# read_issue <issue>: sets VIEW to the author, state and comments of an issue as JSON; a failed or
# unreadable read is a fail line.
read_issue() {
    VIEW=$(gh issue view "$1" --repo "$REPO" --json author,state,comments 2>/dev/null) || fail close why=gh_failed "issue=$1"
    jq -e '.state' <<<"$VIEW" >/dev/null 2>&1 || fail close why=gh_unreadable "issue=$1"
}

# has_marker <issue json> <marker>: a comment by the issue's author or by a maintainer (the account
# that runs this script posts the evidence) holds the marker.
has_marker() {
    jq -e --arg m "$2" '.author.login as $a
        | any(.comments[]; (.author.login == $a or (.authorAssociation | IN("OWNER", "MEMBER", "COLLABORATOR")))
              and (.body | contains($m)))' <<<"$1" >/dev/null 2>&1
}

# back <version>: settles the merge-back pull request that `open --kind back` found or made (head
# the release branch, base the development branch): with the review approved and the CI checks
# clean it makes the one pinned merge, otherwise it stops REVIEW (the pull request waits). Safe to
# rerun: a merge-back already in the development branch ends `already_final`.
cmd_back() {
    local list n pr head draft review
    cmd_state
    # A merge-back already in the development branch is final in every state (after an untagged
    # merge whose staging moved on, `state` prints NO_PR with no key once the merge-back landed).
    if [ "$ST_WORD" = DONE ] || git merge-base --is-ancestor "origin/$REL" "origin/$DEV" 2>/dev/null; then
        already_final
    fi
    case "$ST_WORD" in
        TAGGED | MERGED) ;;
        *) [ -n "$ST_UNTAGGED" ] || fail back why=wrong_state "state=$ST_WORD" ;;
    esac
    # shortcut: the newest 20 open pull requests of one head and base are read; a pair holds one.
    list=$(gh pr list --repo "$REPO" --state open --base "$DEV" --head "$REL" --limit 20 \
        --json number,headRefOid,isDraft,isCrossRepository,reviewDecision 2>/dev/null) || fail back why=gh_failed
    list=$(own_repo_only <<<"$list")
    n=$(jq -r 'if type == "array" then length else -1 end' <<<"$list" 2>/dev/null) || fail back why=gh_unreadable
    [ "$n" -ge 0 ] || fail back why=gh_unreadable
    [ "$n" -eq 1 ] || stop select why=not_exactly_one "open_prs=$n"
    pr=$(jq -r '.[0].number' <<<"$list")
    head=$(jq -r '.[0].headRefOid // ""' <<<"$list")
    draft=$(jq -r '.[0].isDraft' <<<"$list")
    review=$(jq -r '.[0].reviewDecision // ""' <<<"$list")
    [ "$draft" = false ] || stop select why=draft "pr=$pr"
    [ "$head" = "$(git rev-parse --verify -q "origin/$REL^{commit}")" ] ||
        stop select why=head_not_release_tip "pr=$pr" "head=${head:0:8}"
    if [ "$review" != APPROVED ]; then
        stop review why="${review:-none}" "pr=$pr" "head=${head:0:8}" \
            "msg=the pull request waits for an approval or for a merge in GitHub"
    fi
    pass review "pr=$pr" decision=APPROVED
    checks "$pr" "$head"
    do_merge "$pr" "$head"
    git fetch --no-tags origin >/dev/null 2>&1 || fail back why=fetch_failed "pr=$pr"
    pass back "pr=$pr" "head=${head:0:8}"
}

# tag_message_parent: sets TG_TITLE from the start of the message of the remote tag object and
# TG_PARENT from its end (the
# text `(parent issue #<n>)` as the last text; the title is free text and may hold the same phrase,
# so the last match wins). The object is fetched by name with no destination, so it lands in
# FETCH_HEAD and no local tag ref is written. Returns 1 when the object cannot be read; a message
# with no parent text is not an error (TG_PARENT stays empty).
tag_message_parent() {
    local msg re='\(parent issue #([0-9]+)\)[[:space:]]*$' tre="^Release v$VERSION - (.*) \\(parent issue #[0-9]+\\)\$"
    TG_PARENT=""
    TG_TITLE=""
    git fetch --no-tags origin "refs/tags/v$VERSION" >/dev/null 2>&1 || return 1
    msg=$(git cat-file tag FETCH_HEAD 2>/dev/null) || return 1
    msg=$(awk 'body { print } /^$/ && !body { body = 1 }' <<<"$msg")
    msg=$(awk '/^-----BEGIN (PGP|SSH) SIGNATURE-----/ { exit } { print }' <<<"$msg")
    if [[ "$msg" =~ $re ]]; then
        TG_PARENT=${BASH_REMATCH[1]}
    fi
    # The first line of the message is `Release vX.Y.Z - <title> (parent issue #<n>)` (do_tag).
    msg=$(head -n 1 <<<"$msg")
    if [[ "$msg" =~ $tre ]]; then
        TG_TITLE=${BASH_REMATCH[1]}
    fi
    return 0
}

# release_url: the URL of the GitHub release of the tag, or failure when there is none.
release_url() { gh release view "v$VERSION" --repo "$REPO" --json url 2>/dev/null | jq -er '.url' 2>/dev/null; }

# do_release <notes-file>: THE release page writer: creates the GitHub release of the pushed tag
# (--verify-tag refuses a release that would make a tag). A refused create is never retried here.
do_release() {
    gh release create "v$VERSION" --repo "$REPO" --verify-tag --title "v$VERSION - $TG_TITLE" \
        --notes-file "$1" >/dev/null 2>&1 || fail publish why=release_failed
}

# publish <version>: creates the GitHub release of the tag, with the notes of the tag's commit and
# the title of the tag message; an existing release ends the step. Safe to rerun.
cmd_publish() {
    local url
    cmd_state
    case "$ST_WORD" in
        TAGGED | DONE) ;;
        *) fail publish why=wrong_state "state=$ST_WORD" ;;
    esac
    tag_message_parent && [ -n "$TG_TITLE" ] || fail publish why=tag_message_unreadable
    if url=$(release_url); then
        pass publish already=yes "url=$url"
        return 0
    fi
    WORK_FILE=$(mktemp "${TMPDIR:-/tmp}/sc-release-notes.XXXXXX") || fail publish why=notes_unreadable
    git show "$ST_MERGE:docs/releases/v$VERSION.md" >"$WORK_FILE" 2>/dev/null || fail publish why=notes_unreadable
    do_release "$WORK_FILE"
    url=$(release_url) || fail publish why=release_failed
    pass publish "url=$url"
}

# tagged_resume: the `tag` path in state TAGGED (the tag is on the remote, the merge-back is not).
# The merge is the tag's own commit, so staging may have moved or been removed since: the pull
# request is found by its merge commit, the record is read again only while staging still equals
# the merged head (the guard against a tag made by hand), and the parent comes from the tag message.
tagged_resume() {
    local m=$ST_MERGE c walk tip parent=""
    c=$(git rev-parse --verify -q "$m^2") || stop shape why=merge_unreadable "merge=${m:0:8}"
    shape "$m" "$c"
    # shortcut: the first-parent walk reads only the newest 200 commits of the release branch, as in
    # MERGED; replace it by the tag's own commit alone if a release is ever older than that.
    walk=$(git rev-list --first-parent --parents -n 200 "origin/$REL" 2>/dev/null |
        awk -v c="$c" 'NF >= 3 && $3 == c { print $1; exit }')
    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "commit=${c:0:8}"
    [ "$walk" = "$m" ] || stop shape why=remote_tag_elsewhere "peel=${m:0:8}" "merge=${walk:0:8}"
    MP_BY_MERGE=$m
    find_merged_pr tag || stop select why=no_merged_pr "state=$ST_WORD"
    MP_BY_MERGE=""
    [ "$MP_HEAD" = "$c" ] || stop shape why=second_parent_differs "merge=${m:0:8}" "commit=${MP_HEAD:0:8}"
    tip=$(git ls-remote origin "refs/heads/$STG" 2>/dev/null) || fail tag why=ls_remote_failed
    tip=$(awk 'NR == 1 {print $1}' <<<"$tip")
    if [ "$tip" = "$c" ]; then
        record_gate "$c"
        [ "$RC_COMMIT" = "$c" ] || stop record why=head_moved "commit=${RC_COMMIT:0:8}" "merged_head=${c:0:8}"
        parent=$RC_PARENT
    else
        pass tagged_resume staging_moved=yes record=not_rechecked
    fi
    checks "$MP_NUM" "$MP_HEAD"
    tag_message_parent || fail tag why=tag_message_unreadable
    [ -n "$TG_PARENT" ] || TG_PARENT=$parent
    [ -n "$TG_PARENT" ] || fail tag why=tag_message_unreadable
    printf 'CHECK already_final pass tag=v%s merge=%s parent=%s\n' "$VERSION" "${m:0:8}" "$TG_PARENT"
}

# tag <version>: tags the merge commit of the release pull request. The commit is the record
# commit; the merge is found two ways and they must agree. It checks the shape, the record for the
# commit that was actually merged and the CI checks, reads the title from the release notes, then
# runs do_tag.
cmd_tag() {
    local walk c ls local_peel have_local=no
    cmd_state
    case "$ST_WORD" in
        DONE)
            # The tag is in the development branch: its commit must still be a two-parent merge.
            shape "$ST_MERGE" "$(git rev-parse --verify -q "$ST_MERGE^2" || printf '%s' "$ST_MERGE")"
            printf 'CHECK already_final pass\n'
            return 0
            ;;
        TAGGED)
            tagged_resume
            return 0
            ;;
        MERGED) ;;
        *) stop select why=no_merged_pr "state=$ST_WORD" ;;
    esac
    if [ -z "$MP_COMMIT" ]; then
        find_merged_pr tag || stop select why=no_merged_pr "state=$ST_WORD"
    fi
    # shortcut: the first-parent walk reads only the newest 200 commits of the release branch;
    # replace it by the pull request's own merge commit alone if a release is ever older than that.
    c=$MP_HEAD
    record_gate "$c"
    [ "$RC_COMMIT" = "$c" ] || stop record why=head_moved "commit=${RC_COMMIT:0:8}" "merged_head=${c:0:8}"
    walk=$(git rev-list --first-parent --parents -n 200 "origin/$REL" 2>/dev/null |
        awk -v c="$RC_COMMIT" 'NF >= 3 && $3 == c { print $1; exit }')
    [ -n "$walk" ] || stop shape why=merge_not_found_by_walk "commit=${RC_COMMIT:0:8}"
    [ "$walk" = "$MP_COMMIT" ] || stop shape why=merge_commits_disagree "walk=${walk:0:8}" "pr=${MP_COMMIT:0:8}"
    shape "$walk" "$c"
    # The tag is permanent: in MERGED the prep legs (all but the tag-absent leg) stop before the tag.
    [ "$ST_WORD" != MERGED ] || prep_check --skip-tag
    # The title is the text after `Release vX.Y.Z - ` in the `title:` line of the notes at the record commit.
    TITLE=$(git show "$RC_COMMIT:docs/releases/v$VERSION.md" 2>/dev/null |
        sed -n "s/^title: \"Release v$VERSION - \(.*\)\"\$/\1/p" | head -n 1)
    { [ -n "$TITLE" ] && [[ "$TITLE" != *[[:cntrl:]]* ]]; } || prep_stop notes_title
    checks "$MP_NUM" "$MP_HEAD"
    # The remote tag is read last, after the record and CI checks. `state` found no tag in MERGED,
    # so a tag listed now appeared while this run read: that is a failed read, never a go-ahead
    # (the TAGGED path above is the one that ends already_final).
    ls=$(git ls-remote origin "refs/tags/v$VERSION" "refs/tags/v$VERSION^{}" 2>/dev/null) || fail tag why=ls_remote_failed
    [ -z "$ls" ] || fail tag why=tag_appeared
    if local_peel=$(git rev-parse --verify -q "refs/tags/v$VERSION^{commit}"); then
        [ "$local_peel" = "$walk" ] ||
            stop shape why=local_tag_elsewhere "peel=${local_peel:0:8}" "merge=${walk:0:8}" \
                "msg=an unpushed local tag points elsewhere; remove it by hand, this script never deletes or moves a tag"
        # A pushed tag is permanent, so a plain (not annotated) local tag is refused before the push.
        [ "$(git cat-file -t "refs/tags/v$VERSION" 2>/dev/null)" = tag ] ||
            stop shape why=local_tag_not_annotated "merge=${walk:0:8}" \
                "msg=an unpushed local tag is not annotated; remove it by hand, this script never deletes or moves a tag"
        have_local=yes
    fi
    do_tag "$walk" "$RC_PARENT" "$have_local"
}

parse_args() {
    [ $# -ge 2 ] || usage
    SUB=$1
    VERSION=$2
    shift 2
    case "$SUB" in
        state | open | before | merge | tag | wait | publish | back | close) ;;
        *) usage ;;
    esac
    [[ "$VERSION" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || usage
    while [ $# -gt 0 ]; do
        case "$1" in
            --pr)
                [ $# -ge 2 ] || usage
                [[ "$2" =~ ^[0-9]+$ ]] || usage
                PR_ARG=$2
                shift 2
                ;;
            --kind)
                [ $# -ge 2 ] || usage
                case "$2" in release | back) KIND=$2 ;; *) usage ;; esac
                shift 2
                ;;
            *) usage ;;
        esac
    done
    [ "$SUB" != wait ] || [ -n "$PR_ARG" ] || usage
}

main() {
    trap '[ -z "$WORK_FILE" ] || rm -f "$WORK_FILE"' EXIT
    parse_args "$@"
    ROOT=$(git rev-parse --show-toplevel 2>/dev/null) || stop origin why=not_a_repo
    cd "$ROOT" || stop origin why=not_a_repo
    origin_ok
    roles
    case "$SUB" in
        state) cmd_state ;;
        open) cmd_open ;;
        before) cmd_before ;;
        merge) cmd_merge ;;
        tag) cmd_tag ;;
        wait) cmd_wait ;;
        publish) cmd_publish ;;
        back) cmd_back ;;
        close) cmd_close ;;
    esac
}

# Run only when executed, so a test can source the file and call one helper.
if [ "${BASH_SOURCE[0]}" = "$0" ]; then
    main "$@"
fi
