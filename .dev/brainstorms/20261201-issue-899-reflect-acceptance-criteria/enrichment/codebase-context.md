# Codebase context enrichment (quality_tier: primary)

Source: `mcp__litellm__augment_code-augment_code_search` (repo IronbellyOrg/IronClaude, branch integration; sees pushed code only) plus direct Read and Grep of the working tree at `origin/integration` 2eba2d81f, 2026-12-01. No `/sc:analyze` call was made, so no nested analyze directory exists.

## Reflect: how a spec becomes requirement rows
- Mode resolution: `--mode pre` or `--spec` plus `--tasklist` without a diff gives UC-1 (pre). `SKILL.md` section 3, `refs/input-resolution.md`.
- Wave 1B step 1B.0: Pass 1 regex (`ID_REGEX`, range expansion), Pass 2 inference (`INF-NNN`, quote and `file:line` pinned, dropped if the quote overlaps a parsed row's span). Step 1B.2 zero-ID route sets `coverage_undefined` (also Tier 2). Step 1B.2b sets `coverage_degraded: parsed-sparse` when `inferred_count > parsed_count`.
- Rubric `SKILL.md` section 5: hard overrides (5.1), structural signals (5.2), first-match decision table (5.3), audit artifact `tier_decision.yaml` (5.4). `refs/reflection-rubric.md` defines `C` (five dimensions), `S_scope` (UC-1: tasklist item count), `S_domains`, `S_dev_density`.
- Tier 2 is the panel path: heterogeneous reviewers, adversarial merge, evidence validator. `--depth quick`, `--tier 1`, `--no-escalate` or a rubric stop never reach it (D1 of section 4.3a).

## Observed reflect runs (on disk)
- `.dev/reflect/pre-TASK-WF-mergedRequiremen-20261126173757/artifacts/tier_decision.yaml`: `parsed-sparse`, 55 inferred rows and 0 labeled, rule 4 also fires.
- `.dev/reflect/pre-TASK-WF-scIssueClaimPipe-20261107-063237/artifacts/tier1-reflection-card.yaml`: Pass 1 found 0 IDs because the spec labels were `P1/D1/FR-/ST-/OB-`; 56 inferred rows, `coverage_pct_union` 0.9107 (51 of 56 matched), so containment matching can work when tasks restate the requirement.
- `.dev/reflect/pre-TASK-WF-writeTheP0LivePl-20261103-215902-.../reviewer-briefs/reviewer-1.md`: spec labels `AC-0.4`, `AC-0.5`, `AC-0.6`, `AC-C6` not captured by the regex; 0 parsed.
- issue-963 worktree packages `TASK-WF-issueSummary-20261129-000145` (issue 915) and `TASK-WF-issueSummary-20261130-031007` (issue 926): see seed brief.

## Claim and chains
- `refs/claim.md` Wave 4 and rubric; `templates/issue-summary.md` (no acceptance section); `refs/chains.md` rows (simple feature `--depth quick`); `scripts/` folder holds deterministic helpers (`origin_repo.py`, `orca_worktree.py`, `clickup_claim.py`), the model for adding a deterministic extraction script.
- Python side that reads issue and story files: `src/superclaude/cli/issue_pipeline/` (`claim_status.py`, `approval_line.py`, `brief`), a place where a deterministic criteria extractor could live next to the existing issue-shape handling.
- Story files `.dev/iterations/iteration-3/stories/<N>.md` carry "Expected route" lines that repeat the chain rows.

## Workflow
- `sc-workflow-protocol/SKILL.md:47` writes the `source.md` snapshot in Wave 0; `:91` is the Wave 4 reflect call (owned by issue 898); `:93` unattended variant; `:95` reflect is advisory. Plan frontmatter keys: `schema, source, strategy, depth, slug, version, priority, created_date` (no size or complexity field).
- A plugin mirror exists for the workflow skill only (`plugins/superclaude/skills/sc-workflow-protocol/`), not for reflect or issue skills.
