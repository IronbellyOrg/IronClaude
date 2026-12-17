# The Plugin Mirror

`plugins/superclaude/` is a second install path: a hand-kept, partial copy of the primitives in `src/superclaude/`. This page says what it holds, which files are tied to the source by a test, and what to do when you change a source primitive. It is for an engineer who edits commands, skills, agents or hooks.

Every line reference is to tag `v6.4.0` (commit `f06c16c61`). Counts were taken from the tree at that tag. Anything not read there is marked `[UNVERIFIED]`.

## What it is

- The source of truth is `src/superclaude/`. `superclaude install` reads it, and `make sync-dev` copies it to `.claude/` (`Makefile:108-167`, which names no plugin path).
- `plugins/superclaude/` is not written by `make sync-dev` and is not checked by `make verify-sync`; a person keeps it up to date. `plugins/superclaude/` has 146 tracked files (`git ls-files plugins`).
- `make build-plugin` runs `scripts/build_superclaude_plugin.py` (`Makefile:68-71`). It copies `agents`, `commands`, `hooks`, `rules`, `scripts` and `skills` from `plugins/superclaude/` into `dist/plugins/superclaude/` and renders manifests (`scripts/build_superclaude_plugin.py:74-90`; the folder list is at line 76).

Defect at the tag, read from source and not run: the build script opens `plugins/superclaude/manifest/metadata.json` and two template files in that folder unconditionally (`scripts/build_superclaude_plugin.py:18,22,84,89`), and no `plugins/superclaude/manifest/` folder exists in the tree (`ls plugins/superclaude` lists `agents commands core examples hooks mcp modes rules scripts skills`; `git ls-files plugins` has no path with `manifest`). `make build-plugin` is therefore expected to fail at the tag `[UNVERIFIED: not run; the post-release writers may not run make]`.

## What it holds

| Kind | In the plugin copy | In `src/superclaude/` | Evidence |
|---|---|---|---|
| Commands | 22 | 41 | `docs/testing/release/plugin-drift.md:78` (`commands=22 skills=7 agents=20 hook_scripts=15`); counts re-taken at the tag |
| Skills | 7 | 33 | the same line |
| Agents | 20 | 45 | the same line |
| Hook scripts | 15 | 20 | the same line |

The 19 commands not in the plugin copy are `adversarial`, `auggie-review`, `cleanup-audit`, `cli-eval`, `coordinator`, `graph`, `impact`, `init-lite`, `issue`, `post-release`, `pr-submit`, `release-prep`, `release-split`, `release-testing`, `release`, `swarm-wizard`, `sweep`, `validate-tests` and `worktrees`. Every plugin command and agent has a source twin. The plugin skills are `confidence-check`, `sc-closeout-protocol`, `sc-git-protocol`, `sc-implement-protocol`, `sc-recommend`, `sc-spec-panel-stoprule-protocol` and `sc-workflow-protocol`.

The plugin also carries `core/` (six files: `BUSINESS_PANEL_EXAMPLES.md`, `BUSINESS_SYMBOLS.md`, `CODEGRAPH.md`, `PRINCIPLES.md`, `RESEARCH_CONFIG.md`, `RULES.md`), `modes/`, `mcp/`, `examples/` and `rules/prompts/`. `plugins/superclaude/core/` has no `WORKER-CONTRACT.md` and no `CLAUDE.md` (directory listing at the tag). The one plugin file with no source twin that the drift record names is `skills/sc-recommend/refs/HOW-WE-WORK.md` (`plugin-drift.md:7`), which is the routing guide copied byte for byte from `src/superclaude/core/HOW-WE-WORK.md` (`src/superclaude/commands/README.md:11`).

## How far it has drifted

A twin is a plugin file whose same relative path exists under `src/superclaude/`. At the tag there are 145 twins and 48 of them differ from the source file byte for byte (a `cmp` of every plugin file against its twin). The 48 are listed, one path per line, in `docs/testing/release/plugin-drift.md`. The test `tests/skills/test_release_testing_baselines.py` fails when a plugin file that differs is not on the list, when a listed file now matches or is gone (shrink the list), or when a count changes (`plugin-drift.md:9`; `tests/skills/test_release_testing_baselines.py:1-7`). So the list is a baseline of known drift, not a promise to fix it.

One difference is deliberate: `plugins/superclaude/commands/spec-panel.md:266` reads the review-loop prompts from `${CLAUDE_PLUGIN_ROOT}/rules/prompts/document_review_loop_prompts.md` when `~/.claude/rules/` is absent, as on a plugin-only install. The source command has no such fallback.

## What is held equal by a test

| Pair | Test |
|---|---|
| Six commands: `help`, `recommend`, `workflow`, `implement`, `git`, `closeout`, plus the skill folders they need (`closeout` also needs `sc-closeout-protocol`) | parity tests named in `src/superclaude/commands/README.md:9`; `tests/commands/test_routing_plugin_parity.py:1-6` for the `sc-recommend` skill and the routing guide |
| Seven hook scripts: `codegraph-session-start.sh`, `block-bare-python.sh`, `require-orca-worktree-agent.sh`, `run-ledger-record.sh`, `launch-job-identity.sh`, `launch-level-guard.sh`, `launch-level-pre-push.sh` | `tests/cli/test_install_hooks.py:733,792,858,869,977,1142,1160` |
| The four counts and the drift list | `tests/skills/test_release_testing_baselines.py` |

The other eight plugin hook scripts have no byte-equality test in `tests/cli/test_install_hooks.py` at the lines read `[UNVERIFIED: other tests were not searched]`.

## When you change a source primitive

1. Edit under `src/superclaude/`, run `make sync-dev` and `make verify-sync` (`src/superclaude/commands/README.md:7-8`).
2. If it is one of the six commands, copy it byte for byte to `plugins/superclaude/commands/`; for `closeout.md`, copy the skill folder `sc-closeout-protocol` too (`README.md:9`).
3. If you edited `src/superclaude/core/HOW-WE-WORK.md`, copy the whole file to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` and recopy its level table into `src/superclaude/core/CLAUDE.md` (`README.md:11`).
4. If it is one of the seven hook scripts, copy it to `plugins/superclaude/hooks/scripts/`.
5. For anything else the plugin copy already holds, a copy is optional; if you make or fix a copy, remove it from the drift list in `docs/testing/release/plugin-drift.md` so the baseline test passes. If you change a plugin file that is not on the list and it now differs from its twin, add it to the list.
6. Never write a `src/superclaude/...` path in a primitive that tells an agent to read another primitive (`README.md:12`; `CLAUDE.md` rule "Never Hardcode `src/superclaude/` Paths").
