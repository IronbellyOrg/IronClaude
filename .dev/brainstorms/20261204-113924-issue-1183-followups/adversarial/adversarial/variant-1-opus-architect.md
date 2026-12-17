# Spec: Issue 1183 follow-ups to the evidence-based claim estimate (variant 1, architect persona)

Persona: architect. Bias: one writer per derived value, no copy of an owner value outside the block that owns it, and small named seams (a pure function, an output key) that later work can extend without re-reading prose.

Path shorthand used throughout (all paths are relative to the repository root of this worktree):

- `PKG/` is the one package folder under `src/` (there is exactly one, checked with `ls src`).
- `SK/` is `PKG/skills/sc-issue-protocol/`.
- `EV/` is `.dev/estimation/evidence/`.
- `<R>` is the origin repository, the fork that `git remote get-url origin` names (the only remote; never the upstream parent).
- `<cli>` is the first console script of `pyproject.toml:71` (the package's own command line), run as `uv run <cli> ...`.

Every `file:line` below was read on 2026-12-04 in branch `ironbelly/issue-1183` (based on origin/integration at `94f406cbd`).

## Scope and non-goals

In scope: the seven items of issue 1183, as listed in its body ("What was tried", items 1 to 7) and its "Done when" paragraph. One pull request, one coherent diff.

Non-goals (each is a deliberate exclusion, not an oversight):

- NG-1. No change to who writes `Complexity:` or `Effort estimate:`; the phase 3 rules of `SK/refs/estimate.md:63` stay.
- NG-2. No change to the accuracy worker's own rule for `spec-route:` (`SK/refs/claim.md:61`, `SK/templates/issue-summary.md:10`). The worker keeps writing the line first; only a later raise is added.
- NG-3. No downgrade of `brainstorm` to `design` by code (see FR-002 and the item 2 design).
- NG-4. No change to the fixed grammar of the headline line (`- Effort estimate: <number> hours`, `SK/refs/estimate.md:44`) or of the `Estimate basis:` forms (`SK/refs/estimate.md:46-55`). Item 5 is answered with documentation, not relabelling.
- NG-5. No change to the schema of the shadow record `result.json` (`RECORD_RESULT_KEYS`, `SK/scripts/estimate_lookup.py:720-729`); records are immutable evidence and the collectors read one shape.
- NG-6. No investigation of the old content of the git-ignored `survey-local.json`: it is not stored anywhere (`EV/dataset-rebuild-20261203.md:33`), so its difference cannot be proven by any bounded step.
- NG-7. No change to the route floor (`PKG/cli/issue_pipeline/route_floor.py`), the launch level rule (`SK/refs/claim.md:107`) or the worker brief (`PKG/cli/issue_pipeline/brief.py`).
- NG-8. No GitHub write by the implementing worker. Item 1 is delivered as text for the coordinator.
- NG-9. No edit of the dated evidence file `EV/launch-before-after.md` beyond the stale path of FR-013 (it records the table sha256 of 3 Dec 2026, which stays true as history).
## Decisions

Each requirement names WHERE (file and section or function) and WHAT changes, and is checked by the test named in `## Tests`. `[OWNER]` marks a choice that belongs to the owner; the text states the recommended default, which the implementation follows unless the owner rules otherwise.

### Item 1: the owner's decision of 3 Dec 2026 is not stated on issue 721

- **FR-001.** WHERE: issue 721 on `<R>` (closed 2026-12-04T00:13:40Z, 6 comments; its last comment is the closeout after pull request 1181). WHAT: one new comment whose body is exactly the text of `## Item 1 text`. WHO: the coordinator posts it (`gh issue comment 721 --repo <R> --body-file <file holding that text>`); the implementing worker never posts it (`SK/templates/launch-prompt.md:22`). CARRIER: the implementing worker copies the text verbatim into the pull request description under a heading `Coordinator action: comment on issue 721`; the merged design file of this brainstorm also holds it, and that file is listed on the `artifacts:` line of `result.md`. Rationale: the issue's "Done when" asks for the statement on 721; the worker cannot write to GitHub, so the deliverable is ready-to-post text plus a named carrier. Check: after the coordinator acts, `gh issue view 721 --repo <R> --json comments` holds one comment containing the sentence "decided on 3 December 2026 not to wait for shadow data".

### Item 2: nothing re-derives `spec-route:` after the switch

- **FR-002.** WHERE: `SK/scripts/estimate_lookup.py`, a new pure function `_raise_route(text: str, written_complexity: str | None) -> tuple[str, dict | None]`, called once from `_apply` (today `:1510-1565`) right after `_headline` (`:1552`) and before `_finish` (`:1565`). `_headline` (`:1470-1501`) keeps its signature, because `.dev/estimation/tools/launch_before_after.py:132` calls it directly. WHAT: when `written_complexity` (the value `_headline` returns in `headline["complexity"]`, which is non-null only when the same call wrote the `Complexity:` line) is `complex`, and the summary holds exactly one line starting `- spec-route:`, and that line's route word is `design`, the line is replaced by the raised line defined in `## Item 2 design in detail`. The summary is then written once by `_finish`, so no reader can see `Complexity: complex` beside `spec-route: design` on disk. Rationale: the lookup script is already the only writer of the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`); making the same writer update the one field derived from it, in the same write, is the single-sync-point shape (research finding 1, shape a). A claim-step prose rule would put the mapping in two places (prose and the worker's rubric) and run after the file was already written.
- **FR-003.** WHERE: `SK/scripts/estimate_lookup.py`, `_outcome` (`:1322-1338`) and the module docstring output list (`:266-274`). WHAT: the apply output gains one top-level key `spec_route`, null by default, holding the value `_raise_route` returns (shapes in `## Item 2 design in detail`). A refusal still prints only `status` and `cause` (`:273-274`). Rationale: a named, machine-readable seam lets a later step (a coordinator check, a watcher report) see that a route was raised without parsing prose; putting it at top level keeps the many tests that compare `headline` by equality unchanged (for example `tests/skills/test_issue_estimate_apply.py:1232-1236`).
- **FR-004.** WHERE and WHAT, text changes (exact new wording in `## Item 2 design in detail`, section "Docs that change"): `SK/refs/estimate.md:33` (last sentence of the "Summary lines" intro), `SK/refs/estimate.md:40` (the `- spec-route:` row of the ownership table, phase 2 and phase 3 cells), `SK/refs/estimate.md:63` (the sentence "The `spec-route:` line stays as the accuracy worker wrote it."), `SK/refs/claim.md:64` (Step 4b, the clause "`spec-route:` stays as the worker wrote it"), `SK/SKILL.md:104` (the parenthetical "(`spec-route:` stays as the worker wrote it)"), and the Phases paragraph of the `estimate_lookup.py` module docstring (`:247-262`). Unchanged on purpose: `SK/refs/claim.md:61` (the worker's own rule), `SK/refs/claim.md:82` (failure rule f still leaves all three lines alone), `SK/templates/issue-summary.md:10`, `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`.
- **FR-005. [OWNER]** WHERE: `_raise_route` and the FR-004 texts. WHAT: the raise is one-way. A `brainstorm` route is never lowered to `design` by code, whatever the estimate says (for example the worker wrote `complex` and `brainstorm`, and the estimate writes `medium`). Recommended default: one-way, as written. Rationale: `design` needs two facts (Simple or Medium, and a stated acceptance criterion, `SK/refs/claim.md:61`); the estimate supplies only the first, and `brainstorm` followed by `/sc:design` is a superset of `design` (it costs one extra step), while a wrong `design` skips the step the Complex rule requires. Owner alternatives: (b) also lower `brainstorm` to `design` when the estimate writes `simple` or `medium` and `criteria.md` holds at least one bullet; this needs the criteria handoff to run before Step 4b, which it does not today (`SK/refs/claim.md:86` runs it after the worker returns, outside Step 4b), so (b) is a larger change.
- **FR-006.** WHERE: `_raise_route`. WHAT: a complex result goes to `brainstorm` even when the issue states a "Done when" list or other acceptance criterion. The function reads no criterion. Rationale: the rule text already says "always for Complex" (`SK/templates/issue-summary.md:10`, `SK/refs/claim.md:61` "every Complex issue, is `brainstorm`"); the code applies the existing rule and adds none.

### Item 3: the table header shows null and illustration values

- **FR-007.** WHERE: `PKG/cli/estimate/estimate_table.py`, `build`, the `policies` dict (`:119-125`). WHAT: remove the keys `primary_idle_s` and `clock_end`, and rename `range_quantiles` to `stored_quantiles` with the same value (`list(policy["range_quantiles"]["illustration"])`, which is the quantile set the table stores for every class, p25, p50 and p75). The header `policies` then holds exactly `gap_rule`, `idle_thresholds_s` and `stored_quantiles`. Also update the module docstring (`:1-13`) with one sentence: "The header never holds an owner value of the constants block: the lookup reads those from `refs/estimate.md` at claim time." Rationale: the owner values live only in the constants block, which the owner edits with no rebuild and no code change (`SK/refs/estimate.md:71`), and `definitions_hash` deliberately ignores that block (`estimate_table.py:15-22`, `:50-69`). Copying the values into the header at build time (the other option) would be correct on the day of the build and silently wrong after the next owner edit, which is the same stale-copy defect as item 2. The lookup reads only `idle_thresholds_s` from `policies` (`estimate_lookup.py:930-943`, `:1414`), so dropping and renaming the other keys changes no claim result.
- **FR-008.** WHERE: `SK/data/estimate-table.json`. WHAT: regenerate it with the CLI, after every edit of `SK/refs/estimate.md` in this change (FR-004, FR-010), because the lookup refuses the table when the definitions hash differs (`estimate_lookup.py:973-976`, basis `no table: definitions changed since table <date>`). Command, from the repository root: `uv run <cli> estimate build-table --snapshot .dev/estimation/dataset/941292874988 --source-commit bc5a7a435d86c50389796119ee8adba282dd540e --adopted-arm class-median`. The source commit is the value the header holds today (it exists on origin/integration), so the `snapshot 2026-11-30 bc5a7a4` text of every basis line is unchanged. Only `definitions_sha256` and the three `policies` keys may differ from today's file; `families` must be byte-equal. Rationale: the file says "the same arguments give the same bytes" (`estimate_table.py:13`); a hand edit would break that.

### Item 4: the headline prints the class median unrounded

- **FR-009.** WHERE: `SK/scripts/estimate_lookup.py`, `_headline`, the class p50 branch (`:1484`). WHAT: format the class p50 with the existing `_show` (`:765-769`, two decimals at most, ROUND_HALF_UP, no trailing zeros) instead of `format_decimal`, so the headline and the `p50` of the basis line (`_class_basis`, `:1280`) print the same digits (5.079722 becomes `5.08`). The `Total:` branch (`:1477`) keeps `format_decimal`, because the phase 2 rule is "equal to `Total:`" (`SK/refs/estimate.md:39`) and the Total is an exact sum of worker pieces. No new helper. Rationale: one formatting function for one figure shown in two places; research finding 4 (published medians are rounded) supports two decimals, and two decimals match the basis line that already exists.

### Item 5: complex classes show working hours, not planning hours

- **FR-010. [OWNER]** WHERE: `SK/refs/estimate.md`, the Phases paragraph (`:63`), inserted right after the sentence that ends "else as the breakdown `Total:`." WHAT: add the text of `## Item 2 design in detail`, section "Item 5 sentences" (two sentences: the class p50 is working time and not a planning size; today only complex classes reach the floor, so the 16 hour check of `refs/claim.md` Wave 5 step 3 changes no level, and when a not-complex Feature class reaches the floor that check reads working time). No relabel of the headline line. Recommended default: document only. Rationale: the headline grammar is fixed and parsed (`SK/refs/estimate.md:44`, `SK/refs/claim.md:107` reads the hours), so a relabel is a breaking change for every reader; research finding 5 says the usual fix for the cycle-time versus estimate confusion is to name which quantity a figure is. Fact behind the second sentence, read from the shipped table at the primary threshold 900 s with floor 3: Feature complex n=3 p50 6.736667, pooled complex n=5 p50 5.079722, Bug not-complex n=1, pooled not-complex n=1, Feature not-complex n=0; so only complex classes give a class p50 today. Owner alternative: change the launch level rule to read the breakdown `Total:` instead of the headline; out of this pull request's scope (NG-7).

### Item 6: the dataset rebuild refused

- **FR-011. [OWNER]** WHERE: `EV/dataset-rebuild-20261203.md`, a new last section `## Decision (issue 1183)`, appended after line 136; the refusal record above it stays byte-equal. WHAT: three statements: (1) the refusal is the hash guard working as designed (`PKG/cli/estimate/rebuild.py:145-166`): one input, the git-ignored `survey-local.json`, no longer hashes to the value the committed manifest records; (2) the probable cause (commit `6e3cad939` rewrote the local file on 2026-12-01, `:33`) cannot be proven, because the old content is not stored, so no further investigation is planned; (3) a rebuild of `4af79006e845` will keep refusing, and the fresh build of `:41-49` is the supported path for a new snapshot until a first snapshot is taken whose local survey file is unchanged. Recommended default: leave the refusal as is and record this decision; nothing in `refs/estimate.md` (a file loaded into every claim, where dataset maintenance does not belong). Rationale: the "Done when" accepts "left as they are by decision"; the only cheaper alternative (re-hash the local file into the old manifest) would erase the evidence the guard exists to protect.
- **FR-012. [OWNER]** WHERE: `PKG/cli/estimate/rebuild.py`, the `RebuildError` raised at `:163-166`. WHAT: keep the message prefix "the inputs read for the rebuild differ from the hashes of the first snapshot" and append `: ` plus the sorted names of the keys of `source_hashes` (of `manifest.json`, which is committed and public) whose values differ between the first and the new manifest, plus the fixed words `transcript interval file` when that hash differs without `--rescan-transcripts`, plus the fixed words `non-public raw folders` when the `manifest-local.json` comparison fails. No key name of `manifest-local.json` is printed (those may name non-public repositories, `estimate_table.py:38-43`). Recommended default: build it (about ten lines). Rationale: the 3 Dec refusal needed a throw-away diagnostic script (`EV/dataset-rebuild-20261203.md:19`) to find the one differing input; naming it in the error makes the next refusal self-explaining. Owner alternative: skip it and keep FR-011 only.

### Item 7: five minor review notes

- **FR-013. (note 7a, fix)** WHERE: `SK/scripts/estimate_lookup.py` module docstring, `:258-260`. WHAT: the phrase "else (no level reaches it) to the Total" becomes "else (no level reaches the floor, or the table header's ``adopted_arm`` is null) to the Total", matching `_headline` (`:1478-1484`) and `SK/refs/estimate.md:63`.
- **FR-014. (note 7b, fix)** WHERE: `tests/skills/test_issue_estimate_record.py`, `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` (`:486-511`), after the `working_time` line (`:502`). WHAT: add `assert (record["overhead"] is None) == record["thin"]`. This restores the assertion commit `bc5a7a435` removed (old line `assert record["working_time"] is None and record["overhead"] is None`) in a form valid in every phase: `class_figures` always returns an overhead dict for a class that is not thin (`estimate_lookup.py:1087-1105`), and `_look_up` sets it only then (`:1447-1449`).
- **FR-015. (note 7c, fix)** WHERE: `PKG/cli/estimate/rebuild.py`, module docstring (`:1-11`). WHAT: add the CLI form `uv run <cli> estimate rebuild <first snapshot id> [--rescan-transcripts] [--projects <folder>]` (options at `PKG/cli/estimate/cli.py:67-88`) and one sentence: "With `--rescan-transcripts` the session transcripts are scanned again and the new interval file replaces the first snapshot's; every other input hash must still equal the first snapshot's (see `rebuild`)." The existing sentence about reading the interval file of the first snapshot is qualified with "without `--rescan-transcripts`".
- **FR-016. (note 7d, fix)** WHERE: `EV/band-simple-medium.md`, the "Reproduction" section (`:22-26`). WHAT: add the literal command line: "Save the block below as `band.py` in a scratch folder outside the repository and run `uv run python -I <scratch folder>/band.py` from the repository root (the paths in the script are relative to the root)."
- **FR-017. (note 7e, fix)** WHERE: `EV/dataset-rebuild-20261203.md:47` and its quoted copy `EV/launch-before-after.md:154`. WHAT: replace `.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` with `.dev/tasks/done/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py` in both lines (the file exists at the `done` path; the `to-do` folder does not exist). Both lines are changed so the quote, which `EV/launch-before-after.md:148` says is "Copied unedited", still equals its source.

### Delivery

- **FR-018.** WHERE: the dev checkout. WHAT: after the edits, run `make sync-dev` and `make verify-sync`; stage only files under `src/`, `tests/` and `.dev/` (FR-011, FR-016, FR-017 and the design artifacts), never the sync-dev mirror folder, and never `.dev/issues/`. Run `uv run pytest tests/skills/test_issue_estimate_apply.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_estimate_record.py tests/skills/test_issue_estimate_constants.py tests/issue_pipeline/test_brief.py tests/estimate -v` and then `make test`.
## Item 2 design in detail

### The mapping

Inputs: the complexity word that `apply` wrote in this call (`headline["complexity"]`, `estimate_lookup.py:1496-1500`) and the route word of the one `- spec-route:` line. The route word is the first whitespace-separated token after `- spec-route:`.

| Complexity written by this `apply` | Route word on the line | Result line | `spec_route` output |
|---|---|---|---|
| `complex` | `design` | raised line (below) | `{"changed": true, "from": "design", "to": "brainstorm"}` |
| `complex` | `brainstorm` | unchanged | `{"changed": false, "cause": "already brainstorm"}` |
| `complex` | anything else, or no token | unchanged | `{"changed": false, "cause": "route word is not design or brainstorm"}` |
| `complex` | zero lines or two or more lines start `- spec-route:` | unchanged | `{"changed": false, "cause": "not exactly one spec-route line"}` |
| `simple` or `medium` | any | unchanged (FR-005, no downgrade) | `null` |
| none written (phase 1, failure rule f, no structural word, band null, `Complexity:` line count not 1) | any | unchanged | `null` |

The worker's rule maps Simple or Medium with a stated acceptance criterion to `design` and everything else to `brainstorm` (`SK/refs/claim.md:61`). The code applies only the half that the estimate changes: `complex` forces `brainstorm`. The other half (criterion stated or not) stays the worker's judgment.

The unreadable-route row needs no raise: the launch prompt sends every route that is not `design` to `/sc:brainstorm` (`SK/templates/launch-prompt.md:59`, "when `issue-summary.md` has the line `spec-route: design`, otherwise `/sc:brainstorm`").

### Where the derivation lives, and why there

In `estimate_lookup.py`, inside `apply`, as the pure function `_raise_route` (FR-002). Not in the claim step prose, and not in the readers.

- One writer: `apply` already owns the `Complexity:` line in phases 2 and 3 (`SK/refs/estimate.md:38`). The derived line changes in the same in-memory text and reaches disk in the one atomic write of `_finish` (`:1568-1583`, write to a scratch file, then `replace`).
- Not in the readers: deriving at read time (research finding 1, shape b) would need the same rule in `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421` and the coordinator's reading for `brief.build` (`PKG/cli/issue_pipeline/brief.py:174-176`). Three readers, two of them prose an agent follows, is the two-places-to-keep-in-sync shape the seed brief warns about.
- Pure function: `_raise_route` takes text and returns text plus the output value, so it is unit-tested without a table, a registry or a run folder, and a later rule (for example FR-005 alternative b) extends one function.

### The raised line

`<SEP>` below is the separator the template line already uses (`SK/templates/issue-summary.md:10`): a space, the character U+2014, a space.

The input line matches `^- spec-route:[ \t]*design(?P<rest>[ \t].*)?$`. Let `reason` be `rest` with leading spaces, tabs, U+2014 characters and `-` characters removed, and trailing whitespace removed. The output line is:

`- spec-route: brainstorm<SEP>raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm; the accuracy worker wrote design` followed by `: <reason>` when `reason` is not empty.

Example, the fixture of `tests/skills/test_issue_estimate_apply.py:92` (`- spec-route: design - a reason`) becomes `- spec-route: brainstorm<SEP>raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm; the accuracy worker wrote design: a reason`.

Properties the tests pin:

- The raised line never contains the text `spec-route: design`, so the two readers that test for that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) read it as brainstorm.
- The worker's reason is kept verbatim after `wrote design: ` (research finding 1: the worker's reason is a point-in-time judgment; it is replaced as the route but kept as a record).
- A second `apply` on the raised summary finds `brainstorm` and changes nothing, so the "second run gives the same bytes" rule of the docstring (`:241`) still holds.
- No other line moves; the line keeps its position above the marker block (`tests/skills/test_issue_estimate_claim_wiring.py:202`).

### When the estimate job fails or Complexity cannot be read

- Failure rule f (`SK/refs/claim.md:82`): `apply` takes the early path (`estimate_lookup.py:1544-1548`) and never calls `_headline`, so `_raise_route` is not reached; `spec_route` is `null`; all three lines stay byte-equal. The rule text of `:82` does not change.
- No structural word, a null band with a not-complex word, or a summary without exactly one `- Complexity:` line: `_headline` returns `complexity: null` (`:1487-1500`), so no raise.
- Two `- Complexity:` or two `- Effort estimate:` lines: `apply` refuses before any change (`_refusal`, `:1347-1355`); nothing is written.
- A record already in the run folder with other bytes: `apply_estimate` restores the summary bytes it read before (`:1693-1698`, `:1728-1733`), which also undoes the raise. The summary and the record stay consistent.
- Known gap, not closed here: a worker that itself wrote `Complexity: complex` with `spec-route: design` (a breach of its own rule) keeps that pair when the estimate job fails. See `## Open questions remaining`, Q-2.

### Effect on `--stage spec` claims versus claims without a stage

- `--stage spec` (the watcher path): the route floor does not run (`SK/refs/claim.md:104`, step 2a, "without `--stage` only"; `route_floor.py:297-298` returns `not-applicable` with reason `stage` for a rendered stage block). The launch prompt spec block (`SK/templates/launch-prompt.md:59`) and, at level `none`, the coordinator's brief row `spec-design` or `spec-brainstorm` (`brief.py:174-176`, `PKG/core/WORKER-CONTRACT.md:421`) are the only route guards, and both read the line. After FR-002 an issue that the estimate calls complex starts at `/sc:brainstorm`. This is the case the issue names.
- Without `--stage`: `/sc:recommend` and the default chain row run in Wave 5, after Step 4b (`SK/refs/claim.md:102`), so they already see the new `Complexity:` word; for a feature of medium or complex complexity the route floor forces `/sc:brainstorm` then `/sc:design` before any build step (`route_floor.py:198-203`, `:225-243`). The floor does not apply to a bug (`route_floor.py:203`), so for a complex bug the raised line is the only written route signal. FR-002 changes no step list of a no-stage claim; it makes the summary agree with the step list.
- Ordering with the handoff: Wave 8 stores the sha256 of `issue-summary.md` (`SK/refs/claim.md:165-167`). The raise happens in Wave 4 Step 4b, before that hash is taken, so the coordinator's hash check sees the raised file.

### Docs that change (exact new wording)

1. `SK/refs/estimate.md:33`, replace the sentence "The `spec-route:` line depends on complexity, but no step of the claim derives it again after the switch yet, so it stays as the accuracy worker wrote it." with: "The `spec-route:` line depends on complexity. The accuracy worker writes it; when the lookup script sets `Complexity:` to `complex`, it raises a `spec-route: design` line to `brainstorm` in the same write, because every Complex issue goes to brainstorm, and it never lowers `brainstorm` to `design`."
2. `SK/refs/estimate.md:40`, the row becomes: ``| `- spec-route:` | accuracy worker | accuracy worker; the lookup script raises `design` to `brainstorm` when it sets `Complexity:` to `complex` | same |``.
3. `SK/refs/estimate.md:63`, replace "The `spec-route:` line stays as the accuracy worker wrote it." with: "The `spec-route:` line keeps the accuracy worker's route, except that a `design` route is raised to `brainstorm`, with the worker's reason kept on the line, when the lookup script sets the `Complexity:` line to `complex` (see Summary lines)."
4. `SK/refs/claim.md:64`, replace "`spec-route:` stays as the worker wrote it, and a line the estimate cannot set keeps the worker's rubric value." with: "when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers a `brainstorm` route, and a line the estimate cannot set keeps the worker's rubric value."
5. `SK/SKILL.md:104`, replace "(`spec-route:` stays as the worker wrote it)" with "(and raise a `spec-route: design` line to `brainstorm` when the new `Complexity:` is `complex`)". The later clause "never stops the claim or changes `Complexity:`, `Effort estimate:` or `spec-route:`" (about a failure) stays.
6. `SK/scripts/estimate_lookup.py` docstring, Phases paragraph (`:247-262`), add after "A line the summary does not have is not added.": "In phases 2 and 3, when this call sets the Complexity line to ``complex`` and the summary holds exactly one ``- spec-route:`` line whose route word is ``design``, that line is raised to ``brainstorm`` and the worker's reason is kept on it (output key ``spec_route``); a ``brainstorm`` route is never lowered." Add `spec_route` to the output list at `:272-273`.

Edits 1 to 3 change the definitions hash, so FR-008 (regenerate the table) runs after them.

### Item 5 sentences (FR-010)

Inserted in `SK/refs/estimate.md:63` after "else as the breakdown `Total:`.":

"The class p50 is working time as defined under time basis, the median active hours that past claims of the class took, and not a planning size: it is often several times smaller than the hours a worker would plan for the same issue. Today only complex classes reach the floor, so the 16 hour check of the launch level rule (`refs/claim.md`, Wave 5 step 3) changes no level, because a complex feature is `worktree` and a bug is `full` at any hours; when a not-complex Feature class reaches the floor, that check reads its working-time p50 in place of the `Total:`."

No figure is written into the ref (it would go stale at the next table build); the figures stay in `EV/launch-before-after.md:140-142` and the issue body.

### Existing tests and docs that must change for item 2, and how

| File and place | Today | Change |
|---|---|---|
| `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | asserts the Step 4b text "... `Complexity:` line from the estimate; `spec-route:` stays" | assert the new clause of Docs edit 4, from "and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises a `spec-route: design` line to `brainstorm`"; update the comment at `:111` |
| `tests/skills/test_issue_estimate_claim_wiring.py:123` | failure text keeps all three lines | unchanged (rule f unchanged) |
| `tests/skills/test_issue_estimate_claim_wiring.py:520-531` (end-to-end, phase 3, summary `medium` plus `spec-route: design<SEP>it states an acceptance criterion` (`:296`), estimate `complex`) | outside the block only two lines change; `spec-route` byte-equal at `:527-528` | `expected` also replaces the route line with the raised line; the loop at `:527` keeps only `Type`; add `assert "spec-route: design" not in after` and `assert result["spec_route"] == {"changed": True, "from": "design", "to": "brainstorm"}` |
| `tests/skills/test_issue_estimate_claim_wiring.py:595-596` (failure rule f) | three lines byte-equal | unchanged; add `assert result["spec_route"] is None` |
| `tests/skills/test_issue_estimate_apply.py:48-62` `RESULT_KEYS` | 13 keys | add `"spec_route"` |
| `tests/skills/test_issue_estimate_apply.py:1242` | `text.count("- spec-route:") == 1  # never the lookup script's line` | keep the count; replace the comment with "one line: raised in place, never added"; add the exact raised-line assertion for the `design - a reason` fixture |
| `tests/issue_pipeline/test_brief.py:103-112` | name says the route is "not decided by code" | rename to `test_the_spec_judgment_is_recorded_in_issue_summary_and_only_raised_by_the_estimate`; docstring states that the worker writes the route and the lookup script may only raise `design` to `brainstorm`; the five assertions stay (the template and `refs/claim.md:61` do not change) |
| `SK/refs/estimate.md:33`, `:40`, `:63`; `SK/refs/claim.md:64`; `SK/SKILL.md:104`; `estimate_lookup.py:247-274` | "stays as the worker wrote it" | the Docs edits 1 to 6 above |
## Tests

New tests (N) and changed tests (C). Each row gives the assertion that fails when the behaviour regresses. Fixtures reuse the builders already in the file (`_write_env`, `_apply`, `_line`, `SUMMARY`, `OWNERS` in `tests/skills/test_issue_estimate_apply.py`; `_claim`, `_step_d` in `tests/skills/test_issue_estimate_claim_wiring.py`).

### Item 2 (FR-002 to FR-006)

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-01 N | `tests/skills/test_issue_estimate_apply.py` | `test_a_complex_estimate_raises_a_design_route_and_keeps_the_reason` (phase 3 and phase 2, parametrized; `SUMMARY` has `medium` and `- spec-route: design - a reason`; classify word `complex`) | `_line(text, "spec-route") == "- spec-route: brainstorm" + SEP + "raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm; the accuracy worker wrote design: a reason"`, with `SEP = " \N{EM DASH} "` defined once in the test file and `result["spec_route"] == {"changed": True, "from": "design", "to": "brainstorm"}` and `"spec-route: design" not in text` |
| T-02 N | same file | `test_a_brainstorm_route_is_never_lowered` (summary `complex` plus `- spec-route: brainstorm - x`, word `not-complex`, band 4, phase 3) | the route line is byte-equal before and after, and `result["spec_route"] is None` (FR-005) |
| T-03 N | same file | `test_a_complex_estimate_leaves_a_brainstorm_route_alone` | route line byte-equal; `result["spec_route"] == {"changed": False, "cause": "already brainstorm"}` |
| T-04 N | same file | `test_two_route_lines_are_left_alone_with_a_cause` (two `- spec-route:` lines, word `complex`) | both lines byte-equal; `result["spec_route"]["cause"] == "not exactly one spec-route line"`; `result["status"] == "ok"` (no refusal is added) |
| T-05 N | same file | `test_an_unreadable_route_word_is_left_alone` (`- spec-route: maybe`) | line byte-equal; cause `"route word is not design or brainstorm"` |
| T-06 N | same file | `test_the_route_raise_is_idempotent` | a second `_apply` gives byte-identical summary bytes and `spec_route == {"changed": False, "cause": "already brainstorm"}` |
| T-07 N | same file | `test_no_raise_when_apply_did_not_write_the_complexity_line` (parametrized: phase 1; summary with no `- Complexity:` line; failure path with an invalid `validated.json`) | route line byte-equal and `result["spec_route"] is None` |
| T-08 N | same file | `test_raise_route_is_a_pure_function` (calls `el._raise_route` directly on a three-line text with `"complex"`, `"medium"` and `None`) | returns the raised text only for `"complex"`; for the other two returns the input text unchanged and `None` |
| T-09 C | `tests/skills/test_issue_estimate_apply.py:48-62` | `RESULT_KEYS` | `set(result) == RESULT_KEYS` (`:296`, `:1537`) fails if `spec_route` is dropped |
| T-10 C | `tests/skills/test_issue_estimate_apply.py:1226-1242` | `test_phase_2_sets_the_total_and_a_complex_word` | adds the exact raised-line assertion; `text.count("- spec-route:") == 1` stays |
| T-11 C | `tests/skills/test_issue_estimate_claim_wiring.py:452-548` | `test_end_to_end_filter_agent_output_lookup_and_apply` | `outside_after == expected`, where `expected` now also swaps the route line for the raised line; `result["spec_route"]["changed"] is True` |
| T-12 C | `tests/skills/test_issue_estimate_claim_wiring.py:573-598` | `test_failure_rule_a_not_valid_validated_file_gives_the_estimate_job_basis` | adds `result["spec_route"] is None` next to the byte-equal check of the three lines |
| T-13 C | `tests/skills/test_issue_estimate_claim_wiring.py:111-121` | the Step 4b text test | the needle of Docs edit 4 is in Wave 4; `"`spec-route:` stays" not in wave4` |
| T-14 N | `tests/skills/test_issue_estimate_claim_wiring.py` | `test_the_ownership_table_names_the_raise` | the `- spec-route:` row of `SK/refs/estimate.md` contains "raises `design` to `brainstorm`" and the file no longer contains "no step derives it"; `SK/SKILL.md` no longer contains "(`spec-route:` stays as the worker wrote it)" |
| T-15 C | `tests/issue_pipeline/test_brief.py:103-112` | renamed test | its five existing assertions stay; they fail if the worker's own rule text in the template or `refs/claim.md:61` is lost |

### Item 3 (FR-007, FR-008)

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-16 C | `tests/estimate/test_estimate_table.py:36-42` | `POLICY_FIELDS` | becomes `{"gap_rule", "idle_thresholds_s", "stored_quantiles"}`; `set(header["policies"]) == POLICY_FIELDS` (`:115`) fails if an owner key comes back |
| T-17 C | `tests/estimate/test_estimate_table.py:112-121` | `test_header_has_exactly_the_listed_fields` | `:119-121` become `header["policies"]["stored_quantiles"] == ["p25", "p50", "p75"]` and `"primary_idle_s" not in header["policies"]` and `"clock_end" not in header["policies"]` |
| T-18 N | `tests/estimate/test_estimate_table.py` | `test_no_header_holds_an_owner_value_of_the_constants_block` (built table and `SHIPPED`) | for every key of the `estimate_constants` block parsed from `DEFINITIONS`, the key is in neither `header` nor `header["policies"]` (no exception is needed: after FR-007 none of the ten keys of `SK/refs/estimate.md:75-86` is a header key) |
| T-19 C | `tests/estimate/test_estimate_table.py:218-221` | `test_shipped_table_exists_and_is_valid_json` | adds `set(table["header"]["policies"]) == POLICY_FIELDS`, so a shipped file that was not regenerated fails |
| T-20 existing | `tests/estimate/test_estimate_table.py:224-230` | `test_shipped_table_matches_the_registry_and_the_definitions` | already fails if `SK/refs/estimate.md` is edited (FR-004, FR-010) and the table is not regenerated (FR-008); no change needed, named here because it is the guard of the ordering |
| T-21 C | `tests/skills/test_issue_estimate_apply.py:207-212` | the header fixture | uses the new `policies` shape (`gap_rule`, `idle_thresholds_s`, `stored_quantiles`); all lookup tests must still pass, which proves the lookup never read the dropped keys |

### Item 4 (FR-009)

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-22 C | `tests/skills/test_issue_estimate_apply.py:1342-1354` | rename to `test_phase_3_with_a_non_integer_p50_prints_two_decimals_like_the_basis` | `_line(text, "Effort estimate") == "- Effort estimate: 4.28 hours"` and `"p50 4.28" in result["basis"]` |
| T-23 N | same file | `test_the_headline_p50_rounds_half_up` (p50 `4.285`) | headline `"- Effort estimate: 4.29 hours"` (ROUND_HALF_UP, the rule of `_show`) |
| T-24 N | same file | `test_phase_2_total_headline_stays_exact` (pieces summing to `7.125`) | headline `"- Effort estimate: 7.125 hours"`, so the Total is never rounded |
| T-25 C | `tests/skills/test_issue_estimate_apply.py:806` and `:739` test | `test_every_class_of_the_shipped_table_gets_the_phase_3_headline_under_the_shipped_constants` | `p50 = el._show(Decimal(str(entry["active_hours"]["p50"])))` in place of `el.format_decimal(...)`; the existing `effort == f"- Effort estimate: {p50} hours"` then fails if the headline goes back to six decimals |

### Item 6 (FR-012, only if the owner keeps it)

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-26 C | `tests/estimate/test_rebuild.py:149-175` | `test_a_changed_raw_page_still_raises_and_leaves_no_pending_folder` | `match="differ from the hashes"` stays; add `match` on the name of the changed `source_hashes` key (the raw folder key of `REPO`) |
| T-27 N | `tests/estimate/test_rebuild.py` | `test_the_refusal_names_no_non_public_key` (a world where only `manifest-local.json` differs) | the message ends with `non-public raw folders` and contains no key of `manifest-local.json` |

### Item 7 (FR-013 to FR-017)

| # | File | Test | Assertion that fails on regression |
|---|---|---|---|
| T-28 C | `tests/skills/test_issue_estimate_record.py:486-511` | `test_cli_record_against_the_shipped_files_when_the_real_registry_exists` | `(record["overhead"] is None) == record["thin"]` (FR-014) |
| T-29 N | `tests/skills/test_issue_estimate_apply.py` (static checks section, after `:1713`) | `test_docstring_names_both_headline_fallbacks` | `el.__doc__` contains "``adopted_arm`` is null" (FR-013) |
| T-30 N | `tests/estimate/test_rebuild.py` | `test_module_docstring_names_the_rescan` | `rebuild.__doc__` contains `--rescan-transcripts` (FR-015) |
| T-31 none | `EV/band-simple-medium.md`, `EV/dataset-rebuild-20261203.md`, `EV/launch-before-after.md` | none: evidence prose is not under `testpaths` (`pyproject.toml:108`). Check by command in review: `grep -c "tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450" .dev/estimation/evidence/*.md` prints 0 for every file, and `grep -c "uv run python -I" .dev/estimation/evidence/band-simple-medium.md` prints at least 2 | |
## Item 1 text

The coordinator posts the block below, unchanged, as a new comment on issue 721 (FR-001). It corrects the comment of 1 Dec 2026, which said the switch waits for shadow data. Every statement in it is read from `SK/refs/estimate.md:63` and `EV/estimator-status.md:38-40`, `:54`.

```text
Owner decision of 3 December 2026, recorded here because this issue's earlier comment (1 December 2026, after pull request 982) said the switch "waits for shadow data".

The owner decided on 3 December 2026 not to wait for shadow data. There is no earlier estimator, so the class figure has nothing to beat: the acceptance margin, the confusion cap and the minimum evaluable coverage of the proposal are not applicable, no back-test gate was built, and adoption does not wait for prospective shadow records. The same decisions set the owner values of the constants block and stand as the approval of the switch.

What shipped on that basis, in pull request 1181 (merged 4 December 2026, commit 2a73d55):
- Phase 2, the switch: the claim takes its Complexity word from the evidence-based estimate (complex for a change that spans two or more subsystems or carries the security or data-migration flag, else simple or medium by the 4 hour band on the breakdown total).
- Phase 3, adoption: the claim's Effort estimate is the class median of working hours (active time at the 900 second idle threshold) when the class reaches the floor of 3 records, else the worker breakdown total.

Where it is written down: refs/estimate.md of the sc-issue-protocol skill (section Phases), .dev/estimation/evidence/estimator-status.md (section 3) and .dev/estimation/policy.json (the three entries marked "not applicable: no earlier estimator, owner decision 3 Dec 2026").

Claims still compute, record and report an estimate, so shadow records accumulate as claims run. Follow-ups from the review of pull request 1181 are in issue 1183.
```

## Files touched

Source (edited under `PKG/`, mirrored by `make sync-dev`, mirror never staged):

| File | Requirements |
|---|---|
| `SK/scripts/estimate_lookup.py` | FR-002, FR-003, FR-004 (docstring), FR-009, FR-013 |
| `SK/refs/estimate.md` | FR-004 (`:33`, `:40`, `:63`), FR-010 |
| `SK/refs/claim.md` | FR-004 (`:64`) |
| `SK/SKILL.md` | FR-004 (`:104`) |
| `SK/data/estimate-table.json` | FR-008 (regenerated by the CLI, never hand-edited) |
| `PKG/cli/estimate/estimate_table.py` | FR-007 |
| `PKG/cli/estimate/rebuild.py` | FR-012 (if kept), FR-015 |

Tests:

| File | Tests |
|---|---|
| `tests/skills/test_issue_estimate_apply.py` | T-01 to T-10, T-21 to T-25, T-29 |
| `tests/skills/test_issue_estimate_claim_wiring.py` | T-11 to T-14 |
| `tests/skills/test_issue_estimate_record.py` | T-28 |
| `tests/issue_pipeline/test_brief.py` | T-15 |
| `tests/estimate/test_estimate_table.py` | T-16 to T-19 |
| `tests/estimate/test_rebuild.py` | T-26, T-27 (if FR-012 is kept), T-30 |

Evidence and records (`.dev/`, staged):

| File | Requirements |
|---|---|
| `EV/dataset-rebuild-20261203.md` | FR-011 (new last section), FR-017 (`:47`) |
| `EV/launch-before-after.md` | FR-017 (`:154`) |
| `EV/band-simple-medium.md` | FR-016 |

Not touched, named because a reader might expect them: `SK/templates/issue-summary.md`, `SK/templates/launch-prompt.md`, `PKG/core/WORKER-CONTRACT.md`, `PKG/cli/issue_pipeline/brief.py`, `PKG/cli/issue_pipeline/route_floor.py`, `.dev/estimation/tools/launch_before_after.py` (it calls `_headline`, whose signature FR-002 keeps; its output for class rows changes from six decimals to two through FR-009, and it is not under `testpaths`), `EV/estimator-status.md`.

Estimated diff: about 60 changed lines of source, about 200 lines of tests, one regenerated JSON file (header lines only), about 25 lines of evidence prose.

## Risks and rollback

| Risk | Likelihood and evidence | Mitigation | Rollback |
|---|---|---|---|
| R-1. The table is not regenerated after the `refs/estimate.md` edits, so every claim gets `no table: definitions changed since table 2026-11-30` and falls back to the worker breakdown total | high if forgotten: the lookup compares the hash on every claim (`estimate_lookup.py:973-976`) | FR-008 runs last among the edits; T-20 already fails on a mismatch; T-19 fails on an old header shape | revert the pull request; the old table and the old refs agree with each other |
| R-2. A reader that tests for the literal `spec-route: design` misreads the raised line | low: the raised line never contains that text (pinned by T-01); the two prose readers test for presence of that text (`SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`) | T-01 | revert `_raise_route`; summaries written before the revert keep their raised line, which every reader treats as brainstorm |
| R-3. Rounding to two decimals flips the 16 hour launch check | only for a class p50 in (16, 16.005): it prints `16` and passes `16 hours or less` (`SK/refs/claim.md:107`). No class p50 is above 6.74 at 900 s today | accepted; noted here so a later reader can find it | revert FR-009 |
| R-4. The dropped header keys are read by a tool outside the lookup | low: the only reader of `policies` in `PKG/` and `tests/` is `parse_table` and `_look_up` (`estimate_lookup.py:930-943`, `:1414`), which read `idle_thresholds_s` only; the design spec under `.dev/brainstorms/20261128-211731-claim-estimate-evidence/` documents the old header but runs nothing | T-21 runs the whole lookup suite on the new header shape | revert FR-007 and FR-008 together |
| R-5. A raised route surprises a worker who wrote `design` on purpose for a complex issue | low: that pair already breaks the worker's own rule (`SK/refs/claim.md:61`) | the worker's reason stays on the line | owner may overrule FR-005 or the raise in a later issue |
| R-6. The `spec_route` key breaks a consumer that compares the whole apply output | low: the only whole-key comparisons are `RESULT_KEYS` in tests (`tests/skills/test_issue_estimate_apply.py:296`, `:1537`), updated by T-09; the shadow record keeps its schema (NG-5) | T-09 | revert FR-003 with FR-002 |
| R-7. FR-012 prints a name that should stay private | low: only keys of the committed `manifest.json` are printed; `manifest-local.json` keys never are | T-27 | drop FR-012 (it is independent of every other requirement) |

Rollback unit: the whole pull request reverts cleanly with `git revert` of its merge commit; FR-007 plus FR-008 must be reverted together, and FR-002 plus FR-003 plus FR-004 must be reverted together. No data migration, no change to stored shadow records, no change to the snapshot folders.

## Open questions remaining

- **Q-1. [OWNER] FR-005, downgrade.** Recommended default: never lower `brainstorm`. Yes to the default: a complex-by-worker issue that the estimate calls medium still starts with `/sc:brainstorm`. Alternative (b): lower it when the estimate writes simple or medium and the issue states an acceptance criterion; this needs the criteria handoff moved before Step 4b and is a separate change.
- **Q-2. Failure path consistency.** When the estimate job fails, a worker's own `complex` plus `design` pair stays (failure rule f, `SK/refs/claim.md:82`). Enforcing "complex means brainstorm" on every `apply` call, failure path included, would close it but changes rule f and widens this pull request; this spec leaves it open and recommends a follow-up issue only if a real claim shows the pair.
- **Q-3. [OWNER] FR-010, relabel.** Recommended default: document only. The alternative (change the launch level rule to read the breakdown `Total:`, or add a planning figure beside the headline) is a behaviour change that belongs to its own issue.
- **Q-4. [OWNER] FR-011 and FR-012, the refused rebuild.** Recommended default: record the decision in the evidence file (FR-011) and name the differing inputs in the error (FR-012). Answering "FR-011 only" removes T-26, T-27 and about ten lines from `rebuild.py`.
- **Q-5. Item 1 carrier.** This spec puts the comment text in the pull request description for the coordinator. If the coordinator prefers a file, the implementing worker can also write it to `.dev/issues/1183/issue-721-comment.md`; that folder is never staged, so the description stays the durable carrier.
- **Q-6. Source commit of the regenerated table.** FR-008 keeps `bc5a7a435d86c50389796119ee8adba282dd540e` so basis lines do not change. If the project's convention is that `source_commit` names the commit of the code that built the table (the commit message of `39780276f` suggests it names "the rebased phase 2 commit"), keeping the old value is correct; if the convention is the newest code commit, the basis text of every claim changes its short hash. Not verified beyond that commit message.
