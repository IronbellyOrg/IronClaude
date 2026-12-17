# [FEATURE] Sweep Engine worker: run modules from a trusted working directory instead of cleaning inherited variables one by one (follow-up to PR 1325)

## Issue body

**TL;DR.** The Sweep Engine worker (PR 1325, issue 1210) runs each module with the scanned checkout as its working directory and defends against hostile checkouts by cleaning inherited environment variables one by one (`PATH`, `ORCA_CLI_COMMAND`, loader variables, `NODE_OPTIONS`), and every review round finds another variable. This issue tracks the structural fix the reviewers suggest: start the worker from a trusted working directory and pass the checkout only as an argument. The reader designs and builds that change, which alters requirement FR-012.

**Priority.** High: a hostile checkout can make `engine tick --root` run attacker code as the developer when a relative or path-bearing variable is inherited; the per-variable cleaning in PR 1325 covers the known cases but not the class. Today `engine tick` runs only when a person starts it (no scheduler is installed), which limits exposure.

| Decision (OPTIONAL) | Options (reply code) | Agent's pick (authority) |
|---|---|---|
| D1: Change FR-012 so the worker never runs with the checkout as cwd? | `D1-a` yes, trusted cwd plus an explicit root argument for every module; `D1-b` keep cwd in the checkout and keep cleaning variables one by one; `D1-c` leave it | `D1-a` (Agent's recommendation; suggested by Codex on PR 1325; no owner answer yet) |

## What was tried
- VERIFIED: PR 1325 review rounds raised, in turn, relative `PATH` and `ORCA_CLI_COMMAND` (Codex P1, reproduced), dynamic-loader variables and `$ORIGIN`, a `;` separator in `LD_LIBRARY_PATH` (Augment high) and a relative `NODE_OPTIONS --require` (Codex P2, reproduced). Each was fixed or is being fixed by cleaning that variable, with a test.
- VERIFIED: the design spec of issue 1210 (FR-012) and `tests/engine/test_cli.py` line 129 on branch `ironbelly/issue-1210` say the worker runs in the checkout, so a trusted cwd is a design change, not a bug fix.
- UNVERIFIED: which modules (sweep, asks) rely on cwd being the checkout, beyond the `git` and Orca calls; nothing was traced yet.

## Relevant files and links
- PR 1325: https://github.com/IronbellyOrg/IronClaude/pull/1325 (branch `ironbelly/issue-1210`). Re-check: `gh pr view 1325 --repo IronbellyOrg/IronClaude --json state`.
- Code: `src/superclaude/cli/engine/worker.py` (environment cleaning, `Popen(cwd=...)`), `src/superclaude/cli/engine/cli.py`, the module files `src/superclaude/cli/sweep/module.py`, `src/superclaude/cli/asks/module.py`; tests `tests/engine/test_worker.py`, `tests/engine/test_cli.py`.
- Guide: `docs/developer-guide/sweep-engine.md`. Related follow-ups: #1324.

## Done when
- [ ] The engine worker starts every module from a trusted working directory outside the scanned checkout, each module receives the checkout root explicitly, and a test proves that a relative executable or startup option placed in the checkout is never used; proof: `uv run pytest tests/engine tests/sweep tests/asks -q` passes.
- [ ] FR-012 and the guide describe the new rule.

## Pick-up note
- Get the owner's D1 answer before building; it changes a stated requirement.
- Keep the per-variable cleaning until the trusted-cwd change lands; remove it only when a test shows it is no longer needed.
- Do not schedule `engine tick` as part of this.

<!-- issue-template: lite -->

## Comments

(none)

## Merged pull requests

- #1325 | feat(engine): Sweep Engine stage 1, one engine for run frequency and shared functions (issue 1210) | 2026-12-12T19:46:15Z | docs/developer-guide/sweep-engine.md, plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md, src/superclaude/cli/asks/{commands,module,policy,relay,store}.py, src/superclaude/cli/engine/{__init__,allowlist,cli,clock,contract,orca}.py

## Commits

- 258b94143431ae099a97ab6131aa32bd3b0b9f8f | git log --name-only
- 8504c4e0940cb2be1c525739255aa6ee14c5ad93 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
- ccf0bcb7822ba73605535c4d5489a4fa366b02f5 | src/superclaude/cli/engine/worker.py, tests/engine/test_worker.py
