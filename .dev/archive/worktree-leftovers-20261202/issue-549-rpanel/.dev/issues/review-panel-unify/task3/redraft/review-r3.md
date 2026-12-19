# Redraft review r3

## Verdict

FAIL. One blocking finding, in #1040: the Proposed bullet takes an open card's answer as given (it says "seven" more eval PRs, which is card D4's `D4-a` answer and the opposite of the agent's pick `D4-b`). The fix is one phrase. Everything else in #1040, #1041, #1042 and #1043 meets the brief and both addenda. The rest of this report lists only Medium findings and Notes.

## Blocking findings

**B1 (Decision; #1040, Proposed bullet, `1040-body.md` line 60).** The text reads "Part 5: the other seven eval PRs as sub-issues." Card D4 is OPEN. It asks whether the first eval PR is one of the 8 per-area PRs: `D4-a` means 7 more PRs, and `D4-b`, the agent's pick, means 8 more. "The other seven" is only true under `D4-a`, so this bullet answers an open card without saying so, which r2 addendum requirement 2 forbids. It also contradicts the rest of the same body: Step 9 (line 70) says "8 under `D4-b`, 7 under `D4-a`" and the G6 Done-when box (line 96) says "card D4 sets 7 or 8". The Tags rule ("the decision table wins about a decision") lets a careful reader settle the conflict. The owner still reads a quoted number that assumes an answer they have not given, and correcting it changes that quoted number. Fix: "Part 5: the remaining per-area eval PRs as sub-issues (7 or 8, card D4)."

## Medium findings

**M1 (#1040, G4 and Step 9: the per-area baselines cannot be run in the order the body gives).** G4's reading (line 31) says "before auggie-review is ported, today's auggie-review is run on each eval PR". Step 9 (line 70) then says "Each sub-issue runs its own baseline (G4) before its evals", and the G4 Done-when box (line 93) says "Each per-area sub-issue carries its own baseline box". The per-area sub-issues are proposed in Step 9, after the port in Step 6, and by then "today's" auggie-review no longer exists on `integration`. The body should say which version a later baseline uses, for example the auggie-review at a pinned commit from before the port. This does not block, because the whole G4 reading is already listed under "Not verified" as an inference with two alternative readings.

**M2 (#1040, card D2's dependency line, line 14, is incomplete).** It says "Blocks G6 and G7b", but Step 5 (the first eval PR and the G4 baseline) also says "store it as card D2 says". The allowed-files line also names "the eval storage location card D2 names, for Steps 5 and 7". So D2 also blocks the start of G4 and G5, and the dependency line should say so.

**M3 (#1040, G4 tag versus the "Not verified" list).** G4's reading is tagged INFERRED (line 31), but it is also listed under "Not verified" (line 121). The template says the "Not verified" list matches the UNVERIFIED tags. Either tag the reading UNVERIFIED, or keep INFERRED and add that the owner should confirm it. Either way, Steps 5, 7 and 9 and two Done-when boxes are built on it.

## Notes

- N1 (#1040, G6 Done-when box, line 96). "Because the owner wrote 'Ideally', an area the owner declines does not hold this issue open" is the agent's reading of "Ideally", but it carries no tag. It decides nothing against the owner, because each sub-issue is filed only with the owner's go. Tag it INFERRED.
- N2 (#1040, D1 status, line 13). The template's Status cell ends with a dependency part ("N/A: no dependency" or "moot unless ..."). The answered D1 row dropped the live row's "Blocks G3 ..." text and has no dependency part. Add "N/A: no dependency".
- N3 (#1042 and #1043, Decisions line). #1042 says "0 open, 2 answered" and #1043 says "N/A: no open decision", but both keep the template's fixed "Answer in chat, one per message" sentence. This is harmless. The table in #1042 is kept as r2 addendum requirement 4 asks.
- N4 (#1041, Priority High). The trigger "other work is blocked" holds by owner ordering. Decision 10 on #917 says "Two small engine pull requests go before any Decide code", which I checked in #917's comments. No GitHub dependency edge records the block (`blocking` is empty for #1041), and the draft says so (INFERRED). The draft's own aside that #917 calls the dependence "soft" weakens the reason, but it does not make High wrong. Leave it unless the owner objects.
- N5 (#1040 F3, unchanged from the live body). The re-check `sed -n 363,377p` does not cover `same_defect`, which runs from line 367 to 379 on both `51fc62701` and `f0dc30801` (`findings.py` did not change between them). This fact is outside the redraft's scope.
- N6 (#1042 Step 4). "spec-panel's review loop" is taken to mean `/sc:spec-panel --mode critique`, as `document_review_loop_prompts.md` line 3 says. The variant commands (`spec-panel-ledger`, `spec-panel-stoprule` and others) are not named. Say so in the Step if they are out of scope.
- N7 (#1040 Steps 5, 7, 9 and 10). These name components (eval storage, GitHub sub-issues) rather than files. That is acceptable for steps that change no code.

## What I checked

- Template: the copy `ISSUE-STANDARD.origin-integration.md` is byte-identical to `git show origin/integration:src/superclaude/core/ISSUE-STANDARD.md`, after `git fetch origin`, with `origin/integration` at `f0dc30801`. The last change to the template is `d5a99a088` (2026-12-01T21:19:49Z, #921), and it is an ancestor of `origin/integration`.
- Header comment in all four drafts: it uses the new wording, the markers sentence is reworded, and a grep for the strings `sc:issue:claim` and `sc:issue:accuracy-check` finds nothing in any draft. A grep for em and en dashes (U+2014, U+2013) finds nothing in any draft.
- Template parts in all four drafts: every heading is present, along with Priority (one level and a reason naming the trigger), Steps ("Step N:" lines), Effort in its "N/A: not known: <what was searched>" form, a Done-when box naming a test that fails without the change, the tests, lint and sync box, the pr-submit box, the Pick-up note, Re-check first, Forbidden, Not verified and the final marker.
- `diff N.live.md N-body.md` for all four. #1041 and #1043 changed only the header comment, Priority, Effort, Steps and the failing-test box (plus the #1043 Decisions sentence), so nothing else of substance changed. #1040 and #1042 changed only where the owner's 2026-12-02 answers and direction apply.
- Priority against the edges, using read-only `gh api repos/IronbellyOrg/IronClaude/issues/N/dependencies/{blocked_by,blocking}`: #1040 and #1042 are blocked by #1009 (open), #1041 and #1043 are blocked by #1002 (open), and none of the four blocks anything. This confirms "nothing is blocked on it" for the three Medium issues. For #1041's High, I read decision 10 and the "soft" dependence wording in #917's body and comments.
- "Fails without the change" claims, against `origin/integration`:
  - #1040: `same_defect` (`findings.py:367-379`) never compares a path, so two findings with the same line numbers in different files match today, and the planned paired test fails as claimed.
  - #1041: `LENSES` is the closed tuple at `findings_v2.py:36`, enforced at `:144`, and no `hard_fail` exists in `verify_cmd.py`, so both new tests fail today.
  - #1042: the new contract test targets a module that does not exist yet.
  - #1043: `_check_finding` (`findings.py:88-118`) has no unknown-key check and `parse_block` keeps the whole object, so a v1 block carrying a reflect-only field is accepted today. The only fixture with `deviation_class` is a reflect-card YAML file, not a findings-v1 block, so the golden test does not conflict.
- New paths and facts, against `origin/integration`:
  - `src/superclaude/cli/review/data/` holds `review-default.json` (which names `wonsol`) and nine `review-panel.*.json` files.
  - These files exist: `panel.py`, `src/superclaude/commands/spec-panel.md`, `src/superclaude/rules/prompts/document_review_loop_prompts.md`, `tests/skills/test_spec_panel_review_loop.py`, `tests/review/test_review_{findings,ledger,cluster,manifest,verify_citations}.py` and `.dev/research/spec-panel-variants-877/`.
  - `docs/reference/review-panel-callers.md` is absent, as #1042's F6a says.
  - #877 was closed on 2026-12-02T01:17Z, PR #940 merged, #915 and #916 are closed, #917 is open and assigned to clayphi, and #1001, #1002 and #1009 are open.
- Owner direction of 2026-12-02 (r2 addendum), clause by clause against #1040:
  - The "D1-A" answer, the date and the owner's words are in the D1 row, which keeps its options and pick.
  - The robust testing, evals, multi-model and review-panel evals for the best model combinations are G5.
  - "Similar to spec-panel" is G5 and F11.
  - The past large and diverse PR, with 20 to 30 reviews on Sonnet and Opus to discover every flaw, is G5 and Step 7.
  - "Debate their severity 5 times" is G5 with open card D3.
  - Planting their own issues of various severity is G5 and Step 7.
  - The 8 PRs as future sub-issues, by area, with "Ideally", are G6, Step 9 and open card D4.
  - "Before baseline as comparison" is G4, read as INFERRED, with alternative readings under "Not verified".
  - Panels by PR scope and complexity are G7a, Step 8 and a Done-when box.
  - Keeping test PRs in storage for future evals is G7b with open card D2.
  - Nothing is dropped. The agent's additions (N3, Re-check 4 on spend, the answer-key ban, "of this issue") are tagged. The exceptions are B1 and N1.
- #1042 against the r2 addendum: D1 is ANSWERED as `D1-a` and D2 as `D2-b`, each with the owner's words and the date, and both keep their options and pick. G1, G3, Proposed, the Steps, the allowed files, the Done-when boxes, the Pick-up note and "Not verified" are consistent with those answers, with no leftover "per card D1", "the caller chosen" or "open decisions" wording. The "first answer card D1" phrase is gone from the TL;DR.
- Not checked: whether RP-4's plan on #1001 already names a core format that conflicts with any Step, and the wording of #1009's and #1002's bodies. I wrote nothing to GitHub, edited no draft and made no commit.
