#!/bin/sh
# Usage: run_headless.sh <orca binary> <label> <out dir>
# Runs tick_probe.py the way cron would: empty environment except what cron sets, no terminal, no stdin.
ROOT=/home/coder/workspaces/worktrees/IronClaude/Coordinator
SCRIPTS="$ROOT/.dev/issues/757/worker-brainstorm/risk-tests/scripts"
exec env -i HOME=/home/coder LOGNAME=coder SHELL=/bin/sh \
  PATH=/home/coder/.local/bin:/usr/local/bin:/usr/bin:/bin \
  ORCA_CLI_COMMAND="$1" PYTHONPATH="$ROOT/src" \
  /usr/bin/setsid /usr/bin/timeout -k 5s 120s \
  "$ROOT/.venv/bin/python" "$SCRIPTS/tick_probe.py" \
  --run run_3c5063203944 --root "$ROOT" --out "$3" --label "$2" < /dev/null
