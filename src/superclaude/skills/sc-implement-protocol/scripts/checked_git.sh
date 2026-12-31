#!/usr/bin/env bash
# Checked git calls for the retry and undo steps of /sc:implement (refs/retry.md,
# "Checked git calls"). A call uses only a repository this file has checked itself,
# never one that git finds on its own, and reads none of that repository's settings.
# Only the argument forms SKILL.md and refs/retry.md use are run.
#
#   sc_top <path>                  print the top folder of the checkout holding <path>
#   sc_dev <top>                   0: <top>/.dev is a repository of its own; 1: it is
#                                  not; 2: it holds git files that are neither (refused)
#   sc_git <top> .|.dev <args>...  run one git command on that work tree
#
# Source it, or run it: bash checked_git.sh <top> .|.dev <args>...

# set own (the work tree's git folder) and common (the folder holding objects and refs)
# from $1/.git alone: a folder, or a file with one "gitdir:" line
_sc_repo() {
  local dot=$1/.git line
  [ ! -L "$dot" ] || return 1
  if [ -d "$dot" ]; then
    [ ! -e "$dot/commondir" ] || return 1
    own=$(cd -P -- "$dot" && pwd) || return 1
    common=$own
  else
    [ -f "$dot" ] && IFS= read -r line <"$dot" && [[ $line == "gitdir: "?* ]] || return 1
    own=$(unset CDPATH; cd -P -- "$1" && cd -P -- "${line#gitdir: }" 2>/dev/null && pwd) || return 1
    common=$own
    if [ -f "$own/commondir" ]; then
      IFS= read -r line <"$own/commondir" || return 1
      common=$(unset CDPATH; cd -P -- "$own" && cd -P -- "$line" 2>/dev/null && pwd) || return 1
    fi
  fi
  [ -f "$own/HEAD" ] && [ -d "$common/objects" ] && [ -d "$common/refs" ]
}

sc_top() {
  local p=$1
  [[ $p == /* ]] || p=$PWD/$p
  p=${p%/.dev/*} # the records folder is never asked where the checkout is
  while [ -n "$p" ] && [ ! -e "$p/.git" ]; do p=${p%/*}; done
  [ -n "$p" ] && (cd -P -- "$p" && pwd)
}

sc_dev() {
  local dev=$1/.dev own common mine
  [ -d "$dev" ] && [ ! -L "$dev" ] || return 1
  if [ ! -e "$dev/.git" ] && [ ! -L "$dev/.git" ]; then
    # no .git entry: a plain folder, unless it holds a git folder's own files
    [ -e "$dev/HEAD" ] && { [ -e "$dev/objects" ] || [ -e "$dev/commondir" ]; } || return 1
  elif _sc_repo "$dev"; then
    [ -d "$dev/.git" ] && return 0
    mine=$own
    # a .git file must name a folder inside the checkout's own git data
    _sc_repo "$1" && [[ $mine == "$common"/* ]] && return 0
  fi
  echo "sc_dev: refused: $dev holds git files that are not its own repository" >&2
  return 2
}

_sc_literal() {
  local p
  for p in "$@"; do [[ $p == ':(literal)'* ]] || return 1; done
}

# true when the arguments are a form SKILL.md or refs/retry.md uses
_sc_allowed() {
  local hex='^[0-9a-f]{40}$' refs=refs/superclaude/ IFS=' '
  local -a options=()
  case ${1-} in
    rev-parse)
      case "$#:${*:2}" in
        2:HEAD | "4:--verify -q HEAD" | "4:-q --verify HEAD" | 2:--is-inside-work-tree) return 0 ;;
      esac
      [ "$#" = 2 ] && [[ $2 == "$refs"* ]]
      ;;
    read-tree) [ "$#" = 2 ] && [[ $2 == HEAD || $2 =~ $hex ]] ;;
    add) [ "$#" = 2 ] && [ "$2" = -A ] ;;
    write-tree) [ "$#" = 1 ] ;;
    update-ref)
      if [ "$#" = 3 ] && [ "$2" = -d ]; then
        [[ $3 == "$refs"* ]]
      else
        { [ "$#" = 3 ] || { [ "$#" = 4 ] && [ -z "$4" ]; }; } && [[ $2 == "$refs"* && $3 =~ $hex ]]
      fi
      ;;
    symbolic-ref) [ "$#" = 2 ] && [ "$2" = HEAD ] ;;
    show-ref) [ "$#" = 4 ] && [ "$2" = --verify ] && [[ $3 == --hash || $3 == -q ]] && [[ $4 == "$refs"* ]] ;;
    for-each-ref) [ "$#" = 3 ] && [ "$2" = "--format=%(refname)" ] && [[ $3 == "$refs"* ]] ;;
    cat-file) [ "$#" = 3 ] && { [[ $2 == -t && $3 =~ $hex ]] || [[ $2 == -e && $3 =~ ^[0-9a-f]{40}: ]]; } ;;
    ls-tree)
      [ "$#" = 4 ] || return 1
      if [ "$2" = -r ]; then
        [ "$3" = -z ] && [[ $4 == HEAD || $4 =~ $hex ]]
      else
        [[ $2 =~ $hex ]] && [ "$3" = -- ] && [ "$4" = .dev ]
      fi
      ;;
    diff) # two trees, with one of these option sets; paths only after --
      shift
      while [[ ${1-} == -* && $1 != -- ]]; do options+=("$1"); shift; done
      [[ ${1-} =~ $hex && ${2-} =~ $hex ]] || return 1
      case "${options[*]-}" in
        --name-only | "-z --no-renames --name-only") [ "$#" = 2 ] ;;
        --quiet | "--no-renames --patch-with-stat") [ "$#" -ge 4 ] && [ "$3" = -- ] && _sc_literal "${@:4}" ;;
        *) return 1 ;;
      esac
      ;;
    restore)
      [ "$#" -ge 5 ] && [[ $2 =~ ^--source=[0-9a-f]{40}$ ]] && [ "$3" = --worktree ] &&
        [ "$4" = -- ] && _sc_literal "${@:5}"
      ;;
    *) return 1 ;;
  esac
}

# true when GIT_INDEX_FILE is a temporary index for checkout $1, work tree $2: a path that
# is no link and is outside the git folders of the checkout and of its .dev
_sc_temp_index() {
  local path=${GIT_INDEX_FILE-} folder work own common
  [ -n "$path" ] || return 1
  [[ $path == /* ]] || path=$2/$path
  [ ! -L "$path" ] || return 1
  folder=$(unset CDPATH; cd -P -- "${path%/*}/" 2>/dev/null && pwd) || return 1
  for work in "$1" "$1/.dev"; do
    _sc_repo "$work" || continue
    case $folder/ in "$own"/* | "$common"/*) return 1 ;; esac
  done
}

sc_git() {
  local top=$1 which=$2 root own common priv name rc
  shift 2
  case $which in
    .) root=$top ;;
    .dev) sc_dev "$top" || return 2; root=$top/.dev ;;
    *) echo "sc_git: refused: $which" >&2; return 2 ;;
  esac
  _sc_allowed "$@" || { echo "sc_git: refused: $*" >&2; return 2; }
  case $1 in
    read-tree | add)
      _sc_temp_index "$top" "$root" || { echo "sc_git: refused: $1 needs a temporary index" >&2; return 2; }
      ;;
    update-ref) set -- update-ref --no-deref "${@:2}" ;; # the named ref itself
    diff) set -- diff --no-ext-diff --no-textconv --ignore-submodules=all "${@:2}" ;;
  esac
  _sc_repo "$root" || { echo "sc_git: refused: no checked repository at $root" >&2; return 2; }
  # A private git folder with its own settings file, linked to the repository's stored
  # data: no setting and no hook of the repository is read. lfs is linked so that a
  # filter the user installed keeps its files in the repository.
  priv=$(mktemp -d /tmp/sc-git.XXXXXXXX) || return 2
  mkdir -p -- "$common/lfs"
  printf '[core]\n\trepositoryformatversion = 0\n\tbare = false\n' >"$priv/config"
  cp -- "$own/HEAD" "$priv/HEAD"
  for name in objects refs packed-refs info logs shallow lfs; do
    [ ! -e "$common/$name" ] || ln -s -- "$common/$name" "$priv/$name"
  done
  # a split index keeps a second file beside the index (find: the caller may set failglob)
  find "$own" -maxdepth 1 -name 'sharedindex.*' -exec ln -s -- {} "$priv/" \;
  (
    unset GIT_COMMON_DIR GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_NAMESPACE
    export GIT_DIR=$priv GIT_WORK_TREE=$root GIT_INDEX_FILE=${GIT_INDEX_FILE:-$own/index}
    # nothing is fetched and nothing asks for input
    export GIT_NO_LAZY_FETCH=1 GIT_ALLOW_PROTOCOL=none GIT_NO_REPLACE_OBJECTS=1 GIT_TERMINAL_PROMPT=0
    cd -- "$root" || exit 2
    run=(git --no-pager -c core.hooksPath=/dev/null -c core.fsmonitor=false -c core.editor=true
      -c core.sshCommand=false -c core.askPass= -c credential.helper= -c submodule.recurse=false
      -c gc.auto=0)
    if [ "$1" = add ]; then
      # record each submodule's commit here, so that the add does not look inside it
      while IFS= read -r -d '' rec; do
        [[ $rec == 160000\ * ]] || continue
        sha=${rec#* }
        sha=${sha%% *}
        sub=${rec#*$'\t'}
        now=$(sc_git "$root/$sub" . rev-parse -q --verify HEAD 2>/dev/null) && sha=$now
        "${run[@]}" update-index --cacheinfo "160000,$sha,$sub" &&
          "${run[@]}" update-index --skip-worktree -- "$sub" || exit 2
      done < <("${run[@]}" ls-files -s -z)
    fi
    "${run[@]}" "$@"
  )
  rc=$?
  rm -rf -- "$priv"
  return "$rc"
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  sc_git "$@"
fi
