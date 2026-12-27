argv: bash /tmp/sync1937.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=13 of=13 truncated=no
raw: .dev/evidence/TASK-WF-issue1937HttpsGi-20261227-021937/t5-lint-sync-3-20261227T041715Z-bf0573d6.log sha256=bf0573d68c6256d7b5730ef99840df537e5ef4797203a20f7822e28fde60ef55 bytes=315 lines=13 redactions=0
@@ raw 1-13 sha256=bf0573d68c6256d7b5730ef99840df537e5ef4797203a20f7822e28fde60ef55
== make lint
Running linter...
scripts/ruff.sh check .
All checks passed!
== make verify-sync
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
== twins
same: SKILL.md
same: refs/remediation.md
same: refs/return-contract.md
same: scripts/remediate.py
