#!/usr/bin/env bash
# Checked git calls for the retry and undo steps of /sc:implement (refs/retry.md,
# "Checked git calls"). A call uses only a repository this file has checked itself,
# never one that git finds on its own, and reads none of that repository's settings.
# Only the argument forms the skill and its refs use are run.
#
#   sc_top <path>                  print the top folder of the checkout holding <path>
#   sc_dev <top>                   0: <top>/.dev is a repository of its own; 1: it is
#                                  not; 2: it holds git files that are neither (refused)
#   sc_git <top> .|.dev <args>...  run one git command on that work tree
#   sc_retry_revert                run the revert block of refs/retry.md
#
# Run it, so that it runs under bash whatever the caller's shell is:
#   bash checked_git.sh sc_top|sc_dev|sc_git|sc_retry_revert <args>...
# A first word that is none of these is the <top> of sc_git.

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
    { [ -e "$dev/HEAD" ] || [ -L "$dev/HEAD" ]; } &&
      { [ -e "$dev/objects" ] || [ -L "$dev/objects" ] || [ -e "$dev/commondir" ] || [ -L "$dev/commondir" ]; } ||
      return 1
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

# true when the arguments are a form the skill or its refs use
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
    hash-object) [ "$#" = 3 ] && [ "$2" = -- ] ;; # never a write (-w)
    check-ignore) [ "$#" = 5 ] && [ "$2 $3 $4" = "-q --no-index --" ] ;;
    ls-tree)
      if [ "$#" = 3 ]; then [ "$2" = -r ] && [[ $3 =~ $hex ]]; return; fi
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
        --quiet | "--no-renames --patch-with-stat") [ "$#" -ge 3 ] && [ "$3" = -- ] && _sc_literal "${@:4}" ;;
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

# true when GIT_INDEX_FILE is a temporary index for checkout $1, work tree $2: outside the
# checkout and the git folders, and not there yet or made here (marked by an empty <index>.sc)
_sc_temp_index() {
  local path=${GIT_INDEX_FILE-} folder top work own common
  [ -n "$path" ] || return 1
  [[ $path == /* ]] || path=$2/$path
  [ ! -L "$path" ] && [ ! -L "$path.sc" ] || return 1
  folder=$(unset CDPATH; cd -P -- "${path%/*}/" 2>/dev/null && pwd) || return 1
  top=$(unset CDPATH; cd -P -- "$1" 2>/dev/null && pwd) || return 1
  case $folder/ in "$top"/*) return 1 ;; esac
  for work in "$1" "$1/.dev"; do
    _sc_repo "$work" || continue
    case $folder/ in "$own"/* | "$common"/*) return 1 ;; esac
  done
  if [ -f "$path.sc" ] && [ ! -s "$path.sc" ]; then
    [ ! -e "$path" ] || { [ -f "$path" ] && [ "$(head -c 4 -- "$path")" = DIRC ]; }
  else
    [ ! -e "$path" ] && (set -C; : >"$path.sc") 2>/dev/null
  fi
}

# fill the private folder $priv from $own and $common (the caller's locals); every step
# must succeed, since git would go on without a missing link or setting
_sc_private() {
  local name shared
  mkdir -p -- "$common/lfs" &&
    printf '[core]\n\trepositoryformatversion = 0\n\tbare = false\n' >"$priv/config" &&
    cp -- "$own/HEAD" "$priv/HEAD" || return 1
  for name in objects refs packed-refs info logs shallow lfs; do
    [ ! -e "$common/$name" ] || ln -s -- "$common/$name" "$priv/$name" || return 1
  done
  # a split index keeps a second file beside the index (find: the caller may set failglob)
  shared=$(find "$own" -maxdepth 1 -name 'sharedindex.*') || return 1
  while [ -n "$shared" ]; do
    name=${shared%%$'\n'*}
    shared=${shared:${#name}}
    shared=${shared#$'\n'}
    ln -s -- "$name" "$priv/" || return 1
  done
}

# run the git command "$@" in a fixed locale. git only warns, or just names the path, and
# can still exit 0 when it cannot read a folder, a tracked file, an ignore or attribute
# file or a ref: that is a failure here. Its other warnings are not, and neither is the one
# for an ignore or attribute file it does not follow (a link): that changes nothing.
_sc_read() {
  local rc=0 seen=0
  : >"$priv/sc-err" || return 128
  LC_ALL=C "$@" 2>"$priv/sc-err" || rc=$?
  cat -- "$priv/sc-err" >&2 || return 128
  LC_ALL=C sed "/^warning: unable to access '.*': Too many levels of symbolic links\$/d" "$priv/sc-err" >"$priv/sc-err.kept" || return 128
  LC_ALL=C grep -qE '^warning: (could not open directory|unable to access|ignoring broken ref) |: (Permission denied|Operation not permitted|Input/output error)$' "$priv/sc-err.kept" || seen=$?
  # 1: no such message; 0: one is there; anything else: the check itself failed
  [ "$seen" = 1 ] || { echo "sc_git: failed: something could not be read" >&2; return 128; }
  return "$rc"
}

sc_git() {
  local top=$1 which=$2 root own common priv name rc index
  shift 2
  case $which in
    .) root=$top ;;
    .dev) sc_dev "$top" || return 2; root=$top/.dev ;;
    *) echo "sc_git: refused: $which" >&2; return 2 ;;
  esac
  _sc_allowed "$@" || { echo "sc_git: refused: $*" >&2; return 2; }
  case $1 in
    read-tree | add | write-tree)
      _sc_temp_index "$top" "$root" || { echo "sc_git: refused: $1 needs a temporary index" >&2; return 2; }
      ;;
    update-ref) set -- update-ref --no-deref "${@:2}" ;; # the named ref itself
    diff)
      [ "${!#}" != -- ] || return 0 # no paths: an empty diff, never a diff of everything
      # only the review diff names a submodule's changed commit, read from the two trees;
      # the short form and this option (over .gitmodules) keep git out of the submodule
      local ignore=all
      [ "$3" != --patch-with-stat ] || ignore=none
      set -- diff --no-ext-diff --no-textconv --submodule=short "--ignore-submodules=$ignore" "${@:2}"
      ;;
  esac
  _sc_repo "$root" || { echo "sc_git: refused: no checked repository at $root" >&2; return 2; }
  # only snapshots use the caller's (checked) index
  case $1 in read-tree | add | write-tree) index=$GIT_INDEX_FILE ;; *) index=$own/index ;; esac
  # A private git folder with its own settings file, linked to the repository's stored
  # data: no setting and no hook of the repository is read. lfs is linked so that a
  # filter the user installed keeps its files in the repository.
  priv=$(mktemp -d /tmp/sc-git.XXXXXXXX) || return 2
  _sc_private || {
    echo "sc_git: failed: the private git folder is incomplete" >&2
    rm -rf -- "$priv"
    return 2
  }
  (
    # none of the caller's GIT_ variables; HOME, PATH and XDG_CONFIG_HOME stay the user's
    IFS=$' \t\n'
    names=$(compgen -e) || { echo "sc_git: failed: compgen" >&2; exit 2; }
    for name in $names; do
      [[ $name != GIT_* ]] || unset "$name"
    done
    export GIT_DIR=$priv GIT_WORK_TREE=$root GIT_INDEX_FILE=$index
    # nothing is fetched and nothing asks for input
    export GIT_NO_LAZY_FETCH=1 GIT_ALLOW_PROTOCOL=none GIT_NO_REPLACE_OBJECTS=1 GIT_TERMINAL_PROMPT=0
    # how this disk treats names, as the repository records it: plain true or false only
    for name in ignorecase precomposeunicode filemode symlinks; do
      for file in "$common/config" "$own/config.worktree"; do
        rc=0
        value=$(_sc_read git config --file "$file" --type=bool --get "core.$name") || rc=$?
        [ "$rc" != 1 ] || continue # not set there
        { [ "$rc" = 0 ] && printf '\t%s = %s\n' "$name" "$value" >>"$priv/config"; } ||
          { echo "sc_git: failed: core.$name" >&2; exit 2; }
      done
    done
    cd -- "$root" || exit 2
    run=(_sc_read git --no-pager -c core.hooksPath=/dev/null -c core.fsmonitor=false -c core.editor=true
      -c core.sshCommand=false -c core.askPass= -c credential.helper= -c submodule.recurse=false
      -c gc.auto=0)
    if [ "$1" = add ]; then
      # record each submodule's commit here, so that the add does not look inside it; the
      # listing is read from a file, only once the command that wrote it has succeeded
      "${run[@]}" ls-files -s -z >"$priv/sc-list" || { echo "sc_git: failed: ls-files" >&2; exit 2; }
      while IFS= read -r -d '' rec; do
        [[ $rec == 160000\ * ]] || continue
        sha=${rec#* }
        sha=${sha%% *}
        sub=${rec#*$'\t'}
        # a submodule whose folder is gone, or is no folder now, is for the add to record
        [ -d "$root/$sub" ] && [ ! -L "$root/$sub" ] || continue
        # a folder that cannot be listed and entered is not one that was never downloaded
        [ -r "$root/$sub" ] && [ -x "$root/$sub" ] ||
          { echo "sc_git: failed: the submodule folder $sub cannot be read" >&2; exit 2; }
        # a checked-out submodule must give its commit: the old one never stands in for it
        if [ -e "$root/$sub/.git" ] || [ -L "$root/$sub/.git" ]; then
          sha=$(sc_git "$root/$sub" . rev-parse -q --verify HEAD) ||
            { echo "sc_git: failed: HEAD of $sub" >&2; exit 2; }
        fi
        "${run[@]}" update-index --cacheinfo "160000,$sha,$sub" &&
          "${run[@]}" update-index --skip-worktree -- "$sub" || exit 2
      done <"$priv/sc-list" || exit 2
    fi
    if [ "$1" = restore ]; then
      # from a tree the steps pinned, never from any other object
      src=${2#--source=}
      "${run[@]}" for-each-ref --format='%(objecttype) %(objectname)' refs/superclaude/ >"$priv/sc-list" ||
        { echo "sc_git: failed: for-each-ref" >&2; exit 2; }
      grep -qx "tree $src" "$priv/sc-list" ||
        { echo "sc_git: refused: $src is not a tree that a ref under refs/superclaude/ names" >&2; exit 2; }
      # one file of the source tree per path, with no ignored file or repository in its way
      for spec in "${@:5}"; do
        file=${spec#':(literal)'}
        [ "$("${run[@]}" cat-file -t "${2#--source=}:$file" 2>/dev/null)" = blob ] ||
          { echo "sc_git: refused: $spec is not one file of the source tree" >&2; exit 2; }
        if [ -d "$file" ] && [ ! -L "$file" ]; then
          held=$(find "./$file" -name .git -print -quit) && [ -z "$held" ] ||
            { echo "sc_git: refused: $spec is now a folder holding a git repository" >&2; exit 2; }
        fi
        way=$file
        while :; do
          if [ "$way" != "$file" ] && [ ! -L "$way" ] && { [ -e "$way/.git" ] || [ -L "$way/.git" ]; }; then
            echo "sc_git: refused: $spec is now inside a git repository of its own" >&2
            exit 2
          fi
          if { [ "$way" = "$file" ] && [ -d "$way" ] && [ ! -L "$way" ]; } ||
            { [ "$way" != "$file" ] && { [ -f "$way" ] || [ -L "$way" ]; }; }; then
            ignored=$("${run[@]}" ls-files --others --ignored --exclude-standard -- ":(literal)$way") ||
              { echo "sc_git: failed: ls-files" >&2; exit 2; }
            [ -z "$ignored" ] ||
              { echo "sc_git: refused: ignored files are in the way of $spec" >&2; exit 2; }
          fi
          [[ $way == */* ]] || break
          way=${way%/*}
        done
      done
    fi
    "${run[@]}" "$@"
  )
  rc=$?
  rm -rf -- "$priv"
  return "$rc"
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then
  case ${1-} in
    sc_top | sc_dev | sc_git) "$@" ;;
    sc_retry_revert) # read from refs/retry.md, so that the text run is the text reviewed
      block=$(awk '/^```bash$/ { on = 1; block = ""; next }
        /^```$/ { if (on && block ~ /sc_retry_revert\(\)/) printf "%s", block; on = 0; next }
        on { block = block $0 "\n" }' "$(dirname -- "$0")/../refs/retry.md") &&
        eval "$block" && declare -F sc_retry_revert >/dev/null || { echo UNBOUND; exit 3; }
      sc_retry_revert
      ;;
    *) sc_git "$@" ;;
  esac
fi
