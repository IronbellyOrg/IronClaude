# Round 3 final arguments: advocate B (refactorer persona)

Paths as in A: `SK`, `LK`, `ET`. Verified read-only: `tests/estimate/test_estimate_table.py:1-126`, `ET:1-110`, `LK:795-835` (`load_constants`), `SK/refs/estimate.md:70-88`, `src/superclaude/cli/issue_pipeline/stage_steps.py` (whole), `brief.py:139-185`, `SK/refs/claim.md:98-112`, `SK/templates/launch-prompt.md:55-62`, `.dev/estimation/evidence/launch-before-after.md:1-40`, `:150-156`, the shipped table's sha256 at every commit that touched it (`git log` plus `git show | sha256sum`), and the "Done when" of issue 1183 (`gh issue view`, read only). In memory: `LK.load_constants` on the real definitions file, and A's amendment 1 regex on a copy whose fence reads `JSON`.

## Final positions on the invariant findings

1. **INV-025 (HIGH): MODIFY A's amendment 1.** Agree that `:119-121` must compare with the owner block, not with literals. But reuse the reader that already exists instead of a new regex in the test: `LK.load_constants` (`LK:820-835`) applies the same fence rule as the hash (a line whose first non-blank characters are three backticks, `LK:795-801`, `ET:52-62`). A's pattern `` ```json\n(.*?)\n``` `` depends on the info string `json`, on LF and on no indent: in memory, a copy whose fence reads `` ```JSON `` gives 0 blocks under A's regex while `_constants_span` still finds the block, so an owner edit the build accepts turns this test red. Not circular: `LK` is the standalone claim-side copy, not the new `ET` helper; the test then pins the real invariant, "the build header equals what a claim reads". Loading `LK` by path is already the pattern of three test files (`tests/skills/test_issue_estimate_apply.py:29-33`, `test_issue_estimate_lookup.py:27-32`, `test_issue_estimate_agent.py:29-30`). In memory `load_constants` returns 900, `merge`, `["p25","p75"]`. Text in amendment B1.
2. **INV-040 (HIGH):** agree with A (amendment 2).
3. **INV-009:** agree (no regex widening; residual).
4. **INV-017: MODIFY A's amendment 3.** A's sentence "reads them only for a feature whose complexity is `simple` or `medium`" is false: `SK/refs/claim.md:107` reads the hours of every claim first, and unreadable hours give `worktree` for a bug too; the rule also runs only when `--pipeline` is omitted. Text in amendment B2.
5. **INV-026:** agree (amendment 4).
6. **INV-029: MODIFY A's amendment 5 (note wording).** The note is worth keeping and stays inside the bounded diff: item 7e already edits this file (`launch-before-after.md:154`). But A's "After issue 1183 the table has a new sha256" implies the named sha256 is current today. It is not: `:3` names `3ab2b665...` (the table of commit `1f9c5aac7`), and the shipped table is already `be1c0e68...` (commit `39780276f`, 10 minutes after the evidence file's last commit `4dfc073d9`); a `jq -S` diff of the two shows only `header.source_commit` changed. The rest of A's note is true: the 44 decimal hours are 26 × `5.079722` and 18 × `6.736667`, all under 7. Shorter, accurate note in amendment B3. A's item 2 sentence change stands.
7. **INV-032:** agree, no `steps-check` rule. Confirmed: the issue's "Done when" reads "Item 2: a step of the claim derives `spec-route:` from the new complexity word, or the owner says it should stay as is" (`gh issue view 1183`); `_raise_route` is that step. `check_next_steps(text, stage, level)` is pure over one text (`stage_steps.py:121`), `_DESIGN` accepts `("/sc:design",)` for `spec` (`:38`, `:46-47`), and `REASONS` is a closed tuple (`:25-33`): a summary-aware rule is a new input, a new reason and a new parser, a second feature.
8. **INV-033: MODIFY A's amendment 6 wording.** Two clauses are not true as written; text in amendment B4.
9. **INV-034:** agree with A's amendment 7, one trim: drop "is in `brief.ROUTES`"; at level `none` and stage `spec`, `brief.build` raises `bad-route` exactly when the word is outside `ROUTES` (`brief.py:173-175`), so the build call already proves it.
10. **INV-001:** agree with A's amendment 8, first sentence, with "raises again" made conditional (amendment B5).
11. **INV-005:** agree (residual).
12. **INV-006:** agree (amendment 10).
13. **INV-013:** agree (residual).
14. **INV-016:** agree (residual), merged with R-16h below.
15. **INV-021:** agree (residual).
16. **INV-023:** agree (amendment 8, second sentence).
17. **INV-036:** agree (residual).
18. **INV-037:** agree (residual).

## Amendments where I differ from A

**B1 (replaces A's amendment 1, INV-025).** In `tests/estimate/test_estimate_table.py` add `import importlib.util` and, after the constants at the top:
```python
_LOOKUP_SPEC = importlib.util.spec_from_file_location(
    "estimate_lookup_table_test", SKILL / "scripts" / "estimate_lookup.py"
)
lookup = importlib.util.module_from_spec(_LOOKUP_SPEC)
_LOOKUP_SPEC.loader.exec_module(lookup)
```
In `test_header_has_exactly_the_listed_fields` replace `:119-121` with:
```python
_, owner = lookup.load_constants(str(DEFINITIONS))
for key in ("primary_idle_s", "clock_end", "range_quantiles"):
    assert header["policies"][key] == owner[key]  # KeyError if the block lacks it
```
The fixture-build test (300, `close`) stays as the second check. Add this test to the item 3 test list.

**B2 (replaces A's amendment 3 paragraph, INV-017).** "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When `--pipeline` is not given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`." The sentence "today only complex classes reach the floor ..." is dropped, as A says.

**B3 (replaces the note in A's amendment 5, INV-029).** Note, as a new paragraph after the first paragraph of `.dev/estimation/evidence/launch-before-after.md`: "Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun." The rest of A's amendment 5 stands.

**B4 (replaces A's amendment 6, INV-032, INV-033).** "Scope of the guarantee: the raise fixes the route line that a `--stage spec` claim reads, at every level. What reads it afterwards is a model, with no code check: the Wave 5 step that writes step 1 of `next-steps.md` (`refs/claim.md`, Wave 5 step 2; `steps-check` accepts `/sc:design` alone for `spec`), the coordinator's choice of the Spec brief row at level `none`, and the launched agent reading the `spec` block of `templates/launch-prompt.md`. In a claim without `--stage` no step chooses by the route line (`/sc:recommend` gets the summary path and may read it): a complex feature reaches brainstorm through the existing route floor, within the limits that `refs/claim.md` (Wave 5 step 2a) states for it, and a complex bug is covered by neither." Changes against A: "Two links" undercounts (the launched agent is a third model reader, the one INV-036 is about); "does not read the route line" is not provable, since `/sc:recommend` is handed the summary path (`SK/refs/claim.md:102`); the floor holds only within its own stated limits (for example only the model-run check at `--pipeline none`).

**B5 (A's amendment 8, first sentence, INV-001).** "... and a re-claim rewrites the summary and raises it again only when the new estimate also says complex."

**B6 (A's amendment 7, INV-034).** Delete "is in `brief.ROUTES`, and that"; keep the `brief.build(1183, "spec", route=word)` call.

## Residuals

Twelve, after merging A's fourteen (R-16h with R-zero; R-step1 with R-coordinator-read, plus the launched agent):

1. **R-failed-job:** worker-written `complex` plus `design` with a failed estimate job keeps the pair.
2. **R-dup:** two route lines are left byte-equal and unraised.
3. **R-rounding (INV-016, R-16h):** two-decimal rounding prints `16` for a value in (16, 16.005) and `0` under 0.005; neither is reachable with the shipped table (class p50 0.40 to 6.74), and `0` fails closed to `worktree`.
4. **R-templates:** "followed by `/sc:design` for an issue of high complexity or scope" (`templates/launch-prompt.md:59`) stays vague; follow-up.
5. **R-model-read (INV-032, INV-034):** step 1 of a `--stage spec` `next-steps.md`, the level-`none` Spec brief row and the launched agent's start are model readings of the raised line with no code check; follow-up candidate: an optional `--summary` input to `steps-check`.
6. **R-bug-no-stage (INV-033):** a complex bug claimed without `--stage` gets no route floor and its chain comes from `/sc:recommend` and the `Bug, complex` row.
7. **R-unmatched (INV-009):** an indented, spaced or bold route line is not raised, though a model may read `design` from it.
8. **R-u2028 (INV-013):** a worker line holding U+2028 is one line to the regex and two to `splitlines()`; no code reader exists.
9. **R-no-complexity-line (INV-021):** with no `- Complexity:` line a complex estimate does not raise the route; level and floor fail closed.
10. **R-reclaim-window (INV-005):** on a re-claim in the same checkout an old `next-steps.md` can mark the claim ready before Step 4b raises; pre-existing.
11. **R-quoted-route (INV-036):** the copied old value can contain `spec-route: design`; the raised line still starts with `- spec-route: brainstorm`.
12. **R-stale-copy (INV-037):** Wave 7 can keep an older, unraised `issue-summary.md` in a reused worktree; pre-existing.
