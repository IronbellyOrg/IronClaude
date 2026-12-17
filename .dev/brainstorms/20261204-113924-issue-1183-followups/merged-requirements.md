<!-- Provenance: This document was produced by /sc:adversarial -->
<!-- Base: Variant A (architect persona); incorporated: Variant B (refactorer persona), Variant C (QA persona) -->
<!-- Merge date: 2026-12-04T13:12:48Z -->

# Spec: Issue 1183 follow-ups to the evidence-based claim estimate (merged)

Merged from three variants (architect, refactorer and QA personas) after a three-round debate and an invariant probe. Bias kept from the base: one writer per derived value, no copy of an owner value that claims read, and a small named seam (a pure function) that later work can extend without re-reading prose.

<!-- Source: Base (original, modified) — Change 3: shorthand LK and ET, console script spelled out -->
Path shorthand used throughout (all paths are relative to the repository root of this worktree):

- `PKG/` is the one package folder under `src/` (there is exactly one, checked with `ls src`).
- `SK/` is `PKG/skills/sc-issue-protocol/`.
- `EV/` is `.dev/estimation/evidence/`.
- `<R>` is the origin repository, the fork that `git remote get-url origin` names (the only remote; never the upstream parent).
- `<cli>` is the first console script of `pyproject.toml:71`, `superclaude`, run as `uv run superclaude ...`; commands below spell it out.
- `LK` is `SK/scripts/estimate_lookup.py` (the lookup script); `ET` is `PKG/cli/estimate/estimate_table.py` (the table builder).
- Commands that a person pastes are written with full repository-relative paths (for example `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`); they name the same files as the shorthand.

Every `file:line` below was read on 2026-12-04 in branch `ironbelly/issue-1183` (based on origin/integration at `94f406cbd`).

Line numbers after the rebase: the branch was then moved onto `origin/integration` at `048751421` (it had no commits of its own). On that base `SK/refs/claim.md` has 4 more lines from line 54 on (a new "Wave 3b: prepare" section for `--prepare`), so every `claim.md:N` below is `claim.md:N+4` on the current base (`:61` is now `:65`, `:64` is `:68`, `:82` is `:86`, `:107` is `:111`), and `SK/SKILL.md:104` is now `:107`. Line 111 of `claim.md` (the launch level rule) also gained a clause: with `--prepare` and no `--pipeline` the level is `none`; nothing in this document depends on it except the item 5 sentence, which names it. `tests/skills/test_issue_estimate_claim_wiring.py` changed only after line 714, so its numbers hold. No other cited file differs between the two commits (checked with a diff of file names). The quoted texts did not change, so an implementer locates each place by its quoted text, not by its number.

## Scope and non-goals
<!-- Source: Base (original, modified) — Change 4: NG-3 and NG-9 corrected, NG-10 to NG-12 added -->

In scope: the seven items of issue 1183, as listed in its body ("What was tried", items 1 to 7) and its "Done when" paragraph. One pull request, one coherent diff.

Non-goals (each is a deliberate exclusion, not an oversight):

- NG-1. No change to who writes `Complexity:` or `Effort estimate:`; the phase 3 rules of `SK/refs/estimate.md:63` stay.
- NG-2. No change to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`). The worker keeps writing the line first; only a later raise is added.
- NG-3. No downgrade of `brainstorm` to `design` by code (FR-005).
- NG-4. No change to the fixed grammar of the headline line (`- Effort estimate: <number> hours`, `SK/refs/estimate.md:44`) or of the `Estimate basis:` forms (`SK/refs/estimate.md:46-55`). Item 5 is answered with documentation, not relabelling.
- NG-5. No change to the schema of the shadow record `result.json` (`RECORD_RESULT_KEYS`, `SK/scripts/estimate_lookup.py:720-729`); records are immutable evidence and the collectors read one shape.
- NG-6. No investigation of why the git-ignored `survey-local.json` no longer hashes to the manifest value in this pull request. The owner answered on 2026-12-04 that the cause is to be investigated, as a separately authorized piece of work (the coordinator files and authorizes it); the old content of the file is not stored anywhere (`EV/dataset-rebuild-20261203.md:33`), so that investigation must say what evidence it can use. This pull request only records the decision (FR-011) and leaves the rebuild refusing.
- NG-7. No change to the route floor (`PKG/cli/issue_pipeline/route_floor.py`), the launch level rule (`SK/refs/claim.md:107`) or the worker brief (`PKG/cli/issue_pipeline/brief.py`).
- NG-8. No GitHub write by the implementing worker. Item 1 is delivered as text for the coordinator.
- NG-9. No edit of the dated evidence file `EV/launch-before-after.md` beyond the stale path of FR-017 and the dated-record note of FR-009; it is not rerun (it records the table sha256 of 3 Dec 2026, which stays true as history).
- NG-10. No change to `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`. The vague phrase "followed by `/sc:design` for an issue of high complexity or scope" at `SK/templates/launch-prompt.md:59` is a follow-up (residual R-templates).
- NG-11. No new `steps-check` rule, option or reason code. A summary-aware check of step 1 is a follow-up candidate (Q-7).
- NG-12. No output key, record field or refusal for the route raise: `RESULT_KEYS`, the `headline` dict and `result.json` keep their shape (FR-003).

## Decisions
<!-- Source: Base (original) -->

Each requirement names WHERE (file and section or function) and WHAT changes, and is checked by the test named in `## Tests`. `[OWNER]` marks a choice that belongs to the owner; the text states the recommended default, which the implementation follows unless the owner rules otherwise.

**Owner answers (2026-12-04, given in chat to the coordinator).** Q-1, route direction (FR-005): YES, raise only. Q-3, item 5 (FR-010): YES, document only, keep the headline grammar. Q-4, item 6 (FR-011): NO to the recommended default; the owner asks for a separately authorized investigation of why `survey-local.json` no longer hashes to the value the manifest records, so FR-011 records that decision instead of "no further investigation is planned". Item 1 (FR-001): the coordinator posts the owner's 3 December 2026 decision on issue 721. Nothing else in the requirements changes; the investigation of item 6 is not part of this pull request (NG-6).

### Item 1: the owner's decision of 3 Dec 2026 is not stated on issue 721
<!-- Source: Base (original, modified) — Change 5: carrier heading of the debate, facts verified -->

- **FR-001.** WHERE: issue 721 on `<R>` (closed 2026-12-04T00:13:40Z, 6 comments; its last comment is the closeout after pull request 1181). WHAT: one new comment whose body is exactly the text of `## Item 1 text`. WHO: the coordinator posts it (`gh issue comment 721 --repo <R> --body-file <file holding that text>`); the implementing worker never posts it (`SK/templates/launch-prompt.md:22`). CARRIER: the implementing worker copies the text verbatim into the pull request description under the fixed heading `## Comment for issue 721 (posted by the coordinator)`; the merged design file of this brainstorm also holds it, and that file is listed on the `artifacts:` line of `result.md`. Rationale: the issue's "Done when" asks for the statement on 721; the worker cannot write to GitHub, so the deliverable is ready-to-post text plus a named carrier. Check: after the coordinator acts, `gh issue view 721 --repo <R> --json comments` holds one comment containing the sentence "decided on 3 December 2026 not to wait for shadow data". Facts in this requirement and in `## Item 1 text` were checked on 2026-12-04 with read-only `gh issue view 721 --repo <R>` and `gh pr view 1181 --repo <R>`.

### Item 2: nothing re-derives `spec-route:` after the switch
<!-- Source: Base (original, modified) — Changes 7, 8, 9: fire rule from the debate; FR-003 from debate, round2-advocate-A.md and round3 amendments 8 and B5; FR-004 inventory rows 1 to 8 -->

- **FR-002.** WHERE: `LK`, a new module constant `_ROUTE_LINE` beside `_COMPLEXITY_LINE` (`LK:706`) and a new pure function `_raise_route(text: str, written: str | None) -> str`, called once in `_apply` on the line right after `text, headline = _headline(phase, text, total, word, state)` (`LK:1552`), as `text = _raise_route(text, headline["complexity"])`, before `_finish` (`LK:1565`). Item 2 does not touch `_headline`; its signature and its outside caller `.dev/estimation/tools/launch_before_after.py:132` stay (item 4 changes only its class-p50 branch, FR-009). WHAT: when `written` (`headline["complexity"]`, non-null only when this call wrote the `Complexity:` line) is `complex`, the summary holds exactly one line that `_ROUTE_LINE` matches, and that line's first word is not exactly `brainstorm`, the line is replaced by the raised line of `## Item 2 design in detail`; in every other case the text is returned unchanged (truth table there). The summary is then written once by `_finish`, so no reader sees `Complexity: complex` beside an unraised route on disk. Rationale: the lookup script is already the only writer of the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`); making the same writer update the one field derived from it, in the same write, is the single-sync-point shape (research finding 1, shape a). A claim-step prose rule would put the mapping in two places (prose and the worker's rubric) and run after the file was already written.
- **FR-003.** WHERE: the apply output of `LK` (`_outcome`, `LK:1322-1338`), `RESULT_KEYS` (`tests/skills/test_issue_estimate_apply.py:48-62`), the `headline` dict (`LK:1496-1500`) and the shadow record (`_headline_lines`, `LK:1586-1600`). WHAT: nothing changes: the raise adds no output key, no record field and no refusal. The raised line is the only mark of the raise, in this run's summary; it is not durable: `result.json` does not record it, and a re-claim rewrites the summary and raises it again only when the new estimate also says complex. Rationale: no program reads the whole apply output except tests; the many tests that compare `headline` by equality (for example `tests/skills/test_issue_estimate_apply.py:1232-1236`) stay unchanged.
- **FR-004.** WHERE and WHAT, text changes (exact new wording in `## Item 2 design in detail`, section "Docs that change"): `SK/refs/estimate.md:33` (last sentence of the Summary lines intro), `SK/refs/estimate.md:40` (the `- spec-route:` row, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (the sentence "The `spec-route:` line stays as the accuracy worker wrote it."), `SK/refs/claim.md:64` (Step 4b), `SK/SKILL.md:104` (the first parenthetical only; the failure clause stays), `docs/designs/issue-watcher-status-pipelines.md:77` (last sentence), `EV/estimator-status.md:7` (last clause; not installed and not hashed) and the Phases paragraph of the `LK` module docstring (`:247-262`, one added sentence). Unchanged on purpose: `SK/refs/claim.md:61` (the worker's own rule, pinned byte-wise by `tests/issue_pipeline/test_brief.py:108`, `:111`), `SK/refs/claim.md:82` (failure rule f stays true), `:86` (scoped to the criteria handoff), `:103` (a reader), `SK/templates/issue-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`, `PKG/cli/issue_pipeline/brief.py`.
- **FR-005. [OWNER, answered YES 2026-12-04: one-way raise]** WHERE: `_raise_route` and the FR-004 texts. WHAT: the raise is one-way. A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and the estimate writes `medium`). Recommended default: one-way, as written. Rationale: `design` needs two facts (Simple or Medium, and a stated acceptance criterion, `SK/refs/claim.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while a wrong `design` skips the step the Complex rule requires. Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet; this needs the criteria handoff to run before Step 4b, which it does not today (`SK/refs/claim.md:86` runs it after the worker returns, outside Step 4b), so (b) is a larger change.
- **FR-006.** WHERE: `_raise_route`. WHAT: a complex result goes to `brainstorm` even when the issue states a "Done when" list or other acceptance criterion. The function reads no criterion. Rationale: the rule text already says "always for Complex" (`SK/templates/issue-summary.md:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none.

### Item 3: the table header shows null and illustration values
<!-- Source: Variant B and Variant C, FR-006 of each — merged per Change 17 as settled in Round 2; FR-008: Variant B, round2-advocate-B.md C-009 — merged per Change 18; acceptance per Round 3 amendment 4 -->

- **FR-007.** WHERE: `ET`, `definitions_hash` (`:50-69`), `build` (`:78-129`, the `policies` dict `:119-125`) and the module docstring (`:1-13`). WHAT: move the block-locating loop of `definitions_hash` into one private helper that both functions call; `definitions_hash` keeps its exact output. `build` reads the definitions text once, parses the one block the helper finds with `json.loads`, and fills `primary_idle_s`, `clock_end` and `range_quantiles` of `header["policies"]` from its `estimate_constants` object, in place of `None`, `None` and `policy["range_quantiles"]["illustration"]` (`:122-124`). `gap_rule` and `idle_thresholds_s` (`:120-121`), the key set and `schema_version` "1" do not change. `range_quantiles` holds the owner range (`["p25", "p75"]` today), not the stored set. An explicit `null` is copied as `null`. `build` raises `EstimateTableError` before anything is written when the block is missing or there are two (existing behaviour), its JSON does not parse, it has no `estimate_constants` object, or that object lacks one of the three keys; it does not check value membership (the claim checks the same block at claim time, `LK:862-901`). `run` writes only after `build` returns (`ET:140-147`), so a refusal leaves no partial output. Module docstring, one added sentence: "The policy values `primary_idle_s`, `clock_end` and `range_quantiles` are the owner values of the constants block at build time; claims read the live block, so an owner edit after the build leaves them stale until the next build." The build is stricter than the claim on purpose: a constants block missing one of the three keys refuses the build, while a claim reads a missing key as not set (`LK:866-886`). No CI test compares the shipped header with the shipped constants, because an owner edit of the block needs no rebuild (`SK/refs/estimate.md:71`). Rationale: design 3.2 lists these header fields as values the owner sets (`.dev/brainstorms/20261128-211731-claim-estimate-evidence/design-spec.md:76-87`); the lookup never reads them from the header (`LK:930-943`, `:1414` read only `idle_thresholds_s`), so no claim result changes.
- **FR-008.** WHERE: `SK/data/estimate-table.json`. WHAT: regenerate it after the last edit of `SK/refs/estimate.md` in this change (Docs edits 1 to 3 and FR-010), because the lookup refuses a table whose definitions hash differs (`LK:973-976`, basis `no table: definitions changed since table <date>`). A later review-fix commit that edits `SK/refs/estimate.md` again runs the command again.

```bash
uv run superclaude estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median
```

The source commit is the value the shipped header holds; keeping it keeps every `Estimate basis:` line (`snapshot 2026-11-30 bc5a7a4`) byte-equal. Checked on 2026-12-04 before any edit: `estimate_table.build` on snapshot `941292874988` with these arguments, serialized as `ET:141` does, equals the shipped bytes. Compare written JSON, never the in-memory dict (its number types differ from the serialized form). Acceptance, pasted into the pull request description:

```bash
T=src/superclaude/skills/sc-issue-protocol/data/estimate-table.json
BASE=$(git merge-base HEAD origin/integration)
F='del(.header.definitions_sha256, .header.policies.primary_idle_s, .header.policies.clock_end, .header.policies.range_quantiles)'
diff <(git show "$BASE:$T" | jq -S "$F") <(jq -S "$F" "$T") && echo NO_OTHER_CHANGE
jq -c '.header.policies | {primary_idle_s, clock_end, range_quantiles}' "$T"
```

Pass: `NO_OTHER_CHANGE`, then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`.

**If the build refuses** (`ET:89-107`, `:142-144`): stop; never hand-edit the JSON, never rebuild the snapshot or rerun `estimate table`/`estimate rebuild` (item 6 stays refused), never commit `SK/refs/estimate.md` edits without a matching table (every claim would fall back, `LK:973-976`). Report the exact refusal text to the coordinator as a blocker; the likeliest cause is an input changed on `integration` since the reproduction check of 2026-12-04.

### Item 4: the headline prints the class median unrounded
<!-- Source: Base (original, modified) — Change 19: dated-record note from round3-advocate-B.md B3 -->

- **FR-009.** WHERE: `SK/scripts/estimate_lookup.py`, `_headline`, the class p50 branch (`:1484`). WHAT: format the class p50 with the existing `_show` (`:765-769`, two decimals at most, ROUND_HALF_UP, no trailing zeros) instead of `format_decimal`, so the headline and the `p50` of the basis line (`_class_basis`, `:1280`) print the same digits (5.079722 becomes `5.08`). The `Total:` branch (`:1477`) keeps `format_decimal`, because the phase 2 rule is "equal to `Total:`" (`SK/refs/estimate.md:39`) and the Total is an exact sum of worker pieces. No new helper. Rationale: one formatting function for one figure shown in two places; research finding 4 (published medians are rounded) supports two decimals, and two decimals match the basis line that already exists. Second WHERE: `EV/launch-before-after.md`, a new paragraph inserted after its first paragraph (`:3`). WHAT: the note below, verbatim; the rest of that file stays as it is (NG-9): "Dated record: the rows were computed with the table whose sha256 is named above and with the class p50 printed unrounded. The shipped table has been rebuilt since (first a new `source_commit`, then, in issue 1183, the owner policy values in its header; its figures did not change), and the lookup now prints a class p50 with at most two decimals, rounded half up. No level or chain row here changes: the levels compare hours with 16 and every class p50 here is under 7 hours. This file is not rerun."

### Item 5: complex classes show working hours, not planning hours
<!-- Source: Base (original, modified) — Change 20: figure-free, per round3-advocate-B.md B2 -->

- **FR-010. [OWNER, answered YES 2026-12-04: document only]** WHERE: `SK/refs/estimate.md`, a new paragraph at the end of the Phases section (after `:63`). WHAT: the text of `## Item 2 design in detail`, section "Item 5 paragraph": the headline hours are working time, not a planning size and not elapsed time, and when they change a launch level. No relabel of the headline line and no figure or dataset fact in the ref. Recommended default: document only. Rationale: the headline grammar is fixed and parsed (`SK/refs/estimate.md:44`, `SK/refs/claim.md:107` reads the hours), so a relabel breaks every reader; research finding 5 says the usual fix for the cycle-time versus estimate confusion is to name which quantity a figure is. Owner alternative: change the launch level rule to read the breakdown `Total:`; out of this pull request's scope (NG-7).

### Item 6: the dataset rebuild refused (decision record only)
<!-- Source: Base (original, modified) — Change 21: FR-012 dropped in Round 2 -->

- **FR-011. [OWNER, answered NO to the recommended default on 2026-12-04: a separately authorized investigation]** WHERE: `EV/dataset-rebuild-20261203.md`, a new last section `## Decision (issue 1183)`, appended after line 136; the refusal record above it stays byte-equal. WHAT: three statements: (1) the refusal is the hash guard working as designed (`PKG/cli/estimate/rebuild.py:145-166`): one input, the git-ignored `survey-local.json`, no longer hashes to the value the committed manifest records; (2) the probable cause (commit `6e3cad939` rewrote the local file on 2026-12-01, `:33`) is a hypothesis, not proven, because the old content is not stored; (3) the owner decided on 2026-12-04 that the cause is to be investigated as separate work, authorized and filed by the coordinator and not done in this pull request; until that investigation concludes, snapshot `941292874988` is the dataset of record, a rebuild of `4af79006e845` keeps refusing, and the fresh build of `:41-49` is the supported path for a new snapshot. The section must not say that no further investigation is planned. The code of the refusal and `refs/estimate.md` (a file loaded into every claim, where dataset maintenance does not belong) stay unchanged. The decision section states the owner's answer and its date. The existing refusal tests of `tests/estimate/test_rebuild.py` stay as they are, and no new rebuild test is required. Rationale: the "Done when" accepts "left as they are by decision", and the decision is the owner's: investigate separately, and meanwhile keep the guard refusing; re-hashing the local file into the old manifest would erase the evidence the guard exists to protect and the investigation needs.
- **FR-012.** Withdrawn in the debate: no change to the `RebuildError` message (see Q-4).

### Item 7: five minor review notes
<!-- Source: Base (original, modified) — Change 22: FR-014 hermetic case from Variants B and C; FR-015 run line from Variant B; FR-016 wording from Variant B -->

- **FR-013. (note 7a, fix)** WHERE: `SK/scripts/estimate_lookup.py` module docstring, `:258-260`. WHAT: the phrase "else (no level reaches it) to the Total" becomes "else (no level reaches the floor, or the table header's ``adopted_arm`` is null) to the Total", matching `_headline` (`:1478-1484`) and `SK/refs/estimate.md:63`.
- **FR-014. (note 7b, fix)** WHERE: `tests/skills/test_issue_estimate_record.py`. WHAT: (1) in `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` (`:486-511`), after the `working_time` line (`:502`), add `assert (record["overhead"] is None) == record["thin"]`; (2) one new hermetic test, `test_the_record_has_no_overhead_for_a_thin_class`: phase 3, `adopted_arm="arm-a"`, a thin class (summary type `Feature`, as `tests/skills/test_issue_estimate_apply.py:1327-1330` builds it), built with `_write_env` and `_summary_with_type` (add `_summary_with_type` to the names the file already imports from the apply test module, `:18-27`) and run through the file's own `_apply(env, out, phase=3)` (`:55`); it asserts `record["overhead"] is None`, `result["overhead"] is None` and `record["working_time"] is None`. The invariant is asserted only where a class lookup ran: with no lookup `thin` is None and the expression is false (`:362-369`). This restores the assertion commit `bc5a7a435` removed, in a form valid in every phase: `class_figures` always returns an overhead dict for a class that is not thin (`LK:1087-1105`), and `_look_up` sets it only then (`LK:1447-1449`).
- **FR-015. (note 7c, fix)** WHERE: `PKG/cli/estimate/rebuild.py`, module docstring (`:1-11`). WHAT: replace the run line at `:3` with ``Run from the repository root: ``uv run superclaude estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]``.`` (options at `PKG/cli/estimate/cli.py:67-81`) and one sentence: "With `--rescan-transcripts` the session transcripts are scanned again and the new interval file replaces the first snapshot's; every other input hash must still equal the first snapshot's (see `rebuild`)." The existing sentence about reading the interval file of the first snapshot is qualified with "without `--rescan-transcripts`".
- **FR-016. (note 7d, fix)** WHERE: `EV/band-simple-medium.md`, section Reproduction (`:22-24`). WHAT: in the sentence at `:24`, replace "run from the repository root with `uv run python -I`" with "save the block below as `/tmp/band_simple_medium.py`, then run `uv run python -I /tmp/band_simple_medium.py` from the repository root". The code block and its pasted output stay byte-equal.
- **FR-017. (note 7e, fix)** WHERE: `EV/dataset-rebuild-20261203.md:47` and its quoted copy `EV/launch-before-after.md:154`. WHAT: replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with `.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` in both lines (the file exists at the `done` path; the `to-do` folder does not exist). Both lines are changed so the quote, which `EV/launch-before-after.md:148` says is "Copied unedited", still equals its source.

### Delivery
<!-- Source: Base (original, modified) — Change 23: docs/ joins the staging set -->

- **FR-018.** WHERE: the dev checkout. WHAT: after the edits, run `make sync-dev` and `make verify-sync`; stage only files under `src/`, `docs/`, `tests/` and `.dev/` (`.dev/estimation/` for FR-009, FR-011, FR-016, FR-017 and Docs edit 7, the design artifacts of this brainstorm, and `.dev/tasks/` under the repository's own rule), never the sync-dev mirror folder, and never `.dev/issues/`. Run `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_constants.py tests/issue_pipeline/test_brief.py tests/estimate -v` and then `make test`.

## Item 2 design in detail
<!-- Source: Base (original) -->

### The rule
<!-- Source: Variant B, round2-advocate-B.md "The raise, exactly" — merged per Change 10, CRLF ending per Round 3 -->

#### (a) The regex

One module-level constant in `LK`, beside `_COMPLEXITY_LINE` (`LK:706`) and in the style of `_TYPE_LINE` (`LK:707`):

```python
_ROUTE_LINE = re.compile(
    r"^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$",
    re.MULTILINE,
)
```

- The line count uses `len(_ROUTE_LINE.findall(text))`, the same count rule as `_set_line` (`LK:1317`); `- spec-routeX:` never matches because the colon must follow `spec-route` directly.
- `word` is the first token (letters, digits, underscores, inner hyphens without spaces); the test is `word == "brainstorm"` on the whole token, so `designer` and `brainstormer` never pass as a route word.
- Run on sample values (in memory): `design — it states ...` and `design - a reason` (fixture `tests/skills/test_issue_estimate_apply.py:92`) give `design`; `designer — x` gives `designer`; `brainstorm — r`, `brainstorm - r`, `brainstorm—r` give `brainstorm`; `brainstorm-ish - r` gives `brainstorm-ish`; `Brainstorm — r` gives `Brainstorm`; `— no word` and an empty value give no word.
- Case-sensitive on purpose: `brief.py:25` (`ROUTES = ("design", "brainstorm")`) and `:174-175` refuse any other spelling, so raising `Brainstorm` writes the one spelling every reader accepts.
- CRLF: the pattern ends with `[ \t\r]*$`, so a carriage return before the newline is not copied into the raised line; `"- spec-route: design — r\r\n"` gives value `design — r` and word `design` (checked in memory).

#### (b) The raised line

```text
- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)
```

`<value>` is the `value` group: the worker's whole old text after `- spec-route:`, spaces and tabs at both ends removed, copied verbatim; an empty value gives `(the worker wrote: )`. Copying the whole value needs no split into word and reason, so it works with an em dash, a hyphen, no separator, no word or an empty value.

A second `apply` sees `brainstorm` as the first word and leaves the line byte-equal, so the worker text is never nested; T-08 (two phase 3 runs, equal bytes, one `(the worker wrote:`) pins it. `_set_line` replaces through a lambda (`LK:1319`), so a backslash in the reason is copied literally.

#### (c) When it fires

`W` is the Complexity word this `apply` call wrote (`headline["complexity"]`, non-null only when the line was actually written, `LK:1496-1500`).

| Case | Phase | `W` | Route lines | First word | Result |
|---|---|---|---|---|---|
| 1 | 2 or 3 | `complex` | one | `design` | raised |
| 2 | 2 or 3 | `complex` | one | anything other than `brainstorm` (`designer`, `Brainstorm`, `brainstorm-ish`) or no word | raised |
| 3 | 2 or 3 | `complex` | one | `brainstorm` | byte-equal |
| 4 | 2 or 3 | `complex` | none | n/a | byte-equal, no line inserted |
| 5 | 2 or 3 | `complex` | two or more | n/a | byte-equal (residual R-dup) |
| 6 | 2 or 3 | `simple` or `medium` | any | any | byte-equal (never lowered) |
| 7 | 2 or 3 | none: null word, band null with not-complex, or no `- Complexity:` line | any | any | byte-equal |
| 8 | 1 | none (`_headline` returns at `LK:1474-1475`) | any | any | byte-equal |
| 9 | any | estimate job failed or breakdown unusable (`LK:1544-1548`) | any | any | byte-equal (rule f) |
| 10 | any | summary refused for two `Complexity:` or two `Effort estimate:` lines (`LK:1536-1538`) | any | any | byte-equal, nothing written |
| 11 | any | summary unreadable (`LK:1528-1535`) | n/a | n/a | nothing written |

It fires in cases 1 and 2 only. Named residuals: R-dup (case 5) and R-failed-job (case 9), see `## Risks and rollback`.

The worker's rule maps Simple or Medium with a stated acceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`). The code applies only the half that the estimate changes: `complex` forces `brainstorm`. The other half (criterion stated or not) stays the worker's judgment.

An unreadable first word is raised too: `brief.py:174-175` refuses any word outside `ROUTES` (`brief.py:25`) with `bad-route`, so raising writes the one spelling every reader accepts. A missing word gives `(the worker wrote: )` with the worker's text, if any, kept.

#### (d) Where it is called from

A pure function `_raise_route(text: str, written: str | None) -> str`, called in `_apply` on the line right after `text, headline = _headline(phase, text, total, word, state)` (`LK:1552`):

```python
    text = _raise_route(text, headline["complexity"])
```

`headline["complexity"]` carries the written word, so the raise fires only on the event that makes the route stale, with no second parse and no flag. Item 2 does not touch `_headline` (item 4 changes its class-p50 branch, FR-009). Body: return `text` unless `written == "complex"`; unless `_ROUTE_LINE` has exactly one hit; or if that hit's `word` is `brainstorm`; else return `_set_line(text, _ROUTE_LINE, raised)[0]`. No output key; `RESULT_KEYS`, the `headline` dict and the record are unchanged. The existing `_finish` (`LK:1568-1583`) writes the raised text with the block in one scratch-and-replace write.

### Where the derivation lives, and why there
<!-- Source: Base (original, modified) — Change 11: no output value -->

In `estimate_lookup.py`, inside `apply`, as the pure function `_raise_route` (FR-002). Not in the claim step prose, and not in the readers.

- One writer: `apply` already owns the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`). The derived line changes in the same in-memory text and reaches disk in the one atomic write of `_finish` (`:1568-1583`, write to a scratch file, then `replace`).
- Not in the readers: deriving at read time (research finding 1, shape b) would need the same rule in `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421` and the coordinator's reading for `brief.build` (`PKG/cli/issue_pipeline/brief.py:174-176`). Three readers, two of them prose an agent follows, is the two-places-to-keep-in-sync shape the seed brief warns about.
- Pure function: `_raise_route` takes the summary text and the written word and returns the text, so it is unit-tested without a table, a registry or a run folder, and a later rule (for example FR-005 alternative b) extends one function.

### Properties the tests pin
<!-- Source: Base (original, modified) — Change 12: properties match the agreed raised line; idempotence at phase 3 -->

- The raised line starts with `- spec-route: brainstorm`, so the two readers that test whether the summary has the line `spec-route: design` (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) read it as brainstorm; only a worker value that itself holds that text carries it in the tail (residual R-quoted-route, T-10).
- The worker's text is kept verbatim inside `(the worker wrote: ...)` (research finding 1: the worker's reason is a point-in-time judgment; it is replaced as the route but kept as a record of this run).
- A second `apply` on the raised summary finds `brainstorm` and changes nothing, so the "second run gives the same bytes" rule of the docstring (`:241`) still holds. This is pinned at phase 3 by T-08, because the existing idempotence test `tests/skills/test_issue_estimate_claim_wiring.py:551` calls `_claim` with its default `phase: int = 1` (`:325`) and never reaches the raise.
- No other line moves; the line keeps its position above the marker block (`tests/skills/test_issue_estimate_claim_wiring.py:202`).
- Item 2 does not touch `_headline`. Item 4 changes only its class-p50 branch (`LK:1484`), which also changes the hours its outside caller `.dev/estimation/tools/launch_before_after.py:132` prints (at most two decimals); that tool and its test do not change and are not rerun.

### When the estimate job fails or Complexity cannot be read
<!-- Source: Base (original, modified) — Change 12: no output key on the failure path; already-complex input and refused table added -->

- Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; all three lines stay byte-equal. The rule text of `:82` does not change.
- No structural word, a null band with a not-complex word, or a summary without exactly one `- Complexity:` line: `_headline` returns `complexity: null` (`:1487-1500`), so no raise.
- Two `- Complexity:` or two `- Effort estimate:` lines: `apply` refuses before any change (`_refusal`, `:1347-1355`); nothing is written.
- A record already in the run folder with other bytes: `apply_estimate` restores the summary bytes it read before (`:1693-1698`, `:1728-1733`), which also undoes the raise. The summary and the record stay consistent.
- Known gap, not closed here: a worker that itself wrote `Complexity: complex` with `spec-route: design` (a breach of its own rule) keeps that pair when the estimate job fails (residual R-failed-job).
- Already-complex input: when the summary already says `- Complexity: complex` and the estimate writes `complex`, `_set_line` still reports one replaced line (`LK:1315-1319`), so `headline["complexity"]` is `complex` and a worker's `design` is raised (T-07).
- A refused table (`no table: ...`) does not stop the raise: the word comes from `classify`, not from the table (`LK:1488-1495`).

### Effect on `--stage spec` claims versus claims without a stage
<!-- Source: debate, round3-advocate-B.md amendment B4 — merged per Change 13; the Wave 8 ordering bullet is Base (original) -->

Scope of the guarantee: the raise fixes the route line that a `--stage spec` claim reads, at every level. What reads it afterwards is a model, with no code check: the Wave 5 step that writes step 1 of `next-steps.md` (`refs/claim.md`, Wave 5 step 2; `steps-check` accepts `/sc:design` alone for `spec`), the coordinator's choice of the Spec brief row at level `none`, and the launched agent reading the `spec` block of `templates/launch-prompt.md`. In a claim without `--stage` no step chooses by the route line (`/sc:recommend` gets the summary path and may read it): a complex feature reaches brainstorm through the existing route floor, within the limits that `refs/claim.md` (Wave 5 step 2a) states for it, and a complex bug is covered by neither.

- Ordering with the handoff: Wave 8 stores the sha256 of `issue-summary.md` (`SK/refs/claim.md:165-167`). The raise happens in Wave 4 Step 4b, before that hash is taken, so the coordinator's hash check sees the raised file.

### Docs that change (exact new wording)
<!-- Source: Base (original, modified) — Change 14: no output key; rows 6 and 7 from Variant B and Variant C -->

1. `SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it." with: "The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises that line to `brainstorm` in the same write, unless the line already says `brainstorm`, and keeps the worker's text on the line, because every Complex issue goes to brainstorm. It never writes `design`, and it leaves the line alone in every other case."
2. `SK/refs/estimate.md:40`, the row becomes: ``| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` | same |``.
3. `SK/refs/estimate.md:63`, replace "The `spec-route:` line stays as the accuracy worker wrote it." with: "The `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm`, with the worker's text kept on the line, when it sets the `Complexity:` line to `complex` (see Summary lines)."
4. `SK/refs/claim.md:64`, replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value."
5. `SK/SKILL.md:104`, replace "(`spec-route:` stays as the worker wrote it)" with "(and raise the `spec-route:` line to `brainstorm` when the new `Complexity:` is `complex`)". The later failure clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" stays.
6. `docs/designs/issue-watcher-status-pipelines.md:77`, replace "No code judges it and no issue text reaches the brief." with: "The only code that changes it is the claim's lookup script, which raises it to `brainstorm` when the estimate makes the issue complex and never writes `design`; no issue text reaches the brief."
7. `EV/estimator-status.md:7`, replace "and `spec-route:` stays as the accuracy worker wrote it (`refs/estimate.md`, Phases)" with "and the `spec-route:` line keeps the accuracy worker's route, except that the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex` (`refs/estimate.md`, Phases)".
8. `LK` module docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose first word is not ``brainstorm``, that line is raised to ``brainstorm`` and the worker's text is kept on it; a not-complex word never changes it, and no output key records the raise." The output list (`:266-274`) does not change.

Edits 1 to 3 and the item 5 paragraph (FR-010) change the definitions hash of `SK/refs/estimate.md`, so FR-008 (regenerate the table) runs after the last of them. Edits 4 to 8 are outside the hashed file.

### Item 5 paragraph (FR-010)
<!-- Source: debate, round3-advocate-B.md amendment B2 — merged per Change 15 -->

Added as a new paragraph at the end of the Phases section of `SK/refs/estimate.md` (after `:63`):

"The `Effort estimate:` hours are working time as defined under time basis, not a planning size and not elapsed time. When neither `--pipeline` nor `--prepare` is given, the launch level rule of `refs/claim.md` uses their value only for a feature whose complexity is `simple` or `medium`, which gets `worktree` when they are over 16; for every other claim the hours change the level only when they cannot be read, which gives `worktree`."

No figure is written into the ref (it would go stale at the next table build); the figures stay in `EV/launch-before-after.md:140-142` and the issue body.

### Existing tests and docs that must change for item 2, and how
<!-- Source: Base (original, modified) — Change 16: no output key rows; end-to-end block from Variant B -->

| File and place | Today | Change |
|---|---|---|
| `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | needle becomes the new clause of Docs edit 4, from "and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm`"; add `assert "`spec-route:` stays as the worker wrote it" not in wave4`; the comment at `:111` says apply raises the route (T-13) |
| `tests/skills/test_issue_estimate_claim_wiring.py:123`, `:595-596` | failure leaves the three lines | unchanged: the regression guard of rule f |
| `tests/skills/test_issue_estimate_claim_wiring.py:520-528` (end-to-end, phase 3, fixture route `:296`, estimate `complex`) | outside the block only two lines change; route byte-equal | replace lines 520 to 528 with the code block of round2-advocate-B.md, "The end-to-end test after the raise", copied verbatim (T-12) |
| `tests/skills/test_issue_estimate_apply.py:1242` | `text.count("- spec-route:") == 1  # never the lookup script's line` | keep the count; comment becomes `# one line: raised in place, never added`; add the exact raised-line assertion for the fixture `design - a reason` (T-11) |
| `tests/issue_pipeline/test_brief.py:103-112` | name says the route is "not decided by code" | rename to `test_the_spec_judgment_is_recorded_in_issue_summary_and_only_raised_by_the_estimate`; docstring: the worker writes the route and the lookup script may only raise it to `brainstorm`; the five assertions stay (T-15) |
| `tests/skills/test_issue_estimate_claim_wiring.py:202`, `:207`, `:212`, `:551-560` | one route line at template line 10; idempotence at phase 1 | unchanged, relied on |
| the eight places of Docs edits 1 to 8 | state the old rule | the Docs edits above |

## Tests
<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->

New tests (N) and changed tests (C). Each row gives the assertion that fails when the behaviour regresses. Fixtures reuse the builders already in the file (`_write_env`, `_apply`, `_line`, `SUMMARY`, `OWNERS` in `tests/skills/test_issue_estimate_apply.py`; `_claim`, `_step_d` in `tests/skills/test_issue_estimate_claim_wiring.py`).

### Item 2 (FR-002 to FR-006)
<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-01 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_word_raises_the_route_and_keeps_the_worker_text`, parametrized on phase 2 and 3 and on both separators (`SUMMARY` as is, route `design - a reason`; and `SUMMARY` with that line changed to `design — a reason`), word `complex` | `_line(text, "spec-route") == "- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <old value>)"` with `<old value>` the fixture's value, `text.count("- spec-route:") == 1` and `"spec-route: design" not in text` |
| T-02 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_word_leaves_a_brainstorm_route_byte_equal` (route `brainstorm - a reason`) | the route line is byte-equal before and after |
| T-03 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_not_complex_word_never_changes_the_route`, parametrized on band 7 (`simple`) and band 1 (`medium`) with word `not-complex`, and on routes `design - a reason` and `brainstorm - a reason` | route line byte-equal and the `Complexity:` line did change (FR-005) |
| T-04 N | `tests/skills/test_issue_estimate_apply.py` | `test_an_unreadable_route_word_is_raised`, parametrized on the values `designer — x`, `Brainstorm — r`, `brainstorm-ish - r`, `— no word` and an empty value | the line equals the raised line with `(the worker wrote: <value>)`, `<value>` stripped of outer spaces and tabs |
| T-05 N | `tests/skills/test_issue_estimate_apply.py` | `test_the_route_is_left_alone_without_exactly_one_route_line` (no route line; two route lines) | none is added and `status` is `ok`; with two lines both are byte-equal and `Complexity:` is still rewritten |
| T-06 N | `tests/skills/test_issue_estimate_apply.py` | `test_phase_1_and_the_failure_path_never_change_the_route`, parametrized: phase 1 with word `complex`; phase 3 with `validated.json` `{"valid": false, "pieces": [], "total": null, "cause": "x"}` | route line byte-equal; on the failure path `Complexity:` and `Effort estimate:` are byte-equal too (rule f) |
| T-07 N | `tests/skills/test_issue_estimate_apply.py` | `test_an_already_complex_summary_with_a_design_route_is_raised` (summary `- Complexity: complex`, route `design - a reason`, word `complex`, phase 3) | the route line is the raised line (INV-010) |
| T-08 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_raised_route_is_stable_on_a_second_phase_3_run`: `_apply(env, 3)` twice on the same env | summary bytes equal after both runs and `text.count("(the worker wrote:") == 1` |
| T-09 N | `tests/skills/test_issue_estimate_apply.py` | `test_raise_route_is_a_pure_function`: calls `el._raise_route` on a three-line text with `"complex"`, `"medium"` and `None`; plus `out = el._raise_route("- spec-route: design — r\r\n", "complex")` | raised text only for `"complex"`, the input text unchanged for the other two; `out.endswith("(the worker wrote: design — r)\n")` and `"\r" not in out` |
| T-10 N | `tests/skills/test_issue_estimate_apply.py` | `test_the_raised_line_has_the_form_the_brief_accepts`, a format test of the raised line, not consumer coverage: add `from superclaude.cli.issue_pipeline import brief` at the top of the file; phase 3 apply on a summary whose route line is the raw string `r"- spec-route: design — has spec-route: design, a \1 and \g<word>"` | the route line starts with `- spec-route: brainstorm — raised by the estimate: ` and appears once; the first word after `- spec-route:`, read with the test's own rule, is `brainstorm`; `brief.build(1183, "spec", route=word)` returns without `brief.BriefRefused`. Its docstring says it proves the line's form and that its word is one the brief accepts, not that the coordinator or a model reads it. |
| T-11 C | `tests/skills/test_issue_estimate_apply.py:1226-1242` | `test_phase_2_sets_the_total_and_a_complex_word` | `text.count("- spec-route:") == 1` stays, comment `# one line: raised in place, never added`, and `_line(text, "spec-route")` equals the raised line for `design - a reason`. |
| T-12 C | `tests/skills/test_issue_estimate_claim_wiring.py:452-548` | `test_end_to_end_filter_agent_output_lookup_and_apply`, lines 520-528 replaced by round2-advocate-B.md's block | `outside_after == expected` (the route line swapped for the raised line) and `_line(after, "spec-route") == raised`. |
| T-13 C | `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | the Step 4b text test | the needle of Docs edit 4 is in Wave 4 and "`spec-route:` stays as the worker wrote it" is not. |
| T-14 N | `tests/skills/test_issue_estimate_claim_wiring.py` | `test_the_ownership_texts_name_the_raise` | the `- spec-route:` row of `SK/refs/estimate.md` contains "the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex`"; the file contains neither "no step derives it" nor "stays as the accuracy worker wrote it"; `SK/SKILL.md` no longer contains "(`spec-route:` stays as the worker wrote it)". |
| T-15 C | `tests/issue_pipeline/test_brief.py:103-112` | renamed (Change 16) | its five assertions stay; they fail if the worker's own rule text in the template or `SK/refs/claim.md:61` is lost. |

Relied on, unchanged: `tests/skills/test_issue_estimate_claim_wiring.py:123`, `:202`, `:207`, `:212`, `:551-560`, `:595-596`.

### Item 3 (FR-007, FR-008)
<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-16 C | `tests/estimate/test_estimate_table.py:112-121` | `test_header_has_exactly_the_listed_fields`: add `import importlib.util` and the `_LOOKUP_SPEC` and `lookup` lines of round3-advocate-B.md amendment B1 after the constants at the top, and replace `:119-121` with B1's three lines, verbatim | `header["policies"][key] == owner[key]` for the three keys, `owner` read by the claim-side `lookup.load_constants(str(DEFINITIONS))`; fails if the build goes back to hardcoded values or reads the block differently from a claim. |
| T-17 N | `tests/estimate/test_estimate_table.py` | `test_header_policies_follow_the_constants_block_of_the_definitions_file` (`@needs_snapshot`): copy `DEFINITIONS` to `tmp_path` with `primary_idle_s` 300 and `clock_end` `"close"`, run `et.run(SNAPSHOT, COMMIT, out, copy)` | the header shows 300 and `close`, and its `definitions_sha256` equals that of the unchanged file. |
| T-18 N | `tests/estimate/test_estimate_table.py` | `test_build_copies_an_explicit_null` (`@needs_snapshot`; a copy with `"clock_end": null`) | `header["policies"]["clock_end"] is None`. |
| T-19 N | `tests/estimate/test_estimate_table.py` | `test_build_refuses_a_bad_constants_block_and_writes_nothing` (`@needs_snapshot`), parametrized: no block, two blocks, JSON that does not parse, no `estimate_constants` object, `clock_end` key missing | `pytest.raises(et.EstimateTableError)` around `et.run(SNAPSHOT, COMMIT, out, copy)`, and an output file written there before the call is byte-equal after it. |

Relied on, unchanged: `tests/estimate/test_estimate_table.py:182`, `:196` (hash rule through the helper split), `:224-230` and `tests/skills/test_issue_estimate_apply.py:593-596` (shipped table hash; fail when the refs change without FR-008), `tests/skills/test_issue_estimate_apply.py:585-590` (twin hash cross-check). No test compares the shipped header with the shipped constants (FR-007).

### Item 4 (FR-009)
<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-20 C | `tests/skills/test_issue_estimate_apply.py:1342-1354` | renamed `test_phase_3_with_a_non_integer_p50_prints_two_decimals` | `_line(env.summary.read_text(), "Effort estimate") == "- Effort estimate: 4.28 hours"` (INV-040). |
| T-21 N | `tests/skills/test_issue_estimate_apply.py` | `test_the_class_p50_headline_is_rounded_like_the_basis_line`, parametrized p50 `5.079722` to `5.08`, `6.736667` to `6.74`, `4.285` to `4.29`, `2.005` to `2.01`, `6` to `6`, `4.5` to `4.5`, phase 3, `adopted_arm="arm-a"` | headline `- Effort estimate: <expected> hours`, `result["headline"]["hours"] == <expected>` and `f"p50 {expected}" in result["basis"]`. |
| T-22 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_total_headline_is_never_rounded` (thin class, pieces summing to `7.125`) | `- Effort estimate: 7.125 hours` and `- Total: 7.125 hours`. |
| T-23 C | `tests/skills/test_issue_estimate_apply.py:806-809` | in `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` | expected value computed independently, `format(Decimal(str(p50)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP).normalize(), "f")` (import `ROUND_HALF_UP` from `decimal`), and `f"p50 {expected}" in basis`. |

### Item 7 (FR-013 to FR-017)
<!-- Source: Base (original, modified) — Change 24: renumbered; rows from Variants B and C and Round 3 -->

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-24 C | `tests/skills/test_issue_estimate_record.py:486-511` | `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` | `(record["overhead"] is None) == record["thin"]`. |
| T-25 N | `tests/skills/test_issue_estimate_record.py` | `test_the_record_has_no_overhead_for_a_thin_class` (FR-014) | `record["overhead"] is None`, `result["overhead"] is None`, `record["working_time"] is None`. |
| T-26 N | `tests/skills/test_issue_estimate_apply.py` (static checks section, after `:1713`) | `test_docstring_names_both_headline_fallbacks` | `el.__doc__` contains "``adopted_arm`` is null" (FR-013). |
| T-27 N | `tests/estimate/test_rebuild.py` | `test_module_docstring_names_the_cli_and_the_rescan` | `rebuild.__doc__` contains `uv run superclaude estimate rebuild` and `--rescan-transcripts`, and no longer contains `.dev/estimation/tools/rebuild.py` (FR-015). |
| T-28 none | evidence prose (not under `testpaths`, `pyproject.toml:108`) | none | check by command in review: `grep -rn 'to-do/TASK-WF-finishIssue721Th-20261203-205450' .dev/estimation` prints nothing, and `grep -c 'uv run python -I /tmp/band_simple_medium.py' .dev/estimation/evidence/band-simple-medium.md` prints 1. |

## Item 1 text
<!-- Source: Base (original, modified) — Change 6: phase 3 bullet names the coarser key -->

The coordinator posts the block below, unchanged, as a new comment on issue 721 (FR-001); the implementing worker copies it, without the fence lines, into the pull request description under the heading `## Comment for issue 721 (posted by the coordinator)`. It corrects the comment of 1 Dec 2026, which said the switch waits for shadow data. Every statement in it is read from `SK/refs/estimate.md:63` and `EV/estimator-status.md:38-40`, `:54`, and from issue 721 and pull request 1181 on `<R>` (checked 2026-12-04).

```text
Owner decision of 3 December 2026, recorded here because this issue's earlier comment (1 December 2026, after pull request 982) said the switch "waits for shadow data".

The owner decided on 3 December 2026 not to wait for shadow data. There is no earlier estimator, so the class figure has nothing to beat: the acceptance margin, the confusion cap and the minimum evaluable coverage of the proposal are not applicable, no back-test gate was built, and adoption does not wait for prospective shadow records. The same decisions set the owner values of the constants block and stand as the approval of the switch.

What shipped on that basis, in pull request 1181 (merged 4 December 2026, commit 2a73d55):
- Phase 2, the switch: the claim takes its Complexity word from the evidence-based estimate (complex for a change that spans two or more subsystems or carries the security or data-migration flag, else simple or medium by the 4 hour band on the breakdown total).
- Phase 3, adoption: the claim's Effort estimate is the median of working hours (active time at the 900 second idle threshold) of the exact class (issue type and structural word) when it reaches the floor of 3 records, else of all issue types with the same structural word when that reaches the floor, else the worker breakdown total.

Where it is written down: refs/estimate.md of the sc-issue-protocol skill (section Phases), .dev/estimation/evidence/estimator-status.md (section 3) and .dev/estimation/policy.json (the three entries marked "not applicable: no earlier estimator, owner decision 3 Dec 2026").

Claims still compute, record and report an estimate, so shadow records accumulate as claims run. Follow-ups from the review of pull request 1181 are in issue 1183.
```

## Files touched
<!-- Source: Base (original, modified) — Change 25: final file set; docs/ entry from Variant B -->

Source (edited under `PKG/`, mirrored by `make sync-dev`, mirror never staged):

| File | Requirements |
|---|---|
| `SK/scripts/estimate_lookup.py` | FR-002, FR-004 Docs edit 8, FR-009, FR-013 |
| `SK/refs/estimate.md` | FR-004 `:33`, `:40`, `:63`; FR-010 |
| `SK/refs/claim.md` | FR-004 `:64` |
| `SK/SKILL.md` | FR-004 `:104` |
| `SK/data/estimate-table.json` | FR-008, regenerated by the command, never hand-edited |
| `PKG/cli/estimate/estimate_table.py` | FR-007 |
| `PKG/cli/estimate/rebuild.py` | FR-015, module docstring only |

Docs (staged):

| File | Requirements |
|---|---|
| `docs/designs/issue-watcher-status-pipelines.md` | FR-004 `:77` |

Tests:

| File | Tests |
|---|---|
| `tests/skills/test_issue_estimate_apply.py` | T-01 to T-11, T-20 to T-23, T-26 |
| `tests/skills/test_issue_estimate_claim_wiring.py` | T-12 to T-14 |
| `tests/skills/test_issue_estimate_record.py` | T-24, T-25 |
| `tests/issue_pipeline/test_brief.py` | T-15 |
| `tests/estimate/test_estimate_table.py` | T-16 to T-19 |
| `tests/estimate/test_rebuild.py` | T-27 |

Evidence and records (`.dev/`, staged):

| File | Requirements |
|---|---|
| `EV/dataset-rebuild-20261203.md` | FR-011, FR-017 `:47` |
| `EV/launch-before-after.md` | FR-009 dated note after `:3`, FR-017 `:154` |
| `EV/band-simple-medium.md` | FR-016 |
| `EV/estimator-status.md` | FR-004 `:7` |

Not touched, named because a reader might expect them: `SK/templates/issue-summary.md`, `SK/templates/launch-prompt.md` (NG-10), `PKG/core/WORKER-CONTRACT.md`, `PKG/cli/issue_pipeline/brief.py`, `PKG/cli/issue_pipeline/route_floor.py`, `PKG/cli/issue_pipeline/stage_steps.py` (NG-11), `.dev/estimation/tools/launch_before_after.py` (its printed class hours change to at most two decimals through FR-009; it is not under `testpaths` and is not rerun), the snapshot folders under `.dev/estimation/dataset/`. Never staged: `.dev/issues/` and the copies `make sync-dev` writes.

Estimated diff: about 50 changed lines of source, about 250 lines of tests, one regenerated JSON file (header lines only), about 30 lines of evidence and design prose.

## Risks and rollback
<!-- Source: Base (original, modified) — Change 26: rows of the final design; dropped-design rows replaced -->

| Risk | Likelihood and evidence | Mitigation | Rollback |
|---|---|---|---|
| R-1. The table is not regenerated after the `refs/estimate.md` edits, so every claim gets `no table: definitions changed since table 2026-11-30` and falls back to the worker breakdown total | high if forgotten: the lookup compares the hash on every claim (`estimate_lookup.py:973-976`) | FR-008 runs last among the edits; `tests/estimate/test_estimate_table.py:224-230` and `tests/skills/test_issue_estimate_apply.py:593-596` fail on a mismatch; a review-fix commit that edits `SK/refs/estimate.md` runs FR-008 again | revert the pull request; the old table and the old refs agree with each other |
| R-2. A reader that tests for the literal `spec-route: design` misreads the raised line | low: the raised line starts with `- spec-route: brainstorm` (the line start is pinned by T-01 and T-10); a worker value that itself contains `spec-route: design` is copied into the tail (residual R-quoted-route); the two prose readers test for presence of that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) | T-01 | revert `_raise_route`; summaries written before the revert keep their raised line, which every reader treats as brainstorm |
| R-3. Rounding to two decimals flips the 16 hour launch check | only for a class p50 in (16, 16.005): it prints `16` and passes `16 hours or less` (`SK/refs/claim.md:107`). No class p50 is above 6.74 at 900 s today; a class p50 under 0.005 h would print `0`, which the launch rule reads as unreadable and turns into `worktree` (residual R-rounding) | accepted; noted here so a later reader can find it | revert FR-009 |
| R-4. The table build refuses after the refs are edited (for example `.dev/estimation/policy.json` or `.dev/estimation/subsystems.json` changed on `integration` since the snapshot, `ET:87-107`) | low: the command reproduced the shipped bytes on 2026-12-04 before any edit | FR-008 stop rule: stop, report the exact refusal text to the coordinator, never hand-edit the JSON, never commit the refs edits without a matching table | drop the refs edits from the commit until the table builds |
| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/refs/claim.md:61`) | the worker's text stays on the line inside `(the worker wrote: ...)` | owner may overrule FR-005 or the raise in a later issue |
| R-6. Two existing tests go red with the change: `tests/estimate/test_estimate_table.py:119-121` (item 3 fills the three values) and `tests/skills/test_issue_estimate_apply.py:1342-1354` (item 4 rounds 4.283611 to 4.28) | certain without T-16 and T-20 | T-16 and T-20 change them in the same commit | revert FR-007 or FR-009 with its test |
| R-7. The block-finder split changes the output of `definitions_hash` | low | `tests/estimate/test_estimate_table.py:182`, `:196` and the twin cross-check `tests/skills/test_issue_estimate_apply.py:585-590` | revert FR-007 and FR-008 together |

Rollback unit: the whole pull request reverts cleanly with `git revert` of its merge commit. The `SK/refs/estimate.md` edits (FR-004 edits 1 to 3, FR-010) and the regenerated table (FR-008) must be reverted together, and FR-007 with FR-008; FR-002 and FR-004 must be reverted together. No data migration, no change to stored shadow records, no change to the snapshot folders.

### Residuals (named, not fixed by this change)
<!-- Source: debate, round3-advocate-B.md "Residuals" — merged per Change 26 -->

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

## Open questions remaining
<!-- Source: Base (original, modified) — Change 27: Q-4 to Q-6 settled in the debate, Q-7 added -->

- **Q-1. [OWNER, answered YES 2026-12-04] FR-005, downgrade.** Recommended default: never lower `brainstorm`. Yes to the default: a complex-by-worker issue that the estimate calls medium still starts with `/sc:brainstorm`. Alternative (b): lower it when the estimate writes simple or medium and the issue states an acceptance criterion; this needs the criteria handoff moved before Step 4b and is a separate change.
- **Q-2. Failure path consistency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`). Enforcing "complex means brainstorm" on every `apply` call, failure path included, would close it but changes rule f and widens this pull request; it stays a named residual (R-failed-job); a follow-up issue is recommended only if a real claim shows the pair.
- **Q-3. [OWNER, answered YES 2026-12-04] FR-010, relabel.** Recommended default: document only. The alternative (change the launch level rule to read the breakdown `Total:`, or add a planning figure beside the headline) is a behaviour change that belongs to its own issue.
- **Q-4. [OWNER, answered NO to the default on 2026-12-04] FR-011, the refused rebuild.** Answer: not "leave it and plan nothing"; a separately authorized investigation of why `survey-local.json` no longer hashes to the manifest value. This pull request records that decision in the evidence file only and leaves the refusal as is. The original recommended default was: leave the refusal as is and record the decision in the evidence file only. The earlier idea of naming the differing inputs in `RebuildError` was dropped in the debate (it adds code to a path that handles non-public names).
- **Q-5. Item 1 carrier (settled).** The pull request description carries the text under the heading `## Comment for issue 721 (posted by the coordinator)`; no `.dev/issues/` file is needed.
- **Q-6. Source commit of the regenerated table (settled).** FR-008 keeps `bc5a7a435d86c50389796119ee8adba282dd540e`: the command reproduced the shipped bytes with it on 2026-12-04, and every basis line stays byte-equal.
- **Q-7. Follow-up candidate, not a requirement: a summary-aware step check.** No code checks that step 1 of a `--stage spec` `next-steps.md` is `/sc:brainstorm` when the summary's route is `brainstorm` (residual R-model-read). A later issue could give `superclaude issue-pipeline steps-check` an optional `--summary` input that refuses `/sc:design` first on such a route; that needs a new option, a second read, a new reason code and a route parser in another package, so it is outside this pull request (NG-11).

## Acceptance matrix
<!-- Source: debate, invariant-probe.md and Round 3 amendments — merged per Change 28 -->

Each row is a check a reviewer runs or reads; all rows must pass before the pull request is merged.

| # | Check | How | Pass when |
|---|---|---|---|
| 1 | Raise on complex | T-01, T-04, T-07 | all pass. |
| 2 | No raise outside the rule | T-02, T-03, T-05, T-06 | all pass. |
| 3 | Pure function and CRLF (INV-006) | T-09 | passes. |
| 4 | Idempotent at phase 3 | T-08 | passes. |
| 5 | End-to-end claim test updated (inventory row 20) | T-12 | passes. |
| 6 | No text states the old rule | T-13, T-14; and the stale-wording command in the block under this table | tests pass and the command prints nothing (on 2026-12-04 it prints exactly the seven lines Docs edits 1 to 7 replace). |
| 7 | Raised line has a form the brief accepts (INV-034) | T-10 | passes; it is a format test, not consumer coverage. |
| 8 | Guarantee is stated with its scope (INV-032, INV-033) | read `## Item 2 design in detail`, effect subsection | it holds the "Scope of the guarantee" paragraph and no sentence claims the raise alone makes every complex issue start at brainstorm. |
| 9 | Header filled from the block (INV-025) | T-16 to T-19 | all pass (snapshot tests run in CI, the snapshot is tracked). |
| 10 | Table regenerated with no other change (INV-026) | the acceptance block of FR-008, run against the merge base | prints `NO_OTHER_CHANGE`, then `{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}`. |
| 11 | Shipped table matches the edited refs | `tests/estimate/test_estimate_table.py:224-230` and `tests/skills/test_issue_estimate_apply.py:593-596` after the last edit of `SK/refs/estimate.md` | both pass. |
| 12 | Headline rounded like the basis (INV-040) | T-20 to T-23 | all pass. |
| 13 | Dated record and `_headline` sentence (INV-029) | `grep -c 'Dated record:' .dev/estimation/evidence/launch-before-after.md`; read FR-002 | prints 1; FR-002 says item 2 does not touch `_headline` and item 4 changes its class-p50 branch. |
| 14 | Item 5 text is true and figure-free (INV-017) | `grep -c 'only complex classes reach the floor' src/superclaude/skills/sc-issue-protocol/refs/estimate.md`; read the new Phases paragraph | prints 0; the paragraph holds no class count, median or other dataset figure. |
| 15 | Item 1 delivered | the pull request description; after the coordinator posts, `gh issue view 721 --repo <R> --json comments` | the description has the heading `## Comment for issue 721 (posted by the coordinator)` and the block; issue 721 then holds one comment containing "decided on 3 December 2026 not to wait for shadow data". |
| 16 | Items 6 and 7 and delivery | T-24 to T-27; the two commands of T-28; `make verify-sync`; `make test`; `git diff --cached --name-only` | tests pass; the commands print nothing and 1; both make targets pass; no staged path is under the sync-dev mirror folder or `.dev/issues/`. |

The stale-wording command of row 6 is kept out of the table so that its alternation bars are plain `|` (a bar escaped as `\|` for a table cell would match a literal bar in `grep -E` when copied from this file):

```bash
grep -rnE 'stays as the (accuracy )?worker wrote it|No code judges it|no step (of the claim )?derives it' src/superclaude/skills/sc-issue-protocol docs/designs/issue-watcher-status-pipelines.md .dev/estimation/evidence/estimator-status.md
```

## Glossary
<!-- Source: debate, base-selection.md L4 — merged per Change 29 -->

- **Claim**: the claim mode of the issue skill (`/sc:issue --claim <number|url>`), which assigns an issue, writes its summary and next steps, and can hand it to an agent (`SK/refs/claim.md:1`).
- **Wave**: one numbered stage of a claim, from Wave 0 (prerequisites) to Wave 8 (handoff), run in order (`SK/refs/claim.md`, headings `## Wave 0` to `## Wave 8`).
- **Step 4b**: the estimate job inside Wave 4, which runs after the accuracy worker returns and adds the marked estimate block to `issue-summary.md`, and in phases 2 and 3 rewrites its `Complexity:` and `Effort estimate:` lines (`SK/refs/claim.md:64`).
- **Phase 2 and phase 3**: values of the `phase` key of the constants block; in phase 2 (the switch) the lookup script writes the `Complexity:` line and a headline equal to the breakdown `Total:`, and in phase 3 (adoption, live today) it writes the class p50 as the headline when a class reaches the floor (`SK/refs/estimate.md:35-40`, `:63`).
- **Reference class**: the group of past issues whose working times the reference table summarises for an estimate: the exact class is the issue type plus the structural complexity word, and the coarser key pools all issue types with the same structural word (`SK/refs/estimate.md:48`, `:63`).
- **Floor**: the owner value `floor`, the fewest records a class needs before its median is shown and used (`SK/refs/estimate.md:93`).
- **Thin class**: a class with fewer records than the floor, which shows no median and no quantile, so the headline falls back to a coarser level or the `Total:` (`SK/refs/estimate.md:57`, `:63`).
- **Adopted arm**: the label `adopted_arm` in the reference table header that names the estimation method phase 3 adopted; while it is null the headline falls back to the `Total:` (`SK/refs/estimate.md:63`).
- **Class p50**: the median of active hours at the primary idle threshold of the class level used, which phase 3 writes as the headline hours (`SK/refs/estimate.md:63`).
- **Working time**: active time under the gap rule min(gap, T), where each gap between two events of an issue adds at most T seconds; it is never elapsed time and never the sum of agent hours (`SK/refs/estimate.md:21-23`).
- **Route line**: the one line `- spec-route: design|brainstorm — <reason>` of `issue-summary.md`, written by the accuracy worker, that tells a `spec` stage whether to start at `/sc:design` or at `/sc:brainstorm` (`SK/refs/claim.md:61`, `:103`).
- **Route floor**: the check `superclaude issue-pipeline route-floor check`, run only for a claim without `--stage`, that refuses a medium or complex feature whose `next-steps.md` does not put `/sc:brainstorm` and then `/sc:design` before any build step (`SK/refs/claim.md:104`, `:106`).
