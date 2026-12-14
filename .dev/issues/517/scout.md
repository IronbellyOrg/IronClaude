# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #517
- url: https://github.com/IronbellyOrg/IronClaude/issues/517
- is_pull_request: false
- State: OPEN
- Assignees: ironbelly
- Current login: ironbelly
- Earlier claim comment ID: 7115788604 (latest, on issue 597; other claim comments exist on issues 504, 512-515, 594, 595, 596, 679)
- Earlier accuracy-check comment ID: 7115788162 (latest, on issue 597; other accuracy-check comments exist on the same issues)
- Created at: 2026-11-12T13:03:49Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (115 PRs merged since 2026-11-12)

Full 115-PR list was fetched; the subset relevant to this issue (ccsession proxy / tiers / failover) is below. Other merged PRs concern swarm resume, issue-watcher, observer, and the 6.0.0/6.1.0 releases.

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| #824 | fix: make integration the base branch everywhere master was assumed | 2026-11-24T23:25:39Z | (repo-wide base-branch references) |
| #738 | fix(ccsession): fail over to the next model when a text-only model rejects an image | 2026-11-23T19:08:50Z | src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py among others |
| #666 | feat(ccsession): ask for a typed confirmation before --prune --apply deletes | 2026-11-19T03:35:27Z | ccsession-tag files |
| #570 | fix(ccsession): head lists with the repo name, keep named sessions for a year | 2026-11-16T18:13:12Z | src/superclaude/cli/install_ccsession.py, src/superclaude/skills/ccsession-tag/{README.md,SKILL.md,ccsession,install.sh,retention.py}, tests/unit/test_ccsession_tag.py, tests/unit/test_install_ccsession.py |
| #518 | feat(ccsession): apply the 2026-11-12 owner decisions for tiers (issue #488) | 2026-11-12T14:47:10Z | docs/reference/model-aliases.md, src/superclaude/skills/ccsession-tag/MODEL-TIERS.md, src/superclaude/skills/ccsession-tag/README.md, tests/skills/test_model_alias_policy.py |
| #516 | fix(issue): give issue-worker-t3 effort: low so tier 3 stops answering HTTP 400 | 2026-11-12T12:50:59Z | docs/reference/model-aliases.md |

Notable: PR #738 added next-model failover for one error class (image rejection) in the same proxy file this issue targets; #516 is a workaround pinning the agent's effort to low.

### Commits on the default branch since creation

109 commits on origin/integration since 2026-11-12. Files touched that overlap this issue's area:

| Commit area | Changed files |
|---|---|
| ccsession docs/tests (6 commits) | src/superclaude/skills/ccsession-tag/README.md |
| ccsession tests (5 commits) | tests/unit/test_ccsession_tag.py |
| ccsession script (5 commits) | src/superclaude/skills/ccsession-tag/ccsession |
| ccsession skill (3 commits) | src/superclaude/skills/ccsession-tag/SKILL.md |
| installer (2 commits each) | src/superclaude/cli/install_ccsession.py, tests/unit/test_install_ccsession.py, src/superclaude/skills/ccsession-tag/{session_keep.py,retention.py,install.sh} |
| proxy (1 commit, from PR #738) | src/superclaude/skills/ccsession-tag/local-gateway-alias-proxy.py |
| other | src/superclaude/skills/ccsession-tag/{scan_sessions.py,hooks/session-name.sh,ccsession-orca}, tests/unit/test_ccsession_tiers.py |

### First guesses

- Complexity: medium: single-file proxy change (effort rewrite or failover on a 400) plus tests, but the exact SWITCH_RULES/error-classification interaction needs care.
- Type: bug: the proxy returns HTTP 400 instead of recovering when a tier's first model rejects `output_config.effort: "medium"`.
