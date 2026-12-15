# Codegraph grounding (replacement package)

Run state: reused from the first generation of this run (one readiness check per run). The first package's readiness record, resolved symbols and dependents below were taken from origin/integration 5d639ea68 at 2026-12-12T15:48:09Z and are unchanged for this replacement plan, whose tasks name the same files and symbols. The Pre-check below is redone for the replacement plan.

---

# Codegraph grounding: TASK-WF-buildTheScReleas-20261212-154750

## Run state

- index_state: fresh (`codegraph_status`: 0 added, 0 modified, 0 removed; 5297 files; latest file indexed 2026-12-10T15:59:47Z)
- checked_at: 2026-12-12T15:48:09Z
- worktree_root: /home/coder/workspaces/worktrees/IronClaude/release-skill
- projectPath passed: /home/coder/workspaces/worktrees/IronClaude/release-skill
- access: mcp (lookup tools listed)
- switch: SUPERCLAUDE_CODEGRAPH_PRIMITIVES unset
- tokens: graph:empty (the index describes this worktree, which is 117 commits behind origin/integration and lacks `.github/branch-roles.conf`, `src/superclaude/cli/branch_roles.py` and `--frozen-head`; every file the plan edits was therefore read on `origin/integration` with `git show` (Grep/Read floor), head 5d639ea686b84dd3f30f9653e8fc3109cb336b62)

## Resolved symbols

Read on origin/integration (5d639ea68), Read before cite:

| Name | Where (origin/integration) | Fact |
|---|---|---|
| closeout skill (model) | `src/superclaude/skills/sc-closeout-protocol/` | 13 files; SKILL.md 127 lines; `templates/result.md` is one yaml block with a stub comment |
| closeout command (model) | `src/superclaude/commands/closeout.md` | 100 lines; pinned by `tests/commands/test_closeout_command.py:112-116` |
| closeout skill test (model) | `tests/skills/test_closeout_protocol.py` | stub-style tests |
| `--frozen-head` | `src/superclaude/commands/pr-submit.md:39,57,115` | exists (PR 1311) |
| `poll-ci-checks.sh` | `src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh` | usage `--pr <N> [--repo <owner/repo>]`, one JSON line, exit 0 on a completed poll |
| roles file | `.github/branch-roles.conf` (development=integration, staging=staging, release=master) | reader `src/superclaude/cli/branch_roles.py:32` `roles()` |
| `record.sh` | not on origin/integration (issue 1267, branch clayphi/issue-1267) | built against the design contract with fixtures |
| `NEVER_AS_WORKER` tuple | `tests/skills/test_worker_contract.py:978-990` (design said 978; same start) | `/sc:closeout` is in it |
| never-as-worker pinned sentence | `tests/skills/test_worker_contract.py:86-90` | one sentence, closeout listed |
| write-verb audit | `tests/skills/test_worker_contract.py` `AUDIT_ROOTS` line 2825, `WRITE_VERB_RE` line 2833 (design said 2822-2825) | closeout rows start near line 2901 |
| never-as-worker list text | `src/superclaude/core/WORKER-CONTRACT.md:24` | list ends "plus `/sc:pr-submit` while the answer to decision D3 keeps it off workers" |
| developer-guide mirror | `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:991` (design said 982) | |
| routing guide rows | `src/superclaude/core/HOW-WE-WORK.md:297` (closeout row), `:366` | plugin copy `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` has the same sha256 as the source |
| routing tests | `tests/core/test_how_we_work_routing_table.py:27` `_OTHER_COMMANDS`; `tests/recommend/test_routing_refresh.py:37` `_POST_REFRESH_ADDITIONS` | |
| user guide | `docs/user-guide/commands.md:107,391-428` (closeout) | |
| changelog | `CHANGELOG.md` `## [Unreleased]` at line 5 | |
| page | `docs/developer-guide/release-procedure.md`: Step 2 line 40, prep PR lines 67-70, release PR `gh pr create` line 79, line 85, Step 3 line 106, Step 4 line 141, Step 5 line 169, merge-back `gh pr create` line 176, paragraph line 184, Step 6 line 186, `SKILL.md` line 74 text at line 195, "human-run" at line 201 | same line numbers as the design |
| page test | `tests/docs/test_release_procedure.py`: `_REQUIRED_COMMANDS` line 19, `test_step2_has_its_own_commands` 123, `test_step2_warns_that_checks_may_not_be_registered_yet` 132, `test_verify_tag_on_the_release_line` 140, `test_every_gh_line_names_the_fork` 150, `test_banned_merge_options` 156, `test_removed_text_is_gone` 185, `test_contents_links_resolve` 189 | |
| `CLAUDE.md` | line 135 (release sentence), line 152 (worktree exception, "The four cases are") | |
| `CONTRIBUTING.md` | line 74 | |
| rule file | `src/superclaude/rules/core/changelog_maintenance.md` lines 124-145 (Steps 4 and 5) | |

## Dependents

- Never-as-worker list: `WORKER-CONTRACT.md:24`, the developer-guide mirror line 991, `tests/skills/test_worker_contract.py` (tuple, pinned sentence, line-1279 list assertion, write-verb audit rows) all name the same commands; adding `/sc:release` must reach every one.
- Routing guide: `HOW-WE-WORK.md` source, its byte copy under `plugins/`, `_OTHER_COMMANDS`, `_POST_REFRESH_ADDITIONS`, and `docs/user-guide/commands.md` move together.
- Page: `tests/docs/test_release_procedure.py` pins the page; `CLAUDE.md:135`, `CONTRIBUTING.md:74` and `documentation-index.md`, `docs/developer-guide/README.md:58`, `git-standards-protocols.md:595` link to or restate it.
- `/sc:release-prep` (issue 1321, PR D) edits the same shared files (never-as-worker sentence, tuple, mirror, HOW-WE-WORK rows, plugin copy, `_OTHER_COMMANDS`, `_POST_REFRESH_ADDITIONS`, user guide, CHANGELOG); the last PR to land keeps every addition.

## Pre-check

Read-only, floor tools (Grep, `git show` and `git grep` on origin/integration); no new readiness check. Advisory: it changes neither the plan nor its status.

- Files named by the 18 tasks: every existing file exists on origin/integration (checked in Wave 1 and by the closeout `git grep`); the new files (`release.sh`, `SKILL.md`, `templates/result.md`, `release.md`, the two new test files) do not exist yet, as expected.
- Symbols: `Scratch` (`tests/skills/test_closeout_protocol.py:523`), `WRITE_VERB_RE` (`tests/skills/test_worker_contract.py:2833`), `_OTHER_COMMANDS` (`tests/core/test_how_we_work_routing_table.py:27`), `_POST_REFRESH_ADDITIONS` (`tests/recommend/test_routing_refresh.py:37`), `SOURCE_TAGS` (`src/superclaude/cli/install_retired_data.py:11`), `_REQUIRED_COMMANDS` (`tests/docs/test_release_procedure.py:19`) all resolve. Not verified here, left to the build: `docs/developer-guide/documentation-index.md`, `docs/developer-guide/README.md:58`, `docs/developer-guide/git-standards-protocols.md:595`.
- Dependents of the touched files that no task names (leads, not citations):
  - `plugins/superclaude/commands/closeout.md` and `plugins/superclaude/skills/sc-closeout-protocol/` show closeout has a plugin mirror; the design says `/sc:release` has none (sweep, post-release, issue and pr-submit have none either), so none is planned. Decision recorded here; revisit only if a test enumerates plugin commands.
  - `docs/getting-started/installation.md`, `docs/user-guide/flags.md`, `docs/user-guide/observer.md` and `docs/user-guide/orchestrator-mode.md` mention closeout in prose; they are not registries and are not edited.
  - `src/superclaude/commands/coordinator.md`, `worktrees.md` and the coordinator skill refs name closeout as a related command; `/sc:release` is not part of their flow.
- Replacement plan (revision 1) specifics checked on origin/integration with `git show` (mirror copies read by the evidence validator of the review): the page holds `uv build` at lines 22, 130, 214 and `./update.sh` at 131, 137, 138, 217; the page has no prep merge command (merge commands only at lines 99 and 181) and keeps the prep fallback `gh pr create` at line 70; `tests/docs/test_release_procedure.py` pins removed text on the whole page (`test_removed_text_is_gone`, line 185) and holds `test_step2_has_its_own_commands` at line 123; `NEVER_AS_WORKER` sits at lines 981-993 on integration (978-990 on the old base); `make lint-architecture` Check 8 (skill frontmatter: name, description, allowed-tools) is at `Makefile:466-474` on integration. `record.sh` was read in the sibling worktree `release-testing-skill` (usage at line 11, argument parser 261-297, repo check 1067): its `check` takes only `--staging`, `--repo` and `--head`.
- Count: 18 tasks checked, 0 missing files, 0 unresolved symbols, 4 unnamed-dependent groups noted, 0 plan edits.
