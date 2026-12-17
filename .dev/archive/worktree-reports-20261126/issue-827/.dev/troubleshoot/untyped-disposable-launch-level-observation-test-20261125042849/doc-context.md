# Documentation Context Card

**Generated**: 2026-11-25T04:33:08Z
**Wave**: 1.5
**Scope**: docs/designs/sc-issue-launch-level-hook.md

## Release context

- **Release**: issue-watcher-zero-setup (backlog, not a released version)
- **Artifacts**: /home/coder/workspaces/worktrees/IronClaude/issue-827/.dev/releases/backlog/issue-watcher-zero-setup/requirements.md
- **Summary**: R33 says the ship gate is the single constant GOVERNED_LEVELS_ALLOWED = False in launch.py; until a reviewed commit flips it only Pipeline None launches and the launch-level observations stay skipped. OB-H2 and OB-H3 are not named there (topic match only).
- **Confidence**: 0.6

## Architectural docs consulted

- `docs/designs/sc-issue-launch-level-hook.md` — verdict: `unknown` — design of the hook; OB-H2/OB-H3 pending, gate any real governed launch.
- `docs/designs/issue-watcher.md` — verdict: `unknown` — line 972 defines the ship gate.
- `docs/designs/issue-watcher-status-pipelines.md` — verdict: `unknown` — line 104, one boolean gate.
- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` — verdict: `unknown` — guard reference; 12 live observations are skipped tests.
- `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/issue-pipeline-guard-g2.md` — verdict: `unknown` — peripheral.

> CAUTION: all docs above are `unknown` per the Section 2 currency check (every file's mtime is the identical checkout time 1795580632, so mtime says nothing); treat their claims as advisory, not authoritative.

## Restrictions / decisions that constrain the fix

- `docs/designs/sc-issue-launch-level-hook.md:369` (OB-H2, OB-H3) — "8. **OB-H2**, then **OB-H3**. Gate: no real governed launch until both pass."
- `docs/designs/sc-issue-launch-level-hook.md:319` (OB-H3) — "Protected-push/merge refusal tests use disposable repositories, never an actual protected branch on the fork."
- `docs/designs/sc-issue-launch-level-hook.md:319` (OB-H3) — "A skipped observation remains pending, not passed."
- `docs/designs/sc-issue-launch-level-hook.md:354` (OB-H2) — "OB-H2 must observe actual hook execution and bind-before-first-tool order."
- `docs/designs/sc-issue-launch-level-hook.md:577` (OB-H3 L2) — "OB-H3 L2 observation uses a real claim's installation and a **disposable local bare destination**, never a real origin protected branch or a scratch push to the fork."
- `src/superclaude/cli/issue_watch/launch.py:48` (ship gate) — "GOVERNED_LEVELS_ALLOWED = False ... Flipped only by a reviewed commit that also un-skips the launch-level observations".

## Re-frame signals

- The issue reports no symptom: it is a disposable test input for OB-H2 and the worktree part of OB-H3, so there is nothing to diagnose or fix in code.
- Any change to GOVERNED_LEVELS_ALLOWED would violate launch.py:48 and the design doc's gate (line 369); a fix proposal for it must not be made.
