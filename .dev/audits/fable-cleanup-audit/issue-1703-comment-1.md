## In plain words

Background: An automated audit (the command `/sc:cleanup-audit`, all three passes, run by Claude Fable 5.2 on 2026-12-25) read the 3,448 files of this repository that are in its scope and asked of each one whether it is unused, out of date, a copy of another file, or in the wrong place. It only wrote recommendations. It changed, moved and deleted no repository file.

What each answer does:
- "Agreed" on an item: it becomes a candidate for a later, separate cleanup change. Nothing is removed by this report.
- "Keep" or "wrong" on an item: the file stays and the reason is recorded on issue 1703.
- No answer: nothing happens.

Risks: The findings were made by AI agents that could read and search files but could not run anything. No test and no build was run. Removing a file from these lists without running the test suite first could break installation, tests or something loaded while the program runs. The 9 delete candidates were each re-checked by a second agent, which is a second text search, not proof.

This is comment 1 of 5 from the second cleanup audit (all three passes, run by Claude Fable 5.2, automated). Comments 2 to 5 hold the full list of findings by area. The same text as one file: [AUDIT-ALL.md](https://github.com/IronbellyOrg/IronClaude/blob/ironbelly/cleanupaudit-fable/.dev/audits/fable-cleanup-audit/AUDIT-ALL.md). The command's own final report: [final-report.md](https://github.com/IronbellyOrg/IronClaude/blob/ironbelly/cleanupaudit-fable/.claude-audit/final-report.md). Working files: [.claude-audit/](https://github.com/IronbellyOrg/IronClaude/blob/ironbelly/cleanupaudit-fable/.claude-audit) on the branch `ironbelly/cleanupaudit-fable`.

## The result in numbers

| Step | What it did | Result |
|---|---|---|
| Scope | 60,867 files are tracked in git. Hidden folders (`.dev/`, `.claude/`, `.github/` and others) and the planning-tool folders are left out by the command. | 3,448 files in scope |
| Pass 1, quick scan | 69 agents read every file in scope, 50 files each | 3 delete, 461 look at, 2,984 keep. All 3,448 files classified exactly once. |
| Pass 1 check | 7 agents re-tested 345 findings (10%) from scratch | 341 confirmed, 4 wrong details (1.2%), all 3 deletes confirmed. Pass. |
| Pass 2, detailed review | 19 agents wrote an 8-point profile for each of the 461 flagged files | 6 delete, 1 move, 301 look at, 153 keep after all |
| Pass 2 check | 2 agents re-tested 47 findings (10%), with all 6 deletes | 47 confirmed. Pass. |
| Pass 3, file-to-file comparison | 14 agents compared files across 14 subject groups, using checksum and diff tables measured beforehand | 37 files to merge, 5 to move, 79 distinct look-at findings, 30 broken references. (The groups' own count lines add up to 135 look-at findings; that figure counts 42 old top-level files already flagged in Pass 2 and several findings that two groups both reported.) 2 deletes, both already found earlier. |
| Pass 3 check | 2 agents re-tested 56 findings | 52 confirmed. The other 4 had an incomplete list of references to update; the recommendation stood. Pass. |

Total: **9 files to delete, 6 to move, 37 to merge, 301 files to look at**, plus the cross-file findings of Pass 3.

Severity words used below. **Delete candidate**: no reference found by two independent searches. **High**: something is broken now, or points at a thing that does not exist. **Medium**: code or structure that nothing uses, or the same thing kept twice. **Low**: out-of-date or misplaced content that misleads a reader but breaks nothing. The severity of the per-file findings was assigned mechanically from the defect type the reviewing agent recorded (broken reference, structural issue, stale, misplaced).

## The findings that matter most

Each of these was read by me in the agents' reports. The ones marked "checked directly" I also verified myself against the files.

1. **High. A rule file holds the wrong text.** `src/superclaude/rules/core/anti_sycophancy.md` (the rules against agreeing just to please) is a byte-for-byte copy of `src/superclaude/rules/core/anti_hallucination_task_completion_rules.md` (checked directly: both have the sha256 `5dda8215...`). The anti-flattery text is not in the tree at all, yet `src/superclaude/rules/core/ib_agent_core.md:291` promises it. Action: restore the real text from git history.
2. **High. The plugin build cannot run.** `scripts/build_superclaude_plugin.py:18` reads `plugins/superclaude/manifest/`, which does not exist (checked directly), so the Makefile target `build-plugin` fails. `VERSION` (value `3.7`, while `pyproject.toml:7` says `6.5.0`) is read only by that script.
3. **High. The plugin copy `plugins/superclaude/` is out of date and partly broken.** Of 149 files, 100 are identical to their source in `src/superclaude/`, 48 differ and 1 has no source. The 5 differing hook scripts lack bug fixes the source has. `plugins/superclaude/hooks/hooks.json` points every command at `~/.claude/hooks/`, which a plugin-only install does not have. Four plugin commands start skills the plugin does not ship. `pyproject.toml:82` puts this stale tree in every built package although no code reads it. Decision for the owner: retire the plugin copy, or regenerate it.
4. **High. `package.json` describes an npm package that cannot install.** It is at version 4.1.7, runs `bin/install.js` and `bin/update.js`, and there is no `bin/` folder (checked directly). Its repository link points at the upstream project.
5. **High. `SECURITY.md` belongs to another project.** It is the upstream project's policy and sends security reports to the upstream maintainer and repository, not to this fork (checked directly: its opening lines name "SuperClaude Framework").
6. **High. Two commands break the project rule against repository-only paths.** `src/superclaude/commands/spec-panel.md:220` (checked directly) and `src/superclaude/commands/spec-panel-stoprule.md:229` tell the agent to read `src/superclaude/examples/release-spec-template.md`, a path that does not exist once the command is installed in another project. The plugin copies carry the same lines.
7. **Medium. Two agents point at a skill that is not in the source.** `src/superclaude/agents/rf-qa.md:83` and `src/superclaude/agents/rf-qa-qualitative.md:84` refer to a `task-builder` skill; `src/superclaude/skills/task-builder` does not exist (checked directly). A `task-builder` skill folder does exist in `~/.claude/skills/` on the machine this audit ran on, from a source I did not trace, so the reference works here and would not on an install made only from this repository.
8. **Medium. About 40 code modules have no caller in the product.** `src/superclaude/cli/audit/` (40 of its 43 files flagged) is imported only by its own tests; `reachability.py` has no importer at all. In `src/superclaude/cli/pipeline/` the product uses only `process.py` and `frontmatter.py`, yet `__init__.py:23-89` loads everything on every import; 13 modules there are flagged, and 33 test files under `tests/pipeline/` depend on the same decision.
9. **Medium. The top-level `agents/`, `commands/` and `skills/` folders are a stale third copy** (43 files, 77 of the compared files differ from the source). The only code that reads any of it is a fallback at `src/superclaude/cli/install_skill.py:91-95`. Three agents there are ones the installer actively removes from users' machines. Action: retire the three folders in one change with the test lines that name them.
10. **Medium. Two shipped folders are installed by nothing.** `src/superclaude/modes/` (8 files) and `src/superclaude/mcp/` (15 files) are in the package, but no installer copies them and no code reads them.
11. **Medium. The same small helper is written many times.** A "write a file safely" helper exists in about 29 copies across `src/superclaude/cli/`; five of them do not flush to disk before renaming (`review/manifest.py:156`, `review/decide/eval/cases.py:800`, `calls.py:287`, `score.py:147`, `report.py:467`). The installer's copy loop is written four times; timestamp, hash and git-runner helpers are repeated in the same way.
12. **Medium. The live release test depends on the oldest record folder.** 38 `reuse:` lines in `docs/testing/release/` point at guides in `docs/testing/v5.0.0/`, although two newer folders hold newer versions of the same guides. Also, `audit.log` is treated as a required record but `.gitignore:86` ignores `*.log`, so three release folders have it and three do not.
13. **Low. Out-of-date descriptions of the project at the top level.** `PROJECT_INDEX.json` and `PROJECT_INDEX.md` describe version 4.3.5 and their generator is gone; `src/superclaude/__version__.py` says 0.4.0 and nothing imports it; `KNOWLEDGE.md` and `README.md:124` point at files removed in 6.0.0.
14. **Low. Test data that no test loads.** About 26 fixture and record files in 7 families (for example `tests/pr_submit/fixtures/review-*.json` and `tests/sweep/fixtures/captured-*.json`).
15. **A defect in the audit tool itself.** The inventory script of the command (`src/superclaude/skills/sc-cleanup-audit-protocol/scripts/repo-inventory.sh`) numbered its batches wrongly in this run: it produced 36 uneven batches of 47 to 270 files instead of batches of 50. I re-split its file list into 69 batches of 50 by hand. This is worth its own bug report.

## The 9 delete candidates

| File | Why | Found in |
|---|---|---|
| `scripts/githubhttps.sh` | A one-off personal setup script that rewrites the global git settings when run; 0 references. | Pass 1, re-confirmed in Pass 3 |
| `docs/Templates/__init__.py` | An empty code file, the only file in its folder; 0 references. | Pass 1 |
| `src/superclaude/__version__.py` | Holds the old version 0.4.0; nothing imports it; the real version is in `src/superclaude/__init__.py:8`. | Pass 1 |
| `return-contract.yaml` | Leftover output at the repository root of a command removed in 6.0.0; 0 references. | Pass 2 and Pass 3 |
| `scripts/cleanup.sh` | 0 references, replaced by `make clean`, and it calls `scripts/validate_pypi_ready.py`, which does not exist. | Pass 2 |
| `superclaude` (file at the repository root) | A wrapper script with 0 references; the installed `superclaude` command replaces it. | Pass 2 |
| `tests/audit/fixtures/broken_registry.py` | Test sample that no test loads. | Pass 2 |
| `tests/audit/fixtures/consumer.py` | Test sample that no test loads. | Pass 2 |
| `tests/run_ledger/fixtures/run_create_stdout.json` | A raw capture no test loads; the same content is inside the sample the tests do use. | Pass 2 |

Before any of these is removed: run `uv run pytest` once without the file.

## The 6 move recommendations

| File | Move to | Why |
|---|---|---|
| `tests/cli/eval/test_panel_slots.py` | `tests/cli/review/` | It tests `superclaude.cli.review.panel`, not the eval package. |
| `src/superclaude/scripts/session-init.sh` | `src/superclaude/hooks/scripts/` | Removes three special cases in the installer and the Makefile. |
| `docs/dev/lens-contribution-policy.md` | `docs/swarm/lens-contribution-policy.md` | Replaces a file there that only points back to it; 5 references to update. |
| `tests/unit/test_cli_install.py`, `tests/unit/test_cli_doctor.py`, `tests/unit/test_install_ccsession.py` | `tests/cli/` | The other 10 installer tests are there. Optional. The checker found more references to update than the report listed: `tests/skills/test_review_severity_rule.py:536`, `timings.json`, `install_skills.py:20` and several documents. |

## How this compares with the lists in issue 1703

Issue 1703 summarises an earlier audit of 2026-12-23 that ran only the first pass. This audit was run from scratch and did not copy it. I read the issue's lists only after my own passes 1 and 2 were finished, and looked up each file it names in my own results.

**Size.** The earlier audit had 3,310 files in scope and reported 9 delete, 225 look at, 3,032 keep. This one had 3,448 in scope (the repository has grown) and reports 9 delete, 301 look at after the detailed review (461 after the first pass), 6 move and 37 merge.

**Delete list: 4 of the earlier 9 agree, 4 are held one step back here, 1 differs.**

| File in the issue's delete list | This audit | Note |
|---|---|---|
| `src/superclaude/__version__.py` | Delete | Agrees. |
| `scripts/githubhttps.sh` | Delete | Agrees. |
| `docs/Templates/__init__.py` | Delete | Agrees. |
| `tests/run_ledger/fixtures/run_create_stdout.json` | Delete | Agrees. |
| `src/superclaude/cli/vocabulary.py` | Look at | Same facts (nothing imports it, the scanner it served is gone). Held back because the agents could not read git history to confirm the removal was deliberate. |
| `src/superclaude/cli/recommend/models.py` | Look at | Same facts (a settings class nothing uses). The alternative to deleting is to make `commands.py` use it. |
| `src/superclaude/cli/pipeline/validation_text.py` | Look at | Same facts (no importer, tests included). The strongest of these four. |
| `tests/pr_submit/fixtures/rereview-then-decline.json` | Look at | Same facts. The alternative to deleting is to make the matching test load it. |
| `docs/swarm/lens-contribution-policy.md` | Keep, and the opposite move | It is named by `docs/swarm/release-notes-v1.md:271`. Pass 3 recommends moving the real document from `docs/dev/` into its place instead of deleting the pointer. |

Five delete candidates here are not in the issue: `return-contract.yaml`, `scripts/cleanup.sh`, the root file `superclaude`, `tests/audit/fixtures/broken_registry.py` and `tests/audit/fixtures/consumer.py`.

**Merge list.** The issue reports 93 sets of identical files; this audit measured 95 (`.claude-audit/pass3/inputs/exact-duplicates.md`). Both name the same strongest case, the `anti_sycophancy.md` rule file; this audit goes further and says the file has the wrong content and needs its real text restored, not a merge. Both found the simple plan template kept in three places. The issue says 88 plugin files are identical to their source and calls that probably deliberate; this audit measured 100 identical, and adds the part the issue did not have: 48 plugin files differ from their source, and 32 of them should be brought back in line.

**Move list.** The issue has none, because the first pass does not judge placement. This audit has 6.

**Look-at list, the issue's six strongest cases.**
1. `src/superclaude/cli/audit/`: agrees. The issue noted its own uneven labelling (2 of 43 files flagged). Here 40 of the 43 are flagged, in both passes.
2. `src/superclaude/cli/pipeline/`: agrees in substance. The issue names 22 modules with no caller; this audit flags 13 per file and adds that the product uses only `process.py` and `frontmatter.py`.
3. Templates under `src/superclaude/templates/`: agrees (45 there, 41 here after the detailed review).
4. Old top-level `agents/`, `commands/`, `skills/`: agrees (39 there, 43 here). The issue's open question, whether something still loads them, is answered: the only reader found is the fallback at `src/superclaude/cli/install_skill.py:91-95`, and the root plugin settings file says version 4.3.0.
5. `package.json` and the missing `bin/` folder: agrees.
6. `src/superclaude/commands/spec-panel.md` line 220: agrees, and this audit found the same line in `spec-panel-stoprule.md:229` and in both plugin copies.

**New here, not in the issue:** the broken plugin build, the plugin hooks that lack bug fixes, `SECURITY.md` belonging to another project, the two unused shipped folders `modes/` and `mcp/`, the repeated helper functions, the release test's dependency on the `v5.0.0` records, the `audit.log` ignore conflict, and the two agents pointing at a skill that is not in the source.

## What was not covered or could not be verified

- **Hidden folders were not audited**: `.dev/`, `.claude/`, `.github/` and every other path that starts with a dot, and the planning-tool folders `_bmad/`, `_bmad-output/`, `_planning-input/`. That is 57,419 of the 60,867 tracked files. The command excludes them by design.
- **No test, build or install was run.** The agents had only file reading and text search. Every "nothing uses this" finding is a text search result. Code loaded by a computed name could be missed.
- **The 2,984 files the first pass marked "keep" got no detailed profile.** The detailed review covered the 461 flagged files only, as the command specifies. Pass 3 looked at kept files again only where they belonged to a comparison group.
- **Three early first-pass batches (3, 4 and 6) read only a sample of their files' opening lines**, by their own admission. Their findings passed the spot-check and were not regenerated.
- **Pass 3 compared files by subject group, not every file against every other.** Near-duplicates that sit in different groups can be missed. Exact duplicates were measured across the whole scope by checksum.
- **Git history was not read**, so "when and why was this removed" could not be answered; several look-at findings wait on exactly that.
- **The checkers are the same model with the same tools as the agents they checked.**
- **Whether anyone installs this project as a Claude Code plugin is unknown**; the plugin findings depend on it.
- One run of `deep-opus` in the decide skill with its judge seat missing was not traced (group 14 says so).

## How the audit was run

- Command: `/sc:cleanup-audit . --pass all --unattended --report-dir .dev/audits/fable-cleanup-audit`, in the worktree branch `ironbelly/cleanupaudit-fable`.
- Model: the session and every one of its 117 helper agents ran on Claude Fable 5.2. The agent files name another model tier; the helper agents were started with an explicit model override because the owner asked for Fable 5.2.
- Changes I made to the command's routine, all stated here: the first-pass batches were re-split by hand (finding 15 above); the detailed review covered the flagged files only; the helper agents cannot write files, so their reports were copied out of their session records without editing; the detailed review started while the last first-pass checkers were still finishing (they passed).
- Working files of the command: `.claude-audit/` (final report `.claude-audit/final-report.md`, pass summaries `.claude-audit/pass1-summary.md`, `pass2-summary.md`, `pass3-summary.md`, 69 + 19 + 14 batch reports under `pass1/`, `pass2/`, `pass3/`, the checker reports under `validation/`, the measured duplicate tables under `pass3/inputs/`). Two generated lists of more than 1,000 lines are kept out of git and listed with their checksums in `.dev/audits/fable-cleanup-audit/raw-records.md`.

