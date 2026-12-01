# Summary: #923 Complexity engine: one reusable scoring framework (planning source)

Repo: IronbellyOrg/IronClaude, base `integration`, worktree `issue-923`. Owner: Clay. Planning source for `/sc:workflow`; written 2026-12-01 from issue 923 (body, its three owner answers D1-a, D2-c, D3-c) and the brief of the supervising session.

## What to deliver (documents plus the smallest checkable script)

1. **Framework document** `docs/reference/complexity-framework.md` (goal G1, G4, and the one-system requirement):
   - 7 factors, each scored 0 to 3 with anchored definitions that work for a bug, feature, task, decision and question: Size (hours of active work, summed per piece), Breadth (areas touched, with "area" defined so a script can count it), Unknowns (share of causes, answers or methods not yet verified), Consequence (harm and reversibility, outward action, security, data loss, spend), Coupling (blocked-by, overlapping issues and PRs), Authority (who must decide), Options (credible alternatives and how close they are).
   - Cost of waiting is deliberately NOT a factor (urgency is Priority); the doc says so and why; flagged for Clay to confirm.
   - Bands Simple, Medium, Complex (same names as the GitHub Complexity field) from the sum plus override rules; a Trivial floor for "no template needed".
   - Consumer map: one table saying what each consumer reads and which band-to-value mapping it applies: 721 (claim estimate and complexity: per-piece hours, definition of subsystem), 898 and 899 (the `--depth` that `/sc:reflect` receives), 930 (`/sc:implement` size trigger for `--commit-tasks`), 921 (template tier), the GitHub Complexity field. Do not change any of their files; read their issues so the framework fits.
   - G4: the tier rule for issue 921 decision D2 in terms of the factors (none/Lite/Standard/Full). Ready-to-post text only; nothing is posted to GitHub.
   - Labelled set: at least 30 items drawn from real closed issues and pull requests of IronbellyOrg/IronClaude, at least 5 each of bug, feature, task, decision, question, each with factor scores, computed band, a reference band and the evidence. Reference bands are set from recorded outcome evidence (script facts) before factor scores are written; thresholds are fitted on about two thirds and checked on the held-out third; the doc reports agreement honestly and says the labels are by one agent, not independent, and that Clay or a reviewer must re-score 5 items.
   - Do not score or relabel any OPEN issue and write nothing to GitHub (non-goal N3).
2. **Evaluation document** `docs/reference/complexity-evaluator-evaluation.md`:
   - G2: can the Review Panel host the evaluator? Cite `uv run superclaude review panel resolve --help`, the template schema (`_PANEL_KEYS`, `_SLOT_KEYS` in `src/superclaude/cli/review/panel.py`), and the reflect profile limit of 3 reviewers. Name the smallest change if yes, say no if no. Evaluate three candidates side by side: extend the Review Panel; a standalone skill that consumer skills call (Clay's D2-c direction); a script library with a CLI. Recommend one, with the open owner decision stated.
   - G3: design of the measured comparison, scripts baseline first (D3-c): scripts gather facts and questions are fixed; then a small LLM gatherer; then Jev; each kept only if it beats the scripts baseline on the hand-labelled set; Jev only after a precision gate against independent labels (operations guide line 288; #346 result 6 of 24). Freeze labels and margin before any run, public fixtures only, no live Jev call and no paid run without Clay's go (non-goal N2), follow the pattern of issue 611.
3. **Smallest script** `scripts/complexity_facts.py` plus tests `tests/complexity_facts/test_complexity_facts.py`: given issue numbers, prints JSON facts (issue type, labels, body size, comment count, referenced issue numbers, closing pull request numbers; for a pull request: changed files, areas by the framework's area rule, additions, deletions, review count). Pure functions (area rule, fact extraction, band computation from factor scores) are unit-tested with hand-written fixtures; the `gh` calls are the only network part and are not tested live. A test also parses the labelled-set table of the framework doc and asserts each row's computed band equals the band the doc states, and that the doc has at least 30 rows with at least 5 per kind.
4. Add the two docs to `docs/reference/README.md`.

## Constraints

- UV only for Python (`uv run pytest`, `uv run python`). No live Jev call, no paid model run, no push to GitHub except the final pull request.
- Do not change the claim pipeline's hours rule (issue 721), the Complexity field logic, any issue template, or any file of the sibling issues 721, 898, 899, 930, 921.
- Do not stage `.claude/` mirrors; `.dev/tasks/` is always staged.
- Non-trivial logic (area rule, band rule) gets a test.

## Acceptance criteria

- AC1: `docs/reference/complexity-framework.md` defines the 7 factors, the 0 to 3 scale, the bands with exact thresholds and override rules, the consumer map and the tier rule for 921.
- AC2: its labelled set has at least 30 items, at least 5 per kind, and `uv run pytest tests/complexity_facts -v` passes, including the check that every row's band follows from its scores.
- AC3: `docs/reference/complexity-evaluator-evaluation.md` answers G2 with a yes or no citing the real schema, evaluates the standalone-skill shape, and designs the G3 comparison with the baseline first and the keep-only-if-it-beats rule.
- AC4: `uv run python scripts/complexity_facts.py --help` runs; `uv run ruff check` and `uv run ruff format --check` pass on the new files.
- AC5: `git diff --name-only origin/integration` lists only the new docs, the script, its tests, the README rows, the plan package and `.dev/issues/923/`.
