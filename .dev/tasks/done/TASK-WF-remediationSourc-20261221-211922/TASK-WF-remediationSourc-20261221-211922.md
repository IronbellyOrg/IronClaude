---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-remediationSourc-20261221-211922
version: "1"
priority: Medium
created_date: "2026-12-21"
---

# Bound same-path announcement matching in the sweep ask detector

Source: ./source.md
Goal: `_dedupe_announcements` in src/superclaude/cli/sweep/asks.py no longer compares every file ask with every announcement of the same path; its work grows linearly with the number of asks on one path, and it returns exactly the same kept asks and `unannounced` flags as before, proven by a many-asks-on-one-path test and by tests that compare it with the old loop.

## Constraints

- Scope is item 1 of issue 1451 only. Do not touch the ask-format hook (src/superclaude/hooks/), the launch-prompt template, `tests/skills/`, or anything outside `src/superclaude/cli/sweep/asks.py` and `tests/sweep/test_asks.py`.
- The result of `_dedupe_announcements` must not change for any input in which every ask sits on an assistant record (D-1): same kept asks, same order (the returned list is the kept announcements and asks in their existing order, followed by the kept file asks), same `quality` values. Do not cap the number of announcements compared per path (the issue's latest-20 suggestion is rejected in `./source.md`, Summary).
- Signature and return type of `_dedupe_announcements` stay as they are (it is called by `detect_asks` in the same file and by tests); `detect_asks`, `probes.py` and `decision_ingest.py` need no edit.
- All Python commands run through `uv run`. Do not stage or commit anything under `.claude/`.

## Phase 1: Replace the pairwise matching loop

## Task 1: Replace the per-path pairwise loop in `_dedupe_announcements` with an index

Edit `src/superclaude/cli/sweep/asks.py`, function `_dedupe_announcements` (currently lines 558 to 608; the block to replace is lines 575 to 607, which build `by_path` and then loop `for c, block, answered in by_path.get(_norm_path(path), []):` for each file ask). Read the function first: the docstring (lines 565 to 569) states the behaviour that must be kept; `humans` (line 574) is the sorted list of record positions of a person's replies; `_any_between` (line 630) is used elsewhere and stays.

Build, in one pass over `asks` (open announcements, answered flag false) and `answered_dispatch` (answered flag true), a dict `slots` keyed by `(path, exchange)` whose value maps a normalised block to `[answered flag, list of open ask ids]`. Keep the existing filter `c.kind in ("marker", "dispatch")`, the block computed as `_norm_block(_strip_marker(c.question))` and the path set `{_norm_path(token) for token in ask_format.parse(c.question)["evidence"]}` (a candidate naming several paths gets one entry per path). The exchange number of a record position `k` is `bisect_right(humans, k)` (import `bisect_right` from `bisect` next to the existing `bisect_right` use; check the module imports first). A candidate whose uuid is missing from `index` (`index.get(c.record_uuid)` is None) gets no entry, as the old loop skipped it.

For each file ask `f`: `m = index.get(f.record_uuid)`; the slot is None when `m` is None, else `slots.get((_norm_path(f.source_path or ""), bisect_right(humans, m)))`. `named` means the slot exists. The entry of the file ask's own block (`_norm_block(_strip_marker(f.question))`) tells whether an answered equal announcement exists (the file ask is then removed, as before) and which open equal announcements are added to `drop`. Add the open ids of a block to `drop` once per key with a consume-once step (clearing the id list after adding is safe; never delete the slot entry or the answered flag, because a second equal file ask in the same exchange still needs them). A kept file ask gets `replace(f, quality=_merge_ids(f.quality, ("unannounced",)))` only when the slot does not exist. Keep the return line `[a for a in asks if a.ask_id not in drop] + kept_files` unchanged.

Add a short comment above the exchange computation naming the invariant the equivalence rests on: every announcement and file ask comes from an assistant record (asks.py lines 104, 369 and 496) while a person's reply is a user record (line 85), so the strict `_any_between(humans, lo, hi)` is false exactly when the two exchange numbers are equal. Update the comment at lines 572 and 573 (it says a file ask meets only the announcements that name its path) so it describes the new index. Do not add a cap constant.

Acceptance criteria:
- `_dedupe_announcements` no longer contains a loop over all announcements of a path for each file ask; it builds one `slots` index and reads one slot per file ask; the comment naming the assistant-record invariant is present above the exchange computation.
- The `c.kind in ("marker", "dispatch")` filter is kept; a candidate or file ask whose uuid is missing from `index` gets no slot, and a file ask with a missing uuid or with `source_path` None is kept with `unannounced`.
- `uv run pytest tests/sweep -q` passes with the existing tests unchanged, including `test_announcement_matching_stays_fast_for_hundreds_of_pairs` and the announcement cases at tests/sweep/test_asks.py lines 1401 to 1500.
- The dependents of `_dedupe_announcements` still pass: `uv run pytest tests/asks -q` passes, and `uv run pytest tests/paid/test_harness.py -q -k test_c3_positive_control_one_marker_ask_and_none_for_a_suggestion_or_a_quote` passes or is skipped by the repository's own marker without a failure.
- `uv run ruff check src/superclaude/cli/sweep/asks.py` reports no finding.

## Phase 2: Pin the behaviour and the bound with tests

## Task 2: Add the counting helper, the reference loop and the bound test

Depends on: Task 1

Edit `tests/sweep/test_asks.py`; add the new code after the existing test `test_announcement_matching_stays_fast_for_hundreds_of_pairs` (ends at line 1450) and reuse the module's fixtures: `FILE_BLOCK` (line 1204), `HOLD_PATH`, `BLOCK_NAMING_THE_FILE` (line 1380), the class `AskEvidence` (already imported at the top of the file) and `from superclaude.cli.sweep import asks as asks_module` (the existing scale test imports it inside the function; do the same or import at module level if the file already does).

Add a function `_reference_dedupe_announcements(asks, files, answered_dispatch, records, index)` that is the old pair loop written naively (comment: oracle, do not edit, the pair loop before issue 1451): for each file ask it scans `asks` then `answered_dispatch`, a candidate counts when its kind is marker or dispatch and the normalised file path is in `{asks_module._norm_path(t) for t in ask_format.parse(c.question)["evidence"]}`, it skips the candidate when `m` or `n` (from `index.get`) is None or when `asks_module._any_between(humans, min(m, n), max(m, n))`, it sets `named`, then compares `asks_module._norm_block(asks_module._strip_marker(...))`, sets `removed` for an answered equal candidate and adds an open equal candidate to `drop`; kept file asks get `asks_module._merge_ids(f.quality, ("unannounced",))` when not `named`; it returns `[a for a in asks if a.ask_id not in drop] + kept_files`. It uses `humans = [k for k, r in enumerate(records) if asks_module._is_human_reply(r)]` and `dataclasses.replace`. Import `ask_format` from `superclaude.cli.sweep` if the file does not already.

Add a class `_CountingIndex(dict)` that counts reads in `self.reads` by overriding `get` and `__getitem__`, and a helper `_same_path_reads(fn, n)` that builds `n` file asks and `n` announcements all naming `HOLD_PATH` in `2n` assistant records (`{"type": "assistant", "uuid": ...}`) with no person's reply; announcement k has the text `BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollout order {k}")` and file ask k the text `BLOCK_NAMING_THE_FILE.replace("rollout order", f"rollback plan {k}")`, so no two blocks are equal; it calls `fn(announcements, files, [], records, index)` with a `_CountingIndex` and returns `(index.reads, kept)`.

Add `test_same_path_matching_work_grows_linearly`: reads at 100 and at 200 asks with `_dedupe_announcements`; assert the reads at 100 are above zero, the reads at 200 are at most 2.5 times the reads at 100, 400 asks are kept at n=200, and no kept file ask has `unannounced` in its `quality`. Add `test_the_counter_sees_the_reference_loop`: the same helper with `_reference_dedupe_announcements`; assert the reads at 200 are more than 3 times the reads at 100 (measured on the old code: 10,100 and 40,200 reads, ratio 3.98), so the harness is shown to see a quadratic loop.

Acceptance criteria:
- `_CountingIndex`, `_same_path_reads` and `_reference_dedupe_announcements` exist in tests/sweep/test_asks.py with the oracle comment, and no elapsed-time assertion is used for the bound.
- `test_same_path_matching_work_grows_linearly` and `test_the_counter_sees_the_reference_loop` pass after Task 1; the bound test would fail on the old loop (shown by the positive control, whose ratio is above 3 at 100 versus 200 asks).
- `uv run pytest tests/sweep/test_asks.py -q -k "same_path_matching or counter_sees"` passes and `uv run pytest tests/sweep -q` passes.
- `uv run ruff check tests/sweep/test_asks.py` reports no finding.

## Task 3: Add the exactness tests T1, T2, T3 and the pinned-edge table

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 2. Use direct-level fixtures: `AskEvidence(ask_id, kind, text, record_uuid=..., source_path=...)` (marker and dispatch announcements have no `source_path`; file asks have `source_path` set), records `{"type": "assistant", "uuid": ...}`, a person's reply record `{"type": "user", "uuid": "h<i>", "message": {"content": "take the first order"}}` (check once with `asks_module._is_human_reply` that it counts as a reply), and `index = {uuid: position}`. Let X be `BLOCK_NAMING_THE_FILE` and P be `HOLD_PATH`; the file ask is `AskEvidence("file-0", "file", X, record_uuid="w", source_path=P)`. Call `asks_module._dedupe_announcements(asks, files, answered_dispatch, records, index)` and assert the full list of kept `ask_id`s in order and the file ask's `quality` tuple (`()` when an announcement named it, `("unannounced",)` only when none passed the person's-reply check).

Add three tests. `test_a_person_reply_cut_is_not_crowded_out_by_older_answered_asks` (T1): 25 pairs of (an assistant record carrying an answered dispatch ask `ans-i` with block X, then a person's reply `h<i>`), then a record `mk` with a marker (block X) and a record `w` with the file ask; call with `asks=[marker]`, `answered_dispatch=[ans-0 .. ans-24]`; expect kept ids `["file-0"]` and `quality == ()`. `test_an_old_answered_dispatch_in_the_same_exchange_still_removes_the_file_ask` (T2): no person's reply; 25 answered dispatch asks naming P in 25 assistant records, `ans-0` with block X and the others with other text, then the file ask; expect kept `[]`. `test_every_equal_open_announcement_in_one_exchange_is_dropped` (T3): 25 open dispatch asks `d0 .. d24`, all with block X, then the file ask; expect kept `["file-0"]` and `quality == ()`.

Add `test_pinned_matching_edges`, a parametrized table with these rows, each asserting the kept ids in order and the file ask's `quality`: a candidate separated from the file ask by a person's reply with differing text (file ask `unannounced`, candidate kept); a differing candidate in the same exchange (both kept, not `unannounced`); the candidate names `./w/a.md` and the file ask's `source_path` is `w/a.md` (they match); a candidate whose uuid is missing from `index` (candidate not used: file ask `unannounced`, candidate kept); a file ask whose uuid is missing from `index` (kept with `unannounced`, candidate kept); one candidate naming `w/a.md; w/b.md` with two file asks on those paths and equal blocks (candidate dropped, both file asks kept); two file asks on one path equal to one open candidate (candidate dropped once, both file asks kept); a file ask with `source_path` None (kept with `unannounced`); an answered and an open equal candidate in one slot (file ask removed and the open candidate dropped); two assistant records sharing a uuid in `index` (the later position is used, result equals the reference loop; a person's reply as the later holder is the excluded case, guarded by the record-type test of Task 5 (D-1)); a candidate and the file ask on the same record (both match).

Acceptance criteria:
- The three exactness tests and the parametrized edge table exist in tests/sweep/test_asks.py and assert the full kept id list and the `quality` tuple; the expectations of T1, T2 and T3 are the ones listed above and are also checked against `_reference_dedupe_announcements`.
- All of them pass after Task 1; run against a temporary mutant that keeps only the latest 20 announcements of the per-path list (applied by hand, not committed), T1, T2 and T3 fail.
- `uv run pytest tests/sweep/test_asks.py -q -k "crowded_out or old_answered or equal_open or pinned_matching"` passes and `uv run pytest tests/sweep -q` passes.
- `uv run ruff check tests/sweep/test_asks.py` reports no finding.

## Task 4: Add the drop-once test

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 3. Add `test_the_open_ids_of_a_key_are_added_to_drop_once`: `drop` is a local set inside `_dedupe_announcements`, so count reads of `ask_id` instead. `AskEvidence` is a frozen dataclass (src/superclaude/cli/sweep/models.py line 212); define a subclass inside the test that overrides `__getattribute__` to count accesses to `ask_id` in a module-level or closure counter, and build with it 100 open dispatch announcements with an equal block naming `HOLD_PATH` and 100 file asks with the same block, all in one exchange (assistant records, no person's reply). The only reader of `ask_id` of an open announcement on the matching path is `drop.add(c.ask_id)` in the old loop; in the new code it is the single add per key plus the final list comprehension and the id lists.

Assert that, with `_dedupe_announcements`, the number of `ask_id` reads of the announcements at 200 asks is at most 2.5 times the number at 100 asks (linear), that all 100 announcements are dropped and all file asks are kept, and, as the positive control through the same counting subclass, that `_reference_dedupe_announcements` reads `ask_id` more than 3 times as often at 200 asks as at 100.

Acceptance criteria:
- The test uses the counting subclass of `AskEvidence` and a positive control with the reference loop; it passes after Task 1 and its positive control shows the old pattern is quadratic in `ask_id` reads.
- `uv run pytest tests/sweep/test_asks.py -q -k drop_once` passes and `uv run pytest tests/sweep -q` passes.
- `uv run ruff check tests/sweep/test_asks.py` reports no finding.

## Task 5: Add the differential tests and the record-type assertion

Depends on: Task 2

Edit `tests/sweep/test_asks.py` after the tests of Task 4. Add a function `_scene(seed)` using `random.Random(seed)` that builds `(asks, files, answered_dispatch, records, index)`: 4 to 40 records, 20 percent person's replies (the record shape from Task 3), 10 percent tool-result user records (`{"type": "user", "uuid": ..., "message": {"content": [{"type": "tool_result", "tool_use_id": "x", "content": "ok"}]}}`), the rest assistant records; each assistant record hosts 0, 1, 1 or 2 asks chosen from file, file, marker, open dispatch and answered dispatch; a pool of three paths (`w/a.md`, `./w/a.md`, `w/b.md`); each block names one or two paths through `Evidence: p; q`, has two variants (`Recommend: First` or `Recommend: Second`) and gets extra inner spaces after `Category:` in 30 percent of cases; 5 percent of asks use a `record_uuid` that is not in `index`; `index = {uuid: position}`. Every tenth seed builds a heavy scene instead: more than 20 candidates naming one path in one exchange; every seventh seed makes two assistant records share one uuid (D-1: a person's reply is never the later holder; Task 3 names that excluded case).

Add `test_dedupe_announcements_matches_the_reference_loop_on_random_scenes`: for 300 seeds, call `_dedupe_announcements` and `_reference_dedupe_announcements` on copies of the same lists and assert the whole returned lists are equal (ids, `quality`, order), with the seed in the failure message; after the loop assert that across the scenes at least one announcement was dropped, one file ask was removed and one file ask was flagged `unannounced`, so the test cannot pass vacuously.

Add `test_detect_asks_agrees_with_the_reference_loop_on_real_records` for about 40 seeds: build records with the existing helpers (`_bash` carrying `--question '<BLOCK_NAMING_THE_FILE>'` with `_result`, `_text("user", ...)` for a person's reply, `_text("assistant", "I wrote the hold.\n\n" + BLOCK_NAMING_THE_FILE)`, `_write(tool_id, HOLD_PATH, HOLD_FILE)` with `_result`), run `_tail(tmp_path, records)` once as is and once inside `monkeypatch.context()` with `mp.setattr(asks_module, "_dedupe_announcements", _reference_dedupe_announcements)`, and compare the resulting `asks`.

Add `test_every_ask_sits_on_an_assistant_record`: for a transcript built with the same helpers, assert that for every ask the three producers return (the marker, dispatch and file ask detectors that `detect_asks` combines, at lines 104, 369 and 496), `records[index[ask.record_uuid]]["type"] == "assistant"`, so a future ask kind on a person's record fails loudly instead of silently breaking the exact index.

Acceptance criteria:
- The differential test passes for all 300 seeds and its reachability assertions hold; the same comparison through `detect_asks` passes; the record-type assertion passes.
- Run against the temporary latest-20 mutant of Task 3, the differential test fails on at least one heavy scene.
- With the old `_dedupe_announcements` body restored temporarily (taken from the base commit's copy of src/superclaude/cli/sweep/asks.py and never kept), T1 to T3, the pinned-edge table and both differential tests pass and the bound and drop-once tests fail; with the change of Task 1 re-applied, the same tests pass (D-3).
- `uv run pytest tests/sweep -q` passes, and `uv run pytest tests/asks -q` passes.
- `uv run ruff check tests/sweep/test_asks.py` reports no finding; no file outside src/superclaude/cli/sweep/asks.py and tests/sweep/test_asks.py was changed.
- `uv run mypy src/superclaude/cli/sweep/asks.py tests/sweep/test_asks.py` reports no more errors than the same run on the base commit's copy of the two files (D-2).

## Pipeline Hardening

pipeline_hardening_verdict: not_applicable
waiver_status: none
