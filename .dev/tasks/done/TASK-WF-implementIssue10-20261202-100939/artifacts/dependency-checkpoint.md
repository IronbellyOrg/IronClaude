# Dependency checkpoint for issue 1009 (RP-12)

Read at `origin/integration` commit `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` (fetched 2026-12-02, after pull requests 1064 and 1067 merged). State from `gh pr view <n> --repo IronbellyOrg/IronClaude` and `git grep` on that ref.

| Issue | Pull request | State | Names looked for on integration | Found | Test legs it unlocks |
|---|---|---|---|---|---|
| 1002 (RP-5) | 1068, branch `ironbelly/issue-1002` | OPEN, not merged | `GRADING_STATEMENT`, `check_citation_file`, `check_finding_citations` in `src/superclaude/cli/review/findings.py` | none (0 hits each) | leg C-joint and leg D wait for issue 1002 |
| 1003 (RP-6) | 1070, branch `ironbelly/issue-1003` | OPEN, not merged | (loop prose; no name the test reads) | n/a | nothing in this test depends on it |
| 1006 (RP-9) | 1072, branch `ironbelly/issue-1006` | OPEN, not merged | (shared telemetry; no name the test reads) | n/a | nothing in this test depends on it |
| 1007 (RP-10) | 1073, branch `ironbelly/issue-1007` | OPEN, not merged | a `panel` value on the `--t2-engine` line of `src/superclaude/skills/sc-reflect-protocol/SKILL.md` section 3.1, a `**Panel-mode steps` block in section 4.3a, `tests/cli/reflect/test_panel_engine.py` | none: section 3.1 line 87 still reads `--t2-engine legacy \| shadow` and rejects `panel`; no `**Panel-mode steps` block; the test file does not exist | leg B waits for issue 1007 |

## Templates each caller resolves today (owner decision d5: both must resolve `wonsol`)

- spec-panel: `src/superclaude/rules/prompts/document_review_loop_prompts.md` section "Review panel" passes no `--template`, so it gets the packaged default that `src/superclaude/cli/review/data/review-default.json` selects: `{"schema": "review-default/1", "template": "wonsol"}`. It resolves `wonsol`. Leg A asserts this.
- reflect: the only resolve step in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` is shadow step 1 (line 340), which passes `--template @reflect-pre`. That is not `wonsol`. Owner decision d5 treats this as an RP-10 matter, not the test's (the merged RP-4 plan, `.dev/research/review-panel-unify/rp-4-unification-plan.md` row d5, says the difference "is to be removed by RP-10 and RP-12"; this issue may only change the test and the caller document, so only RP-10 can remove it). Leg B therefore waits for issue 1007: it reads the reflect `panel` engine's own resolve command once RP-10 has merged and asserts `wonsol` for it too; it never reads the shadow's `reflect-pre` as a result.

## Merge route and grading statement

- `ledger.merge_round` (`src/superclaude/cli/review/ledger.py`, line 128) still calls `fnd.parse_block` (findings-v1). It does not accept a findings-v2 block on `origin/integration`. Leg C therefore has a spec-panel half (through `review merge`, runs today) and a reflect half (`findings_v2.parse_block` plus `review cluster`, runs today); the joint merge of both into one ledger (leg C-joint) waits for issue 1002.
- `GRADING_STATEMENT` does not exist on integration, so its form (prose or structured data) is not known yet. Leg D waits for issue 1002.

## Test legs and their decision

| Leg | Decision |
|---|---|
| A: spec-panel resolution is `wonsol` | runs for real |
| B: reflect `panel` engine resolution is `wonsol` and equals leg A | waits for issue 1007 |
| C spec-panel half (findings-v1 through `review merge`) | runs for real |
| C reflect half (findings-v2 through `parse_block` and `review cluster`) | runs for real |
| C-joint (both reports into one ledger) | waits for issue 1002 |
| D (four grading-rule cases) | waits for issue 1002 |
| E (STATIC: workflow uses reflect defaults, reflect default is `legacy`; issue 520 item 4 not covered) | runs for real |

Evidence: the command output behind every state above is saved in `./artifacts/t1-checks.log` (the JSON status of each of the four plan-only requests, the grep results with their exit codes, the tree listing, and the two resolve lines).
