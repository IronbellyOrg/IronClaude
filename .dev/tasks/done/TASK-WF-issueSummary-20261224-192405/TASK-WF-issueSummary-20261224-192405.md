---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-issueSummary-20261224-192405
version: "1"
priority: Medium
created_date: "2026-12-24"
---

# Correct the wrong names, instructions and stale numbers of issue 1689

Source: ./source.md
Goal: The fifteen problems of issue 1689 are corrected in the source files, their plugin copies, the developer guide and the tests that pin them.

## Constraints

- Edit `src/superclaude/`, `plugins/superclaude/`, `docs/`, `tests/`, `CLAUDE.md`, `README.md` and `Makefile` only as the tasks name them. Never edit or stage anything under `.claude/`; `make sync-dev` writes the local copies.
- Keep each edit in place where the line count can stay the same: the developer guide cites line numbers of several of these files.
- Where a plugin copy is byte-identical to its source today (the stoprule `SKILL.md` and `agent.md`), keep it byte-identical.
- The owner approved, on 2026-12-24 in chat, rewording the two texts that tests lock, with the words "1689 - yes". Quote those words and the date in the comment beside each fingerprint you change.
- A test (`tests/skills/test_worker_contract.py`) flags any unlisted line under `src/superclaude/{skills,commands,agents}` that names a git write verb or `gh pr`. Write new wording there without those words.
- Do not delete either unread reference file of the adversarial skill; two tests depend on them.
- Do not run `superclaude install`, do not copy files into `~/.claude`, and make no paid model call.
- While building, run only the test files the change affects. Run the full test suite once, at the end.
- Do not change `src/superclaude/pr_submit/merge_guard.py` or the stoprule command file.

## Phase 1: Behaviour fixes

## Task 1: Give the stoprule skill the name its command asks for

Change line 2 of `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` and of `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` to `name: sc:spec-panel-stoprule-protocol`. In `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md`, section "5. Skills Deep Dive", remove the table row for this skill and change "Six skills do not follow it" to "Five skills do not follow it". In `tests/docs/test_post_release_docs.py` remove the entry from `SKILL_NAME_EXCEPTIONS`. Leave `src/superclaude/commands/spec-panel-stoprule.md` unchanged: line 14 asks for the new name, and line 274 loads the skill by its folder name, which the issue says keeps working.

Covers: REQ-1689001

Acceptance criteria:
- Both `SKILL.md` files have `name: sc:spec-panel-stoprule-protocol` and are byte-identical to each other.
- The developer guide lists five exceptions and the test tuple holds the same five.
- `tests/skills/test_spec_panel_stoprule.py`, `tests/skills/test_spec_panel_stoprule_unattended.py` and `tests/docs/test_post_release_docs.py` pass.
- Start state: none, launch path unchanged: src/superclaude/commands/spec-panel-stoprule.md:14

## Task 2: Say that crash recovery is read-only by instruction, and narrow what it pre-approves

In `src/superclaude/skills/sc-crash-recovery/SKILL.md`: remove `Bash(find *)`, `Bash(git stash *)`, `Bash(git branch *)`, `Bash(git diff *)` and `Bash(git log *)` from the `allowed-tools` line, and keep the other entries. Reword the sentence on line 13 and the bullet on line 150 so that both say read-only is an instruction this skill gives, and that `allowed-tools` only pre-approves tools and blocks nothing. The last two entries are removed because both commands accept `--output=<file>`. Claude Code already runs read-only forms of `find` and `git` without a prompt (https://code.claude.com/docs/en/permissions, section "Read-only commands"). `tests/skills/test_worker_contract.py` stores the old `allowed-tools` line in its classification table (the entry for this skill keyed `git stash`, around line 3769): delete that entry, because the line it stores no longer holds `git stash`.

Covers: REQ-1689002

Acceptance criteria:
- Neither sentence claims that `allowed-tools` enforces anything.
- Line 4 holds no `find`, `git stash`, `git branch`, `git diff` or `git log` pattern.
- `tests/skills/test_worker_contract.py`, `tests/unit/test_crash_recovery_bootstrap.py` and `tests/unit/test_cli_install.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-crash-recovery/SKILL.md:4

## Task 3: Make the LIGHT tier say one thing

The owner decided on 2026-12-24, in chat: "1689 - quick check no tests". A LIGHT task gets a quick scope check and a sanity check, runs no tests and starts no checking agent. In `src/superclaude/skills/sc-task-protocol/SKILL.md`: under "LIGHT Execution" say in the existing sanity-check step that no tests run and no checking agent starts unless the Critical Path Override applies; change the LIGHT row of the verification table from "Skip verification" to "Scope and sanity check only, no tests"; and in the LIGHT example near line 363 change "Quick sanity check only" to name both checks. Leave the Critical Path Override as it is. In `src/superclaude/commands/task.md` and `plugins/superclaude/commands/task.md`, extend the LIGHT bullet under "## Execution" with the same words, naming the folders `auth/`, `security/`, `crypto/`, `models/`, `migrations/` instead of the override (N2). Write `./artifacts/t3-light-decision.md` holding the quoted decision, its date and the link https://github.com/IronbellyOrg/IronClaude/issues/1689.

Covers: REQ-1689003

Acceptance criteria:
- The skill's verification table, its LIGHT steps, its LIGHT example and both `task.md` LIGHT bullets all say: scope check, sanity check, no tests.
- The LIGHT steps and both bullets say no checking agent unless the Critical Path Override applies (the bullets name its folders instead, N2), and the two bullets are the same words.
- `./artifacts/t3-light-decision.md` quotes the decision word for word.
- `tests/core/test_how_we_work_routing_table.py`, `tests/commands/test_impact_command.py` and `tests/skills/test_worker_contract.py` pass.
- Start state: none, launch path unchanged: src/superclaude/commands/task.md:102

## Phase 2: Adversarial skill

## Task 4: Name every adversarial reference file and delete the old registration block

In `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, on the line that starts "The core pipeline executes 5 sequential steps", add on that same line an instruction to read `refs/debate-protocol.md` before Step 1 for the planning and merge rules (concrete-over-generic precedence, threshold preservation, dropped-anchor audit, requirement-level provenance). On the "Behavior" bullet under "### Advocate Agents (Dynamic)", add on that same line an instruction to read `refs/agent-specs.md` when parsing `--agents` or starting advocates, for the spec format and the advocate prompt. Both say that `SKILL.md` wins where the two differ. Before writing them, compare each reference file with `SKILL.md`, and list in `./artifacts/t4-ref-compare.md` any statement in a reference that contradicts `SKILL.md`. Delete the section "### Framework Registration (T06.04)" with its code block, keeping one `---` separator before "## Meta-Orchestrator: Pipeline Mode". Then update section 10 of the developer guide: the rows for `debate-protocol.md` and `agent-specs.md` no longer say `SKILL.md` leaves them unnamed, and the line numbers of the row for the "Implementation Details" sections match the file.

Covers: REQ-1689004, REQ-1689010

Acceptance criteria:
- `SKILL.md` names all four files of `refs/`, each with when to read it.
- `SKILL.md` holds no `framework_registration`, `commands_md`, `orchestrator_md` or `--ultrathink` text.
- Every developer guide line reference to this `SKILL.md` points at the text it describes.
- `tests/adversarial/`, `tests/unit/test_cli_install.py` and `tests/docs/test_post_release_docs.py` pass.
- Start state: none, launch path unchanged: src/superclaude/commands/adversarial.md:148

## Task 5: Make the debate orchestrator's text match its model line

Depends on: Task 4

The agent file says `model: inherit`. In `src/superclaude/agents/debate-orchestrator.md`, section "## Model Preference", replace "Highest-capability model available (opus preferred)" with text saying the agent runs on the session's model (`model: inherit`), and keep the second sentence about why strong reasoning matters. In `src/superclaude/skills/sc-adversarial-protocol/SKILL.md`, "### debate-orchestrator Agent", change the "Model" bullet to say the same, on the same line. Update the developer guide row for the agent, which quotes "opus preferred". Refresh the `debate-orchestrator` entry of `_BODY_SHA256` in `tests/agents/test_agent_frontmatter_policy.py`, with a comment quoting the owner: "1689 - yes", chat, 2026-12-24, relayed by the coordinator.

Covers: REQ-1689009

Acceptance criteria:
- The agent file and the "### debate-orchestrator Agent" section of the skill describe the same model behaviour as `model: inherit`, and neither of those two texts says "opus". Other agents' lines in the skill keep theirs.
- The frontmatter of the agent file is unchanged.
- The comment above the refreshed pin quotes the owner's words and date.
- `tests/agents/test_agent_frontmatter_policy.py`, `tests/skills/test_model_alias_policy.py` and `tests/docs/test_post_release_docs.py` pass.
- Start state: none, launch path unchanged: src/superclaude/agents/debate-orchestrator.md:6

## Phase 3: Maintainer instructions

## Task 6: Point the agents README at the real source folder

Rewrite the "Important" part of `src/superclaude/agents/README.md`: `src/superclaude/agents/` is the source of truth; edit there, copy the change to `plugins/superclaude/agents/` when a copy of that agent exists, then run `make sync-dev`. Remove the partial "Available Agents" list and the sentence about v5.0. Keep the section "Paths inside agent files".

Covers: REQ-1689005

Acceptance criteria:
- The README names `src/superclaude/agents/` as the source and no step says to edit the plugin folder first.
- The README lists no subset of agents and no version plan.
- `tests/skills/test_release_testing_e2e_install.py`, `tests/cli/test_install_retired_files.py` and `tests/skills/test_worker_contract.py` pass.

## Task 7: Correct the two statements about `.claude/` in the repository CLAUDE.md

In `CLAUDE.md`, section "Never Stage or Commit `.claude/` Contents", replace two sentences and nothing else. On line 18, replace the sentence that starts "The ONLY tracked file under" with: "Tracked there: only `.claude/settings.json` (hooks, permissions) and the `.claude/cache/` paths `.gitignore` excepts." On the "Rationale" line, replace the sentence that starts "The gitignore (" and ends "paste-ready commands." with: "`.gitignore` and the pre-commit `block-claude-generated-mirrors` hook enforce this (CI runs `make verify-sync`), but neither checks paste-ready commands." With these two sentences the file is 18785 bytes, inside the 18846 cap. Then refresh the `_CLAUDE_DIR_RULE` entry of `_SECTION_SHA256` in `tests/core/test_project_claude_md_absolute_rules.py`, with a comment quoting the owner: "1689 - yes", chat, 2026-12-24, relayed by the coordinator. Leave the "Exceptions" line, the staging ban and the size cap unchanged. Write the old and new text of both sentences to `./artifacts/t7-claude-md.md` for the pull request body, and there say the body must quote "1689 - yes", chat, 2026-12-24 (N1).

Covers: REQ-1689006

Acceptance criteria:
- Every hook `CLAUDE.md` names exists in the repository.
- The tracked-files sentence matches the `.claude` rules of `.gitignore`.
- Only those two lines of `CLAUDE.md` differ, and the file is at most 18846 bytes.
- The comment beside the refreshed fingerprint quotes the owner's words and date.
- `./artifacts/t7-claude-md.md` holds old and new text.
- That file says the pull request body must quote "1689 - yes" and its date (N1).
- `tests/core/test_project_claude_md_absolute_rules.py` passes.
- Start state: none, reads no runtime id at start: CLAUDE.md:18

## Task 8: Mark the plugin build as broken wherever it is listed as working

`scripts/build_superclaude_plugin.py` reads `plugins/superclaude/manifest/`, which does not exist, so `make build-plugin` and `make sync-plugin-repo` fail. Add a short "broken: `plugins/superclaude/manifest/` is missing" note at each of these places: `README.md` (the "Common commands" block); the two `help` lines for these targets in `Makefile`; `docs/generated/contributor-knowledge-base/contributor-workflow.md` (the "Plugin packaging" block); one note near the top of `docs/generated/contributor-knowledge-base/visual-architecture-summary.md`; and `docs/developer-guide/technical-architecture.md`, where the listing sits inside an archived block that a test keeps byte for byte, so write the note as plain text just above the four-backtick fence that opens the "## 🔧 Development Workflow" block, and change nothing inside any fence. Do not restore the packaging. The developer guide section on the build and `docs/developer-guide/plugin-mirror.md` already say it fails; leave them.

Covers: REQ-1689007

Acceptance criteria:
- Each place named above says the two targets are broken.
- Every listing of either target in `README.md` and `docs/developer-guide/` is marked broken or shares a section with a note that says so (N5).
- `uv run python scripts/build_superclaude_plugin.py` fails with a missing-file error, and `./artifacts/t8-build.log` records that output.
- `tests/core/test_project_claude_md_absolute_rules.py` passes.

## Task 9: Let the worker contract's opening match its own chain rule

In `src/superclaude/core/WORKER-CONTRACT.md`, line 5, replace "runs one command and reports it with `worker_done`" with words saying one worker runs the `Command:` lines of its brief, in order, and reports them with one `worker_done`. Change nothing else.

Covers: REQ-1689008

Acceptance criteria:
- The file no longer says a worker runs only one command, and line 5 agrees with rule WC-14.
- `tests/skills/test_worker_contract.py` passes.
- Start state: none, reads no runtime id at start: src/superclaude/core/WORKER-CONTRACT.md:5

## Phase 4: Stale numbers, headers and merge-guard wording

## Task 10: Correct the check count and the line reference

In `Makefile`, the `help` line for `lint-architecture` says "6 of 10 checks"; the target runs checks 1, 2, 3, 4, 6, 8, 9, 10 and 11 and skips 5 and 7, so write 9 of 11. In `src/superclaude/skills/sc-task-protocol/SKILL.md`, section "Configuration References", drop "lines 71-93 at the time of writing" and name the sections of `commands/task.md` instead ("Tier rules" and "## Execution").

Covers: REQ-1689011

Acceptance criteria:
- The `help` line says 9 of 11 checks.
- The reference names sections and holds no line numbers.
- `make lint-architecture` passes.

## Task 11: Give business-panel and agent the header fields their neighbours have

In `src/superclaude/commands/business-panel.md` replace the `command:` key with `name: business-panel` and add `complexity: advanced`, `mcp-servers: [context7]` and `personas: []`, keeping the other keys. Give `plugins/superclaude/commands/business-panel.md` the same frontmatter as real frontmatter at the top of the file, and remove the fenced yaml block that holds the fields today. In `src/superclaude/commands/agent.md` and its plugin copy add `complexity: standard` and `mcp-servers: []`, and change the title to `# /sc:agent - SC Agent Activation`. In the developer guide, section 3.1, the `name` row no longer says `business-panel.md` has no `name` key, and the row for `spec`, `supersedes` and `command` drops `command`. Leave the older copies under the root `commands/` folder alone.

Covers: REQ-1689012

Acceptance criteria:
- Both commands, in source and plugin copies, start with frontmatter holding `name`, `description`, `category`, `complexity`, `mcp-servers` and `personas`.
- The two `agent.md` files stay byte-identical.
- `tests/commands/test_help_text_fixes.py`, `tests/skills/test_release_testing_baselines.py`, `tests/recommend/` and `tests/docs/test_post_release_docs.py` pass.
- Start state: none, reads no runtime id at start: src/superclaude/commands/agent.md:2

## Task 12: Say that a missing review is named and does not hold the pull request

In `src/superclaude/commands/pr-submit.md`, the "When it becomes ready" bullet, and in the opening paragraph of `src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md`, rewrite the whole condition, including the list after the colon, to the main conditions `final_release_decision` in `src/superclaude/pr_submit/merge_guard.py` requires (N3): auto-merge is off, the checks passed on the final head (or the repository has no CI workflows), that head is the one the run pushed, no push is unconfirmed, and no review thread is unanswered or holds a confirmed finding still to be resolved. A review that is still missing (unanswered, a re-review pending, or a security review pending or not observable) is named and does not hold the pull request. Drop "the reviewers are clean". Keep the phrases "only at the final decision" and "No fix cycle, push, reply or re-trigger makes the PR ready", which a test requires. The criterion "CI is green" can only be seen after the push: leave it open in the run's result until the pull request's checks have passed.

Covers: REQ-1689013, REQ-1689014

Acceptance criteria:
- Neither file says the pull request waits for every review or for clean reviewers.
- Both say a missing review is named and does not hold the pull request, and that an unresolved thread of a confirmed finding does.
- `tests/pr_submit/` passes.
- `make sync-dev`, `make verify-sync` and `make lint` pass on the finished tree, and the full test suite passes once; the outputs are under `./artifacts/`.
- `./artifacts/t12-ci.md` says the CI result is open until the pull request's checks report, and names the pull request step that watches them (`/sc:pr-submit --monitor 3`).
- Start state: none, launch path unchanged: src/superclaude/commands/pr-submit.md:90
