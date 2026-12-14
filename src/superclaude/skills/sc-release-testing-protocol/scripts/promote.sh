#!/bin/bash
# promote.sh: put a tested commit X from the development branch onto the staging branch.
#
# Usage   : promote.sh check --commit <X> --development <role value> --staging <role value>
#                            --release <role value>
# Roles   : the three role arguments have no default and no file path; a missing one is a
#           usage error. The values come from the caller (SKILL.md Wave 0 reads the identity
#           file); this script never reads it and types no branch name. The remote is the
#           typed word origin; <R> (owner/repo) is read from the URL of origin.
#           promote.sh run --parent <P> --commit <X> --development <role value>
#                          --staging <role value> --release <role value>
#           promote.sh merge --pr <n> --development <role value> --staging <role value>
#                            --release <role value>
#           merge is steps 3 and 4 of run (the same wait_and_merge function) for a fix pull
#           request into the staging branch: it waits for the checks, then prints
#           WAITING needs_approval pr=<n> (exit 1) or merges pinned to the head and prints
#           MERGED pr=<n> commit=<M> head=<sha>, or already_final merge pr=<n> commit=<M>
#           for a pull request a person merged. It refuses gh_failed when the pull request
#           does not go into the staging branch. It makes no bookmark and no checkout.
# Output  : check prints one stdout line.
#   CHECK_OK commit=<40 hex> version=<V> tree=<40 hex>        exit 0
#   REFUSE <token>: <what to do>                              exit 1
#   usage text on stderr only                                 exit 2
#   run prints one line per step (done <step> ..., already_final <step> ..., among them
#   already_final open_pr pr=<n> when the pull request exists), then one of
#   NEXT open_pr (two commands follow), WAITING needs_approval pr=<n>   exit 1
#   PROMOTED commit=<M> source=<X> pr=<n>                               exit 0
#   or a REFUSE line. Cleanup problems are warning lines on stderr only.
# Tokens  : no_staging not_on_development already_on_staging version_not_ready
#           staging_differs release_not_contained (the six lines of check, in that order);
#           checks_not_green pr_head_moved tree_differs (run);
#           git_old gh_failed no_origin (generic, shared by every subcommand).
# Contract: no stdin read, no prompt. check changes no remote and no ref: it runs
#           git fetch --no-tags origin (remote-tracking copies only), read-only git calls
#           and one read of a gh api path under repos/<R>/.
#           run writes in this order and reads before every write: the branch
#           promote-<sha7> on origin (a bookmark at X), a temporary checkout of it made by
#           git worktree add -b (the owner's checkout is never switched), one merge of the
#           pull request (gh pr merge <n> --repo <R> --merge --match-head-commit <head>),
#           then the removal of the bookmark and the checkout. It never approves a pull
#           request and has no bypass. The checkout and the bookmark stay on NEXT open_pr,
#           WAITING needs_approval, checks_not_green and pr_head_moved.
# Test-only settings (environment): RELEASE_TESTING_POLL_SCRIPT replaces the search for
#           poll-ci-checks.sh; RELEASE_TESTING_POLL_BOUND (seconds, default 1800) and
#           RELEASE_TESTING_POLL_INTERVAL (seconds, default 30) shorten the CI wait.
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
VERSION=""
TREE_X=""
BM=""               # the bookmark branch promote-<sha7>
WT=""               # the temporary checkout of the bookmark
MERGE_SHA=""        # the merge commit M of the pull request
PRE_MERGE_CHECK=0   # 1: wait_and_merge repeats check before the merge (run sets it)
POLL=""
PR_STATE=""
PR_HEAD=""
PR_REVIEW=""
PR_MERGE_SHA=""
PR_URL=""
PR_BASE=""

# ---------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------

# usage_error <text>: usage text on stderr, exit 2.
usage_error() {
    printf 'promote.sh: %s\n' "$1" >&2
    printf '%s\n' \
        'usage: promote.sh check --commit <X> --development <role value> --staging <role value> --release <role value>' \
        '       promote.sh run --parent <P> --commit <X> --development <role value> --staging <role value> --release <role value>' \
        '       promote.sh merge --pr <n> --development <role value> --staging <role value> --release <role value>' >&2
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
        refuse gh_failed "git ls-remote --tags origin failed"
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

# resolve_commit: X = the full sha of --commit, or refuse not_on_development.
resolve_commit() {
    X=$(git rev-parse --verify --quiet "${COMMIT}^{commit}" </dev/null 2>/dev/null) ||
        refuse not_on_development "$COMMIT is not a commit in this checkout, so it is not on the development branch ($DEV)."
}

# do_check: the six lines of D3.2. Sets X, VERSION and TREE_X, prints nothing, refuses on a
# failed line. Shared by check and by run (which repeats it before the merge).
do_check() {
    local out rc merged printed

    # The fetch only refreshes the remote-tracking copies (no tags, so no local tag appears).
    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"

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
    resolve_commit
    is_ancestor "$X" "origin/$DEV" ||
        refuse not_on_development "${X:0:7} is not on the development branch ($DEV) of origin: pass a commit that development holds."

    # Line 3: X is not already an ancestor of the staging branch.
    is_ancestor "$X" "origin/$STG"
    rc=$?
    if [ "$rc" -eq 0 ]; then
        refuse already_on_staging "${X:0:7} is already on the staging branch ($STG): there is nothing to promote."
    elif [ "$rc" -ne 1 ]; then
        refuse gh_failed "git merge-base --is-ancestor failed on ${X:0:7} and origin/$STG"
    fi

    # Line 4: version files, changelog, tag.
    VERSION=""
    check_version_files

    # Line 5: putting X on staging adds nothing and loses nothing. A conflict exits 1 and a
    # different tree exits 0, so the exit code is tested first, then the printed tree.
    TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
        refuse gh_failed "cannot read the tree of ${X:0:7}"
    merged=$(git merge-tree --write-tree "origin/$STG" "$X" </dev/null 2>/dev/null)
    rc=$?
    case "$rc" in
        0) ;;
        1) refuse staging_differs "merging ${X:0:7} into the staging branch ($STG) conflicts: staging holds changes development lacks. Open a pull request from staging into development, a person merges it, then run again." ;;
        *) refuse gh_failed "git merge-tree --write-tree failed (exit $rc)" ;;
    esac
    printed=${merged%%$'\n'*}
    if [ "$printed" != "$TREE_X" ]; then
        refuse staging_differs "staging holds changes development lacks: open a pull request from staging into development, a person merges it, then run again."
    fi

    # Line 6: the release branch is an ancestor of X.
    is_ancestor "origin/$REL" "$X" ||
        refuse release_not_contained "the release branch ($REL) holds changes ${X:0:7} lacks: merge the release branch into development first, then pick a newer commit."
}

cmd_check() {
    parse_flags "commit development staging release" "$@"
    need_set commit development staging release
    preflight
    do_check
    printf 'CHECK_OK commit=%s version=%s tree=%s\n' "$X" "$VERSION" "$TREE_X"
}

# ---------------------------------------------------------------------------
# Pull request helpers (shared by run and, later, merge)
# ---------------------------------------------------------------------------

# read_pr <n>: one gh pr view. Sets PR_STATE, PR_HEAD, PR_REVIEW, PR_MERGE_SHA, PR_URL, PR_BASE.
read_pr() {
    local json
    json=$(gh pr view "$1" --repo "$R" --json state,headRefOid,reviewDecision,mergeCommit,url,baseRefName </dev/null 2>&1) ||
        refuse gh_failed "gh pr view $1 failed: ${json:-no message}"
    jq -e . <<<"$json" >/dev/null 2>&1 || refuse gh_failed "gh pr view $1 printed no JSON"
    PR_STATE=$(jq -r '.state // ""' <<<"$json")
    PR_HEAD=$(jq -r '.headRefOid // ""' <<<"$json")
    PR_REVIEW=$(jq -r '.reviewDecision // ""' <<<"$json")
    PR_MERGE_SHA=$(jq -r '.mergeCommit.oid // ""' <<<"$json")
    PR_URL=$(jq -r '.url // ""' <<<"$json")
    PR_BASE=$(jq -r '.baseRefName // ""' <<<"$json")
}

# find_pr: the pull request from the bookmark into the staging branch that is MERGED or OPEN
# (a closed, unmerged one is ignored; a merged one wins). Sets PR (empty when none) and
# PR_STATE. A pull request whose URL is not under origin is refused.
find_pr() {
    local json url
    json=$(gh pr list --repo "$R" --head "$BM" --base "$STG" --state all --limit 30 --json number,state,url </dev/null 2>&1) ||
        refuse gh_failed "gh pr list failed: ${json:-no message}"
    jq -e 'type == "array"' <<<"$json" >/dev/null 2>&1 || refuse gh_failed "gh pr list printed no JSON array"
    PR=$(jq -r '(map(select(.state == "MERGED")) + map(select(.state == "OPEN")))[0].number // empty' <<<"$json")
    PR_STATE=""
    [ -n "$PR" ] || return 0
    PR_STATE=$(jq -r --argjson n "$PR" 'map(select(.number == $n))[0].state' <<<"$json")
    url=$(jq -r --argjson n "$PR" 'map(select(.number == $n))[0].url' <<<"$json")
    [ "$url" = "https://github.com/$R/pull/$PR" ] ||
        refuse gh_failed "pull request $PR has the URL $url, which is not a pull request of origin ($R)"
}

# find_poll_script: POLL = the one-poll script of pr-submit. RELEASE_TESTING_POLL_SCRIPT
# replaces the search and exists for the tests only.
find_poll_script() {
    local cand top
    POLL=${RELEASE_TESTING_POLL_SCRIPT:-}
    if [ -z "$POLL" ]; then
        top=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) || top=""
        for cand in \
            "$HOME/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh" \
            "$top/.claude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh"; do
            if [ -f "$cand" ]; then
                POLL=$cand
                break
            fi
        done
    fi
    [ -n "$POLL" ] && [ -f "$POLL" ] ||
        refuse gh_failed "cannot find poll-ci-checks.sh under ~/.claude/skills/sc-pr-submit-protocol/scripts/ or the project .claude/skills/sc-pr-submit-protocol/scripts/"
}

# now_s: the time in seconds since the epoch, with a fraction where date supports %N.
now_s() {
    local t
    t=$(date +%s.%N 2>/dev/null)
    [[ "$t" =~ ^[0-9]+\.[0-9]+$ ]] || t=$(date +%s)
    printf '%s\n' "$t"
}

# check_base_is_staging <pr>: after read_pr. Refuses unless the pull request goes into the staging
# branch (the merge call is pinned to the head with --match-head-commit, not to the base).
check_base_is_staging() {
    [ "$PR_BASE" = "$STG" ] ||
        refuse gh_failed "pull request $1 now goes into ${PR_BASE:-an unknown branch}, not into the staging branch ($STG): its base is not the staging branch. Nothing was merged. Check the pull request, then run again."
}

# wait_and_merge <pr> <expected head or empty>: steps 3 and 4 of D3.3, shared by run and merge.
#   - merged already: prints already_final and sets MERGE_SHA (no wait, no write);
#   - waits for the checks of the head. After each poll that is not green it measures the wall
#     time since the first poll (so the run time of a poll counts) and stops when that time has
#     reached RELEASE_TESTING_POLL_BOUND seconds (default 1800); otherwise it sleeps
#     RELEASE_TESTING_POLL_INTERVAL seconds (default 30) and polls again. The bound is only
#     tested after a poll, so the wait can pass it by up to one interval plus one poll; at
#     least one poll always happens. Both settings exist so the tests can shorten them.
#     A red check, or no run of the Tests workflow in time, refuses checks_not_green; a head
#     that is not the expected one (or, with no expected head, not the head first read)
#     refuses pr_head_moved;
#   - repeats check first when PRE_MERGE_CHECK is 1 (run does, merge does not);
#   - a pull request without an approving review prints WAITING needs_approval and exits 1;
#   - otherwise merges pinned to the head and sets MERGE_SHA. It never approves anything.
wait_and_merge() {
    local pr=$1 expect=$2 bound interval start elapsed green=0 why out state head failed
    read_pr "$pr"
    # The base is bound to the staging branch itself on every read of this function, never to a
    # value remembered from an earlier read, and before the already-merged shortcut: a pull
    # request retargeted and merged elsewhere is not an already-final promotion.
    check_base_is_staging "$pr"
    if wait_merged "$pr"; then
        return 0
    fi
    if [ -n "$expect" ] && [ "$PR_HEAD" != "$expect" ]; then
        refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Close that pull request and run again."
    fi
    expect=$PR_HEAD

    bound=${RELEASE_TESTING_POLL_BOUND:-1800}
    interval=${RELEASE_TESTING_POLL_INTERVAL:-30}
    [[ "$bound" =~ ^[0-9]+(\.[0-9]+)?$ ]] && [[ "$interval" =~ ^[0-9]+(\.[0-9]+)?$ ]] ||
        usage_error "RELEASE_TESTING_POLL_BOUND and RELEASE_TESTING_POLL_INTERVAL must be numbers of seconds"
    find_poll_script

    why="no poll answered"
    start=$(now_s)
    elapsed=0
    while :; do
        out=$(bash "$POLL" --pr "$pr" --repo "$R" </dev/null 2>/dev/null) ||
            refuse gh_failed "poll-ci-checks.sh failed on pull request $pr"
        state=$(jq -r '.state // ""' <<<"$out" 2>/dev/null) ||
            refuse gh_failed "poll-ci-checks.sh printed no JSON for pull request $pr"
        head=$(jq -r '.head_sha // ""' <<<"$out")
        case "$state" in
            findings)
                failed=$(jq -r '[.checks[]? | select(.bucket == "fail" or .bucket == "cancel") | .name] | join(", ")' <<<"$out")
                refuse checks_not_green "the checks of pull request $pr are red${failed:+ ($failed)}: fix the cause, then run again."
                ;;
            clean)
                if jq -e 'any(.checks[]?; .workflow == "Tests")' <<<"$out" >/dev/null 2>&1; then
                    green=1
                    break
                fi
                why="no run of the Tests workflow is listed on pull request $pr"
                ;;
            *) why="the checks of pull request $pr are still running" ;;
        esac
        # The bound is wall time, so the run time of each poll counts; one poll always happens.
        elapsed=$(awk -v s="$start" -v n="$(now_s)" 'BEGIN { print n - s }')
        awk -v e="$elapsed" -v b="$bound" 'BEGIN { exit !(e >= b) }' && break
        sleep "$interval"
    done
    [ "$green" -eq 1 ] || refuse checks_not_green "$why after waiting $(awk -v e="$elapsed" 'BEGIN { printf "%.0f", e }') seconds (the bound is ${bound}): run again when the Tests workflow has finished."
    [ "$head" = "$expect" ] ||
        refuse pr_head_moved "the checks ran on ${head:0:7}, not on the head ${expect:0:7} of pull request $pr: a push changed it. Run again."

    # Read first again: a person may have merged it, or pushed, while the checks ran.
    read_pr "$pr"
    # The head pin does not pin the base: a base switched during the wait would merge the pull
    # request into another branch (release included), or leave it merged there.
    check_base_is_staging "$pr"
    if wait_merged "$pr"; then
        return 0
    fi
    [ "$PR_HEAD" = "$expect" ] ||
        refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Run again."
    if [ "$PRE_MERGE_CHECK" -eq 1 ]; then
        do_check
    fi
    # The last read before the merge call, after the slow check: the base, the state, the head
    # and the approval are all taken from it, so the window left is the call itself.
    read_pr "$pr"
    check_base_is_staging "$pr"
    if wait_merged "$pr"; then
        return 0
    fi
    [ "$PR_HEAD" = "$expect" ] ||
        refuse pr_head_moved "pull request $pr has the head ${PR_HEAD:0:7} instead of ${expect:0:7}: a push changed it. Run again."
    if [ "$PR_REVIEW" != "APPROVED" ]; then
        printf 'WAITING needs_approval pr=%s\n' "$pr"
        printf 'a reviewer or the owner approves or merges %s by hand (this script never approves and has no bypass); then run the same command again.\n' "$PR_URL"
        exit 1
    fi
    out=$(gh pr merge "$pr" --repo "$R" --merge --match-head-commit "$expect" </dev/null 2>&1) ||
        refuse gh_failed "gh pr merge $pr failed: ${out:-no message}"
    read_pr "$pr"
    { [ "$PR_STATE" = "MERGED" ] && [ -n "$PR_MERGE_SHA" ]; } ||
        refuse gh_failed "gh pr merge $pr returned, but the pull request is $PR_STATE with no merge commit"
    # A base switched inside the merge call itself cannot be stopped from here, but it must not
    # be reported as a promotion: the merge went into another branch.
    [ "$PR_BASE" = "$STG" ] ||
        refuse gh_failed "pull request $pr was merged (commit ${PR_MERGE_SHA:0:7}) into ${PR_BASE:-an unknown branch}, not into the staging branch ($STG): its base changed at the last moment. Nothing was promoted; check both branches by hand."
    MERGE_SHA=$PR_MERGE_SHA
    printf 'MERGED pr=%s commit=%s head=%s\n' "$pr" "$MERGE_SHA" "$expect"
}

# wait_merged <pr>: after read_pr. True (and sets MERGE_SHA, prints already_final) when the
# pull request is MERGED; refuses when it is closed unmerged; false when it is open.
wait_merged() {
    case "$PR_STATE" in
        OPEN) return 1 ;;
        MERGED)
            [ -n "$PR_MERGE_SHA" ] || refuse gh_failed "pull request $1 is merged but gh printed no merge commit"
            MERGE_SHA=$PR_MERGE_SHA
            printf 'already_final merge pr=%s commit=%s\n' "$1" "$MERGE_SHA"
            return 0
            ;;
        *) refuse gh_failed "pull request $1 is $PR_STATE: it was closed without a merge." ;;
    esac
}

# ---------------------------------------------------------------------------
# run
# ---------------------------------------------------------------------------

# worktree_of <branch>: the path of the checkout that has the branch checked out, if any.
worktree_of() {
    git worktree list --porcelain </dev/null 2>/dev/null |
        awk -v b="refs/heads/$1" '$1 == "worktree" { p = substr($0, 10) } $1 == "branch" && $2 == b { print p; exit }'
}

# remote_tip <branch>: the sha of the branch on origin, empty when it has none.
remote_tip() {
    local out
    out=$(git ls-remote origin "refs/heads/$1" </dev/null 2>/dev/null) || return 1
    printf '%s\n' "${out%%[[:space:]]*}"
}

# step_bookmark (step 1, first half): the branch promote-<sha7> on origin at X.
step_bookmark() {
    local tip
    tip=$(remote_tip "$BM") || refuse gh_failed "git ls-remote origin failed"
    if [ -z "$tip" ]; then
        git push origin "$X:refs/heads/$BM" </dev/null >/dev/null 2>&1 ||
            refuse gh_failed "pushing the bookmark $BM to origin failed (the staging rules may refuse a promote-* branch)"
        printf 'done bookmark branch=%s commit=%s\n' "$BM" "$X"
    elif [ "$tip" = "$X" ]; then
        printf 'already_final bookmark branch=%s commit=%s\n' "$BM" "$X"
    else
        refuse pr_head_moved "the bookmark $BM on origin is at ${tip:0:7}, not at ${X:0:7}: a stray push changed it. Delete it, then run again."
    fi
}

# step_checkout (step 1, second half): the temporary checkout of the bookmark, for pr-submit.
# The owner's checkout is never switched.
step_checkout() {
    local path tip
    path=$(worktree_of "$BM")
    if [ -n "$path" ]; then
        WT=$path
        printf 'already_final checkout path=%s\n' "$WT"
        return 0
    fi
    WT=$(mktemp -d "${TMPDIR:-/tmp}/promote-${X:0:7}.XXXXXX") || refuse gh_failed "cannot make a temporary folder"
    if git rev-parse --verify --quiet "refs/heads/$BM" </dev/null >/dev/null 2>&1; then
        tip=$(git rev-parse "refs/heads/$BM" </dev/null 2>/dev/null)
        if [ "$tip" != "$X" ]; then
            rmdir "$WT"
            refuse pr_head_moved "the local branch $BM is at ${tip:0:7}, not at ${X:0:7}: delete it, then run again."
        fi
        git worktree add "$WT" "$BM" </dev/null >/dev/null 2>&1 ||
            { rmdir "$WT"; refuse gh_failed "git worktree add failed for $BM"; }
    else
        git worktree add -b "$BM" "$WT" "$X" </dev/null >/dev/null 2>&1 ||
            { rmdir "$WT"; refuse gh_failed "git worktree add -b $BM failed"; }
    fi
    printf 'done checkout path=%s\n' "$WT"
}

# step_verify (step 5): the merge commit has X as its second parent and the tree of X.
step_verify() {
    local second tree_m shown
    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
    git rev-parse --verify --quiet "${MERGE_SHA}^{commit}" </dev/null >/dev/null 2>&1 ||
        refuse gh_failed "the merge commit ${MERGE_SHA:0:7} is not in this checkout after a fetch"
    second=$(git rev-parse --verify --quiet "${MERGE_SHA}^2" </dev/null 2>/dev/null) || second=""
    tree_m=$(git rev-parse --verify "${MERGE_SHA}^{tree}" </dev/null 2>/dev/null) || tree_m=""
    TREE_X=$(git rev-parse --verify "${X}^{tree}" </dev/null 2>/dev/null) ||
        refuse gh_failed "cannot read the tree of ${X:0:7}"
    shown=${second:0:7}
    [ "$second" = "$X" ] ||
        refuse tree_differs "the merge commit ${MERGE_SHA:0:7} does not have ${X:0:7} as its second parent (it has ${shown:-none}): do not release it; the owner decides."
    [ "$tree_m" = "$TREE_X" ] ||
        refuse tree_differs "the merge commit ${MERGE_SHA:0:7} holds the tree ${tree_m:0:7}, not the tree ${TREE_X:0:7} of ${X:0:7}: do not release it; the owner decides."
    printf 'done verify commit=%s source=%s tree=%s\n' "$MERGE_SHA" "$X" "$TREE_X"
}

# step_cleanup (step 6): delete the bookmark and remove the temporary checkout. A failure is
# a warning on stderr, never a refusal.
step_cleanup() {
    local tip path
    if tip=$(remote_tip "$BM"); then
        if [ -z "$tip" ]; then
            printf 'already_final cleanup bookmark=%s\n' "$BM"
        elif [ "$tip" = "$X" ]; then
            git push origin --delete "$BM" </dev/null >/dev/null 2>&1 ||
                printf 'warning: could not delete the bookmark %s on origin; delete it by hand\n' "$BM" >&2
        else
            printf 'warning: the bookmark %s on origin is at %s, not at %s; left in place\n' "$BM" "${tip:0:7}" "${X:0:7}" >&2
        fi
    else
        printf 'warning: could not read the bookmark %s on origin; left in place\n' "$BM" >&2
    fi
    path=$(worktree_of "$BM")
    if [ -n "$path" ]; then
        git worktree remove "$path" </dev/null >/dev/null 2>&1 ||
            printf 'warning: could not remove the temporary checkout %s; remove it by hand\n' "$path" >&2
    fi
    # The local branch was made by step 1 at X; remove it only while it still is at X.
    if [ -z "$(worktree_of "$BM")" ] && [ "$(git rev-parse --verify --quiet "refs/heads/$BM" </dev/null 2>/dev/null)" = "$X" ]; then
        git branch -D "$BM" </dev/null >/dev/null 2>&1 ||
            printf 'warning: could not delete the local branch %s\n' "$BM" >&2
    fi
}

cmd_run() {
    parse_flags "parent commit development staging release" "$@"
    need_set parent commit development staging release
    preflight
    git fetch --quiet --no-tags origin </dev/null >/dev/null 2>&1 || refuse gh_failed "git fetch origin failed"
    resolve_commit
    BM="promote-${X:0:7}"
    PRE_MERGE_CHECK=1

    # Read first: a merged pull request goes straight to step 5 (no bookmark, no checkout).
    find_pr
    if [ "$PR_STATE" != "MERGED" ]; then
        step_bookmark
        step_checkout
        if [ -z "$PR" ]; then
            # The review log goes next to the checkout, not into it: step_cleanup removes the
            # checkout, and row R1 reads the log of this pull request after the promotion.
            printf 'NEXT open_pr\n'
            printf 'cd %s\n' "$WT"
            printf '/sc:pr-submit --monitor 3 --frozen-head --head %s --base %s --output-dir %s-pr-monitor --title "Promote %s to %s" --body "Promotes %s from %s onto %s for release testing. Parent: #%s"\n' \
                "$BM" "$STG" "$WT" "${X:0:7}" "$STG" "$X" "$DEV" "$STG" "$PARENT"
            printf 'when the pull request is open, run this same promote.sh run command again.\n'
            exit 1
        fi
        printf 'already_final open_pr pr=%s\n' "$PR"
    fi
    wait_and_merge "$PR" "$X"
    step_verify
    step_cleanup
    printf 'PROMOTED commit=%s source=%s pr=%s\n' "$MERGE_SHA" "$X" "$PR"
}

# ---------------------------------------------------------------------------
# merge
# ---------------------------------------------------------------------------

# cmd_merge: steps 3 and 4 of run as one command, for a fix pull request into the staging
# branch. It calls the same wait_and_merge as run (with no expected head and no repeated
# check) and adds one safety read: the number comes from the caller, so the pull request
# must go into the staging branch (run finds its pull request by that base).
cmd_merge() {
    parse_flags "pr development staging release" "$@"
    need_set pr development staging release
    origin_repo
    read_pr "$PR"
    [ "$PR_BASE" = "$STG" ] ||
        refuse gh_failed "pull request $PR goes into ${PR_BASE:-an unknown branch}, not into the staging branch ($STG): this command merges only fix pull requests into staging. Check the number."
    wait_and_merge "$PR" ""
}

# ---------------------------------------------------------------------------
# Dispatcher: one function per subcommand.
# ---------------------------------------------------------------------------

dispatch() {
    if [ $# -eq 0 ]; then
        usage_error "a subcommand is needed (check, run or merge)"
    fi
    SUBCMD=$1
    shift
    case "$SUBCMD" in
        check) cmd_check "$@" ;;
        run) cmd_run "$@" ;;
        merge) cmd_merge "$@" ;;
        *) usage_error "unknown subcommand: $SUBCMD" ;;
    esac
}

dispatch "$@"
