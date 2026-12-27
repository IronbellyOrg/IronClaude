#!/usr/bin/env bash
# guarded_git.sh <project-path> <question> [option ...]
#
# Asks git one fixed question about the repository that holds <project-path>, without
# loading any setting stored in that repository. It builds a private git folder with
# its own settings file and links to the repository's stored data, and points git at
# that folder. The reasons and the list of what this closes are in refs/git-guard.md.
#
# Questions: is-repo, status, diff, log, ls-files, "stash list", "branch --show-current".
# Exit status: 0 answered; 2 a question or word this script does not accept;
# 3 not a repository (every question but is-repo, which prints "false" with status 0);
# 4 not checked, with one line "guarded_git.sh: not checked: <reason>" on stderr;
# any other status is git's own.
set -u
unset CDPATH

ME=guarded_git.sh
NL='
'
PRIV=''
trap '[ -z "$PRIV" ] || rm -rf -- "$PRIV"' EXIT
trap 'exit 130' HUP INT TERM

refuse() {
    printf '%s: refused: %s\n' "$ME" "$1" >&2
    exit 2
}

# --- Arguments: only fixed questions and option words; git is not started for others.
if [ $# -lt 2 ]; then
    printf '%s: usage: %s <project-path> <question> [option ...]\n' "$ME" "$ME" >&2
    exit 2
fi
PROJECT=$1
Q=$2
shift 2
case "$Q" in
    is-repo | status | diff | log | ls-files) ;;
    stash)
        [ "${1-}" = list ] || refuse "${1-stash}"
        shift
        Q='stash list'
        ;;
    branch)
        [ "${1-}" = --show-current ] || refuse "${1-branch}"
        shift
        Q='branch --show-current'
        ;;
    *) refuse "$Q" ;;
esac
n=$#
i=0
prev=''
for word in "$@"; do
    i=$((i + 1))
    case "$word" in
        --short | --porcelain | --stat | --shortstat | --staged | --cached) ;;
        --oneline | --others | --exclude-standard) ;;
        '--format=%ci %h %s') ;;
        --) { [ "$i" -eq $((n - 1)) ] && [ "${!n}" = . ]; } || refuse "$word" ;;
        .) { [ "$i" -eq "$n" ] && [ "$n" -ge 2 ] && [ "$prev" = -- ]; } || refuse "$word" ;;
        -[0-9]*) case "${word#-}" in *[!0-9]*) refuse "$word" ;; esac ;;
        *) refuse "$word" ;;
    esac
    prev=$word
done

not_checked() {
    printf '%s: not checked: %s\n' "$ME" "$1" >&2
    [ "$Q" != is-repo ] || printf 'false\n'
    exit 4
}
no_repository() {
    [ "$Q" != is-repo ] || { printf 'false\n'; exit 0; }
    exit 3
}
NO_GIT_FOLDER='the .git entry names no git folder'
UNREADABLE="the repository's settings cannot be read"
FORMAT='the repository uses a format this check does not read'
OTHER_TREE="the repository's settings name another work tree"
FILTER_SET='a git filter program may be set'

if ! cd -- "$PROJECT" 2>/dev/null; then
    printf '%s: refused: cannot open the folder %s\n' "$ME" "$PROJECT" >&2
    exit 2
fi
PROJECT=$(pwd -P)

if stat -c %u / >/dev/null 2>&1; then STAT_OPT=-c; else STAT_OPT=-f; fi
# number_of <format> <path>: the owner (%u) or device (%d) number of a path.
number_of() {
    local value
    value=$(stat "$STAT_OPT" "$1" "$2" 2>/dev/null) || return 1
    case "$value" in '' | *[!0-9]*) return 1 ;; esac
    printf '%s' "$value"
}
first_line() {
    LINE=''
    [ -f "$1" ] && [ -r "$1" ] || return 1
    IFS= read -r LINE <"$1" 2>/dev/null || [ -n "$LINE" ]
}
# only_line <file>: the file's one line in LINE. git reads such a file whole, as one
# path, so anything other than line ends after the first line fails.
only_line() {
    local rest=''
    LINE=''
    [ -f "$1" ] && [ -r "$1" ] || return 1
    # A NUL byte: git's text would end there and bash would read on.
    ! IFS= read -r -d '' rest <"$1" || return 1
    rest=''
    {
        IFS= read -r LINE || [ -n "$LINE" ] || return 1
        while IFS= read -r rest || [ -n "$rest" ]; do
            [ -z "$rest" ] || return 1
        done
    } <"$1" 2>/dev/null
}
# folder_named_by <file> <base>: the real path of the folder the file's first line names.
folder_named_by() {
    only_line "$1" && [ -n "$LINE" ] || return 1
    case "$LINE" in /*) ;; *) LINE=$2/$LINE ;; esac
    (cd -- "$LINE" 2>/dev/null && pwd -P)
}
# verdict <folder>: is the folder a git folder for git's own search?
# V=yes: git stops here and this check can follow. V=no: git goes on. V=unsure: git may
# stop here (it takes more spellings of HEAD than this check reads, and a HEAD that is a
# link), so the search never goes past it: the answer could be about another repository.
# SHARED: the folder that holds objects and refs.
verdict() {
    local LC_ALL=C head=$1/HEAD strict=0 rest nul
    V=no SHARED=$1
    if [ ! -L "$head" ]; then
        first_line "$head" || return 0
        if IFS= read -r -d '' nul <"$head"; then
            : # a NUL byte: bash and git would read different text
        elif [[ $LINE =~ ^'ref: refs/'. || $LINE =~ ^([0-9a-f]{40}|[0-9a-f]{64})$ ]]; then
            strict=1
        else
            rest=${LINE#ref:}
            rest=${rest#"${rest%%[![:space:]]*}"}
            [[ $LINE == ref:* && (-z $rest || $rest == refs/*) || $LINE =~ ^[0-9a-fA-F]{40} ]] || return 0
        fi
    fi
    if [ -e "$1/commondir" ] || [ -L "$1/commondir" ]; then
        SHARED=$(folder_named_by "$1/commondir" "$1") || {
            V=unsure
            return 0
        }
    fi
    [ -x "$SHARED/objects" ] && [ -x "$SHARED/refs" ] || return 0
    V=unsure
    if [ "$strict" -eq 1 ] && [ -d "$SHARED/objects" ] && [ -d "$SHARED/refs" ]; then V=yes; fi
}

# --- Find the repository without git, as git's own search does.
CEILINGS=()
IFS=: read -r -a named <<<"${GIT_CEILING_DIRECTORIES-}"
for ceiling in ${named[@]+"${named[@]}"}; do
    case "$ceiling" in
        /*)
            real=$(cd -- "$ceiling" 2>/dev/null && pwd -P) || real=${ceiling%/}
            CEILINGS+=("$real")
            ;;
    esac
done
is_ceiling() {
    local c
    for c in ${CEILINGS[@]+"${CEILINGS[@]}"}; do [ "$c" != "$1" ] || return 0; done
    return 1
}

KIND=none TOP='' OWN='' COMMON='' ENTRY=''
passed_a_bad_entry=0
dir=$PROJECT
while :; do
    entry=$dir/.git
    if [ -d "$entry" ]; then
        { [ ! -e "$entry/commondir" ] && [ ! -L "$entry/commondir" ]; } ||
            not_checked 'the .git folder names another git folder'
        verdict "$entry"
        [ "$V" != unsure ] || not_checked "$NO_GIT_FOLDER"
        if [ "$V" = yes ]; then
            KIND=tree TOP=$dir ENTRY=$entry
            OWN=$(cd -- "$entry" 2>/dev/null && pwd -P) || not_checked "$NO_GIT_FOLDER"
            COMMON=$OWN
            break
        fi
        passed_a_bad_entry=1
    elif [ -e "$entry" ] || [ -L "$entry" ]; then
        # A .git file: one line "gitdir: <path>", relative to the folder that holds it.
        # git reads no such file over 1 MiB.
        KIND=tree TOP=$dir ENTRY=$entry
        [ -f "$entry" ] && [ -r "$entry" ] || not_checked "$NO_GIT_FOLDER"
        size=$(wc -c <"$entry" 2>/dev/null) || size=''
        [ "$size" -le 1048576 ] 2>/dev/null || not_checked "$NO_GIT_FOLDER"
        only_line "$entry" || not_checked "$NO_GIT_FOLDER"
        case "$LINE" in 'gitdir: '?*) named_dir=${LINE#gitdir: } ;; *) not_checked "$NO_GIT_FOLDER" ;; esac
        case "$named_dir" in /*) ;; *) named_dir=$dir/$named_dir ;; esac
        OWN=$(cd -- "$named_dir" 2>/dev/null && pwd -P) || not_checked "$NO_GIT_FOLDER"
        verdict "$OWN"
        [ "$V" = yes ] || not_checked "$NO_GIT_FOLDER"
        COMMON=$SHARED
        break
    fi
    # The folder itself is a git folder: a bare repository, or a path inside a git folder.
    verdict "$dir"
    [ "$V" != unsure ] || not_checked "$NO_GIT_FOLDER"
    if [ "$V" = yes ]; then
        KIND=bare OWN=$dir COMMON=$SHARED
        break
    fi
    [ "$dir" != / ] || break
    parent=${dir%/*}
    [ -n "$parent" ] || parent=/
    ! is_ceiling "$parent" || break
    here=$(number_of %d "$dir") && above=$(number_of %d "$parent") && [ "$here" = "$above" ] || break
    dir=$parent
done
if [ "$KIND" = none ]; then
    [ "$passed_a_bad_entry" -eq 0 ] || not_checked "$NO_GIT_FOLDER"
    no_repository
fi

# --- Owner check, still without git.
me=$(id -u 2>/dev/null) || me=''
for path in ${TOP:+"$TOP"} ${ENTRY:+"$ENTRY"} "$OWN" "$COMMON"; do
    owner=$(number_of %u "$path") && [ -n "$me" ] && [ "$owner" = "$me" ] ||
        not_checked 'the repository belongs to another user'
done

# --- The private git folder. No git command is started before it exists.
base=/tmp
case "${TMPDIR-}" in
    /*)
        real=$(cd -- "$TMPDIR" 2>/dev/null && pwd -P) || real=$TMPDIR
        base=$TMPDIR
        for inside in "$PROJECT" ${TOP:+"$TOP"} "$OWN" "$COMMON"; do
            case "$real/" in "$inside"/*) base=/tmp ;; esac
        done
        ;;
esac
CANNOT_BUILD='the private git folder cannot be built'
PRIV=$(mktemp -d "${base%/}/guarded-git.XXXXXXXX" 2>/dev/null) || {
    PRIV=''
    not_checked "$CANNOT_BUILD"
}
{
    cp -- "$OWN/HEAD" "$PRIV/HEAD" &&
        printf '[core]\n\trepositoryformatversion = 0\n\tbare = false\n' >"$PRIV/config"
} 2>/dev/null || not_checked "$CANNOT_BUILD"
links=()
for name in objects refs packed-refs info logs shallow; do
    [ ! -e "$COMMON/$name" ] || links+=("$COMMON/$name")
done
if [ "${#links[@]}" -gt 0 ]; then
    ln -s -- "${links[@]}" "$PRIV/" 2>/dev/null || not_checked "$CANNOT_BUILD"
fi
export GIT_DIR=$PRIV
unset GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_NAMESPACE

# settings <git config arguments>: run git config from inside the private folder.
# Every listing uses -z: a record ends with NUL and a name ends at the first line end.
settings() { (cd -- "$PRIV" && exec git config "$@"); }
# list_records <git config arguments>: RECORDS holds the NUL-ended records, RC git's status.
list_records() {
    RECORDS=()
    RC=1
    local record
    while IFS= read -r -d '' record; do
        RECORDS+=("$record")
    done < <(
        settings "$@"
        printf 'rc=%s\0' "$?"
    )
    local last=$((${#RECORDS[@]} - 1))
    [ "$last" -ge 0 ] || return 1
    RC=${RECORDS[$last]#rc=}
    unset "RECORDS[$last]"
    [ "$RC" = 0 ]
}
# split_record <record>: NAME, VALUE and HAS_VALUE (a record without a line end has none).
split_record() {
    NAME=${1%%"$NL"*}
    if [ "$NAME" = "$1" ]; then HAS_VALUE=0 VALUE=''; else HAS_VALUE=1 VALUE=${1#*"$NL"}; fi
}
# typed <file> <type> <name>: TYPED holds what git prints; a missing name gives ''.
# A value git rejects for the type ends the call: git's message stays on stderr.
typed() {
    local rc
    TYPED=$(settings --file "$1" "--type=$2" --get "$3")
    rc=$?
    [ "$rc" -eq 0 ] || [ "$rc" -eq 1 ] || not_checked "$UNREADABLE"
    [ "$rc" -eq 0 ] || TYPED=''
}

# --- The repository's settings, read as data. git prints section and setting names in
# lower case, so the names below are written in lower case.
FILTER_FOUND=0 NEEDS_VERSION_1=0 VERSION=0
BARE_SHARED='' BARE_OWN='' TREE_NO_VALUE=0 TREE_VALUES=()
read_repository_settings() { # <file> <shared|own>
    local file=$1 which=$2 record key seen_version=0 seen_bare=0 seen_per_worktree=0
    list_records --file "$file" --list -z || not_checked "$UNREADABLE"
    for record in ${RECORDS[@]+"${RECORDS[@]}"}; do
        split_record "$record"
        case "$NAME" in
            include.path | includeif.*.path)
                not_checked "the repository's settings include another file"
                ;;
            extensions.*)
                key=${NAME#extensions.}
                case "$key" in
                    worktreeconfig) seen_per_worktree=1 ;;
                    partialclone) [ "$HAS_VALUE" -eq 1 ] || not_checked "$FORMAT" ;;
                    objectformat)
                        { [ "$HAS_VALUE" -eq 1 ] && [ "$VALUE" = sha1 ]; } || not_checked "$FORMAT"
                        NEEDS_VERSION_1=1
                        ;;
                    refstorage)
                        { [ "$HAS_VALUE" -eq 1 ] && [ "$VALUE" = files ]; } || not_checked "$FORMAT"
                        NEEDS_VERSION_1=1
                        ;;
                    *) not_checked "$FORMAT" ;;
                esac
                ;;
            core.repositoryformatversion) seen_version=1 ;;
            core.bare) seen_bare=1 ;;
            core.worktree)
                # Every value counts: which file git takes it from depends on settings.
                if [ "$HAS_VALUE" -eq 1 ]; then TREE_VALUES+=("$VALUE"); else TREE_NO_VALUE=1; fi
                ;;
            filter.*.clean | filter.*.process) FILTER_FOUND=1 ;;
        esac
    done
    # The typed reads are made only for a name the listing holds: for a name it does
    # not hold, git prints nothing and the setting counts as not set.
    if [ "$seen_version" -eq 1 ]; then
        typed "$file" int core.repositoryformatversion
        case "$TYPED" in 0 | 1) ;; *) not_checked "$FORMAT" ;; esac
        [ "$which" != shared ] || VERSION=$TYPED
    fi
    [ "$seen_per_worktree" -eq 0 ] || typed "$file" bool extensions.worktreeconfig
    if [ "$seen_bare" -eq 1 ]; then
        typed "$file" bool core.bare
        if [ "$which" = shared ]; then BARE_SHARED=$TYPED; else BARE_OWN=$TYPED; fi
    fi
}
[ ! -e "$COMMON/config" ] || read_repository_settings "$COMMON/config" shared
[ ! -e "$OWN/config.worktree" ] || read_repository_settings "$OWN/config.worktree" own
[ "$NEEDS_VERSION_1" -eq 0 ] || [ "$VERSION" = 1 ] || not_checked "$FORMAT"

# A work tree setting without a value stops plain git in every kind of repository, so it
# is named first, also before the answer "not a repository".
[ "$TREE_NO_VALUE" -eq 0 ] || not_checked "$OTHER_TREE"
[ "$KIND" != bare ] || no_repository

# --- Work tree settings, from the same read.
NO_TREE="the repository's settings say it has no work tree"
if [ "$OWN" = "$COMMON" ]; then
    { [ "$BARE_SHARED" != true ] && [ "$BARE_OWN" != true ]; } || not_checked "$NO_TREE"
    for value in ${TREE_VALUES[@]+"${TREE_VALUES[@]}"}; do
        named_tree=$(cd -- "$OWN" && cd -- "$value" 2>/dev/null && pwd -P) || named_tree=''
        [ "$named_tree" = "$TOP" ] || not_checked "$OTHER_TREE"
    done
else
    # A linked worktree: git ignores core.bare of the shared settings file.
    [ "${#TREE_VALUES[@]}" -eq 0 ] || not_checked "$OTHER_TREE"
    [ "$BARE_OWN" != true ] || not_checked "$NO_TREE"
fi

if [ "$Q" = is-repo ]; then
    printf 'true\n'
    exit 0
fi

# --- Filter rule: status and diff would start a filter program on the project's files.
if [ "$Q" = status ] || [ "$Q" = diff ]; then
    [ "$FILTER_FOUND" -eq 0 ] || not_checked "$FILTER_SET"
    # The user's, the system's and the environment's settings, as git lists them, and
    # every file an include line names, whatever its condition.
    QUEUE_PATH=() QUEUE_FROM=() SEEN=()
    note_record() { # <record> <file the line comes from, or ''>
        split_record "$1"
        case "$NAME" in
            filter.*.clean | filter.*.process) not_checked "$FILTER_SET" ;;
            include.path | includeif.*.path)
                [ "$HAS_VALUE" -eq 1 ] || not_checked "$FILTER_SET"
                QUEUE_PATH+=("$VALUE")
                QUEUE_FROM+=("$2")
                ;;
        esac
    }
    list_records --list -z --show-origin || not_checked "$FILTER_SET"
    count=${#RECORDS[@]}
    i=0
    while [ "$i" -lt "$count" ]; do
        origin=${RECORDS[$i]}
        from=''
        case "$origin" in
            file:/*) from=${origin#file:} ;;
            file:*) from=$PRIV/${origin#file:} ;;
        esac
        note_record "${RECORDS[$((i + 1))]-}" "$from"
        i=$((i + 2))
    done
    next=0 files_read=0
    while [ "$next" -lt "${#QUEUE_PATH[@]}" ]; do
        path=${QUEUE_PATH[$next]}
        from=${QUEUE_FROM[$next]}
        next=$((next + 1))
        case "$path" in
            '~/'*)
                [ -n "${HOME-}" ] || not_checked "$FILTER_SET"
                path=$HOME/${path#'~/'}
                ;;
            '%('* | '~'*) not_checked "$FILTER_SET" ;;
            /*) ;;
            *)
                [ -n "$from" ] || not_checked "$FILTER_SET"
                path=${from%/*}/$path
                ;;
        esac
        [ -e "$path" ] || continue
        already=0
        for seen in ${SEEN[@]+"${SEEN[@]}"}; do [ "$seen" != "$path" ] || already=1; done
        [ "$already" -eq 0 ] || continue
        SEEN+=("$path")
        files_read=$((files_read + 1))
        [ "$files_read" -le 50 ] || not_checked "$FILTER_SET"
        list_records --file "$path" --list -z || not_checked "$FILTER_SET"
        for record in ${RECORDS[@]+"${RECORDS[@]}"}; do note_record "$record" "$path"; done
    done
fi

# --- Run git. The five -c settings are the second layer kept from before.
case "$Q" in
    status) question=(status --ignore-submodules=all) ;;
    diff) question=(diff --ignore-submodules=all --no-ext-diff --no-textconv) ;;
    log) question=(log --no-ext-diff --no-textconv --no-show-signature) ;;
    ls-files) question=(ls-files) ;;
    'stash list') question=(stash list --no-show-signature) ;;
    *) question=(branch --show-current) ;;
esac
cd -- "$PROJECT" || exit 1
GIT_WORK_TREE=$TOP GIT_INDEX_FILE=$OWN/index \
    GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0 GIT_NO_REPLACE_OBJECTS=1 GIT_TERMINAL_PROMPT=0 \
    git --no-pager \
    -c core.fsmonitor=false -c core.hooksPath=/dev/null -c diff.autoRefreshIndex=false \
    -c submodule.recurse=false -c log.showSignature=false \
    "${question[@]}" "$@"
exit $?
