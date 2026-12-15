#!/bin/bash
set -eu
out="$PWD/.dev/tasks/to-do/TASK-WF-amendAdoptedIssu-20261209-195321/artifacts/validation"
case ${1-} in inspect|full|lint|verify-sync) ;; *) exit 2 ;; esac
exec env -u UV_NO_SYNC -u UV_PROJECT_ENVIRONMENT -u VIRTUAL_ENV \
    UV_NO_PROJECT=1 UV_PYTHON="$PWD/.venv/bin/python" \
    UV_CACHE_DIR="$out/.uv-cache" UV_OFFLINE=1 UV_PYTHON_DOWNLOADS=never \
    PYTHONDONTWRITEBYTECODE=1 \
    SWARM_REAL_E2E=0 IRONCLAUDE_PAID_RUN=0 SWARM_REGEN_GOLDEN=0 \
    COVERAGE_FILE="$out/$1/coverage-data" \
    MAKEFLAGS="SHELL=$out/make-shell.sh" \
    PATH="$PWD/.venv/bin:$PATH" \
    /usr/local/bin/uv run --offline --no-project --no-managed-python \
        --python "$PWD/.venv/bin/python" python -I -B "$out/run_checks.py" "$1"
