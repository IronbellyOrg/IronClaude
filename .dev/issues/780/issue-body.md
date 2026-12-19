## Bug Summary

`orca worktree current --json` reports the project id `github:superclaude-org/superclaude_framework` for this repository's worktrees. The correct project id is `github:IronbellyOrg/IronClaude` (owner statement, 2026-11-24). Orca therefore tracks this checkout under the public upstream project, the repository the fork's rules say must never be touched.

## Environment (OS, version)

- OS: Linux 6.8.0-149-generic
- Version: Orca 1.4.245-aidev02.9cfecdd30b2a; IronClaude branch `Coordinator` at commit 0dd726d18 (origin/master a7ae3dd30)

## Current Behavior

Commands run on 2026-11-24:

- `git remote -v` in `/home/coder/workspaces/worktrees/IronClaude/Coordinator`: `origin` is `https://github.com/IronbellyOrg/IronClaude` (fetch and push); no other remote.
- `orca worktree current --json` in the same worktree: `"projectId": "github:superclaude-org/superclaude_framework"`, `"repoId": "de550e99-fa3c-42e2-abfe-1d092771c759"`, `"displayName": "Coordinator"`.
- `orca repo list --json`: the repo with that id is registered at `/home/coder/workspaces/IronClaude` (display name `IronClaude`) with a repo icon taken from `https://github.com/IronbellyOrg.png`. So Orca knows the owner is IronbellyOrg in one place and reports the upstream id in another.
- Where the upstream id could come from (UNVERIFIED, not tested): `pyproject.toml` lines 64 to 67 and `package.json` line 18 still name `SuperClaude-Org/SuperClaude_Framework` as homepage, bug tracker and author URL. The project `CLAUDE.md` first recorded this fault on 2026-11-02 and says the source of the id is unverified.

## Expected Behavior

`orca worktree current --json` reports `github:IronbellyOrg/IronClaude` for every worktree of this repository, and Orca link flags (`--issue`, `--pr`) resolve to the fork.

## Steps to Reproduce

1. In any worktree of the repository, run `orca worktree current --json`.
2. Read `result.worktree.projectId`: it is `github:superclaude-org/superclaude_framework`.

## Impact Assessment (Severity, Blast Radius)

- Severity: medium. Orca link flags resolve against the project id, so with the upstream id they could create or link an issue or pull request on the public upstream repository. Today only an instruction in the project `CLAUDE.md` (never pass `--issue` or `--pr`) prevents that.
- Blast Radius: every worktree and agent of this repository managed by Orca; every agent that could pass a link flag; the project `CLAUDE.md` Orca paragraph (issue #769, decision 5).

## Error Messages

```text
No error is printed. The wrong value is the output: "projectId": "github:superclaude-org/superclaude_framework"
```

## Codebase Context (from `/sc:analyze`)

- `pyproject.toml:64-67` and `package.json:18`: upstream URLs (possible source, untested; they may be deliberate for the PyPI package).
- `CLAUDE.md`, section "ABSOLUTE RULE: PR Target = Fork", line 54: the paragraph that records the wrong id and bans Orca link flags.
- No code in `src/` reads the project id; the fault is in how Orca derives or stores it.

## Related Issues

- #769 (Trim Startup token costs): its decision 5 rewrites the CLAUDE.md paragraph and waits on this fault.
- No existing issue is about the Orca project id (searches: "Orca project id", "orca link flags", "superclaude_framework").

## Priority

Medium: Orca tracks the project under the wrong id and only an instruction keeps agents from linking to the upstream, so there is a workaround (Priority rule set, Medium trigger "degraded behaviour with a workaround").

## Fix approach

Repo: IronbellyOrg/IronClaude. Base branch: master.

Commands, in order: `/sc:troubleshoot` on the cause (read-only), then `/sc:implement` only if the cause is package metadata, then `/sc:pr-submit --monitor 3`.

Steps, in order:

- Step 1: find where Orca takes `projectId` from (Orca CLI help and `orca repo list --json`; test with a throwaway clone of the fork that has no upstream URLs in `pyproject.toml` and `package.json`).
- Step 2: if it is stored state, correct it through Orca; if it is `pyproject.toml` (lines 64 to 67) or `package.json` (line 18), decide with the owner whether those URLs must stay for the PyPI package, then change them.
- Step 3: after the fix, update the `CLAUDE.md` Orca paragraph (issue #769) to say the id is correct, and lift the link-flag ban only when the owner says so.

## Test plan

- Tests to add or change: if package metadata is changed, a test that `pyproject.toml` and `package.json` name no SuperClaude-Org URL (unless the owner keeps them); otherwise a manual check.
- Regression gate: `uv run pytest`, `make lint`, `make verify-sync`.
- How a reviewer verifies: run `orca worktree current --json` in any worktree of the repo; `projectId` must be `github:IronbellyOrg/IronClaude`.

<!-- sc:issue:create template=issue-bug-simple -->
