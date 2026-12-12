pick: advice-3-c.md; runner-up: none; reason: critique adviser
## Task 20: Build the live check verb

Acceptance criteria:
- Tests with the fake `gh` show a blocked-by read that fails recorded as `unknown`, an open blocker recorded, a drifted Iteration producing `E-ITER-LIVE-DRIFT`, the per-owner trigger-label count, and an unchanged re-read rewriting nothing.
- `live` performs only read calls (a scan of the calls it makes against the fake transport records no write).

Steps:
1. Revert the `selection.py` hunks of the attempt (attempt-2.diff:329-377) so `select`'s loader is byte-identical to the start of the task, with no `collect_hard`.
2. In `lib/live.py`, replace `hard_edges(run)` (attempt-2.diff:193-199) with a one-line call: `[(e["from"], e["to"]) for e in workmap.load_inputs(run, cfg, facts).edges if e["kind"] == "hard"]`. Pass `cfg` and `facts` from `read()` (attempt-2.diff:255). Import `workmap`. Drop the `cards`, `rulings` and `selection` imports if nothing else in `live.py` uses them (`rulings` is still used by `route_of`, attempt-2.diff:203). Change the docstring to say the edges come from the map loader.
3. In `_live` in `iterplan.py`, next to the existing `keys.tsv` refusal (attempt-2.diff:75-76), refuse with a plain failure when `manifest.tsv`, `plan/selection.tsv`, `plan/assignment.tsv` or `plan/themes.tsv` is missing. The message names the missing file. The workmap and select loaders read those files without checking they exist (workmap.py:392-394). Do not add a fallback edge reader.
4. In the `live_box` fixture (attempt-2.diff:426-443), write `manifest.tsv` for WEB-12 and WEB-13 and a `plan/themes.tsv` with theme `T`, in the shapes the real-loader map test uses (tests/skills/iteration_plan/test_map.py:377, :384-385).
5. Add two tests to `test_ongoing_live.py` that write `cards/batch-01.md` with `card_text` (tests/skills/iteration_plan/test_select.py:300-302; test_map.py:12 shows the import). In (a), the WEB-13 card says `hard-depends-on: none` and a `card` ruling with key `WEB-13:hard-depends-on` sets `WEB-12`: assert WEB-13's `hard_prereqs == "WEB-12:open"`. In (b), the card says `WEB-12` and the ruling sets `none`: assert `hard_prereqs == ""`. Keep the existing buckets/ruling test and the link-report test (attempt-2.diff:532-537, attempt-2.diff:590-597).
6. Run `uv run pytest tests/skills/iteration_plan -q` and `make lint`. The baseline is 485 passed (extras-2.log:4), plus the new tests. Confirm `test_live_only_reads` still passes.

differs-by: `live` no longer assembles hard edges at all. It reads them from the loader that built the plan's map (`workmap.load_inputs`, filtered to `hard`). That loader already depends on `select`'s loader, rulings applied (workmap.py:391). Attempt 1 copied the sources and attempt 2 shared the collector but rebuilt its input; this approach shares nothing piecemeal and reverts the extraction.
