# Round 3 final arguments: advocate A (architect persona)

Paths: `SK` = `src/superclaude/skills/sc-issue-protocol`, `LK` = `SK/scripts/estimate_lookup.py`, `ET` = `src/superclaude/cli/estimate/estimate_table.py`. Verified read-only against the working tree before ruling: `tests/estimate/test_estimate_table.py:111-121`, `tests/skills/test_issue_estimate_apply.py:1342-1354`, `src/superclaude/cli/issue_pipeline/stage_steps.py` (whole file), `cli.py:298-316`, `brief.py:139-176`, `.dev/estimation/tools/launch_before_after.py:116-149`, `.dev/estimation/evidence/launch-before-after.md:1-25`, `SK/refs/claim.md:107`, `SK/refs/estimate.md:61-100`, the shipped table header (`jq`), and the amended `_ROUTE_LINE` on CRLF and LF inputs in memory.

## Final positions on the invariant findings

1. **INV-025 (HIGH): MODIFY.** Confirmed: `test_header_has_exactly_the_listed_fields` (`tests/estimate/test_estimate_table.py:112`) builds from the real definitions file and pins `None`, `None`, `["p25","p50","p75"]` at `:119-121`; it goes red under item 3. Replace the three lines with a comparison against the constants block parsed by the test itself (amendment 1), not with literal 900 / `merge` / `["p25","p75"]`: a literal would make every owner edit of the block break this test, the coupling the consensus already refused for the shipped file. The fixture-build test (300, `close`) stays as the second check.
2. **INV-040 (HIGH): MODIFY.** Confirmed at `tests/skills/test_issue_estimate_apply.py:1342-1354`. Rename and re-expect it (amendment 2).
3. **INV-009: REJECT as a fix, ACCEPT as named residual R-unmatched.** The template fixes the line form, and two claim-wiring tests pin it (`test_issue_estimate_claim_wiring.py:207`, `:212`). Widening the regex to accept indented, spaced or bold forms makes the raise rewrite lines the template never produces, and that widens the write surface for a worker breach. Name it instead (amendment 9).
4. **INV-017: ACCEPT.** The sentence is false and states a dataset fact. Exact replacement in amendment 3.
5. **INV-026: ACCEPT.** Compare with the merge base, not `HEAD` (amendment 4).
6. **INV-029: MODIFY.** Keep the evidence file as a dated record, add one note, do not rerun, and fix the false sentence (amendment 5). Reason: item 3 regenerates the table, so the table sha256 named at `launch-before-after.md:3` goes stale whatever item 4 does; a rerun would mix two changes into one record and needs a write path the tool does not have (it prints, and `per_claim.generate` overwrites another file, `:17`). Its test uses integer fixtures and stays green.
7. **INV-032: document as a scoped guarantee plus named residual R-step1; no new `steps-check` rule.** The issue's "Done when" for item 2 asks that "a step of the claim derives `spec-route:` from the new complexity word"; `_raise_route` is that step, so the issue is met. A step-1 rule cannot live in `check_next_steps` as it stands: it is pure over one text plus stage and level (`stage_steps.py:121`), and `steps-check` reads one file (`cli.py:298-312`). Tying step 1 to the route needs a new `--summary` option, a second read, a new closed reason in `REASONS`, a summary-route parser in `issue_pipeline` (none exists today), new pins and an edit of the Wave 5 step 4b text in `SK/refs/claim.md`. That is a second feature in another package, against the one-pull-request, bounded-diff rule of the seed brief (`seed-brief.md:44`). Exact scope text in amendment 6; follow-up candidate filed in the residuals.
8. **INV-033: ACCEPT.** Same scope sentence (amendment 6).
9. **INV-034: MODIFY.** Keep the test, call it a format test, and state what it does not prove (amendment 7).
10. **INV-001: ACCEPT (wording).** Replace "the raised line is the record" with amendment 8, first sentence.
11. **INV-005: REJECT as a fix; named residual R-reclaim-window.** The window exists before this change and comes from `discover.py:172-175`, not from the raise.
12. **INV-006: ACCEPT.** End the pattern with `[ \t\r]*$`; checked in memory: `"- spec-route: design — r\r\n"` gives value `design — r`, word `design`, one match; LF inputs unchanged. Test in amendment 10.
13. **INV-013: REJECT as a fix; named residual R-u2028.** Worker text only, and no code reads the route line by `splitlines()`.
14. **INV-016: REJECT as a fix; named residual R-zero.** Unreachable with the shipped table (smallest p50 0.400556). It fails closed: a `0 hours` line is unreadable to the launch rule, which gives `worktree` (`SK/refs/claim.md:107`).
15. **INV-021: ACCEPT as named residual R-no-complexity-line.** It fails closed (level `worktree`; the route floor treats the complexity as unreadable).
16. **INV-023: ACCEPT.** One spec sentence (amendment 8, second sentence).
17. **INV-036: REJECT as a fix; named residual.** The raised line starts with the fixed text `- spec-route: brainstorm — raised by the estimate:`, and every reader reads the line start.
18. **INV-037: REJECT as a fix; named residual R-stale-copy.** Pre-existing behaviour of `copy_issue_dir` (`orca_worktree.py:501-518`); changing what Wave 7 overwrites is out of scope.

## Amendments to the merged design

1. **Item 3 tests (INV-025).** In `tests/estimate/test_estimate_table.py`, `test_header_has_exactly_the_listed_fields`, replace `:119-121` with (add `import re` if absent):
   ```python
   text = DEFINITIONS.read_text(encoding="utf-8")
   blocks = [b for b in re.findall(r"```json\n(.*?)\n```", text, re.S) if '"estimate_constants"' in b]
   assert len(blocks) == 1
   owner = json.loads(blocks[0])["estimate_constants"]
   for key in ("primary_idle_s", "clock_end", "range_quantiles"):
       assert header["policies"][key] == owner[key]
   ```
   The test parses the block on its own and never calls the new `ET` helper, so it is not circular. Add this test to the item 3 test list of the spec.
2. **Item 4 tests (INV-040).** Rename `test_phase_3_with_a_non_integer_p50_prints_a_plain_decimal` to `test_phase_3_with_a_non_integer_p50_prints_two_decimals` and change `:1351-1354` to `assert _line(env.summary.read_text(), "Effort estimate") == "- Effort estimate: 4.28 hours"`. Add it to the item 4 test list beside `:806-809`.
3. **Item 5 paragraph (INV-017).** The paragraph at the end of the Phases section of `SK/refs/estimate.md` is exactly: "The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. The launch level rule of `refs/claim.md` reads them only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16, so these hours change a launch level only in that case." The sentence "today only complex classes reach the floor, so the 16-hour launch check changes no level" is dropped from the spec.
4. **Item 3 acceptance (INV-026).** Replace the `jq` acceptance with, pasted in the pull request:
   ```bash
   T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
   BASE=$(git merge-base HEAD origin/integration)
   F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
   diff <(git show "$BASE:$T" | jq -S "$F") <(jq -S "$F" "$T") && echo NO_OTHER_CHANGE
   jq -c '.header.policies | {primary_idle_s, clock_end, range_quantiles}' "$T"
   ```
   Pass: `NO_OTHER_CHANGE`, then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`.
5. **Item 2 and item 4 text (INV-029).** In the item 2 section replace "`_headline` and its outside caller (`.dev/estimation/tools/launch_before_after.py:132`) untouched" with: "Item 2 does not touch `_headline`. Item 4 changes only its class-p50 branch (`LK:1484`), which also changes the hours its outside caller `.dev/estimation/tools/launch_before_after.py:132` prints (at most two decimals); that tool and its test do not change and are not rerun." Add to the item 4 file list `.dev/estimation/evidence/launch-before-after.md`, with this note inserted as a new paragraph after its first paragraph: "Dated record: these rows were computed before issue 1183, with the table whose sha256 is named above and with unrounded class p50 hours. After issue 1183 the table has a new sha256 (its header holds the owner policy values) and the lookup prints a class p50 with at most two decimals, rounded half up. No launch level or chain row in this file changes, because the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun."
6. **Item 2 scope (INV-032, INV-033).** Add to the item 2 section: "Scope of the guarantee: the raise fixes the input that a `--stage spec` claim (at any level) and the level-`none` Spec brief read. Two links stay model readings with no code check: the Wave 5 step that writes step 1 of `next-steps.md` from the route line (`refs/claim.md`, Wave 5 step 2; `steps-check` accepts `/sc:design` alone for `spec`), and the coordinator's choice of the Spec brief row. A claim without `--stage` does not read the route line: a complex feature reaches brainstorm through the existing route floor, and a complex bug is covered by neither."
7. **Item 2 last new test (INV-034).** Replace "a consumer test that feeds a raised summary with a hostile reason into `brief.build`" with: "A format test of the raised line, not consumer coverage: `apply` in phase 3 on a summary whose route line is `- spec-route: design — has spec-route: design, a \1 and \g<word>`; assert the route line starts with `- spec-route: brainstorm — raised by the estimate: ` and appears once; read the first word after `- spec-route:` with the test's own rule; assert it is `brainstorm`, is in `brief.ROUTES`, and that `brief.build(1183, "spec", route=word)` returns without `BriefRefused`. It proves the line's form and that its word is one the brief accepts; it does not prove that the coordinator, a model, reads it."
8. **Records and strictness (INV-001, INV-023).** Replace "the raised summary line itself is the record" with: "The raised line is the only mark of the raise, in this run's summary; it is not durable: `result.json` does not record it, and a re-claim rewrites the summary and raises again." Add to item 3: "The build is stricter than the claim on purpose: a constants block missing one of the three keys refuses the build, while a claim reads a missing key as not set."
9. **Residual list (INV-005, -009, -013, -016, -021, -032, -033, -034, -036, -037).** Append the ten added residuals of the next section to the spec's residual list, each with its one-line text as written there.
10. **Regex and CRLF test (INV-006).** `_ROUTE_LINE` becomes `^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$` (MULTILINE). Pure-function test: `out = _raise_route("- spec-route: design — r\r\n", "complex")`; assert `out.endswith("(the worker wrote: design — r)\n")` and `"\r" not in out`.

## Residuals I accept

The four of the consensus stay (R-failed-job, R-dup, R-16h, R-templates). Added:

- **R-step1 (INV-032):** no code checks that step 1 of a `--stage spec` `next-steps.md` is `/sc:brainstorm` when the summary is raised; a model writes it. Follow-up candidate: an optional `--summary` input to `steps-check` that refuses `/sc:design` first on a raised or `brainstorm` route. Accepted because the issue's "Done when" is met by the raise, and the check is a second feature in another package.
- **R-bug-no-stage (INV-033):** a complex bug claimed without `--stage` reads no route line and gets no route floor; its chain comes from `/sc:recommend` and the `Bug, complex` row, which starts at `/sc:troubleshoot`.
- **R-unmatched (INV-009):** an indented, spaced or bold route line is not raised, though a model may read `design` from it. The template and its two pins fix the form.
- **R-u2028 (INV-013):** a worker line holding U+2028 is one line to the regex and two to `splitlines()`; no code reader exists.
- **R-zero (INV-016):** a class p50 under 0.005 hours would print `0 hours`; not reachable with the shipped table, and the launch rule then fails closed to `worktree`.
- **R-no-complexity-line (INV-021):** with no `- Complexity:` line, a complex estimate does not raise the route; the launch rule and the route floor fail closed.
- **R-reclaim-window (INV-005):** on a re-claim in the same checkout, an old `next-steps.md` can mark the claim ready before Step 4b raises the route; pre-existing.
- **R-quoted-route (INV-036):** the copied old value can contain the text `spec-route: design`; the raised line still starts with `- spec-route: brainstorm`.
- **R-stale-copy (INV-037):** Wave 7 can keep an older, unraised `issue-summary.md` in a reused worktree; pre-existing.
- **R-coordinator-read (INV-034):** the level-`none` coordinator's reading of the route word is a model step; the format test does not cover it.
