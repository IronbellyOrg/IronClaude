#!/bin/bash
# promote.sh: put a tested commit X from the development branch onto the staging branch.
#
# Usage   : promote.sh check --commit <X> --development <role value> --staging <role value>
#                            --release <role value>
# Roles   : the three role arguments have no default and no file path; a missing one is a
#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
#           file); this script never reads it and types no branch name. The remote is the
#           typed word origin; <R> (owner/repo) is read from the URL of origin.
# Output  : one stdout line.
#   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
#   REFUSE <token>: <what to do>                              exit 1
#   usage text on stderr only                                 exit 2
# Tokens  : no_staging not_on_development already_on_staging version_not_ready
#           staging_differs release_not_contained (the six lines of check, in that order);
#           git_old gh_failed git_failed no_origin (generic, shared by every subcommand).
# Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
#           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
#           and one read of a gh api path under repos/<R>/.
#
# Layout  : one cmd_<name> function per subcommand and small shared helpers, so later
#           subcommands (run, merge) are added to dispatch() without touching check.

set -u -o pipefail

SUBCMD=""
DEV=""
STG=""
REL=""
COMMIT=""
PARENT=""
PR=""
R=""
X=""

# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

# usage_error <text>: usage text on stderr, exit 2.
usage_error() {
    printf 'promote.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' >&2
    exit 2
}

# refuse <token> <text>: the one REFUSE line on stdout, exit 1.
refuse() {
    printf 'REFUSE %s: %s\n' "$1" "$2"
    exit 1
}

# parse_flags <allowed names, space separated> <args...>
# Fills DEV, STG, REL, COMMIT, PARENT, PR. Every value is checked here so no later git
# or gh call can see an option-shaped or odd-looking value.
parse_flags() {
    local allowed=" $1 " name value
    shift
    while [ $# -gt 0 ]; do
        case "$1" in
            --development | --staging | --release | --commit | --parent | --pr) ;;
            *) usage_error "unknown argument: $1" ;;
        esac
        name=${1#--}
        case "$allowed" in
            *" $name "*) ;;
            *) usage_error "$1 is not an option of $SUBCMD" ;;
        esac
        [ $# -ge 2 ] || usage_error "$1 needs a value"
        value=$2
        [ -n "$value" ] || usage_error "$1 needs a value"
        case "$name" in
            development | staging | release)
                [[ "$value" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$value" != -* ]] && [[ "$value" != *..* ]] ||
                    usage_error "the value of $1 is not a branch name"
                ;;
            commit)
                [[ "$value" =~ ^[0-9a-fA-F]{7,40}$ ]] || usage_error "--commit needs a commit sha (7 to 40 hex digits)"
                ;;
            parent | pr)
                [[ "$value" =~ ^[0-9]+$ ]] || usage_error "$1 needs an issue or pull request number"
                ;;
        esac
        case "$name" in
            development) DEV=$value ;;
            staging) STG=$value ;;
            release) REL=$value ;;
            commit) COMMIT=$value ;;
            parent) PARENT=$value ;;
            pr) PR=$value ;;
        esac
        shift 2
    done
}

# need_set <names...>: usage error when one of the named options was not given.
need_set() {
    local n v
    for n in "$@"; do
        case "$n" in
            development) v=$DEV ;;
            staging) v=$STG ;;
            release) v=$REL ;;
            commit) v=$COMMIT ;;
            parent) v=$PARENT ;;
            pr) v=$PR ;;
            *) v="" ;;
        esac
        [ -n "$v" ] || usage_error "missing --$n"
    done
}

# need_git_version: git 2.38 or newer ('git merge-tree --write-tree').
need_git_version() {
    local v maj rest min
    v=$(git --version 2>/dev/null </dev/null) || refuse git_old "cannot run git"
    v=${v#git version }
    maj=${v%%.*}
    rest=${v#*.}
    min=${rest%%.*}
    case "$maj$min" in
        '' | *[!0-9]*) refuse git_old "cannot read the git version: $v" ;;
    esac
    if [ "$maj" -lt 2 ] || { [ "$maj" -eq 2 ] && [ "$min" -lt 38 ]; }; then
        refuse git_old "git $maj.$min is too old: 'git merge-tree --write-tree' needs git 2.38 or newer"
    fi
}

# origin_repo: R = owner/repo, read from the URL of origin.
origin_repo() {
    local url
    url=$(git remote get-url origin 2>/dev/null </dev/null) || refuse no_origin "this checkout has no remote named origin"
    url=${url%.git}
    url=${url#git@github.com:}
    url=${url#https://github.com/}
    url=${url#ssh://git@github.com/}
    [[ "$url" =~ ^[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+$ ]] ||
        refuse no_origin "cannot read a GitHub owner/repo from the URL of origin"
    R=$url
}

# preflight: what every subcommand needs before its first read.
preflight() {
    need_git_version
    origin_repo
}

# is_ancestor <a> <b>: exit status of git merge-base --is-ancestor (0 yes, 1 no, other error).
is_ancestor() {
    git merge-base --is-ancestor "$1" "$2" </dev/null >/dev/null 2>&1
}

# file_at <path>: the content of <path> at X (empty when the file is absent there).
file_at() {
    git show "${X}:$1" 2>/dev/null </dev/null
}

# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------

# check_version_files: line 4 of D3.2. Refuses version_not_ready in its three cases.
check_version_files() {
    local sha7=${X:0:7} v_py v_init v_log bad="" file ver entries tags
    v_py=$(file_at pyproject.toml | awk '/^version[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
    v_init=$(file_at src/superclaude/__init__.py | awk '/^__version__[ \t]*=[ \t]*"/ { split($0, a, "\""); print a[2]; exit }')
    v_log=$(file_at CHANGELOG.md | awk '/^## \[[0-9]/ { s = $0; sub(/^## \[/, "", s); sub(/\].*/, "", s); print s; exit }')

    # Case 3: the three version files differ. pyproject.toml is the reference.
    if [ -z "$v_py" ]; then
        refuse version_not_ready "on $sha7 pyproject.toml has no version line; fix it, then run '/sc:release-prep V' for the intended version V."
    fi
    for file in src/superclaude/__init__.py CHANGELOG.md; do
        case "$file" in
            CHANGELOG.md) ver=$v_log ;;
            *) ver=$v_init ;;
        esac
        if [ "$ver" != "$v_py" ]; then
            bad="${bad}${bad:+; }$file says ${ver:-nothing readable}"
        fi
    done
    if [ -n "$bad" ]; then
        refuse version_not_ready "on $sha7 $bad but pyproject.toml says $v_py; run '/sc:release-prep $v_py' so the three version files agree."
    fi
    VERSION=$v_py

    # Case 2: the tag already exists (checked before the entries case: a tagged version
    # with new entries means the next release has not been prepared, not that prep is open).
    tags=$(git ls-remote --tags origin "refs/tags/v$VERSION" </dev/null 2>/dev/null) ||
        refuse git_failed "git ls-remote --tags origin failed"
    if [ -n "$tags" ]; then
        refuse version_not_ready "tag v$VERSION exists, so no release prep is merged on $sha7; start the next release with '/sc:release-prep' (no version prints a proposal)."
    fi

    # Case 1: '## [Unreleased]' still holds entries (a line that is not a heading or comment).
    entries=$(file_at CHANGELOG.md | awk '
        /^## \[Unreleased\]/ { in_u = 1; next }
        /^## \[/ { in_u = 0 }
        in_u && NF && $0 !~ /^#/ && $0 !~ /^<!--/ { n++ }
        END { print n + 0 }')
    if [ "$entries" -gt 0 ]; then
        refuse version_not_ready "on $sha7 pyproject.toml says $VERSION but '## [Unreleased]' still holds entries. If the prep PR for $VERSION is merged and development moved since, run '/sc:release-prep $VERSION' (it prints the prep merge sha) and rerun '/sc:release-testing --commit <that sha>'. If prep is not merged, run '/sc:release-prep $VERSION' and merge its PR first."
    fi
}

cmd_check() {
    local out rc tree_x merged printed
    parse_flags "commit development staging release" "$@"
    need_set commit development staging release
    preflight

    # The fetch only refreshes the remote-tracking copies (no tags, so no local tag appears).
    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse git_failed "git fetch origin failed"

    # Line 1: the staging branch exists on the remote.
    out=$(gh api "repos/$R/git/ref/heads/$STG" --silent </dev/null 2>&1)
    rc=$?
    if [ "$rc" -ne 0 ]; then
        case "$out" in
            *"HTTP 404"* | *"Not Found"*)
                refuse no_staging "origin has no staging branch ($STG): create it (the staging branch is a prerequisite of this skill), then run again."
                ;;
            *) refuse gh_failed "gh api repos/$R/git/ref/heads/$STG failed: ${out:-no message}" ;;
        esac
    fi
    git rev-parse --verify --quiet "refs/remotes/origin/$STG" </dev/null >/dev/null 2>&1 ||
        refuse no_staging "origin lists the staging branch ($STG) but the fetch did not bring it; run again."

    # Line 2: X is an ancestor of the development branch.
    X=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
    is_ancestor "$X" "origin/$DEV" ||
        refuse not_on_development "${X:0:7} is not on the development branch ($DEV) of origin: pass a commit that development holds."

    # Line 3: X is not already an ancestor of the staging branch.
    is_ancestor "$X" "origin/$STG"
    rc=$?
    if [ "$rc" -eq 0 ]; then
        refuse already_on_staging "${X:0:7} is already on the staging branch ($STG): there is nothing to promote."
    elif [ "$rc" -ne 1 ]; then
        refuse git_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
    fi

    # Line 4: version files, changelog, tag.
    VERSION=""
    check_version_files

    # Line 5: putting X on staging adds nothing and loses nothing. A conflict exits 1 and a
    # different tree exits 0, so the exit code is tested first, then the printed tree.
    tree_x=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
        refuse git_failed "cannot read the tree of ${X:0:7}"
    merged=$(git merge-tree --write-tree "origin/$STG" "$X" </dev/null 2>/dev/null)
    rc=$?
    case "$rc" in
        0) ;;
        1) refuse staging_differs "merging ${X:0:7} into the staging branch ($STG) conflicts: staging holds changes development lacks. Open a pull request from staging into development, a person merges it, then run again." ;;
        *) refuse git_failed "git merge-tree --write-tree failed (exit $rc)" ;;
    esac
    printed=${merged%%$'\n'*}
    if [ "$printed" != "$tree_x" ]; then
        refuse staging_differs "staging holds changes development lacks: open a pull request from staging into development, a person merges it, then run again."
    fi

    # Line 6: the release branch is an ancestor of X.
    is_ancestor "origin/$REL" "$X" ||
        refuse release_not_contained "the release branch ($REL) holds changes ${X:0:7} lacks: merge the release branch into development first, then pick a newer commit."

    printf 'CHECK_OK commit=%s version=%s tree=%s\n' "$X" "$VERSION" "$tree_x"
}

# ---------------------------------------------------------------------------
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (check)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        check) cmd_check "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
