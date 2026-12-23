#!/usr/bin/env bash
#
# creator.sh: the mechanical decisions of /sc:skill-creator. The session runs one verb,
# reads its one stdout line and acts on it; no verb asks anything and no verb needs a model.
#
# Purpose : Decide, from files and from git reads, whether a run may start, which run
#           folder it uses, what the person had before the run, whether the index holds a
#           path that is staged only in part, and whether a proposed name is free. Later
#           verbs read the proof of each wave, record the build, plan the commit and
#           check the push and the pull request. The four writes to git are NOT here: the
#           session runs them as plain commands, with every value written out.
# Usage   : creator.sh preflight [--from <p>]...
#           creator.sh open-run --capture yes|no [--from <p>]...   (description on stdin)
#           creator.sh baseline --run <run>
#           creator.sh stage-guard --run <run> --at start|plan|build|commit
#           creator.sh name-check --run <run> --name <x>
#           creator.sh next --run <run>
#           creator.sh wave-check --run <run> --wave <n>
#           creator.sh snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build
#           creator.sh build-check --run <run>
#           creator.sh stage-plan --run <run> --plan-id <id> --key <key>
#           creator.sh record-commit --run <run> --key <key> [--adopt]
#           creator.sh gate --run <run>
#           creator.sh push-check --run <run>
#           creator.sh record-push --run <run>
#           creator.sh pr-lookup --run <run>
#           <run> is .dev/skill-creator/<key> (a trailing slash is accepted).
# Output  : exactly one stdout line per verb, "<verb>: ok ...", "<verb>: written ..." and so
#           on for the success forms, or "<verb>: refused <code> <reason> [<details>]" where
#           <code> is a row of the error table of SKILL.md. Details go to stderr.
# Exit    : 0 the verb did its job (its line says what);
#           1 refused (the line names the E-SKC- code; the session stops with that code);
#           2 a usage or tool error (bad arguments, a missing tool, an unreadable run file;
#             stderr says which; the session stops E-SKC-STEP-FAILED naming the verb).
# Contract: no prompt; the only stdin read is the description of open-run; the branch names
#           come from the roles file .github/branch-roles.conf (roles.development,
#           roles.staging, roles.release) and from the shared protected-branch list of the
#           git protocol helper; no branch name is typed here.
# Writes  : only inside the run folder (preflight.md, baseline.txt and the later records).
#           It never stages, commits, pushes, restores, resets, stashes or deletes, and it
#           runs no write against GitHub.

set -u -o pipefail

export LC_ALL=C
# Reads must not refresh the index, and a path is never a pathspec pattern.
export GIT_OPTIONAL_LOCKS=0 GIT_LITERAL_PATHSPECS=1

SKILL_NAME=sc-skill-creator-protocol
VERB=""
OUT_PREFIX=""
TOP=""
DEV=""
STG=""
REL=""
BRANCH=""
PROT_VALUE=""
PROT_REASON=""
RUN_REL=""
GUARD_BAD=()

# The six templates, relative to the skill folder; each is found in the checkout copy first,
# then in the installed copy, then in the project copy.
TEMPLATES=(
    templates/scaffold/command.md
    templates/scaffold/skill-body.md
    templates/scaffold/ref.md
    templates/scaffold/test_skill.py
    templates/run/intake.md
    templates/run/design-input.md
)

# shortcut: a path that holds a newline or a tab is not supported (the verbs read git's
# path lists line by line); upgrade when such a path appears in a run.

# ---------------------------------------------------------------------------------------
# Shared helpers
# ---------------------------------------------------------------------------------------

# refuse <code> <reason> [details...]: the one refusal line on stdout, then exit 1. A first
# argument that is not a code (the verb word of the lookup line) is dropped; the line starts
# with OUT_PREFIX when a verb sets one (pr-lookup prints "pr:"), else with the verb.
refuse() {
    local code=$1 line
    case "$code" in E-* | W-*) ;; *) shift && code=$1 ;; esac
    shift
    line="${OUT_PREFIX:-$VERB}: refused $code $*"
    printf '%s\n' "${line% }"
    exit 1
}

# usage_err <message>: a usage or tool error on stderr, then exit 2.
usage_err() {
    printf 'creator.sh %s: %s\n' "$VERB" "$*" >&2
    exit 2
}

utc_now() { date -u +%Y-%m-%dT%H:%M:%SZ; }

need_tools() {
    local t
    for t in git sha256sum realpath; do
        command -v "$t" >/dev/null 2>&1 || usage_err "$t is not installed"
    done
}

# init_top: find the git top level and work from it.
init_top() {
    TOP=$(git rev-parse --show-toplevel </dev/null 2>/dev/null) ||
        refuse E-SKC-NOT-IRONCLAUDE not_a_checkout "this is not a git checkout"
    cd "$TOP" || usage_err "cannot enter $TOP"
}

# read_role <role> <variable>: the plain branch name of roles.<role>, else a stop.
read_role() {
    local v
    v=$(git config -f "$TOP/.github/branch-roles.conf" --get "roles.$1" </dev/null 2>/dev/null) || v=""
    [[ "$v" =~ ^[A-Za-z0-9._/-]+$ ]] && [[ "$v" != -* ]] && [[ "$v" != *..* ]] ||
        refuse E-SKC-NOT-IRONCLAUDE roles_file "roles.$1 is missing or is not a plain branch name in .github/branch-roles.conf"
    printf -v "$2" '%s' "$v"
}

# read_protected: ask the shared protected-branch list (the preflight verb of the git
# protocol helper) whether the current branch is protected. Sets PROT_VALUE (true|false)
# and PROT_REASON. A list that cannot be read is a stop.
read_protected() {
    local vcs="" c out parsed
    for c in "${HOME:-/nonexistent}/.claude/skills/sc-git-protocol/scripts/vcs.py" "$TOP/.claude/skills/sc-git-protocol/scripts/vcs.py"; do
        if [ -f "$c" ]; then
            vcs=$c
            break
        fi
    done
    [ -n "$vcs" ] || refuse E-SKC-NOT-IRONCLAUDE protected_list "the git protocol helper vcs.py is in neither skill folder"
    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
    out=$(uv run --no-project python "$vcs" preflight --cwd "$TOP" </dev/null 2>/dev/null) ||
        refuse E-SKC-NOT-IRONCLAUDE protected_list "the helper did not answer"
    parsed=$(printf '%s\n' "$out" |
        sed -n 's/.*"protected": {"reason": "\([^"]*\)", "value": \(true\|false\)}.*/\2 \1/p')
    [ -n "$parsed" ] || refuse E-SKC-NOT-IRONCLAUDE protected_list "the helper answer holds no protected object"
    PROT_VALUE=${parsed%% *}
    PROT_REASON=${parsed#* }
}

# check_checkout: the checkout markers, the roles, the protected list and the branch rule.
# Sets DEV, STG, REL, BRANCH.
check_checkout() {
    [ -d "$TOP/src/superclaude/skills" ] || refuse E-SKC-NOT-IRONCLAUDE no_skills_folder
    [ -d "$TOP/src/superclaude/commands" ] || refuse E-SKC-NOT-IRONCLAUDE no_commands_folder
    grep -q '^lint-architecture:' "$TOP/Makefile" 2>/dev/null ||
        refuse E-SKC-NOT-IRONCLAUDE no_lint_architecture_line
    read_role development DEV
    read_role staging STG
    read_role release REL
    read_protected
    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
    [ -n "$BRANCH" ] || refuse E-SKC-BRANCH detached_head "HEAD is not on a branch"
    # the session types the branch unquoted into a git line (refs/submit.md), and git
    # allows shell characters such as ; and $ in a branch name
    [[ "$BRANCH" =~ ^[A-Za-z0-9_][A-Za-z0-9._/-]*$ ]] ||
        refuse E-SKC-BRANCH unsafe_name "$(printf '%q' "$BRANCH") holds a character outside letters, digits and . _ / -: rename the branch"
    if [ "$BRANCH" = "$DEV" ] || [ "$BRANCH" = "$STG" ] || [ "$BRANCH" = "$REL" ]; then
        refuse E-SKC-BRANCH role_branch "$BRANCH is named by a role of the roles file: use a feature branch"
    fi
    if [ "$PROT_VALUE" = true ]; then
        refuse E-SKC-BRANCH protected_branch "$BRANCH is protected ($PROT_REASON): use a feature branch"
    fi
}

# parse_run_arg <value>: set RUN_REL (relative to the top level, no trailing slash).
parse_run_arg() {
    local v=$1 rel
    [ -n "$v" ] || usage_err "--run needs a folder"
    rel=$(realpath -m --relative-base="$TOP" -- "$v") || usage_err "cannot resolve --run $v"
    case "$rel" in
        .dev/skill-creator/*) ;;
        *) usage_err "--run $v is not a folder under .dev/skill-creator/" ;;
    esac
    RUN_REL=${rel%/}
    [ -d "$TOP/$RUN_REL" ] || usage_err "the run folder $RUN_REL does not exist"
    [ ! -L "$TOP/$RUN_REL" ] || usage_err "the run folder $RUN_REL is a symlink"
}

# status_entries: one "XY<TAB>path" line per entry of git status (staged, unstaged and
# untracked alike; both sides of a rename), never a path under .dev/skill-creator/.
status_entries() {
    local out line xy p pending=""
    out=$(git status --porcelain=v1 -z --untracked-files=all </dev/null | tr '\0' '\n') ||
        usage_err "git status failed"
    while IFS= read -r line; do
        [ -n "$line" ] || continue
        if [ -n "$pending" ]; then
            # the source side of a rename or copy: the line after its target
            xy=$pending
            p=$line
            pending=""
        else
            xy=${line:0:2}
            p=${line:3}
            case "$xy" in *R* | *C*) pending=$xy ;; esac
        fi
        [[ "$p" == .dev/skill-creator/* ]] || printf '%s\t%s\n' "$xy" "$p"
    done <<<"$out"
}

# index_blob <path>: the stage 0 blob id of the path in the index, or "-".
index_blob() {
    local b
    b=$(git ls-files -s -- "$1" </dev/null 2>/dev/null | awk -F'[ \t]' '$3 == 0 {print $2; exit}')
    printf '%s' "${b:--}"
}

# work_blob <path>: the blob id git hash-object gives the working-tree file, or "deleted".
work_blob() {
    local p=$1
    if [ -L "$p" ]; then
        printf '%s' "$(readlink -- "$p")" | git hash-object --stdin
    elif [ -d "$p" ]; then
        git -C "$p" rev-parse -q --verify HEAD 2>/dev/null || printf 'dir'
    elif [ -e "$p" ]; then
        git hash-object -- "$p"
    else
        printf 'deleted'
    fi
}

# manifest_text <title> [extra header line]...: the text of baseline.txt and of the build
# records: a title, head, branch, written, the extra lines, then one paths: line per entry.
manifest_text() {
    local title=$1 head xy p n=0 rows="" entries
    shift
    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
    entries=$(status_entries) || exit 2
    while IFS=$'\t' read -r xy p; do
        [ -n "$p" ] || continue
        rows+=$(printf '%s\t%s\t%s\t%s' "$xy" "$(index_blob "$p")" "$(work_blob "$p")" "$p")$'\n'
        n=$((n + 1))
    done <<<"$entries"
    printf '%s\nhead: %s\nbranch: %s\nwritten: %s\n' "$title" "$head" "$BRANCH" "$(utc_now)"
    for p in "$@"; do printf '%s\n' "$p"; done
    printf 'paths:\n'
    if [ "$n" = 0 ]; then printf -- '- none\n'; else printf '%s' "$rows"; fi
    MANIFEST_COUNT=$n
}

# newest_folder <step>: the newest of <run>/<step>/, <run>/<step>-2/, ... (the bare name is
# k = 1); prints nothing when none exists.
newest_folder() {
    local step=$1 k=1 best="" d
    while :; do
        if [ "$k" = 1 ]; then d="$RUN_REL/$step"; else d="$RUN_REL/$step-$k"; fi
        if [ -d "$d" ]; then best=$d; elif [ "$k" -gt 1 ]; then break; fi
        k=$((k + 1))
        [ "$k" -gt 200 ] && break
    done
    printf '%s' "$best"
}

# saved_package_id: the package id of the newest workflow call, from its saved report_path
# (a value that ends in <id>/<id>.md); prints nothing when there is none.
saved_package_id() {
    local f rp dir id
    f=$(newest_folder workflow)
    [ -n "$f" ] && [ -f "$f/return-contract.yaml" ] || return 0
    rp=$(sed -n 's/^[[:space:]]*report_path:[[:space:]]*//p' "$f/return-contract.yaml" | head -n 1)
    rp=${rp%\"}
    rp=${rp#\"}
    rp=${rp%\'}
    rp=${rp#\'}
    dir=$(dirname -- "$rp")
    id=$(basename -- "$dir")
    [ "$(basename -- "$rp")" = "$id.md" ] && printf '%s' "$id"
    return 0
}

# latest_record: the newest build record of the run that exists (after-build, then the end
# or start record of the highest attempt, then before-build); prints nothing when none.
latest_record() {
    local f n best=0 pick=""
    if [ -f "$RUN_REL/after-build.txt" ]; then
        printf '%s' "$RUN_REL/after-build.txt"
        return 0
    fi
    for f in "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt; do
        [ -f "$f" ] || continue
        n=${f##*/build-}
        n=${n%%-*}
        [[ "$n" =~ ^[0-9]+$ ]] || continue
        if [ "$n" -gt "$best" ]; then
            best=$n
        fi
    done
    if [ "$best" -gt 0 ]; then
        pick="$RUN_REL/build-$best-end.txt"
        [ -f "$pick" ] || pick="$RUN_REL/build-$best-start.txt"
        printf '%s' "$pick"
    elif [ -f "$RUN_REL/before-build.txt" ]; then
        printf '%s' "$RUN_REL/before-build.txt"
    fi
    return 0
}

# own_transition <path>: success when the path is the run's own recorded package change
# (never a whole package by location): the saved package id names the folder the path is
# in, and either the path is an archive move (added to the index, gone from the tree, its
# twin present under the done folder) or the latest build record holds the same index and
# working-tree blob ids as now.
own_transition() {
    local p=$1 id rest twin rec row
    [ -n "$RUN_REL" ] || return 1
    id=$(saved_package_id)
    [ -n "$id" ] || return 1
    case "$p" in
        .dev/tasks/to-do/"$id"/*) rest=${p#.dev/tasks/to-do/"$id"/} ;;
        .dev/tasks/done/"$id"/*) rest=${p#.dev/tasks/done/"$id"/} ;;
        *) return 1 ;;
    esac
    twin=".dev/tasks/done/$id/$rest"
    if ! git cat-file -e "HEAD:$p" </dev/null 2>/dev/null &&
        git ls-files --error-unmatch -- "$p" </dev/null >/dev/null 2>&1 &&
        [ ! -e "$p" ] && [ ! -L "$p" ] && [ -e "$twin" ]; then
        return 0
    fi
    rec=$(latest_record)
    [ -n "$rec" ] || return 1
    row=$(awk -F'\t' -v p="$p" 'NF == 4 && $4 == p {print $2 "\t" $3; exit}' "$rec")
    [ -n "$row" ] || return 1
    [ "$row" = "$(index_blob "$p")"$'\t'"$(work_blob "$p")" ]
}

# stage_list: the approved paths of <run>/stage.txt (the lines under "stage:").
stage_list() {
    awk '/^stage:$/ {f = 1; next} /^[a-z ]+:$/ {f = 0} f && /^- / {sub(/^- /, ""); print}' "$RUN_REL/stage.txt"
}

# guard_scan <at>: fill GUARD_BAD with "<path> (<when>)" for each path that is staged only
# in part (in both diff name lists) under .dev/tasks/ and, at commit, in the approved set,
# unless it is the run's own recorded package change. It never writes the index.
guard_scan() {
    local at=$1 a b both p approved="" when
    GUARD_BAD=()
    a=$(git diff --name-only --no-renames -z </dev/null | tr '\0' '\n' | sort) ||
        usage_err "git diff failed"
    b=$(git diff --cached --name-only --no-renames -z </dev/null | tr '\0' '\n' | sort) ||
        usage_err "git diff --cached failed"
    both=$(comm -12 <(printf '%s\n' "$a") <(printf '%s\n' "$b") | sed '/^$/d')
    if [ "$at" = commit ]; then
        [ -f "$RUN_REL/stage.txt" ] || usage_err "stage.txt is missing: run stage-plan first"
        approved=$(stage_list)
    fi
    while IFS= read -r p; do
        [ -n "$p" ] || continue
        case "$p" in
            .dev/tasks/*) ;;
            *)
                [ "$at" = commit ] && [ -n "$approved" ] && printf '%s\n' "$approved" | grep -Fxq -- "$p" || continue
                ;;
        esac
        if own_transition "$p"; then continue; fi
        when="during the run"
        if [ -z "$RUN_REL" ] || [ ! -f "$RUN_REL/baseline.txt" ]; then
            when="before the run"
        elif awk -F'\t' -v p="$p" 'NF == 4 && $4 == p && substr($1, 1, 1) !~ /[ ?]/ && substr($1, 2, 1) !~ /[ ?]/ {f = 1} END {exit f ? 0 : 1}' "$RUN_REL/baseline.txt"; then
            when="before the run"
        fi
        GUARD_BAD+=("$p ($when)")
    done <<<"$both"
}

# fresh_start_checks: the rules of a new run: no path staged only in part under .dev/tasks/
# (first), a clean working tree and index, a known base, and no commit outside the base.
fresh_start_checks() {
    local n first c entries
    guard_scan start
    if [ "${#GUARD_BAD[@]}" -gt 0 ]; then
        refuse E-SKC-PARTIAL-STAGE "${GUARD_BAD[*]}"
    fi
    entries=$(status_entries) || exit 2
    if [ -n "$entries" ]; then
        n=$(printf '%s\n' "$entries" | grep -c .)
        first=$(printf '%s\n' "$entries" | head -n 1 | cut -f2)
        refuse E-SKC-BRANCH dirty_checkout "entries=$n first=$first"
    fi
    git rev-parse --verify --quiet "refs/remotes/origin/$DEV^{commit}" </dev/null >/dev/null 2>&1 ||
        refuse E-SKC-BRANCH unknown_base "origin/$DEV is not known here"
    c=$(git rev-list --count "origin/$DEV..HEAD" </dev/null 2>/dev/null) ||
        refuse E-SKC-BRANCH unknown_base "origin/$DEV cannot be compared with HEAD"
    [ "$c" = 0 ] || refuse E-SKC-BRANCH unrelated_commits "count=$c base=origin/$DEV"
}

# ---------------------------------------------------------------------------------------
# preflight [--from <p>]...
# ---------------------------------------------------------------------------------------

# check_from_files: every --from file is a readable regular file of at most 2,000 lines and
# at most 1,048,576 bytes.
check_from_files() {
    local i f bytes lines
    for ((i = 0; i < ${#FROM_ABS[@]}; i++)); do
        f=${FROM_ABS[i]}
        if [ ! -f "$f" ] || [ ! -r "$f" ]; then
            refuse E-SKC-FROM-MISSING not_a_readable_file "${FROM_TYPED[i]}"
        fi
        bytes=$(wc -c <"$f" | tr -d ' ')
        if [ "$bytes" -gt 1048576 ]; then
            refuse E-SKC-FROM-MISSING too_many_bytes "${FROM_TYPED[i]} bytes=$bytes"
        fi
        lines=$(grep -c '' "$f" 2>/dev/null || true)
        if [ "${lines:-0}" -gt 2000 ]; then
            refuse E-SKC-FROM-MISSING too_many_lines "${FROM_TYPED[i]} lines=$lines"
        fi
    done
}

# check_templates: each template is in the checkout copy, else the installed copy, else the
# project copy of the skill folder.
check_templates() {
    local t b found
    for t in "${TEMPLATES[@]}"; do
        found=0
        for b in "$TOP/src/superclaude/skills/$SKILL_NAME" "${HOME:-/nonexistent}/.claude/skills/$SKILL_NAME" "$TOP/.claude/skills/$SKILL_NAME"; do
            if [ -f "$b/$t" ] && [ -r "$b/$t" ]; then
                found=1
                break
            fi
        done
        [ "$found" = 1 ] || refuse E-SKC-TEMPLATE-MISSING "$t"
    done
}

parse_from_args() {
    FROM_TYPED=()
    FROM_ABS=()
    CAPTURE=""
    local abs
    while [ $# -gt 0 ]; do
        case "$1" in
            --from)
                [ $# -ge 2 ] || usage_err "--from needs a path"
                abs=$(realpath -m -- "$2" 2>/dev/null) || abs=""
                FROM_TYPED+=("$2")
                FROM_ABS+=("$abs")
                shift 2
                ;;
            --capture)
                [ "$VERB" = open-run ] || usage_err "unknown argument $1"
                [ $# -ge 2 ] || usage_err "--capture needs yes or no"
                case "$2" in yes | no) CAPTURE=$2 ;; *) usage_err "--capture takes yes or no" ;; esac
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
}

v_preflight() {
    local warn="" inst
    parse_from_args "$@"
    init_top
    check_checkout
    check_from_files
    check_templates
    inst="${HOME:-/nonexistent}/.claude/skills/$SKILL_NAME/SKILL.md"
    if [ -f "$TOP/src/superclaude/skills/$SKILL_NAME/SKILL.md" ] && [ -f "$inst" ] &&
        ! cmp -s "$TOP/src/superclaude/skills/$SKILL_NAME/SKILL.md" "$inst"; then
        warn=" W-SKC-STALE-INSTALL"
    fi
    printf 'preflight: ok%s\n' "$warn"
}

# ---------------------------------------------------------------------------------------
# open-run --capture yes|no [--from <p>]...   (the description on standard input)
# ---------------------------------------------------------------------------------------

v_open_run() {
    local desc d cap p i keyfile key pf a rel saved want sbranch stamp
    local -a lines=()
    parse_from_args "$@"
    [ -n "$CAPTURE" ] || usage_err "--capture yes|no is required"
    [ -t 0 ] && usage_err "the description comes on standard input"
    desc=$(cat)
    d=$(printf '%s' "$desc" | LC_ALL=C tr '[:upper:]' '[:lower:]' | LC_ALL=C tr -s '[:space:]' ' ' | sed -e 's/^ //' -e 's/ $//')
    [ -n "$d" ] || usage_err "the description is empty"
    # --from implies --capture.
    cap=$CAPTURE
    [ "${#FROM_ABS[@]}" -gt 0 ] && cap=yes
    init_top
    for ((i = 0; i < ${#FROM_ABS[@]}; i++)); do
        a=${FROM_ABS[i]}
        [ -n "$a" ] || usage_err "cannot resolve --from ${FROM_TYPED[i]}"
        rel=$(realpath -m --relative-base="$TOP" -- "$a") || usage_err "cannot resolve --from ${FROM_TYPED[i]}"
        lines+=("$rel")
    done
    if [ "${#lines[@]}" -gt 0 ]; then
        mapfile -t lines < <(printf '%s\n' "${lines[@]}" | LC_ALL=C sort -u)
    fi
    keyfile=$(
        printf 'skill-creator key v1\ndescription: %s\ncapture: %s\n' "$d" "$cap"
        if [ "${#lines[@]}" -eq 0 ]; then
            printf 'from: none\n'
        else
            for p in "${lines[@]}"; do printf 'from: %s\n' "$p"; done
        fi
    )
    key=$(printf '%s\n' "$keyfile" | LC_ALL=C sha256sum | cut -c1-12)
    RUN_REL=".dev/skill-creator/$key"
    pf="$RUN_REL/preflight.md"

    check_checkout
    for p in .dev .dev/skill-creator "$RUN_REL"; do
        if [ -L "$p" ]; then refuse E-SKC-RUN-FOLDER symlink "$p"; fi
        if [ -e "$p" ] && [ ! -d "$p" ]; then refuse E-SKC-RUN-FOLDER not_a_folder "$p"; fi
    done
    a=$RUN_REL
    while [ ! -e "$a" ]; do a=$(dirname -- "$a"); done
    if [ ! -w "$a" ] || [ ! -x "$a" ]; then refuse E-SKC-RUN-FOLDER not_writable "$a"; fi

    want=$(
        printf 'key: %s\ndescription: %s\ncapture: %s\n' "$key" "$d" "$cap"
        if [ "${#lines[@]}" -eq 0 ]; then
            printf 'from: none\n'
        else
            for p in "${lines[@]}"; do printf 'from: %s\n' "$p"; done
        fi
    )
    if [ -f "$pf" ]; then
        saved=$(grep -E '^(key|description|capture|from): ' "$pf" || true)
        [ "$saved" = "$want" ] ||
            refuse E-SKC-RUN-FOLDER key_collision "$RUN_REL/preflight.md holds another command line"
        sbranch=$(sed -n 's/^branch: //p' "$pf" | head -n 1)
        [ "$sbranch" = "$BRANCH" ] ||
            refuse E-SKC-BRANCH branch_changed "the run started on $sbranch, this is $BRANCH"
        # Interrupted before the baseline exists: the first conditions are tested again.
        [ -f "$RUN_REL/baseline.txt" ] || fresh_start_checks
        printf -- '- %s\n' "$(utc_now)" >>"$pf" || refuse E-SKC-RUN-FOLDER not_writable "$pf"
        printf 'open-run: %s rerun\n' "$RUN_REL"
        return 0
    fi

    fresh_start_checks
    mkdir -p "$RUN_REL" 2>/dev/null && [ -w "$RUN_REL" ] ||
        refuse E-SKC-RUN-FOLDER cannot_create "$RUN_REL"
    stamp=$(utc_now)
    {
        printf 'Skill creator preflight\n%s\nbranch: %s\nstarted: %s\nreruns:\n' "$want" "$BRANCH" "$stamp"
    } >"$pf.tmp.$$" && mv -f -- "$pf.tmp.$$" "$pf" ||
        refuse E-SKC-RUN-FOLDER not_writable "$RUN_REL"
    printf 'open-run: %s first\n' "$RUN_REL"
}

# ---------------------------------------------------------------------------------------
# baseline --run <run>
# ---------------------------------------------------------------------------------------

v_baseline() {
    local run="" bf
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    init_top
    parse_run_arg "$run"
    bf="$RUN_REL/baseline.txt"
    if [ -f "$bf" ]; then
        printf 'baseline: kept\n'
        return 0
    fi
    [ -f "$RUN_REL/preflight.md" ] || usage_err "$RUN_REL has no preflight.md: run open-run first"
    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || usage_err "HEAD is not on a branch"
    manifest_text "Skill creator baseline" >"$bf.tmp.$$" || usage_err "cannot write the baseline"
    mv -f -- "$bf.tmp.$$" "$bf" || usage_err "cannot write $bf"
    printf 'baseline: written %s\n' "$MANIFEST_COUNT"
}

# ---------------------------------------------------------------------------------------
# stage-guard --run <run> --at start|plan|build|commit
# ---------------------------------------------------------------------------------------

v_stage_guard() {
    local run="" at=""
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --at)
                [ $# -ge 2 ] || usage_err "--at needs a point"
                at=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    case "$at" in start | plan | build | commit) ;; *) usage_err "--at takes start, plan, build or commit" ;; esac
    init_top
    parse_run_arg "$run"
    guard_scan "$at"
    if [ "${#GUARD_BAD[@]}" -gt 0 ]; then
        refuse E-SKC-PARTIAL-STAGE "${GUARD_BAD[*]}"
    fi
    printf 'stage-guard: ok\n'
}

# ---------------------------------------------------------------------------------------
# name-check --run <run> --name <x>
# ---------------------------------------------------------------------------------------

# retired_key <x>: success when <x> is a key of RETIRED_COMMANDS or RETIRED_SKILLS.
retired_key() {
    local data="$TOP/src/superclaude/cli/install_retired_data.py"
    [ -r "$data" ] || usage_err "the retired names file is not readable"
    awk -v k="    \"$1\": " '
        /^RETIRED_COMMANDS = \{/ || /^RETIRED_SKILLS = \{/ {inside = 1; next}
        /^\}/ {inside = 0}
        inside && index($0, k) == 1 {found = 1}
        END {exit found ? 0 : 1}
    ' "$data"
}

v_name_check() {
    local run="" name="" p where
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --name)
                [ $# -ge 2 ] || usage_err "--name needs a name"
                name=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    [ -n "$name" ] || usage_err "--name is required"
    init_top
    parse_run_arg "$run"
    [[ "$name" =~ ^[a-z][a-z0-9]*(-[a-z0-9]+)*$ ]] ||
        refuse E-SKC-NAME-TAKEN malformed "$name"
    if retired_key "$name" || retired_key "sc-$name-protocol"; then
        refuse E-SKC-NAME-TAKEN retired "$name"
    fi
    case "$name" in issue*) refuse E-SKC-NAME-TAKEN issue_prefix "$name" ;; esac
    for p in "src/superclaude/commands/$name.md" "src/superclaude/skills/sc-$name-protocol"; do
        where=""
        if [ -e "$p" ] || [ -L "$p" ]; then
            where="working tree"
        elif git ls-files --error-unmatch -- "$p" </dev/null >/dev/null 2>&1; then
            where="index"
        elif git cat-file -e "HEAD:$p" </dev/null 2>/dev/null; then
            where="HEAD"
        fi
        [ -z "$where" ] || refuse E-SKC-NAME-TAKEN taken "$p is in the $where"
    done
    printf 'name-check: ok %s\n' "$name"
}

# ---------------------------------------------------------------------------------------
# wave-check --run <run> --wave <n>   (waves 1 to 7; the proofs of waves 6 and 7 are read by
# wc_wave6 and wc_wave7 further down). The result of a wave is set by wc_run in WC_KIND (ok|warn|refused),
# WC_CODE, WC_STATUS, WC_REASON and WC_DETAIL, so that next can reuse it without printing.
# Only mechanical proof fields are read; the session still checks what they mean.
# A proof that is missing, unreadable or holds a value not listed counts as refused.
# ---------------------------------------------------------------------------------------

WC_KIND=""
WC_CODE=""
WC_STATUS=""
WC_REASON=""
WC_DETAIL=""
PKG_ID=""
PKG_DIR=""
PKG_LOC=""

# oneline <text>: the text on one line, whitespace squeezed.
oneline() { printf '%s' "$*" | tr '\n\t\r' '   ' | tr -s ' ' | sed -e 's/^ //' -e 's/ $//'; }

# yaml_get <file> <key>: the value of a top-level "key: value" line (quotes and a trailing
# comment removed); prints nothing when the key is absent.
yaml_get() {
    local v
    v=$(sed -n "s/^$2:[[:space:]]*//p" "$1" 2>/dev/null | head -n 1 | tr -d '\r')
    printf '%s' "$v" | sed -e 's/[[:space:]]#.*$//' -e 's/[[:space:]]*$//' -e 's/^"\(.*\)"$/\1/' -e "s/^'\(.*\)'\$/\1/"
}

# section_of <file> <title>: the lines under the first heading whose text starts with the
# title (any case; a number, backticks or stars before it are ignored), down to the next
# heading of the same or a higher level. Exit 1 when there is no such heading.
section_of() {
    awk -v t="$(printf '%s' "$2" | tr '[:upper:]' '[:lower:]')" '
        function lvl(s) {
            if (match(s, /^#+/) && substr(s, RLENGTH + 1, 1) ~ /[ \t]/) return RLENGTH
            return 0
        }
        {
            l = lvl($0)
            if (l > 0) {
                if (on && l <= lv) exit
                if (!on) {
                    h = substr($0, l + 1)
                    sub(/^[ \t]+/, "", h)
                    sub(/^[0-9]+(\.[0-9]+)*\.?[ \t]+/, "", h)
                    sub(/^[`*_"]+/, "", h)
                    if (index(tolower(h), t) == 1) { on = 1; lv = l; found = 1; next }
                }
            }
        }
        on { print }
        END { exit found ? 0 : 1 }
    ' "$1"
}

wc_fail() {
    WC_KIND=refused
    WC_STATUS=$1
    WC_REASON=${2:-}
    WC_DETAIL=${3:-}
}

wc_warn() {
    WC_KIND=warn
    WC_CODE=$1
    WC_DETAIL=${2:-}
}

# resolve_package: the one package folder of the saved workflow report_path (an id from
# <id>/<id>.md), in to-do or in done and never in both, holding its plan. Sets PKG_ID,
# PKG_DIR and PKG_LOC; on a failure it sets the refusal and returns 1. Reads only.
resolve_package() {
    local t d slug
    PKG_ID=$(saved_package_id)
    if [ -z "$PKG_ID" ] || ! [[ "$PKG_ID" =~ ^[A-Za-z0-9_][A-Za-z0-9._-]*$ ]]; then
        wc_fail package_unresolved "" "no usable report_path in the newest workflow contract"
        return 1
    fi
    t=".dev/tasks/to-do/$PKG_ID"
    d=".dev/tasks/done/$PKG_ID"
    if [ -e "$t" ] && [ -e "$d" ]; then
        wc_fail package_both_locations "" "$PKG_ID is in to-do and in done"
        return 1
    fi
    if [ -d "$t" ]; then
        PKG_DIR=$t
        PKG_LOC=to-do
    elif [ -d "$d" ]; then
        PKG_DIR=$d
        PKG_LOC="done"
    else
        wc_fail package_missing "" "$PKG_ID is in neither to-do nor done"
        return 1
    fi
    if [ ! -f "$PKG_DIR/$PKG_ID.md" ] || [ ! -r "$PKG_DIR/$PKG_ID.md" ]; then
        wc_fail no_plan "" "$PKG_DIR/$PKG_ID.md"
        return 1
    fi
    if [ -f "$PKG_DIR/return-contract.yaml" ]; then
        slug=$(yaml_get "$PKG_DIR/return-contract.yaml" slug)
        if [ -n "$slug" ] && [ "$slug" != "$PKG_ID" ]; then
            wc_fail package_mismatch "" "the package contract names $slug, the report_path names $PKG_ID"
            return 1
        fi
    fi
    return 0
}

# wave 1: intake.md holds Status: complete, no fill marker and four valid Complexity lines.
wc_wave1() {
    local f="$RUN_REL/intake.md" first n label v
    if [ ! -f "$f" ] || [ ! -r "$f" ]; then
        wc_fail no_intake "" "$f"
        return
    fi
    first=$(head -n 1 "$f" | tr -d '\r')
    if [ "$first" != "Status: complete" ]; then
        wc_fail intake_unfinished "" "the first line is not Status: complete"
        return
    fi
    n=$(grep -nF -m 1 '<!-- fill -->' "$f" | cut -d: -f1)
    if [ -n "$n" ]; then
        wc_fail intake_unfinished "" "fill_marker_line=$n"
        return
    fi
    for label in Sum Rating "Brainstorm depth" "Workflow depth"; do
        v=$(sed -n "s/^$label:[[:space:]]*//p" "$f" | head -n 1 | tr -d '\r' | sed 's/[[:space:]]*$//')
        case "$label" in
            Sum) { [[ "$v" =~ ^[0-9]+$ ]] && [ "${#v}" -le 2 ] && [ "$v" -le 14 ]; } || v="" ;;
            Rating) case "$v" in Simple | Medium | Complex) ;; *) v="" ;; esac ;;
            *) case "$v" in quick | standard | deep) ;; *) v="" ;; esac ;;
        esac
        if [ -z "$v" ]; then
            wc_fail complexity_lines "" "the $label line is missing or holds a value outside its set"
            return
        fi
    done
    WC_KIND=ok
}

# wave 2: the newest brainstorm contract and merged-requirements.md in the same folder.
wc_wave2() {
    local f c st
    f=$(newest_folder brainstorm)
    c="$f/return-contract.yaml"
    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
        wc_fail no_contract "" "${f:-$RUN_REL/brainstorm}"
        return
    fi
    st=$(yaml_get "$c" status)
    case "$st" in
        success | partial)
            if [ ! -f "$f/merged-requirements.md" ] || [ ! -r "$f/merged-requirements.md" ]; then
                wc_fail no_merged_requirements "$(oneline "$(yaml_get "$c" reason)")" "status=$st folder=$f"
            elif [ "$st" = success ]; then
                WC_KIND=ok
            else
                wc_warn W-SKC-BRAINSTORM-PARTIAL "$f"
            fi
            ;;
        *)
            wc_fail "$(oneline "${st:-none}")" "$(oneline "$(yaml_get "$c" reason)")" "folder=$f"
            ;;
    esac
}

# The fourteen topics the spec must cover (a heading whose text starts with each). The
# fifteenth, Shape, is judged last: no Shape heading or no line Shape: pair is E-SKC-NOT-A-PAIR.
SPEC_TOPICS=(
    "In plain words" "Name" "Command" "Files of the new skill" "Waves" "Nesting"
    "Error handling" "Will Do" "Tests" "Registration" "Verify" "Evaluation" "Template use"
    "Open items"
)

# template_use_verdict <text>: one word for the Template use section: ok, added_missing,
# added_row_empty or added_none_unreasoned. Kept, Changed or Dropped rows must exist too
# (kept_rows_missing); the four starter files must each be named (starters_missing).
template_use_verdict() {
    local text=$1 s
    for s in command.md skill-body.md ref.md test_skill.py; do
        grep -qF -- "$s" <<<"$text" || {
            printf 'starters_missing'
            return
        }
    done
    awk '
        function clean(c) { gsub(/[`*_ \t\r]/, "", c); return tolower(c) }
        /^[ \t]*\|/ {
            line = $0
            sub(/^[ \t]*\|/, "", line)
            sub(/\|[ \t\r]*$/, "", line)
            k = split(line, cell, "|")
            sep = 1; filled = 0; dec = ""
            for (i = 1; i <= k; i++) {
                c = clean(cell[i])
                if (c != "" && c !~ /^[-:]+$/) { sep = 0; filled++ }
                if (c == "kept" || c == "changed" || c == "dropped") dec = "k"
                if (c ~ /^added/ && (length(c) == 5 || substr(c, 6, 1) !~ /[a-z]/)) dec = "a"
            }
            if (sep) next
            if (dec == "k") kept++
            if (dec == "a") { if (filled >= 3) added++; else empty++ }
            next
        }
        {
            low = tolower($0)
            if (!hold && match(low, /added[*: \t]*none/)) {
                none = 1; hold = NR; restline = substr($0, RSTART + RLENGTH)
            } else if (hold && NR > hold && !got && $0 !~ /^[ \t]*$/) {
                nextline = $0; got = 1
            }
        }
        END {
            if (!kept) { print "kept_rows_missing"; exit }
            if (added) { print "ok"; exit }
            if (none) {
                t = restline; gsub(/[^A-Za-z0-9 ]/, " ", t); n = split(t, w, " ")
                if (n < 3) { t = nextline; gsub(/[^A-Za-z0-9 ]/, " ", t); n = split(t, w, " ") }
                print (n >= 3 ? "ok" : "added_none_unreasoned"); exit
            }
            print (empty ? "added_row_empty" : "added_missing")
        }
    ' <<<"$text"
}

# wave 3: the newest design contract, the spec, its topics, Template use, Registration and
# the line Shape: pair.
wc_wave3() {
    local f c ws s t miss tu verdict n rg sh
    local -a specs=()
    f=$(newest_folder design)
    c="$f/return-contract.yaml"
    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
        wc_fail no_contract "" "${f:-$RUN_REL/design}"
        return
    fi
    ws=$(yaml_get "$c" worker_status)
    if [ "$ws" != succeeded ]; then
        wc_fail "worker_$(oneline "${ws:-none}")" "$(oneline "$(yaml_get "$c" reason)")" "folder=$f"
        return
    fi
    for s in "$f"/*-spec.md; do
        [ -f "$s" ] && specs+=("$s")
    done
    if [ "${#specs[@]}" -eq 0 ]; then
        wc_fail no_spec "" "$f"
        return
    fi
    if [ "${#specs[@]}" -gt 1 ]; then
        wc_fail ambiguous_spec "" "${specs[*]}"
        return
    fi
    s=${specs[0]}
    if [ ! -r "$s" ]; then
        wc_fail no_spec "" "$s is not readable"
        return
    fi
    miss=""
    for t in "${SPEC_TOPICS[@]}"; do
        section_of "$s" "$t" >/dev/null || miss+="${miss:+, }$t"
    done
    if [ -n "$miss" ]; then
        wc_fail spec_topics_missing "" "missing=$miss"
        return
    fi
    tu=$(section_of "$s" "Template use")
    verdict=$(template_use_verdict "$tu")
    if [ "$verdict" != ok ]; then
        wc_fail template_use_incomplete "" "$verdict"
        return
    fi
    rg=$(section_of "$s" Registration)
    n=$(grep -ci 'needed' <<<"$rg" || true)
    if [ "${n:-0}" -lt 10 ]; then
        wc_fail registration_incomplete "" "needed_lines=${n:-0}"
        return
    fi
    sh=$(section_of "$s" Shape)
    if ! grep -Eq '^Shape: pair[[:space:]]*$' <<<"$sh"; then
        WC_CODE=E-SKC-NOT-A-PAIR
        wc_fail no_shape_pair "" "$s"
        return
    fi
    WC_KIND=ok
}

# wave 4: the newest workflow contract, the one resolved package and its contract.
wc_wave4() {
    local f c ws rs pc st rv rf rp
    f=$(newest_folder workflow)
    c="$f/return-contract.yaml"
    if [ -z "$f" ] || [ ! -f "$c" ] || [ ! -r "$c" ]; then
        wc_fail no_contract "" "${f:-$RUN_REL/workflow}"
        return
    fi
    ws=$(yaml_get "$c" worker_status)
    rs=$(oneline "$(yaml_get "$c" reason)")
    if [ "$ws" != succeeded ]; then
        wc_fail "worker_$(oneline "${ws:-none}")" "$rs" "folder=$f"
        return
    fi
    case "$rs" in E-*)
        wc_fail stop_code "$rs" "folder=$f"
        return
        ;;
    esac
    resolve_package || return
    pc="$PKG_DIR/return-contract.yaml"
    if [ ! -f "$pc" ] || [ ! -r "$pc" ]; then
        wc_fail no_package_contract "" "$pc"
        return
    fi
    st=$(yaml_get "$pc" status)
    if [ "$st" != success ]; then
        wc_fail "package_status_$(oneline "${st:-none}")" "" "package=$PKG_DIR"
        return
    fi
    rv=$(yaml_get "$pc" review_verdict)
    if [ "$rv" = FAIL ]; then
        wc_fail review_fail "" "open_blockers=$(oneline "$(yaml_get "$pc" open_blockers)")"
        return
    fi
    rf=$(yaml_get "$pc" reflect_status)
    case "$rf" in
        success) WC_KIND=ok ;;
        partial | failed | skipped)
            rp=$(oneline "$(yaml_get "$pc" reflect_report_path)")
            wc_warn W-SKC-REVIEW-SKIPPED "reflect_status=$rf reflect_report_path=${rp:-none}"
            ;;
        *) wc_fail bad_reflect_status "" "reflect_status=$(oneline "${rf:-none}")" ;;
    esac
}

# ledger_verdict <ledger> <location>: one line, "ok", "warn <W-code> <detail>" or
# "refused <status> <detail>", from the records of the package ledger (grammar of the
# implement skill ledger reference): the latest status record of every task, the last
# FINAL record, and what follows it.
ledger_verdict() {
    awk -v loc="$2" '
        function clip(s) { return substr(s, 1, 200) }
        /^T[0-9A-Za-z.-]+:[ \t]/ {
            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
            if (!(id in seen)) { seen[id] = 1; order[++n] = id }
            if ($2 == "complete" || $2 == "blocked") { if ($3 ~ /^verdict=/) st[id] = $2 }
            if (final != "") stale = 1
            next
        }
        /^FINAL:/ { final = $0; fkind = $2; stale = 0; arch = 0; lastarch = ""; anyfail = 0; next }
        /^ARCHIVE:/ {
            if (final != "") { arch++; lastarch = $2; if ($2 == "failed") anyfail = 1 }
            next
        }
        /^[ \t]*$/ { next }
        NR == 1 && /^#/ { next }
        { if (final != "") stale = 1 }
        END {
            if (n == 0) { print "refused no_tasks the ledger names no task"; exit }
            for (i = 1; i <= n; i++) {
                if (st[order[i]] != "complete") {
                    print "refused task_not_complete T" order[i] "=" (st[order[i]] == "" ? "none" : st[order[i]]); exit
                }
            }
            if (final == "") { print "refused no_final no FINAL record"; exit }
            if (stale) { print "refused stale_final " clip(final); exit }
            if (fkind != "pass") { print "refused final_" fkind " " clip(final); exit }
            if (loc == "done") {
                if (anyfail) { print "refused archive_failed " clip(final); exit }
                print "ok"; exit
            }
            if (arch > 0 && lastarch == "failed") { print "warn W-SKC-ARCHIVE-BLOCKED package=" loc; exit }
            print "refused not_archived the package is still in to-do and no ARCHIVE: failed record ends the ledger"
        }
    ' "$1"
}

# wave 5: the package ledger of the one resolved package.
wc_wave5() {
    local led out kind rest
    resolve_package || return
    led="$PKG_DIR/progress.md"
    if [ ! -f "$led" ] || [ ! -r "$led" ]; then
        wc_fail no_ledger "" "$led"
        return
    fi
    out=$(ledger_verdict "$led" "$PKG_LOC")
    kind=${out%% *}
    rest=""
    [ "$out" = "$kind" ] || rest=${out#* }
    case "$kind" in
        ok) WC_KIND=ok ;;
        warn) wc_warn "${rest%% *}" "${rest#* }" ;;
        *) wc_fail "${rest%% *}" "" "$([ "$rest" = "${rest%% *}" ] || printf '%s' "${rest#* }")" ;;
    esac
}

# wc_run <n>: set the WC_ variables for wave n (1 to 7).
wc_run() {
    WC_KIND=""
    WC_CODE=E-SKC-STEP-FAILED
    WC_STATUS=""
    WC_REASON=""
    WC_DETAIL=""
    case "$1" in
        1) wc_wave1 ;;
        2) wc_wave2 ;;
        3) wc_wave3 ;;
        4) wc_wave4 ;;
        5) wc_wave5 ;;
        6) wc_wave6 ;;
        7) wc_wave7 ;;
        *) usage_err "wave $1 has no proof to read: --wave takes a number from 1 to 7" ;;
    esac
    [ -n "$WC_KIND" ] || usage_err "wave $1 gave no result"
}

v_wave_check() {
    local run="" wave="" line
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --wave)
                [ $# -ge 2 ] || usage_err "--wave needs a number"
                wave=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    [[ "$wave" =~ ^[0-9]$ ]] || usage_err "--wave takes a number from 1 to 7"
    init_top
    parse_run_arg "$run"
    wc_run "$wave"
    case "$WC_KIND" in
        ok) printf 'wave-check: ok %s\n' "$wave" ;;
        warn) printf 'wave-check: warn %s %s %s\n' "$wave" "$WC_CODE" "$WC_DETAIL" ;;
        *)
            line="wave-check: refused $wave $WC_CODE $WC_STATUS"
            [ -z "$WC_REASON" ] || line+=" reason=$WC_REASON"
            [ -z "$WC_DETAIL" ] || line+=" $WC_DETAIL"
            printf '%s\n' "$line"
            exit 1
            ;;
    esac
}

# ---------------------------------------------------------------------------------------
# Build records and the ownership rule: snapshot, build-check, stage-plan
# The script only reads git and the run files. It never stages, reverts, resets, stashes or
# deletes. A path whose owner cannot be shown is never published, and no flag overrides it.
# It claims no detection of edits made while Implement runs: it compares what the records
# (the baseline, the build records, Implement's own start trees and its FINAL digest) show.
# ---------------------------------------------------------------------------------------

LEDGER=""
TASKS_TSV=""
FILES_ANY=""
FILES_DONE=""
PLANNED=""
NATT=0
OWN_FIRST=1
BASE_HEAD=""
BASE_BRANCH=""
OWN_STRETCH=""
OWN_EVIDENCE=""
CONF=()
FIN_READY=0
FIN_STATE=""
FIN_MATCH=0
PS_STATE=""
PS_FILES=""

# find_skill_file <skill> <file in it>: the installed copy first, the project copy second.
find_skill_file() {
    local c
    for c in "${HOME:-/nonexistent}/.claude/skills/$1/$2" "$TOP/.claude/skills/$1/$2"; do
        if [ -f "$c" ]; then
            printf '%s' "$c"
            return 0
        fi
    done
    return 1
}

# load_run: the baseline values and the branch now (RUN_REL and TOP are set).
load_run() {
    [ -f "$RUN_REL/baseline.txt" ] || usage_err "$RUN_REL has no baseline.txt: run baseline first"
    BASE_HEAD=$(rec_head "$RUN_REL/baseline.txt")
    BASE_BRANCH=$(sed -n 's/^branch: //p' "$RUN_REL/baseline.txt" | head -n 1)
    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
}

# need_package: the one saved package and its ledger path (the ledger may not exist yet).
need_package() {
    resolve_package || usage_err "the saved package cannot be resolved: $WC_STATUS $WC_DETAIL"
    LEDGER="$PKG_DIR/progress.md"
}

# find_ledger: LEDGER from the saved package id without failing (empty when there is none).
find_ledger() {
    local id loc
    LEDGER=""
    id=$(saved_package_id)
    [ -n "$id" ] || return 0
    for loc in to-do "done"; do
        if [ -f ".dev/tasks/$loc/$id/progress.md" ]; then
            LEDGER=".dev/tasks/$loc/$id/progress.md"
            break
        fi
    done
    return 0
}

rec_head() { sed -n 's/^head: //p' "$1" | head -n 1; }

rec_ledger_lines() {
    local n
    n=$(sed -n 's/^ledger-lines: //p' "$1" | head -n 1)
    printf '%s' "${n:-0}"
}

# head_blob <commit> <path>: the blob id of the path in the commit, or "deleted".
head_blob() {
    local b
    b=$(git ls-tree -r "$1" -- "$2" </dev/null 2>/dev/null | awk -F'[ \t]' 'NR == 1 {print $3}')
    printf '%s' "${b:-deleted}"
}

# rec_row <record> <path>: "index blob<TAB>working-tree blob" of a listed path, else nothing.
rec_row() { awk -F'\t' -v p="$2" 'NF == 4 && $4 == p {print $2 "\t" $3; exit}' "$1"; }

# rec_pair <record> <path>: the same pair; a path the record does not list is clean there,
# so it holds the blob of the record's HEAD.
rec_pair() {
    local r hb
    r=$(rec_row "$1" "$2")
    if [ -n "$r" ]; then
        printf '%s' "$r"
        return 0
    fi
    hb=$(head_blob "$(rec_head "$1")" "$2")
    if [ "$hb" = deleted ]; then printf -- '-\tdeleted'; else printf '%s\t%s' "$hb" "$hb"; fi
}

rec_work() {
    local r
    r=$(rec_pair "$1" "$2")
    printf '%s' "${r#*$'\t'}"
}

cur_pair() { printf '%s\t%s' "$(index_blob "$1")" "$(work_blob "$1")"; }

rec_start() { if [ "$1" = 1 ]; then printf '%s' "$RUN_REL/before-build.txt"; else printf '%s' "$RUN_REL/build-$1-start.txt"; fi; }
rec_end() { printf '%s' "$RUN_REL/build-$1-end.txt"; }

# count_attempts: NATT is the highest attempt that has a start record (0 before the build).
count_attempts() {
    NATT=0
    [ -f "$RUN_REL/before-build.txt" ] || return 0
    NATT=1
    while [ -f "$RUN_REL/build-$((NATT + 1))-start.txt" ]; do NATT=$((NATT + 1)); done
}

# ledger_tasks: "<line><TAB><kind><TAB><id><TAB><value>" for each start record (value = the
# tree id) and each complete or blocked record (value = its files= field).
ledger_tasks() {
    [ -n "$LEDGER" ] && [ -f "$LEDGER" ] || return 0
    awk '
        /^T[0-9A-Za-z.-]+: start sha=/ {
            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
            sha = $3; sub(/^sha=/, "", sha)
            print NR "\tstart\t" id "\t" sha
            next
        }
        /^T[0-9A-Za-z.-]+: (complete|blocked) verdict=/ {
            id = $1; sub(/^T/, "", id); sub(/:$/, "", id)
            f = $0; sub(/^.* files=/, "", f)
            print NR "\t" $2 "\t" id "\t" f
        }
    ' "$LEDGER"
}

# latest_files complete|any: "<id><TAB><path>" for each path of the files= field of each
# task's latest complete record (or latest complete or blocked record).
latest_files() {
    awk -F'\t' -v mode="$1" '
        $2 == "start" || NF < 4 { next }
        mode == "complete" && $2 != "complete" { next }
        { last[$3] = $4 }
        END {
            for (id in last) {
                k = split(last[id], f, ",")
                for (i = 1; i <= k; i++) if (f[i] != "") print id "\t" f[i]
            }
        }
    ' <<<"$TASKS_TSV"
}

# files_name <table> <path> [<only tasks>] [<except tasks>]: success when a files= entry, or a
# folder entry above the path, names it. A task list is comma-ended ids ("1,2,"): implement
# starts every task of a parallel batch before any of them edits.
files_name() {
    awk -F'\t' -v p="$2" -v only="${3:-}" -v ex="${4:-}" '
        only != "" && !index("," only, "," $1 ",") { next }
        ex != "" && index("," ex, "," $1 ",") { next }
        { e = $2; sub(/\/+$/, "", e); if (e != "" && (e == p || index(p, e "/") == 1)) f = 1 }
        END { exit f ? 0 : 1 }
    ' <<<"$1"
}

# files_exact <path>: success when a files= entry names exactly this path.
files_exact() {
    awk -F'\t' -v p="$1" '{ if ($2 == p) f = 1 } END { exit f ? 0 : 1 }' <<<"$FILES_ANY"
}

# between_stretch <path>: the stretch of a change made while no task ran. A new path that only
# a folder entry of a files= field covers is one that no task's files= names: unexplained.
between_stretch() {
    if files_name "$FILES_ANY" "$1" && ! files_exact "$1"; then printf unexplained; else printf between_attempts; fi
}

# explained <tasks> <path>: there is an open task and one of their latest records names the path.
explained() {
    [ -n "$1" ] && [ "$1" != "?" ] && files_name "$FILES_ANY" "$2" "$1"
}

# attempt_trees <n>: "<open tasks><TAB><tree>" for each task start record written after the
# ledger mark of the attempt's start record, in order, and no later than the attempt's end
# record (or, for a cut-off attempt, the start record of the next one): the start trees of a
# later attempt belong to that attempt. The open tasks are those started and not yet complete.
attempt_trees() {
    local hi=999999999
    if [ -f "$(rec_end "$1")" ]; then
        hi=$(rec_ledger_lines "$(rec_end "$1")")
    elif [ -f "$(rec_start $(($1 + 1)))" ]; then
        hi=$(rec_ledger_lines "$(rec_start $(($1 + 1)))")
    fi
    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" -v h="$hi" '
        $1 + 0 > h + 0 { exit }
        $2 == "complete" { delete open[$3] }
        $2 == "start" {
            open[$3] = 1
            if ($1 + 0 > m + 0) { s = ""; for (i in open) s = s i ","; print s "\t" $4 }
        }
    ' <<<"$TASKS_TSV"
}

# resumed_task <n>: the tasks that were started, and not completed, before attempt <n> began.
resumed_task() {
    awk -F'\t' -v m="$(rec_ledger_lines "$(rec_start "$1")")" '
        $1 + 0 > m + 0 { exit }
        $2 == "start" { open[$3] = 1 }
        $2 == "complete" { delete open[$3] }
        END { s = ""; for (i in open) s = s i ","; print s }
    ' <<<"$TASKS_TSV"
}

# planned_targets: the file paths the plan names in backticks (a name whose last part has a
# dot: a path with a slash, or a root-level file such as CHANGELOG.md). A name that is no file
# (a version, a label) is harmless: it is the same, absent, in the baseline and now.
# shortcut: a plan that names a target another way is not seen; the status entries and the
# files= fields of the ledger still are.
planned_targets() {
    local plan="$PKG_DIR/$PKG_ID.md"
    [ -f "$plan" ] || return 0
    grep -o '`[^` ]*`' "$plan" | tr -d '`' | sed 's|^\./||' | awk '
        $0 !~ "^[A-Za-z0-9_.][A-Za-z0-9_./@+-]*$" || $0 ~ /\.\./ || $0 ~ /\/$/ { next }
        $0 ~ /^\.dev\/(tasks|skill-creator)\// { next }
        { n = split($0, a, "/"); if (index(a[n], ".") > 0) print }
    ' | LC_ALL=C sort -u
}

# tree_blob <tree> <path>: the blob id of the path in the tree, or "deleted".
tree_blob() {
    local b
    b=$(git ls-tree -r "$1" -- "$2" </dev/null 2>/dev/null | awk -F'[ \t]' 'NR == 1 {print $3}')
    printf '%s' "${b:-deleted}"
}

# tree_in_evidence <tree>: success when a record's evidence section holds a line for the tree.
tree_in_evidence() {
    local f
    for f in "$RUN_REL"/before-build.txt "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt "$RUN_REL"/after-build.txt; do
        [ -f "$f" ] || continue
        awk -F'\t' -v t="$1" 'NF == 3 && $1 == t {f = 1} END {exit f ? 0 : 1}' "$f" && return 0
    done
    return 1
}

evidence_blob() {
    local f
    for f in "$RUN_REL"/before-build.txt "$RUN_REL"/build-*-start.txt "$RUN_REL"/build-*-end.txt "$RUN_REL"/after-build.txt; do
        [ -f "$f" ] || continue
        awk -F'\t' -v t="$1" -v p="$2" 'NF == 3 && $1 == t && $3 == p {print $2; exit}' "$f"
    done | head -n 1
}

# tree_work <tree> <path> <start record of the attempt>: the content of the path in the task
# start tree: read from git, else from an evidence section (a path with no evidence line is as
# the attempt's start record has it), else "?" (the tree can no longer be read: never explains).
tree_work() {
    local v
    if [[ "$1" =~ ^[0-9a-f]{40}$ ]] && git cat-file -e "$1^{tree}" </dev/null 2>/dev/null; then
        tree_blob "$1" "$2"
    elif tree_in_evidence "$1"; then
        v=$(evidence_blob "$1" "$2")
        if [ -n "$v" ]; then printf '%s' "$v"; else rec_work "$3" "$2"; fi
    else
        printf '?'
    fi
}

# final_prepare: when the build is finished (a passing FINAL and every task complete), read
# the state digest Implement's own helper prints now and compare it with the FINAL record.
final_prepare() {
    local h kind out
    [ "$FIN_READY" = 0 ] || return 0
    FIN_READY=1
    [ -n "$LEDGER" ] && [ -f "$LEDGER" ] || return 0
    # finished: every task complete and the last FINAL passed (archived or not yet archived)
    kind=$(ledger_verdict "$LEDGER" "$PKG_LOC")
    case "$kind" in ok* | warn* | "refused not_archived"*) ;; *) return 0 ;; esac
    FIN_STATE=$(sed -n 's/^FINAL: pass .* state=\([0-9a-f]*\)$/\1/p' "$LEDGER" | tail -n 1)
    [ -n "$FIN_STATE" ] || return 0
    h=$(find_skill_file sc-implement-protocol scripts/archive_workspace.py) ||
        usage_err "archive_workspace.py is in neither skill folder"
    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
    out=$(uv run --no-project python "$h" --root "$TOP" --package "$TOP/$PKG_DIR" --print-state </dev/null 2>/dev/null |
        tr -d '\n') || usage_err "archive_workspace.py --print-state failed"
    PS_STATE=$(printf '%s' "$out" | sed -n 's/.*"state": *"\([0-9a-f]*\)".*/\1/p')
    [ -n "$PS_STATE" ] || usage_err "archive_workspace.py --print-state printed no state"
    PS_FILES=$(printf '%s' "$out" | sed -n 's/.*"files": *\[\(.*\)\].*/\1/p' | grep -o '"[^"]*"' | tr -d '"' || true)
    if [ "$PS_STATE" = "$FIN_STATE" ]; then FIN_MATCH=1; fi
}

# final_covers <path>: a matching FINAL digest covers the path (it is a delivery file).
final_covers() {
    final_prepare
    [ "$FIN_MATCH" = 1 ] && grep -Fxq -- "$1" <<<"$PS_FILES"
}

walk_fail() {
    if files_name "$FILES_ANY" "$2" "" "$1"; then OWN_STRETCH=completed_task_changed; else OWN_STRETCH=unexplained; fi
    OWN_EVIDENCE=$3
}

# walk_attempt <n> <path>: follow the path through the stretches of attempt <n>: the attempt's
# start record, each task start tree in turn, then the end record (or the start record of the
# next attempt, or the tree now). A change is explained when the task running in that stretch
# names the path in its files= field. After a cut-off (no end record) the last stretch is
# explained only by a matching FINAL digest that covers the path. Returns 1 and sets
# OWN_STRETCH and OWN_EVIDENCE when a change is not explained.
walk_attempt() {
    local n=$1 p=$2 sa ea nx prev now task tid sha ev last=""
    sa=$(rec_start "$n")
    ea=$(rec_end "$n")
    nx=$(rec_start $((n + 1)))
    prev=$(rec_work "$sa" "$p")
    task=$(resumed_task "$n")
    while IFS=$'\t' read -r tid sha; do
        [ -n "$tid" ] || continue
        now=$(tree_work "$sha" "$p" "$sa")
        if [ "$now" = "?" ]; then
            task="?"
            continue
        fi
        if [ "$now" != "$prev" ] && ! explained "$task" "$p"; then
            walk_fail "$task" "$p" "tree $sha"
            return 1
        fi
        prev=$now
        task=$tid
        last=$sha
    done <<<"$(attempt_trees "$n")"
    if [ -f "$ea" ]; then
        now=$(rec_work "$ea" "$p")
        ev=${ea##*/}
    elif [ -f "$nx" ]; then
        # a cut-off attempt that a later start record follows: the check before that record
        # judged it, and the later record holds its evidence.
        now=$(rec_work "$nx" "$p")
        ev=${nx##*/}
    else
        now=$(work_blob "$p")
        if [ "$now" != "$prev" ] && ! final_covers "$p"; then
            if [ -n "$FIN_STATE" ] && [ "$FIN_MATCH" = 0 ]; then
                OWN_STRETCH=after_build
                OWN_EVIDENCE="FINAL state $FIN_STATE, now $PS_STATE"
            else
                # A path that another task completed and a running task does not name is a
                # completed task's path; the evidence compared is the last start tree read.
                ev="attempt $n has no end record and no matching FINAL digest covers it"
                if [ "$task" = "?" ]; then
                    OWN_STRETCH=unexplained
                    OWN_EVIDENCE=$ev
                else
                    walk_fail "$task" "$p" "$ev"
                    [ -z "$last" ] || OWN_EVIDENCE="tree $last"
                fi
            fi
            return 1
        fi
        return 0
    fi
    if [ "$now" != "$prev" ] && ! explained "$task" "$p"; then
        walk_fail "$task" "$p" "$ev"
        return 1
    fi
    return 0
}

# own_stretch <path>: the one function of the ownership rule. OWN_STRETCH stays empty when the
# path is unchanged or every change is explained; otherwise it names the stretch.
own_stretch() {
    local p=$1 a ea
    OWN_STRETCH=""
    OWN_EVIDENCE=""
    if [ -n "$(rec_row "$RUN_REL/baseline.txt" "$p")" ]; then
        OWN_STRETCH=before_run
        OWN_EVIDENCE=baseline.txt
        return 0
    fi
    if [ "$NATT" = 0 ]; then
        if [ "$(cur_pair "$p")" != "$(rec_pair "$RUN_REL/baseline.txt" "$p")" ]; then
            OWN_STRETCH=before_build
            OWN_EVIDENCE=baseline.txt
        fi
        return 0
    fi
    if [ -n "$(rec_row "$RUN_REL/before-build.txt" "$p")" ]; then
        OWN_STRETCH=before_build
        OWN_EVIDENCE=before-build.txt
        return 0
    fi
    for ((a = OWN_FIRST; a <= NATT; a++)); do
        walk_attempt "$a" "$p" || return 0
        ea=$(rec_end "$a")
        if [ "$a" -lt "$NATT" ] && [ -f "$ea" ] &&
            [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$(rec_start $((a + 1)))" "$p")" ]; then
            OWN_STRETCH=$(between_stretch "$p")
            OWN_EVIDENCE=${ea##*/}
            return 0
        fi
    done
    ea=$(rec_end "$NATT")
    if [ -f "$RUN_REL/after-build.txt" ]; then
        if [ -f "$ea" ] && [ "$(rec_pair "$ea" "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
            OWN_STRETCH=$(between_stretch "$p")
            OWN_EVIDENCE=${ea##*/}
        elif [ "$(cur_pair "$p")" != "$(rec_pair "$RUN_REL/after-build.txt" "$p")" ]; then
            OWN_STRETCH=after_build
            OWN_EVIDENCE=after-build.txt
        fi
    elif [ -f "$ea" ] && [ "$(cur_pair "$p")" != "$(rec_pair "$ea" "$p")" ]; then
        OWN_STRETCH=$(between_stretch "$p")
        OWN_EVIDENCE=${ea##*/}
    fi
    return 0
}

# pkg_guard: the plan and its source copy in this run's package must hold the content the first
# build record shows (Implement pins both after its first task; a person's edit would be
# published with the package, which the walk above does not look at). Compared with the
# latest record: after_build, between_attempts, or unexplained when the attempt was cut off.
pkg_guard() {
    local f cur ref s ev ea
    [ "$NATT" -ge 1 ] || return 0
    ea=$(rec_end "$NATT")
    for f in "$PKG_ID.md" source.md; do
        cur=$(work_blob "$PKG_DIR/$f")
        ref=$(rec_work "$RUN_REL/before-build.txt" ".dev/tasks/to-do/$PKG_ID/$f")
        [ "$cur" != "$ref" ] || continue
        if [ -f "$RUN_REL/after-build.txt" ]; then
            s=after_build
            ev=after-build.txt
        elif [ -f "$ea" ]; then
            s=between_attempts
            ev=${ea##*/}
        else
            s=unexplained
            ev="attempt $NATT has no end record"
        fi
        conflict_add "$PKG_DIR/$f" "$s" "$ev"
    done
}

# conflict_add <path> <stretch> <evidence>: one entry per path.
conflict_add() {
    local c
    if [ "${#CONF[@]}" -gt 0 ]; then
        for c in "${CONF[@]}"; do
            [ "${c%%$'\t'*}" != "$1" ] || return 0
        done
    fi
    CONF+=("$1"$'\t'"$2"$'\t'"$3")
}

# final_global_check: a finished build whose FINAL digest no longer matches was changed after
# its final review (after_build); name the delivery files that differ from the last record.
final_global_check() {
    local p last=""
    final_prepare
    [ -n "$FIN_STATE" ] && [ "$FIN_MATCH" = 0 ] || return 0
    if [ -f "$RUN_REL/after-build.txt" ]; then
        last=$RUN_REL/after-build.txt
    elif [ -f "$(rec_end "$NATT")" ]; then
        last=$(rec_end "$NATT")
    fi
    if [ -n "$last" ]; then
        while IFS= read -r p; do
            [ -n "$p" ] || continue
            [ "$(work_blob "$p")" = "$(rec_work "$last" "$p")" ] ||
                conflict_add "$p" after_build "FINAL state $FIN_STATE, now $PS_STATE"
        done <<<"$PS_FILES"
    fi
    if [ "${#CONF[@]}" -eq 0 ]; then
        conflict_add "$PKG_DIR/$PKG_ID.md" after_build "FINAL state $FIN_STATE, now $PS_STATE"
    fi
}

# head_is_run_commit: HEAD is this run's own commit: its only parent is the baseline commit and
# its message holds the trailer line of the run key.
head_is_run_commit() {
    local key parents
    key=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
    [ -n "$key" ] || return 1
    parents=$(git rev-list --parents -n 1 HEAD </dev/null 2>/dev/null) || return 1
    [ "$parents" = "$(git rev-parse HEAD </dev/null) $BASE_HEAD" ] || return 1
    git log -1 --format=%B HEAD </dev/null | grep -Fxq "Skill-creator-run: $key"
}

# conflict_stop <wave>: write conflict.md whole, then print the refusal line (exit 1). The first
# entry's stretch and every path with that stretch are on the line; the file has them all.
conflict_stop() {
    local wave=$1 row p s e first paths="" st="" all="" moved=0 tf="$RUN_REL/conflict.md.tmp.$$"
    {
        printf 'Skill creator ownership conflict\nwave: %s\nchecked: %s\npaths:\n' "$wave" "$(utc_now)"
        for row in "${CONF[@]}"; do printf -- '- %s\n' "$row"; done
        printf 'recovery:\n'
        # HEAD is no file: its recovery lines read the commits made since the baseline
        for row in "${CONF[@]}"; do
            # quoted for the shell: a person pastes these lines, and any file name can be here
            if [ "${row%%$'\t'*}" = HEAD ]; then moved=1; else all+=" $(printf '%q' "${row%%$'\t'*}")"; fi
        done
        if [ -n "$all" ]; then
            printf 'git status --short --%s\n' "$all"
            printf 'git diff --%s\n' "$all"
        fi
        if [ "$moved" = 1 ]; then
            printf 'git log --oneline %s..HEAD\n' "$BASE_HEAD"
            printf 'git diff --stat %s HEAD\n' "$BASE_HEAD"
        fi
        for row in "${CONF[@]}"; do
            p=${row%%$'\t'*}
            e=${row##*$'\t'}
            case "$e" in "tree "*) printf 'git diff %s -- %q\n' "${e#tree }" "$p" ;; esac
        done
    } >"$tf" && mv -f -- "$tf" "$RUN_REL/conflict.md" || usage_err "cannot write $RUN_REL/conflict.md"
    first=${CONF[0]}
    st=${first#*$'\t'}
    st=${st%%$'\t'*}
    for row in "${CONF[@]}"; do
        p=${row%%$'\t'*}
        s=${row#*$'\t'}
        s=${s%%$'\t'*}
        [ "$s" = "$st" ] && paths+=" $p"
    done
    refuse E-SKC-OWNERSHIP "$st$paths"
}

# candidates: every path to look at, one per line: the status now, every path a record lists,
# the planned targets and the files= paths; never the run folder or this run's package folder.
candidates() {
    local f
    {
        status_entries | cut -f2
        for f in "$RUN_REL"/baseline.txt "$RUN_REL"/before-build.txt "$RUN_REL"/build-*.txt "$RUN_REL"/after-build.txt; do
            [ -f "$f" ] && awk -F'\t' 'NF == 4 {print $4} NF == 3 {print $3}' "$f"
        done
        printf '%s\n' "$PLANNED"
        awk -F'\t' '{print $2}' <<<"$FILES_ANY"
    } | LC_ALL=C sort -u | grep -v -e '^$' -e '^-$' -e '^\.dev/skill-creator/' -e "^\.dev/tasks/to-do/$PKG_ID/" -e "^\.dev/tasks/done/$PKG_ID/" || true
}

# ---------------------------------------------------------------------------------------
# snapshot --run <run> --at before-build|attempt-start|attempt-end|after-build
# ---------------------------------------------------------------------------------------

# evidence_section <attempt>: what Implement recorded in the attempt. For each task start tree
# written after the attempt's ledger mark: "<tree><TAB><blob or deleted><TAB><path>" for every
# path whose state in the tree differs from the attempt's start record.
evidence_section() {
    local sa head tid sha p tb sb rows=0 trows
    sa=$(rec_start "$1")
    head=$(rec_head "$sa")
    printf 'evidence:\n'
    while IFS=$'\t' read -r tid sha; do
        [ -n "$tid" ] || continue
        [[ "$sha" =~ ^[0-9a-f]{40}$ ]] && git cat-file -e "$sha^{tree}" </dev/null 2>/dev/null || continue
        trows=$rows
        while IFS= read -r p; do
            [ -n "$p" ] || continue
            [[ "$p" == .dev/skill-creator/* ]] && continue
            tb=$(tree_blob "$sha" "$p")
            sb=$(rec_work "$sa" "$p")
            if [ "$tb" != "$sb" ]; then
                printf '%s\t%s\t%s\n' "$sha" "$tb" "$p"
                rows=$((rows + 1))
            fi
        done < <({
            git diff-tree -r --no-renames --name-only -z "$head" "$sha" </dev/null 2>/dev/null | tr '\0' '\n'
            awk -F'\t' 'NF == 4 {print $4}' "$sa"
        } | LC_ALL=C sort -u)
        # A readable tree that differs nowhere gets one marker line, so that a later check can
        # tell it from a tree that was unreadable when the record was written (no line at all).
        if [ "$rows" = "$trows" ]; then
            printf '%s\tunchanged\t-\n' "$sha"
            rows=$((rows + 1))
        fi
    done <<<"$(attempt_trees "$1")"
    [ "$rows" -gt 0 ] || printf -- '- none\n'
}

v_snapshot() {
    local run="" at="" file n evid="" ll=0
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --at)
                [ $# -ge 2 ] || usage_err "--at needs a point"
                at=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    case "$at" in before-build | attempt-start | attempt-end | after-build) ;; *) usage_err "--at takes before-build, attempt-start, attempt-end or after-build" ;; esac
    init_top
    parse_run_arg "$run"
    load_run
    [ -n "$BRANCH" ] || usage_err "HEAD is not on a branch"
    find_ledger
    TASKS_TSV=$(ledger_tasks)
    [ -z "$LEDGER" ] || ll=$(grep -c '' "$LEDGER" || true)
    count_attempts
    case "$at" in
        before-build)
            file=before-build.txt
            n=1
            ;;
        attempt-start)
            [ "$NATT" -ge 1 ] || usage_err "attempt-start needs before-build.txt first"
            # An attempt that has a start record, no end record and no ledger line written
            # since has not run: a second call is the same point, so it is kept as written.
            if [ ! -f "$(rec_end "$NATT")" ] && [ "$(rec_ledger_lines "$(rec_start "$NATT")")" = "$ll" ]; then
                printf 'snapshot: kept %s\n' "$(rec_start "$NATT")"
                return 0
            fi
            n=$((NATT + 1))
            file=build-$n-start.txt
            [ -f "$(rec_end "$NATT")" ] || evid=$NATT
            ;;
        attempt-end)
            [ "$NATT" -ge 1 ] || usage_err "attempt-end needs before-build.txt first"
            n=$NATT
            file=build-$n-end.txt
            evid=$n
            ;;
        after-build)
            [ "$NATT" -ge 1 ] || usage_err "after-build needs before-build.txt first"
            n=$NATT
            file=after-build.txt
            [ -f "$(rec_end "$NATT")" ] || evid=$NATT
            ;;
    esac
    if [ -f "$RUN_REL/$file" ]; then
        printf 'snapshot: kept %s\n' "$RUN_REL/$file"
        return 0
    fi
    {
        manifest_text "Skill creator build record" "attempt: $n" "ledger-lines: $ll"
        [ -z "$evid" ] || evidence_section "$evid"
    } >"$RUN_REL/$file.tmp.$$" || usage_err "cannot write $RUN_REL/$file"
    mv -f -- "$RUN_REL/$file.tmp.$$" "$RUN_REL/$file" || usage_err "cannot write $RUN_REL/$file"
    printf 'snapshot: written %s %s\n' "$RUN_REL/$file" "$MANIFEST_COUNT"
}

# ---------------------------------------------------------------------------------------
# build-check --run <run>
# ---------------------------------------------------------------------------------------

v_build_check() {
    local run="" p n=0 head
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    init_top
    parse_run_arg "$run"
    load_run
    if [ -z "$BRANCH" ] || [ "$BRANCH" != "$BASE_BRANCH" ]; then
        refuse E-SKC-BRANCH branch_changed "the run started on $BASE_BRANCH, this is ${BRANCH:-a detached HEAD}"
    fi
    need_package
    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
    if [ "$head" != "$BASE_HEAD" ] && ! head_is_run_commit; then
        conflict_add HEAD head_moved "baseline $BASE_HEAD, now $head"
        conflict_stop 5
    fi
    TASKS_TSV=$(ledger_tasks)
    FILES_ANY=$(latest_files any)
    PLANNED=$(planned_targets)
    count_attempts
    # Before the first call every planned target is compared with the baseline. At a rerun the
    # latest attempt is followed through its stretches, and every path that is a planned
    # target or that a task names is checked; a path nobody names is left alone.
    OWN_FIRST=$NATT
    [ "$OWN_FIRST" -ge 1 ] || OWN_FIRST=1
    while IFS= read -r p; do
        [ -n "$p" ] || continue
        [ ! -d "$p" ] || [ -L "$p" ] || continue
        n=$((n + 1))
        if [ "$NATT" = 0 ]; then
            grep -Fxq -- "$p" <<<"$PLANNED" || continue
        else
            grep -Fxq -- "$p" <<<"$PLANNED" || files_name "$FILES_ANY" "$p" || continue
        fi
        own_stretch "$p"
        [ -z "$OWN_STRETCH" ] || conflict_add "$p" "$OWN_STRETCH" "$OWN_EVIDENCE"
    done <<<"$(candidates)"
    [ "$NATT" = 0 ] || final_global_check
    pkg_guard
    [ "${#CONF[@]}" -eq 0 ] || conflict_stop 5
    printf 'build-check: ok checked=%s\n' "$n"
}

# ---------------------------------------------------------------------------------------
# stage-plan --run <run> --plan-id <id> --key <key>
# ---------------------------------------------------------------------------------------

v_stage_plan() {
    local run="" pid="" key="" pkey xy p id e r head row tf
    local -a stage=() left=()
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --plan-id)
                [ $# -ge 2 ] || usage_err "--plan-id needs an id"
                pid=$2
                shift 2
                ;;
            --key)
                [ $# -ge 2 ] || usage_err "--key needs a key"
                key=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    [ -n "$pid" ] && [ -n "$key" ] || usage_err "--plan-id and --key are required"
    init_top
    parse_run_arg "$run"
    load_run
    pkey=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
    [ "$key" = "$pkey" ] || usage_err "--key is not the key of $RUN_REL"
    need_package
    [ "$pid" = "$PKG_ID" ] || usage_err "--plan-id $pid is not the saved package $PKG_ID"
    [ -f "$LEDGER" ] || usage_err "$LEDGER does not exist"
    TASKS_TSV=$(ledger_tasks)
    FILES_ANY=$(latest_files any)
    FILES_DONE=$(latest_files complete)
    PLANNED=$(planned_targets)
    count_attempts
    OWN_FIRST=1
    # An approved entry that is absolute, holds .. or resolves outside the checkout stops.
    while IFS=$'\t' read -r id e; do
        [ -n "$e" ] || continue
        case "$e" in /* | .. | ../* | */../* | */..) refuse E-SKC-COMMIT outside_repo "$e" ;; esac
        r=$(realpath -m -- "$TOP/$e") || refuse E-SKC-COMMIT outside_repo "$e"
        case "$r" in "$TOP"/* | "$TOP") ;; *) refuse E-SKC-COMMIT outside_repo "$e" ;; esac
    done <<<"$FILES_DONE"

    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
    if [ "$head" != "$BASE_HEAD" ] && ! head_is_run_commit; then
        conflict_add HEAD head_moved "baseline $BASE_HEAD, now $head"
    fi
    while IFS=$'\t' read -r xy p; do
        [ -n "$p" ] || continue
        # added to the index and gone from the tree: the archive move, nothing to commit
        [ "$xy" != AD ] || continue
        case "$p" in
            .dev/tasks/to-do/"$PKG_ID"/* | .dev/tasks/done/"$PKG_ID"/*)
                stage+=("$p")
                continue
                ;;
            .dev/tasks/*)
                left+=("$p (other package: staged, not committed)")
                continue
                ;;
            .claude/settings.json) ;;
            .claude/*)
                left+=("$p (not approved)")
                continue
                ;;
        esac
        if files_name "$FILES_DONE" "$p"; then
            own_stretch "$p"
            if [ -n "$OWN_STRETCH" ]; then
                conflict_add "$p" "$OWN_STRETCH" "$OWN_EVIDENCE"
            else
                stage+=("$p")
            fi
        elif [ -n "$(rec_row "$RUN_REL/baseline.txt" "$p")" ]; then
            left+=("$p (before the run)")
        else
            left+=("$p (during the run)")
        fi
    done <<<"$(status_entries | LC_ALL=C sort -u -t$'\t' -k2,2)"
    final_global_check
    pkg_guard
    tf="$RUN_REL/stage.txt.tmp.$$"
    {
        printf 'Skill creator stage plan\nplan: %s\nledger: %s\nstage:\n' "$PKG_ID" "$LEDGER"
        if [ "${#stage[@]}" -gt 0 ]; then printf '%s\n' "${stage[@]}" | LC_ALL=C sort -u | sed 's/^/- /'; fi
        printf 'conflicts:\n'
        if [ "${#CONF[@]}" -gt 0 ]; then
            for row in "${CONF[@]}"; do
                p=${row%%$'\t'*}
                e=${row#*$'\t'}
                printf -- '- %s (%s)\n' "$p" "${e%%$'\t'*}"
            done
        fi
        printf 'left out:\n'
        if [ "${#left[@]}" -gt 0 ]; then printf '%s\n' "${left[@]}" | LC_ALL=C sort -u | sed 's/^/- /'; fi
    } >"$tf" && mv -f -- "$tf" "$RUN_REL/stage.txt" || usage_err "cannot write $RUN_REL/stage.txt"
    [ "${#CONF[@]}" -eq 0 ] || conflict_stop 6
    # the session types each stage path unquoted into two git lines
    for p in ${stage[@]+"${stage[@]}"}; do
        [[ "$p" =~ ^[A-Za-z0-9._/@+-]+$ ]] ||
            refuse E-SKC-COMMIT unsafe_path "$(printf '%q' "$p") holds a character outside letters, digits and . _ / @ + -: rename the file"
    done
    if [ "${#stage[@]}" -eq 0 ]; then
        if [ "$head" != "$BASE_HEAD" ]; then
            printf 'stage-plan: adopt %s\n' "$head"
            return 0
        fi
        refuse E-SKC-COMMIT nothing_to_commit "no approved path has a change"
    fi
    printf 'stage-plan: ok stage=%s left_out=%s\n' \
        "$(printf '%s\n' "${stage[@]}" | LC_ALL=C sort -u | grep -c .)" \
        "$(if [ "${#left[@]}" -gt 0 ]; then printf '%s\n' "${left[@]}" | LC_ALL=C sort -u | grep -c .; else printf 0; fi)"
}
# ---------------------------------------------------------------------------------------
# Publication: record-commit, gate, push-check, record-push (the commit.md record)
# The four writes to git are run by the session as plain commands; these verbs decide and
# record. commit.md is rewritten whole by record-commit; gate sets its plan gate line and
# record-push its pushed line; nothing else changes it.
# ---------------------------------------------------------------------------------------

# commit_get <label>: the value of a "<label>: value" line of commit.md.
commit_get() { sed -n "s/^$1: //p" "$RUN_REL/commit.md" 2>/dev/null | head -n 1; }

# commit_set <label> <value>: replace the first "<label>: " line of commit.md, written whole.
commit_set() {
    local tf="$RUN_REL/commit.md.tmp.$$"
    awk -v l="$1: " -v v="$2" 'index($0, l) == 1 && !d {print l v; d = 1; next} {print}' "$RUN_REL/commit.md" >"$tf" &&
        mv -f -- "$tf" "$RUN_REL/commit.md" || usage_err "cannot write $RUN_REL/commit.md"
}

# remote_tip <branch>: the 40-hex id of refs/heads/<branch> on origin (one read), else nothing.
remote_tip() {
    git ls-remote origin "refs/heads/$1" </dev/null 2>/dev/null | awk -v r="refs/heads/$1" '$2 == r {print $1; exit}'
}

# stage_section <label>: the "- " entries under "<label>:" of stage.txt.
stage_section() {
    awk -v want="$1:" '$0 == want {f = 1; next} /^[a-z ]+:$/ {f = 0} f && /^- / {sub(/^- /, ""); print}' "$RUN_REL/stage.txt" 2>/dev/null
}

# approved_path <path>: the path is in the approved set (files= of the latest complete record
# of each task, or under this run's package folder), never a .claude path other than the
# settings file and never under the run folder tree.
approved_path() {
    case "$1" in
        .dev/skill-creator/*) return 1 ;;
        .claude/settings.json) ;;
        .claude/*) return 1 ;;
        .dev/tasks/to-do/"$PKG_ID"/* | .dev/tasks/done/"$PKG_ID"/*) return 0 ;;
    esac
    files_name "$FILES_DONE" "$1"
}

# only_run_arg <verb args...>: the one --run argument of a verb that takes nothing else (ONLY_RUN).
only_run_arg() {
    local run=""
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    ONLY_RUN=$run
}

v_record_commit() {
    local run="" key="" adopt=0 pkey sbranch head parents c p files stage left
    while [ $# -gt 0 ]; do
        case "$1" in
            --run)
                [ $# -ge 2 ] || usage_err "--run needs a folder"
                run=$2
                shift 2
                ;;
            --key)
                [ $# -ge 2 ] || usage_err "--key needs a key"
                key=$2
                shift 2
                ;;
            --adopt)
                adopt=1
                shift
                ;;
            *) usage_err "unknown argument $1" ;;
        esac
    done
    [ -n "$key" ] || usage_err "--key is required"
    init_top
    parse_run_arg "$run"
    load_run
    pkey=$(sed -n 's/^key: //p' "$RUN_REL/preflight.md" 2>/dev/null | head -n 1)
    [ "$key" = "$pkey" ] || usage_err "--key is not the key of $RUN_REL"
    sbranch=$(sed -n 's/^branch: //p' "$RUN_REL/preflight.md" | head -n 1)
    [ -n "$BRANCH" ] && [ "$BRANCH" = "$sbranch" ] ||
        refuse E-SKC-COMMIT branch_moved "the run is on $sbranch, this is ${BRANCH:-a detached HEAD}"
    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
    if [ -f "$RUN_REL/commit.md" ]; then
        # a rerun: the record of this commit is kept as it is (its gate and push lines stay)
        c=$(commit_get commit)
        [ "$c" = "$head" ] || refuse E-SKC-COMMIT recorded_commit_differs "recorded $c, HEAD $head"
        printf 'record-commit: ok %s\n' "$head"
        return 0
    fi
    [ "$head" != "$BASE_HEAD" ] || refuse E-SKC-COMMIT no_commit "HEAD is still the baseline commit"
    parents=$(git rev-list --parents -n 1 HEAD </dev/null 2>/dev/null) || usage_err "git rev-list failed"
    [ "$parents" = "$head $BASE_HEAD" ] ||
        refuse E-SKC-COMMIT parent_not_baseline "the only parent of HEAD must be $BASE_HEAD"
    git log -1 --format=%B HEAD </dev/null | grep -Fxq "Skill-creator-run: $key" ||
        refuse E-SKC-COMMIT no_trailer "the commit message holds no line Skill-creator-run: $key"
    files=$(git diff-tree --no-commit-id --name-only --no-renames -r -z HEAD </dev/null | tr '\0' '\n' | LC_ALL=C sort -u | sed '/^$/d') ||
        usage_err "git diff-tree failed"
    if [ "$adopt" = 1 ]; then
        need_package
        TASKS_TSV=$(ledger_tasks)
        FILES_DONE=$(latest_files complete)
        while IFS= read -r p; do
            [ -n "$p" ] || continue
            approved_path "$p" || refuse E-SKC-COMMIT outside_approved_set "$p"
        done <<<"$files"
    else
        [ -f "$RUN_REL/stage.txt" ] || usage_err "$RUN_REL/stage.txt is missing: run stage-plan first"
        stage=$(stage_section stage | LC_ALL=C sort -u)
        if [ "$files" != "$stage" ]; then
            p=$(comm -3 <(printf '%s\n' "$files") <(printf '%s\n' "$stage") | sed -e '/^$/d' -e 's/^[[:space:]]*//' | head -n 1)
            refuse E-SKC-COMMIT file_list_differs "$p"
        fi
    fi
    left=$(stage_section 'left out')
    {
        printf 'Skill creator commit\ncommit: %s\nbranch: %s\nbase: %s\nkey: %s\nplan gate: not run\npushed: no\npaths:\n' \
            "$head" "$BRANCH" "$BASE_HEAD" "$key"
        if [ -n "$files" ]; then printf '%s\n' "$files" | sed 's/^/- /'; fi
        printf 'left out:\n'
        if [ -n "$left" ]; then printf '%s\n' "$left" | sed 's/^/- /'; fi
    } >"$RUN_REL/commit.md.tmp.$$" && mv -f -- "$RUN_REL/commit.md.tmp.$$" "$RUN_REL/commit.md" ||
        usage_err "cannot write $RUN_REL/commit.md"
    printf 'record-commit: ok %s\n' "$head"
}

v_gate() {
    local rem out rc st
    only_run_arg "$@"
    init_top
    parse_run_arg "$ONLY_RUN"
    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
    if [ "$(commit_get 'plan gate')" = ok ]; then
        printf 'gate: kept\n'
        return 0
    fi
    read_role development DEV
    rem=$(find_skill_file sc-workflow-protocol scripts/remediate.py) ||
        usage_err "remediate.py is in neither skill folder"
    command -v uv >/dev/null 2>&1 || usage_err "uv is not installed"
    out=$(uv run --no-project "$rem" gate --root . --base "origin/$DEV" </dev/null 2>/dev/null)
    rc=$?
    st=$(printf '%s' "$out" | tr -d '\n' | grep -o '"status": *"[a-z]*"' | head -n 1 | sed 's/.*"\([a-z]*\)"$/\1/')
    printf '%s\n' "$out" >"$RUN_REL/gate.json.tmp.$$" && mv -f -- "$RUN_REL/gate.json.tmp.$$" "$RUN_REL/gate.json" ||
        usage_err "cannot write $RUN_REL/gate.json"
    if [ "$rc" = 0 ] && [ "$st" = ok ]; then
        commit_set 'plan gate' ok
        printf 'gate: ok\n'
    elif [ "$rc" = 1 ] || [ "$st" = refused ]; then
        commit_set 'plan gate' refused
        refuse E-SKC-PLAN-GATE
    else
        usage_err "the plan gate gave no answer (exit $rc)"
    fi
}

# push-check: reads commit.md and the branch rules; it refuses and gives the values the push needs. It
# reads the roles and the shared protected
# list again, so a list that can no longer be read stops before anything is pushed.
v_push_check() {
    local g head tip
    only_run_arg "$@"
    init_top
    parse_run_arg "$ONLY_RUN"
    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
    PUSH_COMMIT=$(commit_get commit)
    PUSH_BRANCH=$(commit_get branch)
    g=$(commit_get 'plan gate')
    [[ "$PUSH_COMMIT" =~ ^[0-9a-f]{40}$ ]] && [ -n "$PUSH_BRANCH" ] || usage_err "commit.md holds no commit or branch"
    read_role development DEV
    read_role staging STG
    read_role release REL
    read_protected
    [ "$g" = ok ] || refuse E-SKC-PLAN-GATE "plan_gate_${g// /_}"
    BRANCH=$(git symbolic-ref --short -q HEAD </dev/null 2>/dev/null) || BRANCH=""
    [ "$BRANCH" = "$PUSH_BRANCH" ] ||
        refuse E-SKC-PUSH branch_moved "recorded $PUSH_BRANCH, now ${BRANCH:-a detached HEAD}"
    if [ "$BRANCH" = "$DEV" ] || [ "$BRANCH" = "$STG" ] || [ "$BRANCH" = "$REL" ] || [ "$PROT_VALUE" = true ]; then
        refuse E-SKC-PUSH protected_branch "$BRANCH is named by a role or by the protected list"
    fi
    head=$(git rev-parse HEAD </dev/null 2>/dev/null) || usage_err "HEAD has no commit"
    if [ "$head" != "$PUSH_COMMIT" ]; then
        if git merge-base --is-ancestor "$PUSH_COMMIT" "$head" </dev/null 2>/dev/null; then
            refuse E-SKC-PUSH head_moved "recorded $PUSH_COMMIT, HEAD $head"
        fi
        refuse E-SKC-PUSH commit_gone "recorded $PUSH_COMMIT is not in the history of HEAD"
    fi
    tip=$(remote_tip "$BRANCH") || tip=""
    if [ -n "$tip" ] && [ "$tip" = "$PUSH_COMMIT" ]; then
        printf 'push-check: done\n'
    else
        printf 'push-check: needed %s\n' "$BRANCH"
    fi
}

v_record_push() {
    local c b tip
    only_run_arg "$@"
    init_top
    parse_run_arg "$ONLY_RUN"
    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: run record-commit first"
    c=$(commit_get commit)
    b=$(commit_get branch)
    [[ "$c" =~ ^[0-9a-f]{40}$ ]] && [ -n "$b" ] || usage_err "commit.md holds no commit or branch"
    tip=$(remote_tip "$b") || tip=""
    if [ -n "$tip" ] && [ "$tip" = "$c" ]; then
        commit_set pushed yes
        printf 'record-push: ok\n'
    else
        refuse E-SKC-PUSH not_on_origin "remote tip ${tip:-none}, recorded $c"
    fi
}

# wave 6: commit.md holds a commit id, plan gate: ok and pushed: yes. A missing part is the
# refusal of the verb that makes it, never the wave-failed code.
wc_wave6() {
    local f="$RUN_REL/commit.md" c g p
    if [ ! -f "$f" ] || [ ! -r "$f" ]; then
        WC_CODE=E-SKC-COMMIT
        wc_fail no_commit_record "" "$f"
        return
    fi
    c=$(commit_get commit)
    g=$(commit_get 'plan gate')
    p=$(commit_get pushed)
    if ! [[ "$c" =~ ^[0-9a-f]{40}$ ]]; then
        WC_CODE=E-SKC-COMMIT
        wc_fail no_commit "" "$f"
    elif [ "$g" != ok ]; then
        WC_CODE=E-SKC-PLAN-GATE
        wc_fail "plan_gate_$(oneline "${g:-none}" | tr ' ' '_')" "" "$f"
    elif [ "$p" != yes ]; then
        WC_CODE=E-SKC-PUSH
        wc_fail not_pushed "" "$f"
    else
        WC_KIND=ok
    fi
}

# ---------------------------------------------------------------------------------------
# Wave 7 and pr-lookup: the run logs of the review tool, the one read-only pull request
# lookup and the rule that recognises a later review the person ran. Everything here only
# reads; the creator never starts a new review of a pull request whose review ended without
# a clean result, never picks a log by file time and never guesses.
# ---------------------------------------------------------------------------------------

W7_REPO=""
W7_BRANCH=""
W7_BASE=""
W7_COMMIT=""
W7_FDIR=""
W7_LOG=""
W7_N=""
W7_PERSON=""
W7_TIP=""
W7_TIP_READ=0
W7_KIND=""
W7_CODE=""
W7_STATUS=""
W7_REASON=""
W7_DETAIL=""
W7_LOGS=()
LK_DONE=0
LK_OK=0
LK_ROWS=""
LK_ERR=""
F_TERM=""
F_REASON=""
F_TS=""
F_RUN=""
F_PUSH=""
JS_BAD=0
JS_RUN_ID=""
JS_FIRST_TS=""
JS_TERM=""
JS_TERM_REASON=""
JS_TERM_TS=""
JS_PUSH_SHA=""
JS_REPO_N=0
JS_REPO_BAD=0
JS_NUM_N=0
JS_NUM_BAD=0
JS_HEAD_N=0
JS_HEAD_BAD=0

# jl_summary <log> <repo> <number> <head>: key=value lines about one run log (JSON lines):
# bad (the first line that is not a JSON object with an event_type, else 0), events, run_id,
# first_ts, the last terminal event (term, term_reason, term_ts), push_sha (target_sha of the
# last push_completed event), and for pr.repo, pr.number and pr.head the count of events that
# carry it (n) and of those that differ from the expected value (bad). The reason is read at
# the top level of an event, else in its payload.
# shortcut: values inside arrays are not read, upgrade if a log ever carries these fields there.
jl_summary() {
    JL_REPO=$2 JL_NUM=$3 JL_HEAD=$4 awk '
        function scan(s,    i, n, c, j, cc, val, isstr, k, arr, path) {
            delete V
            delete IS
            err = ""
            n = length(s); i = 1; d = 0; pend = ""
            while (i <= n) {
                c = substr(s, i, 1)
                if (c == " " || c == "\t" || c == "\r") { i++; continue }
                if (c == "{" || c == "[") {
                    d++; ct[d] = c; ck[d] = pend; pend = ""
                    expk[d] = (c == "{") ? 1 : 0
                    i++; continue
                }
                if (c == "}" || c == "]") {
                    if (d < 1 || (c == "}" && ct[d] != "{") || (c == "]" && ct[d] != "[")) { err = "close"; return }
                    d--; i++; continue
                }
                if (c == ",") { if (d >= 1 && ct[d] == "{") expk[d] = 1; i++; continue }
                if (c == ":") { i++; continue }
                if (c == "\"") {
                    j = i + 1; val = ""
                    while (j <= n) {
                        cc = substr(s, j, 1)
                        if (cc == "\\") { val = val substr(s, j, 2); j += 2; continue }
                        if (cc == "\"") break
                        val = val cc; j++
                    }
                    if (j > n) { err = "unterminated"; return }
                    i = j + 1; isstr = 1
                } else {
                    j = i
                    while (j <= n && substr(s, j, 1) !~ /[],} \t\r]/) j++
                    val = substr(s, i, j - i); i = j; isstr = 0
                }
                if (d < 1) { err = "toplevel"; return }
                if (ct[d] == "{" && expk[d]) { pend = val; cur[d] = val; expk[d] = 0; continue }
                arr = 0; path = ""
                for (k = 1; k <= d; k++) if (ct[k] == "[") arr = 1
                if (!arr) {
                    for (k = 2; k <= d; k++) path = path ck[k] "."
                    path = path cur[d]
                    V[path] = val; IS[path] = isstr
                }
                pend = ""
            }
            if (d != 0) err = "open"
        }
        function str(p) { return ((p in V) && IS[p]) ? V[p] : "" }
        {
            line = $0
            if (line ~ /^[ \t\r]*$/) next
            scan(line)
            sub(/^[ \t\r]+/, "", line)
            if (err != "" || substr(line, 1, 1) != "{" || !("event_type" in V)) { bad = NR; exit }
            events++
            et = V["event_type"]
            ts = str("timestamp")
            if (events == 1) first_ts = ts
            if (run_id == "" && ("run_id" in V)) run_id = V["run_id"]
            if ("pr.repo" in V) { repo_n++; if (tolower(V["pr.repo"]) != tolower(ENVIRON["JL_REPO"])) repo_bad++ }
            if ("pr.number" in V) { num_n++; if (V["pr.number"] != ENVIRON["JL_NUM"]) num_bad++ }
            if ("pr.head" in V) { head_n++; if (V["pr.head"] != ENVIRON["JL_HEAD"]) head_bad++ }
            if (et ~ /^terminal_(clean|max_rounds|halted|timeout|failed|augment_no_response)$/) {
                term = et; term_ts = ts
                term_reason = str("reason")
                if (term_reason == "") term_reason = str("payload.reason")
            }
            if (et == "push_completed") {
                sha = str("target_sha")
                if (sha == "") sha = str("payload.target_sha")
                if (sha != "") push_sha = sha
            }
        }
        END {
            printf "bad=%d\nevents=%d\nrun_id=%s\nfirst_ts=%s\n", bad + 0, events + 0, run_id, first_ts
            printf "term=%s\nterm_reason=%s\nterm_ts=%s\npush_sha=%s\n", term, term_reason, term_ts, push_sha
            printf "repo_n=%d\nrepo_bad=%d\nnum_n=%d\nnum_bad=%d\nhead_n=%d\nhead_bad=%d\n", repo_n + 0, repo_bad + 0, num_n + 0, num_bad + 0, head_n + 0, head_bad + 0
        }
    ' "$1"
}

# jl_load <log> <repo> <number> <head>: sets the JS_ variables from jl_summary; returns 1 when
# the log cannot be read as JSON lines.
jl_load() {
    local out k v
    out=$(jl_summary "$@" 2>/dev/null) || return 1
    while IFS='=' read -r k v; do
        case "$k" in
            bad) JS_BAD=$v ;;
            run_id) JS_RUN_ID=$v ;;
            first_ts) JS_FIRST_TS=$v ;;
            term) JS_TERM=$v ;;
            term_reason) JS_TERM_REASON=$(oneline "$v") ;;
            term_ts) JS_TERM_TS=$v ;;
            push_sha) JS_PUSH_SHA=$v ;;
            repo_n) JS_REPO_N=$v ;;
            repo_bad) JS_REPO_BAD=$v ;;
            num_n) JS_NUM_N=$v ;;
            num_bad) JS_NUM_BAD=$v ;;
            head_n) JS_HEAD_N=$v ;;
            head_bad) JS_HEAD_BAD=$v ;;
        esac
    done <<<"$out"
    [ "$JS_BAD" = 0 ]
}

# ts_epoch <timestamp>: nanoseconds since the epoch of an ISO 8601 time, else nothing (the
# logs cannot be ordered). File times are never used.
ts_epoch() {
    [[ "$1" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]+)?(Z|[+-][0-9]{2}:?[0-9]{2})?$ ]] || return 1
    date -u -d "$1" +%s%N 2>/dev/null
}

# owner_repo <remote url>: "owner/repo" of origin (https, ssh and path forms alike).
owner_repo() {
    local u=${1%/} o r
    u=${u%.git}
    r=${u##*[/:]}
    u=${u%[/:]*}
    o=${u##*[/:]}
    [ -n "$r" ] && [ -n "$o" ] && printf '%s/%s' "$o" "$r"
}

# free_folder <step>: the next free <run>/<step>-<k>/ folder (the bare name when none exists).
free_folder() {
    local n k
    n=$(newest_folder "$1")
    if [ -z "$n" ]; then
        printf '%s' "$RUN_REL/$1"
    elif [ "$n" = "$RUN_REL/$1" ]; then
        printf '%s' "$RUN_REL/$1-2"
    else
        k=${n##*-}
        printf '%s' "$RUN_REL/$1-$((k + 1))"
    fi
}

# w7_ctx: the facts every lookup needs, from commit.md and the roles file and origin; returns
# 1 when commit.md holds no branch or commit.
w7_ctx() {
    local url
    [ -z "$W7_BRANCH" ] || return 0
    [ -f "$RUN_REL/commit.md" ] || return 1
    W7_BRANCH=$(commit_get branch)
    W7_COMMIT=$(commit_get commit)
    if [ -z "$W7_BRANCH" ] || ! [[ "$W7_COMMIT" =~ ^[0-9a-f]{40}$ ]]; then
        W7_BRANCH=""
        return 1
    fi
    read_role development W7_BASE
    url=$(git remote get-url origin </dev/null 2>/dev/null) || url=""
    W7_REPO=$(owner_repo "$url") || W7_REPO=""
    return 0
}

# pr_list_rows: the one read-only pull request lookup, one tab separated row per pull request.
# A caller reads it inside $( ), so a failed read arrives as the refusal text and an exit
# status of 1.
pr_list_rows() {
    local repo=$W7_REPO branch=$W7_BRANCH base=$W7_BASE out
    out=$(gh pr list --repo "$repo" --head "$branch" --base "$base" --state all --limit 30 --json number,state,url,headRefName,baseRefName,isCrossRepository --jq '.[] | [.number, .state, .url, .headRefName, .baseRefName, .isCrossRepository] | @tsv' </dev/null 2>/dev/null) || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
    # a row that is not six tab separated fields with a numeric number is a read that did not parse
    printf '%s\n' "$out" | awk -F'\t' 'NF && (NF != 6 || $1 !~ /^[0-9]+$/) { bad = 1 } END { exit bad }' || refuse pr-lookup E-SKC-PR-LOOKUP read_failed
    printf '%s\n' "$out"
}

# lk_load: make the lookup once; LK_OK is 1 when it was read.
lk_load() {
    [ "$LK_DONE" = 0 ] || return 0
    LK_DONE=1
    if LK_ROWS=$(pr_list_rows); then
        LK_OK=1
        LK_ROWS=$(printf '%s\n' "$LK_ROWS" | sed '/^$/d')
    else
        LK_OK=0
        LK_ERR=$LK_ROWS
        LK_ROWS=""
    fi
}

# lk_match <number>: success when the lookup found exactly one row, number <number>, with this
# run's head branch, base, repository (the owner/repo of its URL) and no fork.
lk_match() {
    lk_load
    [ "$LK_OK" = 1 ] || return 1
    awk -F'\t' -v n="$1" -v h="$W7_BRANCH" -v b="$W7_BASE" -v r="$W7_REPO" '
        function repo_of(u,    a) {
            sub(/^[A-Za-z]+:\/\/[^\/]+\//, "", u)
            split(u, a, "/")
            return tolower(a[1] "/" a[2])
        }
        { rows++; if ($1 == n && $4 == h && $5 == b && repo_of($3) == tolower(r) && $6 == "false") ok = 1 }
        END { exit (rows == 1 && ok) ? 0 : 1 }
    ' <<<"$LK_ROWS"
}

# lk_url <number>: the URL the lookup gives for the pull request, else "#<number>".
lk_url() {
    local u=""
    if w7_ctx; then
        lk_load
        [ "$LK_OK" != 1 ] || u=$(awk -F'\t' -v n="$1" '$1 == n {print $3; exit}' <<<"$LK_ROWS")
    fi
    printf '%s' "${u:-#$1}"
}

# w7_refuse <code> <status> <reason> [detail]: the refusal result of wave 7.
w7_refuse() {
    W7_KIND=refused
    W7_CODE=$1
    W7_STATUS=$2
    W7_REASON=${3:-none}
    W7_DETAIL=${4:-}
}

# w7_scan: the logs of the newest <run>/pr-submit*/ folder.
w7_scan() {
    local f
    W7_LOGS=()
    W7_FDIR=$(newest_folder pr-submit)
    [ -n "$W7_FDIR" ] || return 0
    for f in "$W7_FDIR"/monitor-run-*.jsonl; do
        [ -f "$f" ] && W7_LOGS+=("$f")
    done
    return 0
}

# w7_ident: the identification rule. F_ holds the recorded failure of log W7_LOG (number
# W7_N). A candidate log counts only when it names the same repository and pull request and
# head branch (and the lookup finds that one pull request), records the same revision as the
# remote branch tip, and was written after the failure by event timestamps and run id.
w7_ident() {
    local c n=$W7_N fails te le rev line="" npass=0 detail="" i
    local -a cands=() passed=()
    if ! w7_ctx; then
        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" no_commit_record
        return
    fi
    for c in "$RUN_REL"/pr-submit*/monitor-run-"$n".jsonl .dev/pr-monitor/pr-"$n"-*/monitor-run-"$n".jsonl; do
        if [ -f "$c" ] && [ "$c" != "$W7_LOG" ]; then cands+=("$c"); fi
    done
    if [ "$W7_TIP_READ" = 0 ]; then
        W7_TIP_READ=1
        W7_TIP=$(remote_tip "$W7_BRANCH") || W7_TIP=""
    fi
    for c in ${cands[@]+"${cands[@]}"}; do
        if ! jl_load "$c" "$W7_REPO" "$n" "$W7_BRANCH"; then
            w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "unreadable_log $c"
            return
        fi
        fails=""
        { [ "$JS_REPO_N" -gt 0 ] && [ "$JS_REPO_BAD" = 0 ]; } || fails+="${fails:+,}same_repository"
        { [ "$JS_NUM_N" -gt 0 ] && [ "$JS_NUM_BAD" = 0 ]; } || fails+="${fails:+,}same_pull_request"
        { [ "$JS_HEAD_N" -gt 0 ] && [ "$JS_HEAD_BAD" = 0 ] && lk_match "$n"; } || fails+="${fails:+,}same_head_branch"
        rev=${JS_PUSH_SHA:-${F_PUSH:-$W7_COMMIT}}
        if ! { [ -n "$W7_TIP" ] && [ "$W7_TIP" = "$rev" ] && git merge-base --is-ancestor "$W7_COMMIT" "$W7_TIP" </dev/null 2>/dev/null; }; then
            fails+="${fails:+,}same_revision"
        fi
        te=$(ts_epoch "$F_TS") || te=""
        le=$(ts_epoch "$JS_FIRST_TS") || le=""
        if ! { [ -n "$JS_RUN_ID" ] && [ -n "$F_RUN" ] && [ "$JS_RUN_ID" != "$F_RUN" ] && [ -n "$te" ] && [ -n "$le" ] && [ "$le" -gt "$te" ]; }; then
            fails+="${fails:+,}written_after"
        fi
        if [ -z "$fails" ]; then
            passed+=("$c")
        else
            detail+=" $c:$fails"
        fi
    done
    npass=${#passed[@]}
    if [ "$npass" = 0 ]; then
        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "unmatched${detail:- none_found}"
    elif [ "$npass" -gt 1 ]; then
        w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "ambiguous_person_runs ${passed[*]}"
    else
        jl_load "${passed[0]}" "$W7_REPO" "$n" "$W7_BRANCH" || true
        case "$JS_TERM" in
            terminal_clean)
                W7_KIND=person_done
                W7_PERSON=${passed[0]}
                ;;
            "") w7_refuse E-SKC-STEP-FAILED "$F_TERM" "${F_REASON:-none}" "person_run_unfinished ${passed[0]}" ;;
            *) w7_refuse E-SKC-STEP-FAILED "$JS_TERM" "${JS_TERM_REASON:-none}" "person_run ${passed[0]}" ;;
        esac
    fi
}

# w7_with_log: the newest folder holds exactly one log (W7_LOGS[0]). Sets W7_KIND to ok_clean,
# unfinished (no terminal event), person_done or refused.
w7_with_log() {
    local n
    W7_LOG=${W7_LOGS[0]}
    n=${W7_LOG##*/monitor-run-}
    n=${n%.jsonl}
    W7_N=$n
    if ! [[ "$n" =~ ^[0-9]+$ ]] || ! jl_load "$W7_LOG" "" "" ""; then
        w7_refuse E-SKC-STEP-FAILED unreadable_log none "$W7_LOG"
        return
    fi
    F_TERM=$JS_TERM
    F_REASON=$JS_TERM_REASON
    F_TS=$JS_TERM_TS
    F_RUN=$JS_RUN_ID
    F_PUSH=$JS_PUSH_SHA
    case "$F_TERM" in
        terminal_clean | "")
            # A recorded failure of this pull request in an older folder of this run means
            # that this log is a later run of the person (the creator never starts a second
            # review): it must pass the identification rule, and its own clean end is not enough.
            prior_failure "$W7_LOG" "$n"
            case $? in
                0)
                    W7_LOG=$W7_PRIOR
                    F_TERM=$JS_TERM
                    F_REASON=$JS_TERM_REASON
                    F_TS=$JS_TERM_TS
                    F_RUN=$JS_RUN_ID
                    F_PUSH=$JS_PUSH_SHA
                    w7_ident
                    return
                    ;;
                2)
                    w7_refuse E-SKC-STEP-FAILED unreadable_log none "$W7_PRIOR"
                    return
                    ;;
            esac
            ;;
    esac
    case "$F_TERM" in
        terminal_clean) W7_KIND=ok_clean ;;
        "") W7_KIND=unfinished ;;
        *) w7_ident ;;
    esac
}

# prior_failure <log> <number>: succeeds (W7_PRIOR is that log and the JS_ variables hold it)
# when the newest older folder of this run that holds a log of the same pull request holds one
# whose last terminal event is not terminal_clean; returns 2 when that log cannot be read.
prior_failure() {
    local d=${1%/*} base k f
    W7_PRIOR=""
    base=${d##*/}
    case "$base" in
        pr-submit-[0-9]*) k=${base#pr-submit-} ;;
        *) return 1 ;;
    esac
    [[ "$k" =~ ^[0-9]+$ ]] || return 1
    while [ "$k" -gt 1 ]; do
        k=$((k - 1))
        if [ "$k" = 1 ]; then d="$RUN_REL/pr-submit"; else d="$RUN_REL/pr-submit-$k"; fi
        f="$d/monitor-run-$2.jsonl"
        [ -f "$f" ] || continue
        W7_PRIOR=$f
        jl_load "$f" "" "" "" || return 2
        case "$JS_TERM" in terminal_clean | "") return 1 ;; esac
        return 0
    done
    return 1
}

# own_log <number>: the log of the pull request in the run's own newest folder that has one.
own_log() {
    local k=1 d best=""
    while [ "$k" -le 200 ]; do
        if [ "$k" = 1 ]; then d="$RUN_REL/pr-submit"; else d="$RUN_REL/pr-submit-$k"; fi
        [ -f "$d/monitor-run-$1.jsonl" ] && best="$d/monitor-run-$1.jsonl"
        k=$((k + 1))
    done
    printf '%s' "$best"
}

# wave 7: the one log of the newest folder and its last terminal event.
wc_wave7() {
    w7_scan
    if [ "${#W7_LOGS[@]}" -gt 1 ]; then
        WC_CODE=E-SKC-PR-LOOKUP
        wc_fail ambiguous_log "" "${W7_LOGS[*]}"
        return
    fi
    if [ "${#W7_LOGS[@]}" = 0 ]; then
        wc_fail no_run_log "" "folder=${W7_FDIR:-none}"
        return
    fi
    w7_with_log
    case "$W7_KIND" in
        ok_clean) WC_KIND=ok ;;
        person_done) wc_warn W-SKC-PR-ATTACHED "person-run=$W7_PERSON" ;;
        unfinished) wc_fail no_terminal_event "" "log=$W7_LOG" ;;
        *)
            WC_CODE=$W7_CODE
            wc_fail "$W7_STATUS" "$W7_REASON" "$W7_DETAIL"
            ;;
    esac
}

v_pr_lookup() {
    local nrows num state url head bse cross log f own detail
    only_run_arg "$@"
    init_top
    parse_run_arg "$ONLY_RUN"
    OUT_PREFIX="pr"
    [ -f "$RUN_REL/commit.md" ] || usage_err "$RUN_REL/commit.md is missing: wave 6 is not finished"
    w7_ctx || usage_err "commit.md holds no branch or commit"
    w7_scan
    if [ "${#W7_LOGS[@]}" -gt 1 ]; then
        refuse E-SKC-PR-LOOKUP ambiguous_log "${W7_LOGS[*]}"
    fi
    if [ "${#W7_LOGS[@]}" = 1 ]; then
        w7_with_log
        case "$W7_KIND" in
            ok_clean)
                lk_load
                printf 'pr: done %s %s\n' "$W7_N" "$(lk_url "$W7_N")"
                ;;
            person_done)
                lk_load
                printf 'pr: done %s %s person-run=%s\n' "$W7_N" "$(lk_url "$W7_N")" "$W7_PERSON"
                ;;
            unfinished) printf 'pr: resume %s\n' "$W7_LOG" ;;
            *)
                detail=$W7_DETAIL
                refuse "$W7_CODE" "$W7_STATUS" "reason=$W7_REASON${detail:+ $detail}"
                ;;
        esac
        return 0
    fi
    # No log in the newest folder: the one read-only lookup decides.
    lk_load
    if [ "$LK_OK" != 1 ]; then
        printf '%s\n' "$LK_ERR"
        exit 1
    fi
    nrows=$(printf '%s\n' "$LK_ROWS" | grep -c . || true)
    f=$(free_folder pr-submit)
    if [ "$nrows" = 0 ]; then
        printf 'pr: create %s\n' "$f"
        return 0
    fi
    if [ "$nrows" -gt 1 ]; then
        refuse E-SKC-PR-LOOKUP ambiguous "numbers=$(cut -f1 <<<"$LK_ROWS" | paste -sd, -)"
    fi
    IFS=$'\t' read -r num state url head bse cross <<<"$LK_ROWS"
    if [ "$head" != "$W7_BRANCH" ] || [ "$bse" != "$W7_BASE" ] || [ "$cross" != false ] ||
        [ "$(owner_repo_of_url "$url")" != "$(printf '%s' "$W7_REPO" | tr '[:upper:]' '[:lower:]')" ]; then
        refuse E-SKC-PR-LOOKUP mismatch "pr=$num head=$head base=$bse cross_repository=$cross $url"
    fi
    if [ "$state" != OPEN ]; then
        refuse E-SKC-PR-LOOKUP closed "$state pr=$num $url"
    fi
    own=$(own_log "$num")
    log=""
    for log in "$RUN_REL"/pr-submit*/monitor-run-"$num".jsonl .dev/pr-monitor/pr-"$num"-*/monitor-run-"$num".jsonl; do
        [ -f "$log" ] && break
        log=""
    done
    if [ -z "$log" ]; then
        printf 'pr: attach %s %s\n' "$num" "$f"
        return 0
    fi
    # A log of this pull request exists: the identification rule decides, never a new review.
    if [ -z "$own" ]; then
        # the log is only in pr-submit's default folders: it is the recorded failure of the rule
        W7_LOG=$log
        W7_N=$num
        if ! jl_load "$log" "" "" ""; then
            w7_refuse E-SKC-STEP-FAILED unreadable_log none "$log"
        elif [ -z "$JS_TERM" ]; then
            w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$log"
        else
            F_TERM=$JS_TERM F_REASON=$JS_TERM_REASON F_TS=$JS_TERM_TS F_RUN=$JS_RUN_ID F_PUSH=$JS_PUSH_SHA
            w7_ident
        fi
    else
        W7_LOGS=("$own")
        w7_with_log
        # the newest folder is empty, so a log with no terminal event here is never resumed
        [ "$W7_KIND" != unfinished ] || w7_refuse E-SKC-STEP-FAILED person_run_unfinished none "$own"
    fi
    case "$W7_KIND" in
        ok_clean) printf 'pr: done %s %s\n' "$num" "$url" ;;
        person_done) printf 'pr: done %s %s person-run=%s\n' "$num" "$url" "$W7_PERSON" ;;
        *)
            detail=$W7_DETAIL
            refuse "$W7_CODE" "$W7_STATUS" "reason=$W7_REASON${detail:+ $detail}"
            ;;
    esac
}

# owner_repo_of_url <pull request url>: the lower case owner/repo of the URL.
owner_repo_of_url() {
    local u=${1#*://}
    u=${u#*/}
    printf '%s' "$u" | awk -F/ '{print tolower($1 "/" $2)}'
}

# ---------------------------------------------------------------------------------------
# next --run <run>: the first wave 1 to 7 whose wave-check result is neither ok nor warn,
# and the folder it uses (a callee folder is the next free one; "-" when no call is made)
# ---------------------------------------------------------------------------------------

next_folder() {
    case "$1" in
        2) free_folder brainstorm ;;
        3)
            if [ "$WC_CODE" = E-SKC-NOT-A-PAIR ]; then printf '%s' -; else free_folder design; fi
            ;;
        4)
            case "$WC_STATUS" in
                package_unresolved | package_both_locations | package_missing | package_mismatch | no_plan | no_package_contract)
                    # an unresolved saved package is never planned again
                    printf '%s' -
                    ;;
                *) free_folder workflow ;;
            esac
            ;;
        7)
            case "$WC_STATUS" in
                no_run_log) free_folder pr-submit ;;
                no_terminal_event) printf '%s' "$W7_FDIR" ;;
                *) printf '%s' - ;;
            esac
            ;;
        *) printf '%s' - ;;
    esac
}

v_next() {
    local w
    only_run_arg "$@"
    init_top
    parse_run_arg "$ONLY_RUN"
    for w in 1 2 3 4 5 6 7; do
        wc_run "$w"
        case "$WC_KIND" in
            ok | warn) continue ;;
        esac
        printf 'next: %s %s\n' "$w" "$(next_folder "$w")"
        return 0
    done
    printf 'next: 8 -\n'
}


# ---------------------------------------------------------------------------------------
# Dispatch
# ---------------------------------------------------------------------------------------

VERB=${1:-}
[ $# -ge 1 ] || {
    VERB=usage
    usage_err "a verb is required (see the header of this script)"
}
shift
need_tools
case "$VERB" in
    preflight) v_preflight "$@" ;;
    open-run) v_open_run "$@" ;;
    baseline) v_baseline "$@" ;;
    stage-guard) v_stage_guard "$@" ;;
    name-check) v_name_check "$@" ;;
    wave-check) v_wave_check "$@" ;;
    snapshot) v_snapshot "$@" ;;
    build-check) v_build_check "$@" ;;
    stage-plan) v_stage_plan "$@" ;;
    record-commit) v_record_commit "$@" ;;
    gate) v_gate "$@" ;;
    push-check) v_push_check "$@" ;;
    record-push) v_record_push "$@" ;;
    pr-lookup) v_pr_lookup "$@" ;;
    next) v_next "$@" ;;
    *) usage_err "unknown verb" ;;
esac
