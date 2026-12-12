#!/usr/bin/env bash
# PreToolUse(Read|Grep|Glob|Edit) guard of the `iterplan-worker` agent (iteration planning skill, design section 8).
#
# Declared in the frontmatter of the agent file, so Claude Code runs it only while that subagent runs. It keeps a worker
# to the files its pointer file lists, the skill's own `templates/` and `data/`, and one write: an `Edit` of its own stub.
# Modeled on estimate-agent-guard.sh.
#
# Decision contract: allow -> exit 0; block -> one line on stderr naming the rule + exit 2; never exit 1.
# Fail closed (exit 2): jq, realpath, find or timeout missing; HOME unset; input that is not valid JSON or has no string
# tool_name; no pointer file (a missing pointer refuses every call); a pointer that is malformed; a call without an
# `agent_id`. Fail open (exit 0): empty input, or a tool that is not Read, Grep, Glob or Edit.
#
# Pointer files live in one fixed folder outside every checkout, ~/.local/state/superclaude/iteration-plan/pointers/,
# named <run id>-<worker id>.json. The driver (`iterplan worker`) writes one per worker. Fields: run_id, worker_id, wave,
# run_dir (absolute), prompt, inputs (array), stubs (array) (paths relative to run_dir, or absolute), skill_base (absolute).
#
# Binding: the guard tells parallel workers apart by the `agent_id` of the hook input. A worker's first call is a Read of the
# prompt file its pointer names; the guard binds that agent_id to that one pointer by an exclusive create of
# <run id>-<worker id>.binding (the create fails when the file exists, so of two first calls only one binds). A first call
# that is not a Read of a prompt file is refused, two pointers naming one prompt file are refused, and an agent_id that
# tries to bind to a bound pointer is refused.
#
# Allowlist (every path resolved with `realpath -m`, symlinks followed; a raw path with a `..` part is refused):
#   - Edit: only one of the worker's own stub paths, only while the stub exists, lies inside the run folder and its first
#     line is exactly `Status: incomplete`;
#   - Read, Grep, Glob: the prompt, input and stub files of the pointer, and anything under <skill_base>/templates/ and
#     <skill_base>/data/ (never another worker's files, the pointer folder or the rest of the run folder);
#   - never a path whose base name is on the list SECRET_GLOBS (matched without regard to letter case), never a path in a
#     credential folder (SECRET_DIRS), never anything under EXCLUDED_DIRS. Lists copied from estimate-agent-guard.sh;
#     tests/hooks/test_iterplan_guard_lists.py fails when the copies differ.
# A Grep over a folder is scanned in every output mode for secret-named files, credential folders and links that leave the
# allowlist. Grep and Glob with no `path` are refused; a Grep or Glob `pattern` that holds `..` is refused; a Glob pattern that
# is absolute or starts with `~` is refused.
#
# Decision log: once the pointer is known, one line per decision is appended to <run_dir>/guard/<worker id>.log:
#   <UTC time> <tool_name> <allow|deny> <path or pattern as given, or -> <rule or ok> agent=<agent id>
# A log that cannot be written never changes the decision.

set -u
export LC_ALL=C

if ! command -v jq >/dev/null 2>&1; then
    echo "ITERPLAN WORKER GUARD BLOCK (jq-missing): jq is not installed, so this call cannot be checked and is refused; install jq." >&2
    exit 2
fi
for _tool in realpath find timeout; do
    if ! command -v "$_tool" >/dev/null 2>&1; then
        echo "ITERPLAN WORKER GUARD BLOCK (${_tool}-missing): $_tool is not installed, so this call cannot be checked and is refused; install GNU coreutils and findutils." >&2
        exit 2
    fi
done

INPUT="$(cat 2>/dev/null || true)"
[ -n "$INPUT" ] || exit 0
if ! printf '%s' "$INPUT" | jq . >/dev/null 2>&1; then
    echo "ITERPLAN WORKER GUARD BLOCK (bad-input): the hook input is not valid JSON, so this call cannot be checked and is refused." >&2
    exit 2
fi

field() { printf '%s' "$INPUT" | jq -r "($1) | select(type == \"string\")" 2>/dev/null; }
pathfield() {
    printf '%s' "$INPUT" |
        jq -r "($1) | select(type == \"string\") | select(endswith(\"\\n\") | not)" 2>/dev/null
}

TOOL="$(field '.tool_name')"
case "$TOOL" in
    Read | Grep | Glob | Edit) ;;
    "")
        echo "ITERPLAN WORKER GUARD BLOCK (bad-input): the hook input has no string tool_name, so this call cannot be checked and is refused." >&2
        exit 2
        ;;
    *) exit 0 ;;
esac

LOGFILE=""
AGENT="$(field '.agent_id')"
case "$TOOL" in
    Read | Edit) SUBJECT="$(field '.tool_input.file_path')" ;;
    *)
        SUBJECT="$(field '.tool_input.path')"
        [ -n "$SUBJECT" ] || SUBJECT="$(field '.tool_input.pattern')"
        ;;
esac

log_decision() {
    [ -n "$LOGFILE" ] || return 0
    local subject="${SUBJECT:--}"
    subject="$(printf '%s' "${subject:0:400}" | LC_ALL=C tr '\000-\037\177' '?')"
    [ -n "$subject" ] || subject="-"
    {
        printf '%s %s %s %s %s agent=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$TOOL" "$1" \
            "$subject" "$2" "$(printf '%s' "${AGENT:--}" | LC_ALL=C tr '\000-\037\177' '?')" >>"$LOGFILE"
    } 2>/dev/null || true
    return 0
}

allow() {
    log_decision allow ok
    exit 0
}

refuse() {
    log_decision deny "$1"
    echo "ITERPLAN WORKER GUARD BLOCK ($1): $2" >&2
    exit 2
}

if [ -z "${HOME:-}" ]; then
    refuse "home-unset" "HOME is not set, so the pointer folder cannot be found"
fi
CWD="$(field '.cwd')"
[ -n "$CWD" ] || CWD="$PWD"
POINTER_DIR="$HOME/.local/state/superclaude/iteration-plan/pointers"

resolve() {
    local p="$1" out
    case "$p" in /*) ;; *) p="$CWD/$p" ;; esac
    out="$(realpath -m -- "$p" 2>/dev/null; printf x)"
    out="${out%x}"
    out="${out%$'\n'}"
    case "$out" in *$'\n') return 0 ;; esac
    printf '%s\n' "$out"
}

lc() { printf '%s' "$1" | tr '[:upper:]' '[:lower:]'; }

SECRET_GLOBS=('.env*' '*.pem' '*.key' '.npmrc' '.netrc' '_netrc' '.pypirc'
    '.git-credentials' '.htpasswd' 'id_rsa*' 'id_dsa*' 'id_ecdsa*' 'id_ed25519*'
    '*.p12' '*.pfx' '*.keystore' '*.jks' '*.secret' '*.secrets'
    '.dockercfg' 'kubeconfig*' '*.kdbx' '*.tfstate' '*.tfstate.backup' '*.tfvars' '*.tfvars.json'
    '.vault-token' '*.env' '.pgpass' '.my.cnf' '.boto' '.s3cfg' '*.ovpn' '*.gpg'
    '.bash_history' 'service-account*.json' 'client_secret*.json' 'auth.json')

# Folders that are never readable, at any depth below the root (not only the root's own):
# the repository metadata and the Claude Code settings (tokens in remote URLs, local
# settings). `.dev` is excluded at the top of the root only, in `in_allowlist`.
EXCLUDED_DIRS=(.git .claude)

# Folders whose files are credentials under ordinary names (.docker/config.json,
# .kube/config, .config/gh/hosts.yml). A path with one of these as a folder name, below
# the repository root, is refused for Read, Grep and Glob; a Grep over a folder that
# holds one is refused too. A name with a slash matches that folder pair.
SECRET_DIRS=(.docker .kube .aws .ssh .gnupg .azure .gcloud .terraform.d .cloudflared
    .password-store .config/gh .config/gcloud)
for _base in credentials secrets; do
    SECRET_GLOBS+=("$_base")
    for _ext in json yml yaml toml ini cfg conf xml txt csv env properties; do
        SECRET_GLOBS+=("$_base.$_ext")
    done
done

secret_name() {
    local b g
    [ -d "$1" ] && return 1
    b="$(basename -- "$1" | tr '[:upper:]' '[:lower:]')"
    for g in "${SECRET_GLOBS[@]}"; do
        case "$b" in $g) return 0 ;; esac
    done
    return 1
}

# secret_dir <path>: succeeds when a folder of SECRET_DIRS is part of the path (below the run's skill base or run folder).
secret_dir() {
    local p d
    p="/$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')/"
    for d in "${SECRET_DIRS[@]}"; do
        case "$p" in *"/$d/"*) return 0 ;; esac
    done
    return 1
}

# ---------------------------------------------------------------- the path of this call
case "$TOOL" in
    Read | Edit)
        RAW="$(pathfield '.tool_input.file_path')"
        ;;
    *)
        RAW="$(pathfield '.tool_input.path')"
        PATTERN="$(field '.tool_input.pattern')"
        ;;
esac

# Everything that needs no pointer: the shape of the call. These refuse before any pointer is read.
[ -n "${AGENT:-}" ] || refuse "no-agent-id" "the hook input has no agent_id, so this worker cannot be told from another; the call is refused"
if [ "$TOOL" = "Grep" ] || [ "$TOOL" = "Glob" ]; then
    case "${PATTERN:-}" in
        *..*) refuse "pattern-dotdot" "$TOOL pattern contains '..': $PATTERN" ;;
    esac
    if [ "$TOOL" = "Glob" ]; then
        case "${PATTERN:-}" in
            /* | '~'*) refuse "glob-pattern-absolute" "Glob pattern is an absolute path or starts with ~: $PATTERN" ;;
        esac
    fi
fi
[ -n "$RAW" ] || refuse "no-path" "$TOOL has no path; name a file the pointer lists, or a folder under the skill's templates or data"
case "$RAW" in
    '~'*) refuse "tilde-path" "$TOOL path starts with ~; give an absolute path" ;;
esac
case "/$RAW/" in
    *"/../"*) refuse "path-dotdot" "$RAW has a '..' part" ;;
esac
RESOLVED="$(resolve "$RAW")"
[ -n "$RESOLVED" ] || refuse "$TOOL-path" "cannot resolve $RAW"
if secret_name "$RAW" || secret_name "$RESOLVED"; then
    refuse "secret-name" "$RAW has a name that looks like a secret (the list SECRET_GLOBS of the guard)"
fi
if secret_dir "$RAW" || secret_dir "$RESOLVED"; then
    refuse "secret-dir" "$RAW is in a folder that holds credentials (the list SECRET_DIRS of the guard)"
fi

# ---------------------------------------------------------------- the pointer of this worker
[ -d "$POINTER_DIR" ] || refuse "no-pointer" "no pointer folder $POINTER_DIR; the worker has no active run"
R_POINTER_DIR="$(resolve "$POINTER_DIR")"

POINTER=""
BINDING=""
shopt -s nullglob
for b in "$POINTER_DIR"/*.binding; do
    bound=""
    IFS= read -r bound <"$b" 2>/dev/null || true
    if [ "$bound" = "$AGENT" ]; then
        POINTER="${b%.binding}.json"
        BINDING="$b"
        break
    fi
done

pfield() { jq -r --arg k "$1" '.[$k] | strings' "$POINTER" 2>/dev/null; }
pitems() { jq -r --arg k "$1" '(.[$k] // []) | if type == "array" then .[] | strings else empty end' "$POINTER" 2>/dev/null; }

if [ -z "$POINTER" ]; then
    # A first call: it must be a Read of the prompt file of exactly one pointer, and it binds this agent to it.
    [ "$TOOL" = "Read" ] || refuse "first-call-not-prompt" "the first call of a worker must be a Read of its prompt file, not $TOOL"
    matches=()
    for p in "$POINTER_DIR"/*.json; do
        POINTER="$p"
        prompt="$(pfield prompt)"
        rdir="$(pfield run_dir)"
        [ -n "$prompt" ] || continue
        case "$prompt" in /*) ;; *) prompt="$rdir/$prompt" ;; esac
        if [ "$(resolve "$prompt")" = "$RESOLVED" ]; then
            matches+=("$p")
        fi
    done
    POINTER=""
    [ "${#matches[@]}" -ne 0 ] || refuse "first-call-not-prompt" "the first call of a worker must be a Read of the prompt file a pointer names; $RAW is not one"
    [ "${#matches[@]}" -eq 1 ] || refuse "prompt-ambiguous" "two pointers name the prompt file $RAW; no worker may start"
    POINTER="${matches[0]}"
    BINDING="${POINTER%.json}.binding"
    if ! ( set -o noclobber; printf '%s\n' "$AGENT" >"$BINDING" ) 2>/dev/null; then
        refuse "bound-to-other" "the pointer $(basename -- "$POINTER") is already bound to another agent"
    fi
fi

RUN_ID="$(pfield run_id)"
WORKER_ID="$(pfield worker_id)"
P_RUN="$(pfield run_dir)"
P_PROMPT="$(pfield prompt)"
P_BASE="$(pfield skill_base)"
if [ -z "$RUN_ID" ] || [ -z "$WORKER_ID" ] || [ -z "$P_RUN" ] || [ -z "$P_PROMPT" ] || [ -z "$P_BASE" ]; then
    refuse "bad-pointer" "$(basename -- "$POINTER") lacks one of run_id, worker_id, run_dir, prompt, skill_base"
fi
case "$WORKER_ID" in
    *[!A-Za-z0-9._-]* | "") refuse "bad-pointer" "the worker id of $(basename -- "$POINTER") has a character outside A-Z a-z 0-9 . _ -" ;;
esac
R_RUN="$(resolve "$P_RUN")"
R_BASE="$(resolve "$P_BASE")"
[ -n "$R_RUN" ] && [ -n "$R_BASE" ] || refuse "no-realpath" "cannot resolve the run paths (GNU realpath -m is needed)"
LOGFILE="$R_RUN/guard/$WORKER_ID.log"

mapfile -t P_INPUTS < <(pitems inputs)
mapfile -t P_STUBS < <(pitems stubs)

under_run() { case "$1" in "$R_RUN/"*) return 0 ;; esac; return 1; }
in_listed() { # a file the pointer lists: prompt, inputs, stubs
    local p="$1" item r
    for item in "$P_PROMPT" ${P_INPUTS[@]+"${P_INPUTS[@]}"} ${P_STUBS[@]+"${P_STUBS[@]}"}; do
        case "$item" in /*) r="$(resolve "$item")" ;; *) r="$(resolve "$R_RUN/$item")" ;; esac
        [ "$r" = "$p" ] && return 0
    done
    return 1
}
in_skill_dirs() {
    case "$1" in "$R_BASE/templates" | "$R_BASE/templates/"* | "$R_BASE/data" | "$R_BASE/data/"*) return 0 ;; esac
    return 1
}
in_allowlist() { in_listed "$1" || in_skill_dirs "$1"; }

# A Grep over a folder, in every output mode, is refused when the folder holds a secret-named file, a credential folder or a
# link whose final target leaves the allowlist.
check_tree_for_secrets() {
    local hit rc g d target targets
    local -a names=() dnames=()
    for g in "${SECRET_GLOBS[@]}"; do
        names+=(-o -iname "$g")
    done
    for d in "${SECRET_DIRS[@]}"; do
        case "$d" in
            */*) dnames+=(-o -ipath "*/$d") ;;
            *) dnames+=(-o -iname "$d") ;;
        esac
    done
    for d in "${EXCLUDED_DIRS[@]}"; do
        dnames+=(-o -iname "$d")
    done
    hit="$(timeout 10 find "$1" \( \( \( -type f -o -type l \) \( -false "${names[@]}" \) \) -o \
        \( \( -type d -o -type l \) \( -false "${dnames[@]}" \) \) \) -print -quit 2>/dev/null)"
    rc=$?
    if [ -n "$hit" ]; then
        refuse "secret-in-tree" "$TOOL over $1 would reach $hit (a secret name or a credential folder); name a narrower folder"
    fi
    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not scan $1 for secret-named files (exit $rc); name a narrower folder"
    targets="$(timeout 10 find "$1" -type l -exec realpath -m -- {} + 2>/dev/null)"
    rc=$?
    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not resolve the links under $1 (exit $rc); name a narrower folder"
    while IFS= read -r target; do
        [ -n "$target" ] || continue
        if ! in_allowlist "$target"; then
            refuse "link-outside-allowlist" "$TOOL over $1 would follow a link to $target, outside the files the pointer lists and the skill's templates and data"
        fi
        if secret_name "$target" || secret_dir "$target"; then
            refuse "secret-in-tree" "$TOOL over $1 would follow a link to $target (a secret name or a credential folder)"
        fi
    done <<<"$targets"
}

# The pointer folder is the guard's working state: never readable by a worker.
case "$RESOLVED" in
    "$R_POINTER_DIR" | "$R_POINTER_DIR/"*) refuse "pointer-folder" "the pointer folder is the guard's own state and is not readable" ;;
esac

if [ "$TOOL" = "Edit" ]; then
    # only one of the worker's own stubs: listed, existing, inside the run folder, still `Status: incomplete`
    own=0
    for item in ${P_STUBS[@]+"${P_STUBS[@]}"}; do
        case "$item" in /*) r="$(resolve "$item")" ;; *) r="$(resolve "$R_RUN/$item")" ;; esac
        if [ "$r" = "$RESOLVED" ]; then
            own=1
            break
        fi
    done
    [ "$own" -eq 1 ] || refuse "edit-not-own-stub" "Edit may only change this worker's own stub files, not $RAW"
    under_run "$RESOLVED" || refuse "stub-outside-run" "the stub $RAW resolves outside the run folder"
    [ -f "$RESOLVED" ] || refuse "stub-missing" "the stub $RAW does not exist: a worker creates no file"
    first=""
    IFS= read -r first <"$RESOLVED" 2>/dev/null || true
    [ "$first" = "Status: incomplete" ] || refuse "stub-not-incomplete" "the first line of $RAW is not 'Status: incomplete', so it may no longer be edited"
    allow
fi

# Read, Grep, Glob
if in_listed "$RESOLVED"; then
    allow
fi
if in_skill_dirs "$RESOLVED"; then
    if [ "$TOOL" = "Grep" ] && [ -d "$RESOLVED" ]; then
        check_tree_for_secrets "$RESOLVED"
    fi
    allow
fi
refuse "outside-allowlist" "$RAW resolves to $RESOLVED, outside the files the pointer lists and the skill's templates and data"
