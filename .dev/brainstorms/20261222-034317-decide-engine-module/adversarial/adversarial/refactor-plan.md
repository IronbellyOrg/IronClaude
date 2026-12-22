# Refactoring Plan: Merge into Base (Variant B)

## Overview
- Base: Variant B (`blind/variant-B.md`, refactorer lens: smallest diff, minimal-risk path). Selected by the tiebreak in `base-selection.md` (B 0.950 vs C 0.983, margin under 0.05; debate level won by B 30 points to C 18).
- Incorporating strengths from: Variant C (`blind/variant-C.md`) and Variant A (`blind/variant-A.md`).
- Filter applied: a strength from A or C is planned only where it matches the converged "Preferred resolution" of all three round-2 files (`round2-advocate-A.md`, `round2-advocate-B.md`, `round2-advocate-C.md`). Where a strength conflicts with that resolution it is listed under "Changes NOT Being Made".
- Planned changes: 30 (6 from C, 4 from A, 6 that align B with the converged resolution, 4 repairs to B, 10 for unaddressed invariant-probe items).
- Rejected changes: 18 (see "Changes NOT Being Made").
- Risk level: Medium overall. Most changes are additive text or test rows. The Medium items are the strict-mode container rule (Changes 4, 25, 26), the base-captured constants (Changes 1, 8, 23) and the allowed-file reconciliation (Change 21, the HIGH probe item INV-024, kept as an accepted risk because the owner has not recorded approval of the new file list).
- Evidence sources: `debate-transcript.md` Scoring Matrix (round and confidence per diff point), `diff-analysis.md` (diff point ids S-, C-, X-, U-, A-), `invariant-probe.md` (INV- ids), `base-selection.md` "Selected Base: Variant B".
- Code facts re-read for this plan: `src/superclaude/cli/review/findings.py:149-214` (container rule at :156-157, member loop at :209, docstring "Advisory, never raises" at :167); `.dev/iterations/iteration-4/stories/1041.md` lines 23 ("Decided", "land the one-line lens edit first"), 27 ("#1041 merges first"), 28 ("extending `check_citation_file`"), 30 ("the function to extend"), 49 (step 9: "never anything under `.claude/` or `.dev/issues/`"); `git ls-files` counts 3566 tracked files under `.dev/brainstorms` and 4868 under `.dev/issues`; `git status` shows `.dev/brainstorms/20261222-034317-decide-engine-module/` and `.dev/issues/1041/` untracked.

## Planned Changes

### Part 1: strengths incorporated from Variant C

Variant C item 7 in `base-selection.md` (owner authorization before edits for the allowed-file reconciliation) is carried by Change 21 (INV-024), so it is not repeated here.

### Change 1: Byte-level default-output pins on every existing fixture (from Variant C)
- **Source**: Variant C, section 5 (`test_default_command_matches_frozen_bytes`) and section 3 (report, counters, re-read list, console, cards and output-file set stay byte-identical).
- **Target**: Base, section 5, row T9 (replace).
- **Rationale**: C-011, level L3, unanimous, 90%: winner "Variant C breadth (every existing fixture) + A's base-captured capture, console path test-filled". B round 2 response 1 ACCEPTED dropping its key-set check ("a changed value would pass"); C round 2 response 7 ACCEPTED filling only the console path. U-012 (C, High value). A-007 QUALIFY, 90%.
- **Integration point**: T9 becomes `test_default_output_is_byte_identical` (CHAR): for every existing test fixture that runs `review verify-citations` successfully, the sha256 of `precheck.json` equals a constant captured on the base before any source edit; the console line equals expected bytes in which only the `written` path is filled from the test's own output folder (`verify_cmd.py:140-144`); cards are unchanged and exactly one output file is written. Expected values are never regenerated from changed code. The capture commit is named in a test comment (Variant A section 8). Today's key-set check is removed.
- **Risk**: Medium. The constants depend on the base; a rebase can move them for reasons outside this change (handled by Change 23, INV-003).

### Change 2: Requirement map for REQ-1041001..006 (from Variant C)
- **Source**: Variant C, section 7, fourth and fifth bullets (each REQ tied to the section and the evidence that satisfies it).
- **Target**: Base, new section "Requirement map" after section 8 (insert).
- **Rationale**: S-003, level L2, unanimous, 88% ("A names C outright"). U-014 (C, Medium value). B maps only REQ-1041006 today.
- **Integration point**: one table row per requirement: REQ-1041001 (decide accepted; unknown and mismatch refused) to section 1 and T1-T3; REQ-1041002 (new tests fail before) to the section 5 "Fails before because" column plus the recorded base run of Change 10; REQ-1041003 (strict fails hard, default flags, default output unchanged) to section 2 and T5-T9; REQ-1041004 (manifests) to section 6, reported as met by inference (Change 28); REQ-1041005 (checks and allowed files) to section 7 and the reconciled list of Change 21, reported against the reconciled list only; REQ-1041006 (PR on the fork) to section 7. Each row says whether its evidence will be observed or inferred.
- **Risk**: Low. Additive; it can only expose a gap.

### Change 3: Blocked path and a non-skipped run for acceptance of the 13 manifests (from Variant C)
- **Source**: Variant C, section 6, last bullet ("If a required record or its provenance cannot be recovered, complete only the independent stage/default-output checks and mark historical verification blocked"), and C round 2 resolution 8 ("Require a non-skipped full-checkout comparison for acceptance").
- **Target**: Base, section 6, after G3 (append).
- **Rationale**: U-011 (C, High value). X-004, level L3, unanimous, 90%: "C ACCEPTED the skip for portability and withdrew digests (responses 5, 6) but requires a non-skipped full-checkout run for acceptance". `base-selection.md` C item 3 asks to combine it with B's rule.
- **Integration point**: two bullets. (a) A G3 skip (when `.dev/reflect` is absent) is never evidence for REQ-1041004; acceptance needs one observed, non-skipped G3 run in this checkout, recorded with its summary line. (b) If a listed record cannot be read, run only G1, G2 and the default-output pins, list the searched locations and missing paths in the PR body, mark REQ-1041004 blocked, add no placeholder record and claim no full acceptance.
- **Risk**: Low. Additive reporting rule.

### Change 4: Container-level strict rule for the `citations` field (from Variant C)
- **Source**: Variant C, section 2, fifth bullet (absent/null returns `[]`; a present non-list or a list outside 1-8 fails `malformed-citation` with the parser's message), refined by C round 2 response 3 and resolution 5 (a valid-size list reports every malformed member).
- **Target**: Base, section 2, "What stops a strict call" (insert a bullet); section 8, "Strict on an anchor-only finding" bullet (restate).
- **Rationale**: U-010 (C, Medium). X-010, level L3, unanimous, 75%: "absent/null returns `[]`; a present invalid container fails strict with the parser's message (B/C row-0 sentinel)". C-005, level L3, unanimous, 80%. A round 2 response 5 and B round 2 response 7 both name the gap at `findings.py:209` (`finding.get("citations") or []`: a string is walked per character, an int raises `TypeError`).
- **Integration point**: strict mode only: `citations` absent or `None` returns `[]` (nothing to check; the anchor rule belongs to `check_finding`, `findings_v2.py:96`); a present value that is not a list, or a list with fewer than 1 or more than 8 entries, gives exactly one failure row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")` and nothing is read; a list of 1 to 8 entries is walked member by member, each malformed member becoming its own row. The default call keeps `or []` and its skip. Exact test values are Change 25 (INV-005); the single-rule implementation is Change 26 (INV-006); the row-0 note is in Change 30 (INV-011).
- **Risk**: Medium. A new branch on the strict path; a mistake is a silent strict pass, which Changes 25 and 26 test.

### Change 5: Parsed-block cluster case next to the direct pin (from Variant C)
- **Source**: Variant C, section 5, `test_parsed_decide_uses_first_citation` ("parse Decide blocks first ... Fails before at parsing, not grouping. Never fabricate a valid block").
- **Target**: Base, section 5, new row T4b after T4 (insert).
- **Rationale**: C-009, level L2, unanimous, 90%; X-005, level L3, unanimous, 92% ("B accepted the parsed-block case (response 5); C accepted the direct control (response 9)").
- **Integration point**: T4b `test_parsed_decide_block_clusters_by_first_citation` in `tests/review/test_review_cluster.py`: build a findings-v2 report with `lens="decide"`, run `parse_block`, then cluster the parsed findings; parameters: resolved first citation, unresolved first citation with a resolved second, anchor-only. Fails before because `parse_block` refuses `decide` (`findings_v2.py:108-109`). T4 stays as the direct CHAR pin.
- **Risk**: Low. Test-only.

### Change 6: Boundary cases for strict mode and the observed-results rule (from Variant C)
- **Source**: Variant C, section 8, second bullet (empty file, last-line-exact, last-line-plus-one, multi-line whitespace quote) and section 5 "Acceptance" ("Preserve observed results, not inferred passes").
- **Target**: Base, section 5, rows T5 and T7 (append parameters); section 7 "Order of checks" (append a sentence).
- **Rationale**: C-010, level L2, unanimous, 85%; C-015, level L2, unanimous, 92% ("recorded base run first + B's order + C's observed results only"). INV-015 (ADDRESSED, LOW) asks for the 8 and 9 entry bounds explicitly.
- **Integration point**: T5 gains `out-of-range` on an empty file ("file has 0 lines") and on last-line-plus-one; T7 gains last-line-exact and a quote spread over two lines with different whitespace (passes strict). The 8-entry and 9-entry bounds sit in Change 25. Section 7 adds: "Every result in the PR body is a run that happened, quoted from its summary line; nothing is reported as passing by inference."
- **Risk**: Low. Test-only.

### Part 2: strengths incorporated from Variant A

Variant A items 2 (drift test 5.1c), 3 in part (import test 6c) and 4 (the `mf.validate` count over 31 manifests) in `base-selection.md` conflict with the converged resolution and are under "Changes NOT Being Made".

### Change 7: Repo-relative `src/superclaude/...` citations instead of `<pkg>` (from Variant A)
- **Source**: Variant A, all sections (for example section 1: `src/superclaude/cli/review/findings_v2.py:39`).
- **Target**: Base, header and every section that uses `<pkg>` (restructure: text substitution).
- **Rationale**: S-002, level L1, majority (A, B; C dissents), 65%: "A and B prefer short repo-relative citations". `base-selection.md` A item 1.
- **Integration point**: replace each `<pkg>/` with `src/superclaude/` and drop the `<pkg>` definition from the header. Short forms such as `findings.py:173` stay after the first full path in a section. The header keeps branch `ironbelly/issue-1041` and base `7efa22639` (S-004, unanimous, 92%).
- **Risk**: Low. Wording only; every path is checked against the tree once after the edit.

### Change 8: Default-manifest digest and sorted-key list beside B's literal 15 keys (from Variant A)
- **Source**: Variant A, section 6, test 6b (`sorted keys of fresh()` equal a literal list; `mf.sha256_json(fresh())` equals a constant captured on the base).
- **Target**: Base, section 6, G2 (append two assertions).
- **Rationale**: C-012, level L3, majority (A, B), 65%: winner "A's stage tuple and default-manifest `sha256_json`, B's literal 15 keys and `FROZEN_FIELDS`". A and B resolution 8 both name "base-captured `sha256_json` of the default manifest". `base-selection.md` A item 3.
- **Integration point**: G2 keeps the literal 15 keys, schema, state, stages and `FROZEN_FIELDS`, and adds: `mf.sha256_json(<default manifest from fixed inputs>)` equals a constant captured on the base (capture commit named in a comment). The fixed inputs are the ones `fresh()` uses in `tests/review/test_review_manifest.py:32-38`.
- **Risk**: Medium. A base-captured constant; the rebase rule of Change 23 applies. C's objection (the digest and the writer serialize differently) is recorded in "Open risks and unverified items".

### Change 9: Future `--strict` contract marked deferred, and the issue's "no primary citation" drawback corrected (from Variant A)
- **Source**: Variant A, section 3 (later contract: write `precheck.json`, then exit 1 when flagged) and section 8, fourth bullet ("The issue's drawback ... is wrong: the first citation is used").
- **Target**: Base, section 3, "If an owner later wants it" bullet (restructure wording); section 8 (append a bullet).
- **Rationale**: C-006, level L2, majority with C compatible in substance, 75%: "record the future CLI contract, do not build it"; C round 2 resolution 6 adds "deferred, not a requirement for this change". U-004 (A, Low value). Story line 23 confirms `decide` clusters "with an empty role tuple" (A round 2 new evidence). `base-selection.md` A item 5.
- **Integration point**: section 3 bullet opens with "Deferred, not built, and not an acceptance condition of this issue:". Section 8 gains: "The issue's drawback that a `decide` fingerprint has no primary citation is wrong: with no `PRIMARY_ROLES` entry the first citation is used (`cluster.py:133-134`); T4 pins it."
- **Risk**: Low. Wording.

### Change 10: Recorded base run before any constant is captured, with a stop rule (from Variant A, A-008)
- **Source**: Variant A round 2 response 8 ("Record one `uv run pytest tests/review tests/cli/reflect -q` on the base before capturing any constant"); diff point A-008 raised by C.
- **Target**: Base, section 7, "Order of checks" (insert as the first step) and the commit 1 sentence "green on untouched code, so it is the proof of the baseline" (restructure).
- **Rationale**: A-008, level L3, unanimous, 96% ("A and B ACCEPTED"); X-008, level L3, unanimous, 95% ("guards-only first commit after a recorded base run"). B round 2 response 8: the baseline claim "holds only with that recorded run". INV-030 (LOW) asks for a stop rule if the base is red. `base-selection.md` A item 6.
- **Integration point**: step 0: run `uv run pytest tests/review tests/cli/reflect -q` once on the untouched base (alone, in the background), keep its summary and failure lines. If it is red, record the failing test ids, capture no constant, and stop to report; failures that are not caused by this change are listed in the PR body and never counted as this change's pass. Commit 1's sentence becomes: "Commit 1 is green on untouched code; together with the recorded base run it is the baseline."
- **Risk**: Low. Process step; costs one full run.

### Part 3: alignment of B with the converged round-2 resolution

These six points are not in the `base-selection.md` lists but are in all three round-2 "Preferred resolution" sections; without them the merged spec would contradict the converged debate.

### Change 11: Strict flag name `malformed-citation` (from Variants A and C)
- **Source**: Variant A, section 2 ("flag `malformed-citation`"); Variant C, section 2.
- **Target**: Base, section 2 "What stops a strict call", section 5 T5 parameter list (replace `malformed`).
- **Rationale**: X-007, level L1, unanimous, 95%; B round 2 response 2 ACCEPTED ("Use `malformed-citation`"). All three resolution 5.
- **Integration point**: every `malformed` flag in B becomes `malformed-citation`; the reason stays the `check_citation_shape` message.
- **Risk**: Low. Name only.

### Change 12: One message line per failure, row 0 labelled as the citation list (from Variant A)
- **Source**: Variant A, section 2 ("message lines read `citation <n>: <flag> (<reason>)`").
- **Target**: Base, section 2 "Exception" bullet (replace B's single-line `str(err)` format).
- **Rationale**: C-004, level L2, unanimous, 92%: winner "Variant A + Variant B (`failures` rows `(n, citation, flag, reason)`, one line per failure)". C round 2 resolution 3: "label zero as the citation-list problem and never index malformed objects or null".
- **Integration point**: `str(err)` is a first line `<k> citation(s) failed the strict check` followed by one line per row, `citation <n>: <flag> (<reason>)`; row 0 prints `citation list: malformed-citation (<reason>)`. B's rule "never index into a non-dict citation" stays: the text is built from `n`, `flag` and `reason` only.
- **Risk**: Low. A test pins the text of one two-row case.

### Change 13: The 13 manifests listed literally; fail if any is missing (from Variants B and C)
- **Source**: Variant C, section 6, the 13 paths `pre-...-shadow03` to `pre-...-shadow15` (`.dev/reflect/<dir>/panel/manifest.json`); Variant B section 6 rule and validation.
- **Target**: Base, section 6, G3 (restructure: replace the glob and `len >= 13`).
- **Rationale**: C-013, level L3, unanimous, 92%: "Variant B rule + Variant C fixed 13 paths, identity marked inferred"; X-003, unanimous, 95%; X-004, unanimous, 90%: "C's fixed 13 paths + B's validation and stage check; skip only if `.dev/reflect` is absent; no digests". B round 2 response 4 ACCEPTED ("list the 13 directory names literally, fail if any is missing"). INV-012 (ADDRESSED) confirms 03 to 15 inclusive is 13 and that a literal list removes the off-by-one risk.
- **Integration point**: G3 holds the 13 full directory names as a literal tuple (copied from Variant C section 6, with the note that the exit-script rule at `scripts/reflect_shadow_exit.py:209-222` selects exactly these on the base); asserts `len == 13`; each must exist, pass `mf.validate(m) == []` and have `set(m["stages"]) == set(mf.STATES)`; `pytest.skip` only when `.dev/reflect` itself is absent; any listed file missing while the folder exists FAILS. No raw-byte digests.
- **Risk**: Low. Test-only; the list is the observed set.

### Change 14: No 150-line rule; record the departure in the PR body (from Variant C)
- **Source**: Variant C, section 7 ("Do not infer a 150-line limit from the issue's explicitly estimated size").
- **Target**: Base, section 7, first bullet (remove "each under 150 changed lines (INFERRED cap)"); PR body bullet (append).
- **Rationale**: C-014, level L2, unanimous, 95%: "3 commits, guards-only first, no 150-line rule". B round 2 response 9 ACCEPTED ("keep it as an aim, not a rule"). INV-013 (LOW): the issue's Allowed files paragraph still says "keep each pull request under 150 changed lines (INFERRED estimate)" and no resolution says to record the departure.
- **Integration point**: section 7 drops the cap. The PR body states the diff stat per commit and that the issue's 150-line estimate is not met as a rule, with the reason (four test files of pins and parametrized cases).
- **Risk**: Low. Wording.

### Change 15: PR body quotes story lines 28 and 30 and gives the reason for one raise point (from the converged X-002 resolution)
- **Source**: Variant A round 2 response 6 and B round 2 response 6 ("the PR body quotes lines 28 and 30 and gives that reason"); C round 2 resolution 2 ("retain that discrepancy for design review rather than claiming it disappeared").
- **Target**: Base, section 2 "API" bullet (append) and section 7 PR body bullet (append).
- **Rationale**: X-002, level L2, unanimous, 85%: "one raise point + PR body quoting story lines 28 and 30"; C-003, unanimous, 90%. The story says the switch is "default flag-only, extending `check_citation_file`" (line 28) and "`check_citation_file` is the function to extend, not a second copy" (line 30).
- **Integration point**: section 2 adds: "The story's words name `check_citation_file`; the switch sits on `check_finding_citations` because only that function knows the citation number, and `check_citation_file` is still the one place that holds the path and quote rules, so nothing is copied." The PR body quotes both lines and that sentence, and lists the wording difference as an open review point (also in "Open risks and unverified items").
- **Risk**: Low. A reviewer may still ask for the literal reading; that is a review objection, not a code defect (B round 2 response 6).

### Change 16: Decide-lens tests cover `Decide`, wrong types and inherited or null lenses (from Variants A and C)
- **Source**: Variant A, section 5 row 5.1b (`err(base(lens="Decide"))` refused); Variant C, section 5 (`test_decide_line_and_block_validate` over explicit, inherited, null/inherited and matching kinds; `test_unknown_lens_lists_four_values` with wrong types).
- **Target**: Base, section 5, rows T1 and T2 (append parameters).
- **Rationale**: C-008, level L2, unanimous, 85%: "B's tuple and exact-text pin, A's `Decide` case, C's wrong-type and inherited/null cases". All three resolution 1.
- **Integration point**: T1 adds an inherited case (block `lens="decide"`, line with no lens) and a null line lens under a decide block. T2 adds `lens="Decide"` and a wrong-type lens (for example `3`), each once on the line with no block lens and once as the block argument with no line lens, each giving exactly `lens must be spec, reflect-pre, reflect-post or decide`. (Re-read: `_one_of` at `findings.py:115-116` is `isinstance(value, str) and value in allowed`, so a non-string reaches the same refusal; a line lens that differs from a set block lens is refused first with the "differs" text at `findings_v2.py:104-106`, which is why each case sets only one of the two.)
- **Risk**: Low. Test-only.

### Part 4: repairs to Variant B itself

`base-selection.md` "Repairs to B itself" lists four repairs. Repairs 1 to 3 are Changes 17 to 19. Repair 4 (probe items INV-002, INV-003, INV-004, INV-026) is carried by Changes 22, 23, 24 and 29 in Part 5. Change 20 adds the open-risks section the requested outline needs.

### Change 17: Remove the lone "1a" label and move the T4 label note into the table (repair, STR-2)
- **Source**: `base-selection.md` "Repairs to B itself" item 1.
- **Target**: Base, section 1 bullet "1a. Unchanged rules" and the line "T4 label note" under the section 5 table (restructure).
- **Rationale**: STR-2 NOT MET for B in the validated scoring ("a lone '1a' sub-label with no 1b ... and a stray 'T4 label note' line sits under the section 5 table"); pass 2 verdict kept on reconciliation.
- **Integration point**: "1a." becomes a plain bullet "**Unchanged rules.**" and the "see 1a" reference becomes "see Unchanged rules below". The T4 note text ("the honest wording is 'pins', not 'fails before'") moves into T4's "Fails before because" cell; the stray line is deleted.
- **Risk**: Low. Layout only.

### Change 18: Define `fp`, "primary index" and Decide on first use (repair, CLR-4)
- **Source**: `base-selection.md` "Repairs to B itself" item 2.
- **Target**: Base, header (Decide) and section 5 row T4 (`fp`, primary index) (insert short glosses).
- **Rationale**: CLR-4 NOT MET for B ("T4 uses 'primary index 0', 'a non-empty `fp`' and '`fp is None`' with no gloss ... 'Decide' is also never described"); same standard as A's NOT MET.
- **Integration point**: header: "Decide, the review-engine module under `src/superclaude/cli/review/decide/` that prepares owner decisions". T4 first use: "`fp`, the cluster fingerprint that `cluster.py:119-123` builds from the primary citation when it is resolved" and "primary index, the position (from 0, as `cluster.py` counts) of the citation used for grouping". CHAR is already defined in B.
- **Risk**: Low. Wording; the glosses are checked against `cluster.py` when the merge is written.

### Change 19: Probability and impact for every risk in section 8 (repair, RISK-1)
- **Source**: `base-selection.md` "Repairs to B itself" item 3.
- **Target**: Base, section 8 (restructure the bullet list into a table with columns Risk, Probability, Impact, Mitigation).
- **Rationale**: RISK-1 NOT MET for all three variants ("risks are listed without probability or impact ratings").
- **Integration point**: each existing B risk plus the risks added by Changes 9, 22, 24, 27 and 30 gets a Low, Medium or High probability and impact with a one-line reason. Example rows: issue 1043 rewrite of the `findings_v2.py` import block (probability Medium, impact Low: one conflict hunk); strict `quote-not-found` on a quoting quirk (probability Low, impact Medium for a strict caller, none for the command); trim of `.dev/reflect` turning G3 red (probability Low, impact Medium: loud failure).
- **Risk**: Low. Ratings are judgments and are labelled as such.

### Change 20: New section "Open risks and unverified items" (repair, structure)
- **Source**: the requested merged-spec outline; content from B section 6 ("Not provable"), C section 6 ("Confirm the historical inventory ... before claiming the criterion fully verified") and C round 2 "Not checked".
- **Target**: Base, new section after "Requirement map" and before "Out of scope" (insert).
- **Rationale**: every round-2 file ends with a "Not checked" line (A: "I did not run the base test suite"; B: "tests were not run"; C: "Original historical identity and the strict-interface wording discrepancy remain risks for acceptance"). The convergence gate status is BLOCKED_BY_INVARIANTS on INV-024 (Scoring Matrix, Gate results).
- **Integration point**: one list, each item marked INFERRED, UNVERIFIED or ACCEPTED RISK: identity of the 13 manifests with the spec's 13 (INFERRED); the allowed-file reconciliation without a recorded owner approval of the new list (ACCEPTED RISK, Change 21); the story-wording difference on `check_citation_file` (open review point, Change 15); one PR instead of two and its effect on 1043 and 917 (ACCEPTED RISK, Change 27); C's objection that `sha256_json` and the manifest writer serialize differently (Change 8); every check not yet run at spec time (base run, full suite, lint, sync checks).
- **Risk**: Low. Additive.

### Part 5: unaddressed invariant-probe items

One change per UNADDRESSED HIGH or MEDIUM row of `invariant-probe.md`, one for INV-026 (named in B's repairs), and one grouped change for the other LOW rows.

### Change 21: Allowed-file list superseded by the reconciled list; honest REQ-1041005 check (INV-024, HIGH; also Variant C item 7)
- **Source**: `invariant-probe.md` INV-024; Variant C section 4 ("explicitly replace the old optional extraction-file allowance ... Record this reconciliation, rather than silently treating the stale list as permission"; "No new fixture files without explicit scope expansion", C round 2 resolution 7); Variant B section 4.
- **Target**: Base, section 4 (restructure: replace "New list" and "Check" bullets) and section 7 PR body bullet (append).
- **Rationale**: INV-024 is the one HIGH UNADDRESSED item and the reason the convergence gate reads BLOCKED_BY_INVARIANTS ("All three variants reconcile the list in the plan only (A-004, C-007)"). A-004, level L2, unanimous, 80%: "C's authorization before edits + B's PR-body record", with the note that "a plan-only reconciliation still fails the issue's allowed-file check". C-007, unanimous, 90%; X-009, level L2, unanimous, 96%: "stage `.dev/tasks`, never `.dev/issues/`, per story step 9". The issue body says to stop and ask the owner when a diff would leave the allowed files, and `.dev/issues/1041/issue-summary.md:23` says the change needs "confirming the issue's allowed-file scope".
- **Integration point**: section 4 states, in this order:
  1. **Superseded.** The issue's old allowed-file list (`findings_v2.py`, `verify_cmd.py`, one optional new shared module, the four test files) is superseded for this branch by the reconciled list below. The old list predates PR 1068, which moved the checker into `findings.py`.
  2. **Reconciled list.** `src/superclaude/cli/review/findings_v2.py`; `src/superclaude/cli/review/findings.py`; `tests/review/test_review_findings_v2.py`; `tests/review/test_review_cluster.py`; `tests/review/test_review_verify_citations.py`; `tests/review/test_review_manifest.py`; the task package under `.dev/tasks/` (repo rule: always staged); and this brainstorm folder `.dev/brainstorms/20261222-034317-decide-engine-module/` only because repo practice stages brainstorm records (3566 tracked files under `.dev/brainstorms`). The issue records under `.dev/issues/1041/` are NOT on the list: repo practice does track issue records (4868 files under `.dev/issues`), but story step 9 (`.dev/iterations/iteration-4/stories/1041.md:49`) says "never anything under `.claude/` or `.dev/issues/`", and the converged resolution follows the story; the PR body names this conflict. Nothing under `.claude/` and no new fixture file without an explicit scope expansion.
  3. **Written before edits.** The reconciliation is written into the implementation plan and into the PR body draft before the first source or test edit.
  4. **The literal check, restated.** REQ-1041005's check "Only the allowed files changed: `git diff --cached --name-only`" is run as written and its output compared with the reconciled list. The PR body reports the result against the reconciled list and says plainly that against the issue's old list the same output does not pass (it shows `findings.py` and every `.dev/` path). The check is never reported as passing against the old list.
  5. **Accepted risk, named.** The owner directed this claim in chat ("Claim issue 1041, full pipeline and submit"). That authorizes the claim and the pipeline; it is not a recorded approval of the new file list. Going ahead on the reconciled list without that approval is an accepted risk, listed in "Open risks and unverified items" and in the PR body, which uses `Refs #1041` so the owner reviews the scope before closing.
- **Risk**: High, accepted. If the owner rejects the reconciled list, the PR must be cut back or split; the slicing of Changes 10 and 27 (commits 2 and 3 share no file) keeps that cheap.

### Change 22: Cache freshness rule and a fresh-cache test (INV-002, MEDIUM; repair 4)
- **Source**: `invariant-probe.md` INV-002; Variant C section 8, fourth bullet ("Callers must reuse a cache only for the same resolved root and unchanged snapshot/file view").
- **Target**: Base, section 2 "Docs" bullet (append one docstring sentence); section 5 (new row T10); section 8 "Shared `cache`" bullet (restate).
- **Rationale**: INV-002: `cache[path]` stores `("unreadable", None)` and `("outside-root", None)` and is keyed by path only (`findings.py:174-185`), so a retry with the same dict after fixing a file, or one dict shared across two roots, gives a stale verdict, which strict mode turns into a raise. C round 1 named it; no round-2 resolution carries it. C-016, level L3, unanimous, 80% (edge-case lists of all three).
- **Integration point**: docstring of `check_finding_citations`: "The cache is keyed by path only; reuse one dict only for the same resolved root and an unchanged snapshot and file view; a strict retry after a fix needs a new dict." T10 `test_hard_fail_retry_needs_a_fresh_cache` in `tests/review/test_review_verify_citations.py`: strict call on a finding whose file is absent raises; the file is then written; a strict call with a new dict passes; a strict call with the old dict still raises (CHAR for the documented staleness). No cache-invalidation code is added.
- **Risk**: Low. Docstring and test only.

### Change 23: Re-run base-captured pins after the rebase (INV-003, MEDIUM; repair 4)
- **Source**: `invariant-probe.md` INV-003.
- **Target**: Base, section 7, "Order of checks" (insert a step before the push).
- **Rationale**: INV-003: three bases are in play (`7efa22639` debate, `891f61d77` claim baseline, `51fc62701` issue body); the issue and CLAUDE.md pre-PR check 2 require a rebase onto `origin/integration` before pushing; issue 1042 writes the reserved `debated` stage, and 917 and 1043 touch the same files. A-007 QUALIFY, 90%.
- **Integration point**: after `git fetch origin` and the rebase onto `origin/integration`, re-run the pin tests (G1, G2, T9) on the rebased tip. If a pin fails, diff its inputs (`src/superclaude/cli/review/manifest.py`, `src/superclaude/cli/review/verify_cmd.py`, the test fixtures) between the capture base and the new base. Re-capture a constant only when that diff shows `origin/integration` changed those inputs, name the new capture commit in the test comment and in the PR body; otherwise treat the failure as this change's regression and fix it.
- **Risk**: Medium. A re-capture on the wrong evidence would hide a regression; the rule ties every re-capture to an upstream diff.

### Change 24: Resolved absolute `root` as a documented precondition (INV-004, MEDIUM; repair 4)
- **Source**: `invariant-probe.md` INV-004.
- **Target**: Base, section 2 "Docs" bullet (append one docstring sentence); section 5 (new row T11); section 8 (append a risk row).
- **Rationale**: INV-004: `findings.py:177` compares `root != target and root not in target.parents` with a resolved `target`; the probe ran it and found a relative `Path(".")` root and a symlinked root both reported `outside-root` for every citation. `verify_cmd.py:82` resolves; existing direct tests pass `root.resolve()`. A future Decide caller that skips `.resolve()` would hard-fail every citation. No variant states it.
- **Integration point**: docstring: "`root` must be an absolute, resolved path (`Path.resolve()`); an unresolved root reports every citation as `missing-file`/`outside-root`." Every new strict test passes `root.resolve()`. T11 `test_unresolved_root_reports_outside_root` (CHAR, default mode): a relative root flags `outside-root`, which documents the precondition. The function does not resolve `root` itself, because that would change default behaviour for direct callers.
- **Risk**: Low. Docstring and test only.

### Change 25: Strict container cases tested with `is None`, not truthiness (INV-005, MEDIUM)
- **Source**: `invariant-probe.md` INV-005.
- **Target**: Base, section 5 (new row T5b, parametrized); section 2 (one sentence beside Change 4).
- **Rationale**: INV-005: today's line is `finding.get("citations") or []` (`findings.py:209`), so `[]`, `0`, `""`, `False` and `{}` all read as absent; a strict branch placed after that line passes them silently, a false negative for a hard-fail check. The resolutions name "non-list, empty, over 8" but list only a string, an int and 9 items. X-010, unanimous, 75%, leaves this open.
- **Integration point**: section 2: "The strict branch tests `finding.get("citations") is None` before any other step; the default branch keeps `or []`." T5b `test_hard_fail_rejects_an_invalid_citation_list`: strict with `citations` set to `[]`, `0`, `""`, `False`, `{}`, `"abc"`, `5` and a list of 9 valid citations each raises with exactly one row `(0, None, "malformed-citation", "citations must be a list of 1 to 8 citations")`; a list of 8 valid citations passes; absent and `None` return `[]`; the same inputs in default mode do not raise (CHAR for default).
- **Risk**: Medium. The cases must be written against the real message of `findings.py:157`.

### Change 26: One shared container rule, members checked one by one (INV-006, MEDIUM)
- **Source**: `invariant-probe.md` INV-006; C round 2 "New aggregation trap" ("A's proposed unconditional preliminary call could therefore defeat the all-failures promise ... check each member separately for a valid-size list").
- **Target**: Base, section 2 "What stops a strict call" (insert the implementation rule); section 5 row T6 (append a case); "Out of scope" bullet "edits to `check_citation_file`" (unchanged; this change touches `check_anchor_or_citations` only).
- **Rationale**: INV-006: `check_anchor_or_citations` returns either the container message (`findings.py:156-157`) or only the first member error (`:158`) from one call, so calling it for strict mode collapses several malformed members into one; pre-testing list and 1-8 in the strict branch copies the rule A and B objected to (X-010); comparing message strings is brittle. The probe names the fix: "A small shared helper cut from findings.py:156 (default output unchanged) would settle it; no variant proposes it."
- **Integration point**: move the test and message of `findings.py:156-157` into one private helper in `findings.py` (working name `_citation_list_error(citations) -> str | None`, returning `"citations must be a list of 1 to 8 citations"` or `None`). `check_anchor_or_citations` calls it and returns the same strings as today (its existing tests in `tests/review/test_review_findings_v2.py` must stay green unedited). The strict branch calls it for a non-`None` value; on `None` from the helper it walks members, each `check_citation_shape` error becoming its own `malformed-citation` row with its own number. T6 adds: two malformed members plus one missing-file citation give three rows in citation order, and the malformed members are never read. This stays inside `findings.py`, an allowed file, and adds no module.
- **Risk**: Medium. It edits `check_anchor_or_citations`, which the block parser uses; the guard is that its return strings stay identical and the existing parser tests run unedited.

### Change 27: One pull request against the story's order and issues 1043 and 917 (INV-019, MEDIUM)
- **Source**: `invariant-probe.md` INV-019; story line 23 ("land the one-line lens edit first, then the `hard_fail` switch on the existing shared check") and line 27 ("#1041 merges first (one line, S)").
- **Target**: Base, section 7, "One branch, one PR, three commits" bullet and PR body bullet (append); "Open risks and unverified items" (one row).
- **Rationale**: INV-019: one PR makes the one-line lens edit wait for the review of the larger strict change, while 1043 rewrites the `findings_v2.py` import block and 917's plan schedules the same two edits. A-009, level L1, unanimous, 90% (one PR, `Refs #1041`); A-003, unanimous, 88% (story's decided block in the PR body). The seed brief constraint fixes one PR for this branch.
- **Integration point**: section 7 adds: (a) commit order 2 (lens) then 3 (`hard_fail`) keeps the story's order inside the PR; (b) before pushing, `git log origin/integration -- src/superclaude/cli/review/findings_v2.py src/superclaude/cli/review/findings.py` is checked for edits from 1043 or 917, and the branch is rebased before the push (Change 23); (c) the PR body records that 1041 builds both edits and 917's plan drops its Tasks 1 and 2 (story decided block), and that if the owner wants the lens edit landed first on its own, commit 2 can go into its own PR because commits 2 and 3 share no file (offered, not done). One PR instead of two is listed as an accepted risk.
- **Risk**: Medium, accepted. The owner directed one PR; the mitigation is the separable commit 2.

### Change 28: State what the manifest guard proves and how REQ-1041004 is reported (INV-025, MEDIUM)
- **Source**: `invariant-probe.md` INV-025; A round 2 new evidence (`git log --name-status`: the shadow manifests were added once in `fc4b22402`, never modified).
- **Target**: Base, section 6, "Not provable" and "Unchanged means unchanged files" bullets (restructure into one "What the guard proves" bullet).
- **Rationale**: INV-025: `manifest.py` imports only the standard library (`manifest.py:29-36`), so neither edit can reach it; G3 shows only that today's `mf.validate` accepts the 13. "Unchanged" rests on the allowed-file diff (no `.dev/reflect` path staged) and on `fc4b22402`. C-013, unanimous, 92% ("identity marked inferred").
- **Integration point**: section 6 states: G1, G2 and G3 live in `tests/review/test_review_manifest.py`, so REQ-1041004's command `uv run pytest tests/review/test_review_manifest.py -q` runs them; G3 cannot fail because of this change and is a guard against later edits, not proof the edits are harmless; "the 13 recorded manifests are unchanged" is shown by the staged-file list of Change 21 (no `.dev/reflect` path) plus the file history (`fc4b22402`, one add, no later change); identity with the spec's 13 is INFERRED. The PR body reports REQ-1041004 as "met by inference" with those three supports. A trimmed member (folder present, file gone) now fails G3 because of the literal list of Change 13.
- **Risk**: Low. Wording and reporting.

### Change 29: Import `CitationCheckError` inside the tests (INV-026, LOW; repair 4)
- **Source**: `invariant-probe.md` INV-026.
- **Target**: Base, section 5, rows T5, T5b, T6 and T10 (append an implementation note under the table, inside the table's notes column of T5).
- **Rationale**: INV-026: a module-level `from superclaude.cli.review.findings import CitationCheckError` makes `tests/review/test_review_verify_citations.py` a collection error on the base, which erases the base evidence for REQ-1041003 and for the pins in the same file. `base-selection.md` repair 4 names it.
- **Integration point**: the strict tests reach the class as `fnd.CitationCheckError` through the module object inside the test body (or `getattr(fnd, "CitationCheckError", None)`), never in a module-level `from ... import`. On the base they then fail with `AttributeError` or `TypeError` in their own body, which is the "fails before" evidence, and the other tests in the file still run.
- **Risk**: Low. Test-only.

### Change 30: Grouped LOW probe items (INV-007, INV-008, INV-011, INV-013, INV-014, INV-017, INV-021, INV-030)
- **Source**: `invariant-probe.md` LOW UNADDRESSED rows.
- **Target**: Base, section 2 "Docs" bullet, section 3 deferred contract, section 5 row T4b, section 8 risk table (append).
- **Rationale**: the Gate results list these as "LOW UNADDRESSED items (no action under the gate)". Each is cheap to state; none changes code beyond a docstring line or a test parameter.
- **Integration point**:
  - INV-007: docstring line "`snapshot` is a set of repo-relative path strings; an empty set flags every citation." No test.
  - INV-008: section 8 row: a citation path with a NUL byte passes `check_citation_shape` and makes `resolve()` raise a plain `ValueError` that escapes the `except OSError` at `findings.py:184`; the "Advisory, never raises" docstring is already false for that input. Recorded, not fixed here (edits to `check_citation_file` are out of scope); a strict caller that catches `ValueError` cannot tell it from `CitationCheckError` and should catch `CitationCheckError` first.
  - INV-011: section 2 states the sentinel once: row number 0 with citation `None` means "the citation list itself", unlike `cluster.py`, which counts citations from 0. Section 3's deferred `--strict` contract adds: a future writer must render or skip row 0 and never read `citation["path"]` from it.
  - INV-013: carried by Change 14 (PR body records the 150-line departure); the PR body also notes the claim's two estimates (5 hours at `issue-summary.md:6,27`, 8 hours at `:40`).
  - INV-014: section 8 row: lines come from `str.splitlines()` (`findings.py:182`), which also splits on form feed and U+2028, so strict mode can raise `out-of-range` or `quote-not-found` on a citation numbered by an editor in such a file; probability Low, accepted because strict is opt-in.
  - INV-017: section 8 row: the built refusal text assumes `LENSES` is a sequence of at least two entries; issue 1043's registry must rebuild the message, and T2's exact-text pin exercises the refusal path, so a dict-based registry fails T2 loudly rather than silently.
  - INV-021: T4b adds one case: a block with `lens="decide"` and lines with no lens clusters the same as lines with `lens="decide"` (same clusters, same `fp`); section 8 notes that this diverges if `PRIMARY_ROLES["decide"]` is ever added.
  - INV-030: carried by Change 10 (stop rule when the base run is red); section 8 adds that tests reading `.dev` skip when it is absent, so results differ between a checkout and an sdist.
- **Risk**: Low. Notes and one test parameter.

### Part 6: merged spec outline

Section order of the merged document, with the changes that land in each. Base text not named by a change is kept as written in Variant B.

| Order | Section | Kept from B | Changes applied |
|---|---|---|---|
| 0 | Header: title, branch `ironbelly/issue-1041`, base `7efa22639`, Decide defined, change set (2 source files, 4 test files, no new module, no CLI change) | stance line | 7, 18 |
| 1 | Accept `decide` in findings_v2 (tuple, built refusal text, search record, unchanged rules) | all bullets | 7, 16, 17 |
| 2 | Strict mode of the shared checker (API, exception, order of work, what stops a strict call, container rule, default unchanged, docs) | API, exception class, all-failures order, default path | 4, 11, 12, 15, 22, 24, 25, 26, 30 |
| 3 | `review verify-citations` option: none; deferred future contract | choice and reason | 9, 30 |
| 4 | Allowed-file list reconciliation (old list superseded, reconciled list, written before edits, literal check restated, accepted risk) | old list, why stale | 21 |
| 5 | Test plan (one table: #, file, name, asserts, fails before because; CHAR labels) | T1-T8 | 1, 5, 6, 16, 17, 18, 22, 24, 25, 26, 29, 30 |
| 6 | Manifest guard (G1 stage tuple, G2 default manifest, G3 literal 13, blocked path, what the guard proves) | G1, G2 core, existing-coverage note | 3, 8, 13, 28 |
| 7 | Slicing and pull request (base run, three commits, rebase and re-run pins, checks, PR body content, `Refs #1041`, `/sc:pr-submit --monitor 3` on the fork, never merge) | three commits, `Refs`, order of checks | 6, 10, 14, 15, 23, 27 |
| 8 | Edge cases and risks (table: risk, probability, impact, mitigation) | every B risk | 9, 19, 22, 24, 30 |
| 9 | Requirement map (REQ-1041001..006 to section, test and evidence; observed or inferred) | (new) | 2 |
| 10 | Open risks and unverified items (INFERRED, UNVERIFIED, ACCEPTED RISK) | B's "Not provable" | 20, 21, 27, 8 |
| 11 | Out of scope | B's six bullets, plus "no new fixture file without an explicit scope expansion" | 21 |

## Changes NOT Being Made (with rationale)

| Diff Point | Non-Base Approach | Rationale for Keeping Base (or the converged resolution) |
|------------|-------------------|---------------------------|
| X-001 | C: strict raises on the first failing citation; exception carries only `flag` and `reason`; text `{flag}: {reason}` | X-001 L3, unanimous, 95%: "all failures, one raise". C round 2 response 1 ACCEPTED: a first-only exception loses the citation number and the full repair list. |
| X-002, C-003 | C: keyword `hard_fail` on both `check_citation_file` and `check_finding_citations` | C-003 L2, unanimous, 90%; X-002 85%. C round 2 response 2 accepted the finding-only interface. Only `check_finding_citations` knows the citation number (`findings.py:209`); `check_citation_file` keeps "Advisory, never raises". The story wording is handled by Change 15, not by a second raise point. |
| X-004 | C: raw-byte digests of the 13 recorded manifests | X-004 L3, unanimous, 90%: "no digests". C round 2 response 5 withdrew them as redundant with the allowed-file check; the files were added once in `fc4b22402` and never changed. |
| X-004 | C: never skip when records are missing | C round 2 response 6 ACCEPTED a skip when `.dev/reflect` is absent (the sdist ships `tests/` but not `.dev/`; two existing tests skip the same way). C's acceptance requirement survives as Change 3 (a skip is never evidence). |
| X-010, C-005 | A: an invalid container "raises" without naming a failure row | X-010 L3, unanimous, 75%, names the B/C row-0 sentinel; B and C resolutions 5 and 3 both use `(0, None, flag, reason)`. One payload shape for every strict failure; INV-011 note in Change 30. |
| C-014, X-008 | C: two commits, with the decide edit in commit 1 beside the guards | C-014 L2, unanimous, 95%; X-008 95%. C round 2 response 4 ACCEPTED a guards-only first commit: only that shows the guards green on untouched code. |
| U-013, C-016 | C: a controlled read-failure test for unreadable files | C round 2 response 11 withdrew it: the existing missing-file fixture is already in the snapshot and asserts `not-readable` in `tests/review/test_review_verify_citations.py`. C-010 notes 2 of 3 drop it. |
| C-012 | C: pin the saved bytes of the default manifest as written by the writer | C-012 L3, majority (A, B), 65%: `sha256_json` plus B's literal 15 keys (Change 8). C's point that the digest and writer serialize differently is recorded in "Open risks and unverified items", not built. |
| S-002 | C: full absolute worktree paths in every citation | S-002 L1, majority (A, B), 65%. Absolute worktree paths break in any other checkout; C kept them only because its own task instructions required them (C round 2 response 8). |
| C-002 | C: "search again before implementation" for other lists of the three lens values | C-002 L1, majority (A, B), 65%: B's recorded search (only `findings_v2.py:39` and `:109`) stands. A later upstream change is caught by the rebase check of Change 27, not by a repeated search instruction. |
| C-001, X-006 | A and C: a literal refusal sentence | C-001 L1, unanimous, 95%; X-006 95%. A round 2 response 3 and C round 2 response 10 accepted the built text: `findings_v2.py:124` already builds a refusal from data. |
| U-001 | A: drift test 5.1c (refusal text names every `LENSES` member) | A round 2 response 3: "Keep B's exact-text pin; drift test 5.1c becomes redundant"; B round 2 agrees. The future-registry case of INV-017 is a risk note in Change 30; T2's exact-text pin already fails loudly on a registry. |
| U-002, C-012 | A: test 6c, `manifest.py` imports no findings module | C-012 majority: B resolution 8 "no AST import test", C resolution 8 "Drop ... the import-boundary test". A round 2 response 2 itself says it is not REQ-1041004 evidence. Change 28 states the import fact in prose instead. |
| U-003, X-003 | A: report the `mf.validate` pass count over all 31 manifests and mark REQ-1041004 "UNVERIFIED as written" | X-003 L3, unanimous, 95%. A round 2 response 1 ACCEPTED: the 31 are the wrong set; the 13 are found by the exit-script rule and are tested directly (Change 13). |
| X-004 | A: no test reads `.dev/reflect` | X-004 L3, unanimous, 90%: the 13 are tested by a literal list with a skip only when the folder is absent. |
| X-009 | A: commit 4 stages `.dev/issues/1041` | X-009 L2, unanimous, 96%; A round 2 response 7 ACCEPTED. Story step 9 (`stories/1041.md:49`) forbids `.dev/issues/`. The brainstorm folder is still on the reconciled list under repo practice (Change 21). |
| C-015, COMP-1 | A: per-commit `uv run pytest tests/review -q` only, with no `make sync-dev`, `make verify-sync`, `make lint` or `tests/cli/reflect` | COMP-1 NOT MET for A in the validated scoring. C-015 L2, unanimous, 92%: B's order of checks plus the base run (Change 10) and observed results (Change 6). |
| C-007 | A: `findings.py` "fills the one shared module slot" of the old allowed list | C-007 L2, unanimous, 90% names B. Treating `findings.py` as already inside the old list would make the REQ-1041005 check look like a pass against the old list, which INV-024 forbids. Change 21 supersedes the old list openly instead. |

## Risk Summary

| Change # | Risk | Impact if Failed | Rollback |
|----------|------|------------------|----------|
| 1 | Medium | Default-output pins hold wrong constants and either pass a regression or fail a correct change | Revert to base T9 (key-set check) and re-capture on the base |
| 2 | Low | Additive table; a wrong row misreports one requirement | Remove the Requirement map section |
| 3 | Low | Additive reporting rule | Remove the two appended bullets in section 6 |
| 4 | Medium | Silent strict pass on an invalid `citations` value | Revert to base section 2 bullet; Changes 25 and 26 depend on it and revert with it |
| 5 | Low | Test-only; a wrong case fails loudly | Remove row T4b |
| 6 | Low | Test-only | Remove the added parameters and the observed-results sentence |
| 7 | Low | A mistyped path misleads a reader | Restore base `<pkg>` wording |
| 8 | Medium | Base-captured digest moves after a rebase | Remove the digest assertion from G2; keep the literal 15 keys |
| 9 | Low | Wording | Restore base section 3 bullet; drop the added section 8 row |
| 10 | Low | One extra full run; a red base stops the work, as intended | Remove step 0 and restore the commit 1 sentence |
| 11 | Low | Name only | Restore `malformed` |
| 12 | Low | Message format differs from a later caller's expectation | Restore B's single-line format |
| 13 | Low | A listed name is mistyped and G3 fails | Restore B's glob with `len >= 13` |
| 14 | Low | Wording | Restore the INFERRED cap sentence |
| 15 | Low | Reviewer objects to the reading of story lines 28 and 30 | Remove the added sentences; the code design is unchanged |
| 16 | Low | Test-only | Remove the added parameters |
| 17 | Low | Layout only | Restore the "1a" label and the note line |
| 18 | Low | A gloss is wrong | Remove the glosses |
| 19 | Low | Ratings are judgments | Restore the bullet list |
| 20 | Low | Additive | Remove the section |
| 21 | High (accepted) | Owner rejects the reconciled file list; the PR must be cut back or split | Revert section 4 to B's text; split by commit (commits 2 and 3 share no file) |
| 22 | Low | Docstring and test only | Remove the docstring sentence and T10 |
| 23 | Medium | A re-capture hides a real regression | Remove the step; re-capture only on a fresh base run |
| 24 | Low | Docstring and test only | Remove the docstring sentence and T11 |
| 25 | Medium | Cases written against a wrong message fail on a correct implementation | Remove T5b and the `is None` sentence |
| 26 | Medium | The helper changes `check_anchor_or_citations` output and breaks the block parser | Revert the helper; strict branch falls back to its own list test (accepting X-010's duplicate-rule cost) |
| 27 | Medium (accepted) | One PR delays the lens edit for 1043 | Move commit 2 into its own PR on the owner's request |
| 28 | Low | Wording and reporting | Restore B's "Not provable" bullets |
| 29 | Low | Test-only | Restore a module-level import (base run then loses this file) |
| 30 | Low | Notes and one test parameter | Remove the added notes and the T4b case |

## Review Status
- [x] Auto-approved (default)
- [ ] User-approved (--interactive)
- Approved by: auto
- Approval timestamp: 2026-12-22T04:29:20Z
- Note: auto-approval covers this refactoring plan only. It is not an owner approval of the reconciled allowed-file list (Change 21, INV-024), which stays an accepted risk.
