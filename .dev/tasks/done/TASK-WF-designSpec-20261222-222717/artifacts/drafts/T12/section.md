## 8. Development Workflow

This section is for someone who changes a command, skill or agent in this repository. It says where to edit, how to copy the change to the dev copy, how to add a new component, which tests guard the primitives and how this guide is kept true.

### 8.1 Source of Truth

Every command, skill and agent is edited under `src/superclaude/`. These are the folders that matter for the workflow:

```text plain
src/superclaude/
  commands/        command .md files
  skills/          skill folders (SKILL.md, refs/, scripts)
  agents/          agent .md files
  core/            core files (CLAUDE.md, HOW-WE-WORK.md, WORKER-CONTRACT.md, ...)
  hooks/           hook scripts and hooks.json
  templates/       templates
  output-styles/   output styles
```

`superclaude install` copies the source to `~/.claude/` for every project (see [section 1.4](#14-where-the-files-live)). `make sync-dev` copies the skills, agents, commands, hooks, templates and output styles to the project `.claude/` folder, so Claude Code reads your change in this checkout. It does not copy the core files.

The `.claude/` copies are output. Git ignores them apart from `.claude/settings.json` and a few cache files, and a pre-commit hook named `block-claude-generated-mirrors` rejects staged files under `.claude/skills`, `.claude/agents`, `.claude/commands`, `.claude/hooks` and `.claude/templates`. Make the lasting change in `src/superclaude/`.

`plugins/superclaude/` is a separate, hand-kept, partial copy for plugin installs. Neither `make sync-dev` nor `make verify-sync` touches it. [The plugin mirror page](plugin-mirror.md) says what it holds, which files a test ties to the source and what to do after you change a source primitive. This guide keeps no plugin file counts.

### 8.2 Sync Workflow

After you edit under `src/superclaude/`, copy the change to `.claude/` and check that the two sides agree:

```bash plain
make sync-dev
make verify-sync
```

`make sync-dev` puts each command at `.claude/commands/sc/<name>.md`, each skill folder at `.claude/skills/<name>/` and each agent at `.claude/agents/<name>.md`. It stops with an error when `src/superclaude/output-styles/pragmatic-helper.md` is out of date. Regenerate that file with `uv run python src/superclaude/cli/pragmatic_helper.py --write`.

`make sync-dev` only adds and overwrites; it never deletes. When you rename or delete a source file, delete its old copy under `.claude/` yourself, because `make verify-sync` reports a `.claude/` file that has no source twin and fails.

`make verify-sync` compares the skills, agents, commands, hooks, templates and output styles in both directions, checks that each hook script is listed in the installer's `_FRESHNESS_SCRIPTS`, and exits with an error when anything differs. It also reports a folder under `.claude/skills/` that has no source folder and no `SKILL.md`: a skill evaluation workspace belongs under `.dev/eval-workspaces/<name>/`.

If you iterate by editing the `.claude/` copy directly, copy the change back to the same file under `src/superclaude/` before you run `make sync-dev`, because `make sync-dev` copies from `src/superclaude/` and overwrites your `.claude/` edit. Then run `make verify-sync`.

Run `make verify-sync` before you commit. CI runs `make sync-dev` and then `make verify-sync`, so a difference fails that CI step.

### 8.3 Creating a New Component: Full Workflow

[Section 2](#2-quick-start) builds a small example of each kind. This is the full path for a real component, in order.

1. **Create the files under `src/superclaude/`.** Create only the ones your component needs:

   ```text plain
   src/superclaude/commands/<name>.md
   src/superclaude/skills/sc-<name>-protocol/SKILL.md
   src/superclaude/skills/sc-<name>-protocol/refs/<topic>.md
   src/superclaude/agents/<agent-name>.md
   ```

   A command that hands its work to a skill has an `## Activation` section and a skill folder named `sc-<name>-protocol` ([section 1.3](#13-the-activation-pattern)). The anatomy of each file is in [section 3.1](#31-anatomy-of-a-command-file), [section 4.1](#41-anatomy-of-an-agent-file) and [section 5.1](#51-anatomy-and-naming-of-a-skill).

2. **Satisfy the architecture check.** `make lint` runs `lint-architecture` before `ruff check`, and CI runs `make lint-architecture` as its own step. For commands and skills it enforces these rules:

   - A command file that holds `## Activation` needs a skill folder named `sc-<name>-protocol` or `sc-<name>`.
   - Every folder named `sc-*-protocol` needs a command file `<name>.md` that holds `## Activation`.
   - The `SKILL.md` of each `sc-*-protocol` folder has `name:`, `description:` and `allowed-tools:` lines, and its `name:` ends in `-protocol`.
   - A command file over 200 lines is a warning, and one over 500 lines is an error.

3. **Decide worker eligibility.** If a command will accept `--unattended`, write its `## Unattended mode` section and add an entry for it to the `UNATTENDED_EXPECT` dict in `tests/skills/test_worker_contract.py`. [Section 3.6](#36-registering-a-new-command) lists the other places in that file, and [section 7.7](#77-orca-orchestration-commands-as-workers) gives the rules. Run the command once without `--unattended` to confirm that its prompts, outputs and outward defaults are unchanged, because without the flag a command behaves exactly as it does for a person today (`~/.claude/WORKER-CONTRACT.md`, "Command-side rules"). Keeping a command off workers entirely is a maintainer edit of the worker contract, also described in section 7.7. Text in a new skill, command or agent file that holds a git write verb or a `gh pr` or `gh api` line needs an entry in `WRITE_VERB_CLASSIFICATION` in the same test file (see the table in [section 8.4](#84-keeping-this-guide-correct)).

4. **For an agent, add the model line and the body pin.** Give the agent a `model:` line ([section 4.1](#41-anatomy-of-an-agent-file)). Then print the hash of its body, which is the text after the closing `---` of the frontmatter:

   ```bash plain
   awk 'f>=2{print} /^---$/{f++}' src/superclaude/agents/<agent-name>.md | sha256sum
   ```

   Put the printed hash into the table `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py` as the row for the new agent. The failure messages of that file say that a change needs the issue 769 owner's yes before the pin is refreshed, so ask for it before you add a row for a real agent.

5. **For a command, register it in the routing guide.** Add it to `src/superclaude/core/HOW-WE-WORK.md`: to the row of the job that uses it, to a new job row, or to the "Other commands" table. [Section 3.6](#36-registering-a-new-command) gives the steps, including the `_OTHER_COMMANDS` set in the test, the plugin copy of the guide, the level-table copy and the tests that check them. `/sc:help` needs no entry. A skill or an agent needs no entry in that guide, and the installer finds commands, skills and agents by scanning the source folders, so there is no list of them to edit.

6. **Sync and verify.**

   ```bash plain
   make sync-dev
   make verify-sync
   ```

7. **Try it in Claude Code.** Invoke the command, skill or agent with the arguments its file documents. Check that it does what it says, that a missing or wrong argument is handled, and that it does not do what its boundaries say it will not do. [Section 2.4](#24-sync-and-test) shows the sequence on a small example.

8. **Run the checks.** The second line below runs the test folders and files that guard commands, agents and the worker contract. `make test` runs the whole suite (`uv run pytest`).

   ```bash plain
   make lint
   uv run pytest tests/core tests/commands tests/agents tests/skills/test_worker_contract.py tests/skills/test_model_alias_policy.py
   make test
   ```

9. **Check the plugin copy.** A new file has no twin under `plugins/superclaude/`. Copy a new command there only when `src/superclaude/commands/README.md` lists it. When you change a file that does have a twin, follow "When you change a source primitive" on [the plugin mirror page](plugin-mirror.md#when-you-change-a-source-primitive).

10. **Commit.** Stage the files under `src/superclaude/` and the test files you changed, never a `.claude/` copy. Write the message in Conventional Commits form, for example `feat: add /sc:my-command with its skill`. The `conventional-pre-commit` hook checks the message when you commit.

### 8.4 Keeping this guide correct

Two kinds of test keep the repository and this guide true. Tests on the primitives fail when a new or edited command, skill or agent breaks a repository rule. The `test_guide_` block fails when this guide drifts from the source.

**Tests that guard the primitives.** Run the ones that apply before you commit; the last column says when.

| Test file | What it pins | Touch it when |
|---|---|---|
| `tests/skills/test_worker_contract.py` | The worker contract text; which commands have an `## Unattended mode` section (the keys of `UNATTENDED_EXPECT`); the commands that are never dispatched as workers (`NEVER_AS_WORKER`); and an audit of every skill, command and agent file for `git add`, `commit`, `push`, `merge`, `stash`, `update-ref`, `worktree add` and `worktree remove`, and for every `gh pr` and `gh api` line, reads included (`WRITE_VERB_CLASSIFICATION`). | You add or remove an `## Unattended mode` section. You add, edit or remove a line of that kind in a skill, command or agent file: an entry is keyed by file, verb and the exact line, so editing the line makes its entry stale and fails `test_classification_table_has_no_stale_entries`. You change a contract rule. |
| `tests/agents/test_agent_frontmatter_policy.py` | Which agents carry the three Artifact tools in `disallowedTools` (the test names the set, so a new agent must not carry all three there); `omitClaudeMd: true` only on three validators; no `memory: project`; no `Skill` tool on `rf-qa` and `rf-qa-qualitative`; and one sha256 body pin per agent file (`_BODY_SHA256`). | You add an agent (add its pin) or edit an agent body (refresh its pin). The failure messages say the change needs the issue 769 owner's yes. |
| `tests/skills/test_model_alias_policy.py` | Which `model:` values a file may carry (a skill or command: `opus`, `sonnet`, `haiku` or `inherit`; an agent also a ccsession tier id or a gateway model id, with exact values pinned for a few agents); a `model:` line in every agent file; the same `model:` line in each plugin agent copy as in its source; an `effort:` the named model accepts; tier and gateway ids only in allowed folders. | You add an agent, or change a `model:` or `effort:` line or a model name in a primitive. |
| `tests/commands/test_frontmatter_delimiters.py` | Every distributable command file opens with a `---` line. | You add a command. |
| `tests/core/test_how_we_work_routing_table.py` | The marker blocks and tables of `src/superclaude/core/HOW-WE-WORK.md`: each command, skill and flag a row names exists, and the "Other commands" table equals the `_OTHER_COMMANDS` set. | You register a command or change a row ([section 3.6](#36-registering-a-new-command)). |
| `tests/core/test_claude_md_routing_block.py` | The level table in `src/superclaude/core/CLAUDE.md` is byte-equal to the one in `src/superclaude/core/HOW-WE-WORK.md`, and `BASH_INSPECTION_POLICY.md` is the only `@` import. | You edit the level table. |
| `tests/commands/test_routing_plugin_parity.py` | The plugin copy of the `sc-recommend` skill equals the source plus a byte copy of the routing guide, and `help`, `recommend`, `workflow`, `implement` and `git` are byte copies in `plugins/superclaude/commands/`. | You edit the routing guide, the `sc-recommend` skill or one of those five commands. |
| `tests/skills/test_primitive_dual_surface_lookup.py` | At the sites it lists, a lookup of an installed skill or agent names both the `~/.claude/` copy and the project `.claude/` copy. | You edit one of those lookups or write a new lookup of the same kind ([section 1.5](#15-path-rules-for-primitives)). |
| `tests/skills/test_mcp_proxy_names.py` | A line that names the direct Auggie search tool also names its `mcp__litellm__` proxy twin, and a `tools:` or `allowed-tools:` line that lists a direct Tavily tool also lists its proxy twin. | You add an MCP tool to a primitive's tool list. |
| `tests/agents/test_tavily_tool_parity.py` | A Tavily tool that an agent or skill names in its text is declared in its frontmatter tool list, and a file that documents Tavily tools declares exactly the ones it names. | You add or remove a Tavily tool in an agent or skill. |
| `tests/skills/test_release_testing_baselines.py` | The plugin files that differ from their `src/superclaude/` twin are the ones listed in `docs/testing/release/plugin-drift.md`. | You change a plugin file, or a source file that has a plugin twin. |
| `tests/docs/test_post_release_docs.py` | The `test_guide_` block, which checks this guide, and tests of the changelog entries and user guide text for `/sc:post-release` and `/sc:release-prep`. | You change this guide or a convention it teaches (see below). |

**The `test_guide_` block.** It is every function named `test_guide_...` in `tests/docs/test_post_release_docs.py`, so `-k test_guide_` selects it. It reads this guide and the source files, and checks that:

- the five headings other documents link to keep their exact text, and every table-of-contents link points at a heading that exists;
- the guide's single line for the never-as-worker list is one physical line and matches `src/superclaude/core/WORKER-CONTRACT.md`;
- running text holds no count of source files, no release tag or version fact base, no old size range and none of the old wrong sentences;
- every fenced example has a label, an example of an installed primitive never contains `src/superclaude/`, an agent example states a `model:` line, a command example carries the `## Activation` block and invokes a skill example of the same name, the frontmatter in examples parses, a skill example uses the `sc:<name>-protocol` name (a short list of named exceptions aside), section 10 copies no frontmatter, and the `complexity`, `mcp-servers` and `category` values in a command example occur in a real command;
- the section on skills names `disallowed-tools` and links the Claude Code skills page;
- every inline code path in running text that starts with `src/superclaude/`, `tests/`, `docs/` or `plugins/` exists in the repository (a path with `<`, `>`, `*`, `{`, `}` or `...` is skipped).

A failure prints the heading, the line number and the matched text of each hit, in the form `line 812 under ### 9.1 Command Design: the text`. Run the block with:

```bash plain
uv run pytest tests/docs/test_post_release_docs.py -k test_guide_ -v
```

**Fail, then pass.** A new check in the block has to be seen failing before you trust it. The test file reads this guide through `ROOT`, which is the repository unless the environment variable `POST_RELEASE_DOCS_ROOT` names another folder, and the guide must sit in that folder at the same relative path. The source files the block checks are always read from the repository. So save an earlier copy of the guide in a temporary folder, run the block against it and expect the new check to fail, then run it against the current guide and expect it to pass:

```bash plain
mkdir -p /tmp/old-guide/docs/developer-guide
git show <earlier-commit>:docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md > /tmp/old-guide/docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md
POST_RELEASE_DOCS_ROOT=/tmp/old-guide uv run pytest tests/docs/test_post_release_docs.py -k test_guide_
uv run pytest tests/docs/test_post_release_docs.py -k test_guide_
```

A new test in the block is named `test_guide_...` and reads the guide through `_guide_text()`, not through a saved constant, because one test in the file replaces `ROOT` while it runs.

**The ledger.** The evidence ledger of the guide rewrite is the file `guide-evidence.md` in the artifacts folder of the work package that rewrote the guide. It has a claim ledger, a corrections table and a run log. Every checkable statement of the guide (a count, a value set, a rule a test pins, a Claude Code behaviour, a repository path, a command or make target, a worker-contract rule) has a row with the guide heading, a short quote, a class, the evidence, a verifier and a result of `OK`, `FIXED` or `REMOVED`. The evidence is a file and line, the exact read-only command with its output, or a documentation URL with the quoted sentence and the fetch date. The guide never links to the ledger.

**When to update the guide.** Change the guide in the same commit as the change that makes a statement in it false. That is the case when you:

- rename, move or delete a file the guide names by path (`test_guide_inline_repo_paths_exist` fails);
- change the commands that the worker contract lists as never dispatched as workers (the guide's line must match);
- change a `complexity`, `mcp-servers` or `category` value that an example uses (`test_guide_example_values_exist_in_real_commands` fails);
- change a convention the guide teaches: the Activation block, a registration step, a make target, a test named above or a worker rule it cites by id.

Update the ledger row of each changed statement in the same commit. A pre-commit hook runs markdownlint with `--fix` on Markdown files, this guide included; its rules are in `.markdownlint.json`.

### 8.5 Plugin Build Workflow (Future)

The plugin build targets exist, but as the script is written today the build cannot run. Read this before you rely on them.

- `make build-plugin` runs `scripts/build_superclaude_plugin.py`. It copies the folders `agents`, `commands`, `hooks`, `rules`, `scripts` and `skills` from `plugins/superclaude/` into `dist/plugins/superclaude/` and then fills in manifest templates. Its input is the hand-kept plugin copy, not `src/superclaude/`, so a change in `src/superclaude/` reaches a build only after someone copies it to `plugins/superclaude/` ([plugin mirror page](plugin-mirror.md)).
- The script reads three files from the `manifest` folder of `plugins/superclaude/`, listed below: the first before it copies anything, the other two when it renders the manifests. That folder does not exist in this checkout, so the build stops at its first read.
- `make sync-plugin-repo` runs `make build-plugin` first. It then copies the built `agents`, `commands`, `hooks`, `scripts`, `skills` and `.claude-plugin` folders with `rsync -a --delete` into the folder named by `PLUGIN_REPO`, which defaults to `../SuperClaude_Plugin` and must already exist. `--delete` removes files in the target that the build does not hold, so do not edit that repository by hand.

```text plain
plugins/superclaude/manifest/metadata.json
plugins/superclaude/manifest/plugin.template.json
plugins/superclaude/manifest/marketplace.template.json
```

Until the build runs, treat the plugin as a hand-maintained copy: edit `src/superclaude/` first, then copy to `plugins/superclaude/` as the plugin mirror page says.

