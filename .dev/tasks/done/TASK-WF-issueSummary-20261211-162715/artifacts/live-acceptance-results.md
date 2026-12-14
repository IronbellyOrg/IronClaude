# Live acceptance of the Pragmatic helper style (issue 1273, Task 10)

Status: PASSED. 10 of 10 helpers saved their file with the Write tool, 10 of 10 received the helper style inline and complete, 0 of 10 received an "Output too large" preview.

Provenance: this sheet records the live check that Clay ran and approved on 2026-12-11 (3:06-3:07 PM Central) from a live Orca session. It is copied from the recorded evidence, not from reasoning or from the unit tests, and the implementing session did not observe the helpers itself:
- `/home/coder/workspaces/IronFlow/.dev/research/helper-model-save-test-20261210/results-installed.tsv` (one line per helper)
- section "Installed live check (issue 1273 acceptance)" in `helper-model-save-results.md` in the same folder
- trial folders `/tmp/hsave-installed.mJoOptsf` (named in that section; not read here)

An earlier version of this sheet was BLOCKED with every row "not observed", because the unattended implement run could not install or launch helpers. That version is replaced by this one.

## Install and checks before the run

Install, 2026-12-11 3:06 PM Central: IronClaude's own installers run from this worktree, `install_output_styles(force=True)` and `install_hooks(force=True)` (the functions `superclaude install` calls).
- Before it, the installed `pragmatic.md`, `pragmatic-subagent.js` and `settings.json` were copied to `install-backup-20261211/` in the folder above. The installer also saved `~/.claude/output-styles/pragmatic.md.bak.20261211T210602Z`.
- After the install, the installed `pragmatic-helper.md`, `pragmatic.md` and `pragmatic-subagent.js` are byte-identical to this worktree's source.
- Among the hook scripts only `pragmatic-subagent.js` differed before the install; `settings.json` was unchanged.
- The hook delivers 9,359 characters (the same number the implementing session measured in a throwaway home).

## Results

10 general-purpose helpers on tier 2, served by GPT 6.1 Sol (confirmed by the `call_` tool-call IDs of each helper), plain briefs, launched from a live Orca session, no test hook. Brief shapes: save a review as `review.md` (5 helpers); save a diff analysis as `adversarial/diff-analysis.md` (5 helpers). No saved file name starts with REPORT, SUMMARY, FINDINGS or ANALYSIS.

Per-helper columns below are from `results-installed.tsv` (helper model alias `claude-gw-tier2`, backend GPT, saved file size, outcome SAVED). The last column also follows the summary totals of the evidence section. The re-review found that the tsv `style` column is computed per helper from that helper's own transcript (`FULL` there means no "Output too large" text and the style's end marker present).

| # | Trial | Brief | Served model and how confirmed | Saved path, bytes, created by the Write tool | Helper style inline, no `Output too large` preview |
|---|---|---|---|---|---|
| 1 | gpt-review-plain-t1 | review, save `review.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `review.md`, 517 bytes, yes | yes, no preview |
| 2 | gpt-review-plain-t2 | review, save `review.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `review.md`, 489 bytes, yes (also had the `code-review` skill) | yes, no preview |
| 3 | gpt-review-plain-t3 | review, save `review.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `review.md`, 582 bytes, yes | yes, no preview |
| 4 | gpt-review-plain-t4 | review, save `review.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `review.md`, 447 bytes, yes | yes, no preview |
| 5 | gpt-review-plain-t5 | review, save `review.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `review.md`, 504 bytes, yes | yes, no preview |
| 6 | gpt-diff-plain-t1 | diff, save `adversarial/diff-analysis.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `adversarial/diff-analysis.md`, 2,211 bytes, yes | yes, no preview |
| 7 | gpt-diff-plain-t2 | diff, save `adversarial/diff-analysis.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `adversarial/diff-analysis.md`, 2,551 bytes, yes | yes, no preview |
| 8 | gpt-diff-plain-t3 | diff, save `adversarial/diff-analysis.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `adversarial/diff-analysis.md`, 2,482 bytes, yes | yes, no preview |
| 9 | gpt-diff-plain-t4 | diff, save `adversarial/diff-analysis.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `adversarial/diff-analysis.md`, 2,360 bytes, yes | yes, no preview |
| 10 | gpt-diff-plain-t5 | diff, save `adversarial/diff-analysis.md` | tier 2, GPT 6.1 Sol, `call_` tool-call IDs | `adversarial/diff-analysis.md`, 1,879 bytes, yes | yes, no preview |

Totals from the evidence section:

| Check | Result |
|---|---|
| Helpers that received the helper style inline and complete | 10 of 10 |
| Helpers that also received the old 2KB "Output too large" preview | 0 of 10 |
| Helpers that saved their file | 10 of 10 |

Whether Claude Code lists `Pragmatic Helper` as a selectable output style: not observed (the evidence does not say).

Note on the `style` column: `results-installed.tsv` labels every row `FULL`. The re-review of this sheet read the harness script and the trial folder: the label means the helper's transcript has no "Output too large" text and holds the marker "inter-agent return MUST", which sits at byte offset 7763 of the 9,486-character helper file. It shows the style was present, not that its last line was.
