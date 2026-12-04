# Codegraph grounding: TASK-WF-implementIssue10-20261202-081159

## Run state

- index_state: stale
- tokens: graph:stale, graph:unlisted (only `codegraph_node` and `codegraph_search` were listed in this session; `codegraph_status`, callers and impact were not; the codegraph MCP server then disconnected)
- checked_at: 2026-12-02T08:12:17Z
- worktree_root: the issue-1003 worktree root (`git rev-parse --show-toplevel`)
- access: cli (`codegraph --version` 1.6.2 equals the pin; `codegraph status` ran once after `pgrep` printed nothing)
- status answer: "The last index run never finished (killed mid-index?)"; 278,864 references awaiting resolution. Treated as stale. No `index`, `sync` or `init` was run.
- consequence: every lookup below used Glob, Grep and Read (the floor). Nothing here is a graph row.

## Resolved symbols

- `src/superclaude/rules/prompts/document_review_loop_prompts.md`: markdown, not indexed by codegraph; read in full. Re-review brief at line 48, Revise brief at line 53, Fix map paragraph at line 66, Review panel paragraph at line 70.
- `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`: tracked byte copy of the file above (`diff -q` printed nothing at the start of this run). Not named in the issue's allowed-files list.
- `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md`: Review Loop bullet 5 (re-review output, held-count line) and bullet 6 (reviser contract, fix map per hunk) already carry the fold from pull request 1048. No edit planned.
- `superclaude.cli.review.ledger`: `new_ledger`, `merge_round` (refuses a round other than len(rounds)+1), `apply_revision`, `verdict`, `_decision` (REVISE below the cap, ESCALATE at it).
- `superclaude.cli.review.merge_cmd.command` (`review merge`), `ledger_cmd` (`review ledger revise|defer|verdict|capture`); `verdict` exits 0 PASS, 10 REVISE, 11 ESCALATE (`EXIT_BY_DECISION`).
- `superclaude.cli.review.findings.parse_fixmap`: accepts any string `reason`, so naming the changed hunk inside the reason keeps the block parsable.

## Dependents

- `src/superclaude/commands/spec-panel.md`, section "Review-loop prompts (hard gate)": requires reading the prompt file before any re-review or brief. Plugin copy names the bundled copy as the fallback.
- `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` (and its plugin copy), section 3 "Brief": reuses the REVISE prompt and fix map "as written"; the workflow-reviser's `fixmap-v1` output therefore changes only in the free-text reason.
- Tests that pin the prompt file: `tests/review/test_review_rules_text.py` (each insertion exactly once; the three Findings-block and Fix-map insertion lines directly after their brief lines; no `src/superclaude` text), `tests/skills/test_review_prompt_overrides.py` (quoted briefs matched by the regex `- <label>: "([^"]+)"`, so a brief may hold no double quote; lint bans quota, any-severity and apply-all wording), `tests/skills/test_review_brief_placement.py` (the plugin copy must be byte-equal to the source copy: `test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`), `tests/unit/test_cli_install.py` (installer ships the file).
- Static fold pins that must keep passing untouched: `tests/skills/test_spec_panel_diffgate_fold.py`, `tests/skills/test_spec_panel_review_loop.py`.
- Test helpers to reuse: `tests/review/fixtures/seeded.md`, `clean.md`; `fl`, `report`, `rev`, `revised` in `tests/review/test_review_ledger.py`; `run`, `report`, `finding` and the `review panel resolve --template @classic --env anthropic-only --run-id <id> [--kind re-review]` call in `tests/review/test_review_cli.py`.

## Pre-check

- Floor (Glob, Grep, Read), no graph rows. Checked after the gate passed.
- Files named by tasks: 17 of 17 existing files found; `tests/review/test_review_loop_end_to_end.py` is absent, as Task 4 expects.
- Symbols and lines: the prompt file headings and quoted briefs resolve; `tests/cli/reflect/test_verdict_mapping.py` has 38 `def test_` lines; workflow SKILL.md line 91 holds the Wave 4 reflect call; reflect SKILL.md states `default \`legacy\`` once; `seeded.md` holds the delivery-log sentence of anchor `A_S2`.
- Dependents no task names: `tests/unit/test_cli_install.py` lists the prompt file among installed files (unchanged by a content edit); `src/superclaude/skills/sc-workflow-protocol/refs/remediation.md` and its plugin copy reuse the REVISE prompt (named in Task 2, not edited).
