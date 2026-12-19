# Redraft review r2

## Verdict

FAIL. One blocking finding on #1040 (B1). #1041, #1042 and #1043 have no blocking findings, but #1042 still has leftover wording from before its cards were answered (M1), which addendum requirement 3 forbids, and it should be fixed in the same pass.

## Blocking findings

**B1 (Decision, #1040, goal G6, Step 9 and the Done-when box G6). The owner's eight-PR clause loses its "Ideally", and an unclear point is decided without asking.**

The owner wrote: "Ideally we can select or create 8 PRs, as future sub-issues, for different programming languages or specialties (backend, DB, Frontend, python, node, go, c++, c#)".

- "Ideally" is dropped. G6 says "select or create 8 eval PRs", and the Done-when box "G6: the eight areas each have an eval PR, either done here (the first) or as a sub-issue of this issue" makes all eight a condition for closing the issue. The owner stated it as a goal to aim for. Turning it into a closing condition changes a check that decides when the issue is done.
- The draft quietly decides that the owner's "past large and diverse PR" is also one of the eight area PRs. Step 9 says "File the other seven eval PRs (... minus the first one's area)", and the Done-when box says the first is "done here". The owner's text can also mean nine PRs in total: one past large and diverse PR for the first eval, then eight per-area PRs as future sub-issues. A "diverse" PR also need not belong to a single area.
- The draft disagrees with itself. G6 says "Each becomes a future sub-issue of this issue", but Step 9 and the Done-when box say only seven become sub-issues.

Addendum requirements 1 and 2 forbid dropping words and forbid deciding an unclear point without asking. Fixing this changes an acceptance check: the G6 Done-when box, and how many sub-issues Step 9 files (seven or eight). Fix: keep "ideally" in G6 and make the G6 Done-when box match it (for example, the eight sub-issues are filed or proposed to the owner, without each being required to close this issue). Then either open a card asking whether the first PR is one of the eight (with a recommendation), or list the question under "Not verified" and make G6, Step 9 and the Done-when box agree.

## Medium findings

**M1 (#1042, "Not verified", line 90). A line left over from before D2 was answered.** The "Not verified" list still says "Which caller should use the strategy first." D2 is now answered `D2-b` (spec-panel's review loop). This line tells the pick-up agent not to treat the owner's answer as a fact, which breaks addendum requirement 3 ("no leftover ... wording that now misleads"). It is not blocking: the decision table wins on a conflict (Tags line), and removing the line changes no decision. Delete it.

**M2 (#1042, Done-when box 3 against Allowed files).** The new example test path `tests/skills/test_spec_panel_review_loop.py` (it exists on `origin/integration`) is not in Allowed files, which name only `tests/review/` (new test file), `spec-panel.md` and `document_review_loop_prompts.md` for G3. A pick-up agent who follows the example would leave the allowed files, which triggers the "stop and ask" rule. Either add that test file to Allowed files or drop the example.

**M3 (#1040, "Related issues", #877 state).** The draft says "#877 (open)". #877 was closed at 2026-12-02 01:17:03 UTC (`gh issue view 877 --repo IronbellyOrg/IronClaude --json closedAt`), two minutes after the 01:15 check the draft cites. Update it to closed before posting.

**M4 (#1040, G4). The reading of "Before baseline as comparison" is stated as the owner's words.** G4 reads the owner's third-level line as "before auggie-review is ported, today's auggie-review is run ... as the baseline". That is the most likely reading, but it is a reading. Other readings are a baseline taken before the eval-driven panel changes (G7a), or a single-review baseline taken before the 20 to 30 runs. Addendum requirement 2 asks for an unclear phrase to be an open card or listed under "Not verified". Tag the reading INFERRED and add it to "Not verified", or open a card.

**M5 (#1040, G4 against Step 5 and the Done-when box G4).** G4 says the baseline is run "on the eval PRs" (plural). Step 5 and the Done-when box run and post it for the first eval PR only. The draft does not say whether each later sub-issue PR needs its own baseline. Make them agree.

**M6 (#1040, constraints the owner did not ask for, not tagged).** N3 ("Do not change auggie-review's default panel before the G5 evals have compared it with the G4 baseline"), Re-check 4 (confirm the model spend before any eval run) and the answer-key ban are the agent's additions. They are sensible and safe, but addendum requirement 1 asks for anything the owner did not say to be tagged as an agent inference. Add "(agent addition)" or INFERRED to each.

## Notes

- N-a (#1040, G5): "and measure which model combinations find them" and the TL;DR's "pick its review panels by eval results" (also in Step 8, "From the eval results") join two owner clauses with the agent's own logic. They are a fair reading of "to ensure the best model combinations are picked", but they are not tagged. "Robust testing protocols" became "robust testing", which is a harmless shortening.
- N-b (#1040, G6 and Step 9): "sub-issue of this issue" is an inference. The owner wrote "as future sub-issues" without saying of which issue. It is a likely reading.
- N-c (#1040, Step 5 and the Done-when boxes G4 and G5): "post ... here" is a GitHub write. The Forbidden section already requires the owner's go for each GitHub write, so it is covered, but the steps do not repeat that.
- N-d (#1042, G3 and Drawback): "With the flag on, the debate can change a real review verdict" is the agent's reasoning from D2-b, not tagged. It is correct in substance, since spec-panel has a review-loop verdict (`spec-panel.md` "## Review Loop", line 256).
- N-e (#1041, Priority High): the reason discloses its own weakness (INFERRED; #917's body calls the dependence "soft", with a copy Decide owns as a fallback, which `gh issue view 917` confirms). High is defensible under "other work is blocked" because of the owner's decision 10, but the owner should see that caveat when asked for the go.
- N-f (#1043, Decisions): it keeps the template's "Answer in chat ..." sentence after "N/A: no open decision". That is harmless, but the template says to write the N/A in place of the table, and the sentence reads oddly when there are no cards.

## What I checked

- The template copy `ISSUE-STANDARD.origin-integration.md` is byte-identical to `git show origin/integration:src/superclaude/core/ISSUE-STANDARD.md` (`origin/integration` = `0682b8cbe`).
- I diffed each `N.live.md` against `N-body.md` for all four issues and read the full #1040 and #1042 redrafts.
- In all four, the header comment matches the new template, apart from the intended rewording; `grep` finds no `sc:issue:claim` or `sc:issue:accuracy-check` and no em or en dash. Each has exactly one Priority line (Urgent, High, Medium or Low) with a trigger. Each has a Steps bullet with "Step N:" lines naming files, an Effort entry (N/A: not known), and a Done-when box naming a test that fails without the change and passes with it.
- Each "fails without the change" claim checked against `origin/integration`:
  - #1040: `same_defect` (`findings.py`) never reads a path. Two dict findings with the same span and no refs return True, so a test that expects two defects fails today. TRUE.
  - #1041: `LENSES = ("spec", "reflect-pre", "reflect-post")` (`findings_v2.py:36`) refuses `decide`. `verify_cmd._check` has no hard-fail switch. TRUE.
  - #1042: the engine step does not exist yet, so its test fails. TRUE.
  - #1043: `_check_finding` in `findings.py` has no check for unknown keys, so a v1 line carrying a reflect-only field is accepted today. TRUE.
- #1040 owner direction, clause by clause:
  - D1-A is recorded ANSWERED 2026-12-02 with "D1-A", and the original options and pick are kept.
  - "robust testing protocols, evals, multi-model, review panel evals ... best model combinations": G5.
  - "Similar to spec-panel": G5, and F11 (INFERRED).
  - "a past large and diverse PR": G5 and Step 5.
  - "20-30 reviews using sonnet and opus ... discover every flaw": G5 and Step 7.
  - "debate their severity 5 times": open card D3 with a recommendation. Correct handling.
  - "plant our own issues of various severity": G5.
  - "Ideally ... 8 PRs, as future sub-issues ...": G6, see B1.
  - "Before baseline as comparison": G4, see M4 and M5.
  - "different review panels depending on scope and complexity": G7a, with how to measure it listed under "Not verified".
  - "keep test PRs in storage": G7b and open card D2.
- New #1040 facts:
  - F10: nine `review-panel.*.json` files plus `review-default.json` under `src/superclaude/cli/review/data/`. TRUE.
  - F11: the folder `.dev/research/spec-panel-variants-877/` exists.
  - PR #940 is MERGED, #915 and #916 are CLOSED, #1009 and #1001 are OPEN. #877 is CLOSED (M3).
  - The Priority of Medium fits a planned feature that nothing waits on.
- #1042:
  - D1 is recorded `D1-a` and D2 `D2-b` with the owner's words and the date, and the original options and picks are kept.
  - TL;DR, G1, G3, the Drawback, Steps 2 and 4, Allowed files, Done-when and the Pick-up note are updated for the answers.
  - A `grep` for "per D", "which caller", "the caller" and "open decision" found the one leftover in M1.
  - `spec-panel.md`, `document_review_loop_prompts.md` and `tests/skills/test_spec_panel_review_loop.py` exist on `origin/integration`.
- #1041 and #1043: changes from the live body are limited to the template parts (header, Priority, Effort, Steps, the failing-test box). I did not read round 1's report, as instructed.
- Read-only `gh` calls only, each with `--repo IronbellyOrg/IronClaude`. I edited no draft, wrote nothing to GitHub and committed nothing.
