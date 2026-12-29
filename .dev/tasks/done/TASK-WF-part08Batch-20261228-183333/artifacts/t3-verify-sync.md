# `make verify-sync`: failing and warning lines

```text
10:  ⚠️  DIFFERS: sc-cleanup-audit-protocol
14:  ⚠️  DIFFERS: sc-coordinator-protocol
22:  ⚠️  DIFFERS: sc-git-protocol
27:  ⚠️  DIFFERS: sc-implement-protocol
34:  ⚠️  DIFFERS: sc-issue-protocol
42:  ⚠️  DIFFERS: sc-pr-submit-protocol
59:  ⚠️  DIFFERS: sc-reflect-protocol
63:  ⚠️  DIFFERS: sc-release-prep-protocol
67:  ⚠️  DIFFERS: sc-release-testing-protocol
75:  ⚠️  DIFFERS: sc-workflow-protocol
176:  ⚠️  DIFFERS: pr-submit.md
210:  ⚠️  DIFFERS: launch-level-guard.sh
220:  ❌ MISSING in src/superclaude/hooks/scripts/: freshness-file-changed.sh (not distributable!)
286:❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to src/. A file deleted or renamed in src/ must be removed from .claude/ by hand.
exit 2
```
