#!/bin/bash
# Complete existing Make recipes; controls apply only to direct UV invocations.
# Do not export this function or UV_NO_SYNC into hook subprocesses.
uv() {
    if [[ ${1-} == run ]]; then
        shift
        command /usr/local/bin/uv run --offline --no-project --no-managed-python --python "$PWD/.venv/bin/python" "$@"
    else
        command /usr/local/bin/uv "$@"
    fi
}
[[ $# == 2 && $1 == -c ]] || exit 2
eval "$2"
