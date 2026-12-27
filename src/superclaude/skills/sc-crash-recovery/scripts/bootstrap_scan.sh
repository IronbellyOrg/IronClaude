#!/usr/bin/env bash
# bootstrap_scan.sh — fast read-only signal inventory for one project.
# Usage: bootstrap_scan.sh <project-path> [--since <1-99999>h|<1-99999>d]   (default 72h)
#
# Outputs JSON to stdout. No network, and nothing is written in the project: git is asked
# only through guarded_git.sh, which uses a private temporary folder that it removes.
# Designed to run in <2s so the orchestrator can decide which investigators to spawn.
# stderr: for each place that could not be read, the failing program's own message
# and one line "could not fully check: <place>"; the scan goes on and still exits 0.

set -euo pipefail
# In a language locale such as en_US.UTF-8, [0-9] also matches full-width and superscript digits.
export LC_ALL=C
# For every git call below. A partial copy of a repository fetches a missing object on
# demand, and its remote can name a program: fetch nothing. git status rewrites its index
# when a file was only touched and then runs the hook post-index-change: write nothing.
export GIT_NO_LAZY_FETCH=1 GIT_OPTIONAL_LOCKS=0

# JSON for NUL-ended strings on stdin: a list of strings, or with key names as arguments
# a list of objects, one per group of fields. -I: no code is loaded from the project folder.
to_json() {
  python3 -I -c '
import json, sys
keys = sys.argv[1:]
parts = sys.stdin.buffer.read().split(b"\0")
if parts[-1] == b"":
    parts.pop()
items = [part.decode("utf-8", "replace") for part in parts]
if keys:
    if len(items) % len(keys):
        sys.exit(1)
    items = [dict(zip(keys, items[i:i + len(keys)])) for i in range(0, len(items), len(keys))]
json.dump(items, sys.stdout)
' "$@"
}

# JSON for one string.
json_str() {
  local list
  list=$(printf '%s\0' "$1" | to_json) && list=${list#\[} && printf '%s' "${list%\]}"
}

PROJECT="${1:-$(pwd)}"
SINCE_HOURS=72
# Count, not emptiness: an empty second argument is refused like any other.
if (( $# >= 2 )); then
  RAW="${3:-72h}"
  # Only digits from this pattern reach arithmetic: any other text could run a command there.
  if [[ "$2" == "--since" && "$RAW" =~ ^0*([1-9][0-9]{0,4})([hd])$ ]]; then
    SINCE_HOURS="${BASH_REMATCH[1]}"
    [[ "${BASH_REMATCH[2]}" == d ]] && SINCE_HOURS=$(( SINCE_HOURS * 24 ))
  else
    echo "bootstrap_scan.sh: --since needs a whole number from 1 to 99999 followed by h or d, for example 72h" >&2
    exit 2
  fi
fi

if [[ ! -d "$PROJECT" ]]; then
  printf '{"error":"project path not found","path":%s}\n' "$(json_str "$PROJECT")" >&2
  exit 2
fi

# The guarded call beside this script, as an absolute path taken before the scan changes
# into the project: a file of that name in the project is never the one that runs.
case "${BASH_SOURCE[0]}" in
  /*) GUARDED="${BASH_SOURCE[0]}" ;;
  *) GUARDED="$PWD/${BASH_SOURCE[0]}" ;;
esac
GUARDED="${GUARDED%/*}/guarded_git.sh"

cd "$PROJECT"
ABS_PROJECT="$(pwd)"
PROJECT_NAME="$(basename "$ABS_PROJECT")"

# Session log folder under ~/.claude/projects/, by the launcher's rule: the physical path,
# every byte that is not an ASCII letter or digit replaced by '-' (bytes, because of LC_ALL=C).
# The sweep command (its _project_key function) replaces characters, not bytes, so for a
# path with a character outside ASCII the two build different names.
PHYSICAL_PROJECT="$(pwd -P)"
ENCODED_CWD="${PHYSICAL_PROJECT//[^a-zA-Z0-9]/-}"
SESSION_DIR="$HOME/.claude/projects/$ENCODED_CWD"

# Name on stderr a place that could not be read; the scan goes on.
could_not_check() {
  printf 'could not fully check: %s\n' "$1" >&2
}

# The functions below run inside $( ), where a failing pipeline does not end the script.
# Each reads the status of find from PIPESTATUS: when find failed, its own message is on
# stderr, the searched folder is named, what was found is kept and the scan goes on.
# A failed to_json makes the function return non-zero, which ends the scan at its assignment.

# Helper: print most-recent mtime in a tree as ISO-ish or nothing if none.
mtime_of() {
  local dir="$1" newest
  [[ -d "$dir" ]] || return 0
  newest=$(find "$dir" -type f -printf '%T@\n' | sort -n -r | sed -n '1p'; exit "${PIPESTATUS[0]}") \
    || could_not_check "$dir"
  [[ -z "$newest" ]] || date -u -d "@$newest" +"%Y-%m-%dT%H:%M:%SZ"
}

# One fixed character per file, so a file name with a line end counts once.
count_in() {
  local dir="$1" count
  [[ -d "$dir" ]] || { echo 0; return; }
  count=$(find "$dir" -type f -printf 'x' | wc -c; exit "${PIPESTATUS[0]}") \
    || could_not_check "$dir"
  echo "$count"
}

# Count markdown memory files (*.md) anywhere under a directory.
count_md_in() {
  local dir="$1" count
  [[ -d "$dir" ]] || { echo 0; return; }
  count=$(find "$dir" -type f -name '*.md' -printf 'x' | wc -c; exit "${PIPESTATUS[0]}") \
    || could_not_check "$dir"
  echo "$count"
}

# Find pipeline state files newer than SINCE_HOURS, anywhere under project: a JSON list, at most 20.
# Paths stay NUL-ended from find to to_json; sed reads all its input, so find never gets a closed pipe.
recent_files() {
  local pattern="$1" status
  find . -type f -name "$pattern" -mmin "-$(( SINCE_HOURS * 60 ))" -printf '%P\0' \
    | sed -z -n '1,20p' | to_json
  status=("${PIPESTATUS[@]}")
  (( status[0] == 0 )) || could_not_check "$ABS_PROJECT"
  (( status[1] == 0 && status[2] == 0 ))
}

# Of the NUL-ended session log paths on stdin (newest first), the first 3 that were started
# in one of the folders given as arguments: a JSON list. Two project paths that differ only
# by punctuation share one session folder, so the folder name alone does not tell whose log
# it is. The launch folder is the first "cwd" a record names within the first 200 lines; a
# log that names none is left out, and one that cannot be read is named on stderr.
own_sessions() {
  python3 -I -c '
import json, os, sys
wanted = {os.fsencode(arg) for arg in sys.argv[1:]}
def launch_folder(path):
    with open(path, "rb") as log:
        for number, line in enumerate(log):
            if number >= 200:
                break
            try:
                record = json.loads(line)
            except ValueError:
                continue
            if isinstance(record, dict) and isinstance(record.get("cwd"), str):
                return record["cwd"].encode("utf-8", "surrogatepass")
    return None
found = []
for path in sys.stdin.buffer.read().split(b"\0"):
    if not path:
        continue
    try:
        folder = launch_folder(path)
    except OSError:
        sys.stderr.buffer.write(b"could not fully check: " + path + b"\n")
        continue
    if folder in wanted:
        found.append(path.decode("utf-8", "replace"))
        if len(found) == 3:
            break
json.dump(found, sys.stdout)
' "$@"
}

# Recent claude session logs started in this project, last 3 by mtime: a JSON list of full paths.
recent_sessions() {
  local parent status
  if [[ ! -d "$SESSION_DIR" ]]; then
    # A parent folder that exists but cannot be entered hides the session logs: name it.
    for parent in "$HOME/.claude" "$HOME/.claude/projects"; do
      if [[ -d "$parent" && ! -x "$parent" ]]; then
        could_not_check "$parent"
      fi
    done
    printf '[]'
    return 0
  fi
  find "$SESSION_DIR" -maxdepth 1 -type f -name "*.jsonl" -printf '%T@ %p\0' \
    | sort -z -n -r | sed -z 's/^[^ ]* //' | own_sessions "$PHYSICAL_PROJECT" "$ABS_PROJECT"
  status=("${PIPESTATUS[@]}")
  (( status[0] == 0 )) || could_not_check "$SESSION_DIR"
  (( status[1] == 0 && status[2] == 0 && status[3] == 0 ))
}

# ask <question> [option ...]: one question to the guarded call about the project.
# ASK_OUT holds its stdout, ASK_STATUS its exit status, ASK_MESSAGE its stderr.
ask() {
  ASK_OUT='' ASK_STATUS=1 ASK_MESSAGE=''
  {
    IFS= read -r -d '' ASK_OUT
    IFS= read -r -d '' ASK_STATUS
    IFS= read -r -d '' ASK_MESSAGE
  } < <(
    {
      message=$(bash "$GUARDED" "$ABS_PROJECT" "$@" 2>&1 >&3) && status=0 || status=$?
      printf '\0%s\0%s\0' "$status" "$message"
    } 3>&1
  ) || true
  [[ "$ASK_STATUS" == 0 ]]
}

# Keep a failed question's own message on stderr and name the place.
ask_failed() {
  [[ -z "$ASK_MESSAGE" ]] || printf '%s\n' "$ASK_MESSAGE" >&2
  could_not_check "$1"
}

# Git state, if repo. git is started only by guarded_git.sh (see refs/git-guard.md): it
# finds the repository without git, refuses a repository it cannot check with a line
# "not checked: <reason>", and asks git through a private git folder, so that no setting
# stored in the scanned repository is loaded and no program named there can start. It
# enters no nested repository (a submodule), so a change inside one is not counted, and it
# refuses git status and git diff when a filter program may be set. The counts cover the
# scanned folder only (-- .).
git_state() {
  local dirty=0 unstaged="" untracked=0 last_commit="" unstaged_json last_commit_json
  local filter_line="guarded_git.sh: not checked: a git filter program may be set"
  # The answer is read from stdout alone, so a warning beside it does not hide a repository.
  if ! ask is-repo || [[ "$ASK_OUT" != true$'\n' ]]; then
    # "false" with status 0 is a folder outside any repository: nothing to name.
    [[ "$ASK_STATUS" == 0 && "$ASK_OUT" == false$'\n' ]] \
      || ask_failed "git repository check in $ABS_PROJECT"
    printf '{"is_repo":false}'
    return 0
  fi
  if ask status --porcelain -- .; then
    dirty=$(printf '%s' "$ASK_OUT" | wc -l)
    if ask diff --shortstat -- .; then
      unstaged=${ASK_OUT//$'\n'/}
    elif [[ "$ASK_STATUS" != 4 || "$ASK_MESSAGE" != *"$filter_line"* ]]; then
      ask_failed "git diff in $ABS_PROJECT"
    fi
  elif [[ "$ASK_STATUS" != 4 || "$ASK_MESSAGE" != *"$filter_line"* ]]; then
    # The question's own message stays on stderr; the added line says the count is not known.
    ask_failed "git status in $ABS_PROJECT"
    ask diff --shortstat -- . && unstaged=${ASK_OUT//$'\n'/}
    [[ "$ASK_STATUS" == 0 || ( "$ASK_STATUS" == 4 && "$ASK_MESSAGE" == *"$filter_line"* ) ]] \
      || ask_failed "git diff in $ABS_PROJECT"
  fi
  if [[ "$ASK_STATUS" == 4 && "$ASK_MESSAGE" == *"$filter_line"* ]]; then
    # A filter (filter.<name>.clean or .process) names a program that git status and git
    # diff would run for a changed file, so neither is asked. The words after the colon
    # tell the skill not to start its git investigator here.
    # shortcut: a filter set anywhere (git-lfs in the user's settings) skips both, also when
    # no file here uses it; upgrade to a check of the tracked paths' attributes if that hurts.
    dirty=0
    unstaged=""
    could_not_check "git status in $ABS_PROJECT: a git filter program may be set"
    could_not_check "git diff in $ABS_PROJECT: a git filter program may be set"
  fi
  if ask ls-files --others --exclude-standard; then
    untracked=$(printf '%s' "$ASK_OUT" | wc -l)
  else
    ask_failed "git untracked files in $ABS_PROJECT"
  fi
  if ask log -1 '--format=%ci %h %s'; then
    last_commit=${ASK_OUT%%$'\n'*}
  elif [[ "$ASK_MESSAGE" != *'does not have any commits yet'* ]]; then
    # No commits yet is normal, so that one stays silent.
    ask_failed "git last commit in $ABS_PROJECT"
  fi
  unstaged_json=$(json_str "$unstaged") || return 1
  last_commit_json=$(json_str "$last_commit") || return 1
  printf '{"is_repo":true,"dirty_files":%s,"untracked":%s,"unstaged":%s,"last_commit":%s}' \
    "$dirty" "$untracked" "$unstaged_json" "$last_commit_json"
}

# Print a small state file without white space; name it when it cannot be read.
read_exit_code() {
  tr -d '[:space:]' < "$1" || could_not_check "$1"
}

# Sprint state: for each .dev/releases/current/* with a manifest, summarize.
# One to_json call for all rows, so the number of python starts does not grow with the project.
sprints_state() {
  local base="$ABS_PROJECT/.dev/releases/current"
  [[ -d "$base" ]] || { echo "[]"; return; }
  local d name exit_code log_tail manifest_status state_sentinel
  for d in "$base"/*/; do
    [[ -d "$d" ]] || continue
    name=${d%/}
    name=${name##*/}
    exit_code=""
    # Reads .sprint-exitcode from .dev/sprint-state/<release-name>/ (post-FU-001)
    # with fallback to in-release path for legacy archives.
    state_sentinel="$ABS_PROJECT/.dev/sprint-state/$name/.sprint-exitcode"
    if [[ -f "$state_sentinel" ]]; then
      exit_code=$(read_exit_code "$state_sentinel")
    elif [[ -f "$d/.sprint-exitcode" ]]; then
      exit_code=$(read_exit_code "${d}.sprint-exitcode")
    fi
    log_tail=""
    if [[ -f "$d/execution-log.jsonl" ]]; then
      # Cut to 300 bytes first; to_json encodes afterwards (a cut character becomes U+FFFD).
      log_tail=$(tail -n 1 -- "${d}execution-log.jsonl" | tr -d '\000' | tr '\n' ' ' | cut -b1-300; exit "${PIPESTATUS[0]}") \
        || could_not_check "${d}execution-log.jsonl"
    fi
    manifest_status=""
    [[ -f "$d/manifest.json" ]] && manifest_status="present"
    printf '%s\0' "$name" "$exit_code" "$manifest_status" "$log_tail"
  done | to_json name exit_code manifest last_log_event
}

# MDTM task state.
task_state() {
  local todo_dir="$ABS_PROJECT/.dev/tasks/to-do"
  local done_dir="$ABS_PROJECT/.dev/tasks/done"
  local todo_count done_count status recent_todo_json="[]"
  todo_count=$(count_in "$todo_dir")
  done_count=$(count_in "$done_dir")
  # Relative path (the script has changed into the project): no program is built from the project path.
  # Only when the folder exists, so a project without it prints nothing on stderr.
  if [[ -d .dev/tasks/to-do ]]; then
    recent_todo_json=$(
      find .dev/tasks/to-do -maxdepth 2 -name "*.md" -mmin "-$(( SINCE_HOURS * 60 ))" -print0 \
        | sed -z -n '1,5p' | to_json
      status=("${PIPESTATUS[@]}")
      (( status[0] == 0 )) || could_not_check "$todo_dir"
      (( status[1] == 0 && status[2] == 0 ))
    ) || return 1
  fi
  printf '{"todo_count":%s,"done_count":%s,"recent_modified":%s}' \
    "$todo_count" "$done_count" "$recent_todo_json"
}

# Build JSON output. Every piece that uses to_json is assigned here: a failed helper ends the scan.
PROJECT_NAME_JSON=$(json_str "$PROJECT_NAME")
ABS_PROJECT_JSON=$(json_str "$ABS_PROJECT")
SESSION_DIR_JSON=$(json_str "$SESSION_DIR")
SESSIONS=$(recent_sessions)
GIT=$(git_state)
SPRINTS=$(sprints_state)
TASKS=$(task_state)
ROADMAP_STATES=$(recent_files ".roadmap-state.json")
MANIFESTS=$(recent_files "manifest.json")
EXEC_LOGS=$(recent_files "execution-log.jsonl")
# recent_files uses find -name so new state_dir paths (.dev/sprint-state/**/.sprint-exitcode) are picked up automatically post-FU-001
EXIT_CODES=$(recent_files ".sprint-exitcode")

cat <<JSON
{
  "project": $PROJECT_NAME_JSON,
  "path": $ABS_PROJECT_JSON,
  "since_hours": $SINCE_HOURS,
  "session_log_dir": $SESSION_DIR_JSON,
  "session_log_dir_exists": $([[ -d "$SESSION_DIR" ]] && echo true || echo false),
  "recent_sessions": $SESSIONS,
  "has_dev": $([[ -d "$ABS_PROJECT/.dev" ]] && echo true || echo false),
  "has_docs": $([[ -d "$ABS_PROJECT/docs" ]] && echo true || echo false),
  "has_memory": $([[ -d "$ABS_PROJECT/.superclaude/memory" ]] && echo true || echo false),
  "memory_count": $(count_md_in "$ABS_PROJECT/.superclaude/memory"),
  "git": $GIT,
  "sprints": $SPRINTS,
  "tasks": $TASKS,
  "recent_roadmap_states": $ROADMAP_STATES,
  "recent_manifests": $MANIFESTS,
  "recent_execution_logs": $EXEC_LOGS,
  "recent_exit_codes": $EXIT_CODES,
  "most_recent_mtimes": {
    "dev_releases_current": "$(mtime_of "$ABS_PROJECT/.dev/releases/current")",
    "dev_tasks_to_do":      "$(mtime_of "$ABS_PROJECT/.dev/tasks/to-do")",
    "dev_research":         "$(mtime_of "$ABS_PROJECT/.dev/research")",
    "docs":                 "$(mtime_of "$ABS_PROJECT/docs")",
    "claudedocs":           "$(mtime_of "$ABS_PROJECT/claudedocs")"
  }
}
JSON
