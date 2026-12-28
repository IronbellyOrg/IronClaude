argv: bash /tmp/p04-norm/checks13b.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=30 of=30 truncated=no
raw: .dev/evidence/TASK-WF-part13Source-20261227-120121/t3-checks-20261227T131023Z-b523ac77.log sha256=b523ac77853f8202a78319fe93466f965701a6c3a66332977f685f7f951f4ece bytes=816 lines=30 redactions=0
@@ raw 1-30 sha256=b523ac77853f8202a78319fe93466f965701a6c3a66332977f685f7f951f4ece
== make sync-dev
   Commands:  46 files
   Hooks:     22 files
   Templates: 51 files
   Output styles: 2 files
exit 0
-- in the fresh copy /tmp/p13-fresh.EvuIX2XL
== make -C /tmp/p13-fresh.EvuIX2XL sync-dev
   Hooks:     22 files
   Templates: 51 files
   Output styles: 2 files
make: Leaving directory '/tmp/p13-fresh.EvuIX2XL'
exit 0
== make -C /tmp/p13-fresh.EvuIX2XL verify-sync
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
make: Leaving directory '/tmp/p13-fresh.EvuIX2XL'
exit 0
-- in the checkout
== make lint
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
exit 0
== uv run ruff format --check src/ tests/
2517 files already formatted
exit 0
all checks exit 0: yes
