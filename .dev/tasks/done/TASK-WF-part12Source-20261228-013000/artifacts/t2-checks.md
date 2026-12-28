argv: bash /tmp/p12-regen/checks.sh
exit code: 0
result: pass
complete: yes
summary: kind=command kept=60 of=216 truncated=no
raw: .dev/evidence/TASK-WF-part12Source-20261228-013000/t2-checks-20261228T022413Z-92980e4b.log sha256=92980e4b7a099d98b1346159f2b7c1fef7f02a9423dc5f29a1d1a751063f188f bytes=11745 lines=216 redactions=0
@@ raw 1-20 sha256=39cb81145bd54b3a796cadaac070399988dcc1a9d8a675a8256108a06715b631
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1775/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
Using CPython 3.12.13
Creating virtual environment at: .venv
   Building superclaude @ file:///tmp/p12-fresh.PNH3LSNN
      Built superclaude @ file:///tmp/p12-fresh.PNH3LSNN
warning: Failed to hardlink files; falling back to full copy. This may lead to degraded performance.
         If the cache and target directories are on different filesystems, hardlinking may not be supported.
         If this is intentional, set `export UV_LINK_MODE=copy` or use `--link-mode=copy` to suppress this warning.
Installed 25 packages in 170ms
warning: `VIRTUAL_ENV=/home/coder/workspaces/worktrees/IronClaude/issue-1775/.venv` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
=== Hooks Cross-Consistency ===
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.
make: Leaving directory '/tmp/p12-fresh.PNH3LSNN'
🔍 Checking architecture policy compliance...

=== Check 1/2: Bidirectional Command ↔ Skill Links ===
  ✅ [Check 1]: adversarial → sc-adversarial-protocol
  ✅ [Check 1]: auggie-review → sc-auggie-review-protocol
@@ raw 177-216 sha256=75a3f6391966c906d454923bd8a8ead4966316184a03c53584914dccbd89c42b
  ✅ [Check 9]: sc:implement-protocol ends in -protocol
  ✅ [Check 9]: sc:init-lite-protocol ends in -protocol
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
2549 files already formatted
