# Facts for the Pass 1 summary (checked by the orchestrator)

## Run
- Date 2026-12-23. Pass 1 (surface) only, whole repository, commit 7e11ea76a, branch ironbelly/cleanup-audit. Passes 2 and 3 not run.
- Tracked files 58613. In scope 3310. Out of scope by the default rule: hidden paths (`.dev/`, `.claude/`, `.github/` and others) and BMAD folders.
- 67 batches of up to 50 files, all complete, 3310 of 3310 files listed once. No tests or builds were run.
- Most agents read only the opening lines of each file, fewer than the 20-30 the rule asks for in many batches.

## Counts (after three spot-check corrections)
- DELETE 9, REVIEW 269 (44 of them only a code "wiring" note, not a cleanup finding, so 225 to look at), KEEP 3032.
- MERGE leads: 5 identical groups outside the plugin copy, plus 88 plugin-copy files identical to their source. MOVE: 0 (pass 1 does not look).

## Spot check
- 331 findings (all 9 DELETE, 66 REVIEW, 256 KEEP), six validator agents, results in `validation/result-1.md` to `result-6.md`.
- 323 confirmed, 8 discrepancies (2.4%), 1 wrong label (`src/superclaude/commands/__init__.py`, REVIEW should be KEEP; corrected).
  Two other REVIEW entries had a false detail (corrected in the lists). The other five were wrong or weak citation lines.
  All 9 DELETE findings confirmed. Status PASS (limit 20%). The validators are AI agents using the same search tools, not a person.

## Strongest cases to look at (orchestrator checked)
1. `src/superclaude/cli/audit/` (43 files): no code outside the package and its tests imports it (git grep). Batches marked 39 of
   them KEEP because a test imports them, while batch 22 marked similarly uncalled `cli/pipeline/` modules REVIEW. This is an
   inconsistency between batches; the 43 counts above keep the batch labels.
2. 22 `src/superclaude/cli/pipeline/` modules with no production caller (batch 22).
3. 45 files under `src/superclaude/templates/` with no reader found.
4. 39 old `sc-` copies and skill copies under root `agents/`, `commands/`, `skills/`. `.claude-plugin/plugin.json` exists at the root
   and may auto-load them, so this needs one decision first.
5. `src/superclaude/rules/core/anti_sycophancy.md` is byte-identical to `anti_hallucination_task_completion_rules.md`: likely wrong content.
6. `package.json`: postinstall runs `bin/install.js`, and `bin/` does not exist.
7. `src/superclaude/commands/spec-panel.md:220` tells the agent to read a file by its source checkout path, which breaks the project rule.

## Patterns
- The plugin folder copy `plugins/superclaude/` holds many stale or never-built copies.
- 7 files are tracked in git although .gitignore ignores them; tests need several.
- Some tests read data under `.dev/`, so cleaning `.dev/` could break them.
- Tooling faults seen: `repo-inventory.sh` restarts batch numbers in each domain, so its batches overlap (the files were re-cut
  into 50s for this run); the scanner, validator agents have no write tool although their definitions say to write reports (the
  orchestrator saved their replies word for word).
