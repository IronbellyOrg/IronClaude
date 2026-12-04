#!/bin/bash -p
# SPIKE PROTOTYPE (issue 1147, Task 14). NOT part of the shipped hook.
# Question: can the pre-push hook, under its own rules (bash -p, cleared environment, git never
# called, no file written), decide a governed push by reading the working-tree plan contracts?
#
# Hook rules respected here (src/superclaude/hooks/scripts/launch-level-pre-push.sh):
#   - header line 1 `#!/bin/bash -p`; `set -f` is on at line 15 (so globbing is switched on and
#     off locally below); git is never called; only /usr/bin tools (sha256sum) are used, as the
#     shipped hook uses /usr/bin/stat and /usr/bin/timeout.
#   - the hook has no git, so it cannot compute the packages the push touches; this prototype
#     scans EVERY live package under .dev/tasks/to-do and .dev/tasks/done of the working tree.
#
# usage: prepush-plan-check.sh <pushed-local-sha> <remote-ref> <store-dir>   (cwd = work tree top)
# exit 0 allow, 1 refuse (messages on stderr). The refusal list is printed one package per line.

LC_ALL=C
export LC_ALL

PLAN_REFUSALS=()
PLAN_FAIL_CLASS_ONLY=1

plan_scalar() {   # value of "key: value" without quotes or a trailing comment
    local v=${1#*:}
    v=${v#"${v%%[![:space:]]*}"}
    if [[ $v == \"* ]]; then
        v=${v#\"}
        v=${v%%\"*}
    elif [[ $v == \'* ]]; then
        v=${v#\'}
        v=${v%%\'*}
    else
        [[ $v == \#* ]] && v=
        v=${v%%[[:space:]]#*}
        v=${v%"${v##*[![:space:]]}"}
    fi
    printf '%s' "$v"
}

plan_scan() {
    local c d id line verdict has_verdict has_digest digest in_block items sha n_verdict n_digest
    set +f
    shopt -s nullglob
    for c in .dev/tasks/to-do/*/return-contract.yaml .dev/tasks/done/*/return-contract.yaml; do
        d=${c%/return-contract.yaml}
        id=${d##*/}
        if [[ -L $c ]]; then
            PLAN_REFUSALS+=("E-PLAN-CONTRACT $id return-contract.yaml symlink")
            PLAN_FAIL_CLASS_ONLY=0
            continue
        fi
        verdict= has_verdict=0 has_digest=0 digest= in_block=0 items=0 n_verdict=0 n_digest=0
        while IFS= read -r line || [[ -n $line ]]; do
            if (( in_block )); then
                if [[ $line =~ ^[[:space:]]+-[[:space:]]*(.+)$ ]]; then
                    [[ -n $(plan_scalar "x:${BASH_REMATCH[1]}") ]] && items=$((items + 1))
                    continue
                fi
                [[ $line == [[:space:]]* || -z $line ]] && continue
                in_block=0
            fi
            case $line in
            review_verdict:*|review_verdict)
                n_verdict=$((n_verdict + 1)); has_verdict=1; verdict=$(plan_scalar "$line") ;;
            reviewed_plan_sha256:*)
                n_digest=$((n_digest + 1)); has_digest=1; digest=$(plan_scalar "$line") ;;
            open_blockers:*)
                local val
                val=$(plan_scalar "$line")
                if [[ $val == \[* ]]; then
                    val=${val#\[}; val=${val%\]}; val=${val//[[:space:]\"\']/}
                    [[ -n $val ]] && items=$((items + 1))
                elif [[ -z $val ]]; then
                    in_block=1
                elif [[ $val != null && $val != "~" ]]; then
                    PLAN_REFUSALS+=("E-PLAN-CONTRACT $id open_blockers scalar"); PLAN_FAIL_CLASS_ONLY=0
                fi ;;
            esac
        done <"$c"
        if (( n_verdict > 1 || n_digest > 1 )); then
            PLAN_REFUSALS+=("E-PLAN-CONTRACT $id duplicated-key"); PLAN_FAIL_CLASS_ONLY=0; continue
        fi
        if (( has_verdict )) && [[ ${verdict^^} != PASS ]]; then
            PLAN_REFUSALS+=("E-PLAN-REVIEW-FAIL $id review_verdict")
        fi
        (( items > 0 )) && PLAN_REFUSALS+=("E-PLAN-REVIEW-FAIL $id open_blockers")
        if (( has_digest )); then
            if [[ ! $digest =~ ^[0-9a-f]{64}$ ]]; then
                PLAN_REFUSALS+=("E-PLAN-CONTRACT $id reviewed_plan_sha256 not-hex"); PLAN_FAIL_CLASS_ONLY=0
            else
                sha=$(/usr/bin/sha256sum -- "$d/$id.md" 2>/dev/null) || sha=
                if [[ ${sha%% *} != "$digest" ]]; then
                    PLAN_REFUSALS+=("E-PLAN-CONTRACT $id reviewed_plan_sha256 differs"); PLAN_FAIL_CLASS_ONLY=0
                fi
            fi
        elif (( has_verdict )); then
            PLAN_REFUSALS+=("E-PLAN-CONTRACT $id reviewed_plan_sha256 absent"); PLAN_FAIL_CLASS_ONLY=0
        fi
    done
    shopt -u nullglob
    set -f
}

# The record check: the pushed commit (the pre-push record's local sha) is the head the record binds
# to, so git is not needed; the issue number is read from the destination ref name.
plan_record() {
    local sha=$1 ref=$2 store=$3 issue content r
    [[ $ref =~ issue-([0-9]+) ]] || return 1
    issue=${BASH_REMATCH[1]}
    local f=$store/publish-ok/issue-$issue.json
    [[ -f $f && ! -L $f ]] || return 1
    IFS= read -r -d '' content <"$f"
    [[ $content =~ \"head\":\ \"([0-9a-f]{40})\" && ${BASH_REMATCH[1]} == "$sha" ]] || return 1
    [[ $content =~ \"state\":\ \"recorded\" ]] || return 1
    [[ $content =~ \"issue\":\ $issue, ]] || return 1
    (( PLAN_FAIL_CLASS_ONLY )) || return 1
    for r in "${PLAN_REFUSALS[@]}"; do
        set -- $r
        [[ $content == *\"$2\"* ]] || return 1
    done
    return 0
}

plan_scan
if (( ${#PLAN_REFUSALS[@]} == 0 )); then
    exit 0
fi
if plan_record "$1" "$2" "$3"; then
    exit 0
fi
printf 'launch-level pre-push: L2-PLAN: %s\n' "${PLAN_REFUSALS[@]}" >&2
exit 1
