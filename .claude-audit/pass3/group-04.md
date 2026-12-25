# Group 04: Root `agents/`, `commands/`, `skills/` against `src/superclaude/` and `plugins/superclaude/` (Pass 3)

**Status**: Complete
**Files in group**: 43   **Profiled**: 1 new (42 auto-kept from Pass 2)   **Sampled / directory-assessed**: 3 folders, 9 root files read in full or in part with their twins
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep (directory-level verdict plus matrix)

## Directory-level verdict (one recommendation for the three folders)

**Verdict: FLAG the three root folders as one stale third copy, to be retired together in a single change. Nothing in them needs merging into `src/superclaude/`.**

The three folders are `agents/` (21 files), `commands/` (21 files on disk, the group definition says 20) and `skills/confidence-check/` (2 files).

**What loads the root copy.** Only one thing can: Claude Code's plugin convention. A folder that holds `.claude-plugin/plugin.json` is a plugin, and its `commands/`, `agents/` and `skills/` are picked up by folder name.
- `.claude-plugin/plugin.json` exists at the repository root. It names the plugin `sc`, version `4.3.0`, with empty `homepage` and `repository` (lines 2-3, 8-9). The package is at 6.5.0 according to the Pass 2 record.
- There is no `.claude-plugin/marketplace.json` at the root (Glob `.claude-plugin/**` returns only `plugin.json`), so the root cannot be added as a marketplace.
- Nothing generates the root manifest. `scripts/build_superclaude_plugin.py:16-17,76-91` reads `plugins/superclaude/` and writes to `dist/plugins/superclaude/`, never to the root. That builder is itself broken: `plugins/superclaude/manifest/` does not exist (Glob: 0 files), which `Makefile:607-608` already states.
- No installer reads root `agents/` or `commands/`. Pass 1 cites `src/superclaude/cli/install_agents.py:125` and `install_commands.py:146` as reading `src/` only. The wheel ships only `src/**` and `plugins/**` (`pyproject.toml:73-82`), and the source archive lists `src/`, `plugins/`, `tests/` (`pyproject.toml:85-92`).
- Root `skills/` has one code reader: `src/superclaude/cli/install_skill.py:91-95` adds it as a fallback after the packaged folder at line 89. `confidence-check` exists in the packaged folder, so the root copy is never reached for it.
- The installer's own plugin catalog is written to `~/.claude/ironclaude-marketplace/` (`src/superclaude/cli/install_user_setup.py:54,384`), not to the repository root.

**What keeps the root copy alive today: tests only.**
- `tests/skills/test_issue_worker_agents.py:798-800` scans the three root folders as instruction surfaces; `:967-968` asserts `agents/sc-pm-agent.md` and `commands/sc-pm.md` are in that scan.
- `tests/commands/test_help_text_fixes.py:17,41,92,93` pins `commands/sc-business-panel.md`, `commands/sc-cleanup.md`, `commands/sc-pm.md`, `agents/sc-pm-agent.md`.
- `tests/skills/test_review_severity_rule.py:403-406` holds an allowlist entry for `agents/sc-pm-agent.md`.
- `tests/cli/test_install_retired_files.py:89-91` unions root `skills/` into the "shipped" set.

**Which copy is canonical.** `src/superclaude/` is, per `CLAUDE.md:104`, `CONTRIBUTING.md:50` and `src/superclaude/agents/README.md` (as quoted in Pass 2). The root copy is the oldest of the three, and the plugin copy sits between them: for 30 of the 37 files that have both twins, the root file is closer to the plugin twin than to the source twin, and for the other 7 the two figures are equal (see matrix).

**Health of the root copy.**
- 3 agents exist only at the root, because the project retired them: `sc-business-panel-experts.md`, `sc-frontend-architect.md`, `sc-learning-guide.md`. The installer's retired list names all three (`src/superclaude/cli/install_retired_data.py:32,33,36`), so the installer deletes from users' homes what the root folder still carries.
- Root command text names commands as `/sc:sc:sc:analyze` and `/sc:sc:analyze` (`commands/sc-analyze.md:10,20,53,98`). `commands/sc-agent.md:1` has no opening `---`, so its frontmatter is invalid.
- Both root readme files state the opposite of the real rule: "copies from `plugins/superclaude/agents/`... Edit files in `plugins/`" (`agents/sc-README.md:13-18`, `commands/sc-README.md:13-18`).
- 9 of 20 root commands overlap their source twin by 25% or less (brainstorm, help, implement, pm, recommend, reflect, task, troubleshoot, workflow). They describe earlier versions of the commands.

**What retiring them takes (one change):** delete the three root folders; drop the test lines listed above; remove the fallback at `src/superclaude/cli/install_skill.py:91-95`; fix the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. The root `.claude-plugin/plugin.json` is a hidden path and outside this audit's scope; I cite it only as the possible loader. The owner decides its fate.

**Evidence that would settle it:** the owner's confirmation that nobody loads the repository root as a Claude Code plugin (for example with `claude --plugin-dir <checkout>`). I found no document that tells anyone to do that (see Notes for the search), but a loading convention cannot be ruled out by search, so this stays FLAG, not DELETE.

## Profiles

42 files: **auto-KEEP: profiled in Pass 2 (FLAG, stale copy)**. They are `agents/sc-*.md` (21, `pass2/index.tsv` lines 6-26), `commands/sc-*.md` (20, lines 27-46) and `skills/confidence-check/SKILL.md` (line 224). New cross-cutting relations for them are in the verdict above and the matrix below.

One file was not deep-profiled in Pass 2 (Pass 1 marked it KEEP, `pass1/classification.tsv:3440`):

### `skills/confidence-check/confidence.ts`

| Field | Finding |
|---|---|
| **What it does** | A TypeScript class `ConfidenceChecker` that adds up five yes/no flags into a 0.0-1.0 score (weights 25/25/20/15/15) and returns a proceed, investigate or stop message. Four of the five checks only read a flag the caller sets (lines 176-236). |
| **Nature** | Reference source file inside a skill folder. Nothing compiles or runs it; `skills/confidence-check/SKILL.md:138` calls it "available... for reference". |
| **References** | Grep `confidence\.ts` in `Makefile`, `pyproject.toml`, `package.json`, root `*.md`, `scripts/**`, `src/superclaude/cli/**`, `src/superclaude/hooks/**`, `tests/**`, `.github/**`: 2 hits, `tests/unit/test_cli_install.py:176` and `:413`, both lists of installed file names (`confidence-check/confidence.ts`), not the root path. The root file is named only by its own `skills/confidence-check/SKILL.md:138`. The root folder is listed by `tests/cli/test_install_retired_files.py:89-91` and is a fallback at `src/superclaude/cli/install_skill.py:91-95`. |
| **Similar files** | `plugins/superclaude/skills/confidence-check/confidence.ts`: IDENTICAL (332 lines, 0 differing, computed). `src/superclaude/skills/confidence-check/confidence.ts`: 93% overlap (332 vs 305 lines, 45 differing, computed). Having read both: the source twin dropped the "This is a placeholder" comments (root lines 177-180, 195-198, 213-216, 231-234), rewrote the directory walk in `hasOfficialDocs` (root 131-163, source 131-155), and has a trailing space on line 1. Same exports, same weights, same messages. |
| **Superseded?** | Yes, by the source twin, which is the copy the installer ships. The root folder also lacks the `__init__.py` that both other copies have (Glob). |
| **Currently used?** | No. The packaged copy is found first (`install_skill.py:89`), and the wheel does not contain root `skills/` (`pyproject.toml:73-82`). Only use: possible plugin loading of the repository root (see verdict). |
| **Recommendation** | FLAG: retire with the rest of root `skills/`, `agents/`, `commands/` after the owner confirms the root plugin is not a supported install path. Nothing unique to merge. |

## Duplication Matrix

Overlap figures are from `.claude-audit/pass3/inputs/mirror-root-vs-src.md` (computed by the orchestrator). "Read" marks pairs I read myself; for the rest the difference column is inferred from the identical line counts and the Pass 2 records.

**Family 1: the 13 short persona agents (same template).** Every row: canonical is `src/superclaude/agents/<name>.md`; recommendation FLAG, retire root copy.

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| agents/sc-backend-architect.md (Read) | src/.../backend-architect.md; plugins/.../backend-architect.md | 88% ; 89% | Root: `name: sc-backend-architect`, no `disallowedTools` or `model: inherit` lines, no blank line after headings, no sixth key action "Use Codegraph Safely" (source line 37). Plugin has the same frontmatter as source (read lines 1-22) and is one line shorter than source. | FLAG, retire root |
| agents/sc-performance-engineer.md | src ; plugin | 88% ; 89% | Same 48 vs 59 vs 58 line pattern | FLAG, retire root |
| agents/sc-python-expert.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-quality-engineer.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-refactoring-expert.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-root-cause-analyst.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-system-architect.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-technical-writer.md | src ; plugin | 88% ; 89% | Same pattern | FLAG, retire root |
| agents/sc-devops-architect.md | src ; plugin | 89% ; 89% | 48 vs 58 vs 58 lines | FLAG, retire root |
| agents/sc-requirements-analyst.md | src ; plugin | 89% ; 89% | 48 vs 58 vs 58 lines | FLAG, retire root |
| agents/sc-security-engineer.md | src ; plugin | 89% ; 90% | 50 vs 61 vs 60 lines | FLAG, retire root |
| agents/sc-self-review.md | src ; plugin | 88% ; 89% | 33 vs 40 vs 39 lines | FLAG, retire root |
| agents/sc-repo-index.md | src ; plugin | 88% ; 88% | 30 vs 36 vs 36 lines | FLAG, retire root |

**Family 2: the long agents.**

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| agents/sc-pm-agent.md | src ; plugin | 94% ; 94% | 686 vs 718 lines, 86 differing against each. Kept in step by tests (`test_help_text_fixes.py:93`). | FLAG, retire root with the 4 test edits |
| agents/sc-socratic-mentor.md | src ; plugin | 94% ; 95% | 280 vs 312 lines | FLAG, retire root |
| agents/sc-deep-research-agent.md | src ; plugin | 79% ; 92% | 184 vs 272 (source) vs 213 (plugin): source grew by 88 lines the other two lack | FLAG, retire root |
| agents/sc-deep-research.md | src ; plugin | 41% ; 88% | 31 vs 92 (source) vs 35 (plugin): source is a rewrite | FLAG, retire root |

**Family 3: root-only agents and readme files.**

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| agents/sc-business-panel-experts.md | none (src and plugin: no counterpart) | n/a | Agent retired; listed at `install_retired_data.py:32` | FLAG, retire root |
| agents/sc-frontend-architect.md | none | n/a | Agent retired; `install_retired_data.py:33` | FLAG, retire root |
| agents/sc-learning-guide.md | none | n/a | Agent retired; `install_retired_data.py:36` | FLAG, retire root |
| agents/sc-README.md (Read) | src/superclaude/agents/README.md ; no plugin twin | 49% | Root says plugins is the source and lists 3 agents; source readme says the opposite | FLAG, retire root |
| commands/sc-README.md (Read) | src/superclaude/commands/README.md ; no plugin twin | 25% | Same false "edit plugins first" rule, lists 3 commands | FLAG, retire root |

**Family 4: commands still close to a twin (root text is an older edit of the same command).**

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| commands/sc-agent.md (Read, lines 1-20) | src ; plugin | 94% ; 94% | Root lacks the opening `---` (line 1) and says `/sc:sc:agent` (line 9) | FLAG, retire root |
| commands/sc-analyze.md (Read) | src ; plugin (Read) | 73% ; 84% | Against plugin: `/sc:sc:sc:analyze` and `/sc:sc:analyze` instead of `/sc:analyze`, no blank lines after headings, and a root-only tail "Output... Next Step: `/sc:sc:cleanup`" (root lines 91-98). Source is 42 lines longer. | FLAG, retire root |
| commands/sc-cleanup.md | src ; plugin | 82% ; 86% | 112 vs 144 vs 130 lines; pinned by `test_help_text_fixes.py:41` | FLAG, retire root with test edit |
| commands/sc-research.md | src ; plugin | 81% ; 85% | 120 vs 154 vs 141 | FLAG, retire root |
| commands/sc-test.md | src ; plugin | 81% ; 87% | 92 vs 121 vs 106 | FLAG, retire root |
| commands/sc-explain.md | src ; plugin | 79% ; 85% | 91 vs 120 vs 106 | FLAG, retire root |
| commands/sc-business-panel.md | src ; plugin | 79% ; 68% | 112 vs 142 vs 93: the only command where root is closer to source than to plugin; pinned by `test_help_text_fixes.py:17` | FLAG, retire root with test edit |
| commands/sc-document.md | src ; plugin | 77% ; 87% | 87 vs 117 vs 100 | FLAG, retire root |
| commands/sc-design.md | src ; plugin | 69% ; 83% | 95 vs 149 vs 100 | FLAG, retire root |

**Family 5: commands that are a different document from both twins (pre-rewrite text).**

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| commands/sc-spec-panel.md | src ; plugin | 40% ; 40% | 435 vs 488 vs 474 lines | FLAG, retire root |
| commands/sc-troubleshoot.md | src ; plugin | 19% ; 75% | Source was rewritten (226 lines); plugin (100) is still near the root text (119) | FLAG, retire root |
| commands/sc-task.md | src ; plugin | 23% ; 24% | 114 vs 200 vs 186 | FLAG, retire root |
| commands/sc-workflow.md | src ; plugin | 22% ; 22% | 115 vs 113 vs 113 | FLAG, retire root |
| commands/sc-implement.md | src ; plugin | 21% ; 21% | 109 vs 130 vs 130 | FLAG, retire root |
| commands/sc-pm.md | src ; plugin | 21% ; 21% | 591 vs 112 vs 112; pinned by `test_help_text_fixes.py:92` and `test_issue_worker_agents.py:968` | FLAG, retire root with test edits |
| commands/sc-brainstorm.md | src ; plugin | 20% ; 21% | 119 vs 214 vs 198 | FLAG, retire root |
| commands/sc-help.md | src ; plugin | 20% ; 20% | 136 vs 135 vs 135 | FLAG, retire root |
| commands/sc-reflect.md | src ; plugin | 16% ; 18% | 87 vs 315 vs 278 | FLAG, retire root |
| commands/sc-recommend.md | src ; plugin | 10% ; 10% | 999 vs 154 vs 154 | FLAG, retire root |

**Family 6: the skill.**

| File A | File B | Overlap % | Key Differences | Recommendation |
|---|---|---|---|---|
| skills/confidence-check/SKILL.md (Read) | src twin (Read) ; plugin twin | 98% ; 100% (2 differing lines) | Source adds the "Scope of this metric" paragraph (source line 20), names the current code-search tool (source line 50 against root line 48 `codebase-retrieval`), and tags two code fences `text` | FLAG, retire root |
| skills/confidence-check/confidence.ts (Read) | src twin (Read) ; plugin twin | 93% ; IDENTICAL | See profile | FLAG, retire root |

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- **FLAG (directory-level, new): `agents/`, `commands/`, `skills/` at the repository root.** Action: retire all three in one change, together with the test lines `tests/skills/test_issue_worker_agents.py:798-800,967-968`, `tests/commands/test_help_text_fixes.py:17,41,92,93`, `tests/skills/test_review_severity_rule.py:403-406`, `tests/cli/test_install_retired_files.py:89-91`, the fallback at `src/superclaude/cli/install_skill.py:91-95`, and the comment at `tests/skills/fixtures/review_severity_sweep_edits.yaml:22`. Evidence that settles it: the owner's answer on whether the repository root is still a supported Claude Code plugin (`.claude-plugin/plugin.json`, version 4.3.0, no marketplace file, no generator).
- **FLAG (new): `skills/confidence-check/confidence.ts`.** Byte-identical to the plugin copy, 93% of the source copy, read by nothing. Retire with the folder.
- **42 files already tracked in Pass 2 as FLAG, stale copy** (`pass2/index.tsv` lines 6-46 and 224). Not re-flagged. This report adds only the three-way numbers and the single retirement plan.
- CONSOLIDATE: none. The root copies hold nothing the source lacks, apart from three agents the project removed on purpose and two readme files whose instructions are false.
- DELETE: none. Zero-reference proof is not possible while the plugin loading convention stays open.
- MOVE: none.

## Broken References Found

None new inside the 43 files. Already tracked elsewhere and not repeated: the dead command names in `agents/sc-socratic-mentor.md` (Pass 2, line 24) and the missing `plugins/superclaude/manifest/` folder that `scripts/build_superclaude_plugin.py:18,22` opens (stated at `Makefile:607-608`; it belongs to Group 03).

## Remaining / Not Audited

- I read 9 root files with their twins: `agents/sc-backend-architect.md`, `agents/sc-README.md`, `commands/sc-README.md`, `commands/sc-analyze.md`, `commands/sc-agent.md` (lines 1-20), both confidence-check files, plus `src/.../backend-architect.md`, `plugins/.../backend-architect.md` (lines 1-22), `plugins/.../commands/analyze.md`, and the source confidence-check twins. The other 34 root files were not re-read. Their rows rest on the computed table and the Pass 2 records.
- I did not read `src/superclaude/cli/install_agents.py:125` or `install_commands.py:146` myself; that the installers read `src/` only is the Pass 1 citation.
- I did not find what wrote the `/sc:sc:sc:` names. Grep for `sc:sc|"sc-"|f"sc-|sc-\$` in `Makefile`, `scripts/**`, `src/superclaude/cli/*.py`, `src/superclaude/scripts/**`, `plugins/superclaude/scripts/**`, `.github/**` found only the skill-name prefix handling at `Makefile:425-426` and `src/superclaude/cli/install_skills.py:47-54,129`. No script in the live tree writes the root folders.
- The search for "someone is told to load the root as a plugin" covered `README.md`, `CLAUDE.md`, `AGENTS.md`, `CONTRIBUTING.md`, `docs/developer-guide/technical-architecture.md`, `docs/getting-started/*.md` (pattern `plugin-dir|plugin install|/plugin`): the only hits are installs of third-party plugins (`docs/getting-started/installation.md:400,427,493`). The rest of `docs/` was not searched for this, and I have no shell, so git history was not checked.
- Wiring Consistency Matrix: not produced. No file in this group carries a wiring flag.

## Summary

- DELETE: 0 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 43 (42 carried from Pass 2, 1 new file, all folded into one directory-level retirement) | KEEP: 0 | Broken references: 0

## Notes

- The group definition counts 20 root command files; the folder holds 21 (20 commands plus `commands/sc-README.md`). All 21 are in Pass 2.
- A false statement outside this group that touches it: `docs/releases/v6.0.0.md:252` says of root `commands/` that "no test reads" it. Three root command files are now pinned by name in `tests/commands/test_help_text_fixes.py:17,41,92`. It is a dated release note, so I record it without a flag.
- The root folder contradicts the installer: the installer removes `business-panel-experts`, `frontend-architect` and `learning-guide` from users' machines (`install_retired_data.py:32,33,36`) while the repository root still carries them under `sc-` names. This is the strongest single argument for retiring the root set.
- Repo rule check (the three written IronClaude rules): the files I read contain no `src/superclaude/...` path used as an instruction to load another primitive, no `gh pr create`, and no staging of `.claude/`. The 34 files I did not re-read were not checked for this.
