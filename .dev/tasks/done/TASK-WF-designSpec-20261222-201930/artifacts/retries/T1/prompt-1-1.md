1d49f49cfdfe363390fcd310daa67f6a69267419
Review one task for spec compliance.

Task brief: ## Task 1: Create the shared check helper `tests/skills/skill_checks.py`

Serves: REQ-29, REQ-30, REQ-31, REQ-32, REQ-34 (design step 1).

Create `tests/skills/skill_checks.py` exactly as section 5 specifies: a plain module with no `test_` prefix; the imports table (`skill_activation_targets` and `_SKILL_ACTIVATION_RE` from `superclaude.cli.install_skills`, `_home_only_skill_lines` from `tests.skills.test_primitive_dual_surface_lookup`, `_GH_CMD` and `_repo_scoped` from `tests.skills.test_release_testing_baselines`, `yaml.safe_load`); the private readers `_text`, `_section`, `_files`, `_rows`, `_frontmatter`; and the ten checks `check_frontmatter`, `check_files_table`, `check_links`, `check_waves`, `check_refs`, `check_templates`, `check_codes`, `check_text_rules`, `check_pair`, `check_tests` with the signatures and the exact failure messages the section lists. `__all__` holds exactly the ten names in that order. The checks take arguments and never scan all existing skills. The checks follow the section's wording that they test obligations, not starter sizes, example names, punctuation or heading order, and that additional files and behaviour need coverage, not rejection. Before the first edit of the whole plan, record `git status --porcelain --untracked-files=all` (the working-tree baseline) in `./artifacts/t01-baseline-untracked.txt`; Task 21 compares the final state with it.

Acceptance criteria:
- `./artifacts/t01-baseline-untracked.txt` exists and was written before `tests/skills/skill_checks.py` was created.
- `tests/skills/skill_checks.py` exists, defines `__all__` with the ten check names in the order of section 5, and `uv run python -c "import tests.skills.skill_checks as m; assert len(m.__all__) == 10"` exits 0.
- The module source imports `skill_activation_targets`, `_SKILL_ACTIVATION_RE`, `_home_only_skill_lines`, `_GH_CMD` and `_repo_scoped` by name from the modules the section names, and copies none of their logic (a Grep for each name finds exactly one import line and no redefinition).
- Each failure message listed in section 5 (for example `SKILL.md: name is <found>, expected <name>`, `files table: <path> is listed but missing on disk`, `error table: <code> is used nowhere outside the table`, `<file>:<line>: a gh command that does not name its repository`) appears in the module with the placeholders filled from the case.
- `check_refs` fails only on an empty or whitespace-only reference; `check_waves` accepts a `none` Ref cell and a `carried` set of template paths; `check_text_rules` accepts `allow_placeholders_in` and `allow_source_paths`; `check_tests` takes `test_paths`.
- `scripts/ruff.sh check tests/skills/skill_checks.py` and `scripts/ruff.sh format --check tests/skills/skill_checks.py` both exit 0, and pytest does not collect the module (its name has no `test_` prefix).

AC ids: T1.AC1, T1.AC2, T1.AC3, T1.AC4, T1.AC5, T1.AC6
Global constraints: ## Constraints

- `./source.md` is the design spec and is the only source. A "section" or "Appendix" named in a task is a part of `./source.md`. Where the design gives exact text (strings, tables, template files, test names), the file holds that text, except for the base adaptations listed below. The background files `.dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md` (sections R3 and R4) and `.dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md` may be read for the refs of Phase 4; the spec wins where they differ. Neither file is edited or committed.
- Scope is the fifteen new files of section 1 and the nine existing files of section 9. No edit of the developer guide, of `src/superclaude/templates/documents/skill_template.md`, of `src/superclaude/core/CLAUDE.md`, of `UNATTENDED_EXPECT`, or of any worker permission. No plugin copy of the new skill. No `## Unattended mode` section. No flag `--resume`, `--depth`, `--unattended`, `--name`, `--output`, `--brainstorm` or `--implement`.
- Worker eligibility (REQ-41, owner ruling 14): workers may invoke the command. There is no new worker flag, mode, permission or creator-specific ban. Before each action the session applies the existing worker contract (`src/superclaude/core/WORKER-CONTRACT.md`) including the effect of a nested call; before an action the worker may not perform, the saved run files go to the authorized coordinator, which continues the same run without a new intake; if that is impossible the run stops at that step with `E-SKC-STEP-FAILED`. Invocation, nesting and a passing review grant no rights.
- Safe start and continuation (REQ-39, REQ-42, REQ-44, owner ruling 15): a new run needs a dedicated, clean checkout on a feature branch with no unrelated commits; the creator makes no worktree; exclusive use through completion or resume is a condition of invocation, not a detected lock; a resume uses the saved baseline and records, never a fresh clean-start test; uncertain ownership stops before anything is published; no text may claim that isolation detects concurrent edits.
- Starters are not ceilings (REQ-45, owner rulings 16 and 17): the six templates are substantive starting points. Only mandatory repository checks and owner instructions bind a generated skill. Every accepted addition that no starter covers carries one stable requirement reference, its originating need, rationale, component or output, expected behaviour and functional test through the handoffs, Workflow tasks and acceptance criteria, Workflow's Reflect comparison, Implement's evidence and the final functional verification. A reasoned "Added: none" is valid; no addition is invented; no new routine pause.
- Base adaptation 1, branch roles: branch names are not typed in installed text. `tests/identity/test_no_typed_names.py` fails on a branch name in backticks, after `origin/` or `refs/heads/`, or after `--base`, anywhere under `src/superclaude/{commands,skills,agents,core,hooks,templates}`. The development, staging and release branches are read from `.github/branch-roles.conf` (`git config -f .github/branch-roles.conf --get roles.<role>`; model: function `read_role` in `src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh`). Wherever `./source.md` types a branch name in text that lands under those roots (the spec lines that name the three protected names, `origin/<name>` and `--base <name>`), write a role phrase or a placeholder instead: "a branch named by a role of the roles file or by the shared protected-branch list" for the protected-branch refusal (F1: that list is the `protected` object of the `preflight` verb of the git protocol helper `vcs.py`, which reads `PROTECTED_BRANCHES` of `vcs_rules.py`; `scripts/creator.sh` runs it with `uv run --no-project`, installed copy `~/.claude/skills/sc-git-protocol/scripts/vcs.py` first, project copy `.claude/skills/sc-git-protocol/scripts/vcs.py` second, as Task 7 does for `remediate.py`, and names no `src/superclaude/` path; the roles file gains no key, because `tests/identity/test_roles_file.py` requires exactly development, staging and release; a list that cannot be read is a stop `E-SKC-NOT-IRONCLAUDE`; refusing the staging branch and refusing the `origin-head-target` branch of that result are deliberate), `origin/<development-branch>` for the base, and `--base <development-branch>` in the pr-submit call, where the value is read from `roles.development`. `scripts/creator.sh` reads the roles itself, so `pr-lookup` and `gate` take no base argument. A roles file that is missing or lacks one of the three roles is a stop `E-SKC-NOT-IRONCLAUDE`. The spec positions that type a protected-branch or base name in text that lands under the installed roots are `./source.md` lines 157, 197, 217, 218, 227, 281, 293, 485, 491, 536, 567, 580, 757 and 1098; each is rewritten as above (the spec's own test text at lines 828, 835, 858 and 861 describes fixtures in a temporary repository and may keep literal names there, but the fixture repository still reads the roles from its copy of the roles file). Where a test of group G5 or G13 pins a spec string that this adaptation changes (the protected-branch phrase, the base value in the pr-submit call, the roles-file clause of the first error row), the test pins the adapted text, never the spec's literal branch names. Test files under `tests/` may name branches of their own temporary repository, and the rehearsal repository carries a copy of the roles file and, beside it, a copy of the shared protected-branch list (F1), so a refusal of a listed branch still comes from that list.
- Base adaptation 2, current tooling: the design predates 165 commits. Linting and formatting go through `scripts/ruff.sh` (`scripts/ruff.sh check src/ tests/`, `scripts/ruff.sh format --check src/ tests/`), not `uv run ruff`. `make lint` runs `lint-architecture` then `scripts/ruff.sh check .`. `make ci-check` (the CI test selection of issue 1420) joins the gate list. Anchors the design gives as line numbers (the routing table, section 3.13 of the guide, the user guide, the catalogue, the G02 step file, `_POST_REFRESH_ADDITIONS`, the write-verb classification, the Makefile) have moved: locate each by its content. The grounded drift table is in `./artifacts/codegraph-grounding.md`.
- Shipped text carries no pointers into other files by line: the design cites many `file:line` positions (for example of the pr-submit skill, the worker contract and the test files) as evidence for the design only. Do not copy a line number, a change code or a requirement id into `SKILL.md`, a ref, the command, a template or the script; name the file and the rule in words (the text rules table of section 7, row "No change code, requirement id, run-folder path or line-number pointer into another skill in a shipped file", and the repository's own cross-file pointer test).
- Mirror order: run `make sync-dev` before any check that compares the `src/superclaude` folders with their mirror copies (`make verify-sync`, the parity tests), because those copies are generated and not committed.
- Local only: no test, rehearsal or task makes a live branch, a push to GitHub, a pull request or an account change. Rehearsals use a local bare `origin`, a fake `gh` that records attempted writes, a fake `uv` and stand-in proof files. The first real creation run is not part of this plan.
- Repository rules for new text: only the five classified write-verb lines of section 9 (R10) may match `WRITE_VERB_RE` (the git and gh write verbs, for example `git add`, `git commit`, `git push`, `gh pr`, as defined in `tests/skills/test_worker_contract.py`), so where an exact design sentence in `SKILL.md`, a ref other than the four git lines of `refs/submit.md`, the command or a template names such a command (for example the commit command in a Will Do item), reword it to name the action (stage, commit, push, look up the pull request) without the command text; every `gh` line names its repository; the one pause line `DECISION NEEDED:` is on exactly one line of `refs/capture.md`, and the command, `SKILL.md`, `refs/handoff.md`, `refs/submit.md` and the script hold none (the only other holders are the sentence of `templates/scaffold/ref.md` and the comment of `templates/run/intake.md`, carried byte for byte from Appendix A.3 and A.5); no double-brace placeholder outside `templates/`; no `src/superclaude/` path that tells an agent to read another primitive; every installed skill path under the home `.claude` folder has its project-folder twin named on the same line (the dual-surface rule that `_home_only_skill_lines` checks). The mirror copies that `make sync-dev` writes are not part of the change.
Start sha: 1d49f49cfdfe363390fcd310daa67f6a69267419
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t01-baseline-untracked.txt b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t01-baseline-untracked.txt
new file mode 100644
index 000000000..c658ffce1
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/t01-baseline-untracked.txt
@@ -0,0 +1,216 @@
+ M docs/memory/reflect/deviation-patterns-IronClaude.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/base-selection.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/blind/variant-A.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/blind/variant-B.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/blind/variant-C.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/candidate-inputs.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate-transcript.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/consensus-summary.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round1-A.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round1-B.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round1-C.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round2-A.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round2-B.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round2-C.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round3-A.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round3-B.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/round3-C.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/debate/tally.py
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/diff-analysis.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/invariant-probe.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/merge-log.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/merged-output.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/refactor-plan.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/return-contract.yaml
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring-record.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/build_record.py
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/pass1.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/pass2.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/quant-details.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/quant.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/quant.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/quant.py
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/reconciliation.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/render-stderr.txt
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/rendered-block.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/report-gate-stderr.txt
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/scoring/tiebreak.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/validated-scoring.json
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/variant-1-opus-architect.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/variant-2-opus-refactorer.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/adversarial/adversarial/variant-3-haiku-qa.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/design-input.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/design-run-notes.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/design-spec.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/codebase-context.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/research-deep.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-1-reflect.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-2-adversarial-specpanel.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-3-implement-workflow-design.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-4-brainstorm-issue.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-5-prsubmit-troubleshoot.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-6-closeout-release-git-recommend.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/enrichment/study-7-infrastructure-priorart.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/merged-requirements.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/return-contract.yaml
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/seed-brief.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/README.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/command.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/ref.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/run-design-input.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/run-intake.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/skill-body.md
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/starter-templates/test_skill.py.txt
+?? .dev/brainstorms/20261221-issue-1572-skill-creator/wave-log.md
+?? .dev/issues/1572/accuracy-check.md
+?? .dev/issues/1572/amend-log-20261221.md
+?? .dev/issues/1572/analysis/analyze-skills.md
+?? .dev/issues/1572/brainstorm-findings.md
+?? .dev/issues/1572/candidates.json
+?? .dev/issues/1572/claim-comment.md
+?? .dev/issues/1572/clickup.err
+?? .dev/issues/1572/clickup.json
+?? .dev/issues/1572/complexity-field.json
+?? .dev/issues/1572/criteria.md
+?? .dev/issues/1572/description.md
+?? .dev/issues/1572/draft-notes.md
+?? .dev/issues/1572/estimate/20261221T172439Z-f413aa/classified.json
+?? .dev/issues/1572/estimate/20261221T172439Z-f413aa/input.md
+?? .dev/issues/1572/estimate/20261221T172439Z-f413aa/result.json
+?? .dev/issues/1572/estimate/20261221T172439Z-f413aa/validated.json
+?? .dev/issues/1572/field-err.txt
+?? .dev/issues/1572/flags.md
+?? .dev/issues/1572/group-1.json
+?? .dev/issues/1572/group-1.md
+?? .dev/issues/1572/group-2.json
+?? .dev/issues/1572/group-2.md
+?? .dev/issues/1572/group-3.json
+?? .dev/issues/1572/group-3.md
+?? .dev/issues/1572/group-4.json
+?? .dev/issues/1572/group-4.md
+?? .dev/issues/1572/group-5.json
+?? .dev/issues/1572/group-5.md
+?? .dev/issues/1572/index-1.txt
+?? .dev/issues/1572/index-2.txt
+?? .dev/issues/1572/index-3.txt
+?? .dev/issues/1572/index-4.txt
+?? .dev/issues/1572/index-5.txt
+?? .dev/issues/1572/index-6.txt
+?? .dev/issues/1572/index-7.txt
+?? .dev/issues/1572/issue-body.md
+?? .dev/issues/1572/issue-summary.md
+?? .dev/issues/1572/issue.json
+?? .dev/issues/1572/next-steps.md
+?? .dev/issues/1572/owner-rulings-20261221.md
+?? .dev/issues/1572/qa-round-7-recheck.md
+?? .dev/issues/1572/qa-round-7.md
+?? .dev/issues/1572/recommend.md
+?? .dev/issues/1572/related-1.md
+?? .dev/issues/1572/related-2.md
+?? .dev/issues/1572/related-3.md
+?? .dev/issues/1572/related-4.md
+?? .dev/issues/1572/related-5.md
+?? .dev/issues/1572/related-issues.md
+?? .dev/issues/1572/result.md
+?? .dev/issues/1572/scout.md
+?? .dev/issues/1572/screen-1.md
+?? .dev/issues/1572/screen-2.md
+?? .dev/issues/1572/screen-3.md
+?? .dev/issues/1572/screen-4.md
+?? .dev/issues/1572/screen-5.md
+?? .dev/issues/1572/screen-6.md
+?? .dev/issues/1572/screen-7.md
+?? .dev/issues/1572/shortlist.json
+?? .dev/issues/1572/skill-creator-brief.md
+?? .dev/issues/1572/worker-prompt.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/REPORT.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/base-selection.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/candidate-inputs.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/debate-transcript.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/diff-analysis.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/invariant-probe.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/merge-log.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/refactor-plan.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/return-contract.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/round1-advocate-1.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/round1-advocate-2.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/round2-advocate-1.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/round2-advocate-2.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/scoring-pass-1.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/scoring-pass-2.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/scoring-record.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/validated-scoring.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/variant-1-original.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/adversarial/variant-2-original.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/merged-output.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/adversarial/merged-verdict.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/build_briefs.py
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/coverage-matrix.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/evidence-validation.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/input-snapshot.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/pass1.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/pass2-inferred.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/pass2_match.py
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/report-head.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/snap.py
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/artifacts/tier_decision.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/final-review-diff.txt
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/final-review.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/metrics.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/panel/resolution.json
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/panel/resolve.err
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-1-diff.txt
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-2-diff.txt
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-2.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-3-diff.txt
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-3.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/re-review-4.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/return-contract.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-briefs/reviewer-1.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-briefs/reviewer-2.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-cards/reviewer-1-calibration.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-cards/reviewer-1-card.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-cards/reviewer-2-calibration.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/reviewer-cards/reviewer-2-card.yaml
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/t1-calibration.md
+?? .dev/reflect/pre-TASK-WF-designSpec-20261222-183248-20261222184353/t1-card.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-183248/TASK-WF-designSpec-20261222-183248.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-183248/artifacts/archive-undo.txt
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-183248/artifacts/codegraph-grounding.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-183248/return-contract.yaml
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-183248/source.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/TASK-WF-designSpec-20261222-195704.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/archive-undo.txt
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/codegraph-grounding.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/old-plan.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/plan.diff
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/prior-findings.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/artifacts/revision-log.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/return-contract.yaml
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-195704/source.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/TASK-WF-designSpec-20261222-200838.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/artifacts/archive-undo.txt
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/artifacts/old-plan.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/artifacts/plan.diff
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/artifacts/prior-findings.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/artifacts/revision-log.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/return-contract.yaml
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-200838/source.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/TASK-WF-designSpec-20261222-201554.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/artifacts/archive-undo.txt
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/artifacts/old-plan.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/artifacts/plan.diff
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/artifacts/prior-findings.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/artifacts/revision-log.md
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/return-contract.yaml
+?? .dev/tasks/archive/TASK-WF-designSpec-20261222-201554/source.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/TASK-WF-designSpec-20261222-201930.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/codegraph.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/old-plan.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/plan.diff
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/prior-findings.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/retries/T1/q0-head
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/artifacts/revision-log.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/progress.md
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/return-contract.yaml
+?? .dev/tasks/to-do/TASK-WF-designSpec-20261222-201930/source.md
diff --git a/tests/skills/skill_checks.py b/tests/skills/skill_checks.py
new file mode 100644
index 000000000..e5a43168b
--- /dev/null
+++ b/tests/skills/skill_checks.py
@@ -0,0 +1,581 @@
+"""Shared structure checks for a protocol skill folder and its command file.
+
+A plain module: its name has no ``test_`` prefix, so pytest never collects it. A skill's
+own test file imports the checks as ``from tests.skills.skill_checks import ...``.
+
+Every check takes the paths it reads and raises ``AssertionError`` with one message per
+problem found (several problems are joined by newlines). No check scans all skills of
+the repository. The checks test obligations of the chosen design, not starter sizes,
+example names, punctuation or heading order: additional files and behaviour need
+coverage, not rejection. The repository's own predicates are imported, never copied.
+"""
+
+from __future__ import annotations
+
+import re
+from collections import Counter
+from collections.abc import Mapping
+from pathlib import Path
+
+import yaml
+
+from superclaude.cli.install_skills import (
+    _SKILL_ACTIVATION_RE,
+    skill_activation_targets,
+)
+from tests.skills.test_primitive_dual_surface_lookup import _home_only_skill_lines
+from tests.skills.test_release_testing_baselines import _GH_CMD, _repo_scoped
+
+__all__ = [
+    "check_frontmatter",
+    "check_files_table",
+    "check_links",
+    "check_waves",
+    "check_refs",
+    "check_templates",
+    "check_codes",
+    "check_text_rules",
+    "check_pair",
+    "check_tests",
+]
+
+_FILES_HEADING = "## Files of this skill"
+_TEXT_SUFFIXES = {".md", ".py", ".sh", ".txt", ".json", ".yaml", ".yml"}
+_PATH_MENTION = re.compile(
+    r"(?<![\w./-])((?:refs|templates|scripts)/[A-Za-z0-9_./-]*[A-Za-z0-9_-]"
+    r"\.(?:md|py|sh|txt|json|ya?ml))"
+)
+_HEADING_LINK = re.compile(r"\]\(([^)#\s]*)#([^)\s]*)\)")
+_FLAG = re.compile(r"--[a-z][a-z0-9-]*")
+_SEPARATOR_CELL = re.compile(r"^:?-+:?$")
+_CODE_BODY = r"[EW]-[A-Z0-9]+(?:-[A-Z0-9]+)*"
+_FILL_MARKER = re.compile(r"<!--\s*fill\s*-->|\{\{\s*fill\b")
+# The starter's own markers: `{{x}}`, `{{X}}` and `{{fill: ...}}`. Other double braces
+# are literal text or intended template syntax.
+_PLACEHOLDER = re.compile(r"\{\{(?:fill:[^{}\n]*|[xX])\}\}")
+_SOURCE_PATH = "src/superclaude/"
+# shortcut: a line that names a primitive path under the source tree and a lookup verb,
+# with no installed or project `.claude/` path, is read as a lookup of another primitive;
+# upgrade when a generated skill needs a finer test.
+_PRIMITIVE_SOURCE_PATH = re.compile(
+    r"src/superclaude/(?:skills|agents|commands|core|hooks|templates)/"
+    r"(?![^\s`'\")]*[<{])[^\s`'\")]*"
+)
+_LOOKUP_VERB = re.compile(
+    r"\b(?:read|reads|reading|load|loads|open|opens|consult|consults|see|invoke|"
+    r"invokes|verify|verifies|check|checks)\b",
+    re.IGNORECASE,
+)
+_INSTALLED_PATH = re.compile(r"(?:~/)?\.claude/")
+
+
+# -- private readers -------------------------------------------------------------------
+
+
+def _text(path: Path) -> str:
+    return path.read_text(encoding="utf-8")
+
+
+def _section(text: str, heading: str) -> str:
+    """Lines after the line equal to ``heading``, up to the next line starting ``## ``.
+
+    Returns an empty string when the heading is absent (see ``_has_heading``).
+    """
+    out: list[str] = []
+    inside = False
+    for line in text.splitlines():
+        if inside:
+            if line.startswith("## "):
+                break
+            out.append(line)
+        elif line.rstrip() == heading:
+            inside = True
+    return "\n".join(out)
+
+
+def _has_heading(text: str, heading: str) -> bool:
+    return any(line.rstrip() == heading for line in text.splitlines())
+
+
+def _files(skill_dir: Path) -> list[str]:
+    """Every file under the folder at any depth, as skill-relative POSIX paths.
+
+    Left out: ``SKILL.md``, anything under ``__pycache__`` and ``*.pyc``.
+    """
+    found = []
+    for path in sorted(skill_dir.rglob("*")):
+        rel = path.relative_to(skill_dir)
+        if not path.is_file() or "__pycache__" in rel.parts or path.suffix == ".pyc":
+            continue
+        if rel.as_posix() != "SKILL.md":
+            found.append(rel.as_posix())
+    return found
+
+
+def _split_row(line: str) -> list[str]:
+    body = line.strip()
+    body = body[1:] if body.startswith("|") else body
+    body = body[:-1] if body.endswith("|") and not body.endswith("\\|") else body
+    return [cell.strip() for cell in re.split(r"(?<!\\)\|", body)]
+
+
+def _is_separator(cells: list[str]) -> bool:
+    return bool(cells) and all(_SEPARATOR_CELL.match(cell) for cell in cells)
+
+
+def _tables(section: str) -> list[tuple[list[str] | None, list[list[str]]]]:
+    """Each table of a section as (header cells or None, row cells)."""
+    blocks: list[list[str]] = []
+    current: list[str] = []
+    for line in section.splitlines():
+        if line.lstrip().startswith("|"):
+            current.append(line)
+        elif current:
+            blocks.append(current)
+            current = []
+    if current:
+        blocks.append(current)
+    tables = []
+    for block in blocks:
+        cells = [_split_row(line) for line in block]
+        if len(cells) >= 2 and _is_separator(cells[1]):
+            tables.append((cells[0], cells[2:]))
+        else:
+            tables.append((None, [row for row in cells if not _is_separator(row)]))
+    return tables
+
+
+def _rows(section: str) -> list[list[str]]:
+    """The cells of each table line after the header and separator rows."""
+    return [row for _, rows in _tables(section) for row in rows]
+
+
+def _frontmatter_block(text: str) -> str | None:
+    lines = text.splitlines()
+    if not lines or lines[0].rstrip() != "---":
+        return None
+    for index in range(1, len(lines)):
+        if lines[index].rstrip() == "---":
+            return "\n".join(lines[1:index])
+    return None
+
+
+def _frontmatter(text: str) -> object:
+    """What ``yaml.safe_load`` gives for the block between the first two ``---`` lines.
+
+    Returns None when there is no such block; a YAML error propagates.
+    """
+    block = _frontmatter_block(text)
+    return None if block is None else yaml.safe_load(block)
+
+
+def _label(path: Path, skill_dir: Path) -> str:
+    try:
+        return path.relative_to(skill_dir).as_posix()
+    except ValueError:
+        return path.name
+
+
+def _backticked(cell: str) -> str | None:
+    match = re.match(r"^`([^`]+)`$", cell.strip())
+    return match.group(1) if match else None
+
+
+def _inventory(skill_dir: Path) -> list[str] | None:
+    """The paths listed in the files table, or None when the skill has no such table."""
+    text = _text(skill_dir / "SKILL.md")
+    if not _has_heading(text, _FILES_HEADING):
+        return None
+    listed = []
+    for row in _rows(_section(text, _FILES_HEADING)):
+        path = _backticked(row[0]) if row else None
+        if path:
+            listed.append(path)
+    return listed
+
+
+def _fail(problems: list[str]) -> None:
+    if problems:
+        raise AssertionError("\n".join(problems))
+
+
+# -- the ten checks --------------------------------------------------------------------
+
+
+def check_frontmatter(skill_dir: Path, name: str) -> None:
+    text = _text(skill_dir / "SKILL.md")
+    if _frontmatter_block(text) is None:
+        raise AssertionError("SKILL.md: does not start with a frontmatter block")
+    try:
+        data = _frontmatter(text)
+    except yaml.YAMLError as error:
+        raise AssertionError(
+            f"SKILL.md: frontmatter is not valid YAML: {error}"
+        ) from error
+    if not isinstance(data, dict):
+        raise AssertionError(
+            "SKILL.md: frontmatter is not valid YAML: it is not a mapping"
+        )
+    problems = []
+    if data.get("name") != name:
+        problems.append(f"SKILL.md: name is {data.get('name')}, expected {name}")
+    if skill_dir.name != name.replace(":", "-", 1):
+        problems.append(
+            f"SKILL.md: folder {skill_dir.name} does not match the name {name}"
+        )
+    description = data.get("description")
+    if not isinstance(description, str) or not description.strip():
+        problems.append("SKILL.md: description is missing or empty")
+    if not data.get("allowed-tools"):
+        problems.append("SKILL.md: allowed-tools is missing")
+    _fail(problems)
+
+
+def check_files_table(skill_dir: Path) -> None:
+    listed = _inventory(skill_dir)
+    if listed is None:
+        return
+    problems = []
+    for path, count in Counter(listed).items():
+        if count > 1:
+            problems.append(f"files table: {path} is listed {count} times")
+        if not (skill_dir / path).exists():
+            problems.append(f"files table: {path} is listed but missing on disk")
+    for path in _files(skill_dir):
+        if path not in listed:
+            problems.append(f"files table: {path} is on disk but not listed")
+    _fail(problems)
+
+
+def _heading_slugs(text: str) -> set[str]:
+    slugs = set()
+    fenced = False
+    for line in text.splitlines():
+        if line.lstrip().startswith(("```", "~~~")):
+            fenced = not fenced
+            continue
+        match = None if fenced else re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
+        if match:
+            kept = "".join(
+                ch for ch in match.group(1).lower() if ch.isalnum() or ch in " _-"
+            )
+            slugs.add(kept.replace(" ", "-"))
+    return slugs
+
+
+def check_links(skill_dir: Path, command: Path) -> None:
+    sources = [skill_dir / "SKILL.md"]
+    refs = skill_dir / "refs"
+    if refs.is_dir():
+        sources += sorted(p for p in refs.rglob("*.md") if p.is_file())
+    sources.append(command)
+    inventory = _inventory(skill_dir)
+    problems = []
+    for source in sources:
+        label = _label(source, skill_dir)
+        text = _text(source)
+        for path in dict.fromkeys(_PATH_MENTION.findall(text)):
+            if not (skill_dir / path).is_file():
+                problems.append(f"{label}: {path} does not exist in the skill folder")
+            elif inventory is not None and path not in inventory:
+                problems.append(f"{label}: {path} is not in the files table")
+        for target, anchor in dict.fromkeys(_HEADING_LINK.findall(text)):
+            if not target:
+                linked = source
+            elif target.startswith(("./", "../")):
+                linked = (source.parent / target).resolve()
+            elif "://" in target or target.startswith(("/", "~", "mailto:")):
+                continue
+            else:
+                linked = skill_dir / target
+            if not linked.is_file():
+                problems.append(f"{label}: {target} does not exist in the skill folder")
+            elif anchor not in _heading_slugs(_text(linked)):
+                problems.append(
+                    f"{label}: link #{anchor} names no heading of {target or label}"
+                )
+    _fail(problems)
+
+
+def _ending_missing(cell: str) -> bool:
+    return cell.strip().strip("`").strip().lower() in {"", "none", "-", "n/a"}
+
+
+def check_waves(skill_dir: Path, carried: frozenset[str] = frozenset()) -> None:
+    text = _text(skill_dir / "SKILL.md")
+    inventory = _inventory(skill_dir)
+    problems = []
+
+    def need(path: str, who: str) -> None:
+        if not (skill_dir / path).is_file():
+            problems.append(f"{who}: {path} does not exist in the skill folder")
+        elif inventory is not None and path not in inventory:
+            problems.append(f"{who}: {path} is not in the files table")
+
+    for path in sorted(carried):
+        need(path, "carried")
+    consumed = set(carried)
+    if _has_heading(text, "## Waves"):
+        tables = [t for t in _tables(_section(text, "## Waves")) if t[0] is not None]
+        if tables:
+            header, rows = next(
+                (t for t in tables if any(c.lower() == "wave" for c in t[0] or [])),
+                tables[0],
+            )
+            names = [cell.lower() for cell in header or []]
+
+            def column(*keys: str) -> int | None:
+                for index, name in enumerate(names):
+                    if any(key in name for key in keys):
+                        return index
+                return None
+
+            ref_at = column("ref")
+            template_at = column("template")
+            command_at = column("command")
+            end_at = column("ends when", "completion")
+            if end_at is None:
+                problems.append("waves: no column states when a wave ends")
+            for row in rows:
+                row = row + [""] * (len(names) - len(row))
+                who = f"wave {row[0]}"
+                if end_at is not None and _ending_missing(row[end_at]):
+                    problems.append(f"{who}: no condition says when the wave ends")
+                for at in (ref_at, template_at):
+                    for path in _PATH_MENTION.findall(
+                        row[at] if at is not None else ""
+                    ):
+                        consumed.add(path)
+                        need(path, who)
+                if command_at is not None:
+                    for path in _PATH_MENTION.findall(row[command_at]):
+                        need(path, who)
+    for path in _files(skill_dir):
+        if path.startswith(("refs/", "templates/")) and path not in consumed:
+            problems.append(f"{path}: no wave uses it")
+    _fail(problems)
+
+
+def check_refs(skill_dir: Path) -> None:
+    refs = skill_dir / "refs"
+    if not refs.is_dir():
+        return
+    problems = []
+    for path in sorted(refs.rglob("*.md")):
+        if path.is_file() and not _text(path).strip():
+            problems.append(f"{_label(path, skill_dir)}: empty reference")
+    _fail(problems)
+
+
+def check_templates(
+    skill_dir: Path, written_in_full: Mapping[str, tuple[str, ...]] | None = None
+) -> None:
+    templates = skill_dir / "templates"
+    if not templates.is_dir():
+        return
+    full = written_in_full or {}
+    problems = []
+    for path in sorted(templates.rglob("*")):
+        if not path.is_file() or "__pycache__" in path.parts:
+            continue
+        rel = _label(path, skill_dir)
+        text = _text(path)
+        first = text.splitlines()[0].strip() if text.strip() else ""
+        if rel.startswith("templates/run/") and path.suffix == ".md":
+            if first != "Status: incomplete":
+                problems.append(f"{rel}: does not begin with Status: incomplete")
+            body = text
+            for heading in full.get(rel, ()):
+                body = body.replace(_section(text, f"## {heading}"), "")
+            if not _FILL_MARKER.search(body):
+                problems.append(f"{rel}: has nothing to fill (no fill marker)")
+            if not re.search(r"Status:\s*complete\b", text):
+                problems.append(
+                    f"{rel}: does not tell the session to mark Status: complete"
+                )
+        elif rel.startswith("templates/scaffold/"):
+            if path.name in {"command.md", "skill-body.md"} and (
+                _frontmatter_block(text) is None
+            ):
+                problems.append(f"{rel}: does not begin with frontmatter")
+            if first == "Status: incomplete":
+                problems.append(
+                    f"{rel}: a scaffold file must not begin with Status: incomplete"
+                )
+    for rel, headings in full.items():
+        if not (skill_dir / rel).is_file():
+            problems.append(f"{rel}: does not exist in the skill folder")
+            continue
+        text = _text(skill_dir / rel)
+        for heading in headings:
+            if not _has_heading(text, f"## {heading}"):
+                problems.append(f"{rel}: section {heading} is missing")
+            elif _FILL_MARKER.search(_section(text, f"## {heading}")):
+                problems.append(f"{rel}: section {heading} still needs a fill")
+    _fail(problems)
+
+
+def _text_files(skill_dir: Path) -> list[Path]:
+    paths = [skill_dir / "SKILL.md"]
+    paths += [
+        skill_dir / rel
+        for rel in _files(skill_dir)
+        if Path(rel).suffix in _TEXT_SUFFIXES
+    ]
+    return paths
+
+
+def check_codes(skill_dir: Path, prefix: str) -> None:
+    skill = skill_dir / "SKILL.md"
+    text = _text(skill)
+    if not _has_heading(text, "## Error handling"):
+        return
+    own = re.compile(
+        rf"(?<![\w-])([EW]-{re.escape(prefix)}-[A-Z0-9]+(?:-[A-Z0-9]+)*)(?![\w-])"
+    )
+    any_code = re.compile(_CODE_BODY)
+    lines = text.splitlines()
+    start = next(i for i, ln in enumerate(lines) if ln.rstrip() == "## Error handling")
+    row_lines: set[int] = set()
+    table: list[str] = []
+    for index in range(start + 1, len(lines)):
+        if lines[index].startswith("## "):
+            break
+        if not lines[index].startswith("| "):
+            continue
+        code = _backticked(_split_row(lines[index])[0])
+        if code and any_code.fullmatch(code):
+            row_lines.add(index)
+            if own.fullmatch(code):
+                table.append(code)
+    if not table:
+        raise AssertionError(f"error table: no code with the prefix {prefix}")
+    problems = []
+    for code, count in Counter(table).items():
+        if count > 1:
+            problems.append(f"error table: {code} has {count} rows")
+    uses: Counter[str] = Counter()
+    for path in _text_files(skill_dir):
+        label = _label(path, skill_dir)
+        found = []
+        for index, line in enumerate(_text(path).splitlines()):
+            if path == skill and index in row_lines:
+                continue
+            found += own.findall(line)
+        uses.update(found)
+        for code in dict.fromkeys(found):
+            if code not in table:
+                problems.append(f"{label}: {code} is not in the error table")
+    for code in dict.fromkeys(table):
+        if not uses[code]:
+            problems.append(f"error table: {code} is used nowhere outside the table")
+    _fail(problems)
+
+
+def _under(rel: str, prefixes: tuple[str, ...]) -> bool:
+    return any(
+        rel == p.rstrip("/") or rel.startswith(p.rstrip("/") + "/") for p in prefixes
+    )
+
+
+def check_text_rules(
+    skill_dir: Path,
+    command: Path,
+    *,
+    allow_placeholders_in: tuple[str, ...] = (),
+    allow_source_paths: bool = False,
+) -> None:
+    problems = []
+    for path in [*_text_files(skill_dir), command]:
+        label = _label(path, skill_dir)
+        allowed = path != command and _under(label, allow_placeholders_in)
+        text = _text(path)
+        for number, line in enumerate(text.splitlines(), 1):
+            if _PLACEHOLDER.search(line) and not allowed:
+                problems.append(f"{label}:{number}: a placeholder is left in")
+            if _SOURCE_PATH in line:
+                lookup = (
+                    _PRIMITIVE_SOURCE_PATH.search(line)
+                    and _LOOKUP_VERB.search(line)
+                    and not _INSTALLED_PATH.search(line)
+                )
+                if lookup or not allow_source_paths:
+                    problems.append(f"{label}:{number}: a source-tree path")
+            if (
+                path.suffix in {".md", ".sh"}
+                and _GH_CMD.search(line)
+                and not _repo_scoped(line)
+            ):
+                problems.append(
+                    f"{label}:{number}: a gh command that does not name its repository"
+                )
+        for line in _home_only_skill_lines(text):
+            problems.append(
+                f"{label}: an installed skill path without its project twin: {line}"
+            )
+    _fail(problems)
+
+
+def check_pair(command: Path, skill_dir: Path) -> None:
+    command_text = _text(command)
+    skill_text = _text(skill_dir / "SKILL.md")
+    problems = []
+    headings = [
+        ln for ln in command_text.splitlines() if ln.rstrip() == "## Activation"
+    ]
+    if len(headings) != 1:
+        problems.append(f"command: {len(headings)} ## Activation headings, expected 1")
+    activations = _SKILL_ACTIVATION_RE.findall(command_text)
+    if len(activations) != 1:
+        problems.append(
+            f"command: {len(activations)} Skill activation lines, expected 1"
+        )
+    try:
+        skill_data = _frontmatter(skill_text)
+    except yaml.YAMLError:
+        skill_data = None
+    skill_name = skill_data.get("name") if isinstance(skill_data, dict) else None
+    for target in sorted(skill_activation_targets(command)):
+        if target != skill_name:
+            problems.append(
+                f"command: activates {target}, but the skill is named {skill_name}"
+            )
+    if re.search(r"^#+\s*Activation", skill_text, re.MULTILINE):
+        problems.append(
+            "SKILL.md: has an Activation heading; Activation belongs in the command"
+        )
+    try:
+        command_data = _frontmatter(command_text)
+    except yaml.YAMLError as error:
+        problems.append(f"command: frontmatter is not valid YAML: {error}")
+        command_data = None
+    hint = command_data.get("argument-hint") if isinstance(command_data, dict) else None
+    in_hint = set(_FLAG.findall(str(hint or "")))
+    in_options = set()
+    for row in _rows(_section(command_text, "## Options")):
+        in_options.update(_FLAG.findall(row[0] if row else ""))
+    for flag in sorted(in_options - in_hint):
+        problems.append(
+            f"command: flag {flag} is in the Options table but not in argument-hint"
+        )
+    for flag in sorted(in_hint - in_options):
+        problems.append(
+            f"command: flag {flag} is in argument-hint but not in the Options table"
+        )
+    _fail(problems)
+
+
+def check_tests(
+    repo_root: Path, skill_dir: Path, *, test_paths: tuple[Path, ...] = ()
+) -> None:
+    # Existence only: a filename or an import proves no behaviour, so the skill's own
+    # test run (and the creator's final gates) carry the results.
+    if not test_paths:
+        stem = skill_dir.name.removeprefix("sc-").removesuffix("-protocol")
+        stem = stem.replace("-", "_")
+        test_paths = (Path("tests") / "skills" / f"test_{stem}_protocol.py",)
+    problems = []
+    for path in test_paths:
+        if not (repo_root / path).is_file():
+            problems.append(f"tests: {path.as_posix()} is missing")
+    _fail(problems)

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
