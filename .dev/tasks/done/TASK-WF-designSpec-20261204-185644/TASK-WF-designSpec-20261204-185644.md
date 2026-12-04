---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261204-185644
version: "1"
priority: Medium
created_date: "2026-12-04"
---

# Issue 1183: follow-ups to the evidence-based claim estimate

Source: ./source.md
Goal: A change set, ready for one pull request, that implements the seven follow-ups of issue 1183 as designed in ./source.md: the `spec-route:` raise when the estimate says complex, the filled reference table header, the class median headline printed with at most two decimals, the working-hours paragraph, the evidence records, the minor fixes and the regenerated reference table, with the owner answers of 2026-12-04 applied.

## Constraints

- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

## Phase 1: Route raise and headline format in the lookup script

## Task 1: Raise the `spec-route:` line to brainstorm when the estimate says complex

In `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` (LK) add, beside `_COMPLEXITY_LINE` (line 706) and in the style of `_TYPE_LINE` (line 707), the module constant:

```python
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$",
    re.MULTILINE,
)
```

Add the pure function `_raise_route(text: str, written: str | None) -> str` (no I/O). It returns `text` unchanged unless all hold: `written == "complex"`; `len(_ROUTE_LINE.findall(text)) == 1` (the same count rule as `_set_line`, line 1315); the one line's `word` is not exactly `brainstorm` (case-sensitive, whole token, so `designer`, `Brainstorm` and `brainstorm-ish` are raised). When it changes, it replaces that one line through `_set_line(text, _ROUTE_LINE, raised)[0]` with
`- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)`
where the separator is space, U+2014, space, and `<value>` is the pattern's `value` group (the worker's whole old text after `- spec-route:`, outer spaces and tabs removed, copied verbatim; an empty value gives `(the worker wrote: )`). It never writes `design`, never inserts a line, never raises on zero or two route lines, and it reads no acceptance criterion. Call it in `_apply` on the line directly after `text, headline = _headline(phase, text, total, word, state)` (line 1552): `text = _raise_route(text, headline["complexity"])`. Do not change `_headline`, `RESULT_KEYS`, the `headline` dict or the record; the raise adds no output key. `_finish` (line 1568) then writes the raised text and the estimate block in one scratch-and-replace write; `apply_estimate` (line 1668) already restores the old summary bytes when `result.json` conflicts, which also undoes the raise.

Tests, written first and red, in `tests/skills/test_issue_estimate_apply.py` using the file's own `_write_env`, `_apply`, `_line`, `SUMMARY` (route line `- spec-route: design - a reason`, line 92) and `OWNERS`:
- `test_a_complex_word_raises_the_route_and_keeps_the_worker_text` (T-01), parametrized on phase 2 and 3 and on both separators (the fixture as is, and the route line changed to `design — a reason`), word `complex`: the route line equals the raised line with the fixture's old value in `(the worker wrote: ...)`, `text.count("- spec-route:") == 1` and `"spec-route: design" not in text`.
- `test_a_complex_word_leaves_a_brainstorm_route_byte_equal` (T-02), route `brainstorm - a reason`: route line byte-equal.
- `test_a_not_complex_word_never_changes_the_route` (T-03), parametrized on band 7 (`simple`) and band 1 (`medium`) with word `not-complex` and on routes `design - a reason` and `brainstorm - a reason`: route line byte-equal while the `Complexity:` line did change.
- `test_an_unreadable_route_word_is_raised` (T-04), parametrized on the values `designer — x`, `Brainstorm — r`, `brainstorm-ish - r`, `— no word` and an empty value: the line equals the raised line with `(the worker wrote: <value>)`, `<value>` stripped of outer spaces and tabs.
- `test_the_route_is_left_alone_without_exactly_one_route_line` (T-05): with no route line none is added and `status` is `ok`; with two route lines both are byte-equal and `Complexity:` is still rewritten.
- `test_phase_1_and_the_failure_path_never_change_the_route` (T-06), parametrized: phase 1 with word `complex`; phase 3 with `validated.json` `{"valid": false, "pieces": [], "total": null, "cause": "x"}`: route line byte-equal, and on the failure path `Complexity:` and `Effort estimate:` byte-equal too.
- `test_an_already_complex_summary_with_a_design_route_is_raised` (T-07): summary already `- Complexity: complex`, route `design - a reason`, word `complex`, phase 3: the route line is the raised line.
- `test_a_raised_route_is_stable_on_a_second_phase_3_run` (T-08): `_apply(env, 3)` twice on the same env; summary bytes equal after both runs and `text.count("(the worker wrote:") == 1`.
- `test_raise_route_is_a_pure_function` (T-09): call `el._raise_route` on a three-line text with `"complex"`, `"medium"` and `None` (changed only for `"complex"`, the input text returned unchanged for the other two), and `out = el._raise_route("- spec-route: design — r\r\n", "complex")` with `out.endswith("(the worker wrote: design — r)\n")` and `"\r" not in out`.

Also update the existing end-to-end test `test_end_to_end_filter_agent_output_lookup_and_apply` in `tests/skills/test_issue_estimate_claim_wiring.py` (T-12): its fixture route is `- spec-route: design — it states an acceptance criterion` (line 296) and the run is phase 3 with `complex`, so the route is now raised and the test goes red until its lines 520 to 528 are replaced with:

```python
    # FR-26, FR-46: outside the block only the two headline lines and the raised route changed
    raised = (
        "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and"
        " every Complex issue goes to brainstorm (the worker wrote: design — it states"
        " an acceptance criterion)"
    )
    expected = (
        outside_before.replace(
            _line(before, "Effort estimate"), "- Effort estimate: 6 hours"
        )
        .replace(_line(before, "Complexity"), "- Complexity: complex")
        .replace(_line(before, "spec-route"), raised)
    )
    assert outside_after == expected
    assert _others(c.d) == others
    # FR-15, FR-16: the headline lines, once each; Type untouched, the route raised in place
    assert _line(after, "Type") == _line(before, "Type")
    assert _line(after, "spec-route") == raised
```

Lines 529 to 548 of that test (headline and record) stay. Leave the rule f tests (`:123`, `:595-596`) and the template shape tests (`:202`, `:207`, `:212`, `:551-560`) unchanged.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py -v` passes, including T-01 to T-09 and the updated T-12 test; before the code change T-01, T-04, T-07, T-08 and the updated T-12 test fail because the route line is not raised (T-08 requires one `(the worker wrote:` and finds none), T-09 fails only because `_raise_route` does not exist, and T-02, T-03, T-05 and T-06 pin behaviour the change keeps and pass both before and after.
- `_apply` is the only production caller of `_raise_route`, and `_headline` (also called from `.dev/estimation/tools/launch_before_after.py:132`) is unchanged by this task.
- A summary with `Complexity: complex` written by this call and one route line `design ...` ends with a single raised line starting `- spec-route: brainstorm`, and no other line of the summary moved.
- No key was added to the apply output, `RESULT_KEYS` or the shadow record (`uv run pytest tests/skills/test_issue_estimate_record.py` still passes).

## Task 2: Pin the form of the raised line and the phase 2 expectation

Depends on: Task 1

In `tests/skills/test_issue_estimate_apply.py`:
- Add `test_the_raised_line_has_the_form_the_brief_accepts` (T-10), a format test, not consumer coverage. Add `from superclaude.cli.issue_pipeline import brief` at the top of the file. Run a phase 3 apply on a summary whose route line is the raw string `r"- spec-route: design — has spec-route: design, a \1 and \g<word>"`. Assert the route line starts with `- spec-route: brainstorm — raised by the estimate: `, appears exactly once, the first word after `- spec-route:` (read with the test's own rule) is `brainstorm`, and `brief.build(1183, "spec", route=word)` returns without raising `brief.BriefRefused`. The docstring must say it proves the form of the line and that its word is one the brief accepts, not that the coordinator or a model reads it. `brief.build` and `ROUTES = ("design", "brainstorm")` are in `src/superclaude/cli/issue_pipeline/brief.py` (lines 25 and 139 to 176; any other route at stage `spec` raises `bad-route`).
- Update `test_phase_2_sets_the_total_and_a_complex_word` (T-11, line 1226; the assertion at line 1242): keep `text.count("- spec-route:") == 1` with the comment changed to `# one line: raised in place, never added`, and add the exact assertion that `_line(text, "spec-route")` equals the raised line for the fixture route `design - a reason`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_apply.py -v -k "raised_line or phase_2_sets_the_total"` passes.
- The backslash text `\1 and \g<word>` appears unchanged inside the raised line (the substitution is a function, `_set_line` line 1319, so nothing is interpreted).
- The new test's docstring states that it is a format test and not coverage of the model or coordinator that reads the line.

## Task 3: Print the class median with at most two decimals

In LK, function `_headline` (line 1470), the class p50 branch (line 1484, the statement `hours, source = format_decimal(_dec(evaluated["active"]["p50"])), "class_p50"`) formats with `_show(_dec(evaluated["active"]["p50"]))` instead of `format_decimal`. `_show` (line 765) quantizes to two places, half up, and drops trailing zeros, so the headline and the `p50` shown by `_class_basis` (line 1264) print the same digits (5.079722 becomes `5.08`). The `Total:` branch above it keeps `format_decimal`, because the phase 2 rule is "equal to `Total:`" and the Total is an exact sum of worker pieces. Add no helper. Only `_apply` (line 1552) and `.dev/estimation/tools/launch_before_after.py:132` call `_headline`; neither changes, and that tool is not rerun.

Tests in `tests/skills/test_issue_estimate_apply.py`:
- Rename the test at line 1342 to `test_phase_3_with_a_non_integer_p50_prints_two_decimals` (T-20) and change its expectation from `- Effort estimate: 4.283611 hours` to `- Effort estimate: 4.28 hours`; the test body edits the p50 to 4.283611 and runs `_apply(env, 3)` with `adopted_arm="arm-a"`.
- Add `test_the_class_p50_headline_is_rounded_like_the_basis_line` (T-21), parametrized p50 `5.079722` to `5.08`, `6.736667` to `6.74`, `4.285` to `4.29`, `2.005` to `2.01`, `6` to `6`, `4.5` to `4.5`, phase 3, `adopted_arm="arm-a"`: the headline is `- Effort estimate: <expected> hours`, `result["headline"]["hours"] == <expected>` and `f"p50 {expected}" in result["basis"]`.
- Add `test_a_total_headline_is_never_rounded` (T-22): a thin class with worker pieces summing to `7.125` gives `- Effort estimate: 7.125 hours` and `- Total: 7.125 hours`.
- In `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` (line 739; the expected-value lines near 806 to 809) compute the expected value independently as `format(Decimal(str(p50)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP).normalize(), "f")` (import `ROUND_HALF_UP` from `decimal`) and assert `f"p50 {expected}" in basis` (T-23).

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_apply.py -v` passes; before the code change T-20 and the T-21 cases 5.079722, 6.736667, 4.285 and 2.005 fail (an unrounded headline), while T-22 and the T-21 cases 6 and 4.5 pass both before and after, because they pin behaviour the change keeps.
- For every class of the shipped table the headline hours equal the `p50` printed in the `Estimate basis:` line.
- The `Total:` branch still prints the exact sum (T-22), so no phase 2 test changed.

## Task 4: Update the lookup script docstring for the raise and the two headline fallbacks

Depends on: Task 1

In the module docstring of LK, Phases paragraph (lines 247 to 262), after the sentence "A line the summary does not have is not added." add: "In phases 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose first word is not ``brainstorm``, that line is raised to ``brainstorm`` and the worker's text is kept on it; a not-complex word never changes it, and no output key records the raise." (Docs edit 8 of MR; the output list at lines 266 to 274 does not change.) In the same docstring (lines 258 to 260) replace "else (no level reaches it) to the Total" with "else (no level reaches the floor, or the table header's ``adopted_arm`` is null) to the Total" (FR-013, matching `_headline` and `SK/refs/estimate.md:63`).

Add the test `test_docstring_names_both_headline_fallbacks` (T-26) to the static checks section of `tests/skills/test_issue_estimate_apply.py` (after line 1713): `el.__doc__` contains "``adopted_arm`` is null" (and the new raise sentence's first words "when this call sets the Complexity line to ``complex``").

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_apply.py -v -k docstring` passes and fails before the docstring edit.
- The docstring still states the "second run gives the same bytes" rule near line 241, which the raise keeps true (Task 1, T-08).

## Phase 2: Reference table header build

## Task 5: Fill the table header policy values from the constants block

In `src/superclaude/cli/estimate/estimate_table.py` (ET) move the block-locating loop of `definitions_hash` (lines 50 to 69) into one private helper that returns the one fenced block holding `estimate_constants` and its line span, raising `EstimateTableError` when there are zero or two such blocks. `definitions_hash` calls the helper and keeps its exact output for every input. `build` (line 78) reads the definitions text once, calls the helper, parses the block with `json.loads`, and in the `policies` dict (lines 119 to 125) sets `primary_idle_s`, `clock_end` and `range_quantiles` from the block's `estimate_constants` object instead of `None`, `None` and `list(policy["range_quantiles"]["illustration"])`. `gap_rule`, `idle_thresholds_s`, the header key set and `schema_version` "1" do not change. `range_quantiles` holds the owner range (`["p25", "p75"]` today), not the stored set. An explicit `null` is copied as `null`. `build` raises `EstimateTableError`, before anything is written (`run`, line 132, writes only after `build` returns), when: the block is missing or there are two, the JSON does not parse, there is no `estimate_constants` object, or the object lacks one of the three keys; it checks no value membership. Add one sentence to the module docstring (lines 1 to 23): "The policy values `primary_idle_s`, `clock_end` and `range_quantiles` are the owner values of the constants block at build time; claims read the live block, so an owner edit after the build leaves them stale until the next build."

Tests in `tests/estimate/test_estimate_table.py` (uses `et`, `SNAPSHOT`, `COMMIT`, `DEFINITIONS`, `SKILL`, `needs_snapshot`, `built`, `load` already defined there):
- Add `import importlib.util` and, after the constants at the top, `_LOOKUP_SPEC = importlib.util.spec_from_file_location("estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py")`, `lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)` and `_LOOKUP_SPEC.loader.exec_module(lookup)`. In `test_header_has_exactly_the_listed_fields` (line 112) replace lines 119 to 121 with `_, owner = lookup.load_constants(str(DEFINITIONS))` followed by a loop over `("primary_idle_s", "clock_end", "range_quantiles")` asserting `header["policies"][key] == owner[key]` (T-16; the claim-side reader `lookup.load_constants`, LK line 820, is the oracle).
- Add `test_header_policies_follow_the_constants_block_of_the_definitions_file` (T-17, `@needs_snapshot`): copy `DEFINITIONS` to `tmp_path` with `primary_idle_s` 300 and `clock_end` `"close"`, run `et.run(SNAPSHOT, COMMIT, out, copy)`; the header shows 300 and `close` and its `definitions_sha256` equals that of the unchanged file.
- Add `test_build_copies_an_explicit_null` (T-18, `@needs_snapshot`): a copy with `"clock_end": null` gives `header["policies"]["clock_end"] is None`.
- Add `test_build_refuses_a_bad_constants_block_and_writes_nothing` (T-19, `@needs_snapshot`), parametrized: no block, two blocks, JSON that does not parse, no `estimate_constants` object, `clock_end` key missing: `pytest.raises(et.EstimateTableError)` around `et.run(SNAPSHOT, COMMIT, out, copy)`, and an output file written there before the call is byte-equal after it.

Acceptance criteria:
- `uv run pytest tests/estimate/test_estimate_table.py -v` passes, including the unchanged hash tests (`test_constants_block_changes_leave_the_definitions_hash_unchanged` line 182, `test_definitions_hash_rule_on_a_small_text` line 196, `test_definitions_hash_needs_exactly_one_constants_block` line 210, `test_a_definition_sentence_change_changes_the_hash` line 189) and `tests/skills/test_issue_estimate_apply.py -k definitions_hash` (the twin cross-check at line 577, which compares the standalone copy at LK line 804).
- `uv run pytest tests/estimate/test_estimate_table.py -v -k shipped` still passes after this task, because `SK/refs/estimate.md` is not yet edited and the shipped table file is not rebuilt here (Task 6 makes that test fail until Task 13 regenerates the table).
- With the unedited constants block the built header holds `primary_idle_s` 900, `clock_end` `"merge"` and `range_quantiles` `["p25","p75"]`.
- No other caller changed: `run` (line 132) and `tests/estimate/test_estimate_table.py:130` still pass.

## Phase 3: Ownership and instruction text

## Task 6: State the route raise and the working-time paragraph in the estimate definitions

Edit `src/superclaude/skills/sc-issue-protocol/refs/estimate.md` (the hashed definitions file; Task 13 regenerates the table after it):
- Line 33, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it." with "The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises that line to `brainstorm` in the same write, unless the line already says `brainstorm`, and keeps the worker's text on the line, because every Complex issue goes to brainstorm. It never writes `design`, and it leaves the line alone in every other case."
- Line 40, the `- spec-route:` row of the table becomes: ``| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` | same |``.
- Line 63 (Phases), replace "The `spec-route:` line stays as the accuracy worker wrote it." with "The `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm`, with the worker's text kept on the line, when it sets the `Complexity:` line to `complex` (see Summary lines)."
- Add a new paragraph at the end of the Phases section (after the paragraph at line 63), the working-hours paragraph (FR-010, document only): "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When neither `--pipeline` nor `--prepare` is given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`." Write no class count, median or other dataset figure into the ref and do not change the headline line grammar.
- Do not touch the fenced `estimate_constants` block, the Definitions section or any other sentence.

Acceptance criteria:
- `grep -c 'no step of the claim derives it again' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0 and `grep -c 'stays as the accuracy worker wrote it' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0.
- The `- spec-route:` row reads as given above, and `grep -c 'only complex classes reach the floor' src/superclaude/skills/sc-issue-protocol/refs/estimate.md` prints 0.
- The new paragraph holds no number other than 16 and no class, median or snapshot figure.
- Until Task 13 runs, `uv run pytest tests/estimate/test_estimate_table.py -k shipped` and `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` in `tests/skills/test_issue_estimate_record.py` fail with a definitions hash mismatch; those failures are expected here and cleared in Task 13.

## Task 7: State the raise in the claim step text, the skill text and the two design records

Depends on: Task 6

Edit these places and nothing else in them:
- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, Step 4b (line 68): replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with "when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value." Leave the worker's own route rule (line 65), failure rule f (line 86) and the later reader lines unchanged.
- `src/superclaude/skills/sc-issue-protocol/SKILL.md`, Wave 4 entry (line 107): replace the first parenthetical "(`spec-route:` stays as the worker wrote it)" with "(and raise the `spec-route:` line to `brainstorm` when the new `Complexity:` is `complex`)"; the later failure clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" stays.
- `docs/designs/issue-watcher-status-pipelines.md`, line 77: replace the last sentence "No code judges it and no issue text reaches the brief." with "The only code that changes it is the claim's lookup script, which raises it to `brainstorm` when the estimate makes the issue complex and never writes `design`; no issue text reaches the brief."
- `.dev/estimation/evidence/estimator-status.md`, line 7: replace "and `spec-route:` stays as the accuracy worker wrote it (`refs/estimate.md`, Phases)" with "and the `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` (`refs/estimate.md`, Phases)".

Tests:
- In `tests/skills/test_issue_estimate_claim_wiring.py` update the Step 4b text test (T-13; comment at line 111, needle at lines 111 to 121): the comment says apply raises the route, the needle becomes the new clause, from "and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm`", and add `assert "`spec-route:` stays as the worker wrote it" not in wave4`. Keep the rule f assertion at line 123.
- Add `test_the_ownership_texts_name_the_raise` (T-14) to the same file: the `- spec-route:` row of `SK/refs/estimate.md` contains "the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex`"; that file contains neither "no step derives it" nor "stays as the accuracy worker wrote it"; `SK/SKILL.md` no longer contains "(`spec-route:` stays as the worker wrote it)".
- In `tests/issue_pipeline/test_brief.py` rename `test_the_spec_judgment_is_recorded_in_issue_summary_not_decided_by_code` (line 103) to `test_the_spec_judgment_is_recorded_in_issue_summary_and_only_raised_by_the_estimate` (T-15); change its docstring to say the worker writes the route and the lookup script may only raise it to `brainstorm`; its five assertions stay.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/issue_pipeline/test_brief.py -v` passes.
- `grep -rnE 'stays as the (accuracy )?worker wrote it|No code judges it|no step (of the claim )?derives it' src/superclaude/skills/sc-issue-protocol docs/designs/issue-watcher-status-pipelines.md .dev/estimation/evidence/estimator-status.md` prints nothing after Tasks 6 and 7 (run it with plain `|` bars, never with `\|`).
- `SK/templates/issue-summary.md`, `SK/templates/launch-prompt.md` and `brief.py` are unchanged (`git diff --stat` does not list them).

## Phase 4: Evidence records and minor fixes

## Task 8: Record the owner's decision on the refused rebuild and fix one stale path

Edit `.dev/estimation/evidence/dataset-rebuild-20261203.md` (136 lines): append a new last section with the heading `## Decision (issue 1183)`; the refusal record above it stays byte-equal except for the one path fix below. The section states three things: the refusal is the hash guard working as designed (`src/superclaude/cli/estimate/rebuild.py`, lines 145 to 166): one input, the git-ignored `survey-local.json`, no longer hashes to the value the committed manifest records; the probable cause (commit `6e3cad939` rewrote the local file on 2026-12-01, see line 33 of this file) is a hypothesis, not proven, because the old content is not stored; and the owner decided on 2026-12-04 that the cause is to be investigated as separate work, authorized and filed by the coordinator and not done in this change, and until that investigation concludes snapshot `941292874988` is the dataset of record, a rebuild of `4af79006e845` keeps refusing, and the fresh build described at lines 41 to 49 is the supported path for a new snapshot. The section must not say that no further investigation is planned, and it must state the owner's answer and its date. Do not change the refusal code, its message, `tests/estimate/test_rebuild.py` refusal tests or `SK/refs/estimate.md`.

Also on line 47, replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with `.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` (the file exists at the `done` path; the `to-do` folder does not exist).

Acceptance criteria:
- `tail -n +137 .dev/estimation/evidence/dataset-rebuild-20261203.md` starts with a blank line or the heading `## Decision (issue 1183)` and contains the date 2026-12-04 and the word "separate".
- `grep -c 'no further investigation' .dev/estimation/evidence/dataset-rebuild-20261203.md` prints 0.
- `git diff` of this file shows only the added section and the one path line; `ls .dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` finds the file.

## Task 9: Add the dated-record note and fix the quoted path in the before-and-after file

Depends on: Task 8

Edit `.dev/estimation/evidence/launch-before-after.md`: insert, as a new paragraph directly after its first paragraph (line 3), this note verbatim: "Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun." On the quoted line 154 (the quote is "Copied unedited", line 148) replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with the `done` path of Task 8, so the quote still equals its source. Change nothing else in the file and do not rerun it.

Acceptance criteria:
- `grep -c 'Dated record:' .dev/estimation/evidence/launch-before-after.md` prints 1.
- `grep -rn 'to-do/TASK-WF-finishIssue721Th-20261203-205450' .dev/estimation` prints nothing (T-28, first command).
- `git diff` of this file shows the one inserted paragraph and the one changed line only.

## Task 10: Make the band reproduction command runnable as written

Edit `.dev/estimation/evidence/band-simple-medium.md`, section Reproduction (lines 22 to 24): in the sentence at line 24 replace "run from the repository root with `uv run python -I`" with "save the block below as `/tmp/band_simple_medium.py`, then run `uv run python -I /tmp/band_simple_medium.py` from the repository root". The code block and its pasted output stay byte-equal.

Acceptance criteria:
- `grep -c 'uv run python -I /tmp/band_simple_medium.py' .dev/estimation/evidence/band-simple-medium.md` prints 1 (T-28, second command).
- `git diff` of the file shows one changed sentence and nothing inside the code block or the output.

## Task 11: Restore the lost `overhead` assertion in the record tests

In `tests/skills/test_issue_estimate_record.py`:
- In `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` (line 486), after the `working_time` assertion (`assert (record["working_time"] is None) == record["thin"]`) add `assert (record["overhead"] is None) == record["thin"]` (T-24). It holds in every phase because `class_figures` always returns an overhead dict for a class that is not thin (LK lines 1087 to 1105) and `_look_up` sets it only then (LK lines 1447 to 1449); with no class lookup `thin` is None and the expression is false.
- Add `test_the_record_has_no_overhead_for_a_thin_class` (T-25): phase 3, `adopted_arm="arm-a"`, a thin class (summary type `Feature`, as `tests/skills/test_issue_estimate_apply.py` lines 1327 to 1330 build it), built with `_write_env` and `_summary_with_type` (add `_summary_with_type` to the names the file already imports from the apply test module, lines 18 to 27) and run through the file's own `_apply(env, out, phase=3)` (line 55). Assert `record["overhead"] is None`, `result["overhead"] is None` and `record["working_time"] is None`.

Acceptance criteria:
- `uv run pytest tests/skills/test_issue_estimate_record.py -v -k thin_class` passes (the new hermetic test T-25), and `uv run pytest tests/skills/test_issue_estimate_record.py --collect-only -q` lists `test_cli_record_against_the_shipped_files_when_the_real_registry_exists`, which holds the new T-24 assertion. That shipped-files test is expected to stay red until Task 13 regenerates the table: Task 6 changed the definitions hash, `check_table` refuses the stale table and `thin` stays None, so the whole-file run passes only in Task 13.
- The record schema is unchanged (`RECORD_RESULT_KEYS` in LK, lines 720 to 729, is not edited).

## Task 12: Correct the rebuild module docstring

Edit `src/superclaude/cli/estimate/rebuild.py`, module docstring (lines 1 to 11): replace the run line at line 3 with ``Run from the repository root: ``uv run superclaude estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]``.`` (options at `src/superclaude/cli/estimate/cli.py` lines 67 to 81), qualify the existing sentence about reading the interval file of the first snapshot with "without `--rescan-transcripts`", and add one sentence: "With `--rescan-transcripts` the session transcripts are scanned again and the new interval file replaces the first snapshot's; every other input hash must still equal the first snapshot's (see `rebuild`)." Change no code.

Add `test_module_docstring_names_the_cli_and_the_rescan` (T-27) to `tests/estimate/test_rebuild.py`: `rebuild.__doc__` contains `uv run superclaude estimate rebuild` and `--rescan-transcripts` and no longer contains `.dev/estimation/tools/rebuild.py`.

Acceptance criteria:
- `uv run pytest tests/estimate/test_rebuild.py -v` passes (the existing refusal tests unchanged) and the new test fails before the docstring edit.
- `git diff src/superclaude/cli/estimate/rebuild.py` shows only docstring lines.

## Phase 5: Reference table regeneration

## Task 13: Regenerate the shipped reference table after the last edit of the definitions file

Depends on: Task 12

Every other edit task is done, in particular Task 5 (header fill) and Task 6 (the last edit of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`); any later edit of that file repeats this task. From the repository root run:

```bash
uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median
```

(the source commit is the value the shipped header holds; keeping it keeps every `Estimate basis:` line `snapshot 2026-11-30 bc5a7a4` byte-equal). If the build refuses, stop, record the exact refusal text in `./artifacts/t13-table-refusal.txt`, report it to the coordinator as a blocker, never hand-edit the JSON and never keep the Task 6 edits without a matching table. Otherwise save the output of this acceptance block, run from the repository root, to `./artifacts/t13-table-acceptance.txt`:

```bash
T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
BASE=$(git merge-base HEAD origin/integration)
F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
diff <(git show "$BASE:$T" | jq -S "$F") <(jq -S "$F" "$T") && echo NO_OTHER_CHANGE
jq -c '.header.policies | {primary_idle_s, clock_end, range_quantiles}' "$T"
```

Acceptance criteria:
- `./artifacts/t13-table-acceptance.txt` holds `NO_OTHER_CHANGE` and then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`.
- `uv run pytest tests/estimate/test_estimate_table.py tests/skills/test_issue_estimate_apply.py -v` passes, including the shipped-table hash tests (`test_shipped_table_matches_the_registry_and_the_definitions`, line 225 of the table test file, and the apply test around lines 593 to 596).
- `uv run pytest tests/skills/test_issue_estimate_record.py -v` passes in full, including `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` with the Task 11 overhead assertion.
- `git diff --stat` lists `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` as changed, and a claim-side lookup no longer reports `no table: definitions changed since table`.

## Phase 6: Delivery

## Task 14: Write the pull request description text, including the comment for issue 721

Depends on: Task 13

Create `./artifacts/pr-description.md` (package-relative) holding the text the implementer pastes into the pull request description, and nothing that posts to GitHub:
- A short summary of the seven items and their tests.
- The three owner answers of 2026-12-04 (raise only: yes; item 5 document only: yes; item 6: a separately authorized investigation, not "no investigation").
- The pasted output of the acceptance block of Task 13 (copy `./artifacts/t13-table-acceptance.txt`).
- A section with the exact heading `## Comment for issue 721 (posted by the coordinator)` followed by the comment text, copied verbatim, without the fence lines, from the fenced block in the section `## Item 1 text` of `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (it begins "Owner decision of 3 December 2026, recorded here because this issue's earlier comment" and ends "Follow-ups from the review of pull request 1181 are in issue 1183."), preceded by one sentence saying the coordinator posts it as a new comment on issue 721 with `gh issue comment 721 --repo <origin repository> --body-file <file holding that text>`.
- The pull request target is the fork, `IronbellyOrg/IronClaude`, never the upstream; the file does not itself run any `gh` command.

Acceptance criteria:
- `grep -c '^## Comment for issue 721 (posted by the coordinator)$' ./artifacts/pr-description.md` prints 1 and the file contains the sentence "decided on 3 December 2026 not to wait for shadow data".
- The file contains the line `NO_OTHER_CHANGE`.
- No GitHub write was made by this task (no `gh issue comment` or `gh pr` command was run).

## Task 15: Sync the dev mirror, run the delivery checks and stage the delivered files

Depends on: Task 14

From the repository root run `make sync-dev` and then `make verify-sync`, then `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_constants.py tests/issue_pipeline/test_brief.py tests/estimate -v`, then `make test`; save the tail of each command's output to `./artifacts/t15-delivery.log`. Stage only files under `src/`, `docs/`, `tests/` and `.dev/` with `git add` of those folders' changed paths (`.dev/estimation/` for Tasks 8 to 10, the design artifacts of the brainstorm under `.dev/brainstorms/20261204-113924-issue-1183-followups/`, and `.dev/tasks` under the repository rule). Never stage the sync-dev mirror folder and never stage `.dev/issues/`. Staging is not committing: do not commit or push in this task.

Acceptance criteria:
- `make verify-sync` and `make test` both pass, and the targeted `uv run pytest` run passes; `./artifacts/t15-delivery.log` records the three results.
- `git diff --cached --name-only` lists no path under the sync-dev mirror folder (the folder of copies made by `make sync-dev` in the project's hidden tool folder) and no path under `.dev/issues/`.
- `git diff --cached --name-only` includes `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`, `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` and `src/superclaude/cli/estimate/estimate_table.py`.
