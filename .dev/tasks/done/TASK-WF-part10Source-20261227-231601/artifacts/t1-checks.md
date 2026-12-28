argv: bash /tmp/p10-checks.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=214 truncated=no
raw: .dev/evidence/TASK-WF-part10Source-20261227-231227/t1-checks-20261227T234705Z-47cff0e2.log sha256=47cff0e2ec5a0b48410505e7e406607ae885b9726f0e9df3c830c640d83eebed bytes=11064 lines=214 redactions=0
@@ raw 1-20 sha256=e3827ff91eedc14e330dcf7337195eaf7c61b8432f4fa5ef481b3696d84346d1
== sync-dev and verify-sync on a fresh copy
-rwxr-xr-x 1 coder coder 817 Dec 27 23:46 /tmp/p10-fresh.FC2aFV6X/.claude/hooks/session-init.sh

✅ All components in sync.
make: Leaving directory '/tmp/p10-fresh.FC2aFV6X'
== sync check tests, run alone, on the copy
    return [e["path"] for e in load_lanes(path)["exclusions"] if e["kind"] == kind]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
8 passed, 1 warning in 18.96s
== lint
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
  ✅ [Check 1]: brainstorm → sc-brainstorm-protocol
  ✅ [Check 1]: cleanup-audit → sc-cleanup-audit-protocol
  ✅ [Check 1]: cli-eval → sc-cli-eval-protocol
  ✅ [Check 1]: closeout → sc-closeout-protocol
@@ raw 175-214 sha256=edb781c3acdf3324e41e1d11e7533d50c81070c8149fa2fe46b608bce0df824d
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
2548 files already formatted
rc=0
