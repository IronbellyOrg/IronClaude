**Priority:** Medium

## In plain words

Background: Most files under `src/superclaude/templates/` have no reader other than the install file list. The folder `modularization-template-review/` calls itself 'set aside for review' yet is installed, and its templates name skills that are gone. Two examples are near copies of installed templates. Three audits of the code base found this; they changed no source file.

What each answer does:
- `D1-a`: remove it from the installed set and from the package, after moving `synthetic-dnsp-finding.contract` beside the rf-qa agents that use it.
- `D1-b`: keep it in the repository but stop installing it.
- `D1-c`: leave it as it is.
- `D2-a`: keep the ones a skill of the same name uses, remove the rest after a reference search.
- `D2-b`: keep all as reference material.
- `D2-c`: leave them as they are.

Risks: if nothing is done, this stays true: a folder of 28 review-only templates whose consumers do not exist is installed for every user, and the same template is kept in two or three places; nothing is broken. If the work is done carelessly, a file that is removed or moved while something still names it breaks tests or an install, so every removal starts with a reference search.

Follow-up of issue 1703 (cleanup audit). It is one of the work areas of the consolidated report of the three audits: [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md).

## [HUMAN]

**TL;DR.** Most files under `src/superclaude/templates/` have no reader other than the install file list. The folder `modularization-template-review/` calls itself 'set aside for review' yet is installed, and its templates name skills that are gone. Two examples are near copies of installed templates. **The owner is asked to answer the 2 decisions in the table below**. Nothing is built or changed yet: the findings come from three audits that changed no source file.

**Priority.** Medium: a folder of 28 review-only templates whose consumers do not exist is installed for every user, and the same template is kept in two or three places; nothing is broken.

**Decisions: 2 open.** Answer in chat, one per message, by its reply code (for example `D1-a`). Every pick is the agent's suggestion; nothing is decided until the owner answers, and silence changes nothing. Only Owner answer, ruling and direction count as decided; Agent-accepted default, Agent triage, Inference and Unverified never do.

| ID | Question | Options (reply code: what it does) | Agent's pick (authority) | Status |
|---|---|---|---|---|
| D1 | What should happen to `src/superclaude/templates/modularization-template-review/` (28 files)? | `D1-a`: remove it from the installed set and from the package, after moving `synthetic-dnsp-finding.contract` beside the rf-qa agents that use it. `D1-b`: keep it in the repository but stop installing it. `D1-c`: leave it as it is. | `D1-b`, because it stops shipping dead templates without losing the review material (Agent triage) | OPEN. N/A: no dependency |
| D2 | What should happen to the document templates that no command or skill reads (`src/superclaude/templates/documents/`)? | `D2-a`: keep the ones a skill of the same name uses, remove the rest after a reference search. `D2-b`: keep all as reference material. `D2-c`: leave them as they are. | `D2-b`, because removing files users may have copied gains little (Inference) | OPEN. N/A: no dependency |

*Written 2026-12-25 by an AI agent (Claude Fable 5.2) from the consolidated report of the three audits.*

## [/HUMAN]

## [AGENT]

**Tags.** VERIFIED (read the line or ran the read-only command beside it, 2026-12-25, between 02:00 and 05:00 UTC, on a tree whose source files equal `origin/integration` at commit 46dd933c7), INFERRED (reasoned from verified facts), UNVERIFIED (not checked; never build on it). On a conflict, the decision table wins about a decision and the fact list wins about a fact's value.

**Goals and non-goals.**

- G1: No installed template names a skill, agent or folder that does not exist.
- G2: Each template exists once.
- N1: Do not change the checkout-only path in the spec-panel commands here: open issue 1037 owns it; only make sure the target it should name (`templates/documents/release-spec-template.md`) holds everything the example copy has.

**Facts** (re-run the command; add "volatile" to the tag when it can change within hours). The full list of findings is at the end of this issue, under "Findings".

| ID | Fact | Tag | Re-check (read-only) |
|---|---|---|---|
| F1 | The example and the installed release-spec template are 99% the same. | VERIFIED | `diff src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md \| grep -c '^[<>]'` |
| F2 | The simple task template exists twice in `src/` with the same sha256. | VERIFIED | `sha256sum src/superclaude/templates/workflow/00_mdtm_template_simple_task.md src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` |
| F3 | `src/superclaude/cli/install_templates.py` installs the review folder. | VERIFIED | `grep -n 'modularization' src/superclaude/cli/install_templates.py Makefile` |

## What was tried

- **Tried and wrong.** N/A: nothing tried. The three audits only read the code.
- **Rejected.** One issue for all findings of the three audits: rejected, because 1,530 statements do not fit one plan or one pull request (see the consolidated report, section "Work areas").
- **Proposed.** Work through the findings of this one area in one plan and one pull request. Size: medium: about 45 template files to decide in three groups, 23 code review findings (1 medium); about 1 to 2 days. Drawback: most statements below grade high were not re-read for the consolidated report, so each must be read in the real file before it is fixed, and some will turn out not to be defects. Rollback: revert the pull request; nothing is changed yet. Effort: N/A: not known: no estimate was run.
- **Steps (the fix approach; a proposal until the owner answers).**
  - Step 1: Answer D1 and D2.
  - Step 2: Carry the extra `spec_type` values of `examples/release-spec-template.md` into the installed copy, then remove the example with its entry at `tests/unit/test_cli_install.py:113` after issue 1037 has repointed the commands.
  - Step 3: Keep one copy of the simple task template, or pin equality with a test.
  - Step 4: Apply D1 with the install rows at `tests/unit/test_cli_install.py:306-333` and the fixture rows in `review_severity_cap_edits.yaml:145-225`.
  - Step 5: Fix the code review findings in the templates that stay; run `make sync-dev`.

## Test plan

- Run before and after the change: `uv run pytest tests/unit/test_cli_install.py tests/skills -q`.
- Run before and after the change: `make sync-dev && make verify-sync`.
- Each fixed finding of grade high or medium gets one test that fails without the fix. Low and nit findings that only change wording need no new test.
- Before a file is removed, moved or merged: run `git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`, update every hit in the same change, then run the commands above again.
- After edits under `src/superclaude/{skills,agents,commands,hooks,templates}`: `make sync-dev && make verify-sync`.

## Relevant files and links

- Repo: IronbellyOrg/IronClaude. Base branch: integration. Allowed files: `src/superclaude/templates/**`, `src/superclaude/examples/**`, `src/superclaude/cli/install_templates.py`, `Makefile` (the template copy line only), `tests/unit/test_cli_install.py` (the template lists only), the test fixtures that list template files; keep the diff under 1,500 changed lines (deleted files not counted), or split it and say so in the pull request.
- [areas/23-templates-examples.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/23-templates-examples.md): every statement of this area in full, with evidence. Read only; do not edit the report.
- [CONSOLIDATED.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/CONSOLIDATED.md): the consolidated report, with what was re-read and where the audits disagree.
- Related issues and pull requests: #1703 (the cleanup audit this follows up). #1037 open (the commands that read the example by a checkout-only path); #1572 and #1152 open (skill creation pipeline, may reuse templates).

## Done when

- [ ] Every statement in the Findings list has one outcome in the pull request description: fixed (with the commit), not a defect (with the line that shows it), or moved to a named follow-up issue. Check: one line per C-number in `gh pr view <number> --repo IronbellyOrg/IronClaude --json body`.
- [ ] Each fixed finding of grade high or medium has a test that fails without the fix and passes with it: `uv run pytest tests/unit/test_cli_install.py tests/skills -q`.
- [ ] For each file that is removed, moved or merged, the pull request shows the reference search made before the change (`git grep -n -F '<file name>' -- . ':!.dev' ':!.claude-audit'`), every hit is updated, and the tests pass afterwards. Removing, moving or merging a file is never a result by itself.
- [ ] `grep -rn 'task-builder\|persona-agent' src/superclaude/templates` lists nothing that is still installed.
- [ ] Tests, lint and sync pass: `uv run pytest tests/unit/test_cli_install.py tests/skills -q`, `make sync-dev && make verify-sync`, `make lint`, `make sync-dev && make verify-sync`. Only the allowed files changed: `git diff --cached --name-only`.
- [ ] The pull request goes through `/sc:pr-submit --monitor 3` (the owner's order of 2026-12-25 for these sub-issues was "claiming each of them with full pipeline and the submit flag"), and its URL starts with `https://github.com/IronbellyOrg/IronClaude/pull/`.

## Pick-up note

You are coming in blind. Nothing is built: three audits listed these findings and changed no source file. Your first output is a recommendation to the owner (`ironbelly`) on the open decisions, in plain English, with evidence from the facts and findings here. Change no file until the owner answers in chat. Do not redo the audits; re-verify only what you rely on.

**Re-check first** (read-only; if an output differs from the fact list, say so and stop).

1. `git fetch origin integration && git log -1 --format=%h origin/integration`: the audits read commit 46dd933c7. If the branch has moved on, find each line by its text, not its number.
2. `diff src/superclaude/examples/release-spec-template.md src/superclaude/templates/documents/release-spec-template.md | grep -c '^[<>]'`: must still show fact F1.
3. `sha256sum src/superclaude/templates/workflow/00_mdtm_template_simple_task.md src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`: must still show fact F2.
4. `grep -n 'modularization' src/superclaude/cli/install_templates.py Makefile`: must still show fact F3.

**Forbidden, and stop and ask the owner when:**

- You would write to GitHub (comment, label, edit, close), push or merge without the owner's typed go in chat for that exact action.
- You need an answer to a decision above, a diff would leave the allowed files, or a re-check contradicts the fact list.
- Do not fix findings of another work area, even in a file you already have open: Do not change the checkout-only path in the spec-panel commands here: open issue 1037 owns it; only make sure the target it should name (`templates/documents/release-spec-template.md`) holds everything the example copy has.
- No secrets, tokens or personal data in the body, a diff or a comment.

**Not verified (do not state as facts).** Whether anyone uses the document templates by hand; the code review findings in template text.

## Findings

128 statements about 55 files or subjects (audit 1, the cleanup audit of 2026-12-23: 47; audit 2, the code review of 2026-12-25: 26; audit 3, the three-pass cleanup audit of 2026-12-25: 55). The lines below are shortened. The full text of each statement, with the quoted evidence, the cause and the proposed fix, is in [areas/23-templates-examples.md](https://github.com/IronbellyOrg/IronClaude/blob/ef0a4989a29916b92cab017e88ee94c598e3b0e1/.dev/audits/fable-consolidated/areas/23-templates-examples.md); find a statement there by its C-number.

Tags: VERIFIED = re-read in the real file for the consolidated report on 2026-12-25. UNVERIFIED = a high finding or a delete, move or merge recommendation that could not be confirmed. NOT RE-READ = taken from the audit as written; read the line before you rely on it.

- `src/superclaude/examples/release-spec-template.md` (strongest grade: high; the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Line similarity with `src/superclaude/templates/documents/release-spec-template.md` measured at 99% (269 against 265 lines). `src/superclaude/commands/spec-panel.md:220` and `spec-panel-stoprule.md:229` read it by a `src/superclaude/` path.
  - C-1261 · audit 3 · high · FLAG: BROKEN REFS: two shipped commands read this file by a source-tree path that exists only in this repository. Action: pick one canonical copy (merge this copy's extra spec types into `templates/documents/release-spec-template.md`), point ... [VERIFIED]
  - C-0999 · audit 2 · medium · Two templates are kept as two diverging copies, and the command that uses one reads it from a path that is not installed [NOT RE-READ]
  - C-0922 · audit 2 · low · `src/superclaude/examples/release-spec-template.md:27` · Release spec template's list of spec types disagrees with itself, with its copy, and with the command that fills it Evidence: `spec_type: ...` [NOT RE-READ]
  - C-0979 · audit 2 · nit · `src/superclaude/examples/release-spec-template.md:142` · One placeholder in the release spec template is written with a space, unlike all the others Evidence: `{{SC_PLACEHOLDER: data_model_code}}` [NOT RE-READ]
  - C-1324 · audit 3 · note · **CONSOLIDATE** `src/superclaude/examples/release-spec-template.md` into `src/superclaude/templates/documents/release-spec-template.md`. 99% overlap; the only content to carry over is the 8-value `spec_type` line. Already tracked in Pass 2; the open question ... [NOT RE-READ]
- `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (VERIFIED): Lines 8 and 91 tell the reader to open `Docs_product/DOCUMENTATION_CONTENT_SPEC.md`; no tracked file has that name.
  - C-1263 · audit 3 · high · FLAG - BROKEN REFS - it describes another product's doc tree, and the listed false claims below show it cannot be followed here. Action: retire it with its baseline entry, or rewrite it against this repo. Evidence that settles it: whether anyone uses ... [VERIFIED]
  - C-0964 · audit 2 · low · `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:35` · Supplemental document checklist describes a header format and section names its template does not have Evidence: `` [NOT RE-READ]
  - C-0965 · audit 2 · low · `src/superclaude/templates/documents/supplemental-doc-creation-checklist.md:103` · Supplemental document checklist depends on files from one specific product that other projects do not have Evidence: `**Reference existing docs**: Look at similar supplemental docs (like ...` [NOT RE-READ]
  - C-0268 · audit 1 · look at · Depends on DOCUMENTATION_CONTENT_SPEC.md, absent from this repo; only the install test pins it. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 23 and 25 name a `persona-agent` skill; `src/superclaude/skills/persona-agent` does not exist.
  - C-1264 · audit 3 · high · FLAG - BROKEN REFS - both consumers and both related schema files are missing. Action: confirm whether the "persona-agent" work lives in another repository; if so this template belongs there, not in an installed framework folder. (full profile: ... [VERIFIED]
  - C-0278 · audit 1 · look at · claim-to-evidence table layout; installed (`tests/unit/test_cli_install.py:312`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-acceptance-methodology-audit_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 23 and 26 name a `persona-agent` skill; `src/superclaude/skills/persona-agent` does not exist.
  - C-1265 · audit 3 · high · FLAG - BROKEN REFS - consumer "acceptance-methodology auditor agent" (line 50) is not an agent in `src/superclaude/agents/`, and line 26 points at a `persona-agent` skill that is absent (E4). Same question as the claim-evidence template: does this belong to ... [VERIFIED]
  - C-0281 · audit 1 · look at · acceptance-method audit layout; installed (`tests/unit/test_cli_install.py:315`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-research-gap_report_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 23 name the `task-builder` skill; `src/superclaude/skills/task-builder` does not exist. `src/superclaude/cli/install_templates.py` still installs the folder.
  - C-1266 · audit 3 · high · FLAG: STALE + BROKEN REFS: its only consumer, the task-builder skill, was removed in 6.1.0, yet the file still ships to every user. Action: one owner decision for the whole folder (27 files): remove it together with the install-pin rows ... [VERIFIED]
  - C-0291 · audit 1 · look at · research gap review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:201`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-source-fidelity_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Line 24 cites a file under `skills/task/`; no such skill folder exists in the source.
  - C-1267 · audit 3 · high · FLAG: STALE + BROKEN REFS: it cites a `/task` skill file that does not exist; same folder-level decision as the first profile. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0292 · audit 1 · look at · faithfulness-to-source review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:209`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 22 name the `task-builder` skill, which is not in the source.
  - C-1268 · audit 3 · high · FLAG: STALE + BROKEN REFS: consumer skill removed in 6.1.0; same folder-level decision. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0293 · audit 1 · look at · task-versus-research check layout; installed (`tests/unit/test_cli_install.py:327`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 23 name the `task-builder` skill, which is not in the source.
  - C-1269 · audit 3 · high · FLAG: STALE + BROKEN REFS: consumer skill removed; same folder-level decision. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0294 · audit 1 · look at · task validation layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:217`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-ta[removed: looked like a secret].md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 23 name the `task-builder` skill, which is not in the source.
  - C-1270 · audit 3 · high · FLAG: STALE + BROKEN REFS: consumer skill removed; same folder-level decision. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0295 · audit 1 · look at · task structure check layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:225`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/research-notes_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 22 name the `task-builder` skill, which is not in the source.
  - C-1271 · audit 3 · high · FLAG: STALE + BROKEN REFS: consumer skill removed; same folder-level decision. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0296 · audit 1 · look at · research notes layout; installed (`tests/unit/test_cli_install.py:330`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/synthetic-dnsp-finding.contract` (strongest grade: high; only audit 3 names this file)
  - Re-read (UNVERIFIED): Lines 3 and 52 name the `task-builder` skill, which is not in the source. The 'byte-exact copy' claim could not be checked, as the audit itself says.
  - C-1272 · audit 3 · high · FLAG: BROKEN REFS: the "byte-exact copy of" claim cannot be checked because the source file no longer exists. Action: if the folder is removed, first decide whether this contract moves next to its live users (the rf-qa agents), because unlike its 26 siblings ... [UNVERIFIED]
- `src/superclaude/templates/modularization-template-review/web-research_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look))
  - Re-read (VERIFIED): Lines 5 and 22 name the `task-builder` skill, which is not in the source.
  - C-1273 · audit 3 · high · FLAG: STALE + BROKEN REFS: consumer skill removed; same folder-level decision. (full profile: `.claude-audit/pass2/batch-16.md`) [VERIFIED]
  - C-0298 · audit 1 · look at · web research notes layout; installed (`tests/unit/test_cli_install.py:333`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/workflow/03_component_authoring_template.md` (strongest grade: high; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - Re-read (UNVERIFIED): Lines 22 and 91 name `IronFlow`. Whether that component system is planned was not checked.
  - C-1274 · audit 3 · high · FLAG: STALE + BROKEN REFS: it describes a component system that is not in this repository. Action: decide it together with the `modularization-template-review` folder, since those files are its only referrers. Evidence that settles it: whether the "IronFlow" ... [UNVERIFIED]
  - C-0976 · audit 2 · low · `src/superclaude/templates/workflow/03_component_authoring_template.md:181` · Component authoring template depends on a registry, an index and plan files that are not in this repository Evidence: `registry: "ironflow/registry/registry.json"` [NOT RE-READ]
  - C-0300 · audit 1 · look at · component layout; cited only by the report layouts above as their format description. [NOT RE-READ]
- `src/superclaude/templates/documents/agent_template_qa.md` (strongest grade: medium; only audit 2 names this file)
  - C-0899 · audit 2 · medium · `src/superclaude/templates/documents/agent_template_qa.md:157` · QA agent template gives two conflicting rules for what fails a review Evidence: `- **PASS**: No CRITICAL or IMPORTANT issues; any MINOR issues are listed as notes.` [NOT RE-READ]
  - C-0962 · audit 2 · low · `src/superclaude/templates/documents/agent_template_qa.md:207` · QA agent template says 'copy verbatim from rf-qa.md lines N' but the lines moved and the text differs Evidence: `<!-- CLASSIFICATION: BOILERPLATE: Verbatim from rf-qa.md lines 316-355. Copy ...` [NOT RE-READ]
- `src/superclaude/templates/documents/release-spec-template.md` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1275 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - two drifted copies, and the command reads the one that is not installed. Action: make one copy canonical (the 8-value content) and point `spec-panel.md:220` at the installed path ... [NOT RE-READ]
  - C-0266 · audit 1 · look at · only the install test (tests/unit/test_cli_install.py:303) names this path; spec-panel commands read the `examples/` copy instead. [NOT RE-READ]
- `src/superclaude/templates/documents/tdd_template.md` (strongest grade: medium; audits 1 and 3 agree (both ask for a look))
  - C-1276 · audit 3 · medium · FLAG - STRUCTURAL ISSUE - two drifted copies with no stated owner. Action: pick one. The examples copy carries the fields `/sc:spec-panel` reads; this copy is the one that gets installed and whose links work. Merge the pipeline fields into this file and drop ... [NOT RE-READ]
  - C-0270 · audit 1 · look at · technical design layout; installed (`tests/unit/test_cli_install.py:305`), otherwise named only by `src/superclaude/examples/tdd_template.md:1354`. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/INDEX.md` (strongest grade: broken reference; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-1332 · audit 3 · broken reference · `.claude/templates/reports/<name>` · `src/superclaude/templates/modularization-template-review/INDEX.md:11-15, 17-18, 20-37` -> `.claude/templates/reports/<name>`: no `templates/reports/` folder exists under `src/superclaude/templates/`. [NOT RE-READ]
  - C-1333 · audit 3 · broken reference · `src/superclaude/templates/modularization-template-review/INDEX.md:5` · `src/superclaude/templates/modularization-template-review/INDEX.md:5` -> `.claude/skills/skill-eval/templates/ab-report_template.md`: no `skill-eval` skill exists under `src/superclaude/skills/`. [NOT RE-READ]
  - C-1334 · audit 3 · broken reference · `evals/engine/suites/` · `src/superclaude/templates/modularization-template-review/INDEX.md:7, 43` -> `evals/engine/suites/`: the folder does not exist. [NOT RE-READ]
  - C-0966 · audit 2 · low · `src/superclaude/templates/modularization-template-review/INDEX.md:11` · The 27 report templates are listed with users and storage paths that do not exist, and nothing in the product reads them Evidence: `| 'analyst-completeness_report_template.md' | Analyst Completeness | task-builder | ...` [NOT RE-READ]
  - C-1301 · audit 3 · low · FLAG - STALE - it describes storage paths, consumers and neighbours that do not exist. Action: decide the fate of the whole folder (see the template profiles below). If it stays, rewrite the Storage column to the real path and correct the consumer column. ... [NOT RE-READ]
  - C-0272 · audit 1 · look at · index of the report layouts; installed (`tests/unit/test_cli_install.py:306`), decide with the set. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md` (strongest grade: broken reference; audits 1 and 3 agree (both ask for a look))
  - C-1335 · audit 3 · broken reference · `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md:25` · `src/superclaude/templates/modularization-template-review/qa-research-depth_report_template.md:25` and `qa-research-evidence_report_template.md:25` -> `.claude/templates/reports/qa-lens_report_template.md`: missing; the file is in ... [NOT RE-READ]
  - C-1316 · audit 3 · low · FLAG - STALE - written for "the /task-builder A.8 research quality gate" (line 5); that skill does not exist (E4). Same folder decision, with fixture row 185. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0289 · audit 1 · look at · research depth review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:185`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md` (strongest grade: broken reference; the code review and the cleanup audit name different faults here; no conflict)
  - C-1336 · audit 3 · broken reference · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:23-24` · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:23-24` and `02_mdtm_template_complex_task.md:23-24` -> "task-builder": no such skill or command (Glob `src/superclaude/skills/task-builder/*`: none). This one is new, in two files not ... [NOT RE-READ]
  - C-0968 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:320` · Examples marked CORRECT in template 01 break the template's own forbidden-pattern rules Evidence: `- [ ] Verify all 4 directories were created successfully` [NOT RE-READ]
  - C-0969 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:463` · Task templates tell agents to set a status value that is not in their own list of allowed status values Evidence: `- If Blocked: Update status to "⚪ Blocked" and blocker_reason` [NOT RE-READ]
  - C-0970 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:554` · The instruction block of templates 01 and 02 is closed early by comment end markers inside it Evidence: `- **Opening marker:** '<!-- DYNAMIC:START:[section-name] -->'` [NOT RE-READ]
  - C-0971 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:622` · Template 01 names a rule file that does not exist under that spelling Evidence: `- Every task MUST reference the anti-hallucination requirements from ...` [NOT RE-READ]
  - C-0972 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:873` · Template 01 forbids workers from ever adding checklist items and also allows it Evidence: `ALL items that need processing during task setup. The worker agent MUST NEVER ...` [NOT RE-READ]
  - C-0973 · audit 2 · low · `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md:1044` · Generated task files point to a Phase 1 Step 1.4 that the template does not contain Evidence: `<!-- ORCHESTRATOR: Add all previous stage outputs that this task depends on. These ...` [NOT RE-READ]
  - C-1000 · audit 2 · low · The large task templates (01, 02, the gfdoc variant and the old 99 copy) are built around skills and a QA flow that were removed [NOT RE-READ]
  - C-1001 · audit 2 · low · Three different sets of status markers are in use across the templates [NOT RE-READ]
  - C-1326 · audit 3 · note · `templates/workflow/01_mdtm_template_generic_task.md` · **FLAG** the task-template family `templates/workflow/01_mdtm_template_generic_task.md`, `02_mdtm_template_complex_task.md`, `01_mdtm_template_generic_task__gfdoc.md`. These are three live variants of one template, and the rules disagree on which to use. ... [NOT RE-READ]
- `src/superclaude/examples/deep_research_workflows.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0920 · audit 2 · low · `src/superclaude/examples/deep_research_workflows.md:12` · Research examples use strategy names the command does not accept Evidence: `/sc:research "Latest TensorFlow 3.0 features" --strategy planning-only --depth ...` [NOT RE-READ]
  - C-0921 · audit 2 · low · `src/superclaude/examples/deep_research_workflows.md:83` · Research examples use eight options that the research command does not define Evidence: `/sc:research "Build AI startup competitive analysis" --strategy unified --hops 5` [NOT RE-READ]
  - C-1279 · audit 3 · low · FLAG: STALE: most examples use options that the command does not have. Checked against `src/superclaude/commands/research.md:25`, which gives `--depth quick\|standard\|deep\|exhaustive` and `--strategy planning\|intent\|unified`: `--strategy planning-only` ... [NOT RE-READ]
  - C-0242 · audit 1 · look at · Example not installed; only the package file-list test names it (tests/unit/test_cli_install.py:113). [NOT RE-READ]
- `src/superclaude/examples/tdd_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0923 · audit 2 · low · `src/superclaude/examples/tdd_template.md:70` · The header fields spec-panel reads from a design document exist only in the copy that is not installed Evidence: `- 'feature_id', 'spec_type', 'target_release': Consumed by sc:spec-panel ...` [NOT RE-READ]
  - C-0924 · audit 2 · low · `src/superclaude/examples/tdd_template.md:1344` · Example design document template links to two sibling files that are not in its folder Evidence: `> - [prd_template.md](prd_template.md): Product requirements template (defines ...` [NOT RE-READ]
  - C-1280 · audit 3 · low · FLAG: STALE: an unreferenced second copy of an installed template, with content that has drifted. Action: diff the two files, carry any wanted lines into `templates/documents/tdd_template.md`, then delete this copy and its list entry. I did not mark DELETE ... [NOT RE-READ]
  - C-0243 · audit 1 · look at · Possibly superseded by `templates/documents/tdd_template.md`; contents not compared. Package test names it (test_cli_install.py:113). [NOT RE-READ]
- `src/superclaude/templates/documents/GFxAI_Master_Documentation_Template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1297 · audit 3 · low · FLAG - MISPLACED - product-specific content inside a general framework's installed templates. Action: owner decides whether it ships; if not, move it to that product's repository and edit line 299. No one in this repo reads it, so nothing else changes. (full ... [NOT RE-READ]
  - C-0261 · audit 1 · look at · GFxAI product template; only functional reference found is the install list, tests/unit/test_cli_install.py:299. [NOT RE-READ]
- `src/superclaude/templates/documents/agent_template_analysis.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1298 · audit 3 · low · FLAG - STALE - its own line 4 says "COVERS: none (no agent in src/superclaude/agents/ follows this template today)", and nothing reads it. Action: owner decides between deleting it with its list entry and keeping it as an authoring aid; evidence that would ... [NOT RE-READ]
  - C-0262 · audit 1 · look at · Header says no agent follows it; install test (test_cli_install.py:300) and agent-dispositions.md:58 mention it. [NOT RE-READ]
- `src/superclaude/templates/documents/agent_template_worker.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1299 · audit 3 · low · FLAG - STALE - its own line 4 says "COVERS: none (no agent in src/superclaude/agents/ follows this template today)". Action: the owner decides whether to retire it with its baseline entry at `test_cli_install.py:301`. Evidence that settles it: whether any new ... [NOT RE-READ]
  - C-0263 · audit 1 · look at · Header says no agent follows it; install test (test_cli_install.py:301) and agent-dispositions.md:59 mention it. [NOT RE-READ]
- `src/superclaude/templates/documents/roadmap_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0963 · audit 2 · low · `src/superclaude/templates/documents/roadmap_template.md:300` · Roadmap template still gives instructions for a skill it says was removed Evidence: `- Phase details in S4 must be specific enough for /task-builder consumption` [NOT RE-READ]
  - C-1300 · audit 3 · low · FLAG - STALE - it describes a removed flow and its frontmatter is corrupted. Lines 6-8 read `"ud83dudfe1 Draft"`, `"ud83duddfa Roadmap"`, `"ud83dudd3c High"`: emoji escapes that lost their backslashes. Lines 162, 194-195, 274, 298, 300 instruct the removed ... [NOT RE-READ]
  - C-0267 · audit 1 · look at · docs/releases/v6.1.0.md:152 says it still describes the retired task-file flow; install test pins it. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/analyst-completeness_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1302 · audit 3 · low · FLAG - STALE - its only consumer (line 47 `task-builder`, and line 58 "the /task-builder A.8 research quality gate") does not exist (E4). Action: one decision for the folder: wire these templates into a current skill, or retire the folder and its 28 baseline ... [NOT RE-READ]
  - C-0273 · audit 1 · look at · completeness report layout; installed (`tests/unit/test_cli_install.py:307`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1303 · audit 3 · low · FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision as above. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0274 · audit 1 · look at · coverage table layout; installed (`tests/unit/test_cli_install.py:308`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/analyst-cross-validation_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1304 · audit 3 · low · FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0275 · audit 1 · look at · cross-check report layout; installed (`tests/unit/test_cli_install.py:309`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/analyst-gap-analysis_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1305 · audit 3 · low · FLAG - STALE - consumer `task-builder` (line 48) does not exist (E4), and its line 22 citation is wrong. Same folder decision. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0276 · audit 1 · look at · gap report layout; installed (`tests/unit/test_cli_install.py:310`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/analyst-synthesis-review_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1306 · audit 3 · low · FLAG - STALE - consumer `task-builder` (line 47) does not exist (E4). Same folder decision. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0277 · audit 1 · look at · summary-review layout; installed (`tests/unit/test_cli_install.py:311`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/codebase-research_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1307 · audit 3 · low · FLAG - STALE - it is the template for "/task-builder A.7 researcher output" (line 5), and its spec path at lines 22 and 24, `.claude/skills/task-builder/SKILL.md:545-554`, points at a skill that does not exist (E4). Same folder decision. (full profile: ... [NOT RE-READ]
  - C-0279 · audit 1 · look at · code research notes layout; installed (`tests/unit/test_cli_install.py:313`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/pipeline-complete_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1308 · audit 3 · low · FLAG - STALE - strongest retirement candidate of the batch. Line 5 says the team-lead agent was "removed in the issue 572 cleanup", line 47 lists the consumer as "team-lead agent (removed)", and line 22's spec path is "removed team-lead agent prompt". Not ... [NOT RE-READ]
  - C-0280 · audit 1 · look at · end-of-run report layout; installed (`tests/unit/test_cli_install.py:314`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-consolidated-findings_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1309 · audit 3 · low · FLAG - STALE - it is written for "/task Step 6" and "/task-builder A.10/A.10.5" (line 4), and lines 22-23 point at `.claude/skills/task/SKILL.md` and `.claude/skills/task-builder/SKILL.md`, which do not exist (E4). Tests keep its wording in step with the live ... [NOT RE-READ]
  - C-0282 · audit 1 · look at · combined findings layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:145`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-cross-source-contradictions_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1310 · audit 3 · low · FLAG - STALE - built for "the /task Fidelity Gate" (line 5); line 22 cites `.claude/skills/task/SKILL.md:390`, a skill that does not exist (E4). Same folder decision, with fixture row 153. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0283 · audit 1 · look at · contradictions report layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:153`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-fix-summary_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1311 · audit 3 · low · FLAG - STALE - its instructions (lines 58-68) tell an `rf-qa` or `rf-qa-qualitative` fix agent to fill this shape, but neither agent file mentions any template (E4: grep `_template|templates/` in both: 0). So the agents it is written for never load it. Same ... [NOT RE-READ]
  - C-0284 · audit 1 · look at · fix summary layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:161`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-inventory_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1312 · audit 3 · low · FLAG - STALE - written for "the /task executor's phase-gate setup" (line 4); that skill does not exist (E4). Its spec path (line 20) is `SPEC-1-templated-reports-canonical-rule-20260701.md`, a bare file name with no folder. Same folder decision. (full ... [NOT RE-READ]
  - C-0285 · audit 1 · look at · inventory report layout; installed (`tests/unit/test_cli_install.py:319`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0967 · audit 2 · low · `src/superclaude/templates/modularization-template-review/qa-lens_report_template.md:25` · QA lens report template cites a skill file that does not exist and outdated line numbers in rf-qa.md Evidence: `description: "QA Report output format (409-448) and Confidence Gate Protocol ...` [NOT RE-READ]
  - C-1313 · audit 3 · low · FLAG - STALE - line 51-54 lists four "confirmed" consumers: `task`, `task-builder`, `rf-qa`, `rf-qa-qualitative`. The first two do not exist and the two agents never name a template (E4). Action: this is the one template worth wiring first if the set is kept: ... [NOT RE-READ]
  - C-0286 · audit 1 · look at · single-viewpoint review layout; installed (`tests/unit/test_cli_install.py:320`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-qualitative-operational_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1314 · audit 3 · low · FLAG - STALE - written for "the /task-builder A.10.5" step (line 5); that skill does not exist (E4). Same folder decision. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0287 · audit 1 · look at · operational review layout; installed (`tests/unit/test_cli_install.py:321`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-qualitative-sufficiency_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1315 · audit 3 · low · FLAG - STALE - line 24 cites `.claude/skills/task-builder/SKILL.md:1475-1492`, a skill that does not exist (E4). Same folder decision. (full profile: `.claude-audit/pass2/batch-15.md`) [NOT RE-READ]
  - C-0288 · audit 1 · look at · sufficiency review layout; installed (`tests/unit/test_cli_install.py:322`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/qa-research-evidence_report_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1317 · audit 3 · low · FLAG - STALE - written for "the /task-builder A.8 research quality gate" (line 5); that skill does not exist (E4). Its spec path (line 23) points into a `.dev/tasks/to-do/TASK-RF-templated-reports-20260701-171419/` task folder, which marks it as output of a ... [NOT RE-READ]
  - C-0290 · audit 1 · look at · evidence review layout; wording tested (`tests/skills/fixtures/review_severity_cap_edits.yaml:193`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/track-scope-map_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1318 · audit 3 · low · FLAG: STALE: it documents the output of an agent that no longer exists, by its own description (lines 5, 47, 58). Strongest removal candidate in the folder; needs only the pin row `test_cli_install.py:332` and `INDEX.md:35` edited. Kept at FLAG rather than ... [NOT RE-READ]
  - C-0297 · audit 1 · look at · work-stream scope layout; installed (`tests/unit/test_cli_install.py:332`), no reader found. [NOT RE-READ]
- `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md` (strongest grade: low; only audit 2 names this file)
  - C-0974 · audit 2 · low · `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:559` · Templates 01 and 02 define two different marker formats for the same dynamic-items feature Evidence: `- **Start marker:** '<!-- DYNAMIC CONTENT START: [purpose] -->'` [NOT RE-READ]
  - C-0975 · audit 2 · low · `src/superclaude/templates/workflow/02_mdtm_template_complex_task.md:1374` · Template 02 uses two different base folders for the same hand-off files Evidence: `- [ ] [AGGREGATION ITEM: L6 pattern. Collect all Phase 2 outputs into a summary file ...` [NOT RE-READ]
- `src/superclaude/templates/workflow/03_project_plan_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look); the code review and the cleanup audit name different faults here; no conflict)
  - C-0977 · audit 2 · low · `src/superclaude/templates/workflow/03_project_plan_template.md:4` · Four planning templates are written for a command and agents that were retired Evidence: `> Created and maintained by the team lead throughout the '/rf:project' lifecycle.` [NOT RE-READ]
  - C-1319 · audit 3 · low · FLAG: STALE: it serves a `/rf:project` pipeline that has no command or skill here. Action: remove templates 03 (project plan), 04, 05 and 06 together with pin rows `test_cli_install.py:337-339`, or name the command that is meant to use them. (full profile: ... [NOT RE-READ]
  - C-0301 · audit 1 · look at · project plan for a `/rf:project` command not found in this repository. [NOT RE-READ]
- `src/superclaude/templates/workflow/04_feature_brief_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1320 · audit 3 · low · FLAG: STALE: same missing `/rf:project` pipeline; decide with templates 03 (project plan), 05 and 06. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
  - C-0302 · audit 1 · look at · feature brief for the same missing `/rf:project` command; only the installer test lists it. [NOT RE-READ]
- `src/superclaude/templates/workflow/05_prd_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1321 · audit 3 · low · FLAG: STALE: same missing `/rf:project` pipeline, and a possible duplicate of `documents/prd_template.md`. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
  - C-0303 · audit 1 · look at · product requirements layout for the same missing `/rf:project` command. [NOT RE-READ]
- `src/superclaude/templates/workflow/06_architecture_proposal_template.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1322 · audit 3 · low · FLAG: STALE: same missing `/rf:project` pipeline; decide with templates 03 (project plan), 04 and 05. (full profile: `.claude-audit/pass2/batch-16.md`) [NOT RE-READ]
  - C-0304 · audit 1 · look at · architecture proposal for the same missing `/rf:project` command. [NOT RE-READ]
- `src/superclaude/templates/workflow/99_mdtm_template_generic_task_old.md` (strongest grade: low; audits 1 and 3 agree (both ask for a look))
  - C-1323 · audit 3 · low · FLAG: STALE: superseded and marked "old" by its own name, yet still installed for every user. Action: delete it and edit the two test lines. Not marked DELETE here because both tests are active references by exact path. (full profile: ... [NOT RE-READ]
  - C-0305 · audit 1 · look at · superseded-looking "old" task layout; a wording-scan test expects it (`tests/skills/test_issue_worker_agents.py:970`). [NOT RE-READ]
- `src/superclaude/templates/documents/prd_template.md` (strongest grade: look at; only audit 1 names this file)
  - C-0264 · audit 1 · look at · Found no command or skill using it; only other templates link it (tdd_template.md:1299) plus install test. [NOT RE-READ]
- `src/superclaude/templates/documents/readme_template.md` (strongest grade: look at; only audit 1 names this file)
  - C-0265 · audit 1 · look at · Found no command or skill using it; only the install test (test_cli_install.py:302) pins it. [NOT RE-READ]
- `src/superclaude/templates/documents/supplemental_doc_template.md` (strongest grade: look at; only audit 1 names this file)
  - C-0269 · audit 1 · look at · supporting-document layout; installed (`tests/unit/test_cli_install.py:305`), no shipped skill or agent names it. [NOT RE-READ]
- `src/superclaude/templates/documents/technical_reference_template.md` (strongest grade: look at; only audit 1 names this file)
  - C-0271 · audit 1 · look at · technical reference layout; installed (`tests/unit/test_cli_install.py:306`), otherwise named only by an example file. [NOT RE-READ]
- `src/superclaude/templates/workflow/01_mdtm_template_generic_task__gfdoc.md` (strongest grade: look at; only audit 1 names this file)
  - C-0299 · audit 1 · look at · variant task-file layout; named by `src/superclaude/rules/core/ib_agent_core.md:464`; no skill or agent found. [NOT RE-READ]
- `src/superclaude/examples/` (strongest grade: note; only audit 3 names this file)
  - C-1329 · audit 3 · note · **FLAG** `src/superclaude/examples/` (folder). Already tracked per file in Pass 2. Folder-level action: retire it after the two merges. Not counted again. [NOT RE-READ]
- `src/superclaude/templates/modularization-template-review/` (strongest grade: note; only audit 3 names this file)
  - C-1328 · audit 3 · note · **FLAG** `src/superclaude/templates/modularization-template-review/` (folder). Already tracked per file in Pass 2. New fact: `install_templates.py:61` and `Makefile:166` ship this review-only folder to every user, and the installer docstring ... [NOT RE-READ]
- `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` (strongest grade: note; only audit 3 names this file)
  - Re-read (VERIFIED): Byte-identical (same sha256) to `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and to the plugin copy.
  - C-1325 · audit 3 · note · **CONSOLIDATE** `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md` into `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md`. 100% identical. The `templates/workflow/` copy has no reader except identity tests. ... [NOT RE-READ]
  - C-1337 · audit 3 · note · `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` · **FLAG** `src/superclaude/skills/sc-workflow-protocol/refs/00_mdtm_template_simple_task.md` and `src/superclaude/templates/workflow/00_mdtm_template_simple_task.md`: identical text authored twice in `src/` (hash group `49a30ced5d71`). Single-source it or pin ... [NOT RE-READ]

## [/AGENT]

<!-- issue-template: standard -->
