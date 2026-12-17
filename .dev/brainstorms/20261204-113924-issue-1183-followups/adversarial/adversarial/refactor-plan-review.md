# Review of the refactoring plan (refactor-plan.md)

## Verdict

FAIL (three blocking findings: F1, F2, F3).

Checked: all 30 changes of `refactor-plan.md` against `base-selection.md`, `blind/variant-A.md` (every cited base line range), `round2-advocate-A.md`, `round2-advocate-B.md`, `round3-advocate-A.md`, `round3-advocate-B.md`, `invariant-probe.md` and `consensus-after-round2.md`; the 18 unaddressed probe findings with their final rulings (B1 to B6 replacing A's amendments 1, 3, 5 note, 6, 7, 8), the probe's 9 missing acceptance checks, the 8 CHANGE rows and 4 test rows of the inventory, the consensus items 1 to 7 and delivery, the base-selection drop list, and the 12 residuals; and, read-only in the repository, every file and line fact the plan or its copied text relies on (listed under Findings). The plan covers every decision; the three blocking defects are one false fact that puts a wrong citation into the spec (F1), one overturned sentence the verbatim copy brings back (F2) and one property the new design makes false but the plan keeps and calls pinned (F3). Each has a one-sentence fix.

## Coverage checklist

"C N" means plan Change N. "PARTIAL" means the plan carries the decision but another change undoes part of it (see the finding named).

| Decision (source) | Carried by |
|---|---|
| INV-001 summary is not a durable record (A amend. 8 + B5) | C8 (FR-003 text matches B5) |
| INV-005 re-claim window, residual | C26 (R-reclaim-window) |
| INV-006 CRLF, `[ \t\r]*$` (A amend. 10) | C10 edit 1, C24 T-09, C28 row 3 |
| INV-009 regex not widened, residual | C26 (R-unmatched); "Changes NOT being made" row |
| INV-013 U+2028, residual | C26 (R-u2028) |
| INV-016 `0` hours, residual merged with R-16h | C26 (R-rounding; R-3 cell) |
| INV-017 item 5 sentence false, figure-free (B2) | C15, C20, C28 row 14 |
| INV-021 no Complexity line, residual | C26 (R-no-complexity-line) |
| INV-023 build stricter than claim (A amend. 8, 2nd sentence) | C17 |
| INV-025 `test_estimate_table.py:119-121` (B1) | C24 T-16, C26 R-6 |
| INV-026 base-relative `jq` (A amend. 4) | C18, C28 row 10 |
| INV-029 `_headline` sentence + dated note (A amend. 5 first part + B3) | C7, C12, C19, C4 (NG-9), C28 row 13. PARTIAL: C10 re-imports the overturned sentence (F2) |
| INV-032 scoped guarantee, no steps-check rule (B4) | C13, C4 (NG-11), C27 (Q-7), C26 (R-model-read) |
| INV-033 no-stage path (B4) | C13, C26 (R-bug-no-stage) |
| INV-034 format test, no `brief.ROUTES` (A amend. 7 + B6) | C24 T-10, C28 row 7 |
| INV-036 quoted route, residual | C26 (R-quoted-route). PARTIAL: C12 and C26 keep "never contains `spec-route: design`" (F3) |
| INV-037 stale Wave 7 copy, residual | C26 (R-stale-copy) |
| INV-040 `test_issue_estimate_apply.py:1342-1354` (A amend. 2) | C24 T-20, C26 R-6 |
| Probe acceptance check 1 (INV-025) | C24 T-16 |
| Probe acceptance check 2 (INV-026) | C18 |
| Probe acceptance check 3 (INV-032, INV-033) | C13; optional steps-check declined: C4 NG-11, C27 Q-7 |
| Probe acceptance check 4 (INV-029) | C19, C7, C12 (PARTIAL, F2) |
| Probe acceptance check 5 (INV-017) | C15, C20 |
| Probe acceptance check 6 (INV-006) | C10, C24 T-09 |
| Probe acceptance check 7 (INV-010) | C24 T-07, C12 bullet |
| Probe acceptance check 8 (INV-009, INV-021 residuals) | C26 |
| Probe acceptance check 9 (INV-040) | C24 T-20 |
| Inventory CHANGE rows 1-3 (`SK/refs/estimate.md:33`, `:40`, `:63`) | C9, C14 edits 1-3 |
| Inventory CHANGE row 4 (`SK/refs/claim.md:64`) | C9, C14 edit 4 |
| Inventory CHANGE row 5 (`SK/SKILL.md:104`, first clause) | C9, C14 edit 5 |
| Inventory CHANGE row 6 (`docs/designs/issue-watcher-status-pipelines.md:77`) | C9, C14 edit 6, C23 (`docs/` staged), C25 |
| Inventory CHANGE row 7 (`EV/estimator-status.md:7`) | C9, C14 edit 7, C25 |
| Inventory CHANGE row 8 (`LK` docstring `:247-262`) | C9, C14 edit 8 |
| Inventory test rows 19, 20, 23, 24 | C16, C24 T-13, T-12, T-11, T-15 |
| Consensus item 1 (PR description carrier, coordinator posts) | C5, C6, C27 Q-5, C28 row 15 |
| Consensus item 2 (raise rule, regex, line, no output key, no template change, tests) | C7 to C16, C24 item 2 table |
| Consensus item 3 (shared finder, fill header, null copied, refusal list, regenerate, stop and report) | C17, C18, C24 T-16 to T-19, C26 R-4 |
| Consensus item 4 (`_show` on class p50, Total untouched, tests) | C19, C24 T-20 to T-23 |
| Consensus item 5 (document only, figure-free; wording replaced by B2) | C15, C20 |
| Consensus item 6 (decision record, dataset of record, no code) | C21, C27 Q-4 |
| Consensus item 7 (7a to 7e) | FR-013 and FR-017 kept verbatim; C22 (FR-014 to FR-016); C24 T-24 to T-28 |
| Consensus delivery (staging set with `docs/`) | C23, C28 row 16 |
| Drop: `spec_route` output key and `RESULT_KEYS` change | C8, C11, C12, C14, C16, C24, C25, C26 |
| Drop: `stored_quantiles` rename and two-key removal | C17, C24, C26 |
| Drop: optional `RebuildError` change (FR-012) | C21, C24, C25, C26, C27 |
| Drop: claim that `_headline` is untouched | C7, C12. PARTIAL: C10 (part d copied verbatim) keeps it (F2) |
| Drop: "only complex classes reach the floor" | C15, C20 |
| Repair: broken fence before `## Files touched` (S2) | C2, C30 |
| Rubric L4 (terms undefined) | C29 |
| 12 residuals (R-failed-job, R-dup, R-rounding, R-templates, R-model-read, R-bug-no-stage, R-unmatched, R-u2028, R-no-complexity-line, R-reclaim-window, R-quoted-route, R-stale-copy) | C26 (verbatim copy of round3-advocate-B.md "Residuals") |
| B1 to B6 replacing A's amendments 1, 3, 5 note, 6, 7, 8 | B1: C24 T-16; B2: C15; B3: C19; B4: C13; B5: C8; B6: C24 T-10 |
| A's amendments kept (2, 4, 5 sentence, 8 second sentence, 9, 10) | C24 T-20; C18; C7/C12; C17; C26; C10/T-09 |

Nothing is MISSING outright. Three rows are PARTIAL because of findings F2 and F3.

## Findings

| ID | Grade | Change | Defect | Evidence | Fix in one sentence |
|---|---|---|---|---|---|
| F1 | BLOCKING (a: the plan's stated reason is false and the merged spec gets a wrong quoted line) | 3 | The plan says the base's `pyproject.toml:71` is wrong and that line 70 is `superclaude = ...` and line 71 is `ic = ...`; it replaces the citation with `pyproject.toml:70`. The base was right. | Read on 2026-12-04: `pyproject.toml:70` is `[project.scripts]`, `:71` is `superclaude = "superclaude.cli.main:main"`, `:72` is `ic = "superclaude.cli.ic:main"`. The Overview (line 11 of the plan) repeats "One base fact was wrong (`pyproject.toml:71`, Change 3)". | Keep `pyproject.toml:71` in the new `<cli>` bullet, delete the false sentence from the Rationale and from the Overview. |
| F2 | BLOCKING (b: a must-drop item of base-selection.md survives; task check 3) | 10 (part d), against 7, 12 and the matrix row 13 | Change 10 copies round2-advocate-B.md part (d) verbatim, deleting only "A's placement, confirmed:". Part (d)'s body paragraph ends "`_headline` and its outside caller stay untouched", the exact claim INV-029 overturned and base-selection.md lists under "Content of A that the debate overturned and the merge must drop". The merged spec would then hold both that sentence and Change 7/12's "Item 4 changes only its class-p50 branch ... which also changes the hours its outside caller ... prints". | round2-advocate-B.md line 123: "...with no second parse and no flag; `_headline` and its outside caller stay untouched."; base-selection.md line 93; invariant-probe.md INV-029; round3-advocate-A.md amendment 5. | Add to Change 10 edit 4: replace "; `_headline` and its outside caller stay untouched" in part (d) with ". Item 2 does not touch `_headline` (item 4 changes its class-p50 branch, FR-009)". |
| F3 | BLOCKING (a: a pinned property, a risk's likelihood and the plan's stated evidence are false; the spec contradicts its own T-10 and residual R-quoted-route) | 12 (base line 114), 26 (R-2) | Change 12 keeps base line 114 "The raised line never contains the text `spec-route: design`" under "Properties the tests pin", and Change 26 keeps R-2's "the raised line never contains that text" and makes it "(pinned by T-01 and T-10)". Under the merged design the raised line copies the worker's whole value, so it can contain that text; T-10's own fixture `design — has spec-route: design, a \1 and \g<word>` produces a raised line containing `spec-route: design`, and residual R-quoted-route (copied by Change 26) says so. An implementer adding the "pinned" property as an assertion to T-10 gets a red test. | round2-advocate-B.md (b): "`<value>` ... copied verbatim"; Change 24 T-10 route value; round3-advocate-B.md residual 11 (R-quoted-route); invariant-probe.md INV-036. | Change 12 replaces line 114 with "The raised line starts with `- spec-route: brainstorm`, so the readers that look for `spec-route: design` at the line start read it as brainstorm; only a worker value that itself holds that text carries it in the tail (R-quoted-route)", and Change 26 rewrites R-2's likelihood to match, citing T-01 and T-10 for the line start only. |
| F4 | MEDIUM | 10 (part b) | The copied part (b) keeps "B's T-06 (two phase 3 runs, equal bytes, one `(the worker wrote:`) pins it"; after the attribution scrub it reads "T-06", but merged T-06 is `test_phase_1_and_the_failure_path_never_change_the_route`; the test meant is T-08. | round2-advocate-B.md line 93; plan Change 24 T-06 and T-08. | Add to Change 10 edit 2: "B's T-06" becomes "T-08". |
| F5 | NOTE | 18 | The copied "**If the build refuses**" passage ends "the likeliest cause is an input changed on `integration` since evidence 1"; "evidence 1" is B's own list item and does not exist in the merged spec. The passage also begins mid-paragraph (after "Stricter than B's Round 1 ..."), so the start point must be read as the bold phrase. | round2-advocate-B.md line 155. | Replace "since evidence 1" with "since the reproduction check of 2026-12-04" and say "from the bold words to the end of that paragraph". |
| F6 | NOTE | 10 (edit 2) | Edit 2 calls the passage "three sentences"; from "B's tail wins over A's" to "since the script only raises." there are two. Start and end words are unambiguous, so the executor can still follow it. | round2-advocate-B.md line 91. | Say "two sentences". |
| F7 | NOTE | 14 (closing sentence) | "Edits 5 to 8 are outside the hashed file" omits edit 4 (`SK/refs/claim.md`), which is also outside the hashed file. | `ET:15-22` hashes only `refs/estimate.md`. | Say "Edits 4 to 8". |
| F8 | NOTE | 6 | "Append to its last sentence ', and from issue 721 ...'" does not say whether the text goes before the final period of base line 225. | base line 225 ends "`:54`." | Say "insert before the final period". |
| F9 | NOTE | 10 | The order of the kept base line 90 paragraph, the new line 92 text and subsection (d) is implied ("after (c)") but not stated. | plan Change 10, last paragraph. | State the order: (a), (b), (c), line 90 paragraph, new line 92 text, (d). |
| F10 | NOTE | 24 (T-19) | T-19 asserts `pytest.raises(et.EstimateTableError)` and that a pre-existing output file stays byte-equal, which only makes sense through `et.run`, but the row does not name the function. | `ET:132-148` (`run` writes, `build` does not). | Say "calls `et.run(SNAPSHOT, COMMIT, out, copy)`". |
| F11 | NOTE | 7 and 12 | The same `_headline` sentence is written twice (in FR-002 and in the Properties list). Consistent, only redundant. | plan Changes 7 and 12. | Keep one and point to it from the other. |

Checks that found no defect (task checks 2 to 5):

- Base line ranges: every cited base range in Changes 1 to 29 holds the text the plan says (lines 1-3, 5-11, 19-29 with NG-3 at 23 and NG-9 at 29, 30/75/164/223 headings after list or table lines, 36, 40-44, 48-49, 53, 57, 59-62, 66-70, 74, 77-92, 94-100, 102-110, 112-125, 127-131, 133-142, 144-150, 152-163, 164-222, 223-239, 241-274, 276-288, 290-297).
- Repository facts re-read: `SK/refs/estimate.md:33`, `:40`, `:63` (three-level headline, end of Phases at `:63`, `## Shadow records` at `:65`), `:21-23`, `:57`, `:71`, `:93`; `SK/refs/claim.md:61`, `:64`, `:82`, `:86`, `:102-107`, Wave headings 0 to 8; old texts of Docs edits 5, 6, 7 present; the row 6 `grep` of Change 28 prints exactly 7 lines today (estimate.md `:33`, `:40`, `:63`; claim.md `:64`; SKILL.md `:104`; docs `:77`; estimator-status `:7`); `tests/estimate/test_estimator_status.py` exists and `tests/estimate` has no `spec-route` hit; `ET:50-69`, `:78-129`, `:119-125`, `:132-148` and the `--adopted-arm`, `--out`, `--definitions` options of `build-table`; `rebuild.py:3` run line; `cli.py:67-81` options; `band-simple-medium.md:24` phrase; `launch-before-after.md:3` first paragraph; the two `to-do/TASK-WF-...` hits (`dataset-rebuild-20261203.md:47`, `launch-before-after.md:154`); `LK:247-274`, `:706-707`, `:820-835` (`load_constants` returns the inner dict, so B1 works), `:1470-1565`; test fixtures `SUMMARY` route `:92`, `_write_env` (`adopted_arm` kwarg), `_apply(env, phase)`, `el`, band tests with Total 7 (so T-03's band 7 and band 1 give `simple` and `medium`), `:1226-1242`, `:1327-1330`, `:1342-1354`; record test `:14-27` imports and `_apply(env, out, phase=3)` at `:55`; claim-wiring `:111-123`, `_claim` default `phase: int = 1` at `:325`, `:551`; `test_estimate_table.py` `SKILL`, `SNAPSHOT`, `COMMIT`, `DEFINITIONS`, `:119-121`; `brief.build(issue, stage, route=None, nonce=None, level="none")`, `BriefRefused`, `ROUTES` at `brief.py:25`.
- Fidelity of quoted text: Change 13 (B4 start and end words), Change 15 (B2), Change 19 (B3), Change 8 (B5 wording), T-10 (B6: no `brief.ROUTES`), T-16 (B1), Change 18 acceptance (A amendment 4, base-relative, not `HEAD`), Change 10 regex with `[ \t\r]*$`; no `spec_route` output key, `stored_quantiles`, header key removal, `RebuildError` change or "only complex classes" sentence survives except as listed in F2 and F3.
- Conflicts: no two changes edit the same base lines with different results; Changes 10 and 11 split base lines 77-110 cleanly; test renames in Changes 16 and 24 agree (T-13, T-15, T-20); Docs edit 2 and 4 needles equal the T-14 and T-13 needles.
- Safety and scope: NG-8 (no GitHub write by the worker) and FR-001 WHO stay; the only `gh` in new text is the read-only `gh issue view` after the coordinator posts; FR-018 stages only, never commits; `.claude` mirror and `.dev/issues/` stay excluded (C23, C25, C28 row 16); FR-008 keeps "never hand-edit" and the stop-and-report rule (C18, C26 R-4); the route floor stays untouched (NG-7, C25 "Not touched"); no change authorizes a commit or push at spec stage.
- Not checked: the `gh` facts of Change 5 (issue 721 and pull request 1181 times, comment count, merge commit), because they need a network call; `.dev/estimation/policy.json` entries cited in Change 6.

## Follow-up candidates

- F4 (MEDIUM): the copied part (b) of Change 10 names "T-06" for the phase 3 idempotence check; the merged test is T-08 (evidence: round2-advocate-B.md line 93 against plan Change 24). A wrong cross-reference only, since the acceptance matrix row 4 already names T-08.
