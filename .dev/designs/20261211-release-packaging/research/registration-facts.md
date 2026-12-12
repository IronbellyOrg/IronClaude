# Registration facts for a new command /sc:release-prep (research, read-only)

Date: 2026-12-11. Repo: /home/coder/workspaces/worktrees/IronClaude/release-packaging. All line numbers were read in this run; "UNVERIFIED" marks the rest. Paths are repo-relative.

## 1. WORKER-CONTRACT never-as-worker list
- Contract list: src/superclaude/core/WORKER-CONTRACT.md:24, bullet "**Never-as-worker list**": agent, closeout, coordinator, git, help, issue, pm, sweep, swarm-wizard, worktrees, plus pr-submit (D3). Line 20 (case 3) says a never-as-worker command's body still starts `guard refused:`. No plugin copy: plugins/superclaude/core has no WORKER-CONTRACT.md (ls).
- Developer-guide mirror: docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:991 (same list, "Deciding whether a new command can be a worker"); :993 says adding is a maintainer edit of WORKER-CONTRACT.md and of `NEVER_AS_WORKER`; :798 checklist item "Worker eligibility decided"; :386 and :2213 mention the list without naming members.
- tests/skills/test_worker_contract.py:979-991 `NEVER_AS_WORKER` = 11 strings (`/sc:agent`, closeout, coordinator, git, help, issue, pm, swarm-wizard, pr-submit, sweep, worktrees; not alphabetical).
- Tests that use it: `_check_never_as_worker` (:1275-1281) needs exactly ONE line containing `**Never-as-worker list**` and each tuple entry in backticks on that line; it runs at :1452; the negative test :2039-2048 removes each entry from the contract and expects failure.
- TRAP: `RULE_PHRASES["never-as-worker"]` (:86-92) pins the whole sentence "`/sc:agent`, `/sc:closeout`, ... `/sc:swarm-wizard` and `/sc:worktrees`, plus `/sc:pr-submit` while the answer to decision D3 ..." and `test_contract_states_rule` (:1417-1419) checks it. A new entry must change WORKER-CONTRACT.md:24 and that phrase (:89-90) together.
- No test makes a new tuple entry require "never a worker" in the command file. That sentence is asserted per command only: tests/commands/test_closeout_command.py:124 and test_coordinator_command.py:97,118. test_worktrees_command.py:253,280 pin "never-as-worker list in `~/.claude/WORKER-CONTRACT.md`". For release-prep these would be its own new test file.
- `_check_no_unattended_sections` (:1341-1349): a command with `## Unattended mode` must be a key of `UNATTENDED_EXPECT`; a never-as-worker command should have no such section.
- Closeout-only pin of the dev-guide mirror: tests/skills/test_closeout_protocol.py:4208-4214 (not forced for a new command).

## 2. Write-verb audit (tests/skills/test_worker_contract.py)
- `AUDIT_ROOTS` (:2815-2819) = src/superclaude/skills, src/superclaude/commands, src/superclaude/agents (rglob over every file). `scripts/` at the repo root is NOT scanned: answer NO. Scripts inside a skill folder ARE scanned (closeout rows key skills/sc-closeout-protocol/scripts/*.sh).
- `WRITE_VERB_RE` (:2823-2826): `git [-C x] (add|commit|push|merge|stash|update-ref|worktree add|worktree remove)` and `gh (pr|api)`, whole word, not followed by a word char or "-". `gh issue`, `git status/diff/log/merge-base` do not match.
- Table `WRITE_VERB_CLASSIFICATION` runs :2916-4309. Key = (repo-relative path, verbs joined by "+" such as "gh pr+git push", stripped line text, no line number); value = (category, one-line reason). Categories `_CATEGORY_RE` (:2828-2830): wc9-allowed, deferred:P1-P4, never-worker, no-command, read-only.
- Checks: every hit is a key (`_check_all_classified` :2880, test :4312); no stale keys (:4316); category valid and reason one line (:4327-4330); a `read-only` row is not a gh api POST (:4333-4339).
- So each new SKILL.md/ref/command line with `git add`, `git commit` or `gh pr` needs one new row, placed anywhere in the dict (closeout rows are :4237-4308 at the end). Pattern (:4240-4243), reason constant (:2894-2897):
  `(_CLOSEOUT_LANDED, "gh pr", 'json=$(gh pr view "$PR" --repo "$GH_REPO" \\'): ("never-worker", _CLOSEOUT_REASON)`, `_CLOSEOUT_REASON = "/sc:closeout is on the never-as-worker list; its pull request and issue reads and writes run only in the coordinator or person session"`.
- A line of prose that forbids the verb ("never run `git commit`") is also a hit and needs a `read-only` row. If the line text changes later, the key goes stale and fails.

## 3. Command-pair pins and generic tests
tests/commands/test_closeout_command.py asserts (line):
- :48-57 frontmatter: name, version, description, category=="workflow", complexity, mcp-servers, personas, exact argument-hint.
- :60-61 Options first cells equal `<PR>`, `--issue`, `--dispatch`; :84-88 forbidden options absent, no "--repo" in text.
- :64-81 `--entry-key`/`--issue-open` absent in src and plugin copies; STOP rules contain "an unknown flag".
- :91-104 `## STOP rules` precedes `## Activation`; five rule phrases plus "usage block" and "no write".
- :107-108 command at most 100 lines (closeout is 98).
- :111-118 Activation has `> Skill sc:closeout-protocol`, "Do NOT proceed with protocol execution using only this command file", the `~/.claude/skills/sc-closeout-protocol/SKILL.md` path and the project `.claude/skills/...` path.
- :121-124 no `## Unattended mode` heading; the text contains "never a worker".
- :127-128 no "src/superclaude/" in the command.
- :131-140 command `**Will:**`/`**Will Not:**` bullets equal the skill's `## Will Do`/`## Will Not Do` bullets.
- :151-168 plugin mirror byte-equal (skill tree, x-bit on scripts, commands/closeout.md); :64-76 reads plugin copies. The mirror assertions do not apply to a command with no plugin copy.
Generic (every command or skill):
- tests/commands/test_frontmatter_delimiters.py: every command except README starts with `---\n`.
- tests/skills/test_model_alias_policy.py:169-183: a `model:` in a command or SKILL.md must be an alias (leave it out).
- Makefile `lint-architecture` (:362-): Check 1 (:369-384) a command with `## Activation` needs dir sc-<name>-protocol or sc-<name>; Check 2 (:385-395) every skills/sc-*-protocol dir needs commands/<name>.md; Check 3/4 (:399-410) over 200 lines warns, over 500 errors; Check 6 (:414-426) a paired command needs `## Activation`; Check 8 (:430-438) SKILL.md needs `name:`, `description:`, `allowed-tools:`; Check 9 (:442-450) SKILL name must end in `-protocol` (closeout: `sc:closeout-protocol`, SKILL.md:2).
- A command with no skill must have no `## Activation` heading (tests/commands/test_worktrees_command.py:141).
- tests/unit/test_cli_doctor.py:73-84 installs all commands and skills into a temp dir; `_check_skills_installed` (src/superclaude/cli/doctor.py:331, uses `skill_activation_targets`) must resolve each command's skill.
- No generic "no src/superclaude/ path" test: per-command tests only (closeout :127, worktrees :283, issue :277, sweep :163); the rule is CLAUDE.md plus commands/README.md:14. tests/skills/test_primitive_dual_surface_lookup.py checks named sites only.
- Command-only extras in worktrees tests (:102-113, :287-294): thin-command section list, 110-line cap, no em or en dash. Not generic.

## 4. Routing
- src/superclaude/core/HOW-WE-WORK.md: level-table block (markers `<!-- level-table:v1 -->`, copied byte-equal into core/CLAUDE.md, tests/core/test_claude_md_routing_block.py; recopy only if the level table is edited); "Other commands" table :288-311 (markers :292, :309; closeout row :297; worktrees :305); section 3.13 prose table :227-238 (Release boundary :236, Tagged-release :237 `/sc:post-release`); routing table markers :321 and `<!-- /routing-table -->`, header :323, rows :325-354; `post-release` row :353 (level "-", changes_files yes, section "3.13").
- Plugin byte copy plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md: `diff -q` says identical now; enforced by tests/commands/test_routing_plugin_parity.py:38 (filecmp shallow=False).
- tests/core/test_how_we_work_routing_table.py:27-38 `_OTHER_COMMANDS` = {closeout, coordinator, git, graph, impact, issue, sweep, worktrees, agent, pm}. `test_other_commands_membership_and_live_references` (:283-299) requires the Other-commands token set to EQUAL it and bars help, cli-eval, init-lite, post-release, validate-tests from that table. A row added to Other commands needs `_OTHER_COMMANDS` edited; a routing-table row (like post-release) does not.
- Row checks for a new routing row: 8 cells, ASCII, no pipe (:184-189); id kebab and unique (:192-197; `_EXPECTED_IDS` :58-89 is a floor, new ids allowed); level in `[1-3]|-`, changes_files in {no, yes, asks first} (:199-203); every backticked `/token` in steps and notes must exist as a command or skill (:205-209); every `--flag` in notes must exist in the nearest named command (:251-263; clauses split on ";"); `mandatory_flags` must name real step labels and flags (:302-); section references must be real headings (:323).
- No test needs an "owner" word or a "not /sc:release-split" sentence (grep: no hits). 3.13 prose rows are pinned only for existing ids (:634-647).
- tests/recommend/test_routing_refresh.py:37 `_POST_REFRESH_ADDITIONS` = {closeout, coordinator, graph, impact, issue, spec-panel-stoprule, sweep, worktrees}; `test_command_dispositions_trace_appendix_c_and_inventory` (:631-662) asserts shipped command files minus that set equal the frozen active set. A new command file without an entry FAILS: add `release-prep`.
- tests/recommend/fixtures/routing_refresh_cases.json: frozen at 47 commands (test :168); closeout and worktrees are absent (grep count 0); only S23 (git) and S26 (agent) use an "other" route. No fixture edit for a new command.

## 5. Plugin mirror
- src/superclaude/commands/README.md:9 (item 3): "If you changed `help.md`, `recommend.md`, `workflow.md`, `implement.md`, `git.md` or `closeout.md`, copy it byte-for-byte to `plugins/superclaude/commands/` (parity tests check these six ...)". Item 4 (:10): "If you added a command, add its row to the routing table ... (or to its "Other commands" table)". Item 6 (:14): no `src/superclaude/...` path in a command.
- Counts: src/superclaude/commands has 40 entries = 38 command .md + README.md + __init__.py; plugins/superclaude/commands has 23 entries = 22 .md + __init__.py.
- Mirror NOT required: issue, sweep, worktrees, coordinator, graph, impact, post-release, release-split exist only in src. Parity tests: tests/commands/test_routing_plugin_parity.py:41-47 (help, recommend, workflow, implement, git) plus closeout in test_closeout_command.py:151-168. No test demands a full mirror. (README says "six"; the parity test file lists five, the sixth is closeout elsewhere.)

## 6. Docs
- docs/user-guide/commands.md:11: "**Command count**: `master` ships 38 commands." with four named additions after v6.1.0. No test pins it (grep of tests, scripts, Makefile for "38 commands" and "Command count": none). Becomes 39 by hand.
- Index row pattern: commands.md:107 (closeout) under "### 8. UTILITIES" table (Command | Purpose | File | Changes files?). Section pattern: "### `/sc:closeout` - Settle a Merged Pull Request" at :391-431 (When to use, Syntax, Options table, What it does, What it writes, The result, Who may run it, Examples, MCP servers).
- docs/user-guide/flags.md:250 "### Closeout Command Flags (`/sc:closeout`)", table Argument | Purpose | Values (:252-258), closing sentence :258.
- CHANGELOG.md:5 `## [Unreleased]`, first entry at :7 is a `### ` heading. New-command style at :136: "### New command: `/sc:closeout` and the `sc-closeout-protocol` skill (issue 668)" with one bullet (:138).

## 7. Installer
- None by name: grep for closeout and sc-closeout-protocol in src/superclaude/cli, tests/unit/test_cli_install.py and tests/cli returned no hits. Commands are found by glob (src/superclaude/cli/install_commands.py:13 `_EXCLUDE_FILES = {"README.md"}`, :41-43, :176-178); skills by directory (tests/cli/test_install_retired_files.py:88). `scripts/release_prep.py` at the repo root is never installed (outside src/superclaude). tests/unit/test_cli_install.py:304 lists template names only.

## 8. Skill folder pins, template, developer guide
- tests/skills/test_closeout_protocol.py (closeout-only): :3787-3804 frontmatter name `sc:closeout-protocol`, allowed-tools `Read, Write, Edit, Bash`, headings `## Will Do`, `## Will Not Do`, `## Error handling`, SKILL.md under 500 lines (now 125); :3812-3828 every file in the `## Files of this skill` table exists and every file is named, 12 files, globs refs/*.md templates/*.md scripts/*.sh scripts/*.txt plus LICENSE and PROVENANCE.md; :3831-3849 stop codes and why tokens match the Error table.
- skill_template at src/superclaude/templates/documents/skill_template.md is a research-task skill template (frontmatter name, description :3-5; sections "Why This Process Works", "Input", "Depth Tiers", "Stage A/B"); it is not a pattern for a protocol SKILL.md and nothing enforces it. The dev guide is the usable source.
- Dev guide 5.2 (:535-573): required frontmatter `name`, `description`, `allowed-tools`; optional category, complexity, mcp-servers, personas, argument-hint. 5.10 checklist (:781-): thin command (~80-150 lines) with `## Activation` invoking `Skill <skill-name>`; SKILL.md frontmatter; under 500 lines; Purpose and Will Do / Will Not Do; refs/ for detail; "Routing row added to the guide"; no `src/superclaude/...` paths; "Worker eligibility decided"; no Orca dispatch (WC-8); outward defaults off.
- Dev guide 3.6 "Registering a New Command" (:382-386) is prose, not numbered: "register it in `src/superclaude/core/HOW-WE-WORK.md` ... add one row to the "Other commands" table. Then copy the guide byte-for-byte to `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` (and, if you edited the level table, re-copy it into `src/superclaude/core/CLAUDE.md`), run `make sync-dev` and `make verify-sync`, and run `uv run pytest tests/core tests/commands` ... No other framework file needs registering: `/sc:help` lists installed commands live." :386: the never-as-worker list "changes only through the maintainer edit" of section 7.7.

## 9. How /sc:worktrees runs its repo script
- src/superclaude/commands/worktrees.md (93 lines): `allowed-tools: Bash` (:10); no `## Activation` (sections :19, :23, :32, :44, :48, :58, :67, :71, :88). STOP rules :44-46: "When `scripts/worktree_cleanup.py` does not exist at the top of the current git checkout (found with `git rev-parse --show-toplevel`), print "`/sc:worktrees` runs only inside an IronClaude checkout that has `scripts/worktree_cleanup.py`" and stop, running nothing." "What it runs" :48-56: `uv run --no-project python scripts/worktree_cleanup.py <verb> ...` from the checkout top, "No skill is activated", exit codes 0, 64, 69.
- Pinning tests (file names): tests/commands/test_worktrees_command.py (stop sentence :127-131, run line and no skill :134-141, 110-line cap :293-294); tests/worktree_cleanup/ (test_runner.py, test_verbs.py, test_rules.py, test_safety.py, test_removal.py, test_archive.py, test_pipeline.py, test_facts.py, test_git_facts.py, test_automation_definition.py, conftest.py); tests/core/test_how_we_work_worktree_policy.py.

## 10. File count for a new command plus skill
New files (6): src/superclaude/commands/release-prep.md; src/superclaude/skills/sc-release-prep-protocol/SKILL.md (plus any refs/templates in that folder, counted as the folder); scripts/release_prep.py; tests/commands/test_release_prep_command.py; tests/skills/test_release_prep_protocol.py; a test file for the script (for example tests/release_prep/test_release_prep.py).
Edited files (9 certain): src/superclaude/core/WORKER-CONTRACT.md; tests/skills/test_worker_contract.py (tuple :979, RULE_PHRASES :89-90, plus classification rows if verbs appear); src/superclaude/core/HOW-WE-WORK.md; plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md; tests/recommend/test_routing_refresh.py; docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md; docs/user-guide/commands.md; docs/user-guide/flags.md; CHANGELOG.md.
Edited only if the route goes into Other commands: tests/core/test_how_we_work_routing_table.py (`_OTHER_COMMANDS`). Core/CLAUDE.md only if the level table changes.
Total: 15 distinct files (16 with the Other-commands route). Not touched: any plugin command or skill copy, installer code, routing fixture JSON, commands/README.md, the Makefile.
