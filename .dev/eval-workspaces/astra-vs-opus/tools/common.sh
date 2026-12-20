#!/usr/bin/env bash
# common.sh: sourced by run-reviewer.sh, merge-run.sh, judge.sh, run-block.sh and smoke.sh.
# Env: AVO_W (workspace root; default: the folder above tools/), AVO_TMP (default /tmp), AVO_CLAUDE_BIN (test stub),
#      AVO_REPO (git repo used for `git archive`; default: the repo that holds this file), AVO_REPO_ARCHIVE_REF (default: the pilot sha),
#      AVO_HOME_SRC (default ~/.claude), AVO_STUB_LOG (tests: each builder appends one BUILD line when it really builds).

AVO_TOOLS=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
AVO_W=${AVO_W:-$(dirname "$AVO_TOOLS")}
AVO_TMP=${AVO_TMP:-/tmp}
AVO_REPO=${AVO_REPO:-$(git -C "$AVO_TOOLS" rev-parse --show-toplevel)}
AVO_REPO_ARCHIVE_REF=${AVO_REPO_ARCHIVE_REF:-ec259f1b718ccdb9f08bba0237bfa47b2b7601a2}
AVO_HOME_SRC=${AVO_HOME_SRC:-$HOME/.claude}
AVO_REAL_BIN=/opt/nvm/versions/node/v24.24.0/bin/claude
AVO_HOME_DIR=$AVO_TMP/avo-home
AVO_SB_DIR=$AVO_TMP/avo-sb
AVO_MASTER=$AVO_SB_DIR/master
export AVO_W AVO_TMP AVO_REPO

avo_die() { echo "avo: $*" >&2; exit 2; }

avo_bin() { printf '%s' "${AVO_CLAUDE_BIN:-$AVO_REAL_BIN}"; }

# Preflight: auth key, gateway URL and binary must exist (each stops with a clear message).
avo_preflight() {
  [ -n "${LITELLM_API_KEY:-}" ] || avo_die "PREFLIGHT FAIL: LITELLM_API_KEY is not set"
  [ -n "${ANTHROPIC_BASE_URL:-}" ] || avo_die "PREFLIGHT FAIL: ANTHROPIC_BASE_URL is not set"
  [ -x "$(avo_bin)" ] || avo_die "PREFLIGHT FAIL: the claude binary $(avo_bin) is missing or not executable"
}

# avo_run <cwd> <timeout seconds> <claude args...>: prompt on stdin; pinned environment, isolated HOME, real binary.
# No settings, hooks or CLAUDE.md reach the session because HOME holds none; ANTHROPIC_API_KEY is removed.
avo_run() {
  local cwd=$1 secs=$2; shift 2
  (cd "$cwd" && env -u ANTHROPIC_API_KEY -u SUPERCLAUDE_REVIEW_TIERS \
      ANTHROPIC_AUTH_TOKEN="$LITELLM_API_KEY" \
      ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5 \
      ANTHROPIC_DEFAULT_SONNET_MODEL=claude-sonnet-5-5 \
      ANTHROPIC_DEFAULT_HAIKU_MODEL=claude-haiku-5-5 \
      HOME="$AVO_HOME_DIR" PYTHONDONTWRITEBYTECODE=1 \
      timeout "$secs" "$(avo_bin)" "$@")
}

# Run a build body once under a lock; skip when the done marker exists. Usage: avo_once <name> <marker> <function>
avo_once() {
  local name=$1 marker=$2 fn=$3
  mkdir -p "$AVO_SB_DIR"
  (
    flock 9
    [ -f "$marker" ] && exit 0
    "$fn"
    [ -z "${AVO_STUB_LOG:-}" ] || echo "BUILD $name" >> "$AVO_STUB_LOG"
  ) 9>"$AVO_SB_DIR/.lock-$name" || avo_die "$name failed"
}

_avo_tree_hash() { (cd "$1" && find . -type f -not -name .avo-done | sort | sha256sum | cut -d' ' -f1); }

_avo_build_home() {
  mkdir -p "$AVO_W/tools"
  rm -rf "$AVO_HOME_DIR"; mkdir -p "$AVO_HOME_DIR/.claude"
  local d f
  for d in skills agents commands rules; do
    [ -d "$AVO_HOME_SRC/$d" ] && cp -a "$AVO_HOME_SRC/$d" "$AVO_HOME_DIR/.claude/$d"
  done
  for f in "$AVO_HOME_SRC"/*.md; do
    [ -f "$f" ] || continue
    [ "$(basename "$f")" = CLAUDE.md ] && continue
    cp -a "$f" "$AVO_HOME_DIR/.claude/"
  done
  rm -f "$AVO_HOME_DIR/.claude/settings.json" "$AVO_HOME_DIR/.claude/CLAUDE.md"; rm -rf "$AVO_HOME_DIR/.claude/hooks"
  {
    for f in "$AVO_HOME_DIR/.claude/commands/sc/spec-panel.md" "$AVO_HOME_DIR"/.claude/skills/*spec-panel*/SKILL.md; do
      [ -f "$f" ] && printf '%s  %s\n' "$(sha256sum "$f" | cut -d' ' -f1)" "${f#"$AVO_HOME_DIR"/}"
    done
  } > "$AVO_W/tools/home-manifest.txt"
  _avo_tree_hash "$AVO_HOME_DIR" > "$AVO_HOME_DIR/.avo-done"
}

_avo_build_master() {
  mkdir -p "$AVO_W/tools"
  rm -rf "$AVO_MASTER"; mkdir -p "$AVO_MASTER"
  git -C "$AVO_REPO" archive "$AVO_REPO_ARCHIVE_REF" | tar -x -C "$AVO_MASTER" || avo_die "git archive $AVO_REPO_ARCHIVE_REF failed"
  rm -rf "$AVO_MASTER/.dev/tasks/done" "$AVO_MASTER/.dev/eval-workspaces" "$AVO_MASTER/.dev/research"
  # any path with ground-truth in its name goes (also unrelated repo documents such as .dev/troubleshoot/429-signature-ground-truth.md,
  # so that no tool call of a reviewer can name such a path and be flagged as contaminated by accident)
  find "$AVO_MASTER" -name '*ground-truth*' -exec rm -rf {} + 2>/dev/null
  git -C "$AVO_MASTER" init -q
  git -C "$AVO_MASTER" add -A -f
  git -C "$AVO_MASTER" -c user.name=avo -c user.email=avo@localhost -c commit.gpgsign=false -c core.hooksPath=/dev/null commit -q -m snapshot --allow-empty
  {
    echo "superclaude: $(superclaude --version 2>&1 | tail -1)"
    echo "repo_head: $(git -C "$AVO_REPO" rev-parse HEAD)"
    echo "sandbox_archive_ref: $AVO_REPO_ARCHIVE_REF"
  } > "$AVO_W/tools/merge-version.txt"
  _avo_tree_hash "$AVO_MASTER" > "$AVO_MASTER/.avo-done"
}

ensure_home() { avo_once ensure_home "$AVO_HOME_DIR/.avo-done" _avo_build_home; }
ensure_master() { avo_once ensure_master "$AVO_MASTER/.avo-done" _avo_build_master; }
