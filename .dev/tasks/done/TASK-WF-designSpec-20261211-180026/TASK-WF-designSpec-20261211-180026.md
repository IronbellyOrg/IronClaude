---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-180026
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Record the private-repository protection decision (issue 839)

Source: ./source.md
Goal: A developer-guide page holds draft revision 1 of the owner decision record for protecting the private IronbellyOrg repositories, with status proposed and the route to protection still open. It is linked from the multi-repository protection guide and from the documentation index, and a new test pins the rules of the record that a program can check, including the rules a later revision must keep.

## Constraints

- This repository is public. No file written by this plan may name a private repository: not the sibling decision issue's repository, not the two repositories named in that issue's quotation, and not the repository at the start of the #900 quotation. Refer to the sibling issue only as "the sibling decision issue". Write counts, never lists of repository names.
- The plan posts nothing on issue 839 or on the sibling decision issue, and changes no billing, repository, ruleset or visibility. The record stays `Status: proposed`; no `Decision:` line is written.
- The brainstorm folder under .dev/brainstorms is working notes and is not tracked by git. This plan does not stage it, does not link to it, and the new page must not contain a Markdown link whose target is inside a folder named .dev. The page may name the merged requirements file as plain text in backticks.
- Do not edit docs/developer-guide/branch-protection.md, scripts/apply_org_rulesets.py or any ruleset file under .github/rulesets.
- Existing pins stay green: tests/org_rulesets/test_page.py reads docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md, and tests/docs/test_branch_protection_rulesets.py reads the guide and the rulesets.
- Every id pattern in the new test is a whole token with a word boundary on both sides, so `Q-14` is never read out of `REQ-14`. A figure is a number followed by a counting word, or the word USD; the bare word seat is not a figure.
- The final pull request says `Refs #839`, not `Fixes #839`, because the issue closes only on a confirmed record whose route is fixed. The honest outcome of this plan is partial: a reviewed draft and its test, with the human confirmation still pending.
- Reference for the record's wording (not linked from the page): the file .dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md, with requirements REQ-1 to REQ-47, facts F1 to F11, follow-ups FU-1 to FU-9, open questions Q-1 to Q-13 and risks R-1 to R-14.

## Phase 1: Frame the record

## Task 1: Create the decision page with its intro and the bounded record header

Covers: REQ-839001

Create docs/developer-guide/private-repo-protection-decision.md (UTF-8, Markdown, one `#` title: "Private Repository Protection: Decision Record"). Write, in this order:

- An intro of one short paragraph outside the record: the page is a draft of revision 1 of the decision record for issue 839; it is not posted on the issue; the canonical copy is the latest unsuperseded revision comment on #839; it awaits the story owner's confirmation (open question Q-1); related pages are [Branch Protection](branch-protection.md) and [Branch Protection for Other Repos](branch-protection-multi-repo.md); requirement ids (REQ-n, AC-n) refer to the merged requirements of the issue, kept as working notes in `.dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md` (written as plain text, not as a link, because that folder is not tracked). Do not name any other repository.
- The bounded record. Its first line is exactly `Decision record rev 1`. Every line below is its own paragraph (a blank line between lines, so Markdown keeps each line separate), in this order:
- The not-authorized sentence, exactly once in the block and first after the header (REQ-42): "This decision record does not authorize billing changes, an upgrade click, repository transfers, visibility changes, or ruleset application. Each operational step needs separate approval. No repository may be made public for this purpose. The #900 choice to keep the approvers list in public IronClaude is not reopened."
- The staleness line (REQ-31), exactly: "A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839."
- Then these field lines, each exactly as written: `Status: proposed`; `Recommendation: A (Team upgrade for the whole organization)`; `Recommendation depends on: F1, F2, F3, F4, F5, F6, F8, F9, F11`; `Direction: A, pending (story owner: UNKNOWN, Q-1)`; `Spending: pending (Clay)`; `Execution: pending (ironbelly)`; `Route: open`; `How these repositories get protection is not decided.`; `Fallback: not chosen. If Clay declines A, the owner states the option and scope; nothing is applied automatically.`; `Conditions open: F3, F4, F5, F8, F9, F11`; `Scope: all private repositories in the organization`; `Event: confirmation not yet given. Predecessor: none.`
- Leave one line `<!-- record content continues in the next tasks -->`, then the last line of the record, exactly `End of decision record rev 1`. Later tasks insert their sections above the comment line and remove it in the last of them (Task 4).

Acceptance criteria:
- The file exists and holds exactly one line `Decision record rev 1` before exactly one line `End of decision record rev 1`.
- The first non-blank line after the header is the not-authorized sentence, byte for byte as quoted, and it occurs once in the file; the staleness line follows it.
- The file has one `Status:` line with the value `proposed` and no line that starts with `Decision:`; the line `How these repositories get protection is not decided.` is the next non-blank line after `Route: open`.
- The line `Recommendation depends on:` lists exactly F1, F2, F3, F4, F5, F6, F8, F9 and F11, and `Conditions open:` lists exactly F3, F4, F5, F8, F9 and F11.
- The page states whether the owner has decided how the private repositories get protection (upgrade IronbellyOrg to the Team plan, move chosen repositories to IronbellyGroup, or accept no protection) by saying it is not decided, and it carries the three approvals as separate lines (direction, spending, execution), none of them given.
- The page contains no Markdown link whose target is inside a folder named .dev, and no private repository name appears anywhere in the file.

## Phase 2: Fill the record

## Task 2: Add the reason and the options table to the record

Depends on: Task 1

Covers: REQ-839001

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line two sections of the record. First a `## Reason` section with at most three plain sentences, naming the root cause: GitHub Free offers no rulesets or protected branches for private repositories and IronbellyOrg is on the Free plan (facts F1 and F8), so its private repositories cannot be protected; option A is the only option that removes the limit for every private repository at once and, if F5 holds, keeps both product repositories under one review tool; it is recommended, not authorized, because Clay decides the money and the organization owner clicks the upgrade. Then a `## Options considered` section with one table, columns: Option, Evidence for, Evidence against or unresolved cost, Facts cited. Rows (source: the merged requirements, section 4, wording kept, with figures labeled):

- A, upgrade IronbellyOrg to Team. For: covers every private repository without moving any; both product repositories stay under one review tool if the one-organization claim holds; the tool scripts/apply_org_rulesets.py and the steps of #702 already exist; the story owner recommends it (a recommendation, not Clay's approval). Against: a recurring cost of about USD 52 a month for 13 seats, both unverified as of 2026-12-11; some repositories may not need rulesets (count unknown, Q-10); needs Clay's money call. Facts: F2, F3, F4, F5, F9, F11.
- B, move selected repositories to IronbellyGroup. For: IronbellyGroup is on Team (observed 2026-12-11), so it offers another place for selected repositories without a plan purchase; inference, not a verified total-cost comparison. Against: a moved repository would split from the product repository because the review tool's self-serve plans serve one GitHub organization (unverified as of 2026-12-11); each move is a separate migration; migration effort and additional charges are unknown, not zero. Facts: F5, F6.
- C, accept no protection. For: avoids buying an upgrade or moving repositories for this decision; inference, not a verified total-cost comparison. Against: under the Free-plan limit private repositories stay without enforceable rulesets (F8); public repositories already enforce review rules (F11), so private ones stay weaker; #702 left this question to this issue; #900 found that on Free a private repository cannot protect a file inside itself (paraphrase, no quotation); no quantified risk cost is supplied. Facts: F8, F11.

Acceptance criteria:
- The reason has at most three sentences and names the Free-plan limit as the root cause; it names no repository.
- The options table has three rows (A, B, C), each with evidence for, evidence against and the F-ids it cites, and states the owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen repositories to the IronbellyGroup organization, or accepting no protection as not made yet.
- The set of F-ids cited in the Reason and Options sections is exactly F1, F2, F3, F4, F5, F6, F8, F9, F11, which is the set on the line `Recommendation depends on:` (Task 1).
- Every USD figure and every number followed by a counting word (seats, repositories, in total, live, archived) in these sections sits in a line that also says `observed`, `unverified` or `historical`; the cost of option B reads "unknown, not zero".
- The #900 point is a paraphrase and contains no repository name.

## Task 3: Add the facts table and the refresh log to the record

Depends on: Task 2

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line (after the sections of Task 2) a `## Facts requiring refresh before reliance` section with one table, columns: Id, Fact, Value, Label, Verifier; then a `## Refresh log` section with one table, columns: Fact, Old value, New value, Date, Source, Verifier, Result. Facts table rows (exact values; the values F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded):

- F1, plan of IronbellyOrg; Free (the API also reports 13 filled seats and 2 plan seats); observed 2026-12-11, the November reading (Free) is historical; verifier: executor, read-only API call.
- F2, private repositories; 49 in total, of which 48 live and 1 archived; observed 2026-12-11, the November reading (46 in total, 45 live, 1 archived) is historical, so the count grew by 3; verifier: executor, read-only API call.
- F3, billable seats if on Team; 13 (equal to the filled seats the API reports); filled seats observed 2026-12-11, Team billing seat count unverified as of 2026-12-11; verifier: executor for the filled seats, organization owner for the billing count (FU-1).
- F4, price; about USD 52 a month (13 seats at the Team list price of USD 4, the figure of the sibling decision issue); unverified as of 2026-12-11 (list price not re-read); verifier: not run.
- F5, the review tool's self-serve plans serve one GitHub organization; claim of the sibling decision issue; unverified as of 2026-12-11; verifier: not run (FU-2).
- F6, plan of IronbellyGroup; Team; observed 2026-12-11; verifier: executor, read-only API call.
- F7, text and state of the sibling decision issue; not read; unverified as of 2026-12-11; verifier: not run (Q-3).
- F8, GitHub documentation says Free covers rulesets and protected branches for public repositories only; documentation read 2026-12-11, not decision evidence; verifier: executor.
- F9, Team supports rulesets for private repositories; from the sibling decision issue's text; unverified as of 2026-12-11; verifier: not run.
- F10, visibility of the sibling decision issue's repository; private; observed 2026-12-11; verifier: executor, read-only API call. It is treated as private, so the page never names that repository, its issue number or its URL.
- F11, #702 closed 2026-12-03 and left the plan question to this issue; #900 decided 2026-11-26; PR #1255 set the public-repository ruleset settings; unverified as of 2026-12-11 (stated in the brief, not re-read); verifier: not run.

Refresh log rows, one table row (one line) each, every row with the label words written out:

- F1: old value "Free (observed 2026-11-20, historical)", new value "Free (observed 2026-12-11)".
- F2: old value "46 in total, 45 live, 1 archived (historical, November)", new value "49 in total, 48 live, 1 archived (observed 2026-12-11)".
- F3: old value "13 seats (unverified)", new value "13 filled seats (observed 2026-12-11); billing count unverified as of 2026-12-11".
- F6: old value "Team (unverified)", new value "Team (observed 2026-12-11)".
- F10: old value "UNKNOWN (unverified)", new value "private (observed 2026-12-11)".

Each row has Date 2026-12-11, Source "GitHub API, read-only, aggregate", Verifier "executor", Result "read".

Acceptance criteria:
- The facts table has eleven rows F1 to F11, each with a value and a label of one of the forms `observed <date>`, `unverified as of <date>`, `unverified, date unknown` or `documentation read <date>`; the November values carry the word `historical`.
- The refresh log has five rows (F1, F2, F3, F6, F10) and every row has all seven fields and a label word on every line that holds a count.
- F10 reads `private` and no file written by this task contains a repository name other than IronClaude, IronbellyOrg or IronbellyGroup.
- Every line of the record that holds a USD figure or a number followed by a counting word (seats, repositories, in total, live, archived) also holds `observed`, `unverified` or `historical`.
- In the page the sections appear in this order: Reason, Options considered, Facts requiring refresh before reliance, Refresh log.

## Task 4: Add the follow-ups, open questions and risks, and finish the record

Depends on: Task 2, Task 3

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line three sections, then delete the comment line `<!-- record content continues in the next tasks -->`. Source for the rows: the merged requirements, section 10 (follow-ups), section 11 (open questions) and section 9 (risks); keep ids, owner wording and gate wording, and keep the REQ-n references.

- `## Follow-ups`: a table with columns Id, Step, Owner, Gate, State and nine rows FU-1 to FU-9 as in section 10. Owners are a named person, "unassigned (Q-id)" or "proposed, pending confirmation", never an agent. Updates for this refresh: FU-1 State "partly done 2026-12-11: F1 and F6 observed; F3 billing count and F4 price still unverified"; FU-9 State "done 2026-12-11: F10 recorded as private". Under the table add the line "None of FU-5 to FU-8 is authorized by this record."
- `## Open questions`: a table with columns Id, Question, Blocks, Who can answer and thirteen rows Q-1 to Q-13 as in section 11. Updates: Q-2 reads "answered: private (observed 2026-12-11), see F10"; Q-8 stays open and says only the filled seats were observed (unverified as of 2026-12-11 for the rest); Q-12 reads "proposed: yes, as this page, pending the story owner".
- `## Risks`: a table with columns Id, Risk, Impact, Mitigation, FU, Q built from the fourteen rows R-1 to R-14 of section 9 without the REQ column. The R-2 row keeps its words about a stale price or seat count and needs no label word, because it holds no figure.

Acceptance criteria:
- The comment line is gone and the last line of the record is still `End of decision record rev 1`.
- The follow-ups table has nine rows with four named columns filled, no owner cell reads "scribe" or "#839 worker", and the page says none of the rollout steps is authorized.
- The open-questions table has thirteen rows and Q-2 shows the private answer; the risks table has fourteen rows.
- Every token written as F followed by digits, as FU-n, Q-n or R-n (each matched as a whole token with word boundaries, so no token is read out of a REQ-n reference) anywhere in the record is the first cell of a table row of the record.
- In the page the sections appear in this order: Reason, Options considered, Facts requiring refresh before reliance, Refresh log, Follow-ups, Open questions, Risks.

## Phase 3: Make the page findable

## Task 5: Add the "Private repositories" pointer to the multi-repository guide

Depends on: Task 1

In docs/developer-guide/branch-protection-multi-repo.md, add a section `## Private repositories` between the section "What the script does, and what you do" and the section "Variables" (the line `## Variables`). Two to three sentences: on the Free plan GitHub offers no rulesets or protected branches for private repositories, so the script cannot protect them until the plan decision of issue 839 is made; the open record is [Private Repository Protection: Decision Record](private-repo-protection-decision.md). Change nothing else on the page. The section must not contain the text `gh api`, a line that starts with `uv run python scripts/`, or a backtick span; tests/org_rulesets/test_page.py pins those patterns.

Acceptance criteria:
- docs/developer-guide/branch-protection-multi-repo.md contains one new heading `## Private repositories` placed before `## Variables`, with a working relative link to private-repo-protection-decision.md; its other lines are unchanged.
- `uv run pytest tests/org_rulesets/test_page.py -q` passes, including the tests that read this page.

## Task 6: Add the new page to the documentation index

Depends on: Task 1

In docs/developer-guide/documentation-index.md make two additions, both naming only the new page. First, in the section "### 🔒 [Branch Protection](branch-protection.md)", add a line after the existing "**See also**" line: `**Decision record**: [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - the open decision on protecting the private repositories of the organization (issue 839)`. Second, in the flat list under "**Release**:", add after the line for "Branch Protection for Other Repos" the line `- [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - Draft decision record for protecting private repositories (issue 839)`. Do not touch any existing line: the file name branch-protection-multi-repo.md must still occur exactly twice and the link text "[Branch Protection for Other Repos](branch-protection-multi-repo.md)" exactly twice, as tests/org_rulesets/test_page.py pins.

Acceptance criteria:
- The index holds exactly two new links to private-repo-protection-decision.md and every existing line is byte for byte unchanged.
- `uv run pytest tests/org_rulesets/test_page.py -q` passes, including the two tests that count the index links.

## Phase 4: Pin the rules of the record

## Task 7: Create the test file with the structure and status tests

Depends on: Task 4

Create tests/docs/test_private_repo_protection_decision.py in the style of tests/docs/test_branch_protection_rulesets.py (module docstring, `from pathlib import Path`, `import re`, `import pytest`, `_REPO = Path(__file__).resolve().parents[2]`). The module docstring says the tests read the latest bounded block of the page, so a later revision added as a new block is pinned in the same way. Add a module-level helper that returns the page text and a helper that returns the latest bounded block as a list of lines: the latest header is the last line that matches `^Decision record rev (\d+)$`, and its block ends at the first following line `^End of decision record rev <same number>$`; a latest header with no such end marker makes the helper raise an assertion error that says the block is unterminated. Add these tests, one rule each, all on the latest block unless said otherwise:

- paired blocks (whole page): every header line has an end marker line with the same number after it and before the next header line, and the first header comes before its end marker.
- not-authorized sentence: the first non-blank line after the header equals the sentence of Task 1 byte for byte, and the sentence occurs once in the latest block.
- staleness line: the line "A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839." is the next non-blank line after the sentence.
- one status: exactly one line starting `Status:` with a value from proposed, confirmed, superseded.
- decision only when confirmed: a line starting `Decision:` exists if and only if the status is confirmed.
- confirmed needs its lines: when the status is confirmed, lines starting `Direction:`, `Spending:`, `Route:`, `Execution:` and `Evidence:` exist.
- open route sentence: when a line `Route: open` exists, the next non-blank line after it equals `How these repositories get protection is not decided.`
- recommendation dependencies: every token `F\d+` (whole token) in the `## Reason` and `## Options considered` sections of the latest block is also on the line starting `Recommendation depends on:`.
- section order: the headings Reason, Options considered, Facts requiring refresh before reliance, Refresh log, Follow-ups, Open questions and Risks appear in this order in the latest block.

Also add one small parametrized test in the same file that runs the helpers on strings, not on the real page: a string with a `Decision:` line while the status is proposed fails the decision rule; a string with two compliant bounded blocks (each repeating the not-authorized sentence once, the second with the status confirmed and the lines it needs) passes the sentence, header and end-marker rules; a string whose second header has no end marker raises the unterminated-block assertion.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes against the page of Tasks 1 to 4.
- Each rule fails when the page text is changed to break it: the string-based test shows the decision rule failing, the two-block string passing the sentence, header and end-marker rules, and the unterminated block raising.
- The file holds no list of private repository names.

## Task 8: Add the label, id, owner and link tests

Depends on: Task 7, Task 5, Task 6

In tests/docs/test_private_repo_protection_decision.py add these tests, reusing the helpers of Task 7:

- labeled figures: every line of the latest block that matches the case-sensitive word `USD`, or a number followed by up to two words and then one of the counting words seat, seats, repositories, repository, in total, live, archived (the pattern is `\d+\s+(?:\w+\s+){0,2}(?:seats?|repositor(?:y|ies)|in total|live|archived)`), also contains `observed`, `unverified` or `historical`. The bare word seat with no number before it is not a figure.
- ids resolve: every whole token (the pattern is `\b(?:F\d+|FU-\d+|Q-\d+|R-\d+)\b`) in the latest block is the first cell of a table row of the block (a row that starts with `| <id> |`). No token is read out of a REQ-n or AC-n reference.
- owners: the latest block contains neither the whole word `scribe` (case-insensitive, `\bscribe\b`) nor the text `#839 worker`.
- page links: every relative Markdown link target of the page (a target that is not http and not an anchor) resolves to an existing file relative to the page, and no target contains `.dev/` or starts with a path into a folder named .dev.
- pointer links: docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md each contain a link to private-repo-protection-decision.md, and the index contains it exactly twice.

Also add a small parametrized test on strings, not on the real page: the risk row text "A stale price or seat count drives the money call" does not match the labeled-figures pattern, and "13 seats, unverified as of 2026-12-11" and "46 in total, 45 live, 1 archived" match it; the text "REQ-14" and "REQ-34" contain no token of the ids pattern while "Q-14" alone does; the word "described" does not match the owners rule.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py tests/org_rulesets/test_page.py tests/docs/test_branch_protection_rulesets.py -q` passes.
- `uv run ruff check tests/docs/test_private_repo_protection_decision.py` reports no errors.
- A grep of the new or edited documentation files and the test file for the names of the private repositories finds nothing (the check is done by the executor with the names known to it and is not recorded in any file; when the executor knows no names it says so in its summary).
