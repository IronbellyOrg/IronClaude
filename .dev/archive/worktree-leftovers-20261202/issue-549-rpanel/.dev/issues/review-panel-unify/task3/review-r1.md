# Review r1

## Verdict

FAIL

One Blocking finding (B1, in the F2 draft). Everything else meets the brief. The code facts tagged VERIFIED hold on `origin/integration` at `51fc62701`.

## Blocking findings

**B1 (Safety and Decision). F2 card D1 offers two options that the owner's go already ruled out, and one of them would mean writing on #549.**

- Where: `drafts/f2-body.md` line 11 (card D1), line 5 (the bold ask in the TL;DR, "first answer cards D1 and D2 below on where they live"), and line 7 ("Decisions: 2 open"). The same ask is repeated in `drafts/992-comment.md` line 45 ("it asks you where they live").
- The problem: card D1 asks "Where do Decide's two engine edits live?" and offers:
  - `D1-b`: "make this issue a sub-issue of #992 (it then joins #992's close rule)";
  - `D1-c`: "file them under #549 as decision 9 wrote".
- Why that is out of scope:
  - The brief's requirement 1 says of the four follow-ups: "None is a sub-issue of #992 and none joins #992's close rule". That rules out `D1-b`.
  - The hard rules say "no writes planned on ... #549". `record.md` ("Owner go and scope") repeats this as "No writes on #550, #549, ...". That rules out `D1-c`.
  - The owner's go also names F2 itself as the home of "the engine edits the Decide spec proposes".
  - So the question is already answered by the owner. The card reopens it, and the only option left in scope is `D1-a`.
- The draft contradicts itself: its own case bans (line 78) say "no write on #917 or #549", yet `D1-c` would require exactly that write if the owner picked it.
- Fix:
  1. Remove card D1.
  2. State as a fact, tagged INFERRED and citing the owner's Task 3 go of 2026-12-01, that this standalone issue holds both pull requests. It is not a sub-issue of #992 and nothing is written on #549. This replaces the location part of Decide spec decision 9 and keeps decision 9's intent that the parent's close rule stays unchanged.
  3. Renumber card D2 to D1 and change the count to "1 open".
  4. Drop "where they live" from the TL;DR and from row {{F2}} of `992-comment.md`.

## Medium findings

**M1. The re-check for #1002's F8 does not show two of the four rules it claims.**

- Where: `drafts/1002-body.md`, F8. The command is `grep -n -E "prior lines|coverage|reflect_category|anchor" src/superclaude/cli/review/findings_v2.py | head -20`.
- On `origin/integration` the first 20 matches stop at line 176. They are all `anchor`, `reflect_category` and `coverage_rows` lines.
- The prior-line refusal (line 281, "does not accept prior lines") and the empty-block coverage rule (lines 292 to 296) fall past `head -20`.
- The fact itself is true; I checked it with `grep -n -E "prior|empty|observed"`. But someone re-running the stated command cannot confirm rules 2 and 3. Fix: drop the `| head -20`, or cite the lines `sed -n '124,125p;161,162p;279,281p;292,296p'`.

**M2. The re-check for F4's F4 does not prove the fact.**

- Where: `drafts/f4-body.md`, F4, "findings-v1 keeps unknown keys without checking them". The re-check is `sed -n 194,195p findings.py`.
- Those two lines are `obj.setdefault("refs", [])` and `res["findings"].append(obj)`. They show that the whole object is kept. They do not show that `_check_finding` has no unknown-key check.
- The fact is true: I grepped `_check_finding` and found no check of unknown keys. A better re-check would also point to `_check_finding`, about line 90 onward.

## Notes

- N1. `drafts/f3-body.md`, "Tried and wrong": the text in quotation marks, "reflect keeps its briefs, calibration, evidence gate and debate", is not word for word. The design at line 23 reads "reflect keeps briefs, blind calibration, the evidence gate, the rubric, the debat[e] ...". Quote it exactly or remove the quotation marks.
- N2. `drafts/f3-body.md` treats `docs/reference/review-panel-callers.md` as an existing file: it lists it as an allowed file ("a section on the strategy") and greps it in "Done when". The file is not on `origin/integration`. RP-2 (#998) creates it, per #1009's F1. F3 is blocked by #1009, which follows RP-2, so this works out in practice. One clause saying RP-2 creates the file would help.
- N3. `drafts/f2-body.md` re-check step 1 covers answers `D2-a` and `D2-b` only. It says nothing for `D2-c`. This becomes moot if D2 is renumbered under B1.
- N4. `drafts/f4-body.md` line 7 replaces the decisions header with "**Decisions: N/A: no open decision.**" and drops the template's standard sentence. The template allows "N/A: no open decision" in place of the table, so this is a matter of form only.
- N5. `drafts/f1-body.md` line 5 and `drafts/992-comment.md` line 33 say two findings on line 10 of two different files "count as the same defect". `same_defect` (`findings.py` lines 367 to 379) treats them as one defect only when their refs overlap or both have no refs. Also, `review merge` reads one document today, so this cannot happen yet. The design's wording is "can merge". Consider "can count as".
- N6. Re-check line ranges are slightly off in a few places, with no change to the facts:
  - `verify_cmd._check` runs from line 42 to line 73, not 72.
  - The F1 citation `findings.py:363-377` starts at `_spans` and ends one line before `same_defect`'s `return True`.
- N7. The four child drafts end with a blank last line after `<!-- issue-template: standard -->`, the same as their live bodies. This is not a change.

## What I checked

- Read the brief, the Standard template (`task2/src/issue-921.txt` lines 389 to 463), all eleven drafts, the live bodies, `live/917.json`, `record.md` and `live/dup-search.txt`. Also read the evidence file `findings-v1-v2-cycles.md`, sections 5 to 10, and the Decide spec at lines 385 to 396 and 517 to 528.
- Template conformance of F1 to F4:
  - all 8 headings are present;
  - the closing marker is the last line;
  - the only placeholders are `{{F1}}` to `{{F4}}` and the header comment's `<reason>`, which is template text;
  - every title in `titles.tsv` has the prefix "[Review Engine]";
  - each body says it is not a sub-issue of #992 and is outside #992's close rule.
- Blocked-by edges are proposed as the brief says and marked INFERRED in each body: F1 and F3 by #1009, F2 and F4 by #1002. The reverse links are in #1002 (F2, F4) and #1009 (F1, F3).
- Ran `diff live/N.body.md drafts/N-body.md` for 1001, 1002, 1006, 1009 and 992. Every edit only adds text, except the three edits to #992 that the brief requires. No existing item was removed. The "Reflect diff is empty" check is still in #1002 (line 68).
- #1001: G6 names all five Convergence items. The Gate P part 3 box fails the plan if the section is missing or relies on an unanswered card.
- #1002: G4 puts citation checking in `cli/review` with one shared function. G5 has one test for each of the four rule differences.
- #1006: G3 records the finding format, the parser and the ledger schema, and old records still validate.
- #1009: G4 is there.
- #992:
  - the S9 row has the date, the owner's words and the links to RP-4, 5, 9 and 12 and F1 to F4;
  - the out-of-scope line replaces both phrases and adds F3 and F4;
  - the check-line wording matches the brief exactly;
  - the counts still read "11 open, ✅ 1 answered";
  - the body is 62,552 characters, under 65,536.
- `992-comment.md` carries the substance of the evidence file: the seven fields, the four rules, why D1-a was chosen, the debt it keeps and where the condition is carried.
- Hard rules:
  - no em or en dash in any added text, checked by diffing against the live bodies and searching all of F1 to F4 and the comment;
  - no `sc:issue:claim` or `sc:issue:accuracy-check` anywhere in the drafts;
  - no planned write on #550, #549, #520, #487, #877, #733, #734 or #890, apart from F2's option `D1-c` (B1);
  - the F2 decision 10 claim matches #917's comment part 2 (issuecomment-7224746992): "ANSWERED ... 'yes, now'". Decisions 8 and 9 match too.
- Code facts: re-ran every VERIFIED re-check with `git show origin/integration:<path>` after `git fetch origin`. `origin/integration` is at `51fc62701`, the same commit the drafts name. These hold:
  - `ledger.py` lines 196 and 197 (`span`, `span2`);
  - `merge_cmd.py` `--doc` takes one required file;
  - `same_defect`, `_spans` and the 3-line tolerance;
  - `findings_v2.py` imports on lines 15 to 22 and `LENSES` on line 36;
  - no `LENSES` anywhere in `tests/review/`;
  - `cluster.py` `PRIMARY_ROLES` on lines 67 to 71, the empty fallback on line 133, `SPAN_TOLERANCE` and "disputed";
  - `verify_cmd._check`;
  - the `card_convert.py` and `cluster.py` private imports;
  - two `parse_block` functions;
  - `self_confidence` and `channel_of` used only in `findings_v2.py`, its tests and the YAML card fixtures;
  - the F4 "Done when" grep prints exactly the 7 lines it claims;
  - the manifest has a `debated` stage;
  - reflect SKILL.md lines 161 (Wave 4 adversarial), 311 and 338;
  - auggie-review SKILL.md lines 221 and 228, implement `refs/qa.md` lines 25 to 29, pr-submit SKILL.md line 304;
  - none of the three code-review skills mentions findings-v1, findings-v2 or `review-ledger/1`;
  - design lines 342 and 553 (O-5);
  - the design's "strict superset" (line 168);
  - each findings file has exactly one commit, PR #498 or PR #519;
  - every test file, `ledger_cmd.py`, `telemetry*.py` and the adversarial skill and agents named as existing do exist.
- Not checked: live GitHub state. I made no gh calls and relied on the `live/` snapshots. I did not judge the size estimates, which the drafts mark INFERRED.
