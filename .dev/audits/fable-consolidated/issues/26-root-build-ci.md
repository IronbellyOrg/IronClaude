**Priority:** High

## In plain words

Background: Files at the top of the repository describe another or an older project: the security policy, the npm wrapper, the package links, two project index files at version 4.3.5, a finished task file. The CI workflows pin actions to movable tags, and one pre-commit hook skips the first staged file. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: GitHub private vulnerability reporting on this repository, named in a short new `SECURITY.md`.
- `D1-b`: an address the owner names.
- `D1-c`: leave the file as it is.
- `D2-a`: remove it after a reference search.
- `D2-b`: keep it and restore `bin/`.
- `D2-c`: leave it as it is.
- `D3-a`: remove both and the line `README.md:225`.
- `D3-b`: build a generator and refresh them.
- `D3-c`: leave them as they are.

Risks: if nothing is done, this stays true: `SECURITY.md` sends vulnerability reports to another project's maintainer, and `package.json` describes an npm package that cannot install. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Files at the top of the repository describe another or an older project: the security policy, the npm wrapper, the package links, two project index files at version 4.3.5, a finished task file. The CI workflows pin actions to movable tags, and one pre-commit hook skips the first staged file. **The owner is asked to answer the 3 decisions in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** High: `SECURITY.md` sends vulnerability reports to another project's maintainer, and `package.json` describes an npm package that cannot install.

**Decisions: 3 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | Who receives security reports for this project? | `D1-a`: GitHub private vulnerability reporting on this repository, named in a short new `SECURITY.md`. `D1-b`: an address the owner names. `D1-c`: leave the file as it is. | `D1-a`, because it needs no personal address in a file (Agent triage) | OPEN. N/A: no dependency |
| D2 | Keep `package.json` (an npm wrapper at version 4.1.7 whose install script is missing)? | `D2-a`: remove it after a reference search. `D2-b`: keep it and restore `bin/`. `D2-c`: leave it as it is. | `D2-a`, because two release reports already list it as an open owner decision and nothing uses it (Agent triage) | OPEN. N/A: no dependency |
| D3 | Keep `PROJECT_INDEX.json` and `PROJECT_INDEX.md` (version 4.3.5, generator gone)? | `D3-a`: remove both and the line `README.md:225`. `D3-b`: build a generator and refresh them. `D3-c`: leave them as they are. | `D3-a`, because a wrong index misleads more than no index (Agent triage) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No root file sends a reader to another project.
- G2: CI actions are pinned to commits and jobs state their token permissions.
- N1: Do not change the release or branch rules.
- N2: Do not touch the plugin lines of `pyproject.toml` and `Makefile` (the plugin sub-issue owns them).

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | `SECURITY.md` never names this project and lists 4.1.x as the supported version. | VERIFIED | `grep -c -i 'ironbelly\\|ironclaude' SECURITY.md; sed -n '178,181p;840,842p' SECURITY.md` |
| F2 | `package.json` names `bin/install.js`; there is no `bin/` folder. | VERIFIED | `sed -n '3,13p' package.json; ls bin` |
| F3 | `README.md:124` runs tests in `tests/pm_agent/`, which does not exist. | VERIFIED | `sed -n '124p' README.md; ls tests/pm_agent` |
| F4 | `Makefile:104-112` links a program from one person's home folder. | VERIFIED | `sed -n '104,112p' Makefile` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: 26 code review findings (4 medium) and 18 cleanup items in root files and CI; about 1 to 2 days plus two owner answers. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: The owner answers D1 to D3.
  - Step 2: Rewrite `SECURITY.md`; fix the package links at `pyproject.toml:59-62`.
  - Step 3: Apply D2 and D3; remove `return-contract.yaml`, the root wrapper `superclaude` and `POST-REFLECT-TASK.md` (or archive it) after a reference search each.
  - Step 4: Fix `.github/workflows/test.yml:37, 252` and `.pre-commit-config.yaml:70`.
  - Step 5: Correct `README.md:124`, `CLAUDE.md:109`, the four `KNOWLEDGE.md` sections about removed code, and remove the `translate` target.
  - Step 6: Fix the low findings.

## Test plan

- Run before and after the change: `uv run pytest tests/docs tests/ci_support tests/test_precommit_evidence_exclusions.py -q`.
- Run before and after the change: `make lint`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: files directly in the repository root (without `VERSION`), `.github/**`, `.pre-commit-config.yaml`, `pyproject.toml` (without lines 77, 82, 87), `Makefile` (without the plugin targets); keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/26-root-build-ci.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/26-root-build-ci.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #362 open (CI runner fallback); #868 open (a new repository after 6.0.0, which would change the package links); the repository is limited to collaborators (owner's rule of 2026-12-22), which affects D1.

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/docs tests/ci_support tests/test_precommit_evidence_exclusions.py -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `grep -c -i 'ironclaude' SECURITY.md` is at least 1 and the file names one way to report.
- [ ] `git grep -n -E 'uses: [^@]+@v[0-9]' -- .github/workflows` returns nothing, or each hit has a comment that says why.
- [ ] Tests, lint and sync pass: `uv run pytest tests/docs tests/ci_support tests/test_precommit_evidence_exclusions.py -q`, `make lint`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `grep -c -i 'ironbelly\|ironclaude' SECURITY.md; sed -n '178,181p;840,842p' SECURITY.md`: must still show fact F1.
3. `sed -n '3,13p' package.json; ls bin`: must still show fact F2.
4. `sed -n '124p' README.md; ls tests/pm_agent`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the release or branch rules. Do not touch the plugin lines of `pyproject.toml` and `Makefile` (the plugin sub-issue owns them).
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether the pinned action versions exist (needs the network); the dead links of `POST-REFLECT-TASK.md`; whether `make install` includes ruff.

## Findings

53 statements about 16 files or subjects (audit 1, the cleanup audit of 2026-12-23: 6; audit 2, the code review of 2026-12-25: 29; audit 3, the three-pass cleanup audit of 2026-12-25: 18). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/26-root-build-ci.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/26-root-build-ci.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `POST-REFLECT-TASK.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (UNVERIFIED): The file is at the repository root and line 6 says status Blocked. Its dead links and whether the follow-up task still needs it were not checked.
  - C-1127 · audit 3 · high · FLAG: MISPLACED + BROKEN REFS: a finished task file sits at the repository root with a stale "Blocked" status and dead links. Action: the owner decides between moving it to `.dev/tasks/archive/TASK-RF-reflect-reviewer-guard-20260622-200400/` and deleting it. ... [UNVERIFIED]
  - C-1100 · audit 2 · low · `POST-REFLECT-TASK.md:11` · A blocked task file from June sits at the repository root, assigned to a removed agent Evidence: `assigned_to: "rf-task-executor"` [NOT RE-READ]
  - C-0196 · audit 1 · look at · Root task record, status Blocked, dated June. Only reference is a sample string (tests/review/test_review_card_convert.py:338). [NOT RE-READ]
- `SECURITY.md` (strongest grade: high; audit 3 and the code review name the same fault (the policy of another project); audit 1 only asked for a look)
  - Re-read (VERIFIED): The file never names this project (0 hits for `ironbelly` or `ironclaude`); lines 178-181 list 4.1.x as supported and lines 840-842 say version 4.1.5, last updated December 2024. The contact lines were not re-read one by one.
  - C-1128 · audit 3 · high · FLAG: STALE + BROKEN REFS: the policy belongs to another project and routes reports outside this fork. False or dead items: lines 16, 20, 697, 719, 726 give the upstream maintainer's personal email as the contact; lines 711, 733, 871 point at the GitHub ... [VERIFIED]
  - C-1098 · audit 2 · medium · `SECURITY.md:711` · Security policy sends vulnerability reports and questions to the upstream project Evidence: `- **Security Advisories**: <[the public parent repository]/security/advisories>` [NOT RE-READ]
  - C-1103 · audit 2 · low · `SECURITY.md:400` · Security policy names PyPI and npm as official download sources, the README says PyPI is a different product Evidence: `- Download SuperClaude only from official sources (PyPI, npm, GitHub releases)` [NOT RE-READ]
  - C-1104 · audit 2 · low · `SECURITY.md:773` · Security policy links to documentation paths that do not exist Evidence: `- [Quick Start Practices Guide](docs/Reference/quick-start-practices.md) - ...` [NOT RE-READ]
  - C-1105 · audit 2 · low · `SECURITY.md:842` · Security policy describes version 4.1.5 and a command that does not exist Evidence: `**Version**: 4.1.5 (Updated for v4 architectural changes)` [NOT RE-READ]
- `package.json` (strongest grade: high; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Version `4.1.7`; lines 6, 7 and 12 name `bin/install.js`, `bin/update.js` and `bin/`; there is no `bin/` folder.
  - C-1129 · audit 3 · high · FLAG - BROKEN REFS - lines 6, 7 and 12 name `bin/install.js`, `bin/update.js` and `bin/`, none of which exist (glob `bin/**`: 0 files). Action: delete it, or the owner states a reason to keep an npm wrapper. It is not marked DELETE here only because two ... [VERIFIED]
  - C-1019 · audit 2 · low · `package.json:6` · package.json runs and ships a bin/ folder that does not exist Evidence: `"postinstall": "node ./bin/install.js",` [NOT RE-READ]
  - C-0199 · audit 1 · look at · old npm wrapper (4.1.7, upstream name); its postinstall runs `bin/install.js`, and `bin/` is missing. [NOT RE-READ]
- `return-contract.yaml` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete; the code review lists defects in a file that a cleanup audit would remove, move or merge: decide the file first, then fix only what stays)
  - Re-read (UNVERIFIED): The root file exists and is a step list of the removed `cli-portify` command. A name search cannot show that nothing reads it (165 files name a `return-contract.yaml` of some output folder), so 'no reader' rests on the audits' narrower searches only.
  - C-1125 · audit 3 · delete candidate · DELETE: STALE: a transient run output at the repo root whose key set has no producer or consumer left in `src/`. Dynamic loading ruled out: (1) no import (YAML); (2) no folder glob over root `*.yaml` found in the patterns searched; (3) no entry point or ... [UNVERIFIED]
  - C-1133 · audit 3 · delete candidate · `return-contract.yaml`: DELETE. Output of `superclaude cli-portify`, removed in 6.0.0 (`docs/releases/v6.0.0.md:118`); 0 references in `src/`, `tests/`, `scripts/`, `plugins/`. [UNVERIFIED]
  - C-1021 · audit 2 · low · `return-contract.yaml:1` · A generated pipeline result file is tracked at the repository root Evidence: `completed_steps:` [NOT RE-READ]
  - C-0201 · audit 1 · look at · looks like a stray run output committed at root; name is generic, so references can't prove this copy unused [NOT RE-READ]
- `superclaude` (strongest grade: delete candidate; audits 1 and 3 disagree: audit 1 says look at, audit 3 says delete)
  - Re-read (VERIFIED): A two-line wrapper (`uv run superclaude "$@"`). Search for `./superclaude` as a command: 0 hits.
  - C-1126 · audit 3 · delete candidate · DELETE: STALE: redundant wrapper with zero references and a working successor. Evidence: pattern and scope above, count 0. Dynamic loading ruled out: not under `src/superclaude/` (no install or sync-dev copy), not in `plugins/`, not a Python module or entry ... [VERIFIED]
  - C-0205 · audit 1 · look at · two-line shortcut running `uv run superclaude`; no references (grep `\./superclaude` followed by space, quote or end: 0), but people may run it by hand. [NOT RE-READ]
- `.github/workflows/test.yml` (strongest grade: medium; only audit 2 names this file)
  - C-1003 · audit 2 · medium · `.github/workflows/test.yml:37` · Workflow actions are pinned to movable tags and most jobs set no token permissions Evidence: `uses: astral-sh/setup-uv@v10.3.2` [NOT RE-READ]
  - C-1004 · audit 2 · medium · `.github/workflows/test.yml:252` · CI comment says the dependency check audits a uv.lock environment, but uv.lock is gitignored and not tracked Evidence: `# Audit a separate uv.lock-resolved project env, not the activated [dev]` [NOT RE-READ]
  - C-1033 · audit 2 · medium · Several checks report success without proving anything [NOT RE-READ]
  - C-1035 · audit 2 · medium · Unpinned inputs make CI results depend on the day they run [NOT RE-READ]
  - C-1008 · audit 2 · low · `.github/workflows/test.yml:245` · The plugin-loaded CI step passes on any output that contains the word superclaude, including an import error Evidence: `pytest --trace-config 2>&1 | grep -q "superclaude" && echo "✅ Plugin loaded ...` [NOT RE-READ]
  - C-1009 · audit 2 · low · `.github/workflows/test.yml:249` · The fixtures CI step passes when only one of the five named fixtures exists Evidence: `pytest --fixtures | grep -E ...` [NOT RE-READ]
  - C-1010 · audit 2 · low · `.github/workflows/test.yml:421` · Job outputs are pasted into a shell command inside single quotes in the summary job Evidence: `python scripts/ci_selection.py check --phase summary --records "$RUNNER_TEMP/records" ...` [NOT RE-READ]
- `.pre-commit-config.yaml` (strongest grade: medium; only audit 2 names this file)
  - C-1005 · audit 2 · medium · `.pre-commit-config.yaml:70` · The hardcoded-secrets pre-commit hook skips the first staged file, sees only YAML files, and can scan the whole tree Evidence: `bash -c '` [NOT RE-READ]
- `KNOWLEDGE.md` (strongest grade: broken reference; only audit 3 names this file)
  - C-1139 · audit 3 · broken reference · `KNOWLEDGE.md:205` · `KNOWLEDGE.md:205` -> `src/superclaude/cli/roadmap/integration_contracts.py` (missing) [NOT RE-READ]
  - C-1140 · audit 3 · broken reference · `KNOWLEDGE.md:219` · `KNOWLEDGE.md:219` -> `src/superclaude/cli/roadmap/obligation_scanner.py` (missing) [NOT RE-READ]
  - C-1141 · audit 3 · broken reference · `KNOWLEDGE.md:265` · `KNOWLEDGE.md:265` -> `src/superclaude/cli/roadmap/spec_parser.py` (missing) [NOT RE-READ]
  - C-1142 · audit 3 · broken reference · `KNOWLEDGE.md:265` · `KNOWLEDGE.md:265` -> `src/superclaude/cli/roadmap/structural_checkers.py` (missing) [NOT RE-READ]
  - C-1532 · audit 3 · broken reference · `KNOWLEDGE.md:325` · `KNOWLEDGE.md:325` -> `docs/guides/sprint-cli-tools-release-guide.md` (missing; Glob `docs/**/*` shows `docs/guides/` holds only 4 files). The line is the file list of a 2026-06-18 history entry, and the same entry names `src/superclaude/cli/sprint/`, which I ... [NOT RE-READ]
  - C-1136 · audit 3 · note · `KNOWLEDGE.md`: FLAG. Archive or label the four sections about code removed in 6.0.0 (lines 156 onward). [NOT RE-READ]
- `README.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 124 runs `uv run pytest tests/pm_agent/ -v`; `tests/pm_agent/` does not exist.
  - C-1138 · audit 3 · broken reference · `README.md:124` · `README.md:124` -> `tests/pm_agent/` (missing; the tests are `tests/unit/test_confidence.py`, `test_self_check.py`, `test_reflexion.py`) [NOT RE-READ]
  - C-1102 · audit 2 · low · `README.md:124` · README test command points at a folder that does not exist Evidence: `uv run pytest tests/pm_agent/ -v` [NOT RE-READ]
- `.gitignore` (strongest grade: low; only audit 2 names this file)
  - C-1011 · audit 2 · low · `.gitignore:13` · Broad unanchored ignore rules hide new source folders named lib, build, logs and similar Evidence: `lib/` [NOT RE-READ]
- `CLAUDE.md` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line 109 says `make install` includes ruff. Whether it does was not checked.
  - C-1099 · audit 2 · low · `CLAUDE.md:109` · CLAUDE.md says make install includes ruff, but it does not install ruff Evidence: `make install # editable install with dev dependencies (ruff included)` [NOT RE-READ]
  - C-1137 · audit 3 · note · `CLAUDE.md:109` · Small corrections on kept files: `CLAUDE.md:109` ("ruff included" is false); `README.md:124` (missing test folder). [NOT RE-READ]
- `Makefile` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Lines 104-112: the `translate` target links a program from one person's home folder. Lines 607-608 call the two plugin targets broken.
  - C-1012 · audit 2 · low · `Makefile:35` · make test-plugin and make verify exit 0 when the plugin is not loaded or the doctor fails Evidence: `@uv run python -m pytest --trace-config 2>&1 | grep -A2 "registered third-party ...` [NOT RE-READ]
  - C-1013 · audit 2 · low · `Makefile:110` · The translate target depends on one person's home folder and is missing from .PHONY Evidence: `ln -sf ~/github/neural/src-tauri/target/release/neural-cli ~/.local/bin/neural-cli; \` [NOT RE-READ]
  - C-1014 · audit 2 · low · `Makefile:403` · verify-sync tells the user to run sync-dev for drift that sync-dev cannot fix Evidence: `echo "❌ Drift detected! Run 'make sync-dev' to fix, or copy .claude/ changes to ...` [NOT RE-READ]
  - C-1015 · audit 2 · low · `Makefile:411` · verify-deps prints EXIT=0 always; the status it claims to show is never the script's Evidence: `@echo "EXIT=$$?"` [NOT RE-READ]
  - C-1016 · audit 2 · low · `Makefile:489` · Check 8 prints 'frontmatter complete' for a skill it has just reported as incomplete Evidence: `echo " ✅ [Check 8]: $$(dirname $$skill_md | xargs basename) frontmatter complete"; \` [NOT RE-READ]
  - C-1017 · audit 2 · low · `Makefile:522` · Architecture lint writes to a fixed file name in /tmp Evidence: `--scan-paths src/superclaude/cli/ > /tmp/arch_lint_check11.out 2>&1; then \` [NOT RE-READ]
  - C-1030 · audit 2 · nit · `Makefile:561` · reflect-eval builds its output folder name with two separate clock reads Evidence: `@mkdir -p .dev/eval-workspaces/sc-reflect/iterations/$(shell date +%Y%m%d-%H%M%S)` [NOT RE-READ]
  - C-1134 · audit 3 · note · `Makefile`: FLAG. Remove the `translate` target (lines 104-121, help line 611): personal path, outputs do not exist, no caller. [NOT RE-READ]
- `PROJECT_INDEX.json` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1130 · audit 3 · low · FLAG: STALE: the snapshot is wrong and nothing can regenerate it. False claims: line 5 says version `4.3.5` (`pyproject.toml:7` is `6.5.0`); lines 62-71 list exactly 8 core files (15 exist in `src/superclaude/core/`); line 109 says 26 skills while ... [NOT RE-READ]
  - C-0197 · audit 1 · look at · stale index (says 4.3.5, project is 6.5.0); `src/superclaude/agents/repo-index.md:17` still says to maintain it. [NOT RE-READ]
- `PROJECT_INDEX.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1101 · audit 2 · low · `PROJECT_INDEX.md:36` · Project index is a 4.3.5 snapshot that contradicts itself and the code Evidence: `- Groups: 'eval', 'swarm', 'recommend', 'init-lite', 'reflect'` [NOT RE-READ]
  - C-1131 · audit 3 · low · FLAG: STALE: this doc describes things that no longer exist. False claims: line 4 version `4.3.5` (now `6.5.0`); line 13 and lines 42-51 "Exactly 8 files on disk" in `core/` (15 exist); line 16 "36 skill packages" against line 73 "Skills (26)" (the file ... [NOT RE-READ]
  - C-0198 · audit 1 · look at · Repository index; README.md:225 calls it an old, unmaintained snapshot. Refresh, keep or remove? [NOT RE-READ]
- `pyproject.toml` (strongest grade: low; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Lines 77, 82 and 87 put `plugins/` into every built package (`superclaude/_plugins`), and lines 59-62 give the project links of the public parent repository.
  - C-1020 · audit 2 · low · `pyproject.toml:40` · jinja2 is a declared runtime dependency that no tracked Python file imports Evidence: `"jinja2>=3.0",` [NOT RE-READ]
  - C-1123 · audit 2 · low · Four tracked files give four different version numbers [NOT RE-READ]
  - C-1135 · audit 3 · note · `pyproject.toml`: FLAG. (a) Lines 77, 82, 87 ship `plugins/` in every package and nothing reads it at run time; decide with Group 03. (b) Lines 59-62 point package links at the upstream project. [NOT RE-READ]
- `.github/workflows/ci-trial.yml` (strongest grade: nit; only audit 2 names this file)
  - C-1029 · audit 2 · nit · `.github/workflows/ci-trial.yml:6` · ci-trial.yml comment names a job that no longer holds the steps, and the workflow README omits the file Evidence: `# The install and mirror steps below repeat those of the 'test' job in test.yml ...` [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
