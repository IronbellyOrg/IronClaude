#!/usr/bin/env bash
# OPS-002 / T09.02 (roadmap R-151) — MultiModelSwarm environment readiness preflight.
#
# Companion to docs/swarm/env-readiness.md. Asserts every prerequisite in that
# doc's §1 checklist BEFORE the first `superclaude swarm run` on a fresh,
# non-Anthropic T2 proxy host:
#
#   1. Python  >= 3.10        (required — fail)
#   2. UV present             (required — fail)
#   3. httpx importable       (required — fail)
#   4. Click importable       (required — fail)
#   5. Rich  importable       (required — fail)
#   6. tmux present           (optional — WARN only, never fail)
#   7. T2 proxy env vars      (required — fail): checked by the swarm's own
#                              read_env(), so this script and 'swarm run' read
#                              them alike: T2ProxyUrl, T2ProxyKey and at least one
#                              usable model in the T2Model01..T2Model09 slots
#                              (GLM slots are not used).
#
# Exits NON-ZERO if any REQUIRED check fails, mirroring the INV-007 env-missing
# failure path (docs/swarm/env-readiness.md §3): read_env()'s own error text
# names every missing variable so the operator can fix it in one pass. A
# contract that cannot be checked at all (the package cannot be imported) is a
# failure too, never "ready". tmux absence is a warning only — the default
# inline pipeline runs without it.
#
# "Ready" covers the default variable names and the environment's model slots
# only. A lens or job that names other variables or its own models is not
# checked here.
#
# This surface speaks ONLY to the OpenAI-compatible T2 proxy. No Anthropic /
# native host-vendor credential is read, required, or accepted.
set -euo pipefail

# --- presentation helpers (portable; no color dependency) --------------------
PASS='[ OK ]'
FAIL='[FAIL]'
WARN='[WARN]'

failures=0
warnings=0

ok()   { printf '%s %s\n' "$PASS" "$1"; }
bad()  { printf '%s %s\n' "$FAIL" "$1"; failures=$((failures + 1)); }
warn() { printf '%s %s\n' "$WARN" "$1"; warnings=$((warnings + 1)); }

printf '== MultiModelSwarm environment readiness ==\n'
printf '   (OPS-002 preflight — see docs/swarm/env-readiness.md)\n\n'

# --- 1. Python >= 3.10 -------------------------------------------------------
python_bin=''
for cand in python3 python; do
  if command -v "$cand" >/dev/null 2>&1; then
    python_bin="$cand"
    break
  fi
done

if [ -z "$python_bin" ]; then
  bad "Python: no python3/python interpreter found on PATH (need >= 3.10)."
else
  py_version="$("$python_bin" -c 'import sys; print("%d.%d" % sys.version_info[:2])' 2>/dev/null || echo '?')"
  if "$python_bin" -c 'import sys; raise SystemExit(0 if sys.version_info[:2] >= (3, 10) else 1)' >/dev/null 2>&1; then
    ok "Python $py_version (>= 3.10) via '$python_bin'."
  else
    bad "Python $py_version is too old; need >= 3.10. Install a newer interpreter."
  fi
fi

# --- 2. UV present -----------------------------------------------------------
if command -v uv >/dev/null 2>&1; then
  uv_version="$(uv --version 2>/dev/null || echo 'unknown')"
  ok "UV present ($uv_version)."
else
  bad "UV not found on PATH. Install UV — every Python op runs via 'uv run …'. See https://docs.astral.sh/uv/."
fi

# --- 3-5. Required Python deps (httpx / Click / Rich) ------------------------
# Prefer `uv run` (the project's standard invocation); fall back to the bare
# interpreter if UV is absent so the dep diagnostics are still actionable.
check_dep() {
  module="$1"
  label="$2"
  if command -v uv >/dev/null 2>&1; then
    if uv run python -c "import $module" >/dev/null 2>&1; then
      ok "$label importable ('uv run python -c \"import $module\"')."
      return
    fi
  fi
  if [ -n "$python_bin" ] && "$python_bin" -c "import $module" >/dev/null 2>&1; then
    ok "$label importable (via '$python_bin')."
    return
  fi
  bad "$label not importable. Install project deps (e.g. 'make install' / 'uv pip install $module')."
}

check_dep httpx httpx
check_dep click Click
check_dep rich Rich

# --- 6. tmux (optional — WARN only) ------------------------------------------
if command -v tmux >/dev/null 2>&1; then
  ok "tmux present (enables 'swarm run --detached')."
else
  warn "tmux not found — OPTIONAL. The default inline 'swarm run' works without it; only '--detached' requires tmux."
fi

# --- 7. T2 proxy env contract -----------------------------------------------
# One source of truth: the swarm's own read_env(). The Python call prints only
# the count of usable models or the error text (variable names); it never
# prints the address or the key. Exit codes of the call: 0 = contract complete,
# 3 = TransportEnvError, anything else = the check itself could not run.
contract_py='
import sys
try:
    from superclaude.cli.swarm.transports.openai_compat import (
        TransportEnvError,
        read_env,
    )
except Exception:
    sys.exit(4)
try:
    config = read_env()
except TransportEnvError as exc:
    print(exc)
    sys.exit(3)
print(len(config.models))
'

contract_out=''
contract_rc=4
# Sets contract_out / contract_rc; returns 0 only on a usable answer.
run_contract() {
  contract_rc=0
  contract_out="$("$@" -c "$contract_py" 2>/dev/null)" || contract_rc=$?
  if [ "$contract_rc" -eq 0 ] && printf '%s' "$contract_out" | grep -Eq '^[0-9]+$'; then
    return 0
  fi
  if [ "$contract_rc" -eq 3 ] && [ -n "$contract_out" ]; then
    return 0
  fi
  contract_rc=4
  return 1
}

# Same order as check_dep: `uv run python` first, then the bare interpreter.
contract_answered=0
if command -v uv >/dev/null 2>&1 && run_contract uv run python; then
  contract_answered=1
elif [ -n "$python_bin" ] && run_contract "$python_bin"; then
  contract_answered=1
fi

if [ "$contract_answered" -eq 0 ]; then
  bad "T2 proxy environment contract could not be checked: the superclaude package could not be loaded ('uv run python' and '${python_bin:-python}' both failed). Install project deps (e.g. 'make install')."
elif [ "$contract_rc" -eq 0 ]; then
  ok "T2 proxy env contract complete (T2ProxyUrl, T2ProxyKey, $contract_out usable model(s))."
else
  bad "$contract_out"
fi

# --- summary + exit ----------------------------------------------------------
printf '\n-- summary --\n'
printf '   warnings: %d   failures: %d\n' "$warnings" "$failures"

if [ "$failures" -gt 0 ]; then
  printf '%s environment NOT ready — resolve the %d failure(s) above before running the swarm.\n' "$FAIL" "$failures"
  exit 1
fi

printf '%s environment ready for swarm run.\n' "$PASS"
printf '   "ready" covers the default variable names (T2ProxyUrl, T2ProxyKey, T2Model01 to T2Model09) and the model slots of this environment only.\n'
printf '   A lens or job that names other variables or its own models is not checked.\n'
if [ "$warnings" -gt 0 ]; then
  printf '   (%d optional warning(s) — non-blocking.)\n' "$warnings"
fi
exit 0
