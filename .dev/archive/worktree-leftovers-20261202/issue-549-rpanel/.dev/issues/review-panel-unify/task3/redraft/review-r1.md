# Redraft review r1

## Verdict

PASS. No blocking finding. All four redrafts have every required part of the new Standard template. Each "fails without the change" claim is true against `origin/integration` (`2ebda77ef`). Nothing outside the template changes was altered. Three Medium findings and four Notes follow. None of them changes a decision, an acceptance check, a priority or a quoted number.

## Blocking findings

None.

## Medium findings

- **M1 (1041, Priority: the evidence for High is weaker than the line says).** The line says "High: other work is blocked". The support is decision 10 (the two edits go before any Decide code) and #917 having been claimed. This reading is defensible, so the level is not proven wrong. But no GitHub edge says #1041 blocks anything: `gh api repos/IronbellyOrg/IronClaude/issues/1041/dependencies/blocking` returns an empty list. Also, #917's own body (line 45) says "Decide's dependence is soft" and offers "a Decide-owned copy with a recorded deletion trigger" as an alternative to each engine edit. The reason is stated as fact with no tag. Suggested fix: tag the reason INFERRED, and in the go request tell the owner that #917 calls the dependence soft, so the owner can choose between High and Medium.
- **M2 (1041, Done when, failing-test box, second half).** "the new hard-fail test of the shared check fails before Step 3 and passes after it." This is true against today's `origin/integration`, which has no shared check and only `verify_cmd._check` at line 42. It cannot hold in the branch that Step 3 and Re-check 1 allow ("or reuse RP-5's if it landed first"). It may also fail to hold under card answer `D1-a`, where RP-5 lands first. In that branch the hard-fail test already passes before Step 3. The box is still met through the first half (the `decide` lens test). Suggested fix: add "(unless the shared check is reused from RP-5, where the lens test alone meets this box)".
- **M3 (1040, Step 1: new claim stated as fact).** Step 1 says to read RP-4's plan "for the end-state core format and the `ledger/2` shape it names". #1001's G6 names only "the file-aware ledger `ledger/2` and its owner, #1040" (body, G6 fourth sub-bullet). It names no shape. The live body itself only says the plan "names this issue as the owner of `ledger/2`". Suggested fix: "... the end-state core format, and confirm it names this issue as the owner of `ledger/2`."

## Notes

- **N1 (1043, Decisions line).** The redraft adds the template's boilerplate ("Answer in chat, one per message, by its reply code ...") in front of "N/A: no open decision". This follows the template's line, which contains that text, but it reads oddly when there is nothing to answer. It is not a change of substance.
- **N2 (1043, Steps against Done when).** The failing-test box says the test "passes after Step 3". The paired extension tests are added in Step 5. The claim itself is true: today `_check_finding` in `findings.py` (lines 90 to 123) has no unknown-key check, and `parse_block` keeps the whole object, so a v1 block that carries `deviation_class` is accepted. Consider "after Steps 3 and 5", or move the paired tests into Step 3.
- **N3 (1042, failing-test box).** The test "fails before Step 3, because no such step exists". That is true but trivial: it fails because the module does not import. It meets the template's wording. A behavioural failure would be a stronger check, but none is possible before a new module exists.
- **N4 (all four, Priority tags).** The "blocked by" parts of the Priority lines carry no tag. They are true: the GitHub edges exist (1040 and 1042 are blocked by 1009, and 1041 and 1043 by 1002, from `gh api .../dependencies/blocked_by`). "Nothing is blocked on it" is also true for 1040, 1042 and 1043, whose blocking lists are empty. Elsewhere the bodies tag these edges "proposed edge, INFERRED". They are now verifiable, and a later pass could tag them VERIFIED.

## What I checked

- **Template.** `git show origin/integration:src/superclaude/core/ISSUE-STANDARD.md` is byte-identical to `redraft/ISSUE-STANDARD.origin-integration.md`. Commit `d5a99a088` is the #921 template commit.
- **Header comment.** In all four drafts, line 1 matches the template's line 1 exactly, except that the marker sentence is replaced by "Never write the literal claim or accuracy-check markers of the issue command in a comment.". Neither `sc:issue:claim` nor `sc:issue:accuracy-check` appears in any draft (grep finds none).
- **Required parts.** Each draft has TL;DR, Priority (exactly one level, with a reason), the Decisions table or its N/A form, the Written line, Tags, Goals and non-goals, Facts, Tried and wrong, Rejected, Proposed with an Effort entry in the "N/A: not known: <searched>" form, Steps with ordered "Step N:" lines naming files or components, Relevant files and links, all four Done-when boxes (including the failing-test box and the tests/lint/sync box), Pick-up note, Re-check, Forbidden, Not verified, and the final marker. No draft marks Priority, the plan or Done when as N/A.
- **Scope of the changes.** For each issue, `diff N.live.md N-body.md` shows only these changes: header line 1, the new Priority line, Effort added to Proposed, the new Steps bullet, and the new failing-test box. 1043 also gains the Decisions boilerplate (N1). No decision card, fact, goal, allowed-file list or ban changed.
- **Style.** No em or en dashes in any draft (grep for both characters finds none).
- **Priority against the triggers.** 1040 Medium (planned feature, blocked by #1009, blocks nothing). 1042 Medium (same). 1043 Medium (planned clean-up; it is not cosmetic or docs only, so Low does not fit; blocks nothing). 1041 High (see M1). I checked the dependency edges with `gh api repos/IronbellyOrg/IronClaude/issues/<N>/dependencies/{blocked_by,blocking}`. I checked #917's state and assignee (OPEN, clayphi) and its body lines 45 and 47.
- **"Fails without the change" claims, on `origin/integration` `2ebda77ef`:**
  - 1040: `same_defect` in `findings.py` compares fingerprint, refs and spans and never a path, so a pair with the same spans in two different files counts as the same defect today. The new test fails. True.
  - 1041: `LENSES = ("spec", "reflect-pre", "reflect-post")` (`findings_v2.py:36`), and `check_finding` refuses any other lens (lines 144 and 145). The `decide` test fails. True. The hard-fail half is true today; see M2.
  - 1042: no debate step module exists. True (trivial; see N3).
  - 1043: v1 does not check unknown keys. True (see N2).
- **New file references in Steps.** These exist on `origin/integration`: `ledger_cmd.py`, `test_review_ledger.py`, `test_review_findings.py`, `test_review_findings_v2.py`, `test_review_cluster.py`, `test_review_verify_citations.py`, `test_review_manifest.py` and `review/__init__.py`. Commands are registered through the `_name` tuple in that file, so "its registration in `__init__.py`" holds. `docs/reference/review-panel-callers.md` is missing, which matches 1042's F6a and its "once RP-2 has created it". `verify_cmd.py:141` calls `fv2._check_citation`, which matches 1043's Step 4.
- **#1001.** Read the body (G6) for what the Convergence section names (M3).
- **No writes.** No GitHub writes, commits or draft edits. Every `gh` call was read-only and named `IronbellyOrg/IronClaude`.
