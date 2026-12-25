# Group 01: Root files and build infrastructure (Pass 3)

**Status**: Complete
**Files in group**: 21   **Profiled**: 13   **Sampled / directory-assessed**: 0 (8 more carried from Pass 2 with one line each)
**Date**: 2026-12-25
**Agent**: audit-comparator
**Tier**: Deep

## Answers to the group questions

**1. Do the version numbers agree? No.** Only the two places the release script writes agree (`scripts/release_prep_write.py:104` bumps `pyproject.toml` and `src/superclaude/__init__.py`, nothing else).

| Place | Value | Maintained? | Status |
|---|---|---|---|
| `pyproject.toml:7` | 6.5.0 | yes (release script) | correct |
| `src/superclaude/__init__.py:8` | 6.5.0 | yes (release script) | correct; read by `cli/main.py:15`, `cli/doctor.py:394`, `pytest_plugin.py:201` |
| `uv.lock:1908` | 6.5.0 | yes (uv) | correct |
| `README.md:71` | v6.5.0 | by hand | correct; the README has no badges |
| `CHANGELOG.md:111` | 6.5.0 | by hand | correct |
| `src/superclaude/__version__.py:3` | 0.4.0 | no | stale, 0 importers; already tracked in Pass 1 (DELETE, batch 18) |
| `tests/__init__.py:10` | 0.4.0 | no | stale; already tracked in Pass 2 (KEEP, drop the line) |
| `VERSION:1` | 3.7 | no | stale; already tracked in Pass 2 |
| `package.json:3` | 4.1.7 | no | stale; already tracked in Pass 1/2 |
| `.claude-plugin/plugin.json:3` (hidden, referrer only) | 4.3.0 | no | stale; Group 04 owns the root-plugin question |
| `PROJECT_INDEX.md:4`, `PROJECT_INDEX.json:5` | 4.3.5 | no | stale; already tracked in Pass 2 |
| `SECURITY.md` line 842 | 4.1.5 | no | stale; already tracked in Pass 2 |

Seven different version values sit in the tree (6.5.0, 0.4.0, 3.7, 4.1.7, 4.3.0, 4.3.5, 4.1.5). Every wrong one is in a file already flagged for removal or edit, so no new finding beyond this table.

**2. Which root files are clutter?** `return-contract.yaml` (new DELETE below), plus the seven already tracked: `POST-REFLECT-TASK.md`, `PROJECT_INDEX.md`, `PROJECT_INDEX.json`, `VERSION`, `package.json`, `superclaude`, `SECURITY.md` (stale content, right place), and `repro/` (one file).

**3. Does `package.json` point at files that exist?** No. `bin/` has 0 files (Glob `bin/**`). Already tracked in Pass 2.

**4. Broken Makefile targets.** `build-plugin` and `sync-plugin-repo` are broken (already tracked, the Makefile itself says so at lines 607-608). New: `translate` is a dead target (profile below). Every other target's script exists: `scripts/ruff.sh`, `scripts/ci_selection.py`, `scripts/verify_deps.py`, `tests/ci_support/lanes.yaml`, `src/superclaude/tools/arch_lint.py`, `src/superclaude/contracts/__init__.py`, `src/superclaude/skills/sc-reflect-protocol/refs/cost-profile.yaml`.

**5. Does README/CONTRIBUTING describe things that do not exist?** One new case: `README.md:124` tells the reader to run `uv run pytest tests/pm_agent/ -v` and that folder does not exist. All 22 doc links in the README and all paths named in CONTRIBUTING that I checked exist.

**6. Do `CLAUDE.md` and `AGENTS.md` overlap?** No. `AGENTS.md` is a 3-line pointer to `CLAUDE.md`.

## Profiles

### `return-contract.yaml`

| Field | Value |
|---|---|
| **What it does** | Nothing. It is the leftover result file of one finished run: 12 completed steps (`validate-config` to `panel-review`), `outcome: SUCCESS`, empty resume command. |
| **Nature** | Run output (transient artifact) committed at the repository root. |
| **References** | Grep `suggested_resume_budget\|release-spec-synthesis\|resume_command` in `src/ tests/ scripts/ docs/ plugins/` and root `*.md`: 0 hits in `src/`, `tests/`, `scripts/`, `plugins/`. Hits only in `KNOWLEDGE.md:309` (a different, removed sprint feature) and `docs/testing/v5.0.0/user/D13-prd-portify-cleanup-audit.md:273,294,307,519`, which shows this exact file shape as the output of `superclaude cli-portify run`. `.gitignore` has no rule for it. |
| **Similar files** | Other skills write a file with the same name but a different shape into a report folder (`src/superclaude/skills/sc-implement-protocol/scripts/unattended_report.py:440`, contract version 1.1 with `status`, `slug`). This root file has none of those fields, so it is not one of them. 0% overlap in fields. |
| **Superseded?** | Its writer is gone: `/sc:cli-portify` was removed in 6.0.0 (`docs/releases/v6.0.0.md:118`); Glob `src/superclaude/commands/cli-portify.md`, `src/superclaude/cli/cli_portify/**`, `src/superclaude/skills/sc-cli-portify*/SKILL.md`: 0 files. |
| **Currently used?** | No. Not in Makefile, CI workflows or pre-commit. One side effect: `unattended_report.py:286-287` refuses a report folder that "already holds a return-contract.yaml", so a run pointed at the repository root would be refused because of this stray file. |
| **Recommendation** | DELETE. Zero references to the root path; writer removed in 6.0.0; it is a one-time run output. Dynamic loading ruled out: (1) not under `src/superclaude/`, so no install or sync-dev copy; (2) not in `plugins/`; (3) not a Python module or entry point; (4) not under `tests/`, no fixture loader reaches the root; (5) not an eval suite. |

### `Makefile`

| Field | Value |
|---|---|
| **What it does** | The developer entry point: install, test, lint, sync `src/superclaude/` to `.claude/`, verify that sync, architecture checks, plugin build. |
| **Nature** | Build infrastructure. |
| **References** | `.github/workflows/test.yml:80,91,195,258,262,266,270`, `.github/workflows/ci-trial.yml:47,58`, `.pre-commit-config.yaml:138,163`, `update.sh:9`, `CLAUDE.md:109-113`, `README.md:194-203`, `CONTRIBUTING.md:42`. |
| **Similar files** | `scripts/cleanup.sh` does everything the `clean` target does (lines 73-78) plus about 25 more removals (see matrix). `README.md:194-203` and `CLAUDE.md:109-113` repeat the target list by hand. |
| **Superseded?** | No. |
| **Currently used?** | Yes, by CI and pre-commit (citations above). |
| **Recommendation** | FLAG. Action: delete the `translate` target (lines 104-121) and its help line 611. Evidence: it is not in `.PHONY` (line 1); it links a binary from one person's home folder (`~/github/neural/src-tauri/target/release/neural-cli`, line 110); its outputs `README-zh.md` and `README-ja.md` do not exist (Glob `README-*.md`: 0); Grep `README-(zh\|ja)\|neural-cli\|make translate` in root, `docs/`, `src/`, `scripts/`, `tests/`, `.github/`: hits only in the Makefile itself. What would settle it: the owner confirming nobody translates the README. Already tracked, not re-flagged: `build-plugin` and `sync-plugin-repo` (lines 83-102) cannot run. Notes, no action asked: `sync-cost-profile` (577-579) only prints two lines and says so; `reflect-eval` and `reflect-eval-quick` (560-572) run `.dev/eval-workspaces/sc-reflect/grader.py`, a file in the archive area, and the quick one states it runs the full set. |

### `pyproject.toml`

| Field | Value |
|---|---|
| **What it does** | Package definition: name `superclaude` 6.5.0, dependencies, the two commands (`superclaude`, `ic`), the pytest plugin, and tool settings for pytest, ruff, mypy, coverage. |
| **Nature** | Build configuration. |
| **References** | `scripts/release_prep_write.py:104`, `tests/unit/test_cli_install.py:432-455`, `update.sh:7` (through `pipx install ./`). Build convention. |
| **Similar files** | `package.json` (a second, dead package manifest, already tracked). `uv.lock` agrees on version. |
| **Superseded?** | No. |
| **Currently used?** | Yes. |
| **Recommendation** | FLAG, two actions. (a) Lines 77, 82 and 87 ship the whole `plugins/` folder inside every built package as `superclaude/_plugins`. Grep `"_plugins"\|superclaude/_plugins\|_plugins/` in `src/`, `scripts/`, `tests/`, `docs/`, root: the only readers are `tests/unit/test_cli_install.py:345,455`, which only assert the files are present. No installer reads `_plugins` (the installers read `_src`: `src/superclaude/cli/install_templates.py:142`, `install_user_setup.py:83`). So the plugin mirror (149 files, Group 03) is shipped to every user and used by nothing at run time. Action: when Group 03's verdict on `plugins/` is taken, drop these three lines and the `_PLUGIN_RESOURCES` baseline in that test in the same change. (b) Lines 59-62 send "Homepage", "Bug Tracker" and "Documentation" to the upstream project `SuperClaude-Org/SuperClaude_Framework`. This is a static mention, not a rule violation, but anyone following the package metadata lands on the project this fork must never interact with. Action: point them at the fork or remove them; owner decision. Note: line 129 registers a marker described as "using hypothesis", but `hypothesis` is not in `uv.lock` and no test imports it (Grep `^\s*(import\|from) hypothesis` in `tests/`: 0). |

### `uv.lock`

| Field | Value |
|---|---|
| **What it does** | Pins the exact dependency versions `uv` installs. |
| **Nature** | Generated lock file. |
| **References** | Read by every `uv run` in the Makefile and CI. `PROJECT_INDEX.md:81`. |
| **Similar files** | None. |
| **Superseded?** | No. |
| **Currently used?** | Yes. `uv.lock:1907-1908` holds `superclaude` 6.5.0, matching `pyproject.toml:7`. |
| **Recommendation** | KEEP. Build convention; version agrees. |

### `update.sh`

| Field | Value |
|---|---|
| **What it does** | Four commands to refresh a clone: `pipx install --force ./`, `superclaude install --force`, `make sync-dev`, `superclaude doctor`. |
| **Nature** | Shell script. |
| **References** | `tests/cli/test_update_script.py:12`, `docs/getting-started/upgrading.md:113`. |
| **Similar files** | The root `superclaude` wrapper is unrelated (this script calls the installed command, not the wrapper). The CLI has its own `superclaude update` (`src/superclaude/cli/main.py:389`), which `README.md:75` tells users not to use for upgrades; the two are different paths, not copies. |
| **Superseded?** | No. |
| **Currently used?** | Yes, documented and tested. |
| **Recommendation** | KEEP. |

### `LICENSE`

| Field | Value |
|---|---|
| **What it does** | MIT licence text for the project. |
| **Nature** | Legal file. |
| **References** | `pyproject.toml:90`, `NOTICE:6`. |
| **Similar files** | `src/superclaude/skills/sc-closeout-protocol/LICENSE` and its plugin copy: 2% overlap (computed); they are the Apache 2.0 text for adapted third-party files, a different licence. |
| **Superseded?** | No. |
| **Currently used?** | Yes, shipped in the package. |
| **Recommendation** | KEEP. |

### `NOTICE`

| Field | Value |
|---|---|
| **What it does** | Lists three third-party components and where their licences are kept. |
| **Nature** | Legal file. |
| **References** | `src/superclaude/cli/eval/pty/PROVENANCE.md:7,79`, `scripts/worktree_cleanup_PROVENANCE.md:3`. |
| **Similar files** | None. |
| **Superseded?** | No. |
| **Currently used?** | Yes. Entries 2 and 3 check out: `src/superclaude/skills/sc-closeout-protocol/LICENSE`, `scripts/worktree_cleanup.py` and `scripts/worktree_cleanup_PROVENANCE.md` exist. |
| **Recommendation** | KEEP. Entry 1 (lines 12-28) says a copied library and its licence sit in `src/superclaude/cli/eval/pty/`; that folder holds only `CHECKLIST.md` and `PROVENANCE.md`. Already tracked in Pass 2 (batch 11, the `CHECKLIST.md` profile and its broken-reference list name `NOTICE:21`). The same owner decision removes or corrects this entry. |

### `README.md`

| Field | Value |
|---|---|
| **What it does** | Project front page: what IronClaude is, install, upgrade, commands, doc map. |
| **Nature** | Documentation. |
| **References** | `pyproject.toml:9,89`. |
| **Similar files** | Computed overlaps with other READMEs are all 29% or lower (`docs/memory/README.md` 29%, `docs/developer-guide/README.md` 26%, `docs/testing/release/README.md` 21%); none is a copy. Lines 194-203 repeat the Makefile target list that `CLAUDE.md:109-113` and `Makefile:582-614` also carry. |
| **Superseded?** | No. |
| **Currently used?** | Yes. |
| **Recommendation** | KEEP, with one broken reference to fix (line 124, listed below). Checked and true: all 22 linked doc files exist; the five fixtures named at lines 147-151 exist (`src/superclaude/pytest_plugin.py:46,59,72,97,118`); version 6.5.0 at line 71. Already tracked: line 75 says no 6.3.0 was tagged while `docs/releases/v6.3.0.md` exists (Pass 2 FLAG on that file); line 225 itself says `PROJECT_INDEX.md` is out of date. |

### `CHANGELOG.md`

| Field | Value |
|---|---|
| **What it does** | Change log by release: Unreleased, 6.5.0, 6.4.1, 6.4.0, 6.1.0, 6.0.0, 5.0.0. |
| **Nature** | Documentation. |
| **References** | `scripts/release_prep.py:102`, `README.md:222`. |
| **Similar files** | `docs/releases/v*.md` carry the same releases in long form, by design. The changelog has no 6.3.0 section, which agrees with the README and disagrees with `docs/releases/v6.3.0.md` (already tracked). |
| **Superseded?** | No. |
| **Currently used?** | Yes, read by the release script. |
| **Recommendation** | KEEP. I read only its headings, not its 1100+ lines. |

### `CLAUDE.md`

| Field | Value |
|---|---|
| **What it does** | The rules Claude Code loads for this repository: never stage `.claude/`, pull requests to the fork only, no checkout paths in installed files, worktree rules. |
| **Nature** | Agent instruction file, loaded by name. |
| **References** | `AGENTS.md:3`, `tests/core/test_how_we_work_routing_table.py:346`, `tests/core/test_project_claude_md_absolute_rules.py:116`. |
| **Similar files** | `src/superclaude/core/CLAUDE.md`: 23% overlap (computed); a different file with a different job (the one installed for users). `CONTRIBUTING.md:54-70` repeats the pull-request rule in short form (about 10%, estimated by reading). `AGENTS.md`: no shared content. |
| **Superseded?** | No. |
| **Currently used?** | Yes. |
| **Recommendation** | KEEP. One false statement to correct: line 109 says `make install` gives "dev dependencies (ruff included)". The dev extra at `pyproject.toml:46-51` has no ruff and `uv.lock` has no `ruff` package; ruff runs through `scripts/ruff.sh` with the version in `.ruff-version` (`CONTRIBUTING.md:52` says this correctly). Tests pin parts of this file, so check the pins when editing. |

### `AGENTS.md`

| Field | Value |
|---|---|
| **What it does** | One paragraph pointing other AI coding tools at `CLAUDE.md` and the routing guide. |
| **Nature** | Agent instruction pointer. |
| **References** | `tests/core/test_how_we_work_routing_table.py:346`, `PROJECT_INDEX.md:87`. |
| **Similar files** | `CLAUDE.md`: 0% duplicated content, it only links to it. |
| **Superseded?** | No. |
| **Currently used?** | Yes, by convention and pinned by a test. |
| **Recommendation** | KEEP. Both paths it names exist. |

### `CONTRIBUTING.md`

| Field | Value |
|---|---|
| **What it does** | Contributor rules: no new lint or test failures, four checks before a pull request, how to open one on the fork, branch rules, how to claim an issue. |
| **Nature** | Documentation (GitHub convention file). |
| **References** | `docs/developer-guide/git-standards-protocols.md:112`, `PROJECT_INDEX.md:87`. |
| **Similar files** | `CLAUDE.md:39-78` (the pull-request rule, about 10% shared, estimated by reading). The two agree. |
| **Superseded?** | No. |
| **Currently used?** | Yes. |
| **Recommendation** | KEEP. Verified to exist: `scripts/ruff.sh`, `.ruff-version`, `.github/branch-roles.conf`, `.github/rulesets/protect-staging.json`, `.github/CODEOWNERS`, `docs/developer-guide/branch-protection.md`, `docs/developer-guide/release-procedure.md`. Cosmetic: the title (line 1) still says "SuperClaude Framework" while line 3 says IronClaude fork. |

### `KNOWLEDGE.md`

| Field | Value |
|---|---|
| **What it does** | A lookup list of hard-won debugging lessons, each pointing at the longer record. |
| **Nature** | Documentation. |
| **References** | `CLAUDE.md:188`, `README.md:224`, `src/superclaude/cli/audit/profiler.py:47`. |
| **Similar files** | `docs/memory/` (Group 06 compares the two; I did not). |
| **Superseded?** | Partly. Four of its five lesson sections (lines 156, 209, 223, 269) are about the `roadmap` and `sprint` commands removed in 6.0.0. |
| **Currently used?** | Yes as a file; the first section (freshness hooks, line 12) is about live code. |
| **Recommendation** | FLAG. Action: move the four sections about removed code (lines 156-end) to an archive or mark each "historical, code removed in 6.0.0". Evidence: the files they point at are gone (Glob `src/superclaude/cli/roadmap/**` and `src/superclaude/cli/sprint/**`: 0 files); `README.md:224` already warns the reader about this instead of fixing it. What would settle it: the owner's choice between archive and label. |

### Files already deep-profiled in Pass 2

- `POST-REFLECT-TASK.md`: auto-KEEP: profiled in Pass 2 (FLAG, misplaced task file). Nothing new.
- `PROJECT_INDEX.md`: auto-KEEP: profiled in Pass 2 (FLAG, stale). New relations: `src/superclaude/execution/reflection.py:321-334` looks for this file and lowers a score when it is older than 7 days (that module is itself flagged as never called, Pass 2 index line 316); `src/superclaude/agents/repo-index.md:17,30,31` tells the agent to regenerate it. Deleting the index means editing `repo-index.md` and `README.md:225` in the same change.
- `PROJECT_INDEX.json`: auto-KEEP: profiled in Pass 2 (FLAG, stale). New relation: it and the `.md` disagree with each other (see matrix).
- `SECURITY.md`: auto-KEEP: profiled in Pass 2 (FLAG, belongs to another project). Nothing new.
- `VERSION`: auto-KEEP: profiled in Pass 2 (FLAG, stale). Its only reader is still `scripts/build_superclaude_plugin.py:25`.
- `package.json`: auto-KEEP: profiled in Pass 2 (FLAG, points at missing `bin/`). New relation: `pyproject.toml:84-92` does not ship it, and no doc tells users to install through npm (Grep `package\.json\|@bifrost_inc` in root, user and developer docs, `scripts/`, `.github/`: 0 real hits).
- `superclaude`: auto-KEEP: profiled in Pass 2 (DELETE, redundant wrapper). Nothing new; `update.sh` does not use it.
- `repro/boundary_fork_repro.py`: auto-KEEP: profiled in Pass 2 (FLAG). Confirmed the line it targets is still live (`src/superclaude/cli/pipeline/process.py:213`). `tests/estimate/test_classify_paths.py:119,124` uses the string `repro/z.py` only as a sample path, not this file.

## Duplication Matrix

| File A | File B | Overlap % | Key Differences | Recommendation |
|--------|--------|-----------|-----------------|----------------|
| `PROJECT_INDEX.md` | `PROJECT_INDEX.json` | about 85% (estimated by reading) | Same snapshot in two formats. They contradict each other: `.md:16` says 36 skills, `.json:109` says 26; `.md:68` lists a `prd/` subpackage, `.json:94` does not; `.json:99` lists 3 more `pr_submit` files. | Already tracked in Pass 2: delete both together. |
| `CLAUDE.md` | `src/superclaude/core/CLAUDE.md` | 23% (computed) | Root file is this repository's rules; core file is what gets installed for users. I did not read the core file in full. | KEEP both (Group 09 owns the core file). |
| `CLAUDE.md` | `AGENTS.md` | 0% (estimated by reading) | `AGENTS.md` is a pointer only. | KEEP both. |
| `CLAUDE.md` lines 39-78 | `CONTRIBUTING.md` lines 54-70 | about 10% of `CLAUDE.md` (estimated by reading) | Same pull-request rule, short form in CONTRIBUTING; they agree. | KEEP both. |
| `README.md` lines 194-203 | `CLAUDE.md` lines 109-113, `Makefile` lines 582-614 | about 4% of the README (estimated by reading) | Three hand-kept lists of make targets; only `CLAUDE.md:109` has an error ("ruff included"). | KEEP; fix the one error. |
| `Makefile` target `clean` (73-78) | `scripts/cleanup.sh` | 100% of the target, about 15% of the script (estimated by reading) | The script also deletes every `*.bak`, `*.backup`, `*.tmp` file in the whole tree (lines 66-70), quotes `"*.egg-info"` so that pattern never matches (line 46), and ends by naming a script that does not exist (line 99). | Makefile target is canonical. Group 02 owns the script's verdict; it has no caller. |
| `pyproject.toml` | `package.json` | under 5% (estimated by reading) | Two package manifests with different names, versions (6.5.0 vs 4.1.7) and owners; only the first builds anything. | Already tracked in Pass 2 for `package.json`. |
| `LICENSE` | `src/superclaude/skills/sc-closeout-protocol/LICENSE` | 2% (computed) | MIT vs Apache 2.0. | KEEP both. |
| `README.md` | `docs/memory/README.md`, `docs/developer-guide/README.md`, `docs/testing/release/README.md` | 29%, 26%, 21% (computed) | Not read by me. | Left to Groups 05 and 06. |
| `return-contract.yaml` | `return-contract.yaml` files written by `sc-implement-protocol` | 0% of fields (estimated by reading) | Same name, older and unrelated shape. | DELETE the root file. |

No root file appears in `exact-duplicates.md` (I read all 95 groups).

## Files to CONSOLIDATE / MOVE / FLAG / DELETE

- `return-contract.yaml`: DELETE. Output of `superclaude cli-portify`, removed in 6.0.0 (`docs/releases/v6.0.0.md:118`); 0 references in `src/`, `tests/`, `scripts/`, `plugins/`.
- `Makefile`: FLAG. Remove the `translate` target (lines 104-121, help line 611): personal path, outputs do not exist, no caller.
- `pyproject.toml`: FLAG. (a) Lines 77, 82, 87 ship `plugins/` in every package and nothing reads it at run time; decide with Group 03. (b) Lines 59-62 point package links at the upstream project.
- `KNOWLEDGE.md`: FLAG. Archive or label the four sections about code removed in 6.0.0 (lines 156 onward).
- Small corrections on kept files: `CLAUDE.md:109` ("ruff included" is false); `README.md:124` (missing test folder).

## Broken References Found

New, verified by Glob:
- `README.md:124` -> `tests/pm_agent/` (missing; the tests are `tests/unit/test_confidence.py`, `test_self_check.py`, `test_reflexion.py`)
- `KNOWLEDGE.md:205` -> `src/superclaude/cli/roadmap/integration_contracts.py` (missing)
- `KNOWLEDGE.md:219` -> `src/superclaude/cli/roadmap/obligation_scanner.py` (missing)
- `KNOWLEDGE.md:265` -> `src/superclaude/cli/roadmap/spec_parser.py` (missing)
- `KNOWLEDGE.md:265` -> `src/superclaude/cli/roadmap/structural_checkers.py` (missing)

Already tracked in Pass 1/2, not counted: `NOTICE:21` -> `src/superclaude/cli/eval/pty/LICENSE`; `package.json:6,7,12` -> `bin/`; `Makefile:86` through `scripts/build_superclaude_plugin.py:18` -> `plugins/superclaude/manifest/`.

## Remaining / Not Audited

- `CHANGELOG.md` body: headings only.
- `KNOWLEDGE.md`: read the headings, lines 1-12 and 140-169, and grepped its `src/` paths; not the full text.
- `src/superclaude/core/CLAUDE.md`, `docs/memory/README.md`, `docs/developer-guide/README.md`: not read; overlap numbers are the computed ones.
- `CONTRIBUTING.md:76` `.github/issue-watch-approvers/` and the anchor in the link at line 82: not checked.
- Whether each of the 33 pytest markers in `pyproject.toml:111-144` is used by a test: not checked per marker.
- Whether the tag `v6.3.0` exists: no shell, not checked.
- `.dev/` was not searched, as instructed.

## Summary
- DELETE: 1 | CONSOLIDATE: 0 | MOVE: 0 | FLAG: 3 | KEEP: 9 | Broken references: 5
- Carried from Pass 2 unchanged (not in the counts above): 7 FLAG, 1 DELETE.

## Notes

- The version numbers are the clearest sign of the root's state: the two maintained places agree, and each of the five wrong values lives in a file that an earlier pass already marked for removal or edit. Removing those files fixes the version question with no extra work.
- The `plugins/` shipping lines in `pyproject.toml` are the one new finding that touches another group: Group 03's verdict on the plugin mirror should include them and the test baseline at `tests/unit/test_cli_install.py:345-455`.
- No repository rule violation found in this group. The upstream links in `pyproject.toml:59-62` and `package.json:18-27` are static mentions, which the rules allow.
