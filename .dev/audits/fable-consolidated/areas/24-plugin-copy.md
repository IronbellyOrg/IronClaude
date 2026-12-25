# Area 24: The plugin copy `plugins/superclaude` and its build: retire or regenerate

Part of the consolidated report `.dev/audits/fable-consolidated/CONSOLIDATED.md` (written 2026-12-25). This file holds 158 statements of the three audits about 119 files or subjects: audit 1 (cleanup audit of 2026-12-23) 106, audit 2 (code review of 2026-12-25) 13, audit 3 (three-pass cleanup audit of 2026-12-25) 39. Each statement appears here and nowhere else in the report.

Sub-issue: see CONSOLIDATED.md (High, feature). Issue text: `.dev/audits/fable-consolidated/issues/24-plugin-copy.md`.

Tags: VERIFIED = this report read the file and line again on 2026-12-25 and the claim holds. UNVERIFIED = the claim is a high finding or a delete, move or merge recommendation that this report could not confirm. NOT RE-READ = taken from the audit as written. Statements are sorted by grade inside each file.

### `scripts/build_superclaude_plugin.py`
Audits: 2, 3 · statements: 6 · strongest grade: high · Agreement: the code review and the cleanup audit name different faults here; no conflict.
Re-read for this report (VERIFIED): Line 18 sets the manifest folder to `plugins/superclaude/manifest`, which does not exist. `VERSION` holds `3.7` and line 25 reads it. `Makefile:607-608` already calls both targets broken.
- **C-1145** · audit 3 (Pass 1 and Pass 2) · high · `scripts/build_superclaude_plugin.py` · FLAG: BROKEN REFS: line 18 sets `MANIFEST_DIR = plugins/superclaude/manifest`, and lines 22, 84 and 89 open three files there. The folder does not exist (glob `plugins/superclaude/manifest/*`: 0 files), so the script stops at line 22. `Makefile:607-608` already says the targets are broken. A developer should either restore the three manifest files, or retire the script with the two Makefile targets, the assertion at `test_review_brief_placement.py:139-140`, and the doc lines. Settled by an owner decision on whether the plugin is still shipped. (full profile: `.claude-audit/pass2/batch-09.md`) *[VERIFIED for this report (see the re-read line above)]*
- **C-1161** · audit 3 (Pass 3, Group 02: Scripts) · broken reference · `scripts/build_superclaude_plugin.py:18` · `scripts/build_superclaude_plugin.py:18` -> `plugins/superclaude/manifest/` (Glob `plugins/superclaude/manifest/*`: 0 files). *[NOT RE-READ by this report]*
- **C-1387** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `scripts/build_superclaude_plugin.py:22` · `scripts/build_superclaude_plugin.py:22` -> `plugins/superclaude/manifest/metadata.json` (missing; already tracked in Pass 2) *[NOT RE-READ by this report]*
- **C-1388** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `scripts/build_superclaude_plugin.py:84` · `scripts/build_superclaude_plugin.py:84` -> `plugins/superclaude/manifest/plugin.template.json` (missing; same) *[NOT RE-READ by this report]*
- **C-1389** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `scripts/build_superclaude_plugin.py:89` · `scripts/build_superclaude_plugin.py:89` -> `plugins/superclaude/manifest/marketplace.template.json` (missing; same) *[NOT RE-READ by this report]*
- **C-1023** · audit 2 (code review, scripts-ci-root L16) · low · `scripts/build_superclaude_plugin.py:22` · The plugin build script cannot run: its manifest folder does not exist. Evidence: `with (MANIFEST_DIR / "metadata.json").open() as f:`. Why: plugins/superclaude/manifest/ is not in the repository, so `make build-plugin` ends in a FileNotFoundError traceback; the Makefile help text itself says the target is broken. `make sync-plugin-repo` depends on it and would otherwise run six `rsync -a --delete` commands into an unquoted $(PLUGIN_REPO) path. Fix: Remove the script and the two Makefile targets, or restore the manifest folder and quote the rsync paths. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*

### `plugins/superclaude/agents/devops-architect.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0015** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/devops-architect.md` · byte-identical: plugins/superclaude/agents/devops-architect.md = src/superclaude/agents/devops-architect.md Files: `plugins/superclaude/agents/devops-architect.md`, `src/superclaude/agents/devops-architect.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/finding-grader.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0016** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/finding-grader.md` · byte-identical: plugins/superclaude/agents/finding-grader.md = src/superclaude/agents/finding-grader.md Files: `plugins/superclaude/agents/finding-grader.md`, `src/superclaude/agents/finding-grader.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/implement-retry-adviser.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0017** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/implement-retry-adviser.md` · byte-identical: plugins/superclaude/agents/implement-retry-adviser.md = src/superclaude/agents/implement-retry-adviser.md Files: `plugins/superclaude/agents/implement-retry-adviser.md`, `src/superclaude/agents/implement-retry-adviser.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/pm-agent.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0018** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/pm-agent.md` · byte-identical: plugins/superclaude/agents/pm-agent.md = src/superclaude/agents/pm-agent.md Files: `plugins/superclaude/agents/pm-agent.md`, `src/superclaude/agents/pm-agent.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/repo-index.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0019** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/repo-index.md` · byte-identical: plugins/superclaude/agents/repo-index.md = src/superclaude/agents/repo-index.md Files: `plugins/superclaude/agents/repo-index.md`, `src/superclaude/agents/repo-index.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/requirements-analyst.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0020** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/requirements-analyst.md` · byte-identical: plugins/superclaude/agents/requirements-analyst.md = src/superclaude/agents/requirements-analyst.md Files: `plugins/superclaude/agents/requirements-analyst.md`, `src/superclaude/agents/requirements-analyst.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/agents/workflow-reviser.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0021** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/agents/workflow-reviser.md` · byte-identical: plugins/superclaude/agents/workflow-reviser.md = src/superclaude/agents/workflow-reviser.md Files: `plugins/superclaude/agents/workflow-reviser.md`, `src/superclaude/agents/workflow-reviser.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/agent.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0022** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/agent.md` · byte-identical: plugins/superclaude/commands/agent.md = src/superclaude/commands/agent.md Files: `plugins/superclaude/commands/agent.md`, `src/superclaude/commands/agent.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/closeout.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0023** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/closeout.md` · byte-identical: plugins/superclaude/commands/closeout.md = src/superclaude/commands/closeout.md Files: `plugins/superclaude/commands/closeout.md`, `src/superclaude/commands/closeout.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/git.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0024** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/git.md` · byte-identical: plugins/superclaude/commands/git.md = src/superclaude/commands/git.md Files: `plugins/superclaude/commands/git.md`, `src/superclaude/commands/git.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/help.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0025** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/help.md` · byte-identical: plugins/superclaude/commands/help.md = src/superclaude/commands/help.md Files: `plugins/superclaude/commands/help.md`, `src/superclaude/commands/help.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/implement.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0026** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/implement.md` · byte-identical: plugins/superclaude/commands/implement.md = src/superclaude/commands/implement.md Files: `plugins/superclaude/commands/implement.md`, `src/superclaude/commands/implement.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/pm.md`
Audits: 1, 3 · statements: 2 · strongest grade: merge candidate · Agreement: audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict.
- **C-0027** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/pm.md` · byte-identical: plugins/superclaude/commands/pm.md = src/superclaude/commands/pm.md Files: `plugins/superclaude/commands/pm.md`, `src/superclaude/commands/pm.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-1391** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `plugins/superclaude/commands/pm.md:52` · `plugins/superclaude/commands/pm.md:52` -> `plugins/superclaude/skills/sc-pm-protocol/` (not in the plugin) *[NOT RE-READ by this report]*

### `plugins/superclaude/commands/recommend.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0028** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/recommend.md` · byte-identical: plugins/superclaude/commands/recommend.md = src/superclaude/commands/recommend.md Files: `plugins/superclaude/commands/recommend.md`, `src/superclaude/commands/recommend.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/spec-panel-stoprule.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0029** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/spec-panel-stoprule.md` · byte-identical: plugins/superclaude/commands/spec-panel-stoprule.md = src/superclaude/commands/spec-panel-stoprule.md Files: `plugins/superclaude/commands/spec-panel-stoprule.md`, `src/superclaude/commands/spec-panel-stoprule.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/commands/workflow.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0030** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/commands/workflow.md` · byte-identical: plugins/superclaude/commands/workflow.md = src/superclaude/commands/workflow.md Files: `plugins/superclaude/commands/workflow.md`, `src/superclaude/commands/workflow.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/core/CODEGRAPH.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0031** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/core/CODEGRAPH.md` · byte-identical: plugins/superclaude/core/CODEGRAPH.md = src/superclaude/core/CODEGRAPH.md Files: `plugins/superclaude/core/CODEGRAPH.md`, `src/superclaude/core/CODEGRAPH.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/core/PRINCIPLES.md`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0032** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/core/PRINCIPLES.md` · byte-identical: plugins/superclaude/core/PRINCIPLES.md = src/superclaude/core/PRINCIPLES.md Files: `plugins/superclaude/core/PRINCIPLES.md`, `src/superclaude/core/PRINCIPLES.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0181** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/core/PRINCIPLES.md` · engineering principles; identical to source copy; not built; no specific reader found. *[NOT RE-READ by this report]*

### `plugins/superclaude/core/RULES.md`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0033** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/core/RULES.md` · byte-identical: plugins/superclaude/core/RULES.md = src/superclaude/core/RULES.md Files: `plugins/superclaude/core/RULES.md`, `src/superclaude/core/RULES.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0183** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/core/RULES.md` · behavior rules; identical to source copy; not built; no specific reader found. *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh`
Audits: 1, 3 · statements: 2 · strongest grade: merge candidate · Agreement: audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict.
- **C-0034** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` · byte-identical: plugins/superclaude/hooks/scripts/auggie-flag-clear.sh = src/superclaude/hooks/scripts/auggie-flag-clear.sh Files: `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh`, `src/superclaude/hooks/scripts/auggie-flag-clear.sh`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-1384** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` · **F7**: `plugins/superclaude/hooks/scripts/auggie-flag-clear.sh` is registered (`hooks.json:119-126`) but the plugin copies of the two scripts that set its flag never do. Half a feature. Resolved by refreshing the two freshness scripts. *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/block-bare-python.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0035** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/block-bare-python.sh` · byte-identical: plugins/superclaude/hooks/scripts/block-bare-python.sh = src/superclaude/hooks/scripts/block-bare-python.sh Files: `plugins/superclaude/hooks/scripts/block-bare-python.sh`, `src/superclaude/hooks/scripts/block-bare-python.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/codegraph-session-start.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0036** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/codegraph-session-start.sh` · byte-identical: plugins/superclaude/hooks/scripts/codegraph-session-start.sh = src/superclaude/hooks/scripts/codegraph-session-start.sh Files: `plugins/superclaude/hooks/scripts/codegraph-session-start.sh`, `src/superclaude/hooks/scripts/codegraph-session-start.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0037** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh` · byte-identical: plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh = src/superclaude/hooks/scripts/freshness-subagent-stop.sh Files: `plugins/superclaude/hooks/scripts/freshness-subagent-stop.sh`, `src/superclaude/hooks/scripts/freshness-subagent-stop.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/launch-job-identity.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0038** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/launch-job-identity.sh` · byte-identical: plugins/superclaude/hooks/scripts/launch-job-identity.sh = src/superclaude/hooks/scripts/launch-job-identity.sh Files: `plugins/superclaude/hooks/scripts/launch-job-identity.sh`, `src/superclaude/hooks/scripts/launch-job-identity.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/launch-level-guard.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0039** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/launch-level-guard.sh` · byte-identical: plugins/superclaude/hooks/scripts/launch-level-guard.sh = src/superclaude/hooks/scripts/launch-level-guard.sh Files: `plugins/superclaude/hooks/scripts/launch-level-guard.sh`, `src/superclaude/hooks/scripts/launch-level-guard.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0040** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh` · byte-identical: plugins/superclaude/hooks/scripts/launch-level-pre-push.sh = src/superclaude/hooks/scripts/launch-level-pre-push.sh Files: `plugins/superclaude/hooks/scripts/launch-level-pre-push.sh`, `src/superclaude/hooks/scripts/launch-level-pre-push.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0041** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` · byte-identical: plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh = src/superclaude/hooks/scripts/require-orca-worktree-agent.sh Files: `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh`, `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/scripts/run-ledger-record.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0042** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/hooks/scripts/run-ledger-record.sh` · byte-identical: plugins/superclaude/hooks/scripts/run-ledger-record.sh = src/superclaude/hooks/scripts/run-ledger-record.sh Files: `plugins/superclaude/hooks/scripts/run-ledger-record.sh`, `src/superclaude/hooks/scripts/run-ledger-record.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/mcp/configs/context7.json`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0043** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/mcp/configs/context7.json` · byte-identical: plugins/superclaude/mcp/configs/context7.json = src/superclaude/mcp/configs/context7.json Files: `plugins/superclaude/mcp/configs/context7.json`, `src/superclaude/mcp/configs/context7.json`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0188** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 04)) · look at · `plugins/superclaude/mcp/configs/context7.json` · identical to the `src/` copy; plugin build skips `mcp/`; no test reads this copy. *[NOT RE-READ by this report]*

### `plugins/superclaude/mcp/configs/morphllm.json`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0044** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/mcp/configs/morphllm.json` · byte-identical: plugins/superclaude/mcp/configs/morphllm.json = src/superclaude/mcp/configs/morphllm.json Files: `plugins/superclaude/mcp/configs/morphllm.json`, `src/superclaude/mcp/configs/morphllm.json`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/modes/MODE_Brainstorming.md`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0045** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/modes/MODE_Brainstorming.md` · byte-identical: plugins/superclaude/modes/MODE_Brainstorming.md = src/superclaude/modes/MODE_Brainstorming.md Files: `plugins/superclaude/modes/MODE_Brainstorming.md`, `src/superclaude/modes/MODE_Brainstorming.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0189** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/modes/MODE_Brainstorming.md` · brainstorming mode; identical to source copy; not built; no specific reader found. *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_Introspection.md`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0046** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/modes/MODE_Introspection.md` · byte-identical: plugins/superclaude/modes/MODE_Introspection.md = src/superclaude/modes/MODE_Introspection.md Files: `plugins/superclaude/modes/MODE_Introspection.md`, `src/superclaude/modes/MODE_Introspection.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0192** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 08)) · look at · `plugins/superclaude/modes/MODE_Introspection.md` · identical to source twin; plugin build skips modes; test globs (`test_codegraph_guide.py:232`) still scan the folder. *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_Token_Efficiency.md`
Audits: 1 · statements: 2 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0047** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/modes/MODE_Token_Efficiency.md` · byte-identical: plugins/superclaude/modes/MODE_Token_Efficiency.md = src/superclaude/modes/MODE_Token_Efficiency.md Files: `plugins/superclaude/modes/MODE_Token_Efficiency.md`, `src/superclaude/modes/MODE_Token_Efficiency.md`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-0195** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 57)) · look at · `plugins/superclaude/modes/MODE_Token_Efficiency.md` · Identical to source copy; not built; no reference to this plugin path found. *[NOT RE-READ by this report]*

### `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0048** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` · byte-identical: plugins/superclaude/rules/prompts/document_review_loop_prompts.md = src/superclaude/rules/prompts/document_review_loop_prompts.md Files: `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/scripts/clean_command_names.py`
Audits: 1, 2, 3 · statements: 4 · strongest grade: merge candidate · Agreement: audit 1 found an identical copy of this file; audit 3 raises another point about it; no conflict; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays.
- **C-0049** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/scripts/clean_command_names.py` · byte-identical: plugins/superclaude/scripts/clean_command_names.py = src/superclaude/scripts/clean_command_names.py Files: `plugins/superclaude/scripts/clean_command_names.py`, `src/superclaude/scripts/clean_command_names.py`. *[VERIFIED for this report: the files are still byte-identical]*
- **C-1360** · audit 3 (Pass 1 and Pass 2) · medium · `plugins/superclaude/scripts/clean_command_names.py` · FLAG: STRUCTURAL ISSUE: the script cannot find its root in any layout this repo produces. Retire both twins together (update `tests/unit/test_cli_install.py:165,407` and `src/superclaude/scripts/README.md:7`) or fix the root lookup. An owner statement on whether the "strip `name:`" step is still part of any release procedure would settle it. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-1120** · audit 2 (code review, plugins-docs L22) · low · `plugins/superclaude/scripts/clean_command_names.py:38` · Command name cleanup script cannot find its project root and always exits 1. Evidence: `if (current_dir / "plugin.json").exists():`. Why: The script looks for a file named plugin.json in plugins/superclaude, plugins and the repository root. The only tracked manifest is .claude-plugin/plugin.json, so none of the three folders matches and the script raises FileNotFoundError and returns 1 on every run. Even with a root found, it would process '<root>/commands', which at the repository root is the stale sc-*.md folder and not plugins/superclaude/commands. Fix: Delete the script (nothing calls it) or make it take the commands folder as an argument. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1121** · audit 2 (code review, plugins-docs L23) · low · `plugins/superclaude/scripts/clean_command_names.py:57` · Cleanup script removes every line that starts with name:, not only the frontmatter one. Evidence: `name_pattern = re.compile(r"^\s*name\s*:\s*.*$", re.MULTILINE | re.IGNORECASE)`. Why: The docstring and the comment say the pattern removes the name attribute from the YAML frontmatter, but the pattern is applied to the whole file with MULTILINE. Any body line that begins with 'name:' (for example inside a YAML example in a command file) is deleted too, and the file is written back in place with no backup. Graded low because the root lookup failure above stops the script before it reaches this code in this repository. Fix: Limit the substitution to the text between the first two '---' lines. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*

### `plugins/superclaude/scripts/session-init.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0050** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/scripts/session-init.sh` · byte-identical: plugins/superclaude/scripts/session-init.sh = src/superclaude/scripts/session-init.sh Files: `plugins/superclaude/scripts/session-init.sh`, `src/superclaude/scripts/session-init.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/LICENSE`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0051** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/LICENSE` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/LICENSE = src/superclaude/skills/sc-closeout-protocol/LICENSE Files: `plugins/superclaude/skills/sc-closeout-protocol/LICENSE`, `src/superclaude/skills/sc-closeout-protocol/LICENSE`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0052** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md = src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md Files: `plugins/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`, `src/superclaude/skills/sc-closeout-protocol/PROVENANCE.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0053** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/SKILL.md = src/superclaude/skills/sc-closeout-protocol/SKILL.md Files: `plugins/superclaude/skills/sc-closeout-protocol/SKILL.md`, `src/superclaude/skills/sc-closeout-protocol/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0054** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md = src/superclaude/skills/sc-closeout-protocol/refs/done-check.md Files: `plugins/superclaude/skills/sc-closeout-protocol/refs/done-check.md`, `src/superclaude/skills/sc-closeout-protocol/refs/done-check.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0055** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/refs/result.md = src/superclaude/skills/sc-closeout-protocol/refs/result.md Files: `plugins/superclaude/skills/sc-closeout-protocol/refs/result.md`, `src/superclaude/skills/sc-closeout-protocol/refs/result.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0056** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md = src/superclaude/skills/sc-closeout-protocol/refs/settle.md Files: `plugins/superclaude/skills/sc-closeout-protocol/refs/settle.md`, `src/superclaude/skills/sc-closeout-protocol/refs/settle.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0057** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh = src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh Files: `plugins/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`, `src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0058** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt = src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt Files: `plugins/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt`, `src/superclaude/skills/sc-closeout-protocol/scripts/deny-names.txt`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0059** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh = src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh Files: `plugins/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`, `src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0060** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md = src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md Files: `plugins/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`, `src/superclaude/skills/sc-closeout-protocol/templates/closing-note.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0061** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md = src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md Files: `plugins/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md`, `src/superclaude/skills/sc-closeout-protocol/templates/done-verdict.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0062** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md = src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md Files: `plugins/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`, `src/superclaude/skills/sc-closeout-protocol/templates/not-done-note.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0063** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md = src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md Files: `plugins/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`, `src/superclaude/skills/sc-closeout-protocol/templates/precedent-note.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0064** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md` · byte-identical: plugins/superclaude/skills/sc-closeout-protocol/templates/result.md = src/superclaude/skills/sc-closeout-protocol/templates/result.md Files: `plugins/superclaude/skills/sc-closeout-protocol/templates/result.md`, `src/superclaude/skills/sc-closeout-protocol/templates/result.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0065** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/SKILL.md = src/superclaude/skills/sc-git-protocol/SKILL.md Files: `plugins/superclaude/skills/sc-git-protocol/SKILL.md`, `src/superclaude/skills/sc-git-protocol/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0066** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/refs/branch.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/refs/branch.md = src/superclaude/skills/sc-git-protocol/refs/branch.md Files: `plugins/superclaude/skills/sc-git-protocol/refs/branch.md`, `src/superclaude/skills/sc-git-protocol/refs/branch.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/refs/commit.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0067** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/refs/commit.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/refs/commit.md = src/superclaude/skills/sc-git-protocol/refs/commit.md Files: `plugins/superclaude/skills/sc-git-protocol/refs/commit.md`, `src/superclaude/skills/sc-git-protocol/refs/commit.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/refs/safety.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0068** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/refs/safety.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/refs/safety.md = src/superclaude/skills/sc-git-protocol/refs/safety.md Files: `plugins/superclaude/skills/sc-git-protocol/refs/safety.md`, `src/superclaude/skills/sc-git-protocol/refs/safety.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/refs/status.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0069** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/refs/status.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/refs/status.md = src/superclaude/skills/sc-git-protocol/refs/status.md Files: `plugins/superclaude/skills/sc-git-protocol/refs/status.md`, `src/superclaude/skills/sc-git-protocol/refs/status.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0070** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md` · byte-identical: plugins/superclaude/skills/sc-git-protocol/refs/submodule.md = src/superclaude/skills/sc-git-protocol/refs/submodule.md Files: `plugins/superclaude/skills/sc-git-protocol/refs/submodule.md`, `src/superclaude/skills/sc-git-protocol/refs/submodule.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0071** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py` · byte-identical: plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py = src/superclaude/skills/sc-git-protocol/scripts/vcs.py Files: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs.py`, `src/superclaude/skills/sc-git-protocol/scripts/vcs.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0072** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py` · byte-identical: plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py = src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py Files: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_evidence.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0073** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py` · byte-identical: plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py = src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py Files: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_plan.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0074** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py` · byte-identical: plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py = src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py Files: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_rules.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0075** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py` · byte-identical: plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py = src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py Files: `plugins/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`, `src/superclaude/skills/sc-git-protocol/scripts/vcs_submodules.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0076** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/SKILL.md = src/superclaude/skills/sc-implement-protocol/SKILL.md Files: `plugins/superclaude/skills/sc-implement-protocol/SKILL.md`, `src/superclaude/skills/sc-implement-protocol/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0077** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md = src/superclaude/skills/sc-implement-protocol/refs/commit-step.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/commit-step.md`, `src/superclaude/skills/sc-implement-protocol/refs/commit-step.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0078** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md = src/superclaude/skills/sc-implement-protocol/refs/evidence.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/evidence.md`, `src/superclaude/skills/sc-implement-protocol/refs/evidence.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0079** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md = src/superclaude/skills/sc-implement-protocol/refs/ledger.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/ledger.md`, `src/superclaude/skills/sc-implement-protocol/refs/ledger.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0080** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md = src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`, `src/superclaude/skills/sc-implement-protocol/refs/managed-workspace.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0081** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/qa.md = src/superclaude/skills/sc-implement-protocol/refs/qa.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/qa.md`, `src/superclaude/skills/sc-implement-protocol/refs/qa.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0082** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/retry.md = src/superclaude/skills/sc-implement-protocol/refs/retry.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/retry.md`, `src/superclaude/skills/sc-implement-protocol/refs/retry.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0083** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md = src/superclaude/skills/sc-implement-protocol/refs/unattended.md Files: `plugins/superclaude/skills/sc-implement-protocol/refs/unattended.md`, `src/superclaude/skills/sc-implement-protocol/refs/unattended.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0084** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py = src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py Files: `plugins/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`, `src/superclaude/skills/sc-implement-protocol/scripts/archive_workspace.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0085** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py` · byte-identical: plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py = src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py Files: `plugins/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`, `src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-recommend/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0086** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-recommend/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-recommend/SKILL.md = src/superclaude/skills/sc-recommend/SKILL.md Files: `plugins/superclaude/skills/sc-recommend/SKILL.md`, `src/superclaude/skills/sc-recommend/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0087** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md` · byte-identical: plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md = src/superclaude/core/HOW-WE-WORK.md Files: `plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`, `src/superclaude/core/HOW-WE-WORK.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0088** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md` · byte-identical: plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md = src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md Files: `plugins/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`, `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0089** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md` · byte-identical: plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md = src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md Files: `plugins/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`, `src/superclaude/skills/sc-recommend/refs/plugin-ecosystem-sources.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0090** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md` · byte-identical: plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md = src/superclaude/skills/sc-recommend/refs/surface-enumeration.md Files: `plugins/superclaude/skills/sc-recommend/refs/surface-enumeration.md`, `src/superclaude/skills/sc-recommend/refs/surface-enumeration.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0091** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md = src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md Files: `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0092** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json` · byte-identical: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json = src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json Files: `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0093** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md` · byte-identical: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md = src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md Files: `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/rubric.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0094** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py` · byte-identical: plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py = src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py Files: `plugins/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`, `src/superclaude/skills/sc-spec-panel-stoprule-protocol/scripts/stoprule.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0095** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/SKILL.md = src/superclaude/skills/sc-workflow-protocol/SKILL.md Files: `plugins/superclaude/skills/sc-workflow-protocol/SKILL.md`, `src/superclaude/skills/sc-workflow-protocol/SKILL.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0011** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md = src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md = src/superclaude/templates/workflow/00_mdtm_template_simple_task.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`, `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0096** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md = src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/input-parse.md`, `src/superclaude/skills/sc-workflow-protocol/refs/input-parse.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0097** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md = src/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md`, `src/superclaude/skills/sc-workflow-protocol/refs/overlap-routing.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0098** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md = src/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/phase-templates.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0099** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md = src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`, `src/superclaude/skills/sc-workflow-protocol/refs/quality-gates.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0100** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md = src/superclaude/skills/sc-workflow-protocol/refs/remediation.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/remediation.md`, `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0101** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md = src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md Files: `plugins/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`, `src/superclaude/skills/sc-workflow-protocol/refs/return-contract.md`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`
Audits: 1 · statements: 1 · strongest grade: merge candidate · Agreement: only audit 1 names this file.
- **C-0102** · audit 1 (.claude-audit/pass1/merge.md) · merge candidate · `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` · byte-identical: plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py = src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py Files: `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`, `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`. *[VERIFIED for this report: the files are still byte-identical]*

### `plugins/superclaude/hooks/hooks.json`
Audits: 2, 3 · statements: 4 · strongest grade: medium · Agreement: the code review and the cleanup audit name different faults here; no conflict.
Re-read for this report (VERIFIED): 14 command lines point at `~/.claude/hooks`; none uses the plugin's own folder variable.
- **C-1122** · audit 2 (code review, cross-cutting observation, architecture) · medium · `plugins/superclaude/hooks/hooks.json` · The plugin copy is a recorded, hand-kept stale mirror that still ships in the wheel. 48 of the plugin files that have a source twin differ from it; the list in docs/testing/release/plugin-drift.md matches today's tree exactly and a test freezes it, so the drift is known and deliberate. The plugin also lacks 24 commands, 30 skills, 38 agents and 7 hook scripts that the source has. pyproject.toml lines 77 and 82 still pack the whole plugins folder into the wheel, and 'make build-plugin' cannot run because plugins/superclaude/manifest/ does not exist (the Makefile help text says so). The mirror therefore costs upkeep (six commands, seven hook scripts and one skill must be copied by hand on every change) while no working path delivers it to a user. Fix: Decide whether the plugin install path is still wanted. If not, delete plugins/superclaude apart from what tests need and drop it from the wheel; if yes, generate it from src/superclaude in the build so no hand copy is needed. Files: `plugins/superclaude/hooks/hooks.json`, `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`, `plugins/superclaude/core/RESEARCH_CONFIG.md`, `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`, `plugins/superclaude/mcp/MCP_Tavily.md`, `plugins/superclaude/examples/deep_research_workflows.md`, `docs/testing/release/plugin-drift.md`, `docs/developer-guide/plugin-mirror.md`, `pyproject.toml` *[NOT RE-READ; one reviewer, no second reader]*
- **C-1116** · audit 2 (code review, plugins-docs L18) · low · `plugins/superclaude/hooks/hooks.json:8` · Plugin hook registration is far behind the source and points outside the plugin. Evidence: `"command": "~/.claude/hooks/session-init.sh",`. Why: The plugin file is 154 lines against 252 in src/superclaude/hooks/hooks.json. It has no Stop or SessionEnd section, and lacks the registrations for block-detached-background.sh, ask-format-check.sh, sc-recommend-phase0.sh, worker-stop-guard.sh and pragmatic-subagent.js; it also still marks freshness-subagent-start.sh as async, which the source made synchronous so it can inject the Bash inspection policy. Every command path is under ~/.claude/hooks/, a folder only 'superclaude install' fills, so a plugin-only install registers hooks whose scripts are not there. Fix: Regenerate the plugin hooks.json from the source file (or delete it and let the build copy the source), and decide whether plugin hook paths should use the plugin root instead of ~/.claude/hooks. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1379** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `plugins/superclaude/hooks/hooks.json` · **F2**: `plugins/superclaude/hooks/hooks.json`. All 12 commands point at `~/.claude/hooks/`. On a plugin-only install those files do not exist. Action: if the plugin stays, rewrite paths to `${CLAUDE_PLUGIN_ROOT}/hooks/scripts/` (and `scripts/session-init.sh`); otherwise drop the file with the tree. *[NOT RE-READ by this report]*
- **C-1396** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/hooks.json` · `plugins/superclaude/hooks/hooks.json`: FLAG. 10 registrations missing; all commands point outside the plugin folder; one registration clears a flag the plugin never sets. Evidence in its profile. *[NOT RE-READ by this report]*

### `plugins/superclaude/commands/brainstorm.md`
Audits: 2, 3 · statements: 3 · strongest grade: broken reference · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1390** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `plugins/superclaude/commands/brainstorm.md:141` · `plugins/superclaude/commands/brainstorm.md:141` -> `plugins/superclaude/skills/sc-brainstorm-protocol/` (not in the plugin; exists in src) *[NOT RE-READ by this report]*
- **C-1114** · audit 2 (code review, plugins-docs L16) · low · `plugins/superclaude/commands/brainstorm.md:141` · Plugin commands activate skills that the plugin copy does not contain. Evidence: `> Skill sc:brainstorm-protocol`. Why: plugins/superclaude/skills/ holds only seven folders (confidence-check, sc-closeout-protocol, sc-git-protocol, sc-implement-protocol, sc-recommend, sc-spec-panel-stoprule-protocol, sc-workflow-protocol). The plugin commands brainstorm, task, pm and reflect each hand off to a skill that is not among them (sc-brainstorm-protocol, sc-task-protocol, sc-pm-protocol, sc-reflect-protocol). On an install that only has the plugin copy, these four commands stop at their activation step because the skill cannot be found. Fix: Either copy the four skill folders into plugins/superclaude/skills/ or remove the four commands from the plugin copy, and add a test that every 'Skill sc:<name>' line in a plugin command resolves to a plugin skill folder. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1380** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `brainstorm.md:141` · **F3**: four plugin commands start skills the plugin does not ship: `brainstorm.md:141`, `pm.md:52`, `reflect.md:140`, `task.md:159`. `reflect.md` also names the agent `confidence-calibrator`, absent from `plugins/superclaude/agents/`. Action: ship the skills or remove the commands from the plugin. *[NOT RE-READ by this report]*

### `plugins/superclaude/commands/reflect.md`
Audits: 3 · statements: 1 · strongest grade: broken reference · Agreement: only audit 3 names this file.
- **C-1392** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `plugins/superclaude/commands/reflect.md:140` · `plugins/superclaude/commands/reflect.md:140` -> `plugins/superclaude/skills/sc-reflect-protocol/` (not in the plugin) *[NOT RE-READ by this report]*

### `plugins/superclaude/commands/task.md`
Audits: 3 · statements: 1 · strongest grade: broken reference · Agreement: only audit 3 names this file.
- **C-1393** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · broken reference · `plugins/superclaude/commands/task.md:159` · `plugins/superclaude/commands/task.md:159` -> `plugins/superclaude/skills/sc-task-protocol/` (not in the plugin) *[NOT RE-READ by this report]*

### `VERSION`
Audits: 2, 3 · statements: 3 · strongest grade: low · Agreement: the code review and the cleanup audit name different faults here; no conflict.
Re-read for this report (VERIFIED): Holds `3.7`; read by `scripts/build_superclaude_plugin.py:25`; `pyproject.toml:7` says `6.5.0`.
- **C-1018** · audit 2 (code review, scripts-ci-root L11) · low · `VERSION:1` · Four version numbers disagree across VERSION, pyproject.toml, package.json and __version__.py. Evidence: `3.7`. Why: VERSION says 3.7, pyproject.toml and src/superclaude/__init__.py say 6.5.0, package.json says 4.1.7 and src/superclaude/__version__.py says 0.4.0. scripts/build_superclaude_plugin.py reads VERSION and would stamp the plugin as 3.7, and release_prep_write.py only updates pyproject.toml and __init__.py, so the other three never move with a release. Fix: Delete VERSION and src/superclaude/__version__.py (nothing but the broken plugin build reads them) or make the release edit step update them; set or remove the package.json version. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1034** · audit 2 (code review, cross-cutting observation, dead-code) · low · `VERSION` · Leftovers of the upstream project remain in the root build files and scripts. The npm wrapper with no bin folder, the PyPI token template for a fork that is not published, the stale VERSION file, the broken plugin build, the translate target, the PyPI cleanup script and two metric scripts that nothing runs are all inherited or personal files that no test, workflow or documented procedure of this fork uses. They are where most of the defects in this chunk sit. Fix: Remove them in one cleanup change instead of fixing each defect. Files: `VERSION`, `package.json`, `.env.example`, `return-contract.yaml`, `Makefile`, `scripts/cleanup.sh`, `scripts/build_superclaude_plugin.py`, `scripts/githubhttps.sh`, `scripts/ab_test_workflows.py`, `scripts/analyze_workflow_metrics.py` *[NOT RE-READ; one reviewer, no second reader]*
- **C-1132** · audit 3 (Pass 1 and Pass 2) · low · `VERSION` · FLAG: STALE: the value is four major versions behind and its only reader cannot run. Action: decide the fate of the plugin build first. If the build is dropped, delete `VERSION` with `scripts/build_superclaude_plugin.py` and the two Makefile targets. If it is repaired, make the script read `pyproject.toml` and delete `VERSION`. What settles it: the owner decision already requested at `docs/testing/v6.4.0/post-release-report.md:124`. (full profile: `.claude-audit/pass2/batch-01.md`) *[NOT RE-READ by this report]*

### `plugins/superclaude/agents/deep-research.md`
Audits: 2, 3 · statements: 2 · strongest grade: low · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1113** · audit 2 (code review, plugins-docs L15) · low · `plugins/superclaude/agents/deep-research.md:16` · Plugin agent copies miss the tool policy and safety line added in the source. Evidence: `- Execute searches in parallel using approved tools (Tavily, WebFetch, Context7, Sequential).`. Why: The source deep-research agent has a tools list and a rule to use the Tavily server first and fall back to WebSearch and WebFetch; the plugin copy (35 lines against 92) has neither and still names a 'Sequential' tool. deep-research-agent.md is 59 lines behind in the same way, and ten persona agents (backend-architect, performance-engineer, python-expert, quality-engineer, refactoring-expert, root-cause-analyst, security-engineer, self-review, system-architect, technical-writer) lack the one line that limits codegraph use to a fresh index. src/superclaude/agents/README.md tells editors to copy every agent change to the plugin when a copy exists, and that was not done. Fix: Copy the 13 differing agent files from src/superclaude/agents/ to plugins/superclaude/agents/ and shrink the drift list. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1361** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/agents/deep-research.md` · FLAG - STALE - known, test-recorded drift from the source agent. Action: on the next plugin refresh copy the source file and remove line 19 from `plugin-drift.md`; whether `deep-research` and `deep-research-agent` merge must be decided in `src/` first (Pass 3). (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*

### `plugins/superclaude/commands/troubleshoot.md`
Audits: 2 · statements: 1 · strongest grade: low · Agreement: only audit 2 names this file.
- **C-1115** · audit 2 (code review, plugins-docs L17) · low · `plugins/superclaude/commands/troubleshoot.md:3` · Thirteen plugin commands are old versions, five untouched since May. Evidence: `description: "Diagnose and resolve issues in code, builds, deployments, and system behavior"`. Why: The plugin troubleshoot command is 100 lines and has no skill hand-off, while the source is 226 lines and hands off to sc-troubleshoot-protocol, so the two give different behaviour under the same command name. analyze, design, document and test were also last changed on 2026-05-22 in the plugin and months later in the source; brainstorm, business-panel, cleanup, explain, reflect, research, spec-panel and task differ too. Only six commands are held equal by a test. Fix: Refresh the 13 commands from src/superclaude/commands/ or delete the ones the plugin is not meant to carry; keep the one deliberate difference in spec-panel.md. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*

### `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1362** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` · FLAG - STALE - a drifted copy that no installer, build or primitive reads. Action: owner decides whether `plugins/superclaude/core/` is retired or refreshed; retiring needs edits to `test_cli_install.py:371-376` and `plugin-drift.md:43-45`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0179** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/core/BUSINESS_PANEL_EXAMPLES.md` · panel usage examples; not built; outdated copy on drift list (line 43), so removal needs list update. *[NOT RE-READ by this report]*

### `plugins/superclaude/core/BUSINESS_SYMBOLS.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1363** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/core/BUSINESS_SYMBOLS.md` · FLAG - STALE - same finding and action as `BUSINESS_PANEL_EXAMPLES.md`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0180** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/core/BUSINESS_SYMBOLS.md` · business symbol table; not built; outdated copy on drift list (line 44). *[NOT RE-READ by this report]*

### `plugins/superclaude/core/RESEARCH_CONFIG.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1364** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/core/RESEARCH_CONFIG.md` · FLAG - STALE - drifted copy that also fails its one in-plugin reference. Action: same owner decision as the other `core/` files; if kept, copy the source file and shrink the drift list. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0182** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/core/RESEARCH_CONFIG.md` · research settings; not built; on drift list (line 45) and in `.secrets.baseline:178`. *[NOT RE-READ by this report]*

### `plugins/superclaude/examples/deep_research_workflows.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1365** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/examples/deep_research_workflows.md` · FLAG - STALE - drifted copy with no reader. Action: owner decides retire or refresh together with `core/` and `mcp/`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0184** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/examples/deep_research_workflows.md` · research examples; not built; outdated copy on drift list (line 46). *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-file-changed.sh`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1366** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/hooks/scripts/freshness-file-changed.sh` · FLAG - STALE - an unregistered script whose plugin copy has also drifted from the source. Action: keep until the owner rules on the source script's "v1.5" plan; if the source is retired, retire both and update `test_cli_install.py:385`, `plugin-drift.md:48,78`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-post-read.sh`
Audits: 2, 3 · statements: 2 · strongest grade: low · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1117** · audit 2 (code review, plugins-docs L19) · low · `plugins/superclaude/hooks/scripts/freshness-post-read.sh:42` · Plugin copy of the read tracker can leave a torn record and nothing ever trims the log. Evidence: `jq -nc --arg ts "$NOW_ISO" --argjson tu "$NOW_UNIX" --arg sid "$SESSION_ID" \`. Why: The plugin copy streams jq output straight into reads.jsonl, so an interrupted write (for example a full disk) leaves a partial line with no newline and the next append joins onto it. The source builds the whole line first and writes it with one printf. The plugin copy of freshness-session-start.sh also lacks the start-up compaction that drops corrupt lines and trims to seven days, so the file grows without bound and, together with the plugin edit gate, one bad line keeps blocking edits. Graded medium and not higher because the plugin copy is not the path 'superclaude install' uses. Fix: Copy the source versions of freshness-post-read.sh, freshness-file-changed.sh and freshness-session-start.sh into the plugin folder. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1398** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/scripts/freshness-post-read.sh` · `plugins/superclaude/hooks/scripts/freshness-post-read.sh`: FLAG. Missing the safe-append fix. *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`
Audits: 2, 3 · statements: 2 · strongest grade: low · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1118** · audit 2 (code review, plugins-docs L20) · low · `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh:70` · Plugin copy of the edit gate blocks creating new files and fails closed on one corrupt log line. Evidence: `if [ "$LAST_READ_TS_UNIX" -le 0 ] 2>/dev/null; then`. Why: When no earlier Read of the target is recorded the plugin copy always blocks with exit 2, so a Write that creates a brand-new file is refused with 'You have not Read ...' although the file cannot be read. The source copy allows the call when the path does not exist. The lookup at lines 60-62 also feeds the whole reads.jsonl to one jq run, so a single torn line stops the stream and every later record is hidden, which blocks edits that were preceded by a valid Read; the source parses line by line with 'fromjson? // empty'. Fix: Copy src/superclaude/hooks/scripts/freshness-pre-edit.sh over the plugin file and remove it from the drift list. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1397** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh` · `plugins/superclaude/hooks/scripts/freshness-pre-edit.sh`: FLAG. Missing two bug fixes present in the source copy (new-file writes blocked; one bad log line hides later records). *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh`
Audits: 2, 3 · statements: 2 · strongest grade: low · Agreement: the code review and the cleanup audit name different faults here; no conflict.
- **C-1119** · audit 2 (code review, plugins-docs L21) · low · `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh:11` · Plugin copy of the subagent counter builds a file path from an unchecked session id. Evidence: `BG_FILE="$STATE_DIR/bg-agents/$SESSION_ID.txt"`. Why: session_id is read from the hook input with jq and placed in a path with no check, then the script writes to that path and to '<path>.lock'. A session id that contains '../' makes the hook create or overwrite a file outside ~/.claude/state/bg-agents. The source copy rejects any id with characters outside A-Z, a-z, 0-9, dot, underscore and hyphen; the plugin copy never got that guard, and it also blocks on flock with no time limit where the source waits 0.2 seconds. The id normally comes from Claude Code itself, so this is a missing hardening step, not a known exploit. Fix: Copy src/superclaude/hooks/scripts/freshness-subagent-start.sh over the plugin file, and apply the same id check in the other plugin freshness scripts that build per-session paths. *[NOT RE-READ by this report; checked in the code review by: claude reviewer + independent verifier agent re-read (both)]*
- **C-1400** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh` · `plugins/superclaude/hooks/scripts/freshness-subagent-start.sh`: FLAG. 40% overlap; missing policy injection. *[NOT RE-READ by this report]*

### `plugins/superclaude/mcp/MCP_Context7.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1367** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/mcp/MCP_Context7.md` · FLAG - STALE - drifted copy with no reader. Lines 23-24 recommend "Sequential" and "Magic" servers that the install registry does not offer (`install_mcp.py:43-107` lists context7, playwright, morphllm-fast-apply, tavily, auggie, codegraph, litellm). Action: owner decides retire or refresh `plugins/superclaude/mcp/`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0185** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/mcp/MCP_Context7.md` · documentation lookup server guide; not built; outdated copy on drift list (line 54). *[NOT RE-READ by this report]*

### `plugins/superclaude/mcp/MCP_Morphllm.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1368** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/mcp/MCP_Morphllm.md` · FLAG - STALE - drifted copy with no reader; line 22 names a "Sequential" server not in the registry. Same action as `MCP_Context7.md`. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0186** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/mcp/MCP_Morphllm.md` · bulk editing server guide; not built; outdated copy on drift list (line 55). *[NOT RE-READ by this report]*

### `plugins/superclaude/mcp/MCP_Playwright.md`
Audits: 3 · statements: 1 · strongest grade: low · Agreement: only audit 3 names this file.
- **C-1369** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/mcp/MCP_Playwright.md` · FLAG - STALE - drifted copy; lines 24-25 name "Sequential" and "Magic" servers not in the registry. Retiring it needs an edit to `test_chrome_devtools_mcp_removed.py:13-18` as well as the two baselines. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*

### `plugins/superclaude/mcp/MCP_Tavily.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1370** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/mcp/MCP_Tavily.md` · FLAG - STALE - drifted copy with no reader; it lacks the pinned version and depth-profile text the source carries (grep `tavily-mcp@` and `Depth Profiles` here: 0; present at `src/superclaude/core/RESEARCH_CONFIG.md:61` and `src/superclaude/mcp/MCP_Tavily.md:78`). Same action as the other `mcp/` files. (full profile: `.claude-audit/pass2/batch-08.md`) *[NOT RE-READ by this report]*
- **C-0187** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 56)) · look at · `plugins/superclaude/mcp/MCP_Tavily.md` · web search server guide; not built; outdated copy on drift list (line 57). *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_Business_Panel.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1371** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/modes/MODE_Business_Panel.md` · FLAG: STALE: copy the source twin over it and remove `plugin-drift.md:58`, or retire the modes folder as a whole. The copy names two servers that the installer no longer offers. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-0190** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 57)) · look at · `plugins/superclaude/modes/MODE_Business_Panel.md` · Stale copy; plugin build skips `modes/`; drift list (docs/testing/release/plugin-drift.md:58) would need updating. *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_DeepResearch.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1372** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/modes/MODE_DeepResearch.md` · FLAG: STALE: refresh from the source twin and drop `plugin-drift.md:59`, or retire the folder. Line 51 names a server removed from the installer. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-0191** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 57)) · look at · `plugins/superclaude/modes/MODE_DeepResearch.md` · Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:59, which a test checks. *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_Orchestration.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1373** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/modes/MODE_Orchestration.md` · FLAG: STALE: refresh from the source twin and remove `plugin-drift.md:60`. The tool table names servers the installer no longer offers. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-0193** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 57)) · look at · `plugins/superclaude/modes/MODE_Orchestration.md` · Stale copy, not built; named by tests/core/test_codegraph_guide.py:141 and plugin-drift.md:60. *[NOT RE-READ by this report]*

### `plugins/superclaude/modes/MODE_Task_Management.md`
Audits: 1, 3 · statements: 2 · strongest grade: low · Agreement: audits 1 and 3 agree (both ask for a look).
- **C-1374** · audit 3 (Pass 1 and Pass 2) · low · `plugins/superclaude/modes/MODE_Task_Management.md` · FLAG: STALE: refresh from the source twin and remove `plugin-drift.md:61`, or retire the folder. (full profile: `.claude-audit/pass2/batch-09.md`) *[NOT RE-READ by this report]*
- **C-0194** · audit 1 (.claude-audit/pass1/look-at/plugin-copy.md (batch 57)) · look at · `plugins/superclaude/modes/MODE_Task_Management.md` · Stale copy; plugin build skips `modes/`; listed at plugin-drift.md:61, which a test checks. *[NOT RE-READ by this report]*

### `Makefile`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): Lines 104-112: the `translate` target links a program from one person's home folder. Lines 607-608 call the two plugin targets broken.
- **C-1381** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `Makefile:96-101` · **F4**: `Makefile:96-101` syncs `agents`, `commands`, `hooks`, `scripts`, `skills` and `.claude-plugin`, but not `rules/`, which the build copies (`build_superclaude_plugin.py:76`) and `spec-panel.md:266` needs. Action: add the `rules/` line if the target is repaired. *[NOT RE-READ by this report]*

### `docs/testing/release/plugin-drift.md`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1385** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `docs/testing/release/plugin-drift.md:7` · **F8**: stale numbers. `docs/testing/release/plugin-drift.md:7` says "143 twins"; the computed table shows 148 (100 identical plus 48 differing). `tests/unit/test_cli_install.py:347-429` lists a plugin baseline that lacks `finding-grader.md`, `workflow-reviser.md`, `closeout.md`, `spec-panel-stoprule.md`, 7 hook scripts, `rules/` and 3 skill folders. I saw only a presence check (`_assert_present`, line 458), so it passes but no longer describes the tree. *[NOT RE-READ by this report]*

### `plugins/superclaude/`
Audits: 3 · statements: 2 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): Measured again: 149 tracked plugin files, 100 byte-identical to their source under `src/superclaude/`, 48 differ, 1 has no source (`plugins/superclaude/skills/sc-recommend/refs/HOW-WE-WORK.md`). All 93 identical sets of audit 1 are still identical. In the four folders audit 3 names, 34 files differ, not 32: 13 agents (audit 3 says 12), 13 commands, 6 hook scripts (5 freshness scripts plus `freshness-file-changed.sh`) and 2 files of `skills/confidence-check/`.
- **C-1377** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `commands/spec-panel.md:266` · The 12 agents, 13 commands, 5 freshness scripts and 2 confidence-check files profiled above. Unique plugin content to keep: only `commands/spec-panel.md:266`. Each refresh also needs its line removed from `docs/testing/release/plugin-drift.md`. *[NOT RE-READ by this report]*
- **C-1378** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `plugins/superclaude/` · **F1, whole tree**: `plugins/superclaude/` (149 files). Action: the owner chooses retire or regenerate. Retire touches `scripts/build_superclaude_plugin.py`, `Makefile:80-102,607-608`, `pyproject.toml:77,82,87`, `install_commands.py:150-157`, `plugin-drift.md`, `plugin-mirror.md`, `CLAUDE.md:84,186`, `src/superclaude/commands/README.md:9,11`, and tests in about 60 files (grep `plugins/superclaude` in `tests/**/*.py`: 119 lines). What settles it: whether anyone installs IronClaude as a Claude Code plugin. *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-session-start.sh`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1399** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/scripts/freshness-session-start.sh` · `plugins/superclaude/hooks/scripts/freshness-session-start.sh`: FLAG. Missing log trimming and flag handling. *[NOT RE-READ by this report]*

### `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
- **C-1401** · audit 3 (Pass 3, Group 08: Hooks) · note · `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh` · `plugins/superclaude/hooks/scripts/freshness-user-prompt.sh`: FLAG. Missing the "search first" block. *[NOT RE-READ by this report]*

### `pyproject.toml`
Audits: 3 · statements: 1 · strongest grade: note · Agreement: only audit 3 names this file.
Re-read for this report (VERIFIED): Lines 77, 82 and 87 put `plugins/` into every built package (`superclaude/_plugins`), and lines 59-62 give the project links of the public parent repository.
- **C-1382** · audit 3 (Pass 3, Group 03: Plugin mirror, `plugins/superclaude/` against `src/superclaude/`) · note · `pyproject.toml:82` · **F5**: `pyproject.toml:82` puts the whole stale tree in every wheel as `superclaude/_plugins`. No code reads it. Action: drop the include, or name the reader. *[NOT RE-READ by this report]*
