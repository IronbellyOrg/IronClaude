# Study 1 freeze (Task 16)

Date: 2026-12-19. Numbers, opaque ids and model names only.

- Study id: `owner30-s1`. Freeze root prefix: `1b8a76f599a4...` (group hashes: cases `10534642...`, scorers `31d912c0...`).
- Counts: n 15 (`c01` to `c15`; `c16` dropped in Task 14), E 15, arms 5, judges 2 (`gpt-6-luna`, `muse-ember-1.1`, both effort `high`), repeats 3, proxy slots 3. Exclusion counts in `freeze.json` come from the private `excluded.jsonl` (rule ids only).
- Arms (none removed; `lr0-smoke.md` lists no removed arm), resolved models:
  - `v0-t1b`: `claude-sonnet-5-5`
  - `v0-t3`: `glm-5.4`
  - `panel-wonsol`: `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`
  - `panel-small3` (chair = first seat): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max` (none of class gpt or muse)
  - `panel-small2`: `glm-5.4`, `qwen4-max`
- Judge-call bound: 152 = 4 x 38, where 38 is the sum of C(m_c, 2) over the 15 cases: 5 two-option cases (5), 9 three-option cases (27), 1 four-option case `c12` (6). The n = 16 figure was 156; the dropped `c16` was a two-option case (4 fewer calls).
- Acceptable-loss margin: none stated.
- `analysis-plan.md` holds bootstrap seed 917, 0.9 comparable, 0.10 unresolved, 0.5 equal share, minimum split 6, `wide_margin_bad_ratio: 0.75`, `wide_margin_consistency: "no lower"` with the plan's sentence, and the FR-A-079 comparisons.
- Checks: `tests/review/decide` 1058 passed before the freeze; ruff passed; freeze exit 0; pre_guard hits 0; leak-guard exit 0 (298 staged files, 30 private sources, 0 hits); verify exit 0. `freeze.json` has no absolute path, no URL and no free text: its strings are hashes, opaque ids and file ids, the schema, study id, timestamps and version strings.
- Not yet done: the commit and `verify --require-committed` (the coordinator runs them; see `t16-commit-request.md`).
- Code changed: none.
