# Validation Report — Pass 1 (sample group 7)

**Date**: 2026-12-25
**Findings validated**: 45 / 45 sampled
**Sample rate**: 10% spot-check (the sample file holds 45 findings from batches 61 to 69)

Method limits, stated once: I had search and read tools only, no shell. For each file I read the top lines (the whole file where short) and re-ran the cited search. I did not byte-compare files, and I did not open the nine batch reports themselves, only the finding lines in the sample file.

## Validation Results

### Finding 1: `src/superclaude/cli/eval/pty/CHECKLIST.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — PROVENANCE.md:49 names it; note that PROVENANCE.md:85 and the install file list at tests/unit/test_cli_install.py:73 also name it, so "only referrer" is slightly too narrow.
- **Check 2 (Content)**: PASS — it is the quarterly drift-review procedure, with target dates 2026-08-20 and 2026-11-18 at lines 28-29.
- **Check 3 (Classification)**: PASS — both dates are past and the PROVENANCE.md review log holds only the 2026-05-20 row (line 75), so the stale-schedule flag is real.
- **Check 4 (Evidence)**: PASS — specific dates and a line reference are given.
- **Overall**: CONFIRMED

### Finding 2: `src/superclaude/cli/review/decide/eval/data/limits-text.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — report.py:39 sets `LIMITS_FILE = "limits-text.md"`.
- **Check 2 (Content)**: PASS — the file is the study-limits text ("It can show: ...").
- **Check 3 (Classification)**: PASS — live code loads it and tests/review/decide/eval/test_report.py:250 pins it.
- **Check 4 (Evidence)**: PASS — one active `path:line` given.
- **Overall**: CONFIRMED

### Finding 3: `src/superclaude/commands/agent.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — HOW-WE-WORK.md:299 and test_how_we_work_routing_table.py:41 both name `sc:agent`.
- **Check 2 (Content)**: PASS — line 12 does claim automatic launch at session start, and HOW-WE-WORK.md:299 says startup announcements do not prove that.
- **Check 3 (Classification)**: PASS — a documented, test-listed command.
- **Check 4 (Evidence)**: PASS — two references plus a specific contradiction note.
- **Overall**: CONFIRMED

### Finding 4: `src/superclaude/cli/review/decide/eval/data/limits-text-n15.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — report.py:63 builds `limits-text-n{n}.md` and test_report.py:340 reads the n15 file.
- **Check 2 (Content)**: PASS — limits text of the same shape as the n = 30 file.
- **Check 3 (Classification)**: PASS — loaded by a computed name, which a plain filename search would miss.
- **Check 4 (Evidence)**: PASS — the dynamic loader is named explicitly.
- **Overall**: CONFIRMED

### Finding 5: `src/superclaude/agents/pm-agent.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — commands/pm.md:7 reads `personas: [pm-agent]`.
- **Check 2 (Content)**: PASS — frontmatter name is `pm-agent`, a project-management agent.
- **Check 3 (Classification)**: PASS — referenced by a live command and installed by folder convention.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 6: `src/superclaude/core/BUSINESS_PANEL_EXAMPLES.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — install_core.py:18 confirmed; note the claim "only its own title" misses one hit, skills/sc-release-testing-protocol/templates/catalogue.md:9, which is a path inventory and not a loader.
- **Check 2 (Content)**: PASS — usage examples for `/sc:business-panel`.
- **Check 3 (Classification)**: PASS — installed by name but no command, skill or import points an agent at it.
- **Check 4 (Evidence)**: PASS — pattern, scope and result are stated.
- **Overall**: CONFIRMED

### Finding 7: `src/superclaude/core/BUSINESS_SYMBOLS.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — install_core.py:19 confirmed; same missed inventory hit at catalogue.md:9 as finding 6.
- **Check 2 (Content)**: PASS — an emoji symbol table for business-panel output.
- **Check 3 (Classification)**: PASS — installed but not pointed at by any primitive.
- **Check 4 (Evidence)**: PASS — pattern, scope and result are stated.
- **Overall**: CONFIRMED

### Finding 8: `src/superclaude/commands/brainstorm.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — HOW-WE-WORK.md:53 names `/sc:brainstorm`, and the `spec:` target .dev/eval-workspaces/sc-brainstorm/SPEC.md exists.
- **Check 2 (Content)**: PASS — frontmatter describes an orchestrated multi-agent brainstorm.
- **Check 3 (Classification)**: PASS — a documented live command.
- **Check 4 (Evidence)**: PASS — reference and spec-target check both given.
- **Overall**: CONFIRMED

### Finding 9: `src/superclaude/commands/troubleshoot.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — tests/troubleshoot/test_hardening_verdict.py:116 reads the file.
- **Check 2 (Content)**: PASS — frontmatter says "Tiered debugging".
- **Check 3 (Classification)**: PASS — a test opens it directly.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 10: `src/superclaude/core/PRINCIPLES.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — install_core.py:28 and core/CLAUDE.md:68 both name it.
- **Check 2 (Content)**: PASS — "Software Engineering Principles".
- **Check 3 (Classification)**: PASS — installed by name and listed as a key doc.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 11: `src/superclaude/modes/MODE_Token_Efficiency.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — the only hits are the file lists at tests/unit/test_cli_install.py:140 and :402 (the second line is not cited, a note).
- **Check 2 (Content)**: PASS — a compressed-output mode text.
- **Check 3 (Classification)**: PASS — docs/developer-guide/technical-architecture.md:242 says mode files are not installed or read, and no installer file under src/superclaude/cli mentions "modes".
- **Check 4 (Evidence)**: PASS — the doc line and the test line are cited.
- **Overall**: CONFIRMED

### Finding 12: `src/superclaude/hooks/README.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — plugins/superclaude/hooks/ holds only `__init__.py` and `hooks.json`, no README.
- **Check 2 (Content)**: PASS — lines 11-19 say hooks are copies from `plugins/` and "In v5.0" plugins will be used directly.
- **Check 3 (Classification)**: PASS — that contradicts the project rule that `src/superclaude/` is the source.
- **Check 4 (Evidence)**: PASS — the contradiction is specific.
- **Overall**: CONFIRMED

### Finding 13: `src/superclaude/rules/prompts/agent_library.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — rules/core/ib_agent_core.md:343 points to it.
- **Check 2 (Content)**: PASS — title "Agent Library - Available Worker and QA Agents".
- **Check 3 (Classification)**: PASS — referenced by a core rules file.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 14: `src/superclaude/skills/sc-adversarial-protocol/refs/debate-protocol.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — its own SKILL.md:81 tells the reader to read `refs/debate-protocol.md`.
- **Check 2 (Content)**: PASS — the 5-step debate protocol reference.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 15: `src/superclaude/skills/confidence-check/SKILL.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — both lines exist, though install_skill.py:19 is only a docstring example and RULES.md:59 is the stronger hit (a note).
- **Check 2 (Content)**: PASS — the pre-implementation confidence check skill.
- **Check 3 (Classification)**: PASS — a skill loaded by name and invoked by the core rules.
- **Check 4 (Evidence)**: PASS — references given.
- **Overall**: CONFIRMED

### Finding 16: `src/superclaude/skills/sc-bare-review/SKILL.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — no hit in commands, agents or core; MODEL-TIERS.md:54 confirmed; one unlisted inventory hit at sc-release-testing-protocol/templates/catalogue.md:7 (a note).
- **Check 2 (Content)**: PASS — lines 20-21 say `/sc:troubleshoot`, `/sc:reflect` and others invoke it.
- **Check 3 (Classification)**: PASS — a delegate-only skill whose named callers do not call it.
- **Check 4 (Evidence)**: PASS — pattern and scope stated.
- **Overall**: CONFIRMED

### Finding 17: `src/superclaude/skills/sc-bare-review/refs/templates/bare-review-output.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — cli/swarm/lenses/bare_review.py:35 reads the lens folder's own file, and SKILL.md has 0 matches for `refs/|templates/`.
- **Check 2 (Content)**: FAIL — it is not a "second copy": its title and opening text differ from `src/superclaude/cli/swarm/lenses/templates/bare-review-output.md`, and it calls itself the canonical template for the `bare_review_v1.py` recipe.
- **Check 3 (Classification)**: PASS — no code reads it (only the install file list at tests/unit/test_cli_install.py:187 names it), so REVIEW is right.
- **Check 4 (Evidence)**: PASS — references are reproducible.
- **Overall**: DISCREPANCY
- **Discrepancy type**: LAZY (wrong description; whoever acts on it must compare the two files before treating one as a duplicate)

### Finding 18: `src/superclaude/skills/sc-auggie-review-protocol/SKILL.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — commands/auggie-review.md:73 reads `Skill sc:auggie-review-protocol`.
- **Check 2 (Content)**: PASS — frontmatter name `sc:auggie-review-protocol`.
- **Check 3 (Classification)**: PASS — the command invokes it.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 19: `src/superclaude/skills/sc-coordinator-protocol/refs/start-worker.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:26 and tests/skills/test_coordinator_protocol.py:403 both name it.
- **Check 2 (Content)**: PASS — line 3 declares it a placeholder owned by a later child of issue 716.
- **Check 3 (Classification)**: PASS — a declared, test-pinned placeholder.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 20: `src/superclaude/skills/sc-coordinator-protocol/SKILL.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — true references at commands/coordinator.md:63 and test_coordinator_command.py:79 (cited as :60 and :74, within a few lines).
- **Check 2 (Content)**: PASS — the protocol skeleton for `/sc:coordinator`.
- **Check 3 (Classification)**: PASS — command and test both use it.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 21: `src/superclaude/skills/sc-implement-protocol/SKILL.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — commands/implement.md:19 names `Skill sc:implement-protocol`.
- **Check 2 (Content)**: PASS — "Middleweight spec executor".
- **Check 3 (Classification)**: PASS — the command invokes it.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 22: `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:34 names `refs/estimate.md`.
- **Check 2 (Content)**: PASS — "Estimate definitions and constants".
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 23: `src/superclaude/skills/sc-issue-protocol/templates/draft-notes.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:67 names it.
- **Check 2 (Content)**: PASS — a draft notes template.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 24: `src/superclaude/skills/sc-issue-protocol/templates/issue-feature-complex.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:64 names it.
- **Check 2 (Content)**: PASS — the complex feature issue body template.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 25: `src/superclaude/skills/sc-decide-protocol/refs/stages.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:22 and cli/review/decide/pipeline/run.py:43 both name it.
- **Check 2 (Content)**: PASS — one table row per Decide stage.
- **Check 3 (Classification)**: PASS — named by skill and code.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 26: `src/superclaude/skills/sc-iteration-plan-protocol/refs/handoffs.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:42 names it.
- **Check 2 (Content)**: PASS — "Wave 8: Handoff files".
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 27: `src/superclaude/skills/sc-iteration-plan-protocol/templates/build/result.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — scripts/lib/closeout.py:162 reads `result.md`.
- **Check 2 (Content)**: PASS — a block with exactly nine keys.
- **Check 3 (Classification)**: PASS — read by live script code.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 28: `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:58 and tests/issue_pipeline/test_stage_steps.py:329 both name it.
- **Check 2 (Content)**: PASS — the next-steps file template.
- **Check 3 (Classification)**: PASS — named by skill and test.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 29: `src/superclaude/skills/sc-iteration-plan-protocol/templates/record.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — scripts/lib/intake.py:374 reads it.
- **Check 2 (Content)**: PASS — a run record stub starting "Status: incomplete".
- **Check 3 (Classification)**: PASS — read by live script code.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 30: `src/superclaude/skills/sc-iteration-clickup-protocol/templates/item-parent.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — scripts/iterclick.py:117 reads `item-parent.md` for the "feature" key.
- **Check 2 (Content)**: PASS — a feature item template.
- **Check 3 (Classification)**: PASS — read by live script code.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 31: `src/superclaude/skills/sc-recommend/refs/delegation-vs-native-heuristics.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:190 names it.
- **Check 2 (Content)**: PASS — a rubric for when delegation beats native tools.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 32: `src/superclaude/skills/sc-release-split-protocol/refs/phase-templates.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:195 names it.
- **Check 2 (Content)**: PASS — output templates for the debate and execution parts.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 33: `src/superclaude/skills/sc-post-release-protocol/refs/fan-out-pattern.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:75 names it.
- **Check 2 (Content)**: PASS — the scanners, consolidator, writers pattern.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 34: `src/superclaude/skills/sc-swarm-wizard-protocol/refs/interview.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:48 names it.
- **Check 2 (Content)**: PASS — interview questions and goal-to-lens mapping.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 35: `src/superclaude/skills/sc-post-release-protocol/templates/post-release-report.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:72 names it.
- **Check 2 (Content)**: PASS — a report template whose first line is the run status stub.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

### Finding 36: `src/superclaude/templates/modularization-template-review/analyst-coverage-matrix_template.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — INDEX.md:12 and claim-evidence-matrix_template.md:17 confirmed; the install file list at tests/unit/test_cli_install.py:308 also names it (a note).
- **Check 2 (Content)**: PASS — `status: "draft"`, a coverage-matrix report template.
- **Check 3 (Classification)**: PASS — no command, skill or agent loads it.
- **Check 4 (Evidence)**: PASS — specific referrers given.
- **Overall**: CONFIRMED

### Finding 37: `src/superclaude/templates/modularization-template-review/claim-evidence-matrix_template.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `run4-harness` has 0 hits in src agents, commands and skills.
- **Check 2 (Content)**: PASS — `status: "draft"`, created 2026-08-09, with consumers listed at lines 48-50.
- **Check 3 (Classification)**: PASS — its named consumers are not in the live tree.
- **Check 4 (Evidence)**: PASS — the missing consumers are named.
- **Overall**: CONFIRMED

### Finding 38: `src/superclaude/templates/documents/agent_template_qa.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — tests/skills/test_review_severity_rule.py:184 and test_review_prompt_overrides.py:261 both name it.
- **Check 2 (Content)**: PASS — a review-agent skeleton with placeholder frontmatter.
- **Check 3 (Classification)**: PASS — tests pin its wording.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 39: `src/superclaude/skills/sc-troubleshoot-protocol/refs/escalation-rubric.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:20 and :693 and tests/troubleshoot/_procedures.py:19 all name it.
- **Check 2 (Content)**: PASS — confidence calibration and escalation rules.
- **Check 3 (Classification)**: PASS — named by skill and test helper.
- **Check 4 (Evidence)**: PASS — three references.
- **Overall**: CONFIRMED

### Finding 40: `src/superclaude/skills/sc-troubleshoot-protocol/refs/triage-checklist.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — SKILL.md:128 and :694 name it.
- **Check 2 (Content)**: PASS — the Tier 1 (Wave 1) triage checklist.
- **Check 3 (Classification)**: PASS — named by its own skill.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 41: `src/superclaude/templates/workflow/03_project_plan_template.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — `rf:project` appears in exactly four template files under src/superclaude, and tests/commands/test_workflow_command.py:73 asserts the workflow skill does not name it.
- **Check 2 (Content)**: PASS — line 4 ties it to the `/rf:project` lifecycle.
- **Check 3 (Classification)**: PASS — a template for a pipeline with no command in the tree.
- **Check 4 (Evidence)**: PASS — pattern, scope and count given.
- **Overall**: CONFIRMED

### Finding 42: `src/superclaude/templates/modularization-template-review/qa-task-validation-b2_report_template.md`
- **Original classification**: REVIEW
- **Check 1 (Grep)**: PASS — test_cli_install.py:328 and review_severity_cap_edits.yaml:217 confirmed; INDEX.md:32 and a sibling template also name it (a note), and no `src/superclaude/skills/task-builder/` exists.
- **Check 2 (Content)**: PASS — `status: "draft"`, a template for the `/task-builder` validation gate.
- **Check 3 (Classification)**: PASS — the skill it serves is absent.
- **Check 4 (Evidence)**: PASS — specific referrers given.
- **Overall**: CONFIRMED

### Finding 43: `src/superclaude/skills/ccsession-tag/ccsession-orca`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — install_ccsession.py:16 and doctor.py:62 both name it.
- **Check 2 (Content)**: PASS — a bash wrapper that starts Claude through ccsession for Orca.
- **Check 3 (Classification)**: PASS — the installer and the health check use it.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 44: `src/superclaude/templates/workflow/01_mdtm_template_generic_task.md`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — rules/core/ib_agent_core.md:464 and tests/skills/test_review_severity_rule.py:185 both name it.
- **Check 2 (Content)**: PASS — a generic task-file template.
- **Check 3 (Classification)**: PASS — widely referenced by rules, tests and fixtures.
- **Check 4 (Evidence)**: PASS — two references.
- **Overall**: CONFIRMED

### Finding 45: `src/superclaude/hooks/auggie-projects.txt.example`
- **Original classification**: KEEP
- **Check 1 (Grep)**: PASS — install_hooks.py:111 maps it to `auggie-projects.txt`.
- **Check 2 (Content)**: PASS — a two-line seed list of project paths.
- **Check 3 (Classification)**: PASS — the installer copies it.
- **Check 4 (Evidence)**: PASS — one active reference.
- **Overall**: CONFIRMED

## Summary
- **Total validated**: 45
- **Confirmed accurate**: 44 (97.8%)
- **Discrepancies found**: 1 (2.2%)
- **Discrepancy breakdown**: LAZY (wrong description) 1; FALSE NEGATIVE 0; FALSE POSITIVE 0; MISCLASSIFICATION 0; INCOMPLETE 0
- **Critical failures**: 0 (the sample holds no DELETE finding and no wiring finding, so Check 5 did not apply)
- **Repo rule violations**: none seen in the sampled findings

## Validation Status: PASS

## Recommendations
- Fix the description of finding 17: the skill's `refs/templates/bare-review-output.md` is a different template from the lens copy, not a duplicate.
- Five REVIEW findings (1, 6, 7, 16, 36) say "only" while missing a non-loader hit, either the release-testing inventory `skills/sc-release-testing-protocol/templates/catalogue.md` or the install file lists in `tests/unit/test_cli_install.py`. None changes a classification, but removing any of these files would break the install list test, so the later passes should name those pins.
- Two line numbers are off by a few lines (finding 20). The references are true.
