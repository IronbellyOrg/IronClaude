argv: bash /tmp/p11-checks.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=218 truncated=no
raw: .dev/evidence/TASK-WF-part11Source-20261227-214358/t1-checks-20261227T215039Z-9d0c7ea6.log sha256=9d0c7ea6b1748165547b27025781e7bb9f61c1570b053971184c9743ce6863fd bytes=11157 lines=218 redactions=0
@@ raw 1-20 sha256=4356b18aff3391d11c906e722d7388425e01deec2114580af3d2b38bdb58883b
== leftover files under .claude in this checkout
  ⚠️  DIFFERS: sc-cleanup-audit-protocol
      Only in .claude/skills/sc-cleanup-audit-protocol/templates: finding-profile.md
  ✅ sc-cli-eval-protocol
  ✅ sc-closeout-protocol
  ⚠️  DIFFERS: sc-coordinator-protocol
      Only in .claude/skills/sc-coordinator-protocol/templates: entry.md
  ✅ sc-crash-recovery
  ✅ sc-decide-protocol
  ✅ sc-git-protocol
== sync-dev and verify-sync on a fresh copy

✅ All components in sync.
make: Leaving directory '/tmp/p11-fresh.GY3bOxfM'
== lint
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
@@ raw 179-218 sha256=9d2ea7adeee54f6f3329af467a6c5b0cc8dfa1d65eb07f994445b13a1ec25dd3
  ✅ [Check 9]: sc:issue-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-clickup-protocol ends in -protocol
  ✅ [Check 9]: sc:iteration-plan-protocol ends in -protocol
  ✅ [Check 9]: sc:pm-protocol ends in -protocol
  ✅ [Check 9]: sc:post-release-protocol ends in -protocol
  ✅ [Check 9]: sc:pr-submit-protocol ends in -protocol
  ✅ [Check 9]: sc:reflect-protocol ends in -protocol
  ✅ [Check 9]: sc:release-pipeline-protocol ends in -protocol
  ✅ [Check 9]: sc:release-prep-protocol ends in -protocol
  ✅ [Check 9]: sc:release-protocol ends in -protocol
  ✅ [Check 9]: sc:release-split-protocol ends in -protocol
  ✅ [Check 9]: sc:release-testing-protocol ends in -protocol
  ✅ [Check 9]: sc:spec-panel-stoprule-protocol ends in -protocol
  ✅ [Check 9]: sc:swarm-wizard-protocol ends in -protocol
  ✅ [Check 9]: sc:sweep-protocol ends in -protocol
  ✅ [Check 9]: sc:task-protocol ends in -protocol
  ✅ [Check 9]: sc:troubleshoot-protocol ends in -protocol
  ✅ [Check 9]: sc:validate-tests-protocol ends in -protocol
  ✅ [Check 9]: sc:workflow-protocol ends in -protocol

=== Check 10: Workspace Suffix Blocklist ===
  ✅ [Check 10]: no *-workspace directories under .claude/skills/

=== Check 11: Contract Constant Anti-Duplication (Contract #5 + #8) ===
  ✅ [Check 11]: no contract-constant duplications

=== Checks 5/7: NEEDS DESIGN (skipped) ===
  ℹ️  Check 5 (inline protocol detection) — pending design
  ℹ️  Check 7 (activation references correct skill) — pending design

=== Summary ===
  Errors:   0
  Warnings: 5
  ✅ PASS — architecture policy compliant (5 warning(s))
Running linter...
scripts/ruff.sh check .
All checks passed!
== format
2538 files already formatted
rc=0
