# Review r4

## Verdict

PASS

No blocking finding. Every item the brief requires is present in substance, every fact tagged VERIFIED that I re-ran on `origin/integration` (`2ebda77ef`, fetched 2026-12-01) still holds, and no draft plans a write on a forbidden issue or decides an owner-only choice. Five Medium findings and six Notes follow; none fails the review, but M1 should be settled before the four follow-ups are filed.

## Blocking findings

None.

## Medium findings

**M1. The Standard template the drafts copy was replaced on `origin/integration` after `51fc62701`.** Affects F1 to F4 (`drafts/f1-body.md` to `drafts/f4-body.md`).
- Evidence: `git diff --name-only 51fc62701 origin/integration` lists `src/superclaude/core/ISSUE-STANDARD.md` (commit `d5a99a088`, "feat(issue-templates): three issue template tiers, rule 10 by tier, and rewritten /sc:issue templates (#921)", 2026-12-01 21:19 UTC, merged through PR #1032).
- Diffing that file against `task2/src/issue-921.txt` lines 394-462 shows the shipped template adds three REQUIRED parts the drafts do not have:
  - a **Priority.** line (Urgent, High, Medium or Low plus a reason);
  - a **Steps (a proposal until the owner answers).** bullet under "What was tried";
  - a Done-when box naming a test that fails without the change and passes with it.
- It also changes the header comment's "N/A" sentence and adds an optional "Effort:".
- Why not blocking: the brief pins the template to `issue-921.txt` lines 389-463, and the drafts match that text. But filed today, the four issues would follow a template that the repo's rule 10 already replaced.
- Fix: the coordinator decides whether to add Priority, Steps and the failing-test box to F1 to F4 before filing. The live children #1001, #1002, #1006 and #1009 use the older text too, so leaving them alone keeps them consistent with their siblings.

**M2. F2's check for an existing shared citation check looks for a name RP-5 is not required to use.** Affects F2, Re-check 1 (`drafts/f2-body.md:72`), and #1002 G4 (`drafts/1002-body.md`, G4).
- F2 checks whether RP-5 already merged the shared check with `git grep -n "hard_fail" origin/integration -- src/superclaude/cli/review`.
- #1002 G4 requires "one shared function, the check now in `verify_cmd._check`" and "never a second copy". It does not require a `hard_fail` parameter or that name.
- If RP-5 lands first without that string, the grep prints nothing and the F2 worker builds a second check, which is exactly what both bodies forbid.
- Fix: make F2 search for the lifted function itself (for example, whether `verify_cmd.py` still defines `_check`, or the shared module's name), or make #1002 G4 require the `hard_fail` parameter.

**M3. F2's manifest guard box may need a file outside F2's allowed files.** Affects F2, Done when box 3 and "Allowed files" (`drafts/f2-body.md:50`, `:62`).
- Box 3 says: "if that test does not cover the recorded manifests, the pull request adds a check that does".
- The allowed files list neither `tests/review/test_review_manifest.py` nor any new test file for the manifests. Under "Forbidden", a diff outside the allowed files makes the worker stop and ask.
- The worker stops safely, so this is not a safety issue, but the box and the list disagree.
- Fix: add `tests/review/test_review_manifest.py` (only the guard check) to the allowed files.

**M4. F2 does not mention that #917 was claimed on 2026-12-01, so the same two edits could be built twice.** Affects F2, "Related issues" (`drafts/f2-body.md:53`).
- `live/917.json` holds two comments by clayphi dated 2026-12-01T20:04Z: an accuracy check and a claim.
- The accuracy check's row 9 says the two small engine edits "go first" and are "still true". The claim's next step is `/sc:workflow "Plan the Decide first slice ..."`.
- A plan made under that claim may schedule the same `decide` lens and the shared `_check` lift that F2 holds.
- Fix: add one line saying #917 is claimed by clayphi (2026-12-01), and tell the F2 worker to check the #917 plan before starting. That is a read, not a write on #917.

**M5. Row S9 still says the citations suggestion is "not part of this answer", while #1001 G6 now puts optional validated `citations` and `lens` into the end-state format.** Affects the #992 S9 row (`drafts/992-body.md:79`) and #1001 G6 (`drafts/1001-body.md:31-36`).
- The row keeps "Not part of this answer: the agents' suggestion that spec-panel may also carry findings-v2's `citations` and coverage fields as optional keys ... (an input for RP-4, Agent triage)".
- It then adds the owner's condition, which the brief reads as one end-state format that includes optional validated citations and lens.
- The two statements can be reconciled: the D1-a answer did not include the suggestion, and the later condition pursues it through RP-4. But a reader of S9 alone may think RP-4 is deciding something nobody answered.
- Fix: a few words in S9, for example "the condition pursues it through RP-4's Convergence section".

## Notes

- N1. F1 fact F9 (`drafts/f1-body.md:41`) writes `grep -n "_check_citation\|SPAN_TOLERANCE"` inside a table cell. GitHub's table parsing turns `\|` into `|`, so the rendered command is basic `grep` with a literal pipe, and it prints nothing. The raw body that `gh issue view` prints still works. Using `grep -n -e _check_citation -e SPAN_TOLERANCE` avoids the problem. The other table commands that use `\|` pass `-E` or pipe into `head`, so they still work when rendered.
- N2. F3's fact IDs are out of order: F6a sits between F4 and F5 (`drafts/f3-body.md:38`).
- N3. F1 fact F3 cites `findings.py` lines 363-377, which stops one line before `same_defect`'s `return True` (line 378). The #992 comment cites 367-378. Both support the claim.
- N4. F1, #1001 F7 and F4 F5 say `self_confidence` and `channel` are read only by `findings_v2.py` and its tests. `git grep` also hits two fixture cards (`tests/review/fixtures/reflect_cards/yaml-blocking-minor.yaml:4`, `yaml-priority.yaml:5`). F4 says "tests and fixtures"; #1001 and the comment say only "tests". This is harmless, because fixtures are test data and nothing reads the field.
- N5. Two older sentences in the #992 body, outside this round's edits, now read oddly next to D1's answer:
  - line 457 says "no card is answered" and then "D1 is answered" in the same paragraph;
  - line 152 says "you need any of D1 to D12".
  These are cheap to fix while editing the body.
- N6. The fact tables of #1001, #1006 and #1009 mix two base commits (`a84c7af6f` from Task 2 and `51fc62701` for the new rows). Each new row names its commit, so this is clear enough.

## What I checked

- **Drift since the drafts' commit.** I ran `git fetch origin`; `origin/integration` is now `2ebda77ef`. `git diff --name-only 51fc62701 origin/integration -- src/superclaude/cli/review src/superclaude/skills tests/review` lists only `sc-closeout-protocol` and `sc-issue-protocol` files. None of them is cited by a draft, and no `cli/review` or `tests/review` file changed. A wider diff found the template change in M1.
- **Hard rules on all ten drafts plus `titles.tsv`.**
  - No em or en dash (`grep -P '[\x{2013}\x{2014}]'`: no match).
  - Neither literal marker string appears.
  - No `<REQUIRED`, `<OPTIONAL` or non-`{{F`n`}}` placeholder.
  - Each Standard body ends with `<!-- issue-template: standard -->`; the #992 body keeps `<!-- issue-template: full -->`.
  - All four titles start with "[Review Engine]".
  - No draft plans a write or edge on #550, #549, #520, #487, #877, #733, #734 or #890. F2 says nothing is written on #549 or #917.
- **Template structure of F1 to F4**, compared heading by heading with `issue-921.txt` T1: every heading, tag, table and box is present. F4's "N/A: no open decision" replaces its table, which the template allows.
- **The brief's requirements.**
  - F1 covers `ledger/2` (path-aware spans, multi-file merge, path-aware `same_defect`) and the three callers.
  - F2 holds the two edits and links decision 10, quoting it as answered rather than deciding it. I read the spec's lines 385-396 and 517-528 and #917 comment part 2.
  - F3 treats reflect's debate and `sc-adversarial-protocol` as inputs.
  - F4 covers one parser, no private imports and the reflect extension.
  - All four proposed edges appear, marked INFERRED, and agree with the #1002 and #1009 drafts and the #992 comment.
  - No follow-up is a sub-issue of #992 or part of its close rule.
  - #1001 G6 has all five Convergence items, plus Gate P part 3.
  - #1002 has G4 and G5 with the four named tests, and keeps "Reflect diff is empty".
  - #1006 has G3 and #1009 has G4.
  - In #992: the S9 row has the date, the words and the RP-4/5/9/12 and F1 to F4 pointers; the out-of-scope line has both replacements plus F3 and F4; the check line matches the brief word for word; the counts are still "11 open, 1 answered"; the body has 62,552 characters, under 65,536; the comment exists.
  - I compared `diff live/N.body.md drafts/N-body.md` for 992, 1001, 1002, 1006 and 1009: all edits are additive, and no existing item was removed.
- **Every VERIFIED code fact, re-run with `git show origin/integration:<path>`.** All hold:
  - `ledger.py` lines 196-197 and `merge_cmd.py` lines 29-35;
  - `findings.py` lines 90-123, 124, 194-195 and 363-379;
  - `findings_v2.py` lines 15-22, 36, 124-125, 161-162, 215, 279-281 and 292-296. The empty block with no assigned rows is refused, as #1002 G5 (3) says;
  - `cluster.py` lines 48, 64-72 and 133, including `SPAN_TOLERANCE` and the empty-tuple fallback;
  - `verify_cmd.py` lines 42-73 and 141;
  - `card_convert.py` lines 57-62;
  - `manifest.py` lines 40-53, with the `debated` stage;
  - the F4 Done-when grep counts: 7 lines, plus `verify_cmd.py:141`, and the `fv2` alias in `verify_cmd.py` and `cluster_cmd.py`;
  - `LENSES` absent from `tests/review/`;
  - `self_confidence` and `channel` readers;
  - the three code-review skills not naming findings-v1, findings-v2 or `review-ledger/1`;
  - `sc-auggie-review-protocol/SKILL.md` lines 221 and 228, `sc-implement-protocol/refs/qa.md` lines 25-29, `sc-pr-submit-protocol/SKILL.md` line 304, and `sc-reflect-protocol/SKILL.md` lines 161-163, 311 and 338;
  - the adversarial skill and its two agents exist, and `docs/reference/review-panel-callers.md` is absent (tagged UNVERIFIED in the drafts, which is correct);
  - the test files and `tests/review/fixtures/` exist;
  - `git log` shows each findings file has only its adding commit (`9163bd1c7`, `d2d8a2d16`);
  - the design file's lines 23, 342 and 553 hold the quoted text.
- **Not checked.** I did not run the drafts' `gh` re-check commands against live GitHub state; I used the `live/` snapshots instead. I ran no tests.
