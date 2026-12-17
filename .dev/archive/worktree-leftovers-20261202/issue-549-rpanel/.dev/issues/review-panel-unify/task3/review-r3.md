# Review r3

## Verdict

FAIL

Two blocking findings, both narrow and each fixable in one or two lines: F4's acceptance check misses one private cross-module use (B1), and F1 can close with two of its three code-review callers unported and nothing tracking them (B2). Everything else the brief requires is present.

## Blocking findings

**B1 (Decision: acceptance check and allowed files). F4 misses `verify_cmd.py`'s use of the private `_check_citation`.**

- Evidence: `git grep -n -E "fv2\._|fnd\._" origin/integration -- src` prints `src/superclaude/cli/review/verify_cmd.py:141: if fv2._check_citation(c) is not None:` (the module is imported at `verify_cmd.py:23` as `from superclaude.cli.review import findings_v2 as fv2`).
- F4's Done-when item 1 says "no private cross-import remains". Its grep covers only `findings_v2.py`, `card_convert.py` and `cluster.py`, and its pattern only matches import lines, so it prints nothing while `fv2._check_citation` is still used (draft `f4-body.md` line 55).
- Fact F3 (line 31) lists the private cross-uses as `card_convert.py` and `cluster.py` only.
- `verify_cmd.py` is not in F4's allowed files (line 45). The obvious clean-up is to make `_check_citation` public, which `cluster.py` and `card_convert.py` need. That breaks `verify_cmd.py:141`, and the "diff would leave the allowed files" rule then forces a stop. If the name is kept instead, the acceptance check passes while a private cross-module use remains.
- Fix: add `src/superclaude/cli/review/verify_cmd.py` (the `_check_citation` call only) to the allowed files and to fact F3. Extend the Done-when check to catch attribute use, for example `grep -n -E "fv2\._|fnd\._"` over `src/superclaude/cli/review/`. Note that the "7 lines" count stays true for the import-line grep.

**B2 (Missing in substance: F1's required scope, "code review (pr-submit, implement QA, auggie-review) on the shared core"). F1 can close with two of the three callers unported and nothing tracking them.**

- G3 (`f1-body.md` line 25) and Done-when item 4 (line 66) need only the one caller chosen in card D1.
- N2 (line 27) sends the other two to "later issues or later pull requests under this one". No Done-when item requires either of those, and no issue is named for them.
- Under option `D1-d` ("build `ledger/2` only and port no caller yet"), Done-when item 4 has no caller at all.
- So F1 can be closed with pr-submit and implement QA (or two others) still off the shared core and nothing recording it. That drops part of the owner's condition as the brief states it for F1.
- Fix: add a Done-when item: "each of the other two callers is ported here, or has its own filed issue linked from this one (owner's go for each)". Also say what closes F1 under `D1-d`.

## Medium findings

**M1. F3 leaves the G3 caller choice off the card table.** "Which caller should use the strategy first" appears only under "Not verified" (`f3-body.md` line 81). G3 (line 25) and the allowed files ("the caller's skill file for G3 only", line 49) depend on that choice, so a pick-up agent would choose it alone. F1 makes the same kind of choice an owner card (its D1). Fix: add it to card D1 or a D2 with a pick, or say that the owner names it.

**M2. #1006 says G3 "does not depend on card D12", with no tag.** The statement is at `1006-body.md` line 25. The same body's TL;DR (line 5) says "scope follows card D12, so do not start before D12 is answered". D12-d ("do nothing") could leave RP-9 without its moved scope. Behaviour is safe, because Re-check 3 still stops on an unanswered D12, but the claim is an agent judgement about an open owner card. Fix: tag it INFERRED or drop the clause.

**M3. F2 drops the Decide spec's engine-edit guard test.** The spec (`Coordinator/.dev/brainstorms/20261127-decide-pipeline/merged-requirements.md` line 430, item 15) requires a test for any engine edit: "the default manifest output, the pinned stage tuple and the 13 recorded manifests are unchanged". F2 forbids editing the `manifest.py` stage tuple (line 51), but no Done-when item runs `tests/review/test_review_manifest.py` by name or adds the guard. The general `uv run pytest tests/review` does cover the existing pin. Fix: name the guard in Done-when, or say that the existing manifest test satisfies it.

## Notes

- **N1. Draft base is old but the facts still hold.** Every draft cites `origin/integration` at `51fc62701`; it is now `0396f87bc`. `git diff --name-only 51fc62701 origin/integration -- src/superclaude/cli/review src/superclaude/skills tests/review` lists only five `sc-closeout-protocol` files, so every code fact still holds.
- **N2. F1's F3 line range is slightly off.** The re-check range `sed -n 363,377p src/superclaude/cli/review/findings.py` begins in `_spans` and cuts off `same_defect`'s last two lines; `same_defect` is at lines 367 to 379. The fact itself, that no path is compared, is correct. The #992 comment's `findings.py:367-378` is accurate.
- **N3. F3's fact IDs are out of order** (F1 to F4, F6a, F5, F6). This is cosmetic.
- **N4. F1's allowed files may be tight.** It limits `findings.py` to "only `same_defect` and its span helper". A multi-file `review merge` may also need the resolving function above it (`findings.py` around line 345 to 361, which computes `span`, `section` and `fp` from one document's text) to carry a path. The stop rule covers this if it happens.
- **N5. Some plain-English slips:** "golden test" (F4) and "extension registry" (F4) are not explained where they first appear.

## What I checked

- **Brief and template.** I read the brief, the 921 Standard template (`task2/src/issue-921.txt` lines 389 to 463), all drafts (`titles.tsv`, `f1` to `f4`, `1001`, `1002`, `1006`, `1009`, `992-body`, `992-comment`), and `findings-v1-v2-cycles.md` sections 5 to 10. I did not read review-r1, review-r2 or record.md.
- **Child and #992 edits.** I ran `diff live/N.body.md drafts/N-body.md` for 1001, 1002, 1006, 1009 and 992:
  - every edit is additive, and every existing item is kept, including #1002's "Reflect diff is empty" check;
  - #1001 has the G6 Convergence section with all five items and the Gate P part 3 box;
  - #1002 has G4 (shared citation check) and G5 (the four rule differences, one test each);
  - #1006 has G3, telemetry fields with old records still valid;
  - #1009 has G4, both callers through the core model and grading statement;
  - #992: the S9 row has the date, the owner's exact words and links to RP-4/5/9/12 and F1 to F4. The out-of-scope line replaces both phrases and adds F3 and F4. The Check line matches the brief word for word. The counts stay "11 open, 1 answered". The body is 62,737 bytes, under 65,536.
- **Hard rules.** No en or em dash appears in any new file or in any added diff line (grep for U+2013 and U+2014). Neither literal forbidden marker appears in any draft. Forbidden issue numbers appear only in ban lists and read-only links, with no planned write. Each follow-up ends with `<!-- issue-template: standard -->`. Titles start with "[Review Engine]". Each follow-up says it is not a sub-issue of #992 and not in its close rule. The blocked-by edges are F1 and F3 by #1009, F2 and F4 by #1002, all tagged INFERRED. F2 links decision 10 (#917 comment 7224746992, which I confirmed holds decisions 8 to 10) and puts the "wait for RP-5?" question to the owner as a card instead of deciding it.
- **Code facts.** I re-ran every VERIFIED fact against `origin/integration` (`0396f87bc`) with `git show` and `git grep`:
  - `ledger.py:196-197`, `merge_cmd.py:29-35`, and `same_defect` (`findings.py:367-379`, no path compared);
  - O-5 at design lines 342 and 553, and architecture C at line 23;
  - code-review skills do not reference findings-v1, findings-v2 or `review-ledger/1` (empty grep); auggie `SKILL.md:221`/`:228`; implement `refs/qa.md:25-29`; pr-submit `SKILL.md:304`;
  - `findings_v2.py:15-22` imports; `LENSES` at line 36; no test names `LENSES`; `PRIMARY_ROLES` at `cluster.py:67` and its lookup at `:133`; `verify_cmd._check` at lines 42 to 73;
  - `cluster.py` compares path plus 3-line tolerance (lines 170 to 179); `findings_v2.py` lines 124-125, 161-162, 279-281 and 292-296 hold the four rules;
  - `self_confidence` and `channel` have no reader outside `findings_v2.py` and tests, including a grep for `"channel"`;
  - manifest has the `debated` stage; `docs/reference/review-panel-callers.md` is absent (matching F6a UNVERIFIED); the adversarial skill and its agents exist; F4's Done-when grep prints the 7 stated lines;
  - both findings modules have only their adding commits; PR #582 changed the prompts, not `findings.py`.
- **#917 and the Decide spec.** I checked decisions 8, 9 and 10, the out-of-scope line "engine edits beyond the first slice", and spec lines 385 to 396 and 517 to 528.
- **Writes.** I made no GitHub call that writes, edited no draft, and did not commit or push.
