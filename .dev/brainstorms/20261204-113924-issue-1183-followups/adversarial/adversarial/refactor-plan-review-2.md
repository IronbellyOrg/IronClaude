# Second review of the refactoring plan (refactor-plan.md)

## Verdict

PASS (with notes). No blocking finding remains. Three of the first review's four graded findings are fixed; F2 is fixed in substance but its quoted needle does not match the source (N1, MEDIUM, not blocking).

Checked, all read-only on 2026-12-04:

- `pyproject.toml:68-74` read directly.
- The whole plan (385 lines) read in three chunks.
- `refactor-plan-review.md` (F1 to F11) read first.
- `round2-advocate-B.md` lines 30-50, 69-125 and 155 compared with the quoted needles of Change 10 and Change 18.
- `round3-advocate-A.md` amendment 5 and `blind/variant-A.md` lines 5-11, 112-117 and 281.
- `tests/skills/test_issue_estimate_apply.py` fixture `SUMMARY` (line 92) and `estimate_lookup.py` (no `spec-route` text anywhere in it).
- `SK/refs/claim.md:64`, `SK/refs/estimate.md:33` and `:40`, `tests/skills/test_issue_estimate_claim_wiring.py:111-121`, `SK/templates/launch-prompt.md:59` and `PKG/core/WORKER-CONTRACT.md:421`.

## Status of the first review's findings

| Finding | Status | Where in the plan | Check made |
|---|---|---|---|
| F1 (BLOCKING) `pyproject.toml:71` | FIXED | line 11 (Overview), line 41 (Rationale), line 42 (new `<cli>` bullet) | `pyproject.toml:70` is `[project.scripts]`, `:71` is `superclaude = "superclaude.cli.main:main"`, `:72` is `ic = ...`. The plan now keeps `:71`. The only "line 70" left (plan line 41) says line 70 is the heading, which is true. No sentence calls line 70 the superclaude entry. |
| F2 (BLOCKING) overturned `_headline` "untouched" sentence | FIXED in substance; needle misquoted (see N1) | Change 10 edit 4, plan line 103; the replacement is consistent with Change 7 (line 78) and Change 12 (line 118) | The edit now removes the claim and gives the replacement "Item 2 does not touch `_headline` (item 4 changes its class-p50 branch, FR-009)". But the sentence the plan quotes is not in `round2-advocate-B.md` part (d) with that wording. The actual text, line 123, is: "...with no second parse and no flag; `_headline` and its outside caller stay untouched. Body: return `text` unless ...". The plan quotes "`_headline` and its outside caller `.dev/estimation/tools/launch_before_after.py:132` are untouched." The path form comes from `round3-advocate-A.md` amendment 5, not from part (d). |
| F3 (BLOCKING) "never contains `spec-route: design`" | FIXED | Change 12, plan line 118; Change 26 R-2, plan line 277 | A search of the plan for "never contain" finds only line 118 and line 277, and both are the quoted old phrase inside a replacement instruction. The T-10 fixture and T-01 and T-04 values were checked against the new form (details below). |
| F4 (MEDIUM) `T-06` cross-reference | FIXED | Change 10 edit 2, plan line 101 | The source has "B's T-06 (two phase 3 runs, ...)" at `round2-advocate-B.md` line 93. The plan turns it into "T-08". T-08 is `test_a_raised_route_is_stable_on_a_second_phase_3_run`, which is the two-run test. Change 12 line 116 and matrix row 4 also name T-08. |
| F5 (NOTE) "evidence 1" and the start of the passage | FIXED in intent; needle misquoted (see N2) | Change 18, plan line 177 | The plan now says to copy "from the bold words ... to the end of that paragraph", and the bold words exist at `round2-advocate-B.md` line 155. The phrase it tells the executor to replace, "after evidence 1 was taken", is not in the source. The source ends "...changed on `integration` since evidence 1." |
| F6 (NOTE) "three sentences" | FIXED | plan line 101 says "two sentences" | Source lines 91: two sentences. |
| F7 (NOTE) edits 4 to 8 | FIXED | plan line 141 ("Edits 4 to 8") | Only `SK/refs/estimate.md` is hashed. |
| F8 (NOTE) period placement | FIXED | plan line 71 ("before the final period") | n/a |
| F9 (NOTE) order inside `### The rule` | FIXED | plan line 104 ("(a), (b), (c), the kept line 90 paragraph, the new line 92 text, (d)") | n/a |
| F10 (NOTE) T-19 function | FIXED | plan line 245 (`et.run(SNAPSHOT, COMMIT, out, copy)`) | n/a |
| F11 (NOTE) duplicate `_headline` sentence | NOT FIXED, no action needed | plan lines 78 and 118 | The two statements agree word for word in substance (item 4 changes only the class-p50 branch). Redundant, not contradictory. |

F3 detail:

- T-01's `"spec-route: design" not in text` holds for both parametrized values. The fixture is `design - a reason` or `design — a reason`, so the raised line is `- spec-route: brainstorm — raised by the estimate: ... (the worker wrote: design - a reason)`. The text "wrote: design" is not "spec-route: design". The rest of `SUMMARY` has no such text, and `estimate_lookup.py` writes no `spec-route` text. So the assertion is not too strong for T-01.
- T-04's five values (`designer — x`, `Brainstorm — r`, `brainstorm-ish - r`, `— no word`, empty) carry no `"spec-route: design" not in text` assertion, so nothing is too strong there.
- T-10's fixture `design — has spec-route: design, a \1 and \g<word>` gives a raised line whose tail contains `spec-route: design`. T-10 asserts only that the line starts with `- spec-route: brainstorm — raised by the estimate: `, that it appears once, that the first word is `brainstorm`, and that `brief.build(...)` does not refuse. All of these hold for the quoted case. Its tail text `has spec-route: design` has no leading `- `, so a count of `- spec-route:` stays 1.
- The properties line (plan line 118) and R-2 (plan line 277) now say the line start is pinned and the quoted case is residual R-quoted-route. Both are consistent with T-10.

## New findings

| ID | Grade | Change | Defect | Evidence | Fix |
|---|---|---|---|---|---|
| N1 | MEDIUM | 10 edit 4 | The sentence the plan tells the executor to replace is not in the source with that wording, so an executor that searches for it finds nothing. If it does not notice the near match, the overturned claim stays in part (d). The nearby spec text still says item 2 does not touch `_headline` (Change 7 and Change 12), so the merged spec would contradict itself. Not blocking: the plan names the claim, the finding (INV-029) and the exact replacement, and the intent is unambiguous. | `round2-advocate-B.md` line 123: "...no flag; `_headline` and its outside caller stay untouched. Body: ...". The plan, line 103, quotes "`_headline` and its outside caller `.dev/estimation/tools/launch_before_after.py:132` are untouched." The source has no path, uses "stay", and the words are a clause after a semicolon, not a sentence. No acceptance row reads part (d): row 13 reads FR-002 only. | Say: replace the clause "; `_headline` and its outside caller stay untouched" in part (d) with ". Item 2 does not touch `_headline` (item 4 changes its class-p50 branch, FR-009)", keeping "Body: ..." after it. |
| N2 | NOTE | 18 | Same kind of misquote: the plan says "after evidence 1 was taken" becomes "after the reproduction check of 2026-12-04", but the source reads "since evidence 1." A reference to the merged spec's non-existent "evidence 1" could survive. | `round2-advocate-B.md` line 155 ends "...an input changed on `integration` since evidence 1." | Say: replace "since evidence 1" with "since the reproduction check of 2026-12-04". |
| N3 | NOTE | 12, 26 R-2, "Changes NOT Being Made" row X-004 | Wording stronger than the sources. Change 12 says the two readers look for `spec-route: design` "at the start of the line". The base (`blind/variant-A.md` line 281) says they "test for presence of that text", and both readers are prose ("has the line `spec-route: design`"). Row X-004 says "both templates read it right" without naming R-quoted-route. No named decision rests on it, since R-quoted-route and T-10 already carry the true limit. | `SK/templates/launch-prompt.md:59`, `PKG/core/WORKER-CONTRACT.md:421`, `blind/variant-A.md:281`. | Say "that test for that text" in place of "at the start of the line", and add "(except the quoted case, R-quoted-route)" to row X-004. |

Scan done, no other new defect found:

- Cross references. T-NN, FR-NNN and R-N references in Changes 3, 6, 10, 12, 14, 16, 18, 24, 25, 26, 28 and 30 resolve to one definition each. Examples: T-07 (already complex), T-08 (stable at phase 3), T-09 (CRLF), T-10, T-11, T-12, T-13, T-14, T-15, T-16 and T-20 agree between Change 16, Change 24, Change 25 and Change 28.
- Needles. Docs edit 2's row contains T-14's needle "the lookup script raises it to `brainstorm` when it sets `Complexity:` to `complex`". Docs edit 4's clause is T-13's needle, with its prefix "and the `Complexity:` line from the estimate;" taken from the existing `SK/refs/claim.md:64`. T-14's other needles also hold against the old text (`SK/refs/estimate.md:33` "stays as the accuracy worker wrote it", and `:40` "no step derives it").
- Change 10 regex. The source pattern ends `[ \t]*$`, so edit 1's change to `[ \t\r]*$` has its anchor. The "B's tail wins over A's ... since the script only raises." passage and "Named residuals: R-dup (case 5) and A's Q-2" both exist in the source as the plan quotes them.
- Overview counts. 30 changes. Seven Medium (7, 10, 14, 16, 17, 18, 24), matching the Risk Summary table and the closing paragraph.
- No change introduced by the fixes contradicts another: Change 7 and Change 12 agree on `_headline`, Change 3 and the Overview agree on line 71, and Change 26 R-2 agrees with Change 12.
- Not checked: the `gh` facts of Change 5, and `LK:1484`.
