2a348a3817f1d9d095abc9206efd56084076d289
Review one task for spec compliance.

Task brief: ## Task 10: Build the worker guard hook and its install line

Depends on: Task 1

Create `src/superclaude/hooks/scripts/iterplan-worker-guard.sh` (executable) by design section 8 ("Edit is confined by a guard", pointer files and bindings), modeled on `src/superclaude/hooks/scripts/estimate-agent-guard.sh`: a `PreToolUse` guard for `Read|Grep|Glob|Edit` that reads the worker's pointer file from `~/.local/state/superclaude/iteration-plan/pointers/`, binds a worker's `agent_id` to one pointer by an exclusive-create `.binding` file on a first call that is a Read of the prompt file, resolves every path (symlinks followed, `..` refused), allows `Edit` only on that worker's own existing stub while its first line is `Status: incomplete`, allows `Read`, `Grep` and `Glob` only on the files its pointer lists and under the skill's own `templates/` and `data/`, refuses secret-named files and credential folders with the lists `SECRET_GLOBS` (with the added `credentials` and `secrets` names), `EXCLUDED_DIRS` and `SECRET_DIRS` copied from the estimator guard, fails closed with exit 2 when the pointer, the binding, `jq`, GNU `realpath`, `find` or `timeout` is missing, and appends one line per decision to `guard/<worker id>.log` in the run folder. Add `"iterplan-worker-guard.sh"` to `_FRESHNESS_SCRIPTS` in `src/superclaude/cli/install_hooks.py` (the list is read by `_copy_scripts` at the loop over `_FRESHNESS_SCRIPTS` and by the `verify-sync` target of the Makefile) and add the name to the seeded script list of `tests/cli/test_install_hooks.py` beside `estimate-agent-guard.sh`. Create `tests/hooks/test_iterplan_worker_guard.py` and `tests/hooks/test_iterplan_guard_lists.py`.

Acceptance criteria:
- `test_iterplan_worker_guard.py` runs the real script on JSON payloads against a fixture run folder: an `Edit` of the skill's `scripts/lib/gh.py`, of the config file, of another worker's stub, of a `..` path and of a symlink leaving the run folder are each refused, while an `Edit` of the worker's own stub passes; a missing pointer refuses every call; also refused, each beside a passing case: a first call that is not a Read of the prompt file, a second `agent_id` binding to a bound pointer, two pointers naming one prompt file, a `Grep` with no `path`, a Read of the pointer folder, a Read of a secret-named file, a Read of an unlisted run file, an `Edit` of a stub whose first line is `Status: complete`.
- `test_iterplan_guard_lists.py` compares, as text, the block defining `SECRET_GLOBS`, `EXCLUDED_DIRS` and `SECRET_DIRS` in the new guard with the estimator guard's (the estimator guard and its tests stay unchanged), and a copy of the new guard with one entry removed fails it.
- `make verify-sync` still passes its `_FRESHNESS_SCRIPTS` check, and `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py` pass.

AC ids (source order):
T10.AC1: `test_iterplan_worker_guard.py` runs the real script on JSON payloads against a fixture run folder: an `Edit` of the skill's `scripts/lib/gh.py`, of the config file, of another worker's stub, of a `..` path and of a symlink leaving the run folder are each refused, while an `Edit` of the worker's own stub passes; a missing pointer refuses every call; also refused, each beside a passing case: a first call that is not a Read of the prompt file, a second `agent_id` binding to a bound pointer, two pointers naming one prompt file, a `Grep` with no `path`, a Read of the pointer folder, a Read of a secret-named file, a Read of an unlisted run file, an `Edit` of a stub whose first line is `Status: complete`.
T10.AC2: `test_iterplan_guard_lists.py` compares, as text, the block defining `SECRET_GLOBS`, `EXCLUDED_DIRS` and `SECRET_DIRS` in the new guard with the estimator guard's (the estimator guard and its tests stay unchanged), and a copy of the new guard with one entry removed fails it.
T10.AC3: `make verify-sync` still passes its `_FRESHNESS_SCRIPTS` check, and `tests/cli/test_install_hooks.py` and `tests/cli/test_verify_sync_hooks.py` pass.
Global constraints: ## Constraints

- Scope is increment I-1 only: the I-1 row of the table in section 15 of the design, plus "What an unbuilt wave reports" and "Registration in I-1" of that section. Not built here: wave 11 (`apply`, `ready-check`, `set_approved()`, the action journal, `restricted-writes.md`, `test_ready_check.py`, `test_approved_guard.py`, the write cases of `test_never_overwrite.py` and `test_release_order.py`), waves 8, 12 and R, the owner, feature and story generators, handoff templates, `check handoffs`, `publish-prep`, messages, `--refresh`, `prs`, `prepare place`, the blocked-by write kinds, the handoff and refresh review targets and their check lists, the `move` ruling's Iteration row and addendum, and the nested ClickUp skill.
- Shorthand used by every task. Design means `.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md`, the governing file (where REQ and the design disagree, the design wins). REQ means `.dev/brainstorms/20261209-iteration-planning-skill/merged-requirements.md`, which holds the row-by-row detail the design cites as `[REQ n.n]`. The skill folder is `src/superclaude/skills/sc-iteration-plan-protocol/` (written `<skill>/`); its library is `<skill>/scripts/lib/`; its driver is `<skill>/scripts/iterplan.py`; its tests live in `tests/skills/iteration_plan/` unless a task names another path. The design's line numbers for repository files were taken at an earlier commit: re-read the cited range before relying on it.
- Source of truth is `src/superclaude/` and `tests/`. Edit there, then run `make sync-dev`; never edit, stage or commit anything under the project's `.claude/` mirror folders other than its one tracked settings file, and never use `git add -f`.
- The driver and every library module use the Python standard library only and run as `uv run --no-project python "<skill base>/scripts/iterplan.py" <verb> --run <run dir>`; no shell scripts except the one guard hook script. Run tests with `uv run pytest`.
- No literal in skill text, refs, templates, data or scripts: no person, login, organization, repository, Project number, iteration title, branch name or branch-name pattern (the design's `check_no_literals`, section 6). The base branch of the pull request is resolved from configuration at pull-request time and is never typed into any skill, template or test; a test fixture builds any branch string it needs from the fixture config's pattern.
- I-1 writes nothing to GitHub. No code path built here posts, patches, labels, assigns or sets a field; `lib/gh.py` has read calls only and the `Approved` write function does not exist yet. All tests use a fake `gh` transport and recorded, scrubbed fixtures; the live smoke test is opt-in and skipped by default. No test or script calls ClickUp, Orca, or a real board.
- An unbuilt wave reports itself as the design says: `intake` writes the line `wave <n> not built in this version` into `record.md` for waves 8, 11 and 12 (from a data list in `data/vocabulary.json`), so `ends_8()`, `ends_11()` and `ends_12()` hold from the start; wave 13 then reports `outcome: partial` with the escalation `wave <n> is not built` for each. A verb that belongs only to an unbuilt wave is not registered in the driver and exits 2 naming the verb as not built in this version.
- Order of the release read side and the plan review (design sections 5 and 10): `live` and `plan-writes` run before, and again before every round of, the review of the `plan` target, because that review's candidate holds `apply-plan.tsv`; the review tasks therefore come after them in this plan.
- Stays as designed: any already-set Status other than empty, `Backlog` or the planned word gives the story no `approved` row. Decision for the `move` ruling (the request both keeps it and lists it among the I-3 items): the `move` kind stays a valid approver-only ruling that `rulings.tsv` records and the `moved` selection reason stays, but no Iteration row for it and no Iteration write over a set value is planned in I-1 (design section 15, I-3 row); the result file records this reading for the coordinator to confirm.
- All edits are made by the implementing session itself; no general-purpose agent edits files. Plain English in every owner-facing string, no em dashes.
Start sha: 2a348a3817f1d9d095abc9206efd56084076d289
Diff against the start snapshot: diff --git a/src/superclaude/cli/install_hooks.py b/src/superclaude/cli/install_hooks.py
index 4a74f02d3..2cfa04e44 100644
--- a/src/superclaude/cli/install_hooks.py
+++ b/src/superclaude/cli/install_hooks.py
@@ -100,6 +100,10 @@ _FRESHNESS_SCRIPTS = [
     # declared in that agent's frontmatter (command ~/.claude/hooks/...), never
     # registered in settings.json, so it only runs while that agent runs.
     "estimate-agent-guard.sh",
+    # PreToolUse(Read|Grep|Glob|Edit) guard of the `iterplan-worker` agent of the iteration planning
+    # skill. Declared in that agent's frontmatter, never registered in settings.json, so it only runs
+    # while that agent runs.
+    "iterplan-worker-guard.sh",
     # Stop hook of issues 950 and 1305: logs by default, blocks only in enforce, always exit 0.
     "worker-stop-guard.sh",
 ]
diff --git a/src/superclaude/hooks/scripts/iterplan-worker-guard.sh b/src/superclaude/hooks/scripts/iterplan-worker-guard.sh
new file mode 100755
index 000000000..af84b4008
--- /dev/null
+++ b/src/superclaude/hooks/scripts/iterplan-worker-guard.sh
@@ -0,0 +1,362 @@
+#!/usr/bin/env bash
+# PreToolUse(Read|Grep|Glob|Edit) guard of the `iterplan-worker` agent (iteration planning skill, design section 8).
+#
+# Declared in the frontmatter of the agent file, so Claude Code runs it only while that subagent runs. It keeps a worker
+# to the files its pointer file lists, the skill's own `templates/` and `data/`, and one write: an `Edit` of its own stub.
+# Modeled on estimate-agent-guard.sh.
+#
+# Decision contract: allow -> exit 0; block -> one line on stderr naming the rule + exit 2; never exit 1.
+# Fail closed (exit 2): jq, realpath, find or timeout missing; HOME unset; input that is not valid JSON or has no string
+# tool_name; no pointer file (a missing pointer refuses every call); a pointer that is malformed; a call without an
+# `agent_id`. Fail open (exit 0): empty input, or a tool that is not Read, Grep, Glob or Edit.
+#
+# Pointer files live in one fixed folder outside every checkout, ~/.local/state/superclaude/iteration-plan/pointers/,
+# named <run id>-<worker id>.json. The driver (`iterplan worker`) writes one per worker. Fields: run_id, worker_id, wave,
+# run_dir (absolute), prompt, inputs (array), stubs (array) (paths relative to run_dir, or absolute), skill_base (absolute).
+#
+# Binding: the guard tells parallel workers apart by the `agent_id` of the hook input. A worker's first call is a Read of the
+# prompt file its pointer names; the guard binds that agent_id to that one pointer by an exclusive create of
+# <run id>-<worker id>.binding (the create fails when the file exists, so of two first calls only one binds). A first call
+# that is not a Read of a prompt file is refused, two pointers naming one prompt file are refused, and an agent_id that
+# tries to bind to a bound pointer is refused.
+#
+# Allowlist (every path resolved with `realpath -m`, symlinks followed; a raw path with a `..` part is refused):
+#   - Edit: only one of the worker's own stub paths, only while the stub exists, lies inside the run folder and its first
+#     line is exactly `Status: incomplete`;
+#   - Read, Grep, Glob: the prompt, input and stub files of the pointer, and anything under <skill_base>/templates/ and
+#     <skill_base>/data/ (never another worker's files, the pointer folder or the rest of the run folder);
+#   - never a path whose base name is on the list SECRET_GLOBS (matched without regard to letter case), never a path in a
+#     credential folder (SECRET_DIRS), never anything under EXCLUDED_DIRS. Lists copied from estimate-agent-guard.sh;
+#     tests/hooks/test_iterplan_guard_lists.py fails when the copies differ.
+# A Grep over a folder is scanned in every output mode for secret-named files, credential folders and links that leave the
+# allowlist. Grep and Glob with no `path` are refused; a Grep or Glob `pattern` that holds `..` is refused; a Glob pattern that
+# is absolute or starts with `~` is refused.
+#
+# Decision log: once the pointer is known, one line per decision is appended to <run_dir>/guard/<worker id>.log:
+#   <UTC time> <tool_name> <allow|deny> <path or pattern as given, or -> <rule or ok> agent=<agent id>
+# A log that cannot be written never changes the decision.
+
+set -u
+export LC_ALL=C
+
+if ! command -v jq >/dev/null 2>&1; then
+    echo "ITERPLAN WORKER GUARD BLOCK (jq-missing): jq is not installed, so this call cannot be checked and is refused; install jq." >&2
+    exit 2
+fi
+for _tool in realpath find timeout; do
+    if ! command -v "$_tool" >/dev/null 2>&1; then
+        echo "ITERPLAN WORKER GUARD BLOCK (${_tool}-missing): $_tool is not installed, so this call cannot be checked and is refused; install GNU coreutils and findutils." >&2
+        exit 2
+    fi
+done
+
+INPUT="$(cat 2>/dev/null || true)"
+[ -n "$INPUT" ] || exit 0
+if ! printf '%s' "$INPUT" | jq . >/dev/null 2>&1; then
+    echo "ITERPLAN WORKER GUARD BLOCK (bad-input): the hook input is not valid JSON, so this call cannot be checked and is refused." >&2
+    exit 2
+fi
+
+field() { printf '%s' "$INPUT" | jq -r "($1) | select(type == \"string\")" 2>/dev/null; }
+pathfield() {
+    printf '%s' "$INPUT" |
+        jq -r "($1) | select(type == \"string\") | select(endswith(\"\\n\") | not)" 2>/dev/null
+}
+
+TOOL="$(field '.tool_name')"
+case "$TOOL" in
+    Read | Grep | Glob | Edit) ;;
+    "")
+        echo "ITERPLAN WORKER GUARD BLOCK (bad-input): the hook input has no string tool_name, so this call cannot be checked and is refused." >&2
+        exit 2
+        ;;
+    *) exit 0 ;;
+esac
+
+LOGFILE=""
+AGENT="$(field '.agent_id')"
+case "$TOOL" in
+    Read | Edit) SUBJECT="$(field '.tool_input.file_path')" ;;
+    *)
+        SUBJECT="$(field '.tool_input.path')"
+        [ -n "$SUBJECT" ] || SUBJECT="$(field '.tool_input.pattern')"
+        ;;
+esac
+
+log_decision() {
+    [ -n "$LOGFILE" ] || return 0
+    local subject="${SUBJECT:--}"
+    subject="$(printf '%s' "${subject:0:400}" | LC_ALL=C tr '\000-\037\177' '?')"
+    [ -n "$subject" ] || subject="-"
+    {
+        printf '%s %s %s %s %s agent=%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$TOOL" "$1" \
+            "$subject" "$2" "$(printf '%s' "${AGENT:--}" | LC_ALL=C tr '\000-\037\177' '?')" >>"$LOGFILE"
+    } 2>/dev/null || true
+    return 0
+}
+
+allow() {
+    log_decision allow ok
+    exit 0
+}
+
+refuse() {
+    log_decision deny "$1"
+    echo "ITERPLAN WORKER GUARD BLOCK ($1): $2" >&2
+    exit 2
+}
+
+if [ -z "${HOME:-}" ]; then
+    refuse "home-unset" "HOME is not set, so the pointer folder cannot be found"
+fi
+CWD="$(field '.cwd')"
+[ -n "$CWD" ] || CWD="$PWD"
+POINTER_DIR="$HOME/.local/state/superclaude/iteration-plan/pointers"
+
+resolve() {
+    local p="$1" out
+    case "$p" in /*) ;; *) p="$CWD/$p" ;; esac
+    out="$(realpath -m -- "$p" 2>/dev/null; printf x)"
+    out="${out%x}"
+    out="${out%$'\n'}"
+    case "$out" in *$'\n') return 0 ;; esac
+    printf '%s\n' "$out"
+}
+
+lc() { printf '%s' "$1" | tr '[:upper:]' '[:lower:]'; }
+
+SECRET_GLOBS=('.env*' '*.pem' '*.key' '.npmrc' '.netrc' '_netrc' '.pypirc'
+    '.git-credentials' '.htpasswd' 'id_rsa*' 'id_dsa*' 'id_ecdsa*' 'id_ed25519*'
+    '*.p12' '*.pfx' '*.keystore' '*.jks' '*.secret' '*.secrets'
+    '.dockercfg' 'kubeconfig*' '*.kdbx' '*.tfstate' '*.tfstate.backup' '*.tfvars' '*.tfvars.json'
+    '.vault-token' '*.env' '.pgpass' '.my.cnf' '.boto' '.s3cfg' '*.ovpn' '*.gpg'
+    '.bash_history' 'service-account*.json' 'client_secret*.json' 'auth.json')
+
+# Folders that are never readable, at any depth below the root (not only the root's own):
+# the repository metadata and the Claude Code settings (tokens in remote URLs, local
+# settings). `.dev` is excluded at the top of the root only, in `in_allowlist`.
+EXCLUDED_DIRS=(.git .claude)
+
+# Folders whose files are credentials under ordinary names (.docker/config.json,
+# .kube/config, .config/gh/hosts.yml). A path with one of these as a folder name, below
+# the repository root, is refused for Read, Grep and Glob; a Grep over a folder that
+# holds one is refused too. A name with a slash matches that folder pair.
+SECRET_DIRS=(.docker .kube .aws .ssh .gnupg .azure .gcloud .terraform.d .cloudflared
+    .password-store .config/gh .config/gcloud)
+for _base in credentials secrets; do
+    SECRET_GLOBS+=("$_base")
+    for _ext in json yml yaml toml ini cfg conf xml txt csv env properties; do
+        SECRET_GLOBS+=("$_base.$_ext")
+    done
+done
+
+secret_name() {
+    local b g
+    [ -d "$1" ] && return 1
+    b="$(basename -- "$1" | tr '[:upper:]' '[:lower:]')"
+    for g in "${SECRET_GLOBS[@]}"; do
+        case "$b" in $g) return 0 ;; esac
+    done
+    return 1
+}
+
+# secret_dir <path>: succeeds when a folder of SECRET_DIRS is part of the path (below the run's skill base or run folder).
+secret_dir() {
+    local p d
+    p="/$(printf '%s' "$1" | tr '[:upper:]' '[:lower:]')/"
+    for d in "${SECRET_DIRS[@]}"; do
+        case "$p" in *"/$d/"*) return 0 ;; esac
+    done
+    return 1
+}
+
+# ---------------------------------------------------------------- the path of this call
+case "$TOOL" in
+    Read | Edit)
+        RAW="$(pathfield '.tool_input.file_path')"
+        ;;
+    *)
+        RAW="$(pathfield '.tool_input.path')"
+        PATTERN="$(field '.tool_input.pattern')"
+        ;;
+esac
+
+# Everything that needs no pointer: the shape of the call. These refuse before any pointer is read.
+[ -n "${AGENT:-}" ] || refuse "no-agent-id" "the hook input has no agent_id, so this worker cannot be told from another; the call is refused"
+if [ "$TOOL" = "Grep" ] || [ "$TOOL" = "Glob" ]; then
+    case "${PATTERN:-}" in
+        *..*) refuse "pattern-dotdot" "$TOOL pattern contains '..': $PATTERN" ;;
+    esac
+    if [ "$TOOL" = "Glob" ]; then
+        case "${PATTERN:-}" in
+            /* | '~'*) refuse "glob-pattern-absolute" "Glob pattern is an absolute path or starts with ~: $PATTERN" ;;
+        esac
+    fi
+fi
+[ -n "$RAW" ] || refuse "no-path" "$TOOL has no path; name a file the pointer lists, or a folder under the skill's templates or data"
+case "$RAW" in
+    '~'*) refuse "tilde-path" "$TOOL path starts with ~; give an absolute path" ;;
+esac
+case "/$RAW/" in
+    *"/../"*) refuse "path-dotdot" "$RAW has a '..' part" ;;
+esac
+RESOLVED="$(resolve "$RAW")"
+[ -n "$RESOLVED" ] || refuse "$TOOL-path" "cannot resolve $RAW"
+if secret_name "$RAW" || secret_name "$RESOLVED"; then
+    refuse "secret-name" "$RAW has a name that looks like a secret (the list SECRET_GLOBS of the guard)"
+fi
+if secret_dir "$RAW" || secret_dir "$RESOLVED"; then
+    refuse "secret-dir" "$RAW is in a folder that holds credentials (the list SECRET_DIRS of the guard)"
+fi
+
+# ---------------------------------------------------------------- the pointer of this worker
+[ -d "$POINTER_DIR" ] || refuse "no-pointer" "no pointer folder $POINTER_DIR; the worker has no active run"
+R_POINTER_DIR="$(resolve "$POINTER_DIR")"
+
+POINTER=""
+BINDING=""
+shopt -s nullglob
+for b in "$POINTER_DIR"/*.binding; do
+    bound=""
+    IFS= read -r bound <"$b" 2>/dev/null || true
+    if [ "$bound" = "$AGENT" ]; then
+        POINTER="${b%.binding}.json"
+        BINDING="$b"
+        break
+    fi
+done
+
+pfield() { jq -r --arg k "$1" '.[$k] | strings' "$POINTER" 2>/dev/null; }
+pitems() { jq -r --arg k "$1" '(.[$k] // []) | if type == "array" then .[] | strings else empty end' "$POINTER" 2>/dev/null; }
+
+if [ -z "$POINTER" ]; then
+    # A first call: it must be a Read of the prompt file of exactly one pointer, and it binds this agent to it.
+    [ "$TOOL" = "Read" ] || refuse "first-call-not-prompt" "the first call of a worker must be a Read of its prompt file, not $TOOL"
+    matches=()
+    for p in "$POINTER_DIR"/*.json; do
+        POINTER="$p"
+        prompt="$(pfield prompt)"
+        rdir="$(pfield run_dir)"
+        [ -n "$prompt" ] || continue
+        case "$prompt" in /*) ;; *) prompt="$rdir/$prompt" ;; esac
+        if [ "$(resolve "$prompt")" = "$RESOLVED" ]; then
+            matches+=("$p")
+        fi
+    done
+    POINTER=""
+    [ "${#matches[@]}" -ne 0 ] || refuse "first-call-not-prompt" "the first call of a worker must be a Read of the prompt file a pointer names; $RAW is not one"
+    [ "${#matches[@]}" -eq 1 ] || refuse "prompt-ambiguous" "two pointers name the prompt file $RAW; no worker may start"
+    POINTER="${matches[0]}"
+    BINDING="${POINTER%.json}.binding"
+    if ! ( set -o noclobber; printf '%s\n' "$AGENT" >"$BINDING" ) 2>/dev/null; then
+        refuse "bound-to-other" "the pointer $(basename -- "$POINTER") is already bound to another agent"
+    fi
+fi
+
+RUN_ID="$(pfield run_id)"
+WORKER_ID="$(pfield worker_id)"
+P_RUN="$(pfield run_dir)"
+P_PROMPT="$(pfield prompt)"
+P_BASE="$(pfield skill_base)"
+if [ -z "$RUN_ID" ] || [ -z "$WORKER_ID" ] || [ -z "$P_RUN" ] || [ -z "$P_PROMPT" ] || [ -z "$P_BASE" ]; then
+    refuse "bad-pointer" "$(basename -- "$POINTER") lacks one of run_id, worker_id, run_dir, prompt, skill_base"
+fi
+case "$WORKER_ID" in
+    *[!A-Za-z0-9._-]* | "") refuse "bad-pointer" "the worker id of $(basename -- "$POINTER") has a character outside A-Z a-z 0-9 . _ -" ;;
+esac
+R_RUN="$(resolve "$P_RUN")"
+R_BASE="$(resolve "$P_BASE")"
+[ -n "$R_RUN" ] && [ -n "$R_BASE" ] || refuse "no-realpath" "cannot resolve the run paths (GNU realpath -m is needed)"
+LOGFILE="$R_RUN/guard/$WORKER_ID.log"
+
+mapfile -t P_INPUTS < <(pitems inputs)
+mapfile -t P_STUBS < <(pitems stubs)
+
+under_run() { case "$1" in "$R_RUN/"*) return 0 ;; esac; return 1; }
+in_listed() { # a file the pointer lists: prompt, inputs, stubs
+    local p="$1" item r
+    for item in "$P_PROMPT" ${P_INPUTS[@]+"${P_INPUTS[@]}"} ${P_STUBS[@]+"${P_STUBS[@]}"}; do
+        case "$item" in /*) r="$(resolve "$item")" ;; *) r="$(resolve "$R_RUN/$item")" ;; esac
+        [ "$r" = "$p" ] && return 0
+    done
+    return 1
+}
+in_skill_dirs() {
+    case "$1" in "$R_BASE/templates" | "$R_BASE/templates/"* | "$R_BASE/data" | "$R_BASE/data/"*) return 0 ;; esac
+    return 1
+}
+in_allowlist() { in_listed "$1" || in_skill_dirs "$1"; }
+
+# A Grep over a folder, in every output mode, is refused when the folder holds a secret-named file, a credential folder or a
+# link whose final target leaves the allowlist.
+check_tree_for_secrets() {
+    local hit rc g d target targets
+    local -a names=() dnames=()
+    for g in "${SECRET_GLOBS[@]}"; do
+        names+=(-o -iname "$g")
+    done
+    for d in "${SECRET_DIRS[@]}"; do
+        case "$d" in
+            */*) dnames+=(-o -ipath "*/$d") ;;
+            *) dnames+=(-o -iname "$d") ;;
+        esac
+    done
+    for d in "${EXCLUDED_DIRS[@]}"; do
+        dnames+=(-o -iname "$d")
+    done
+    hit="$(timeout 10 find "$1" \( \( \( -type f -o -type l \) \( -false "${names[@]}" \) \) -o \
+        \( \( -type d -o -type l \) \( -false "${dnames[@]}" \) \) \) -print -quit 2>/dev/null)"
+    rc=$?
+    if [ -n "$hit" ]; then
+        refuse "secret-in-tree" "$TOOL over $1 would reach $hit (a secret name or a credential folder); name a narrower folder"
+    fi
+    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not scan $1 for secret-named files (exit $rc); name a narrower folder"
+    targets="$(timeout 10 find "$1" -type l -exec realpath -m -- {} + 2>/dev/null)"
+    rc=$?
+    [ "$rc" -eq 0 ] || refuse "secret-scan-failed" "could not resolve the links under $1 (exit $rc); name a narrower folder"
+    while IFS= read -r target; do
+        [ -n "$target" ] || continue
+        if ! in_allowlist "$target"; then
+            refuse "link-outside-allowlist" "$TOOL over $1 would follow a link to $target, outside the files the pointer lists and the skill's templates and data"
+        fi
+        if secret_name "$target" || secret_dir "$target"; then
+            refuse "secret-in-tree" "$TOOL over $1 would follow a link to $target (a secret name or a credential folder)"
+        fi
+    done <<<"$targets"
+}
+
+# The pointer folder is the guard's working state: never readable by a worker.
+case "$RESOLVED" in
+    "$R_POINTER_DIR" | "$R_POINTER_DIR/"*) refuse "pointer-folder" "the pointer folder is the guard's own state and is not readable" ;;
+esac
+
+if [ "$TOOL" = "Edit" ]; then
+    # only one of the worker's own stubs: listed, existing, inside the run folder, still `Status: incomplete`
+    own=0
+    for item in ${P_STUBS[@]+"${P_STUBS[@]}"}; do
+        case "$item" in /*) r="$(resolve "$item")" ;; *) r="$(resolve "$R_RUN/$item")" ;; esac
+        if [ "$r" = "$RESOLVED" ]; then
+            own=1
+            break
+        fi
+    done
+    [ "$own" -eq 1 ] || refuse "edit-not-own-stub" "Edit may only change this worker's own stub files, not $RAW"
+    under_run "$RESOLVED" || refuse "stub-outside-run" "the stub $RAW resolves outside the run folder"
+    [ -f "$RESOLVED" ] || refuse "stub-missing" "the stub $RAW does not exist: a worker creates no file"
+    first=""
+    IFS= read -r first <"$RESOLVED" 2>/dev/null || true
+    [ "$first" = "Status: incomplete" ] || refuse "stub-not-incomplete" "the first line of $RAW is not 'Status: incomplete', so it may no longer be edited"
+    allow
+fi
+
+# Read, Grep, Glob
+if in_listed "$RESOLVED"; then
+    allow
+fi
+if in_skill_dirs "$RESOLVED"; then
+    if [ "$TOOL" = "Grep" ] && [ -d "$RESOLVED" ]; then
+        check_tree_for_secrets "$RESOLVED"
+    fi
+    allow
+fi
+refuse "outside-allowlist" "$RAW resolves to $RESOLVED, outside the files the pointer lists and the skill's templates and data"
diff --git a/tests/cli/test_install_hooks.py b/tests/cli/test_install_hooks.py
index 2e033854a..831fc1293 100644
--- a/tests/cli/test_install_hooks.py
+++ b/tests/cli/test_install_hooks.py
@@ -106,6 +106,7 @@ def fake_source_hooks(tmp_path, monkeypatch):
         "launch-level-pre-push.sh",
         "run-ledger-record.sh",
         "estimate-agent-guard.sh",
+        "iterplan-worker-guard.sh",
         "worker-stop-guard.sh",
     ]:
         (scripts_pkg / name).write_text("#!/usr/bin/env bash\nexit 0\n")
diff --git a/tests/hooks/test_iterplan_guard_lists.py b/tests/hooks/test_iterplan_guard_lists.py
new file mode 100644
index 000000000..cc5ae27ac
--- /dev/null
+++ b/tests/hooks/test_iterplan_guard_lists.py
@@ -0,0 +1,45 @@
+"""The secret-name and folder lists of iterplan-worker-guard.sh are a copy of the estimator guard's (design section 8, D25).
+
+The block that defines SECRET_GLOBS, EXCLUDED_DIRS and SECRET_DIRS (from `SECRET_GLOBS=(` to the `done` that closes the
+`credentials` and `secrets` loop) is compared as text. The estimator guard and its tests stay unchanged; a copy of the new
+guard with one entry removed fails the comparison.
+"""
+
+from __future__ import annotations
+
+from pathlib import Path
+
+HOOKS = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "hooks" / "scripts"
+ESTIMATOR = HOOKS / "estimate-agent-guard.sh"
+WORKER = HOOKS / "iterplan-worker-guard.sh"
+
+
+def lists_block(text: str) -> str:
+    start = text.find("SECRET_GLOBS=(")
+    loop = text.find("for _base in credentials secrets; do", max(start, 0))
+    if start < 0 or loop < 0:  # a copy that lost its list or its loop has no block to compare: it cannot equal the estimator's
+        return "<no block>"
+    end = text.index("\ndone\n", loop) + len("\ndone")
+    return text[start:end]
+
+
+def test_the_two_guards_carry_the_same_lists_as_text():
+    est, new = lists_block(ESTIMATOR.read_text()), lists_block(WORKER.read_text())
+    assert est == new
+    for name in ("SECRET_GLOBS=(", "EXCLUDED_DIRS=(", "SECRET_DIRS=(", "for _base in credentials secrets"):
+        assert name in new
+
+
+def test_a_copy_with_one_entry_removed_fails_the_comparison():
+    est = lists_block(ESTIMATOR.read_text())
+    original = WORKER.read_text()
+    for entry in ("'*.pem'", "'.npmrc'", ".kube", ".git", "'auth.json'", "credentials secrets"):
+        assert entry in original, entry
+        broken = original.replace(entry, "", 1)
+        assert lists_block(broken) != est, entry
+
+
+def test_the_block_is_not_empty_and_both_guards_use_it_in_the_name_scan():
+    text = WORKER.read_text()
+    assert len(lists_block(text).splitlines()) > 15
+    assert text.count('"${SECRET_GLOBS[@]}"') == 2  # secret_name and the folder scan, as in the estimator guard
diff --git a/tests/hooks/test_iterplan_worker_guard.py b/tests/hooks/test_iterplan_worker_guard.py
new file mode 100644
index 000000000..ab0396bf2
--- /dev/null
+++ b/tests/hooks/test_iterplan_worker_guard.py
@@ -0,0 +1,281 @@
+"""Behavioral tests for iterplan-worker-guard.sh, the PreToolUse(Read|Grep|Glob|Edit) guard of the `iterplan-worker` agent.
+
+Each case runs the real script with a JSON payload on stdin, like tests/hooks/test_estimate_agent_guard.py, against a fixture
+run folder, a fixture skill folder and pointer files under a fixture HOME (the guard finds its pointers in
+`$HOME/.local/state/superclaude/iteration-plan/pointers/`). Every refusal sits beside a passing case.
+"""
+
+from __future__ import annotations
+
+import json
+import os
+import shutil
+import subprocess
+from pathlib import Path
+
+import pytest
+
+HOOK = Path(__file__).resolve().parents[2] / "src" / "superclaude" / "hooks" / "scripts" / "iterplan-worker-guard.sh"
+BASH = shutil.which("bash") or "/bin/bash"
+RUN_ID = "iteration-4-20261212-0600"
+STUB = "Status: incomplete\n# a stub\n{{RF_PLACEHOLDER:body}}\n"
+
+
+class Box:
+    def __init__(self, base: Path):
+        self.base = base
+        self.home = base / "home"
+        self.pointers = self.home / ".local" / "state" / "superclaude" / "iteration-plan" / "pointers"
+        self.run = base / "runs" / RUN_ID
+        self.skill = base / "skill"
+        self.outside = base / "outside"
+        for d in (self.pointers, self.run / "guard", self.run / "cards", self.run / "inputs", self.run / "prompts",
+                  self.skill / "templates", self.skill / "data", self.skill / "scripts" / "lib", self.outside):
+            d.mkdir(parents=True, exist_ok=True)
+        for rel in ("cards/batch-01.md", "cards/batch-02.md"):
+            (self.run / rel).write_text(STUB)
+        (self.run / "cards" / "done.md").write_text("Status: complete\n# finished\n")
+        (self.run / "inputs" / "WEB-12.md").write_text("# issue\n")
+        (self.run / "inputs" / "WEB-13.md").write_text("# another worker's input\n")
+        (self.run / "inputs" / ".env").write_text("TOKEN=1\n")
+        (self.run / "prompts" / "p1.md").write_text("prompt one\n")
+        (self.run / "prompts" / "p2.md").write_text("prompt two\n")
+        (self.run / "config.lock.json").write_text("{}\n")
+        (self.run / "record.md").write_text("Status: incomplete\n")
+        (self.skill / "templates" / "card-file.md").write_text("template\n")
+        (self.skill / "data" / "vocabulary.json").write_text("{}\n")
+        (self.skill / "scripts" / "lib" / "gh.py").write_text("x = 1\n")
+        (self.base / "team.json").write_text("{}\n")
+        (self.outside / "other.md").write_text("Status: incomplete\n")
+        (self.run / "cards" / "link.md").symlink_to(self.outside / "other.md")
+        (self.run / "cards" / "batch-03.md").symlink_to(self.outside / "other.md")
+        self.pointer("w1", "prompts/p1.md", ["inputs/WEB-12.md", "inputs/.env"], ["cards/batch-01.md", "cards/done.md", "cards/missing.md"])
+        self.pointer("w2", "prompts/p2.md", ["inputs/WEB-13.md"], ["cards/batch-02.md", "cards/batch-03.md"])
+
+    def pointer(self, worker, prompt, inputs, stubs, **changes):
+        body = {"run_id": RUN_ID, "worker_id": worker, "wave": 2, "run_dir": str(self.run), "prompt": prompt,
+                "inputs": inputs, "stubs": stubs, "skill_base": str(self.skill)}
+        body.update(changes)
+        (self.pointers / f"{RUN_ID}-{worker}.json").write_text(json.dumps(body))
+
+    def call(self, tool, tool_input, agent="A1", home=None, path=None, stdin=None, drop_agent=False):
+        payload = {"hook_event_name": "PreToolUse", "tool_name": tool, "tool_input": tool_input, "cwd": str(self.base)}
+        if agent is not None and not drop_agent:
+            payload["agent_id"] = agent
+        env = os.environ.copy()
+        env["HOME"] = str(home if home is not None else self.home)
+        if path is not None:
+            env["PATH"] = path
+        data = stdin if stdin is not None else json.dumps(payload).encode()
+        return subprocess.run([BASH, str(HOOK)], input=data, capture_output=True, env=env, timeout=20)
+
+    def bind(self, agent="A1", prompt="prompts/p1.md"):
+        res = self.call("Read", {"file_path": str(self.run / prompt)}, agent=agent)
+        assert res.returncode == 0, res.stderr.decode()
+
+    def log(self, worker="w1"):
+        p = self.run / "guard" / f"{worker}.log"
+        return p.read_text().splitlines() if p.exists() else []
+
+
+@pytest.fixture
+def box(tmp_path):
+    return Box(tmp_path)
+
+
+def allowed(res):
+    assert res.returncode == 0, res.stderr.decode()
+    assert res.stderr == b""
+
+
+def refused(res, rule):
+    assert res.returncode == 2, (res.returncode, res.stderr.decode())
+    lines = res.stderr.decode().splitlines()
+    assert len(lines) == 1 and lines[0].startswith(f"ITERPLAN WORKER GUARD BLOCK ({rule})"), lines
+
+
+# ---------------------------------------------------------------- Edit: only the worker's own, existing, incomplete stub
+def test_edit_of_the_workers_own_stub_passes_and_every_other_edit_is_refused(box):
+    box.bind()
+    own = str(box.run / "cards" / "batch-01.md")
+    allowed(box.call("Edit", {"file_path": own, "old_string": "a", "new_string": "b"}))
+    refused(box.call("Edit", {"file_path": str(box.skill / "scripts" / "lib" / "gh.py")}), "edit-not-own-stub")
+    refused(box.call("Edit", {"file_path": str(box.base / "team.json")}), "edit-not-own-stub")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-02.md")}), "edit-not-own-stub")   # another worker's stub
+    refused(box.call("Edit", {"file_path": str(box.run / "config.lock.json")}), "edit-not-own-stub")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / ".." / "cards" / "batch-01.md")}), "path-dotdot")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "link.md")}), "edit-not-own-stub")    # a symlink leaving the run folder
+
+
+def test_a_listed_stub_that_is_itself_a_symlink_out_of_the_run_folder_is_refused(box):
+    box.bind("A2", "prompts/p2.md")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-03.md")}, agent="A2"), "stub-outside-run")
+    allowed(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-02.md")}, agent="A2"))
+
+
+def test_edit_needs_an_existing_stub_whose_first_line_is_status_incomplete(box):
+    box.bind()
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "done.md")}), "stub-not-incomplete")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "missing.md")}), "stub-missing")
+    allowed(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}))
+    (box.run / "cards" / "batch-01.md").write_text("Status: complete\n")
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}), "stub-not-incomplete")
+
+
+# ---------------------------------------------------------------- the pointer and the binding
+def test_a_missing_pointer_refuses_every_call(box, tmp_path):
+    bare = tmp_path / "bare-home"
+    bare.mkdir()
+    for tool, tin in (("Read", {"file_path": str(box.run / "prompts" / "p1.md")}), ("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}),
+                      ("Grep", {"pattern": "x", "path": str(box.skill / "data")}), ("Glob", {"pattern": "*", "path": str(box.skill / "data")})):
+        refused(box.call(tool, tin, home=bare), "no-pointer")
+    shutil.rmtree(box.pointers)
+    box.pointers.mkdir()                                       # an empty pointer folder: no prompt names the file either
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}), "first-call-not-prompt")
+    assert not list(box.pointers.glob("*.binding"))
+
+
+def test_the_first_call_must_be_a_read_of_the_prompt_file(box):
+    refused(box.call("Grep", {"pattern": "x", "path": str(box.run / "inputs" / "WEB-12.md")}), "first-call-not-prompt")
+    refused(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")}), "first-call-not-prompt")   # listed, but not the prompt
+    refused(box.call("Edit", {"file_path": str(box.run / "cards" / "batch-01.md")}), "first-call-not-prompt")
+    assert not list(box.pointers.glob("*.binding"))
+    allowed(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}))
+    assert (box.pointers / f"{RUN_ID}-w1.binding").read_text().strip() == "A1"
+    allowed(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")}))                        # now bound: its inputs read
+
+
+def test_a_second_agent_cannot_bind_to_a_bound_pointer_but_binds_to_its_own(box):
+    box.bind("A1")
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, agent="A2"), "bound-to-other")
+    allowed(box.call("Read", {"file_path": str(box.run / "prompts" / "p2.md")}, agent="A2"))
+    assert (box.pointers / f"{RUN_ID}-w2.binding").read_text().strip() == "A2"
+    # each reads only its own files
+    refused(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-13.md")}, agent="A1"), "outside-allowlist")
+    allowed(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-13.md")}, agent="A2"))
+
+
+def test_two_pointers_naming_one_prompt_file_are_refused(box):
+    box.pointer("w3", "prompts/p1.md", [], ["cards/batch-02.md"])
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}), "prompt-ambiguous")
+    assert not list(box.pointers.glob("*.binding"))
+    allowed(box.call("Read", {"file_path": str(box.run / "prompts" / "p2.md")}, agent="A2"))                # the unshared prompt binds
+
+
+def test_a_call_without_an_agent_id_is_refused(box):
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, drop_agent=True), "no-agent-id")
+
+
+def test_a_malformed_pointer_is_refused(box):
+    box.pointer("w1", "prompts/p1.md", [], ["cards/batch-01.md"], skill_base="")
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}), "bad-pointer")
+    (box.pointers / f"{RUN_ID}-w1.binding").unlink()                 # the first call bound before the pointer was judged
+    box.pointer("w1", "prompts/p1.md", [], ["cards/batch-01.md"], worker_id="../evil")
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}), "bad-pointer")
+
+
+# ---------------------------------------------------------------- Read, Grep, Glob
+def test_read_is_limited_to_the_listed_files_and_the_skills_templates_and_data(box):
+    box.bind()
+    for ok in (box.run / "prompts" / "p1.md", box.run / "inputs" / "WEB-12.md", box.run / "cards" / "batch-01.md",
+               box.skill / "templates" / "card-file.md", box.skill / "data" / "vocabulary.json"):
+        allowed(box.call("Read", {"file_path": str(ok)}))
+    for no in (box.run / "config.lock.json", box.run / "record.md", box.run / "inputs" / "WEB-13.md", box.run / "cards" / "batch-02.md",
+               box.skill / "scripts" / "lib" / "gh.py", box.base / "team.json"):
+        refused(box.call("Read", {"file_path": str(no)}), "outside-allowlist")
+
+
+def test_the_pointer_folder_is_never_readable(box):
+    box.bind()
+    refused(box.call("Read", {"file_path": str(box.pointers / f"{RUN_ID}-w1.json")}), "pointer-folder")
+    refused(box.call("Read", {"file_path": str(box.pointers / f"{RUN_ID}-w1.binding")}), "pointer-folder")
+    refused(box.call("Grep", {"pattern": "x", "path": str(box.pointers)}), "pointer-folder")
+
+
+def test_a_secret_named_file_is_refused_even_when_listed(box):
+    box.bind()
+    refused(box.call("Read", {"file_path": str(box.run / "inputs" / ".env")}), "secret-name")
+    (box.skill / "data" / "id_rsa").write_text("key\n")
+    refused(box.call("Read", {"file_path": str(box.skill / "data" / "id_rsa")}), "secret-name")
+    (box.skill / "data" / ".aws").mkdir()
+    (box.skill / "data" / ".aws" / "config").write_text("x\n")
+    refused(box.call("Read", {"file_path": str(box.skill / "data" / ".aws" / "config")}), "secret-dir")
+    allowed(box.call("Read", {"file_path": str(box.skill / "data" / "vocabulary.json")}))
+
+
+def test_grep_and_glob_need_a_path_and_a_safe_pattern(box):
+    box.bind()
+    refused(box.call("Grep", {"pattern": "x"}), "no-path")
+    refused(box.call("Grep", {"pattern": "x", "path": ""}), "no-path")
+    refused(box.call("Glob", {"pattern": "*"}), "no-path")
+    allowed(box.call("Grep", {"pattern": "x", "path": str(box.run / "inputs" / "WEB-12.md")}))
+    allowed(box.call("Grep", {"pattern": "x", "path": str(box.skill / "data")}))
+    allowed(box.call("Glob", {"pattern": "*.json", "path": str(box.skill / "data")}))
+    refused(box.call("Grep", {"pattern": "a..b", "path": str(box.skill / "data")}), "pattern-dotdot")
+    refused(box.call("Glob", {"pattern": "../*", "path": str(box.skill / "data")}), "pattern-dotdot")
+    refused(box.call("Glob", {"pattern": "/etc/*", "path": str(box.skill / "data")}), "glob-pattern-absolute")
+    refused(box.call("Grep", {"pattern": "x", "path": "~/.ssh"}), "tilde-path")
+    refused(box.call("Grep", {"pattern": "x", "path": str(box.run)}), "outside-allowlist")                 # the run folder is not a folder to search
+    refused(box.call("Glob", {"pattern": "*", "path": str(box.run / "inputs")}), "outside-allowlist")
+
+
+def test_a_grep_over_a_skill_folder_is_scanned_for_secrets_and_outside_links(box):
+    box.bind()
+    allowed(box.call("Grep", {"pattern": "x", "path": str(box.skill / "templates")}))
+    (box.skill / "templates" / ".env").write_text("TOKEN=1\n")
+    refused(box.call("Grep", {"pattern": "x", "path": str(box.skill / "templates"), "output_mode": "count"}), "secret-in-tree")
+    (box.skill / "templates" / ".env").unlink()
+    (box.skill / "templates" / "leak.md").symlink_to(box.outside / "other.md")
+    refused(box.call("Grep", {"pattern": "x", "path": str(box.skill / "templates")}), "link-outside-allowlist")
+
+
+# ---------------------------------------------------------------- the decision log
+def test_every_decision_after_the_pointer_is_known_is_logged_with_the_agent(box):
+    box.bind()
+    box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")})
+    box.call("Edit", {"file_path": str(box.run / "config.lock.json")})
+    log = box.log("w1")
+    assert len(log) == 3
+    assert " Read allow " in log[0] and log[0].endswith("ok agent=A1")
+    assert " Edit deny " in log[2] and "edit-not-own-stub agent=A1" in log[2]
+    assert box.log("w2") == []
+    # refusals before any pointer is known write no log
+    fresh = Box(box.base / "fresh")
+    fresh.call("Read", {"file_path": str(fresh.run / "inputs" / "WEB-12.md")})
+    assert fresh.log("w1") == [] and fresh.log("w2") == []
+
+
+def test_a_log_that_cannot_be_written_never_changes_the_decision(box):
+    box.bind()
+    shutil.rmtree(box.run / "guard")
+    allowed(box.call("Read", {"file_path": str(box.run / "inputs" / "WEB-12.md")}))
+    refused(box.call("Read", {"file_path": str(box.run / "record.md")}), "outside-allowlist")
+
+
+# ---------------------------------------------------------------- fail closed, fail open
+def test_a_missing_tool_fails_closed(box, tmp_path):
+    empty = tmp_path / "empty-bin"
+    empty.mkdir()
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(empty)), "jq-missing")
+    only_jq = tmp_path / "jq-bin"
+    only_jq.mkdir()
+    (only_jq / "jq").symlink_to(shutil.which("jq"))
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(only_jq)), "realpath-missing")
+    for name in ("realpath",):
+        (only_jq / name).symlink_to(shutil.which(name))
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, path=str(only_jq)), "find-missing")
+
+
+def test_bad_input_and_unwatched_tools(box):
+    allowed(box.call("Read", {}, stdin=b""))                                      # no input: no call to judge
+    refused(box.call("Read", {}, stdin=b"not json"), "bad-input")
+    refused(box.call("Read", {}, stdin=json.dumps({"tool_input": {}}).encode()), "bad-input")
+    allowed(box.call("Write", {"file_path": str(box.run / "x.md")}))              # not a tool of this guard
+    allowed(box.call("Bash", {"command": "ls"}))
+    refused(box.call("Read", {"file_path": str(box.run / "prompts" / "p1.md")}, home=box.base / "a-home-without-pointers"), "no-pointer")
+
+
+def test_hook_file_is_executable_and_the_lists_block_is_present():
+    assert os.access(HOOK, os.X_OK)
+    text = HOOK.read_text()
+    assert text.count("SECRET_GLOBS=(") == 1 and "EXCLUDED_DIRS=(" in text and "SECRET_DIRS=(" in text


Codegraph context
index_state: fresh; checked_at: see codegraph.md; worktree_root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1; projectPath: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i1
Call codegraph only when index_state: fresh, never to widen scope.
Q2b: Grep and Read floor used for dependents; none listed beyond the diff unless named in the task text.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
