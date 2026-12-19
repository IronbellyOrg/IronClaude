## RP-10 is done: `panel` is now reflect's default Tier 2 engine

Two pull requests, both merged into `integration`:

| PR | What it did | Merge |
|---|---|---|
| #1073 | Added the opt-in `--t2-engine panel` engine to the reflect skill (default stayed `legacy`), the manifest gate that a panel run cannot collect without a recorded attempt per resolved reviewer (reads the reviewer ids of `panel/resolution.json`), the pilot harness and its records. Contract 1.9.0 and the verdict tests unchanged. | merged 2026-12-03, `d01a0e726` |
| #1110 | The flip (owner ruling 2026-12-03, "FLIP AND MERGE"): `panel` is the default; `legacy` stays selectable as the opt-out and still never calls the panel. Plus the G-Q1 result file with the per-run table. | merged, `b4324ece` |

### G-Q1 result: PASS under the frozen rule

Frozen rule: `.dev/research/review-panel-unify/rp-10-gq1-decision-rule.md` (not edited). Result file with the table of all 32 judged runs (run, arm, kind, attempt that counts, D, defects found, opus and sonnet scores, notes) and the per-arm summary: `.dev/research/review-panel-unify/rp-10-gq1-results/RESULT.md`, section "Every judged run, legacy against panel". Scores are in `rp-10-gq1-results/scores/` (opus) and `scores2/` (sonnet, 8 reports); the answer key is `pool-key.json`.

| Main set, S1 spec, blind opus judge | Legacy | Panel |
|---|---|---|
| Valid runs | 13 | 13 |
| Mean D, known blocking defects carried (of 18), sd | 1.54 (1.61) | 3.31 (1.38) |

Panel minus legacy +1.77, one-sided 95% interval +0.80 to +2.74, 1.645 x SE 0.97 (limit 1.95). Both PASS conditions hold. Opus and sonnet agreed on the carried defects for 5 of 8 doubly-judged reports; the other 3 differ by one defect.

What bounds the reading (all in RESULT.md):
- Both arms used two reviewers (sonnet and haiku), by the owner's parity order. The rule's legacy arm used three.
- Nine departures from the frozen rule, each accepted by the owner in chat; the rule's design of 42 runs was replaced by set A (13 valid runs per arm, S1 spec only). The 8 plan inputs were not run.
- The arms were not run in the same period.
- Runs `p11` to `p13` (and only those) ran on the newer code, repo head `401f789cb`, which has the manifest gate fixes of #1073's review rounds.
- The "false-blocking" averages in the file (legacy 2.08, panel 3.23) are overstated for both arms: the judge was given only the 18 key defects, not the whole 44-defect ledger. The primary metric D and the PASS label do not use that count. The scores were not re-made.

### Gate output on fresh `origin/integration` at `b4324ecedce4547f21433be827fadf927f30cdd9`

```
$ make sync-dev
✅ Sync complete.
   Skills:    29 directories
   Agents:    54 files
   Commands:  37 files
   Hooks:     20 files
   Templates: 52 files
rc=0

$ make verify-sync
  ✅ hooks.json matcher and auggie-flag-clear.sh case body agree on auggie prefixes

✅ All components in sync.

$ make lint
Running linter...
uv run ruff check .
All checks passed!

$ uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
================= 1438 passed, 1 skipped, 5 warnings in 52.42s =================
rc=0

$ grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py
38
```

`test_verdict_mapping.py`, `contract.py` and `panel_lint.py` are unchanged between the merge of #1073 and `b4324ece` (empty `git diff --stat`). The pull request CI of #1110 also passed all six checks on its last head `78ce48184`.

### What this closes

- #520 AC3, "Reflect's panel-backed path uses the shared component and preserves its caller-facing result contract; verification distinguishes that path from the legacy/default path": delivered here (the panel engine, its manifest and lint, contract 1.9.0 unchanged, `legacy` still selectable). #520 itself is already closed.
- #549 "reflect thin module moves here": I did not check this item against the merged code; it needs a look by whoever closes #549.

### What to know now

- **Every `/sc:workflow` run now uses the panel by default.** Workflow's Wave 4 calls reflect with defaults and no engine flag, so its pre-execution review runs the panel whenever reflect's final tier is 2 and the cell is supported (two reviewers, sonnet and haiku, in the anthropic-only environment). A cell the panel cannot serve (for example the gateway environment) falls back to the legacy rotation and records `panel_fallback_reason`.
- **Issue #1009's leg E test moved with the flip.** `tests/review/test_review_cross_caller.py::test_leg_e_static_workflow_calls_reflect_with_defaults` pinned `default legacy` and said to revisit it when the default changes; it now asserts `default panel`. `tests/review/test_review_loop_end_to_end.py` pinned the same text and moved too. Any later test that pins the default engine text must now say `panel`.
- Open and not fixed: two low-severity review notes on #1110 (a test docstring says "these calls run the panel", which overstates for quick-depth and Tier 1 runs; some old wrapper scripts in the eval folder name drivers that are not committed), and the false-blocking measure above, which would need a re-judge with the corrected prompt in `gq3.py`.
- To go back to the old engine for one run: `--t2-engine legacy`. To change the default back, the list is in section 7 of the frozen rule (`SKILL.md` lines 87, 311, 328, 471 to 473, 970 to 972, and the pinned default tests).
