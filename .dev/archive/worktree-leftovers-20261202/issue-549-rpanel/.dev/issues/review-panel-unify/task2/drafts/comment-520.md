## Superseded by the Review Panel parent #PARENT (2026-12-01)

This feature definition is now carried by **#PARENT** ("Review Panel: one re-usable panel for spec-panel, reflect and workflow"), which holds one ordered list of 14 sub-issues with gates and 12 owner decision cards. Every acceptance criterion here is mapped below, so this issue is closed as superseded. The feature close rule ("close only once the adoption and integration criteria are demonstrated") moves to the parent's "Done when".

**Where every item of this issue went**

| Item here | Where it is now |
|---|---|
| AC1, entry point documented and call paths identified | #RP2 (RP-2, caller map and entry-point document) |
| AC1, one shared review model | #RP5 (RP-5), after card D1 on #PARENT names the model |
| AC2, spec-panel through the shared component | Done by instruction text (`commands/spec-panel.md:266-268` and `rules/prompts/document_review_loop_prompts.md`) |
| AC2, third-review escalation, no fourth review | Done (`commands/spec-panel.md:261`; tests in `tests/review/test_review_ledger.py` and `tests/skills/test_spec_panel_review_loop.py`) |
| AC2, first review, revision and re-review shown end to end | #RP6 (RP-6, end-to-end loop test) |
| AC3, reflect's panel-backed path on the shared component | #RP10 (RP-10, opt-in `panel` engine; the default engine stays `legacy` unless card D3 says otherwise) |
| AC4, workflow reaches the shared component through reflect | #RP11 (RP-11), under card D2. If the owner answers D2-b or D2-c, AC4 is recorded on #PARENT as not covered, with the owner's words |
| AC4, `reflect_status` and `reflect_report_path` recorded, advisory only | Done (`sc-workflow-protocol/SKILL.md`; Wave 4R kept separate by PR #903) |
| AC5, four named test behaviours | Done (`tests/review/test_review_panel.py`, `test_review_ledger.py`, `test_review_telemetry.py`) |
| AC5, caller integration checks | #RP12 (RP-12, cross-caller integration check) |
| AC6, cli-eval's relation to the panel | #RP2 (cli-eval reaches the panel only through spec-panel) |
| Orchestrator-mode alignment (comment of 2026-11-13) | #RP4 (RP-4, a named section of the unification plan) |
| Consequence-based grading and `review fixcheck` carried by the shared interface | #RP5 (one shared grading statement) |

**Dropped as stale:** cli-portify (removed by PR #629), `data/review-panel.default.json` (now `review-default.json` selecting `wonsol`, PR #623), and the contract number 1.8.0 (the contract is 1.9.0; the recorded 1.8.0 fixtures still pass `panel_lint`).

Closing as not planned (superseded by #PARENT).
