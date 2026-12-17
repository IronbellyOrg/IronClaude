# Spec: Issue 1183 follow-ups, smallest safe change set (refactorer variant)

Persona: refactorer. Focus: pay down the debt the switch left (a derived line nobody re-derives, a header that disagrees with the values used, a headline that disagrees with its basis line) with the fewest moving parts, one writer per fact, and no new abstraction.

Path convention: `<pkg>` stands for the Python package folder under `src/` of this repository, and `<cli>` for the console script of that package. `<skill>` is `<pkg>/skills/sc-issue-protocol`. Every line number below was read on 2026-12-04 in the worktree of branch `ironbelly/issue-1183` (based on origin/integration at 94f406cbd).

## Scope and non-goals

In scope: the seven items of issue 1183, in one pull request against `integration`.

Non-goals (each named so a reviewer can see it was left out on purpose):

- No new module, class, option, CLI flag or output field. Item 2 adds one regex constant and about ten lines inside the existing `_headline` of `estimate_lookup.py`; item 3 reuses the fenced-block finder already in `estimate_table.py`; item 4 reuses the existing `_show`.
- No change to the worker's own `spec-route:` rule (`<skill>/refs/claim.md:61`), to `templates/issue-summary.md:10`, to `templates/launch-prompt.md:59`, to `<pkg>/cli/issue_pipeline/brief.py` or to `<pkg>/cli/issue_pipeline/route_floor.py`. They read the line; once the line is right they are right.
- No read-time derivation of the route in the consumers (three readers would each need the rule; that is the two-places-to-keep-in-sync shape the seed warns about).
- No downgrade of a route (`brainstorm` never becomes `design`): see FR-005.
- No change to the definitions-hash rule (`<pkg>/cli/estimate/estimate_table.py:15-22`, `estimate_table.py:50-69`).
- No regeneration of the dataset snapshot and no rerun of the refused rebuild (item 6). The reference table is regenerated from the existing tracked snapshot `941292874988` only because FR-003 and FR-009 change the prose of `refs/estimate.md` (see FR-007).
- No rerun of `.dev/estimation/tools/launch_before_after.py`; `launch-before-after.md` is a point-in-time record and keeps its figures.
- No posting to GitHub by the worker (item 1 text is handed to the coordinator, FR-001).
- No edit to any file under the dot-folder copies that `make sync-dev` writes; they are regenerated, never staged.

## Decisions

FR-001 (item 1). The worker writes the exact comment of section "Item 1 text" to `.dev/issues/1183/issue-721-comment.md` and names that path in its result for the coordinator; the coordinator posts it with `gh issue comment 721 --repo <R> --body-file <that path>`, where `<R>` is the fork named by the `origin` remote (as in `refs/claim.md:3`), never the upstream. The worker posts nothing. Rationale: only the coordinator writes to issues (seed brief, Constraints); a file keeps the text byte-exact across the handoff. Check: the file exists, its body equals the section below, and `grep -ci 'waits for shadow data' <file>` prints a count of at least 1 (it names the statement it corrects).

FR-002 [OWNER] (item 2, the route). In `<skill>/scripts/estimate_lookup.py`, function `_headline` (`estimate_lookup.py:1470-1501`): right after the `Complexity:` line is written (`:1493-1495`), when `word_done` is true and `new_word == "complex"`, rewrite the one `- spec-route:` line to `brainstorm` unless its first word is already `brainstorm`. The lookup script becomes the single writer that keeps the derived line in step with its source, in the same `apply` call that changes the source. Recommended default: derive (the issue's "Done when" also allows the owner to keep it as is). Rationale: `templates/issue-summary.md:10` and `refs/claim.md:61` already say "always for Complex"; the only defect is that the line goes stale when `apply` rewrites `Complexity:` (`estimate_lookup.py:1494`). Exact behaviour in section "Item 2 design in detail".

FR-003 (item 2, the definitions text). In `<skill>/refs/estimate.md` replace three statements that become false: the last sentence of `:33` ("The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it."), the Phase 2 and Phase 3 cells of the `- spec-route:` row at `:40`, and the sentence "The `spec-route:` line stays as the accuracy worker wrote it." in `:63`. Exact replacement text in section "Item 2 design in detail". Check: `grep -c 'no step derives it\|stays as the accuracy worker wrote it' <skill>/refs/estimate.md` prints 0.

FR-004 (item 2, the other texts that state the old rule). Replace "`spec-route:` stays as the worker wrote it" in `<skill>/refs/claim.md:64` (Step 4b) and "(`spec-route:` stays as the worker wrote it)" in `<skill>/SKILL.md:104`; replace "No code judges it" in `docs/designs/issue-watcher-status-pipelines.md:77`; add one sentence about the route to the Phases paragraph of the module docstring of `estimate_lookup.py` (`:247-262`). `refs/claim.md:82` (failure rule f: a failed job "leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone") and `refs/claim.md:86` ("the `spec-route` rule ... do not change", meaning the worker's rule) stay as they are, because both remain true.

FR-005 [OWNER] (item 2, direction and form). The script only raises a route, never lowers it: a not-complex result (`simple` or `medium`) leaves the `spec-route:` line byte-equal, whatever it says. A raised line is overwritten, not flagged, and keeps the worker's text as an audit trail inside the new reason. Recommended default: raise only, overwrite with the old text kept. Rationale: `design` needs "a stated acceptance criterion" (`refs/claim.md:61`), a judgment the script does not make; `brainstorm` hands off to `/sc:design` (`templates/issue-summary.md:10`), so it is the safe superset of `design`, and a wrong `brainstorm` costs one extra step while a wrong `design` skips a step the rule requires. Overwriting (rather than adding a flag line) keeps every reader unchanged, because `brief.py:173-176` and `templates/launch-prompt.md:59` read the route word only.

FR-006 (item 3, the header). In `<pkg>/cli/estimate/estimate_table.py`, function `build` (`:78-129`): read the text of `definitions` once, and fill `header.policies.primary_idle_s`, `clock_end` and `range_quantiles` from the `estimate_constants` object of its fenced constants block, instead of `None`, `None` and `policy["range_quantiles"]["illustration"]` (`:122-124`). Reuse the block finder of `definitions_hash` (`:50-69`) by splitting its block-locating loop into one private helper that both functions call; `definitions_hash` keeps its exact output. `gap_rule` and `idle_thresholds_s` (`:120-121`) do not change. Update the module docstring (`:6-13`) with one sentence: the three policy values are the owner values of the constants block at build time. Rationale: design section 3.2 (`.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md:76-86`) says these header fields are values the owner sets; the lookup reads the same block (`estimate_lookup.py:1414`, `owner_values`), so after this change the header states the values claims use. Declined alternative: delete the three keys. It would contradict design 3.2 and the plan's M4 field list (`.dev/estimation/evidence/estimator-plan-source.md:74`) and change `POLICY_FIELDS` (`tests/estimate/test_estimate_table.py:36-42`).

FR-007 (items 2, 3 and 5, the table rebuild). Because FR-003 and FR-009 change the prose of `refs/estimate.md`, its definitions hash changes, and `check_table` refuses the shipped table with `definitions changed since table 2026-11-30` (`estimate_lookup.py:973-976`): every claim would fall back to the breakdown `Total:`. The same commit therefore regenerates `<skill>/data/estimate-table.json`, after every edit to `refs/estimate.md` is final, with `uv run <cli> estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median` from the repository root. The snapshot is tracked, its `dataset.jsonl` hashes to the shipped header's `dataset_sha256` `816b7158...`, and its manifest records the shipped `registry_sha256` `51e25c5a...` (both checked 2026-12-04). Keeping the shipped `source_commit` keeps every `Estimate basis:` line byte-equal (it prints `snapshot 2026-11-30 bc5a7a4`, `estimate_lookup.py:1267`). Acceptance: `jq -S .families` of the new file equals `jq -S .families` of `git show HEAD:<skill>/data/estimate-table.json`; the only header differences are `definitions_sha256` and the three policy values of FR-006.

FR-008 (item 4, the headline). In `_headline`, `estimate_lookup.py:1484`, write the class p50 with `_show` (`:765-769`, two decimals, half up, trailing zeros dropped) instead of `format_decimal` (`:317-319`). The `total` source (`:1477`) keeps `format_decimal`, because the phase 2 and fallback headline must equal the breakdown `Total:` exactly (`refs/estimate.md:39`, `:59`). The `hours` value of the `headline` output dict is the same rounded string. Rationale: the headline then equals the `p50` the basis line prints (`_class_basis`, `:1280`), which is the invariant a reader checks; two decimals match the existing basis practice, so no new helper and no new precision choice. Check: for the shipped pooled complex class the headline reads `- Effort estimate: 5.08 hours`, and for every class the headline hours appear verbatim as `p50 <hours>` in the basis.

FR-009 [OWNER] (item 5, working hours). Add one paragraph to `<skill>/refs/estimate.md`, at the end of section Phases (after `:63`), with the text in section "Item 2 design in detail", subsection "Text for refs/estimate.md". Do not relabel the headline: its form `- Effort estimate: <number> hours` is fixed (`refs/estimate.md:44`) and parsed by the launch level rule (`refs/claim.md:107`) and by tests (`test_issue_estimate_apply.py:1237-1239`). Recommended default: document only. Rationale: the figures are correct for the time basis the owner set (`refs/estimate.md:21-29`); the defect is that nothing tells a reader which quantity they are. The paragraph carries no figures, so it does not go stale when the table is rebuilt.

FR-010 [OWNER] (item 6, the refused rebuild). Leave as is by decision: no investigation, no change to `rebuild.py` behaviour and nothing added to `refs/estimate.md` (a repository-specific dataset event does not belong in an installed definitions file). Append one section `## Decision` to `.dev/estimation/evidence/dataset-rebuild-20261203.md` stating: the cause cannot be established, because the earlier content of the git-ignored `survey-local.json` was never stored (`:33`); snapshot `941292874988` is the dataset of record; the refusal is the hash guard working as designed (`rebuild.py:145-166`); and the owner's answer with its date, written only once the owner gives it. Recommended default: leave as is. Rationale: a bounded investigation has no input to examine; the fresh build already showed 0 changed public records (`dataset-rebuild-20261203.md:135`).

FR-011 (item 7a, docstring). In the module docstring of `estimate_lookup.py`, Phases paragraph (`:254-262`), name both fallback cases: change "else (no level reaches it) to the Total" to "else (no level reaches the floor, or the table header's `adopted_arm` is null) to the Total", and add that the class p50 is written with two decimals, as in the basis line (FR-008).

FR-012 (item 7b, the lost assertion). Add one test to `tests/skills/test_issue_estimate_record.py` that asserts `record["overhead"] is None` (and `result["overhead"] is None`) for a phase 3 run whose class is thin, and for a run whose `validated.json` is not valid. Details in section Tests.

FR-013 (item 7c, rebuild docstring). Rewrite the module docstring of `<pkg>/cli/estimate/rebuild.py` (`:1-11`): replace the stale run line (`uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>`, `:3`) with `uv run <cli> estimate rebuild <first snapshot id> [--rescan-transcripts]`, and add two sentences: with `--rescan-transcripts` the session transcripts are scanned again and only the interval hash may differ from the first snapshot; every other input hash must equal the first snapshot's, else the rebuild stops with `RebuildError` and publishes nothing (as the function docstring says at `:97-102`).

FR-014 (item 7d, band evidence command). In `.dev/estimation/evidence/band-simple-medium.md`, section Reproduction (`:22-24`), replace "run from the repository root with `uv run python -I`" with a literal command line: save the block as `/tmp/band_simple_medium.py`, then run `uv run python -I /tmp/band_simple_medium.py` from the repository root. The code block and its pasted output stay byte-equal.

FR-015 (item 7e, stale path). In `.dev/estimation/evidence/dataset-rebuild-20261203.md:47` change `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` to `.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` (the file exists there; the `to-do` package no longer exists, checked 2026-12-04). Make the same change in the quote of that paragraph at `.dev/estimation/evidence/launch-before-after.md:154`, so the quote still equals its source. Check: `grep -rn 'to-do/TASK-WF-finishIssue721Th-20261203-205450' .dev/estimation` prints nothing.

FR-016 (all, sync). After the edits run `make sync-dev` and `make verify-sync`; stage only the `src/`, `docs/`, `tests/` and `.dev/estimation/` files of section "Files touched", never a sync-dev copy and never `.dev/issues/`.

## Item 2 design in detail

### Where the derivation lives

One place: `_headline` in `<skill>/scripts/estimate_lookup.py`, the function that already rewrites `Complexity:` (`:1487-1495`). The claim step (`refs/claim.md` Step 4b) computes nothing; its text only describes what `apply` does. Why one writer: the stale line exists because the source (`Complexity:`) is rewritten by `apply` while the derived line (`spec-route:`) is written once, earlier, by the accuracy worker. Updating both in the same `apply` call is the single-sync-point shape; moving the rule into the three readers (`templates/launch-prompt.md:59`, `brief.py:173-176`, the Wave 5 step 2 text at `refs/claim.md:103`) would copy it three times, into an agent-read template, the coordinator's code and a ref.

### Mapping (complexity word written by `apply`, worker's route word, result)

| `Complexity:` after `apply` | First word of the `spec-route:` value | Result |
|---|---|---|
| `complex`, written by `apply` in this call | `design` | rewritten to `brainstorm` (new line below) |
| `complex`, written by `apply` in this call | `brainstorm` | byte-equal |
| `complex`, written by `apply` in this call | anything else, or empty | rewritten to `brainstorm` |
| `simple` or `medium`, written by `apply` | any | byte-equal (FR-005: never lowered) |
| not written: phase 1 (`:1474-1475`), word null, band null with a not-complex word (`:1490`), or no `- Complexity:` line (`_set_line` returns false, `:1317-1318`) | any | byte-equal |
| estimate job failed or unusable breakdown (`_apply` returns at `:1544-1548`, before `_headline`) | any | byte-equal (failure rule f, `refs/claim.md:82`, stays true) |
| summary refused for two `Complexity:` or two `Effort estimate:` lines (`_refusal`, `:1347-1355`) | any | byte-equal (nothing is written) |
| zero or two `- spec-route:` lines | n/a | byte-equal (same count rule as `_set_line`, `:1317`) |

The "first word" is the value after `- spec-route:` and any spaces or tabs, matched with `brainstorm(?![A-Za-z0-9_-])` at its start, so `brainstorm — reason` and `brainstorm - reason` both count as already raised.

### The new line

```text
- spec-route: brainstorm — set by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <old value>)
```

`<old value>` is the old line with the leading `- spec-route:` and the surrounding spaces and tabs removed, copied verbatim (it is the accuracy worker's own text, already in the file). The line keeps the template's `<route> — <reason>` shape (`templates/issue-summary.md:10`), so every reader that takes the first word after `spec-route:` reads `brainstorm`. A second `apply` run sees `brainstorm` and leaves the line, so the existing idempotence test (`tests/skills/test_issue_estimate_claim_wiring.py:551-560`) keeps passing and the worker's text is never nested twice.

### The worker's reason text

Kept, inside `(the worker wrote: ...)`. It is a point-in-time judgment; overwriting the route word fixes the routing, and keeping the text shows a reviewer why the worker had chosen `design`.

### Output and record

No new output key. The `headline` dict (`:1496-1500`) keeps exactly `source`, `hours` and `complexity`, so the equality assertions on it (`tests/skills/test_issue_estimate_apply.py:1232-1236`, `:1306-1310`, `:1559-1563`; `tests/skills/test_issue_estimate_claim_wiring.py:490-494`) need no change for item 2. `_headline_lines` (`:1586-1600`) and the shadow record do not gain a route field (non-goal; the summary file holds the line).

### Effect on `--stage spec` versus no-stage claims

- `--stage spec` (the watcher's per-Status claim): Wave 5 step 2 picks `/sc:brainstorm` then `/sc:design`, or `/sc:design` alone, by this line (`refs/claim.md:103`), and the route floor does not run for a `--stage` claim (`refs/claim.md:104`). The line is the only guard there. Before: worker `design` plus estimate `complex` gave `/sc:design` alone. After: `/sc:brainstorm` then `/sc:design`. At a governed level the launched agent reads the same line through the spec block of the launch prompt (`templates/launch-prompt.md:59`); at level `none` the coordinator passes the route word to `brief.build` (`brief.py:173-176`).
- No `--stage`: `/sc:recommend` picks the chain, and the route floor already forces `/sc:brainstorm` before `/sc:design` for a feature whose summary says medium or complex (`route_floor.py:198-203`), reading the `Complexity:` line that `apply` wrote. FR-002 makes the route line agree with that input. It also covers what the floor does not: a bug of any complexity (`route_floor.py:201-203` exempts bugs) whose chain lands on stage `spec` and whose brief is built from the line.
- Launch level, chain rows and `Stage:` words do not change: none of them reads `spec-route:`.

### Text for `<skill>/refs/estimate.md`

- `:33`, last sentence, becomes: "The `spec-route:` line depends on complexity: when the lookup script sets `Complexity:` to `complex`, it also sets `spec-route:` to `brainstorm`, unless the line already says `brainstorm`, and keeps the worker's words in the reason; it never writes `design` and leaves the line alone in every other case."
- `:40`, the row becomes: `` | `- spec-route:` | accuracy worker | accuracy worker; the lookup script sets `brainstorm` when it writes `Complexity: complex` | same | ``
- `:63`, the sentence "The `spec-route:` line stays as the accuracy worker wrote it." becomes: "When the script sets the `Complexity:` line to `complex`, it sets the `spec-route:` line to `brainstorm` as described under Summary lines; otherwise that line stays as the accuracy worker wrote it."
- New paragraph at the end of section Phases (FR-009): "The hours of the headline line are working time as defined under time basis: active time at the idle threshold T, with nothing added while the allowance is 0. They are not a planning size and not elapsed time, so a class p50 is often much smaller than the hours a person would plan for the same issue; read it as the typical working time of past issues of that class. Of the claim's rules only the launch level rule of `refs/claim.md` reads these hours, and only for a simple or medium feature; a complex feature is `worktree` at any hours, and the simple versus medium band is applied to the breakdown `Total:`, never to the headline."

### Text for the other files

- `refs/claim.md:64`: "; `spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value" becomes "; when it writes `Complexity: complex` it also sets `spec-route:` to `brainstorm` (unless the line already says `brainstorm`; it never writes `design`), and a line the estimate cannot set keeps the worker's rubric value".
- `SKILL.md:104`: "(`spec-route:` stays as the worker wrote it)" becomes "(and `spec-route:` to `brainstorm` when the word is `complex`)".
- `docs/designs/issue-watcher-status-pipelines.md:77`: "No code judges it and no issue text reaches the brief." becomes "The only code that changes it is the claim's lookup script, which sets `brainstorm` when the estimate makes the issue complex and never sets `design`; no issue text reaches the brief."
- `estimate_lookup.py` module docstring, Phases paragraph (`:247-262`), one added sentence: "When the Complexity line is set to `complex`, the one `- spec-route:` line is set to `brainstorm` unless it already says so, with the worker's text kept in the reason; a not-complex word never changes it."

### Existing tests and docs that must change, and how

| File:line | Today | Change |
|---|---|---|
| `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | needle ends "`Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new Step 4b text up to "`spec-route:` to `brainstorm`"; comment says apply raises the route |
| `tests/skills/test_issue_estimate_claim_wiring.py:520-528` | outside the block only the two headline lines change; `spec-route` equal before and after | `expected` also replaces the `spec-route` line (fixture `:296`, `design — it states an acceptance criterion`) with the new `brainstorm` line; the loop at `:527` checks `Type` only; add an assertion that the new line ends with `(the worker wrote: design — it states an acceptance criterion)` |
| `tests/skills/test_issue_estimate_apply.py:1242` | `count("- spec-route:") == 1  # never the lookup script's line` | keep the count; comment becomes "one line, raised in place"; add `_line(text, "spec-route").startswith("- spec-route: brainstorm — ")` (fixture `SUMMARY`, `:92`, says `design - a reason`) |
| `tests/issue_pipeline/test_brief.py:103-104` | name says the route is "not decided by code" | rename to `test_the_spec_judgment_is_recorded_in_issue_summary_and_code_only_raises_it` and update the docstring; the six assertions stay (they still hold) |
| `tests/skills/test_issue_estimate_claim_wiring.py:595-596` | failure leaves the three lines | unchanged: it is the regression check for the failure row of the mapping |
| `refs/estimate.md:33`, `:40`, `:63`; `refs/claim.md:64`; `SKILL.md:104`; `docs/designs/issue-watcher-status-pipelines.md:77`; `estimate_lookup.py:247-262` | state the old rule | text above |

## Tests

All tests use the existing fixture builders (`_write_env`, `_fig`, `_entry`, `_summary_with_type`, `_with_pieces`, `_line`) of `tests/skills/test_issue_estimate_apply.py` and `tests/skills/test_issue_estimate_record.py`; no new fixture file. Run with `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_claim_wiring.py tests/estimate/test_estimate_table.py tests/issue_pipeline/test_brief.py -v`, then `make test`.

### Item 2 (new, in `tests/skills/test_issue_estimate_apply.py`, section "phases 2 and 3")

- T-01 `test_a_complex_word_raises_a_design_route_to_brainstorm_and_keeps_the_worker_text`, parametrized on phase 2 and 3, default word `complex`, fixture `SUMMARY` (`:86-97`, route `design - a reason`). Asserts `_line(text, "spec-route") == "- spec-route: brainstorm — set by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: design - a reason)"` and `text.count("- spec-route:") == 1`. Fails if the derivation is missing, if it drops the worker's text, or if it adds a second line.
- T-02 `test_a_complex_word_leaves_a_brainstorm_route_byte_equal`: `SUMMARY` with the route `brainstorm - a reason`; asserts the line is unchanged. Fails if the script rewrites lines that are already right (which would break idempotence and nest the worker text).
- T-03 `test_a_not_complex_word_never_changes_the_route`, parametrized on band 7 (gives `simple`) and band 1 (gives `medium`) with `word="not-complex"`, and on the routes `design - a reason` and `brainstorm - a reason`; asserts the route line is byte-equal and the Complexity line did change. Fails if a downgrade or any not-complex rewrite is added (FR-005).
- T-04 `test_phase_1_never_changes_the_route`: phase override 1, word `complex`; asserts the route line is byte-equal. Fails if the rule runs outside the phases that rewrite `Complexity:`.
- T-05 `test_the_route_is_left_alone_without_exactly_one_route_line`: one summary with no `- spec-route:` line (asserts none is added and `status` is `ok`), one with two (asserts both are byte-equal and `Complexity:` is still rewritten). Fails if the rule adds a line or edits an ambiguous summary.
- T-06 `test_a_raised_route_is_stable_on_a_second_run`: two `apply` runs on the same env (without `out`); asserts equal bytes after both and `text.count("(the worker wrote:") == 1`. Fails if the rewrite is not idempotent.

### Item 2 (changed)

- `tests/skills/test_issue_estimate_claim_wiring.py:111-121`: the needle is the new Step 4b text (section "Text for the other files"); add `assert "`spec-route:` stays as the worker wrote it" not in wave4`. Fails if the claim text drifts back.
- Same file, the end-to-end test at `:520-528`: `expected` also replaces `_line(before, "spec-route")` with the new `brainstorm` line built from the fixture value `design — it states an acceptance criterion`; the loop keeps `Type` only. Fails if `apply` stops raising the route on the real template.
- Same file, new assertions in the Step 4b test: `<skill>/refs/estimate.md` contains neither "no step derives it" nor "stays as the accuracy worker wrote it.", and contains "the lookup script sets `brainstorm` when it writes `Complexity: complex`". Fails if the ownership table goes stale again.
- `tests/skills/test_issue_estimate_apply.py:1242`: as in the table of section "Item 2 design in detail".
- `tests/issue_pipeline/test_brief.py:103-112`: rename and docstring only.
- Kept unchanged and relied on: `test_issue_estimate_claim_wiring.py:595-596` (failure leaves the route), `:202`, `:207`, `:212` (one route line in the template, at line 10), `:551-560` (idempotence).

### Item 3

- Changed, `tests/estimate/test_estimate_table.py:119-121`: replace the three `None` and illustration assertions with: the test parses the fenced `estimate_constants` JSON of `DEFINITIONS` itself (`json.loads` of the block text) and asserts `header["policies"]["primary_idle_s"]`, `["clock_end"]` and `["range_quantiles"]` equal its `primary_idle_s`, `clock_end` and `range_quantiles`, and, as a literal check of today's file, `900`, `"merge"` and `["p25", "p75"]`. Fails if the build goes back to hardcoded values.
- New, same file, `test_header_policies_follow_the_constants_block_of_the_definitions_file` (`@needs_snapshot`): copy `DEFINITIONS` to `tmp_path` with `primary_idle_s` 300 and `clock_end` `"close"` in the block, run `et.run(SNAPSHOT, COMMIT, out, copy)`; assert the header shows 300 and `close`, and that its `definitions_sha256` equals that of the unchanged file. Fails if the build reads values from anywhere but the block, or if FR-006's refactor changes `definitions_hash`.
- Unchanged and relied on: `test_constants_block_changes_leave_the_definitions_hash_unchanged` and `test_definitions_hash_rule_on_a_small_text` (`test_estimate_table.py:182-200`) pin the hash rule through the helper split.
- New, `tests/skills/test_issue_estimate_apply.py`, next to `:593-596`: `test_shipped_table_header_policies_match_the_shipped_constants`: `el.load_constants(str(_SHIPPED_CONSTANTS))[1]` values of `primary_idle_s`, `clock_end` and `range_quantiles` equal the shipped header's `policies` values. Runs without the snapshot. Fails when someone edits an owner value without rebuilding the table (see Risks R2).

### FR-007 (table rebuild)

- Relied on, unchanged: `tests/skills/test_issue_estimate_apply.py:593-596` (`test_shipped_table_hashes_match_the_shipped_definitions`) and `tests/estimate/test_estimate_table.py:224-230`. Both fail if `refs/estimate.md` prose changes without the rebuild.
- One-time acceptance check, run by the implementer and pasted into the PR body (not a test, because it compares against the previous commit): `diff <(jq -S .families <skill>/data/estimate-table.json) <(git show HEAD:<skill>/data/estimate-table.json | jq -S .families)` prints nothing.

### Item 4

- New, `tests/skills/test_issue_estimate_apply.py`: `test_the_class_p50_headline_is_rounded_like_the_basis_line`, parametrized on class p50 values `5.079722` -> `5.08`, `6.736667` -> `6.74`, `2.005` -> `2.01`, `6` -> `6`, `4.5` -> `4.5`, phase 3 with `adopted_arm="arm-a"`. Asserts the headline line `- Effort estimate: <expected> hours`, `result["headline"]["hours"] == <expected>`, and `f"p50 {expected}" in result["basis"]`. Fails if the headline is printed unrounded, rounded another way, or disagrees with the basis.
- New, same file: `test_a_total_headline_is_never_rounded`: phase 3, thin class (`_summary_with_type("Feature")` as at `:1327-1330`), pieces summing to `7.125` via `_with_pieces`; asserts `- Effort estimate: 7.125 hours` and `- Total: 7.125 hours`. Fails if FR-008 also rounds the `Total:` path, which must equal `Total:` exactly.
- Changed, same file, `:806-809`: compute the expected value independently, `format(Decimal(str(p50)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP).normalize(), "f")`, instead of `el.format_decimal(...)`, and add `assert f"p50 {expected}" in basis`. Fails against the shipped table if the headline and basis drift apart.
- Unchanged: `:1304-1310` (`"6"`) and `:1557-1563` (`"4.5"`) already hold two decimals or fewer.

### Item 7

- New, `tests/skills/test_issue_estimate_record.py`: `test_the_record_has_no_overhead_when_no_class_figure_is_used`, two cases. Case A: phase 3, `adopted_arm="arm-a"`, a thin class (summary type `Feature`, as at `test_issue_estimate_apply.py:1327-1330`); asserts `record["overhead"] is None`, `result["overhead"] is None` and `record["working_time"] is None`. Case B: `env.validated` holds `{"valid": false, "pieces": [], "total": null, "cause": "x"}`; asserts `record["overhead"] is None`. Fails if overhead figures leak into a record that used no class figure (the assertion the review noted as lost).
- Items 7a, 7c, 7d and 7e are text-only; FR-015 has its grep check; no test.

## Item 1 text

The worker writes the block below, without the fence lines, to `.dev/issues/1183/issue-721-comment.md` (FR-001). The coordinator posts it on issue 721 (closed; a comment on a closed issue is allowed and does not reopen it). Every fact in it is read from `<skill>/refs/estimate.md:63` and `:73-101` and `.dev/estimation/evidence/estimator-status.md:39`.

```markdown
**The owner's decision of 3 Dec 2026 (recorded here for the record; follow-up issue #1183, item 1)**

The closeout comment of 1 Dec 2026, after pull request #982, says the switch to the evidence-based estimate waits for shadow data. That no longer holds. On 3 Dec 2026 the owner decided:

- No earlier estimator exists, so the class figure has nothing to beat. The acceptance rule of the proposal (its margin, its confusion cap and its minimum coverage) does not apply, and no back-test gate is built.
- Adoption does not wait for prospective shadow records. A claim still computes, records and reports an estimate, and the `estimate collect` command copies the shadow records once claims write them.
- The owner values were set the same day: floor 3, idle threshold 900 s, clock end `merge`, simple versus medium band 4 hours, range p25 to p75, allowance `total_share` 0.

Pull request #1181 shipped this: phase 3 is live, and the effort estimate of a claim is the median of active hours at 900 s of its reference class (exact class, else all types with the same structural word, else the worker's breakdown total).

Where it is written down: `refs/estimate.md` of the sc-issue-protocol skill (section Phases and the constants block) and `.dev/estimation/evidence/estimator-status.md`.
```

## Files touched

Source (staged):

1. `<skill>/scripts/estimate_lookup.py`: `_headline` (FR-002, FR-008), one new module-level regex beside `_COMPLEXITY_LINE` (`:706`), module docstring (FR-004, FR-011).
2. `<skill>/refs/estimate.md`: `:33`, `:40`, `:63`, one new paragraph at the end of Phases (FR-003, FR-009). The constants block does not change.
3. `<skill>/refs/claim.md`: `:64` only (FR-004).
4. `<skill>/SKILL.md`: `:104` only (FR-004).
5. `<skill>/data/estimate-table.json`: regenerated by the command of FR-007, never edited by hand.
6. `<pkg>/cli/estimate/estimate_table.py`: `build`, the block-finder split inside `definitions_hash`, module docstring (FR-006).
7. `<pkg>/cli/estimate/rebuild.py`: module docstring only (FR-013).
8. `docs/designs/issue-watcher-status-pipelines.md`: `:77` only (FR-004).

Evidence (staged):

9. `.dev/estimation/evidence/dataset-rebuild-20261203.md`: `:47` path (FR-015) and a new `## Decision` section (FR-010).
10. `.dev/estimation/evidence/launch-before-after.md`: `:154` path in the quote (FR-015). No figure changes.
11. `.dev/estimation/evidence/band-simple-medium.md`: the Reproduction sentence (FR-014).

Tests (staged):

12. `tests/skills/test_issue_estimate_apply.py`
13. `tests/skills/test_issue_estimate_claim_wiring.py`
14. `tests/skills/test_issue_estimate_record.py`
15. `tests/estimate/test_estimate_table.py`
16. `tests/issue_pipeline/test_brief.py`

Not staged: `.dev/issues/1183/issue-721-comment.md` (FR-001; `.dev/issues/` is never staged, `refs/claim.md:133`), and every copy that `make sync-dev` writes (FR-016). `.dev/tasks/` content that the implement step creates is staged by that step's own rule.

Not touched (named because a reader might expect them): `templates/issue-summary.md`, `templates/launch-prompt.md`, `<pkg>/cli/issue_pipeline/brief.py`, `<pkg>/cli/issue_pipeline/route_floor.py`, `<pkg>/core/WORKER-CONTRACT.md`, `.dev/estimation/evidence/estimator-status.md`, `.dev/estimation/tools/launch_before_after.py`, the snapshot folders under `.dev/estimation/dataset/`.

## Risks and rollback

- R1, definitions hash (highest impact). Any prose edit to `refs/estimate.md` without the FR-007 rebuild makes `check_table` refuse the shipped table (`estimate_lookup.py:973-976`), and every claim silently falls back to the worker's `Total:` with the basis `no table: definitions changed since table 2026-11-30`. Mitigation: the rebuild runs last, after the final edit to `refs/estimate.md`; `test_shipped_table_hashes_match_the_shipped_definitions` (`test_issue_estimate_apply.py:593-596`) and `test_estimate_table.py:224-230` fail otherwise. A late review fix to `refs/estimate.md` needs the rebuild again; the PR checklist says so.
- R2, owner values now also live in the header. After FR-006 and the new header-match test, an owner who edits a value in the constants block must also rerun the FR-007 command, or CI fails. Claims are not affected either way: the lookup reads only the block (`estimate_lookup.py:1414`). This is the price of "the header states the values claims use"; see open question Q3.
- R3, rounding at a boundary. Rounding the class p50 to two decimals can move a value just over 16 hours (below 16.005) to `16`, which turns `worktree` into `full` for a simple or medium feature under the launch level rule (`refs/claim.md:107`). Accepted: the basis line already prints the same `16`, and a class p50 within 0.005 h of 16 is a theoretical case. A class p50 below 0.005 h would print `0`; the smallest complete-coverage working time in the data is 0.40 h (`band-simple-medium.md:11`).
- R4, more brainstorm runs. FR-002 sends to brainstorm every claim where the worker wrote `design` and the estimate says `complex`; each costs one extra `/sc:brainstorm` step. This is the behaviour the existing rule already requires (`refs/claim.md:61`).
- R5, readers that parse the route. Every known reader takes the first word after `spec-route:` (`brief.py:173-176` via the coordinator, `templates/launch-prompt.md:59`); the new line starts with `brainstorm`, so none changes. A reader that expects the line to fit on one short line is not known.
- R6, stale point-in-time evidence. `launch-before-after.md` keeps headline figures like `5.079722` and the old table hash `3ab2b665...` (the shipped table already hashes to `be1c0e68...` today, so that file was already historical). It is not regenerated (non-goal).
- Rollback: one revert of the single commit. The table file and `refs/estimate.md` revert together, so their hashes stay paired; no data migration, no stored state, no shadow record format change.

## Open questions remaining

- Q1 [OWNER], item 2: derive (FR-002, recommended) or keep the worker's line as is. Yes: the lookup script raises `design` to `brainstorm` on a complex result. No: FR-002 to FR-004 and their tests are dropped and `refs/estimate.md:33` gets one sentence saying the line is deliberately not re-derived.
- Q2 [OWNER], item 2 direction: raise only (FR-005, recommended) or also lower `brainstorm` to `design` when the estimate says simple or medium. Lowering would need the "stated acceptance criterion" judgment in code (for example from the criteria block that `issue_criteria.py` appends, `refs/claim.md:86`, which today runs after the worker and its order against Step 4b is not pinned), so it is not in this spec.
- Q3 [OWNER], item 3 coupling: keep the new header-match test (recommended, so the header can never disagree with the block in a shipped commit) or drop it and accept that the header records the values at build time only.
- Q4 [OWNER], item 5: document only (FR-009, recommended) or also change the basis wording; relabelling the headline itself is declined (fixed grammar, `refs/estimate.md:44`).
- Q5 [OWNER], item 6: leave as is with the `## Decision` record (FR-010, recommended), or spend time on it. No input exists to examine, so an investigation can only restate the probable cause at `dataset-rebuild-20261203.md:33`.
- Q6 (not owner, small): a summary with two `- spec-route:` lines is left alone (T-05) rather than refused like two `Complexity:` lines (`estimate_lookup.py:1347-1355`). Refusing would also drop the estimate block for that claim; left out as a separate change if it is ever seen.
