---
topic: "Brief 1: the branch identity file (release plan 20261208, briefs/01-identity-file.md)"
domain: architecture
strategy: systematic
depth: standard
proposals_target: 3
handoff_target: none
created: 2026-12-10T00:10:00+00:00
---

# Seed Brief: identity-file

(Wave 1 ran unattended by the brief's rules: no questions to Clay, so the Socratic batches were answered from the brief and `00-SHARED-CONTEXT.md`.)

## Problem Statement

Branch names are typed into about 85 files (`integration`) and about 74 files (`master`). They changed twice in three weeks and `staging` is now added. Clay's rule: one file per repo holds the names, everything else reads it, and a rename is one edit. The open question is "how do the names get back into the files they were stripped from?"

## Known Context

- Roles: DAILY (today `integration`), STAGING (new `staging`), RELEASE (today `master`), plus the remote name (`origin`).
- The Coder repo has only `main`; skills such as pr-submit run in many repos.
- Installed skills run outside this repo (copied to `~/.claude/` by `superclaude install`).
- Files GitHub reads itself (`.github/rulesets/*.json`, `branches:` lists in three workflows) cannot read an identity file.
- This worktree's HEAD equals `origin/integration` (8ba750f63); `origin/master` is 51f0c9a13.
- Handoff: this piece gives every other piece the way to refer to a branch; it receives nothing.

## Constraints

- Smallest design that does the job. No loader library, settings framework, env-var system or plugin mechanism unless the simplest answer fails. No file per role. No branch patterns, no many release lines.
- Read only: no commit, push, merge, tag, no GitHub posts. Write only under this worktree's `.dev/`.
- Exclude `.dev/` plans, `docs/testing`, `docs/releases` and `CHANGELOG.md` from the inventory.
- Never hardcode `src/superclaude/` paths in installed primitives (repo CLAUDE.md); `.claude/` is gitignored sync-dev output.

## Success Criteria

- One answer for: where the file lives and what it holds; how each of the four kinds (a to d) gets real names; the inventory with counts by kind; the slices; the tests.
- Slice 1 is what `staging` itself needs (about 20 files).
- Every claim cites file and line or a command and its count.

## Open Questions

- What does a skill do in a repo with no identity file: fail loudly or default?
- Do installed skills read the file from the repo in the current folder, or does it ship with the install?
- Is a fill-at-install approach for skills simpler than read-at-run-time?
- Which of the 29 promotion-path files truly describe the daily-to-release path?

## Enrichment Context

Wave 2A ran the codebase scan with git grep and file reads (quality_tier: primary). Full artifacts: `enrichment/codebase-context.md`, `enrichment/inventory.tsv` (one row per file: kind, mirror, promotion path, slice), `enrichment/census.sh` (rerunnable). Research skipped (`--research none`).

- Strict census: 97 real files name a branch (63 `integration`, 66 `master`, 0 `staging`), by kind: a code 12, a tests 46, b skills and text 10, c docs 24, d GitHub-read 5. 5 are mirror copies under `plugins/`. 12 describe the promotion path.
- Kind d: the two branch rulesets are identical but for name and ref; `apply_org_rulesets.render_branch` already renders a ruleset from one file by name. Three workflows list `branches: [master, integration]`.
- Kind b: `superclaude install` byte-copies, and `make verify-sync` compares by `diff`, so install-time filling fails that check. Skills run in repos whose names differ (Coder has `main`).
- Skills are already mostly branch-neutral (pr-submit and post-release use the repo default branch). The hard-coded names are in 4 protection lists (hooks, vcs_rules, self-test), 3 Python defaults, docs and tests.
- Format fact: `git config -f <file> --get roles.daily` works from bash, `configparser` from Python 3.10 (no `tomllib`).
