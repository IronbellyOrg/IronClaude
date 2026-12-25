#!/usr/bin/env bash
# PreToolUse(Read|Grep|Glob|Write) guard of the `issue-estimator` agent (issue 721).
#
# Declared in the frontmatter of the agent file, so Claude Code runs it only while
# that subagent runs. It keeps the agent to its two input files, the code of the
# repository it runs in, and one output file (requirements FR-42, FR-43), which it
# may write and, with the Read tool only, read back (issue 1796).
#
# Decision contract (same as block-bare-python.sh):
#   allow -> exit 0; block -> one line on stderr naming the rule + exit 2; never exit 1.
#   Fail closed (exit 2): jq, realpath, find or timeout missing (rule `<tool>-missing`:
#   nothing can be checked without them), input that is not valid JSON or has no string
#   tool_name (`bad-input`). Fail open (exit 0): empty input (no call to judge), or a
#   tool that is not Read, Grep, Glob or Write. Every other doubt refuses: the hook only
#   runs while the estimate agent runs, so a missing pointer file refuses every call.
#
# The run: the filter script of the skill writes the pointer file
# `<repo>/.dev/estimate-active-run.json` (JSON: run_id, input, output, definitions,
# root). The repository is found from the `cwd` field of the hook input: the hook
# looks for the pointer file in cwd, then in each parent folder. No environment
# variable is read.
#
# Allowlist (no wildcard; every path is resolved with `realpath -m`, so a symlink
# that points out of the allowlist is refused):
#   - the run's `input` file and the `definitions` file, exactly;
#   - the run's `output` file, exactly, for the Read tool only (not Grep, not Glob):
#     the read-before-overwrite check (freshness-pre-edit.sh) refuses a second Write of
#     a file the session has not Read, so an agent that wrote a placeholder first must
#     be able to Read that one file to replace it (issue 1796);
#   - every path under the pointer's `root`, except `<root>/.dev/`, `<root>/.claude/`
#     and `<root>/.git/`. The root folder itself is refused for Read, Grep and Glob:
#     a search over it would walk `.dev/` and `.claude/`; name a folder under it.
#   - never a path whose base name is on the list SECRET_GLOBS below (`.env*`, `*.pem`,
#     `*.key`, `.npmrc`, `.netrc`, `.pypirc`, `id_rsa*` and the other key names,
#     `credentials.json` and `secrets.yml` style names, and more), matched without
#     regard to letter case (checked on the path as written and on the resolved path;
#     a folder is never refused for its own name);
#   - never a path inside a credential folder (SECRET_DIRS: .docker, .kube, .aws, .ssh,
#     .gnupg, .config/gh and others), whatever the file is called (rule `secret-dir`).
#   A Grep over a folder is scanned in EVERY output mode (content, count and
#   files_with_matches too: a count is an oracle for the content). It is refused when the
#   folder holds a file with a secret name or a credential folder (`secret-in-tree`), or a
#   link whose final target, with every link of a chain followed, is outside the allowlist
#   (`link-outside-allowlist`), has a secret name or is in a credential folder.
# Rules: Read, Grep and Glob with no path are refused (Grep and Glob: `path` missing
# or empty); a Grep or Glob `pattern` that contains `..` is refused (a Grep pattern is
# a regular expression, so a regex such as `a..b` is refused too); a Glob `pattern`
# that is an absolute path or starts with `~` is refused; Write is refused unless the
# resolved path is exactly the pointer's `output` path.
# Needs GNU coreutils `realpath` (option -m); without it every call is refused.
#
# Decision log `guard.log` (design decision DD-3): the claim reads it to learn whether
# this hook really ran during an estimate run, and passes `--isolation instruction-only`
# to `apply` when the run folder has no such file. Whenever the hook has read valid
# JSON, found the pointer file and the tool is Read, Grep, Glob or Write, it appends
# ONE line before it exits, to `guard.log` in the folder that holds the pointer's
# `output` file (the run folder; the agent cannot write there, its Write is limited
# to `output` by this hook):
#   <UTC time ISO 8601> <tool_name> <allow|deny> <path or pattern as given, or -> <rule or ok>
# For Grep and Glob the subject is `path`, else `pattern`. Control characters in the
# subject become `?`; it is cut at 400 characters. A log that cannot be written
# (folder missing, permission, `guard.log` is a folder) never changes the decision or
# the exit code. No pointer file, no jq, or input that is not JSON: nothing is logged.
#
# Findings of the documentation read on 2026-12-01 (hooks reference
# https://code.claude.com/docs/en/hooks, subagent reference
# https://code.claude.com/docs/en/sub-agents, permissions reference
# https://code.claude.com/docs/en/permissions):
#   1. Tool input fields in PreToolUse (hooks reference, "PreToolUse" tool-input
#      tables): Read `file_path` (+ optional `offset`, `limit`); Write `file_path`,
#      `content`; Glob `pattern` and optional `path` ("Defaults to current working
#      directory"); Grep `pattern`, optional `path`, `glob`, `output_mode`, `-i`,
#      `multiline`. "For the file tools Write, Edit, and Read, tool_input.file_path is
#      always absolute" (Claude Code expands `~` and relative paths first); nothing
#      says that for Grep and Glob `path`, so this hook resolves a relative `path`
#      against `cwd`. Common fields: `tool_name`, `tool_input`, `tool_use_id`,
#      `cwd`, `permission_mode`, `session_id`; `agent_id` and `agent_type` identify a
#      subagent. Exit 2 blocks a PreToolUse call and stderr is the reason.
#      Matches the design (file_path for Read and Write; path and pattern for
#      Grep and Glob).
#   2. bypassPermissions: UNVERIFIED for a frontmatter hook. Pages read: hooks
#      reference (common input fields list "bypassPermissions" as a permission_mode;
#      no sentence says a PreToolUse hook is skipped or run in that mode),
#      permission-modes page, permissions page ("PreToolUse hooks run before the
#      permission prompt"; "A call that a `PreToolUse` hook blocked stays blocked,
#      whichever settings file the hook comes from"), sub-agents page ("When the main
#      conversation is in bypassPermissions ... your subagent runs in that same mode").
#      So the documents imply that a blocking PreToolUse hook holds in that mode
#      but never say it for a frontmatter hook; the real spawn of the task records
#      what the host did.
#   3. Plugin subagents: documented, matches the design. Sub-agents page: "For
#      security reasons, plugin subagents don't support the `hooks`, `mcpServers`, or
#      `permissionMode` frontmatter fields. These fields are ignored when loading
#      agents from a plugin." Also "Frontmatter hooks in a project subagent run only
#      after you accept the workspace trust dialog for the folder the agent file came
#      from. A `-p` session doesn't count as accepting it." (user-level agents in
#      ~/.claude/agents/ run without that step). So in a plugin install, and in an
#      untrusted project folder, this guard does not run (design decision DD-3).

set -u
# Byte-wise, locale-independent case folding and sorting for every tr, find and case below.
export LC_ALL=C

# Fail closed: without jq no call can be checked against the allowlist, so every call the
# hook sees (it is registered for Read, Grep, Glob and Write only) is refused. No decision
# log is written (the pointer file cannot be read without jq).
if ! command -v jq >/dev/null 2>&1; then
    echo "ESTIMATE GUARD BLOCK (jq-missing): jq is not installed, so this call cannot be checked and is refused; install jq, or run the claim without the estimator." >&2
    exit 2
fi
# Fail closed too without GNU realpath, find or timeout: the allowlist is decided on real
# paths (every link followed) and the folder scan needs find and timeout.
for _tool in realpath find timeout; do
    if ! command -v "$_tool" >/dev/null 2>&1; then
        echo "ESTIMATE GUARD BLOCK (${_tool}-missing): $_tool is not installed, so this call cannot be checked and is refused; install GNU coreutils and findutils, or run the claim without the estimator." >&2
        exit 2
    fi
done

INPUT="$(cat 2>/dev/null || true)"
[ -n "$INPUT" ] || exit 0 # no input at all: no call to judge
# The hook is registered for Read, Grep, Glob and Write only, so input that jq cannot
# parse (or parses to something without a string tool_name) is refused, not waved through.
if ! printf '%s' "$INPUT" | jq . >/dev/null 2>&1; then
    echo "ESTIMATE GUARD BLOCK (bad-input): the hook input is not valid JSON, so this call cannot be checked and is refused." >&2
    exit 2
fi

# A string field of the input; a missing field, or one that is not a string (an array, an
# object, a number), gives an empty value.
field() { printf '%s' "$INPUT" | jq -r "($1) | select(type == \"string\")" 2>/dev/null; }
# The same for a path: a path that ends in a newline gives an empty value (a `$(...)` would
# drop that newline and the guard would judge a different file), so the call has no path.
pathfield() {
    printf '%s' "$INPUT" |
        jq -r "($1) | select(type == \"string\") | select(endswith(\"\\n\") | not)" 2>/dev/null
}

TOOL="$(field '.tool_name')"
case "$TOOL" in
    Read | Grep | Glob | Write) ;;
    "")
        echo "ESTIMATE GUARD BLOCK (bad-input): the hook input has no string tool_name, so this call cannot be checked and is refused." >&2
        exit 2
        ;;
    *) exit 0 ;;
esac

# Decision log (see the header). LOGDIR stays empty until the pointer names an output
# file; SUBJECT is the path or pattern of the call.
LOGDIR=""
case "$TOOL" in
    Read | Write) SUBJECT="$(field '.tool_input.file_path')" ;;
    *)
        SUBJECT="$(field '.tool_input.path')"
        [ -n "$SUBJECT" ] || SUBJECT="$(field '.tool_input.pattern')"
        ;;
esac

log_decision() {
    [ -n "$LOGDIR" ] || return 0
    local subject="${SUBJECT:--}"
    subject="$(printf '%s' "${subject:0:400}" | LC_ALL=C tr '\000-\037\177' '?')"
    [ -n "$subject" ] || subject="-"
    {
        printf '%s %s %s %s %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$TOOL" "$1" \
            "$subject" "$2" >>"$LOGDIR/guard.log"
    } 2>/dev/null || true
    return 0
}

allow() {
    log_decision allow ok
    exit 0
}

refuse() {
    log_decision deny "$1"
    echo "ESTIMATE GUARD BLOCK ($1): $2" >&2
    exit 2
}

CWD="$(field '.cwd')"
[ -n "$CWD" ] || CWD="$PWD"

# Find the pointer file: cwd first, then each parent folder.
POINTER=""
POINTER_DIR=""
dir="$CWD"
while :; do
    if [ -f "$dir/.dev/estimate-active-run.json" ]; then
        POINTER="$dir/.dev/estimate-active-run.json"
        POINTER_DIR="$dir"
        break
    fi
    [ "$dir" = "/" ] || [ "$dir" = "." ] || [ -z "$dir" ] && break
    dir="$(dirname -- "$dir")"
done
[ -n "$POINTER" ] || refuse "no-active-run" \
    "no .dev/estimate-active-run.json found in $CWD or its parents; the estimate agent has no active run"

# Absolute, symlink-free form of a path (the last part may not exist yet), every link of a
# chain followed. A path that ends in a newline gives nothing (a `$(...)` would drop that
# newline and the guard would judge a different file), so the caller refuses it.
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

pfield() { jq -r --arg k "$1" '.[$k] | strings' "$POINTER" 2>/dev/null; }
P_INPUT="$(pfield input)"
P_OUTPUT="$(pfield output)"
P_DEFS="$(pfield definitions)"
P_ROOT="$(pfield root)"
# The run folder holds the decision log; from here on every decision is logged.
if [ -n "$P_OUTPUT" ]; then
    LOGDIR="$(resolve "$(dirname -- "$P_OUTPUT")")"
fi
if [ -z "$P_INPUT" ] || [ -z "$P_OUTPUT" ] || [ -z "$P_DEFS" ] || [ -z "$P_ROOT" ]; then
    refuse "bad-pointer" "$POINTER lacks one of input, output, definitions, root"
fi

R_INPUT="$(resolve "$P_INPUT")"
R_OUTPUT="$(resolve "$P_OUTPUT")"
R_DEFS="$(resolve "$P_DEFS")"
R_ROOT="$(resolve "$P_ROOT")"
if [ -z "$R_INPUT" ] || [ -z "$R_OUTPUT" ] || [ -z "$R_DEFS" ] || [ -z "$R_ROOT" ]; then
    refuse "no-realpath" "cannot resolve the run paths (GNU realpath -m is needed)"
fi
# The pointer is only trusted at the root it names: a pointer file committed in a folder
# below the repository root (found first from a deeper cwd) cannot move the allowlist.
if [ "$R_ROOT" != "$(resolve "$POINTER_DIR")" ]; then
    refuse "bad-pointer" "$POINTER names the root $P_ROOT, which is not the folder that holds it ($POINTER_DIR)"
fi

# The one list of secret names (lower case shell patterns, matched case-insensitively
# on the base name). `secret_name` and the folder scan below both read it. A name list
# cannot cover a credential file with an ordinary name, so the folders that hold
# credentials (SECRET_DIRS, below) are refused as a whole, whatever the file is called.
# `credentials` and `secrets` are refused with a data extension only, so code files such
# as credentials.py stay readable.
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
    [ -d "$1" ] && return 1 # a folder is not a credential file; the files in it are checked
    b="$(basename -- "$1" | tr '[:upper:]' '[:lower:]')"
    for g in "${SECRET_GLOBS[@]}"; do
        case "$b" in $g) return 0 ;; esac
    done
    return 1
}

# secret_dir <path>: succeeds when a folder of SECRET_DIRS is part of the path. The
# repository root prefix is cut off first, so only the part below the root is judged.
secret_dir() {
    local p d
    p="$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')"
    case "$p" in "$(printf '%s' "$R_ROOT" | tr '[:upper:]' '[:lower:]')/"*) p="${p#"$(printf '%s' "$R_ROOT" | tr '[:upper:]' '[:lower:]')"/}" ;; esac
    p="/$p/"
    for d in "${SECRET_DIRS[@]}"; do
        case "$p" in *"/$d/"*) return 0 ;; esac
    done
    return 1
}

# check_path <rule-prefix> <raw path>; sets RESOLVED, refuses on a secret name or folder.
check_path() {
    local raw="$1"
    RESOLVED="$(resolve "$raw")"
    [ -n "$RESOLVED" ] || refuse "$TOOL-path" "cannot resolve $raw"
    if secret_name "$raw" || secret_name "$RESOLVED"; then
        refuse "secret-name" "$raw has a name that looks like a secret (the list SECRET_GLOBS of the guard: .env*, *.pem, *.key, .npmrc, id_rsa*, credentials.json and others)"
    fi
    if secret_dir "$raw" || secret_dir "$RESOLVED"; then
        refuse "secret-dir" "$raw is in a folder that holds credentials (the list SECRET_DIRS of the guard: .docker, .kube, .aws, .ssh, .gnupg, .config/gh and others)"
    fi
}

# in_allowlist <resolved path>: the allowlist, in one place. A path is inside it when it
# is the run's input file, the definitions file, or a path under the repository root that
# is not under <root>/.dev/, <root>/.claude/ or <root>/.git/. The path must already be
# resolved with every link followed (`resolve`), so a link is judged by its final target.
in_allowlist() {
    local p="$1" rel d
    if [ "$p" = "$R_INPUT" ] || [ "$p" = "$R_DEFS" ]; then
        return 0
    fi
    case "$p" in
        "$R_ROOT/"*) rel="$(lc "${p#"$R_ROOT"/}")" ;; # the root prefix is compared as is
        *) return 1 ;;
    esac
    # the folder names are compared without regard to letter case (a case-insensitive
    # file system opens .GIT as .git)
    case "/$rel/" in "/.dev/"*) return 1 ;; esac
    for d in "${EXCLUDED_DIRS[@]}"; do
        case "/$rel/" in *"/$d/"*) return 1 ;; esac
    done
    return 0
}

# A Grep over a folder, in EVERY output mode (content, count, files_with_matches: the
# counts and file lists are an oracle for the content of a file), is refused when the
# folder holds a file with a secret name, a credential folder, or a link whose final
# target (every link of a chain followed) is outside the allowlist, has a secret name or
# is in a credential folder: name a narrower folder or a file. Glob returns names only
# and is not scanned. The scan has a time limit and a failed scan refuses.
check_tree_for_secrets() {
    local hit rc g d target targets
    local -a names=() dnames=()
    # GNU find (-iname), as for realpath -m; case-insensitive like secret_name.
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
    # a link is judged by its own name here (a link named .aws or .env that leads to an
    # ordinary folder or file is refused), and by its final target in the loop below
    hit="$(timeout 10 find "$1" \( \( \( -type f -o -type l \) \( -false "${names[@]}" \) \) -o \
        \( \( -type d -o -type l \) \( -false "${dnames[@]}" \) \) \) -print -quit 2>/dev/null)"
    rc=$?
    if [ -n "$hit" ]; then
        refuse "secret-in-tree" "$TOOL over $1 would reach $hit (a secret name or a credential folder, see SECRET_GLOBS and SECRET_DIRS); name a narrower folder"
    fi
    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not scan $1 for secret-named files (exit $rc); name a narrower folder"
    # every link in the folder, resolved to its final target (realpath follows the chain)
    targets="$(timeout 10 find "$1" -type l -exec realpath -m -- {} + 2>/dev/null)"
    rc=$?
    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not resolve the links under $1 (exit $rc); name a narrower folder"
    while IFS= read -r target; do
        [ -n "$target" ] || continue
        if ! in_allowlist "$target"; then
            refuse "link-outside-allowlist" "$TOOL over $1 would follow a link to $target, outside the allowlist (the run's input file, the definitions file and the repository code roots); name a narrower folder"
        fi
        if secret_name "$target" || secret_dir "$target"; then
            refuse "secret-in-tree" "$TOOL over $1 would follow a link to $target (a secret name or a credential folder); name a narrower folder"
        fi
        # a link to a folder: what is below its target is scanned too, to a depth of 3
        if [ -d "$target" ]; then
            if [ "${SCAN_DEPTH:-0}" -ge 3 ]; then
                refuse "secret-scan-failed" "$TOOL over $1 follows links to folders more than 3 deep; name a narrower folder"
            fi
            SCAN_DEPTH=$((${SCAN_DEPTH:-0} + 1))
            check_tree_for_secrets "$target"
            SCAN_DEPTH=$((SCAN_DEPTH - 1))
        fi
    done <<<"$targets"
}

if [ "$TOOL" = "Write" ]; then
    RAW="$(pathfield '.tool_input.file_path')"
    [ -n "$RAW" ] || refuse "write-no-path" "Write has no file_path"
    check_path "$RAW"
    [ "$RESOLVED" = "$R_OUTPUT" ] ||
        refuse "write-not-output" "Write may only create this run's output file $R_OUTPUT, not $RAW"
    allow
fi

if [ "$TOOL" = "Read" ]; then
    RAW="$(pathfield '.tool_input.file_path')"
else
    RAW="$(pathfield '.tool_input.path')"
    PATTERN="$(field '.tool_input.pattern')"
    case "$PATTERN" in
        *..*) refuse "pattern-dotdot" "$TOOL pattern contains '..': $PATTERN" ;;
    esac
    if [ "$TOOL" = "Glob" ]; then
        case "$PATTERN" in
            /* | '~'*) refuse "glob-pattern-absolute" "Glob pattern is an absolute path or starts with ~: $PATTERN" ;;
        esac
    fi
fi
[ -n "$RAW" ] || refuse "no-path" "$TOOL has no path; name a file or folder under the code roots"
# `~` is not expanded here; whether the tool expands it later is not known, so it is refused
case "$RAW" in
    '~'*) refuse "tilde-path" "$TOOL path starts with ~; give an absolute path under the code roots" ;;
esac

check_path "$RAW"
# RESOLVED has every link of the path followed. The allowlist decision is made on it only.
if [ "$RESOLVED" = "$R_INPUT" ] || [ "$RESOLVED" = "$R_DEFS" ]; then
    allow
fi
# The run's own output file, for the Read tool only (issue 1796): the agent needs that
# Read to pass the read-before-overwrite check. Grep and Glob on it stay refused below.
# Only while the pointer's output path with no link followed (`realpath -ms`) equals the
# link-followed one, the file lies in the folder of the input file, and the file has one
# name only (hard-link count 1, GNU `stat -c %h`): otherwise the Read would open a
# link's target or a second name of .claude/settings.json. A linked output path, a
# missing file and a failing stat are judged by the allowlist below.
L_OUTPUT="$P_OUTPUT"
case "$L_OUTPUT" in /*) ;; *) L_OUTPUT="$CWD/$L_OUTPUT" ;; esac
L_OUTPUT="$(realpath -ms -- "$L_OUTPUT" 2>/dev/null)"
if [ "$TOOL" = "Read" ] && [ "$RESOLVED" = "$R_OUTPUT" ] && [ "$L_OUTPUT" = "$R_OUTPUT" ] &&
    [ "$(dirname -- "$RESOLVED")" = "$(dirname -- "$R_INPUT")" ] &&
    [ "$(stat -c %h -- "$RESOLVED" 2>/dev/null)" = 1 ]; then
    allow
fi
if [ "$RESOLVED" = "$R_ROOT" ]; then
    refuse "root-folder" "name a folder or file under $R_ROOT, not the root itself (it holds .dev/ and .claude/)"
fi
if in_allowlist "$RESOLVED"; then
    # a Grep over a folder is scanned in every output mode, not only content
    if [ "$TOOL" = "Grep" ] && [ -d "$RESOLVED" ]; then
        check_tree_for_secrets "$RESOLVED"
    fi
    allow
fi
refuse "outside-allowlist" "$RAW resolves to $RESOLVED, outside the run's input file, the definitions file and the code roots (or under .dev/ of the root, or in a .git or .claude folder)"
