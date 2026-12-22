# Codebase context (Wave 2A, quality_tier: primary)

Source: `mcp__litellm__augment_code-augment_code_search`, two queries, branch `integration` (sees pushed code only), plus direct reads of `.dev/eval-workspaces/sc-brainstorm/grader.py` and `SPEC.md` lines 396 to 421 and 570 to 580, run on 2026-12-22. Graph rows and search hits are leads; line numbers below were read.

## Existing parts the change can reuse

1. **Brainstorm protocol and its spec.** `src/superclaude/skills/sc-brainstorm-protocol/SKILL.md` (440 lines), refs `socratic-templates.md`, `agent-spec-builder.md`, `handoff-routing.md`. Wave 2A codebase row at `SKILL.md:184`; adversarial arguments at `SKILL.md:269 to 282`; 3-status routing at `SKILL.md:307 to 310`. Design rationale and acceptance criteria: `.dev/eval-workspaces/sc-brainstorm/SPEC.md` (section 9 file layout, 11 eval plan, 15 acceptance).
2. **Reuse auditor agent.** `src/superclaude/agents/reuse-auditor.md`: "for each new or proposed component, fingerprints its behaviour, searches the repo for prior art (name-agnostic), scores a composite similarity signal"; verdicts reuse-by-import, mirror-shape, extract-shared, distinct; tiers confident-duplicate (similarity at least 0.82 with capability at least 0.80 and shape at least 0.70), maybe-related, distinct. Called today by `sc-reflect-protocol` Wave 1A on new or changed symbols from a diff, via `Task` with explicit `candidates`, `stage` and `output_path`; tools are read and search only; `permissionMode: plan`. It is detection only. Gap: its inputs today are code symbols from a diff; a brainstorm candidate is a described component with no code yet.
3. **Confidence check.** `src/superclaude/skills/confidence-check/confidence.ts` scores a pre-implementation context with "No duplicate implementations (25%)" and "Architecture compliance (25%)". A reuse-style check already exists at the implementation gate, not at the brainstorm gate.
4. **Decide evaluation harness.** `src/superclaude/cli/review/decide/eval/harvest.py` harvests eligible past decisions from four read-only sources (session transcripts, decision records, owner memory file names, owner issue comments through `gh api` on `IronbellyOrg/IronClaude` only) with a matcher and a seeded draw; sibling modules `freeze.py`, `leak.py`, `cases.py`, `score.py`, `stats.py`, `judge.py`, `report.py`. This is the existing way to build and freeze a corpus from past items.
5. **Brainstorm eval workspace.** `.dev/eval-workspaces/sc-brainstorm/`: `evals/evals.json` (12 cases), `grader.py`, `iterations/iteration-1` and `iteration-2` with `with_skill` and `old_skill` arms per case, `live-runs/`, `skill-snapshot/brainstorm-v1.md`. `grader.py` assertion types (read at lines 134 to 215): `file_exists`, `frontmatter_field`, `section_present`, `section_enumerated`, `yaml_field`, `yaml_field_min`, `yaml_substring`, `dir_count`. All structural; none checks what a design says about existing systems.
6. **Eval reuse precedent.** The earlier brainstorm `sc-reflect-rebuild` chose to copy the sc-brainstorm `grader.py` and extend it with `citation_resolves`, `grep_regex` and `matrix_cells_classified`, and deferred the PTY-isolated `superclaude eval` CLI as overkill for a first version.
7. **Issue screening.** `/sc:issue --create` screens every existing issue and reads the whole body of every flagged one (`issue-judge-t2`, `scripts/validate_related_issues.py`), sorting results into Duplicate, Overlap, Related, Blocked by, Blocks.
8. **Adversarial Mode B.** `--source`, `--generate`, `--agents` already generates N variants and debates them; a placement-differing set is a matter of the seed brief and agent instructions, not of new adversarial code.

## Facts about cost and time (baseline for the evals)

- `SPEC.md` section 8 (lines 396 to 421): typical standard-depth run with 3 proposals, codebase enrichment, no handoff: about 5 to 10 minutes wall clock and about 50 to 90K tokens. These are "rough; will be refined in eval phase" (UNVERIFIED as measured). Wave 3 standard: 40 to 80K tokens, 180 to 600 s. Guardrail: deep should not exceed 250K tokens total.
- `SKILL.md:239 to 243` (read earlier in this run): pre-flight estimate uses 350K per deep proposal and stops above 650K after downgrade. A deep run with 3 proposals is 1.05M by that formula, against the 250K guardrail in the spec. Text-versus-text inconsistency; not run-verified.
- Calibration rule to reuse: `SPEC.md:577 to 578` and acceptance at `:680`: grader and author agreement of at least 0.6 on 2 calibration cases before delta scores are trusted.

## Gaps this scan confirms for the topic

- The Wave 2A scan and its two queries return code and docs by topic words; nothing records a reuse or extend decision (`handoff-routing.md:20` to `21`).
- No existing step searches issues or earlier brainstorm runs for the same area.
- The brainstorm eval grader has no assertion that reads what a design says about existing systems.
