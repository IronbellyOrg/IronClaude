# Task 9: every place that states the staging rule

Chosen wording: see `owner-answers.md`, section "Task 9". A plain `.dev` folder keeps the old command unchanged; each changed site adds what to do when `.dev` is a submodule, so each reads true in both cases.

## Rule files

| Site | Changed | Plain folder | Submodule |
|---|---|---|---|
| `CLAUDE.md:35-39` | yes: one added paragraph (shortened to stay under the file's size limit) | true | true |
| `src/superclaude/core/CLAUDE.md:37` | yes | true | true |

## Installed primitives

| Site | Changed | Plain folder | Submodule |
|---|---|---|---|
| `src/superclaude/skills/sc-workflow-protocol/SKILL.md:53` | yes | true | true |
| `src/superclaude/skills/sc-implement-protocol/SKILL.md:148` | yes | true | true |
| `src/superclaude/skills/sc-implement-protocol/refs/ledger.md:3` | yes | true | true |
| `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md:36` | yes | true | true |
| the same file, end of that line | yes: "needs the same staging again" | true | true |
| `src/superclaude/skills/sc-reflect-protocol/SKILL.md:1635` | yes | true | true |
| `src/superclaude/skills/sc-reflect-protocol/refs/promotion-adapters.md:118` | yes | true | true |
| `src/superclaude/core/WORKER-CONTRACT.md:43` | unchanged: no `.dev` push added, no permission widened | true | true |
| `src/superclaude/skills/sc-coordinator-protocol/refs/watch.md:54` | yes | true | true |
| `src/superclaude/core/WORKER-CONTRACT.md:45,46,332` | yes: the submodule form of each staging step | true | true |
| `src/superclaude/skills/sc-git-protocol/refs/commit.md:14,46,59` | yes | true | true |
| `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md:137,141` | yes | true | true |
| `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:55` ("Stage `.dev/tasks` and the files you changed") | unchanged: names the folder, gives no command; a test also holds the whole file fixed by an earlier owner decision | true | true: staged inside `.dev` with the command the rule files give |
| `src/superclaude/skills/sc-release-prep-protocol/refs/prep-items.md:69` | yes | true | true |
| `commit-step.md:11` (a managed `commits.md` "is staged with `.dev/tasks`") | unchanged: names what it is staged with, not a command | true | true |
| `launch-prompt.md:44`, `refs/unattended.md:146,159`, `commands/implement.md:111`, `commands/workflow.md:96`, `sc-workflow-protocol/SKILL.md:55`, `sc-issue-protocol/refs/claim.md:132`, `refs/chains.md:47`, `sc-issue-protocol/SKILL.md:17`, `commands/issue.md:16` | unchanged: they say not to stage, or who stages, or refer to lines listed above | true | true |
| `sc-git-protocol/refs/safety.md:84`, `refs/commit.md:27` | unchanged: what staging never widens or never does | true | true |
| `sc-release-prep-protocol/SKILL.md:53,59`, `core/HOW-WE-WORK.md:428` and its other `.dev/tasks` paths | unchanged: paths and scripts, no staging command | true | true |
| `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` (reads `.dev/tasks` paths of one repository; states no rule) | unchanged | true | true: it sees no record paths in the code repository |

Other places that say who may commit or push. All unchanged, and true in both cases because none grants a `.dev` push:

| File | Lines | Plain folder | Submodule |
|---|---|---|---|
| `src/superclaude/core/WORKER-CONTRACT.md` | 23, 85, 330-331, 533-538 | true | true |
| `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt` | 30, 32 | true | true |
| `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` | 44, 50-57 | true | true |
| `src/superclaude/core/HOW-WE-WORK.md` | 427, 431 | true | true |
| `src/superclaude/commands/issue.md` | 44 | true | true |
| `src/superclaude/hooks/scripts/launch-level-guard.sh` | 49-54, 897-918 | true | true |
| `src/superclaude/hooks/scripts/launch-level-pre-push.sh` | 888-892 | true | true |

`plugins/superclaude/` does not exist in this repository.

## Test files that pin the rule

| File | Pins | Changed |
|---|---|---|
| `tests/core/test_project_claude_md_absolute_rules.py` | a hash of the `CLAUDE.md` section, the phrase `git add .dev/tasks`, the file's size limit | yes: the hash only; the limit is not raised |
| `tests/skills/test_implement_unattended.py:541-562` | three whole lines | yes |
| `tests/skills/test_worker_contract.py` (lines 3867-3907, 4368, 4445, 4477, 4538-4548) | whole lines of the installed sites | yes, where the site's line changed |
| `tests/skills/test_coordinator_shadow_step.py` | the `watch.md` sentence | unchanged: the sentence is kept |
| `tests/unit/test_shadow_results_rules.py` | "always staged" and `.dev/tasks/` on one line of the core rule file | unchanged: the sentence is kept |
| `tests/evidence/test_gitignore_evidence.py`, `tests/release_prep/test_propose.py`, `tests/vcs/test_stage_plan_bulky_evidence.py` | the phrase only in a comment or description | unchanged |
| `tests/cli/reflect/fixtures/panel_lint_legacy/adversarial/merged-verdict.yaml` | a saved review | left alone, as the plan says |
