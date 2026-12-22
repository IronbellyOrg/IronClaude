#!/usr/bin/env bash
# Run ruff at the version named in .ruff-version, the only tracked place that names a ruff version.
# Every argument goes to ruff unchanged; the exit code, stdout and stderr are ruff's.
set -euo pipefail

# The repository root is the parent of the directory that holds this script (real location,
# symlinks resolved). The script never changes directory, so ruff finds its config from the caller's.
script="$(readlink -f "${BASH_SOURCE[0]}")"
root="$(dirname "$(dirname "$script")")"
vfile="$root/.ruff-version"

if [ ! -r "$vfile" ]; then
  echo "ruff.sh: cannot read $vfile" >&2
  exit 2
fi

version="$(cat "$vfile")"
# strip trailing whitespace (spaces, tabs, a carriage return, newlines)
version="${version%"${version##*[![:space:]]}"}"
# shortcut: three numeric parts only, allow a pre-release suffix when a bump needs one
if ! [[ "$version" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  shown="${version:0:40}"
  shown="${shown//$'\n'/ }"
  echo "ruff.sh: $vfile must hold one version like 0.17.7, got: $shown" >&2
  exit 2
fi

if ! command -v uvx >/dev/null 2>&1; then
  echo "ruff.sh: uv is required (uvx not found on PATH); install uv from https://docs.astral.sh/uv/" >&2
  exit 127
fi

exec uvx "ruff@${version}" "$@"
