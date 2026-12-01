# Coverage matrix (UC-1, Step 1B.0)

Pass 1 (regex `R-|REQ-|SPEC-|T-` ids): 0 parsed ids in source.md. parsed_count = 0.
Pass 2 (inference): 12 inferred rows. inferred_count (12) > parsed_count (0), so `coverage_degraded: parsed-sparse` and the Tier-1 stop is forbidden (Step 1B.2b); route to Tier 2.
Matching note: the deterministic content-word containment script was not run (no CLI call made); the mapping below is a manual orchestrator mapping, recorded as `degraded_components: coverage-mapping:manual`.

Spec = `.dev/tasks/to-do/TASK-WF-issue916Ironbell-20261201-041126/source.md` (one physical line, so every citation is `source.md:1`). Plan = `TASK-WF-issue916Ironbell-20261201-041126.md`.

| id | source | quote (verbatim, spec) | citation | mapped task / section | result |
|---|---|---|---|---|---|
| INF-001 | inferred | "add `model: inherit` as an explicit frontmatter line to the 32 agent files that have no `model:` line today" | source.md:1 | Tasks 2, 3, 4, 5, 6 | covered |
| INF-002 | inferred | "add a completeness test to tests/skills/test_model_alias_policy.py that lists every src/superclaude/agents/*.md except README.md and fails any file with no explicit `model:` line" | source.md:1 | Task 8 | covered |
| INF-003 | inferred | "do NOT change the 12 `model: sonnet` agents to claude-gw-tier1b in this run" | source.md:1 | Constraints bullets 1 and 4; Task 10 acceptance | covered |
| INF-004 | inferred | "record this as a blocker in .dev/issues/916/blocker.md" | source.md:1 | Task 10 | covered |
| INF-005 | inferred | "do not touch the 2 opus agents, sc-bare-review, the 3 issue-worker pins, skills' per-call aliases, or any effort: line" | source.md:1 | Constraints bullet 1; Task 5 acceptance (effort lines unchanged) | covered |
| INF-006 | inferred | "leave the plugin copies in plugins/superclaude/agents/ unchanged unless a mirror check fails" | source.md:1 | Task 7; Constraints bullet 3 | covered |
| INF-007 | inferred | "run make sync-dev, make verify-sync, make lint and uv run pytest tests/skills/test_model_alias_policy.py" | source.md:1 | Task 11 | covered |
| INF-008 | inferred | "check that no caller passes a per-call model: that defeats the new inherit line (caller-override inventory) and record it" | source.md:1 | Task 1 | covered |
| INF-009 | inferred | "update docs/reference/model-aliases.md only if it states how agents without a model line behave" | source.md:1 | Task 9 | covered |
| INF-010 | inferred | "No undated native ids (claude-sonnet-5-5) anywhere" | source.md:1 | Constraints bullet 2; Task 9 acceptance | covered |
| INF-011 | inferred | "Stage nothing under .claude/ except settings.json" | source.md:1 | Constraints bullet 3; Task 11 acceptance | covered |
| INF-012 | inferred | "Live proof is a later step by the agent, outside the plan" | source.md:1 | none, excluded by the spec itself | excluded-by-spec |

coverage_pct (parsed-only): null (0 parsed rows)
coverage_pct_union: 11/11 in-scope rows covered = 1.00 (INF-012 excluded by the spec); 11/12 = 0.917 counting it as unmapped
unmapped_requirements: []
unmapped_requirements_union: [INF-012 (excluded by the spec)]
S_dev_density (union, UC-1): 1/12 = 0.083 counting INF-012; 0 otherwise
