# Reviewer 2 brief (persona: qa; UC-1 pre-execution review)

You are a read-only reviewer. You may Read, Grep and Glob; you run no shell command and change no file. Return your whole card as your final message (the orchestrator saves it). Audit whether the TASKLIST (plan) covers the DESIGN completely and whether each task can be verified as written.

- Plan (tasklist): `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/TASK-WF-designSpec-20261204-172756.md`
- Design (spec): `.dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/source.md` (its whole body is in your grounding hunks)
- Requirements the design points to: `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md`
- Your lens: coverage and acceptance. Audit the coverage matrix AGAINST the spec body in your grounding hunks; surface any requirement-bearing span absent from the matrix (parsed or inferred) as a finding. Then check, task by task, that the acceptance criteria are observable, can pass or fail for the stated reason, do not contradict each other (for example a test the plan itself leaves red at that point), and that every requirement named in the design (components C1 to C8, requirements FR-001 to FR-018, tests T-01 to T-28 as the design and requirements name them) has an owning task. Check also that the plan does not add requirements the design does not have.

Grading rule for each finding (by consequence, not by label): Blocking only if correcting it would change a named decision, required behaviour, acceptance check or quoted number the plan rests on (Decision), or a required deliverable/step is absent in substance (Missing), or following the plan would lose or expose data or break a safety boundary (Safety); give the affected task and evidence. A real defect nothing named rests on is Medium. A defect of form only (wording, a wrong label or line number on a true statement) is a Note. A zero-finding result is valid if you state what you checked. Every finding needs a `file:line` citation you Read yourself; findings you cannot ground are dropped. Mark claims you could not verify `[INFERRED]`.

Card shape: `## Verdict` (one line), `## Findings` (a table or list; each: id, grade, task, claim, evidence file:line, consequence), `## Checked and clean` (what you verified), and a last line `reviewer_model_self_report: <the model you run as>`.

## T1 card excerpt

Verbatim excerpt of the Tier 1 card (`artifacts/t1-card.md`), coverage and acceptance section:

- Parsed ids (regex `R-/REQ-/SPEC-/T-`, fences skipped): 23 test ids in the design (T-01..T-10, T-12..T-14, T-16..T-20, T-23..T-27). All 23 appear in the tasklist (exact match). `coverage_pct` 1.0.
- Inferred rows (Pass 2): 20 quote-pinned rows from the design's interface contracts (line numbers in `source.md`); 15 match a task by the containment rule (>= 0.6), 5 do not: INF-001 (`_raise_route` signature, 0.583), INF-011 (base-relative jq acceptance, 0.583), INF-015 (acceptance matrix of 16 rows as reviewer checklist, 0.417), INF-017 (stale table falls back to worker total, 0.545), INF-019 (evidence decision record, dated note, corrected paths, 0.444). `coverage_pct_union` 0.8837 (38 of 43).
- F3 (Note) The acceptance matrix of `merged-requirements.md` (16 rows) is named by the design as the reviewer's checklist but no task references it (INF-015).
- F2 (Medium) Task 6 deliberately leaves `tests/estimate/test_estimate_table.py -k shipped` and the apply test at lines 593 to 596 red until Task 13.
- No requirement was found silently dropped. FR-012 is withdrawn in the requirements and FR-014 appears only inside the range "FR-013 to FR-015" of the design; Task 11 covers it.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T17:28:03Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1183 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1183

### .dev/tasks/to-do/TASK-WF-designSpec-20261204-172756/source.md:1-203

````markdown
# Design: issue 1183 follow-ups to the evidence-based claim estimate (component design, spec format)

Grounding: index_state: fresh, checked_at 2026-12-04T13:25:11Z, worktree_root /home/coder/workspaces/worktrees/IronClaude/issue-1183, tools used: codegraph_status, codegraph_search, codegraph_callers, codegraph_impact, codegraph_node (symbolsOnly). Rows the graph could not show: `graph:unresolved` for the call of `_headline` by `.dev/estimation/tools/launch_before_after.py:132` (that tool loads the lookup script by path, so the graph has no edge; the call was found with Grep and the line was read). Every `file:line` below was read on 2026-12-04; graph rows were used only to locate code.

Input: `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (459 lines, from a three-round adversarial merge; its FR, T, R, Q and NG identifiers are used here as they are). Type: component. Stage: spec; this document designs, it contains no implementation code (patterns and signatures are interface contracts).

Paths: `PKG` = `src/superclaude`, `SK` = `src/superclaude/skills/sc-issue-protocol`, `LK` = `SK/scripts/estimate_lookup.py`, `ET` = `src/superclaude/cli/estimate/estimate_table.py`, `EV` = `.dev/estimation/evidence`.

Base note: the code and the graph were read at `94f406cbd`; the branch was then moved onto `origin/integration` at `048751421` (it had no commits of its own). Three files this design cites changed there: `SK/refs/claim.md` has 4 more lines from line 54 on, so `claim.md:N` is `claim.md:N+4` on the current base; `SK/SKILL.md:104` is now `:107`; `tests/skills/test_issue_estimate_claim_wiring.py` changed only after line 714, so its numbers hold. Every other file cited here is identical on both commits (diff of file names). The quoted texts did not change; locate by text. Nothing in the design depends on the new `--prepare` clause of the launch level rule (`claim.md:111`), except that "no `--pipeline`" there now also means "no `--prepare`".

## 1. What is being designed

Seven follow-ups to pull request 1181. Four of them change behaviour or data and so need a component design: the route raise (item 2), the header fill (item 3), the headline rounding (item 4) and the regenerated reference table that item 3 and the text edits force. The other three are text and evidence edits (items 1, 5, 6, 7) with no behaviour; they are in the component map so that nothing is left without an owner.

Two properties drive the design and are checked in section 8: (1) one writer per derived value, so a value that depends on another is rewritten by the same code in the same write; (2) the reference table is tied to the text of `SK/refs/estimate.md` by a hash, so every text edit of that file forces a table rebuild.

## 2. Component map

| ID | Component | Responsibility | Where (verified) | Consumers (verified) | Requirements |
|---|---|---|---|---|---|
| C1 | Route raise | After the estimate writes `Complexity: complex`, make the `- spec-route:` line say brainstorm | new constant `_ROUTE_LINE` beside `_COMPLEXITY_LINE` (`LK:706`); new function `_raise_route`; one call added in `_apply` after `LK:1552` | the single summary file written by `_finish` (`LK:1568`); readers of the line: Wave 5 step 2 text (`SK/refs/claim.md:103`), `templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`, `brief.build` at level `none` (`brief.py:173-176`) | FR-002 to FR-006 |
| C2 | Header build | Fill `primary_idle_s`, `clock_end`, `range_quantiles` of the table header from the constants block at build time | `build` (`ET:78`), `policies` dict (`ET:119-125`), `definitions_hash` (`ET:50`), a new private helper | `check_table` reads only `idle_thresholds_s` from the header (`LK:930-943`, `:1414`), so no claim result depends on the three values | FR-007 |
| C3 | Headline format | Print the class p50 with `_show` instead of `format_decimal` | `_headline` class-p50 branch (`LK:1484`); `_show` at `LK:765` | `_apply` (only production caller, `LK:1552`); `.dev/estimation/tools/launch_before_after.py:132` | FR-009 |
| C4 | Reference table (generated data) | Rebuild `SK/data/estimate-table.json` so its definitions hash matches the edited `SK/refs/estimate.md` | CLI `estimate build-table` (writes via `run`, `ET:132-148`) | `check_table` (`LK:960`) refuses a table whose hash differs (`LK:973-976`) | FR-008 |
| C5 | Definition and instruction text | State the new route rule and the item 5 paragraph where the old rule was stated | eight places: `SK/refs/estimate.md:33`, `:40`, `:63` (and the new paragraph after `:63`), `SK/refs/claim.md:64`, `SK/SKILL.md:104`, `docs/designs/issue-watcher-status-pipelines.md:77`, `EV/estimator-status.md:7`, the apply docstring (`LK:247-262`) | models that follow the skill text; tests that pin the text | FR-004, FR-010 |
| C6 | Evidence records | Decision record for the refused rebuild, dated-record note, corrected paths and command | `EV/dataset-rebuild-20261203.md`, `EV/launch-before-after.md`, `EV/band-simple-medium.md` | people reading the evidence | FR-009 (note), FR-011, FR-016, FR-017 |
| C7 | Minor fixes | Docstrings and the lost `overhead` assertion | `LK` docstring, `PKG/cli/estimate/rebuild.py:1-11`, `tests/skills/test_issue_estimate_record.py` | n/a | FR-013 to FR-015 |
| C8 | Tests | Pin each behaviour; update the two existing tests that go red | files named in section 7 | CI | all |

C1 and C3 touch one file (`LK`) and one function neighbourhood; they are independent in behaviour (the raise reads `headline["complexity"]`, the rounding changes `headline["hours"]`).

## 3. Interface contracts

### 3.1 C1 route raise

Signature (contract): `_raise_route(text: str, written: str | None) -> str`. Pure: no I/O, no globals except the compiled pattern.

Inputs: `text`, the summary text after `_headline` has rewritten the `Complexity:` and `Effort estimate:` lines; `written`, the value of `headline["complexity"]`, which `_headline` sets only when `_set_line` replaced exactly one `- Complexity:` line (`LK:1493-1500`). It is `"complex"`, `"simple"`, `"medium"` or `None`.

Output: `text` unchanged, or `text` with exactly one line replaced.

Pattern (contract, `re.MULTILINE`): `^- spec-route:[ \t]*(?P<value>(?P<word>[A-Za-z0-9_]+(?:-[A-Za-z0-9_]+)*)?.*?)[ \t\r]*$`. `word` is the first token; the test is `word == "brainstorm"` on the whole token. The trailing `\r` is part of the class so that a CRLF file never copies a carriage return into the raised line (checked in memory during the debate).

Preconditions for a change (all must hold): `written == "complex"`; `len(_ROUTE_LINE.findall(text)) == 1` (the same count rule as `_set_line`, `LK:1315-1319`); the one line's `word` is not exactly `brainstorm`.

Postcondition when it changes: the line becomes
`- spec-route: brainstorm — raised by the estimate: Complexity is complex, and every Complex issue goes to brainstorm (the worker wrote: <value>)`
where `<value>` is the old text after `- spec-route:` with outer spaces and tabs removed, copied as is. The separator is the template's: space, U+2014, space (`SK/templates/issue-summary.md:10`). The replacement goes through `_set_line`, whose substitution is a function (`LK:1319`), so a backslash or `\1` in the worker's text is copied literally.

Invariants: (I1) idempotent: a second call finds `word == "brainstorm"` and returns the text unchanged, so the worker's text is never nested; (I2) never lowers: no input makes the function write `design`; (I3) one line only: no other line moves; (I4) no output channel: no new key in the apply output, no field in the shadow record (NG-12).

Truth table (the whole behaviour; "none" in the written column means this call did not write the Complexity line):

| Case | Phase | `written` | Route lines | First word | Result |
|---|---|---|---|---|---|
| 1 | 2 or 3 | complex | one | `design` | raised |
| 2 | 2 or 3 | complex | one | anything but exactly `brainstorm` (including `designer`, `Brainstorm`, `brainstorm-ish`, no word) | raised |
| 3 | 2 or 3 | complex | one | `brainstorm` | unchanged |
| 4 | 2 or 3 | complex | none | n/a | unchanged, nothing inserted |
| 5 | 2 or 3 | complex | two or more | n/a | unchanged (residual R-dup) |
| 6 | 2 or 3 | simple or medium | any | any | unchanged (never lowered) |
| 7 | 2 or 3 | none | any | any | unchanged |
| 8 | 1 | none (`_headline` returns before any write, `LK:1474-1475`) | any | any | unchanged |
| 9 | any | estimate job failed (`LK:1544-1548` returns before `_headline`) | any | any | unchanged (rule f) |
| 10 | any | summary refused for two Complexity or two Effort lines (`_refusal`, `LK:1347`) | any | any | nothing written |

Call site (contract): in `_apply`, on the line directly after `text, headline = _headline(phase, text, total, word, state)` (`LK:1552`): `text = _raise_route(text, headline["complexity"])`. `_finish` (`LK:1568`) then writes the text and the estimate block in one scratch-and-replace write, so a failed write leaves the old file whole and a record conflict restores the old bytes of both lines together (checked by the probe, INV-002).

Why this shape (alternatives rejected): inside `_headline` would add a second concern to a function with an outside caller; a claim-step prose rule or a read-time rule in the readers would put the mapping in two or three places (all three advocates ended on the function after `_headline`). Repair on the failure path was rejected because nothing went stale there: the early return happens before `Complexity:` is rewritten.

### 3.2 C2 header build

Contract of the new private helper in `ET` (name is the implementer's; the contract is fixed): given the definitions text, return the one fenced block that holds `estimate_constants` and its line span, or raise `EstimateTableError` when there are zero or two. `definitions_hash` (`ET:50-69`) calls it and removes that span; its output must stay byte-equal for every input (pinned by `tests/estimate/test_estimate_table.py:182`, `:196`, `:210` and the twin cross-check `tests/skills/test_issue_estimate_apply.py:585-590`, which asserts the standalone copy in `LK:804` agrees).

`build` (`ET:78`) reads the definitions text once, calls the helper, parses the block with `json.loads`, and sets `policies["primary_idle_s"]`, `["clock_end"]`, `["range_quantiles"]` from the `estimate_constants` object. It keeps `gap_rule`, `idle_thresholds_s`, the header key set and `schema_version` "1". `range_quantiles` is the owner range (`["p25","p75"]` today), not the stored set (the stored set is fixed by `table.py` and visible in every `families` record).

Refusals (all `EstimateTableError`, all raised before anything is written; `run` writes only after `build` returns, `ET:140-147`): missing or duplicated block; JSON that does not parse; no `estimate_constants` object; one of the three keys missing. An explicit `null` is copied as `null`. No value-membership check (the claim checks the same block at claim time, `LK:862-901`). The build is stricter than a claim on purpose: a claim reads a missing key as not set (`LK:866-886`).

Staleness contract: the three header values are the owner values at build time. An owner edit of the block changes no hash, so it needs no rebuild and leaves the header stale until the next build; this is stated in the module docstring and no CI test compares the shipped header with the shipped constants.

### 3.3 C3 headline format

In `_headline` (`LK:1484`) the class-p50 branch formats with `_show(_dec(evaluated["active"]["p50"]))` instead of `format_decimal(...)`. `_show` (`LK:765-769`) quantizes to two places, half up, and drops trailing zeros. The `Total:` branch (`LK:1477`) keeps `format_decimal` because the phase 2 rule is "equal to `Total:`" (`SK/refs/estimate.md:39`) and the Total is an exact sum. Postcondition: for every class the headline hours equal the `p50` shown in the basis line (`_class_basis`, `LK:1280`). Known limits (named residual R-rounding): a value in (16, 16.005) prints `16`; a value under 0.005 would print `0`, which the launch rule reads as unreadable; neither is reachable with the shipped table.

### 3.4 C4 regeneration

The table is a pure function of its inputs: `estimate_table.build` on snapshot `941292874988` with source commit `bc5a7a435d86c50389796119ee8adba282dd540e` and adopted arm `class-median`, serialized as `ET:141` does, equals the shipped bytes today (checked during the debate, before any edit). After the changes the file may differ from today's only in `header.definitions_sha256` and the three policy values. Interface: the command line of FR-008; the acceptance is a `jq` diff against the merge base, not `HEAD` (a diff against `HEAD` is empty once the regenerated file is committed). If the build refuses, the contract is: stop, report the exact refusal to the coordinator, never hand-edit the JSON, never commit the `refs/estimate.md` edits without a matching table.

## 4. Data flow

```text
claim Wave 4 step 4b
  estimate_lookup.py apply
    _apply (LK:1510)
      read summary, _refusal (two Complexity/Effort lines -> nothing written)
      usable breakdown and classified word? --no--> failure basis block, _finish   [route untouched: rule f]
      _read_table -> check_table (definitions hash must match the table)           [C4 must be current]
      _look_up -> state
      _headline (C3: class p50 via _show)  -> text, headline{complexity, hours}
      _raise_route(text, headline["complexity"])                                    [C1]
      _finish: place block, scratch file, replace                                   [one write]
  issue_criteria.py append (adds REQ bullets; keeps the raised line)
claim Wave 5: next-steps.md step 1 written by the orchestrator model from the route line
claim Wave 8: handoff hash of issue-summary.md (taken after step 4b, so it covers the raised file)
launch: --stage spec -> launch-prompt.md spec block (model reads the line); level none -> coordinator reads the word -> brief.build(spec, route)
```

## 5. Failure and edge matrix

| Situation | Behaviour | Guaranteed by |
|---|---|---|
| Estimate job fails or is skipped (preflight, no guard log, no jq, invalid breakdown) | `Complexity`, hours and route stay as the worker wrote them | early return `LK:1544-1548`; test T-06 |
| Table refused (`no table: ...`) | the word still comes from `classify`, so the raise still fires | `_headline` does not need the table (`LK:1488-1495`); probe INV-035 |
| Summary already says `complex` before apply | `_set_line` reports one replaced line, so `written` is `complex` and a `design` route is raised | `LK:1315-1319`; T-07 |
| Two route lines | left as they are, no refusal (a refusal would drop the whole estimate block) | truth table case 5; T-05 |
| No route line | left as it is, nothing inserted; every reader treats a missing line as brainstorm or refuses it | truth table case 4 |
| CRLF line endings | no carriage return inside the raised line | pattern ends `[ \t\r]*$`; T-09 |
| Re-claim in the same run folder | the worker rewrites the summary, a new run folder is made, the raise runs again if the new estimate says complex | `SK/refs/claim.md:64`, `:86` |
| Record conflict (`result.json` differs) | whole summary restored, route and Complexity together | `apply_estimate` (`LK:1668`), probe INV-002 |
| Definitions text edited, table not regenerated | every claim falls back to the worker total with basis `no table: definitions changed since table <date>` | `LK:973-976`; CI tests `tests/estimate/test_estimate_table.py:224-230`, `tests/skills/test_issue_estimate_apply.py:593-596` |
| Regeneration refuses | stop and report; never hand-edit | FR-008 |
| Route line the pattern does not match (indented, spaced, bold) | not raised although a model may read `design` from it | residual R-unmatched; the template fixes the form and two tests pin it |

## 6. Implementation order (dependency graph)

1. Tests first, red: add or change the tests of section 7 so that each fails for the right reason; update the two existing tests that would otherwise go red for the wrong reason (`tests/estimate/test_estimate_table.py:119-121`, `tests/skills/test_issue_estimate_apply.py:1342-1354`).
2. C1 (route raise) and C3 (rounding) in `LK`. No dependency between them.
3. C2 (header fill) in `ET`, including the helper split; run the hash tests (`:182`, `:196`, `:210`, the twin check) before anything else depends on it.
4. C5 text edits (the eight places) and the item 5 paragraph, then the docstrings (FR-013, FR-015).
5. C6 evidence edits (decision record, dated note, paths, band command). They do not touch hashed text.
6. C4 regeneration, last among all edits of `SK/refs/estimate.md` (any later edit of that file repeats this step). Then the base-relative `jq` acceptance.
7. Delivery: `make sync-dev`, `make verify-sync`, the targeted tests, then `make test`; stage only `src/`, `docs/`, `tests/`, `.dev/estimation/` and `.dev/tasks/` per the repository rule; never the sync-dev mirror folder and never `.dev/issues/`.

Step 6 depends on steps 4 and 2 only through the hash of `SK/refs/estimate.md`; steps 2, 3 and 5 can run in any order.

## 7. Verification design

| Behaviour | Check | File |
|---|---|---|
| Raise on complex, both separators, keeps worker text | T-01 | `tests/skills/test_issue_estimate_apply.py` |
| Brainstorm left alone; simple and medium never lowered | T-02, T-03 | same |
| Unreadable word raised; none or two lines left alone | T-04, T-05 | same |
| Phase 1 and the failure path untouched | T-06 | same |
| Already-complex input raised | T-07 | same |
| Stable on a second phase 3 run | T-08 (two `_apply(env, 3)` calls; the existing idempotence test runs at phase 1 and never reaches the raise) | same |
| Pure function and CRLF | T-09 (`el._raise_route`) | same |
| Format of the raised line, accepted by `brief.build(1183, "spec", route=word)` | T-10 (a format test, not coverage of the model that reads the line) | same |
| Step 4b text and ownership texts | T-13, T-14; end-to-end `expected` block T-12 | `tests/skills/test_issue_estimate_claim_wiring.py` |
| Header equals what a claim reads | T-16 (`lookup.load_constants`, claim-side reader) | `tests/estimate/test_estimate_table.py` |
| Header follows an edited block; explicit null; bad block refused with no output | T-17, T-18, T-19 | same |
| Rounding and Total unrounded | T-20 to T-23 | `tests/skills/test_issue_estimate_apply.py` |
| `overhead is None` iff thin | T-24, T-25 | `tests/skills/test_issue_estimate_record.py` |
| Docstrings | T-26, T-27 | apply test, `tests/estimate/test_rebuild.py` |
| Regenerated table | the base-relative `jq` block of FR-008, run by a person and pasted in the pull request | not a CI test |

The acceptance matrix of `merged-requirements.md` (16 rows) is the reviewer's checklist; this design adds no row.

## 8. Validation against the existing code

Confirmed by reading the file or by a graph row plus a read (all on 2026-12-04):

| Claim | Evidence |
|---|---|
| `_headline` has one production caller, `_apply`, at `LK:1552` | `codegraph_callers` (def-line `_apply`, `LK:1510`) and Read of `LK:1552`; the second caller `launch_before_after.py:132` was found by Grep (`graph:unresolved`) |
| `_apply` returns before `_headline` on an unusable estimate | Read `LK:1544-1548` |
| `_set_line` counts with `findall` and substitutes through a function | Read `LK:1315-1319` |
| `definitions_hash` in `ET` is called by `build` and by tests; the standalone twin (`LK:804`) is called by `check_table` (`LK:960`) | `codegraph_callers` (def-line); the `ET` call in `build` was read at `ET:115-117` |
| `load_constants` returns `(text, dict)` | `codegraph_node` outline (`LK:820`) |
| `brief.build(issue, stage, route=None, nonce=None, level="none", *, round_no=1, prior_prs=())`; `ROUTES = ("design", "brainstorm")`; any other route at stage `spec` and level `none` raises `bad-route` | Read `brief.py:25`, `:139-176` |
| The header tests that go red | Read `tests/estimate/test_estimate_table.py:111-121` and `tests/skills/test_issue_estimate_apply.py:1342-1354` |
| `_show` and `_COMPLEXITY_LINE` exist at the cited lines | `codegraph_node` outline (`LK:765`, `:706`) |

Impact of C3: `codegraph_impact _headline` (depth 2) lists `_headline`, `_apply` and `apply_estimate` (`LK:1668`) in the production file; the test-side impact is the tests of section 7. No other symbol depends on the hours string format.

Not verified here (named so nobody assumes it): the regeneration command was not run in this stage (it writes a file; the debate ran the build in memory and compared bytes); no test was run; the model readers of the route line (Wave 5 step 2, the launched agent, the level-`none` coordinator) are not covered by any code check (residual R-model-read).

## 9. Decisions for the owner and open items

Owner decisions, answered on 2026-12-04 in chat to the coordinator: Q-1 route direction: YES, raise only (the alternative, lowering `brainstorm` to `design` when the estimate says simple or medium and a criterion exists, needs the criteria handoff to run before Step 4b, and is not done); Q-3 item 5: YES, document only (no relabel of the headline); Q-4 item 6: NO to the recommended default; the owner asks for a separately authorized investigation of why `survey-local.json` no longer hashes to the manifest value, so the decision record of FR-011 says the cause is to be investigated as separate work (not in this change), keeps the rebuild refusing, and does not say that no investigation is planned. Item 1: the coordinator posts the owner's 3 December 2026 decision on issue 721. Question 2 and the settled items (carrier of the issue 721 comment, source commit) are in `merged-requirements.md`, "Open questions remaining".

Follow-up candidates, not part of this change: Q-7, an optional `--summary` input for `steps-check` so step 1 of a `--stage spec` file cannot be `/sc:design` on a raised summary; the vague phrase at `templates/launch-prompt.md:59` (R-templates).

Item 1 needs an action this stage cannot take: the comment for issue 721 is posted by the coordinator. The text is in `merged-requirements.md`, section "Item 1 text", and the implementing worker puts it into the pull request description under the heading `## Comment for issue 721 (posted by the coordinator)`.

## 10. Residuals the design accepts

The twelve named in `merged-requirements.md` ("Risks and rollback"): R-failed-job, R-dup, R-rounding, R-templates, R-model-read, R-bug-no-stage, R-unmatched, R-u2028, R-no-complexity-line, R-reclaim-window, R-quoted-route, R-stale-copy.

## 11. Traceability

| Requirement | Component | Section here |
|---|---|---|
| FR-001 | none (text for the coordinator) | 9 |
| FR-002, FR-003, FR-005, FR-006 | C1 | 3.1, 5 |
| FR-004 | C5 | 2, 6 |
| FR-007 | C2 | 3.2 |
| FR-008 | C4 | 3.4, 6 |
| FR-009 | C3, C6 | 3.3 |
| FR-010 | C5 | 2 |
| FR-011 | C6 | 9 |
| FR-013 to FR-015 | C7 | 2 |
| FR-016, FR-017 | C6 | 2 |
| FR-018 | delivery | 6 |
````

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| Parsed ids T-01..T-10, T-12..T-14, T-16..T-20, T-23..T-27 (23) | coverage-run.txt | all 23 appear in the plan (exact) | plan Tasks 1 to 12 |
| INF-001 `_raise_route` signature | none by rule (0.583) | Task 1 states it | source.md:36 |
| INF-002 route raise preconditions | Task 1 (0.900) | covered | source.md:44 |
| INF-003 separator and `_set_line` literal copy | Task 1 (0.609) | covered | source.md:48 |
| INF-004 invariants I2 to I4 | Task 1 (0.609) | covered | source.md:50 |
| INF-005 call site after `_headline` | Task 1 (0.882) | covered | source.md:67 |
| INF-006 `definitions_hash` byte-equal after the helper split | Task 5 (0.833) | covered | source.md:73 |
| INF-007 `build` fills three policy values | Task 5 (1.000) | covered | source.md:75 |
| INF-008 refusals before anything is written | Task 5 (0.750) | covered | source.md:77 |
| INF-009 staleness contract | Task 5 (0.714) | covered | source.md:79 |
| INF-010 Total branch keeps `format_decimal` | Task 3 (0.706) | covered | source.md:83 |
| INF-011 base-relative jq acceptance | none by rule (0.583) | Task 13 carries the block | source.md:87 |
| INF-012 tests first, red | Task 1 (0.667) | covered | source.md:126 |
| INF-013 regeneration last among estimate.md edits | Task 7 by rule (0.643); semantic owner Task 13 | covered | source.md:131 |
| INF-014 delivery commands | Task 15 (1.000) | covered | source.md:132 |
| INF-015 acceptance matrix is the reviewer's checklist | none (0.417) | no task references it | source.md:156 |
| INF-016 issue 721 comment posted by the coordinator | Task 14 (1.000) | covered | source.md:183 |
| INF-017 stale table falls back to the worker total | none by rule (0.545) | Task 6 acceptance mentions the expected failure | source.md:120 |
| INF-018 C5 text edits | Task 1 by rule (0.667); semantic owners Tasks 6 and 7 | covered | source.md:25 |
| INF-019 C6 evidence records | none by rule (0.444) | Tasks 8 to 10 carry them | source.md:26 |
| INF-020 C7 docstrings and the `overhead` assertion | Task 11 (0.750) | covered | source.md:27 |
