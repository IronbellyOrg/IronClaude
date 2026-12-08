# Research: IronClaude and Coder evolution history, January 1 to December 8, 2026 (scope notes)

- **Topic type:** history of a way of working, across two repositories
- **Scope:** IronClaude (`/home/coder/workspaces/IronClaude`, remote `IronbellyOrg/IronClaude`) and Coder (`/home/coder/workspaces/Coder`, remote `IronbellyOrg/Coder`), 2026-01-01 to 2026-12-08; IronOrca (`/home/coder/workspaces/IronOrca`, remote `IronbellyOrg/IronOrca`) only where a workflow in the two repositories depends on it
- **Status:** complete (scope fixed before the research lanes start)
- **Date:** 2026-12-08 (UTC)

---

## Findings

[CODE-VERIFIED] The output folder held only an empty `findings/` directory before this run, so nothing is reused from earlier work (`/home/coder/workspaces/IronClaude/.dev/research/20261208-ironclaude-coder-evolution/`, listed 2026-12-08).

[CODE-VERIFIED] IronClaude's `origin` is the fork `https://github.com/IronbellyOrg/IronClaude`; local remote-tracking refs match GitHub for `integration` (`6051162e4488721da33219820034e28a8abb2aea`) and `master` (`51f0c9a1313ca5cbf2eb5a1ac64b12acf58fa998`) (`git remote get-url origin`, `gh api repos/IronbellyOrg/IronClaude/branches/<branch>`, 2026-12-08).

[CODE-VERIFIED] The IronClaude clone contains upstream history back to 2025-07-14 ("Initial commit: SuperClaude v3 Beta clean architecture"), so what Ironbelly inherited and what it added can be told apart by author, date and merge history inside the fork alone (`git log --reverse` in the IronClaude clone).

[CODE-VERIFIED] IronClaude tags dated 2026 are `v3.9` (tagged 2026-05-18T16:04:01Z), `v5.0.0` (2026-11-02T23:00:29Z), `v6.0.0` (2026-11-18T16:39:58Z) and `v6.1.0` (2026-11-19T01:57:19Z); the GitHub releases are v5.0.0, v6.0.0 and v6.1.0, and the notes for the three are in `docs/releases/` (`git for-each-ref refs/tags`, `gh release list --repo IronbellyOrg/IronClaude`, `git ls-tree origin/integration docs/releases`).

[CODE-VERIFIED] The package version moved to 5.0.0 on 2026-11-02 (PR 349), to 6.0.0 on 2026-11-18 (PR 634) and to 6.1.0 on 2026-11-18 (PR 657); before that the last bump was to 4.3.5 on 2026-06-04 (PR 124) (`git log -G'^version = ' -- pyproject.toml` in the IronClaude clone).

[CODE-VERIFIED] Coder's `origin` is `https://github.com/IronbellyOrg/Coder`, default branch `main`, tip `e875a05ea0b93b5f2e1d736164415cf025890b85` (2026-12-08T12:42:54-06:00) after a fetch of remote-tracking refs on 2026-12-08; the repository was created 2025-05-17 (`git remote get-url origin`, `gh repo view IronbellyOrg/Coder`, `git fetch origin` then `git rev-parse origin/main`).

[CODE-VERIFIED] Coder has two tags: `aidev02-v1.0` (tagged 2026-06-22T02:55:13Z, points at the merge of PR 92) and `aidev02-v2-m2` (tagged 2026-07-09T18:28:01Z, points at the merge of PR 122); it has no GitHub releases, and `CHANGELOG.md` holds a `[1.3.0] 2026-05-19 "2026 Upgrade"` section and a long `[Unreleased]` section (`git for-each-ref refs/tags`, `gh release list --repo IronbellyOrg/Coder`, `CHANGELOG.md` lines 1 to 60).

[CODE-VERIFIED] The AIDev01 template folder's first commits are from 2025-07-14 and its last is PR 454 (2026-11-05); the AIDev02 template folder's first commit on `main` is 2026-05-20 (`git log -- templates/VSCode-AIDev01`, `git log -- templates/VSCode-AIDev02` in the Coder clone).

[CORRECTED 2026-12-08 20:40 UTC] Pull request states on 2026-12-08. The first version of this line called 782 and 452 "closed-unmerged". That was a mislabel: those figures count "closed" of any kind, merged included. The correct reading (lane 5, 20:18 UTC, GitHub search): IronClaude has 5 open and 28 closed without merging; Coder has 15 open and 65 closed without merging. Merged: IronClaude 756 by search and 757 by full list (the search index lacks PR 1216, merged 2026-12-04); Coder 390 by search, of which 3 were merged on 2025-06-23, so 387 in 2026. The full lists are the source for every monthly count (`gh api search/issues` with `is:pr`; `gh pr list --state merged` saved under `findings/pr-data/`).

[CORRECTED 2026-12-08 20:40 UTC, by lane 4's finding] Orca's inter-agent orchestration system was first added on 2026-04-28 (`feat(orchestration): add inter-agent orchestration system (#1188)` and `feat(skills): add standalone orchestration skill (#1227)`), in a repository whose first commit is 2026-03-16 (`git log --grep=orchestrat` in the IronOrca clone). That work is upstream Orca's, by upstream contributors. `IronbellyOrg/IronOrca` is a fork created on 2026-10-27, and Ironbelly's own pull requests in it start at number 8 (2026-10-30). The April date is when the code was written, not when Ironbelly adopted or changed it (lane 4, `findings/integration.md`, section 7 item 1).

[CODE-VERIFIED] The codegraph readiness check for this run gave `index_state: fresh`, `access: mcp`, `worktree_root` `/home/coder/workspaces/IronClaude`, `checked_at` 2026-12-08T19:11:35Z, degraded tokens none (`mcp__codegraph__codegraph_status`: 0 added, 0 modified, 0 removed since index).

## Gaps

- Pull requests merged on a date outside 2026 in Coder (3) are out of period; they are noted, not counted.
- Whether a merged change was used on real work is often not written down. Where the repositories do not say, the report marks the step as "merged" only, and says so.
- The statement that November was when work moved to coordinators, and when Gundy, William and Phillippe joined, comes from the requester. The repositories can show first implementations, merges and rollouts; they cannot show when people changed habit. The report keeps the two apart.

## Key Takeaways

- Both repositories are readable on this host and through GitHub, with current remote-tracking refs.
- The two products are linked by version bumps: Coder's `auto/ironclaude-bump-*` branches carry new IronClaude versions into the workspace image.
- The report's real inflection points should come from the lanes' evidence, not from the release dates alone: the version history alone shows a quiet stretch between 2026-06-04 and 2026-11-02 that has to be explained honestly.
