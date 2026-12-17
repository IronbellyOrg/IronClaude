# Draft notes

Leave a list empty (write "None") when there is nothing to report. Items under New material cause no question: they are kept in the issue body and printed in the final output. Supported contradictions cause one question.

## New material

- Installed setup skill writes blanket local exclusions and skips existing installs; local clone confirms them, force-add is a workaround, and existing tracked files remain tracked (sources: `~/.claude/skills/setup-bmad/SKILL.md:30-54`; `/home/coder/workspaces/IronClaude/.git/info/exclude:18-20`; `git check-ignore -v`).
- The all-projects default is not verified; no machine-wide assertion is made (orchestrator's lookup).
- Proposed file types, split shared/local policy, existing-rule migration, avoidance of automatic staging and pushing, and preservation of unrelated rules are refinements of the goal (sources: setup skill and existing local exclude above).
- Proposed tracked and ignored candidates and measured sizes come from `ls -la` and `du -sh` of `/home/coder/workspaces/worktrees/Coder/Coordinator/_bmad-output/`; final classification requires inspecting contents and sensitivity.
- Observable Git checks, fresh and migrated clones, worktrees, repeat setup, guards, already tracked files and preservation of unrelated exclusions are added acceptance and test criteria (sources: setup skill; `/home/coder/workspaces/worktrees/Coder/Coordinator/templates/VSCode-AIDev02/image/catalogue/bmad/install.sh:20-54`).
- IronClaude `.gitignore` has generic rules but no explicit BMAD rule; `.markdownlint-cli2.yaml` is absent (Read). The source/test search found no setup-bmad file in IronClaude `src/` or `tests/` (Glob and Grep).
- Coder's catalogue installer independently appends the same exclusions and expects unchanged status; its two named contract tests are candidate coverage (source: Coder `templates/VSCode-AIDev02/image/catalogue/bmad/install.sh:20-54`; Grep of Coder contract tests).
- Related #731 is planning context rather than a confirmed duplicate (source: `scout.md:37-43`).
- Priority Medium is based on the planned feature and force-add workaround (sources: `refs/create.md:73-82`, local check-ignore).
- Repo, integration base, requested command sequence, regression gate, sync-source discipline, and cross-repository coordination were added as execution guidance (orchestrator instructions; project CLAUDE.md).
- Quick analysis used Grep, Glob and Read; graph CLI was fresh but MCP lookup tools and Auggie were unavailable (codegraph status and tool list).
- Assumption: the installed setup-bmad skill is maintained outside IronClaude until its source is located; coordinate with its owner instead of editing the installed copy (source search found no corresponding source in this checkout).
- Assumption: a focused Git fixture test should be added in the owning setup-bmad source repo once located (no existing IronClaude setup-bmad test found).

## Contradictions

- None
