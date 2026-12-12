# Codebase context for the iteration-planning skill

Source: `mcp__litellm__augment_code-augment_code_search` on IronbellyOrg/IronClaude `integration` (quality_tier: primary), plus `git grep`, `git ls-tree` and direct reads in this worktree (HEAD `8ba750f63` = `origin/integration`). Pushed code only.

## Config-file precedents already in IronClaude

| Precedent | What it shows | Use for the design |
|---|---|---|
| `src/superclaude/cli/issue_watch/defaults.py` | One central JSON file `issue-watch-defaults.json` under `~/.config/superclaude`; values every repository shares (approver logins, labels, allowed owners, `owner/name` to Project node id); size cap 64 KB; login and Project-id regexes; unknown keys, wrong types, bad logins rejected with `ConfigError("config_invalid", ...)`; built-in defaults when the file is absent; module is pure (reads one file, runs no command) | model for a validated config loader, with a cap and closed key set |
| `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py` (`Settings`, `_read_json_object`) | Per-repository config files `config_dir/<subdir>/*.json` matched by `data["repo"]`, a defaults file under it, a file that is missing, too big, not a regular file or not a JSON object is ignored and built-ins are used; at most `MAX_CONFIG_FILES` files read | model for a per-repository block and a safe read |
| `src/superclaude/cli/issue_watch/cycle.py` (`Config` frozen dataclass, `validate_setup`) | validated config as a frozen dataclass; `repo` defaults to the fork | model for typed config in a script |
| `src/superclaude/cli/reflect/config.py` (`resolve_config`, `_resolve_base` "FR-6 precedence chain") | a base-branch precedence chain: CLI override, frontmatter, default | model for resolving a branch role: flag, config, live default branch |
| `src/superclaude/skills/sc-post-release-protocol/SKILL.md` Wave 1 | default branch resolved live with its source recorded; "feature branch off the auto-detected default branch; PR to the repo's own origin (resolve from `git remote -v`, never assume an owner/name)" | model for live resolution when config is silent |
| `src/superclaude/skills/ccsession-tag/models.py` | a schema-versioned JSON (`schema`, `version`, `profiles`) with a `_MINIMAL` built-in | model for a `schema` field in the config |

No file named for branch roles exists on `origin/integration`: `git grep` for "identity file" in `src`, `docs`, `tests` found nothing. The identity-file design is in flight in IronFlow (`.dev/coordinator/release-plan-20261208/briefs/01-identity-file.md`, launched 9 Dec).

## Skill size and layout precedents (SKILL.md lines on integration)

`sc-closeout-protocol` 127, `sc-coordinator-protocol` 117, `sc-git-protocol` 110, `sc-workflow-protocol` 117, `sc-issue-protocol` 242, `sc-pr-submit-protocol` 377, `sc-post-release-protocol` 354; the two oversize skills are `sc-reflect-protocol` (2,026) and `sc-adversarial-protocol` (2,990). Skill folders: `refs/` per wave, `scripts/`, `templates/`, `data/` (the issue skill has `data/estimate-table.json`).

## Where a skill's design document lives

`docs/designs/<name>.md` (for example `docs/designs/sc-closeout.md`, 753 lines) holds the design that the feature commit adds; the feature commit also touched `CHANGELOG.md`, `docs/user-guide/commands.md`, both copies of `HOW-WE-WORK.md`, `WORKER-CONTRACT.md` (never-as-worker list) and three test files (see `procedure-review.md` section 12 item 5).

## Existing neighbours the planner calls

`/sc:issue --claim` (reads blocked-by links since PR 850), `/sc:closeout`, `/sc:worktrees`, `/sc:pr-submit --monitor 3`, `/sc:workflow`, `/sc:reflect`, `/sc:coordinator`, `/sc:sweep` (read-only run snapshot).
