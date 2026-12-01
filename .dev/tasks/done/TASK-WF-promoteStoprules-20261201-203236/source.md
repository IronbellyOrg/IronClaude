# Source: promote the Stoprule variant (issue 877, change set 1 of 2)

Branch `clayphi/issue-877-promote`, based on `origin/integration`. Owner: Clay.

## Governing record (read these sections first, do not paraphrase from memory)

`.dev/research/spec-panel-variants-877/findings.md`:
- "What approval authorizes" (Summary) and "Approval record".
- "Decisions asked of the owner" (OQ-1, OQ-10, OQ-9, C520-1, OQ-11, OQ-12, OQ-8, hunk answers, the `src/superclaude/examples/` path).
- Decision record "Stoprule" (fields 1-12, the nine-hunk table in field 4, "Stoprule promotion manifest" rows 1-16, "Stoprule proposed test matrix").
- "Promotion manifests" > "Stoprule manifest (keep-and-commit)" (index of rows 1-16 plus plugin mirror rows M1-M6).

Archive source prefix `[build]` = `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/repo-files/`.
Command source `[cmd]` = `.dev/experiments/346-validation/phase5/final-bundle/builds/stoprule/source/spec-panel-stoprule.md`.

## Owner decisions this plan takes (the recommended answer for each; the issue owner's brief of 1 Dec 2026 accepts them all)

- Outcome: keep-and-commit; `stoprule.py` (2,050 lines) is kept whole and byte-identical.
- OQ-9 / C520-1: accept the #520 conflict; the #549 plan owner owns it; end condition "stoprule's report maps to `review-ledger/1`". Record this in the promoted design document's pointer or the PR body, not by editing the frozen files.
- OQ-1 / OQ-10: today's hard-gate text is merged hunk by hunk. Hunks that change no rubric-controlled rule are merged in this change set; the hard-gate part of hunk 4 stays blocked (not copied).
- OQ-8: both design-document rows land under `docs/designs/`.
- OQ-11: #877 merges before #734. Do NOT add `## Unattended mode`, `--unattended` or `--report-dir` (that is #734's work).
- OQ-12: run the copied tests first (`uv run pytest`). A failing copied test stops this promotion: write the failure to `.dev/issues/877/blocker.md`. Never mark it invalid and move on.
- `src/superclaude/examples/release-spec-template.md` path in the command: leave as inherited (option a).
- Nine hunks (field 4): 1 restore `mcp-servers: [litellm, context7]`; 2 restore `--target-release`, `--output`, `--improve` usage (leave `--unattended`, `--report-dir`); 3 adopt today's text; 4 keep the eight stoprule bullets, do not copy today's hard-gate section; 5 adopt today's table-template wording; 6 keep FR-8 and FR-9, restore today's FR-10 clause; 7 remove the two `sc:roadmap` integration rows; 8 keep; 9 promote without `## Unattended mode`.

## Scope: only these rows (by path); nothing else may change

Manifest rows 1-16 of the Stoprule manifest and plugin mirror rows M1-M6, exactly as listed in findings.md. NEW rows: sha256 of the source is compared with the manifest value before the copy, byte-identical copy, hash checked again after. Row 4 (command) and row 15 (`tests/skills/test_spec_panel_stoprule.py`) are copies plus only the allowed edits above, with test expectation edits in the same change set. Rows 1 (`docs/designs/spec-panel-review-loop.md`) and 9 (`tests/recommend/test_routing_refresh.py`) are EXISTING: not copied; re-apply the archive's change as a reviewed edit (row 1: one bullet after baseline line 158 pointing at `docs/designs/spec-panel-stoprule.md`; row 9: add `spec-panel-stoprule` to `_POST_REFRESH_ADDITIONS`). The rubric `refs/rubric.md` sha256 must equal `dbc4926c7421d51337e6963f28116d74dcbebde2deac018857882922bc6d4d61` and its test is not edited.

## Checks (all must pass; never mark a failing check invalid)

`uv run pytest tests/skills/test_stoprule_script.py tests/skills/test_spec_panel_stoprule.py tests/recommend/test_routing_refresh.py` and the other touched areas (also `tests/skills/test_review_severity_rule.py`, the installer tests), `make lint`, `make sync-dev` then `make verify-sync`, the #878 front-matter check over the promoted command (opening `---`), and a sha256 check of every byte-identical row. Never stage `.claude/` contents (gitignored `make sync-dev` output). `.dev/tasks/` is staged. Do not push to or open anything against upstream; PR target is the fork `IronbellyOrg/IronClaude`, base `integration`.

## Non-goals

No Diffgate work, no ledger/ponytail/armb files, no `#734` unattended section, no edit to today's `src/superclaude/commands/spec-panel.md`, no hard-gate merge.

## Revision 1

- Replaces package: TASK-WF-promoteStoprules-20261201-200120 (archived under .dev/tasks/archive/TASK-WF-promoteStoprules-20261201-200120/)
- Review report: .dev/reflect/pre-promoteStoprules-20261201200318/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
