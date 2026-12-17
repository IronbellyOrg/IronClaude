#!/bin/bash -p
# launch-level-pre-push-version: 4
# Launch-level L2 git pre-push hook, IronbellyOrg/IronClaude issue #441.
# Installed by the claim as <git-common-dir>/hooks/pre-push next to its data
# file pre-push.launch-level (line 1: pinned HOME, line 2: pinned uv directory).
# The actor is decided first by the launch-job identity selector; an ordinary
# push exits 0 at once and silently, without reading stdin. A governed push to
# refs/heads/main, refs/heads/master, refs/heads/integration or refs/heads/staging is refused; an
# unknown actor is refused only for those four refs. A governed session whose level record
# is full-submit (issue 1143) may push only to refs/heads/<the branch on the record's second
# line>; with no usable branch on the record it pushes nothing. Exit 0 allows, 1 refuses, 2
# refuses a malformed stream. Arguments are ignored; no file is written and git is never called.
# -p: bash ignores BASH_ENV, ENV, SHELLOPTS and imported functions. Linux only.

LC_ALL=C
export LC_ALL
set -f

L2_PROTECTED=(refs/heads/main refs/heads/master refs/heads/integration refs/heads/staging) # identity-floor
L2_HOOKS=${0%/*}
L2_DATA=$L2_HOOKS/pre-push.launch-level
L2_HOME=
L2_UVDIR=
L2_ACTOR=unknown
L2_WHY=
L2_RECORD=
L2_REASON=
L2_SID=   # the governed session id from the selector
L2_FS=0   # 1 when that session's level record is full-submit
L2_BR=    # the branch on a full-submit record; empty when missing or not usable
L2_OFF=   # the first pushed ref a full-submit session may not push to
L2_RE_BR='^[A-Za-z0-9_][A-Za-z0-9._/-]{0,254}$'

# FR-020: two absolute paths, each newline-terminated, in an owned regular file
# that is neither group- nor other-writable. Sets L2_HOME and L2_UVDIR.
l2_data() {
    local meta content line1 line2
    [[ -f $L2_DATA && ! -L $L2_DATA && -O $L2_DATA ]] || return 1
    # shortcut: bash has no builtin for mode bits, so /usr/bin/stat reads them
    # (owner-approved FR-001 exception). Missing, failing or hung stat: untrusted.
    meta=$(/usr/bin/timeout 5 /usr/bin/stat -c '%a %s' -- "$L2_DATA" </dev/null 2>/dev/null) || return 1
    [[ $meta =~ ^([0-7]{3,4})\ ([0-9]{1,5})$ ]] || return 1
    (( (8#${BASH_REMATCH[1]} & 8#022) == 0 && BASH_REMATCH[2] <= 8194 )) || return 1
    # read -d '' returns 0 only when it meets a NUL byte, which is invalid here.
    content=
    IFS= read -r -d '' content <"$L2_DATA" && return 1
    line1=${content%%$'\n'*}
    line2=${content#*$'\n'}
    line2=${line2%%$'\n'*}
    [[ $content == "$line1"$'\n'"$line2"$'\n' ]] || return 1
    [[ $line1 == /* && $line2 == /* ]] || return 1
    L2_HOME=$line1
    L2_UVDIR=$line2
    return 0
}

# FR-021/FR-022: run the selector once with a cleared environment and map its
# single output line to governed, ordinary or unknown (with a why).
l2_actor() {
    local script out rc
    L2_ACTOR=unknown
    if ! l2_data; then
        L2_WHY='no valid data file'
        return
    fi
    script=$L2_HOME/.claude/hooks/launch-job-identity.sh
    if [[ ! -f $script || ! -x $script ]]; then
        L2_WHY='identity script missing'
        return
    fi
    # The trailing '.' keeps the selector's own newlines countable.
    out=$( ( cd / && exec /usr/bin/env -i HOME="$L2_HOME" PATH="$L2_UVDIR:/usr/bin:/bin" UV_NO_CONFIG=1 /usr/bin/timeout 10 "$script" identify "$$" ) </dev/null 2>/dev/null
        rc=$?
        printf '.'
        exit "$rc" )
    rc=$?
    if (( rc == 124 )); then
        L2_WHY='identity check timed out'
        return
    fi
    if (( rc != 0 )); then
        L2_WHY='identity check failed'
        return
    fi
    L2_WHY='identity unknown'
    [[ $out == *$'\n.' ]] || return
    out=${out%$'\n.'}
    [[ $out != *$'\n'* ]] || return
    local s1='^\{"status": "ordinary"\}$'
    local s2='^\{"status": "ordinary", "reason": "released"\}$'
    local s3='^\{"status": "governed", "session_id": "([A-Za-z0-9][A-Za-z0-9_-]{0,127})"\}$'
    local s4='^\{"status": "unknown"\}$'
    # A path with a quote, backslash or control byte cannot be shown safely, so
    # it falls to the plain unknown why.
    local s5='^\{"status": "unknown", "reason": "(stale|orphaned|foreign|unreadable)", "record": "(/[^"'"'"'\\[:cntrl:]]*)"\}$'
    if [[ $out =~ $s1 || $out =~ $s2 ]]; then
        L2_ACTOR=ordinary
    elif [[ $out =~ $s3 ]]; then
        L2_ACTOR=governed
        L2_SID=${BASH_REMATCH[1]}
    elif [[ $out =~ $s4 ]]; then
        L2_WHY='identity unknown'
    elif [[ $out =~ $s5 ]]; then
        L2_REASON=${BASH_REMATCH[1]}
        L2_RECORD=${BASH_REMATCH[2]}
        L2_WHY="job record $L2_REASON at $L2_RECORD"
    fi
    # Every other line stays unknown with why 'identity unknown'.
}

# Issue 1143: the level record of the governed session, read after the selector has
# accepted it. Sets L2_FS=1 when its first line is full-submit, and L2_BR to the branch on
# its second line when that line is a usable branch name (the same characters, no "..",
# no "//" as the L1 guard). The selector has just named this session governed, so a record
# that is gone, not a plain file of ours or not readable now fails closed: L2_FS=1 with no
# branch, and every push is refused.
l2_level() {
    local file rec first rest br
    L2_FS=0
    L2_BR=
    [[ -n $L2_SID ]] || return 0
    file=$L2_HOME/.claude/state/launch-level/sessions/$L2_SID
    if [[ ! -f $file || -L $file || ! -O $file || ! -r $file ]]; then
        L2_FS=1
        return 0
    fi
    rec=
    IFS= read -r -N 300 rec <"$file" 2>/dev/null
    # A valid record is never empty: an empty read means the file went away or could not be
    # opened between the checks above and this read, which fails closed too.
    if [[ -z $rec ]]; then
        L2_FS=1
        return 0
    fi
    first=${rec%%$'\n'*}
    [[ $first == full-submit ]] || return 0
    L2_FS=1
    case $rec in
    *$'\n'*) rest=${rec#*$'\n'} ;;
    *) rest= ;;
    esac
    br=${rest%$'\n'}
    if [[ -n $br && $br != *$'\n'* && $br != *..* && $br != *//* && $br =~ $L2_RE_BR ]]; then
        L2_BR=$br
    fi
    return 0
}

# FR-004: split one record from the right; field 1 keeps its spaces.
l2_split() {
    local rest=$1
    [[ $rest == *' '*' '*' '* ]] || return 1
    F4=${rest##* }
    rest=${rest% *}
    F3=${rest##* }
    rest=${rest% *}
    F2=${rest##* }
    F1=${rest% *}
    return 0
}

# FR-006: set L2_CHECK to the name of the first failed check, or leave it empty.
# $1 is the record, $2 is 1 when the record contained a NUL byte.
l2_check() {
    local oid='^([0-9a-f]{40}|[0-9a-f]{64})$'
    local ref='^refs/[^/]+/.'
    L2_CHECK=
    if [[ -z $1 && $2 != 1 ]]; then
        L2_CHECK='blank line'
    elif [[ $2 == 1 || $1 == *[$'\t\r']* ]]; then
        L2_CHECK='tab, CR or NUL'
    elif ! l2_split "$1"; then
        L2_CHECK='fewer than three spaces'
    elif [[ -z $F1 || -z $F2 || -z $F3 || -z $F4 ]]; then
        L2_CHECK='empty field'
    elif [[ ! $F2 =~ $oid || ! $F4 =~ $oid ]]; then
        L2_CHECK='object id is not 40 or 64 lowercase hex'
    elif (( ${#F2} != ${#F4} )); then
        L2_CHECK='object ids differ in length'
    elif [[ ! $F3 =~ $ref || $F3 =~ [[:space:][:cntrl:]] ]]; then
        L2_CHECK='destination is not a refs/ name'
    fi
}

L2_N=0
L2_BAD_N=
L2_BAD_CHECK=
L2_HIT=

# One record: count it, keep the first malformed one, else the first protected.
l2_record() {
    local p
    L2_N=$((L2_N + 1))
    [[ -z $L2_BAD_N ]] || return
    l2_check "$1" "$2"
    if [[ -n $L2_CHECK ]]; then
        L2_BAD_N=$L2_N
        L2_BAD_CHECK=$L2_CHECK
        return
    fi
    for p in "${L2_PROTECTED[@]}"; do
        if [[ -z $L2_HIT && $F3 == "$p" ]]; then
            L2_HIT=$p
            return
        fi
    done
    # A full-submit session pushes only refs/heads/<its recorded branch>.
    if [[ $L2_FS == 1 && -z $L2_OFF ]]; then
        if [[ -z $L2_BR || $F3 != "refs/heads/$L2_BR" ]]; then
            L2_OFF=$F3
        fi
    fi
}

# NFR-010: read stdin to EOF in 4096-byte chunks; read -d '' stops at a NUL, so
# a short chunk with status 0 marks a NUL in the current record. Only the
# unfinished record is kept between chunks.
l2_read() {
    local chunk rc pending= nul=0
    while :; do
        chunk=
        IFS= read -r -d '' -n 4096 chunk
        rc=$?
        pending+=$chunk
        while [[ $pending == *$'\n'* ]]; do
            l2_record "${pending%%$'\n'*}" "$nul"
            pending=${pending#*$'\n'}
            nul=0
        done
        (( rc == 0 && ${#chunk} < 4096 )) && nul=1
        if (( rc != 0 )); then
            [[ -z $pending && $nul == 0 ]] || l2_record "$pending" "$nul"
            return
        fi
    done
}

l2_actor
[[ $L2_ACTOR != ordinary ]] || exit 0
[[ $L2_ACTOR != governed ]] || l2_level
l2_read

L2_P='launch-level pre-push:'
if [[ -n $L2_BAD_N ]]; then
    printf '%s\n' "$L2_P L2-MALFORMED: git sent pre-push record $L2_BAD_N that this hook cannot read ($L2_BAD_CHECK); the whole push was refused." >&2
    exit 2
fi
[[ -n $L2_HIT || -n $L2_OFF ]] || exit 0
if [[ $L2_ACTOR == governed ]]; then
    if [[ -n $L2_HIT ]]; then
        printf '%s\n' "$L2_P L2-PROTECTED: a governed launch session may not push to $L2_HIT; the whole push was refused. A person releases the session as the claim's launch result describes." >&2
    elif [[ -n $L2_BR ]]; then
        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session may push only to refs/heads/$L2_BR, not to $L2_OFF; the whole push was refused." >&2
    else
        printf '%s\n' "$L2_P L2-OFF-BRANCH: a governed full-submit launch session whose record names no usable branch may not push to $L2_OFF; the whole push was refused." >&2
    fi
    exit 1
fi
L2_ROUTE="$L2_P to push there, a person fixes the cause (check $L2_DATA and ~/.claude/hooks/launch-job-identity.sh) or releases the session by deleting its level record."
if [[ $L2_REASON == stale ]]; then
    L2_ROUTE+=" For this job record: no launch job owns this session any more; a person removes the record with: rm '$L2_RECORD'"
elif [[ -n $L2_REASON ]]; then
    L2_ROUTE+=" The job record is kept as evidence and must not be deleted while that launch job's processes run."
fi
printf '%s\n%s\n' "$L2_P L2-UNKNOWN: could not classify this push ($L2_WHY) and it targets $L2_HIT; the whole push was refused, and pushes to other refs are allowed." "$L2_ROUTE" >&2
exit 1
