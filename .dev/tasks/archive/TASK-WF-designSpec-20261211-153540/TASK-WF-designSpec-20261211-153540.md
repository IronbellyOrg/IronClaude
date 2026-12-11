---
schema: workflow-plan/1.2
source: ./source.md
strategy: systematic
depth: standard
slug: TASK-WF-designSpec-20261211-153540
version: "1"
priority: Medium
created_date: "2026-12-11"
---

# Record the private-repository protection decision (issue 839)

Source: ./source.md
Goal: A developer-guide page holds draft revision 1 of the owner decision record for protecting the private IronbellyOrg repositories, with status proposed and the route to protection still open. It is linked from the multi-repository protection guide and from the documentation index, and a new test pins the rules of the record that a program can check.

## Constraints

- This repository is public. No file written by this plan may name a private repository: not the sibling decision issue's repository, not the two repositories named in that issue's quotation, and not the repository at the start of the #900 quotation. Refer to the sibling issue only as "the sibling decision issue". Write counts, never lists of repository names.
- The plan posts nothing on issue 839 or on the sibling decision issue, and changes no billing, repository, ruleset or visibility. The record stays `Status: proposed`; no `Decision:` line is written.
- Do not edit docs/developer-guide/branch-protection.md, scripts/apply_org_rulesets.py or any ruleset file under .github/rulesets.
- Existing pins stay green: tests/org_rulesets/test_page.py reads docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md, and tests/docs/test_branch_protection_rulesets.py reads the guide and the rulesets.
- The final pull request says `Refs #839`, not `Fixes #839`, because the issue closes only on a confirmed record whose route is fixed. The honest outcome of this plan is partial: a reviewed draft and its test, with the human confirmation still pending.
- Reference file for the record's wording: .dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md (47 requirements REQ-1 to REQ-47, facts F1 to F11, follow-ups FU-1 to FU-9, open questions Q-1 to Q-13, risks R-1 to R-14).

## Phase 1: Frame the record

## Task 1: Create the decision page with its intro and the bounded record header

Covers: REQ-839001

Create docs/developer-guide/private-repo-protection-decision.md (UTF-8, Markdown, one `#` title: "Private Repository Protection: Decision Record"). Write, in this order:

- An intro of one short paragraph outside the record: the page is a draft of revision 1 of the decision record for issue 839; it is not posted on the issue; the canonical copy is the latest unsuperseded revision comment on #839; it awaits the story owner's confirmation (open question Q-1); related pages are [Branch Protection](branch-protection.md) and [Branch Protection for Other Repos](branch-protection-multi-repo.md); requirement ids (REQ-n, AC-n) refer to [the merged requirements](../../.dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md). Do not name any other repository.
- The bounded record. Its first line is exactly `Decision record rev 1`. Every line below is its own paragraph (a blank line between lines, so Markdown keeps each line separate), in this order:
- The not-authorized sentence, exactly once and first after the header: "This decision record does not authorize billing changes, an upgrade click, repository transfers, visibility changes, or ruleset application. Each operational step needs separate approval. No repository may be made public for this purpose. The #900 choice to keep the approvers list in public IronClaude is not reopened."
- The staleness line, exactly: "A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839."
- Then these field lines, each exactly as written: `Status: proposed`; `Recommendation: A (Team upgrade for the whole organization)`; `Direction: A, pending (story owner: UNKNOWN, Q-1)`; `Spending: pending (Clay)`; `Execution: pending (ironbelly)`; `Route: open`; `How these repositories get protection is not decided.`; `Fallback: not chosen. If Clay declines A, the owner states the option and scope; nothing is applied automatically.`; `Conditions open: F3, F4, F5, F9`; `Scope: all private repositories in the organization`; `Event: confirmation not yet given. Predecessor: none.`
- Leave one line `<!-- record content continues in the next tasks -->`, then the last line of the record, exactly `End of decision record rev 1`. Later tasks insert their sections above the comment line and remove it in the last of them (Task 4).

Acceptance criteria:
- The file exists and holds exactly one line `Decision record rev 1` before exactly one line `End of decision record rev 1`.
- The first non-blank line after the header is the not-authorized sentence, byte for byte as quoted, and it occurs once in the file; the staleness line follows it.
- The file has one `Status:` line with the value `proposed` and no line that starts with `Decision:`; the line `How these repositories get protection is not decided.` follows `Route: open`.
- The page states whether the owner has decided how the private repositories get protection (upgrade IronbellyOrg to the Team plan, move chosen repositories to IronbellyGroup, or accept no protection) by saying it is not decided, and it carries the three approvals as separate lines (direction, spending, execution), none of them given.
- No private repository name appears anywhere in the file.

## Phase 2: Fill the record

## Task 2: Add the reason and the options table to the record

Depends on: Task 1

Covers: REQ-839001

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line two sections of the record. First a `## Reason` section with at most three plain sentences, naming the root cause: GitHub Free offers no rulesets or protected branches for private repositories and IronbellyOrg is on the Free plan (facts F1 and F8), so its private repositories cannot be protected; option A is the only option that removes the limit for every private repository at once and, if F5 holds, keeps both product repositories under one review tool; it is recommended, not authorized, because Clay decides the money and the organization owner clicks the upgrade. Then a `## Options considered` section with one table, columns: Option, Evidence for, Evidence against or unresolved cost, Facts cited. Rows (source: merged-requirements.md section 4, wording kept, with figures labeled):

- A, upgrade IronbellyOrg to Team. For: covers every private repository without moving any; both product repositories stay under one review tool if the one-organization claim holds; the tool scripts/apply_org_rulesets.py and the steps of #702 already exist; the story owner recommends it (a recommendation, not Clay's approval). Against: a recurring cost of about USD 52 a month for 13 seats, both unverified as of 2026-12-11; some repositories may not need rulesets (count unknown, Q-10); needs Clay's money call. Facts: F2, F3, F4, F5, F9, F11.
- B, move selected repositories to IronbellyGroup. For: IronbellyGroup is on Team (observed 2026-12-11), so it offers another place for selected repositories without a plan purchase; inference, not a verified total-cost comparison. Against: a moved repository would split from the product repository because the review tool's self-serve plans serve one GitHub organization (unverified as of 2026-12-11); each move is a separate migration; migration effort and additional charges are unknown, not zero. Facts: F5, F6.
- C, accept no protection. For: avoids buying an upgrade or moving repositories for this decision; inference, not a verified total-cost comparison. Against: under the Free-plan limit private repositories stay without enforceable rulesets (F8); public repositories already enforce review rules (F11), so private ones stay weaker; #702 left this question to this issue; #900 found that on Free a private repository cannot protect a file inside itself (paraphrase, no quotation); no quantified risk cost is supplied. Facts: F8, F11.

Acceptance criteria:
- The reason has at most three sentences and names the Free-plan limit as the root cause; it names no repository.
- The options table has three rows (A, B, C), each with evidence for, evidence against and the F-ids it cites, and states the owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen repositories to the IronbellyGroup organization, or accepting no protection as not made yet.
- Every USD figure, seat count and repository count in these sections sits in a line that also says `observed`, `unverified` or `historical`; cost of option B reads "unknown, not zero".
- The #900 point is a paraphrase and contains no repository name.

## Task 3: Add the facts table and the refresh log to the record

Depends on: Task 1

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line a `## Facts requiring refresh before reliance` section with one table, columns: Id, Fact, Value, Label, Verifier; then a `## Refresh log` section with one table, columns: Fact, Old value, New value, Date, Source, Verifier, Result. Facts table rows (exact values; the values F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded):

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

Refresh log rows: F1 (Free, observed 2026-11-20 to Free, observed 2026-12-11), F2 (46 in total, 45 live, 1 archived to 49, 48 live, 1 archived), F3 (13 seats unverified to 13 filled seats observed, billing count unverified), F6 (Team, unverified to Team, observed 2026-12-11), F10 (UNKNOWN to private); each with Date 2026-12-11, Source "GitHub API, read-only, aggregate", Verifier "executor", Result "read".

Acceptance criteria:
- The facts table has eleven rows F1 to F11, each with a value and a label of one of the forms `observed <date>`, `unverified as of <date>`, `unverified, date unknown` or `documentation read <date>`; the November values carry the word `historical`.
- The refresh log has five rows and every row has all seven fields.
- F10 reads `private` and no file written by this task contains a repository name other than IronClaude, IronbellyOrg or IronbellyGroup.
- No line with a USD figure, a seat count or a repository count lacks `observed`, `unverified` or `historical` on the same line.

## Task 4: Add the follow-ups, open questions and risks, and finish the record

Depends on: Task 2, Task 3

In docs/developer-guide/private-repo-protection-decision.md, insert above the comment line three sections, then delete the comment line `<!-- record content continues in the next tasks -->`. Source for the rows: merged-requirements.md section 10 (follow-ups), section 11 (open questions) and section 9 (risks); keep ids, owner wording and gate wording, and keep the REQ-n references.

- `## Follow-ups`: a table with columns Id, Step, Owner, Gate, State and nine rows FU-1 to FU-9 as in section 10. Owners are a named person, "unassigned (Q-id)" or "proposed, pending confirmation", never an agent. Updates for this refresh: FU-1 State "partly done 2026-12-11: F1 and F6 observed; F3 billing seat count and F4 price still unverified"; FU-9 State "done 2026-12-11: F10 recorded as private". Under the table add the line "None of FU-5 to FU-8 is authorized by this record."
- `## Open questions`: a table with columns Id, Question, Blocks, Who can answer and thirteen rows Q-1 to Q-13 as in section 11. Updates: Q-2 reads "answered: private (observed 2026-12-11), see F10"; Q-8 stays open and says only the filled seats were observed; Q-12 reads "proposed: yes, as this page, pending the story owner".
- `## Risks`: a table with columns Id, Risk, Impact, Mitigation, FU, Q built from the fourteen rows R-1 to R-14 of section 9 without the REQ column.

Acceptance criteria:
- The comment line is gone and the last line of the record is still `End of decision record rev 1`.
- The follow-ups table has nine rows with four named columns filled, no owner cell reads "scribe" or "#839 worker", and the page says none of the rollout steps is authorized.
- The open-questions table has thirteen rows and Q-2 shows the private answer; the risks table has fourteen rows.
- Every id written as F followed by digits, as FU-n, Q-n or R-n anywhere in the record is the first cell of a table row in the record.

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

Create tests/docs/test_private_repo_protection_decision.py in the style of tests/docs/test_branch_protection_rulesets.py (module docstring, `from pathlib import Path`, `import re`, `import pytest`, `_REPO = Path(__file__).resolve().parents[2]`). The module docstring says the tests read the latest bounded block of the page (the last `Decision record rev N` header with the `End of decision record rev N` marker after it), so a later revision added as a new block is pinned in the same way. Add a module-level helper that returns the page text and a helper that returns the latest bounded block as a list of lines, and these tests, one rule each:

- header and end marker: exactly one `Decision record rev` header and one end marker, header first.
- not-authorized sentence: the first non-blank line after the header equals the sentence of Task 1 byte for byte and the sentence occurs once in the page.
- staleness line: the line "A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839." is the next non-blank line after the sentence.
- one status: exactly one line starting `Status:` with a value from proposed, confirmed, superseded.
- decision only when confirmed: a line starting `Decision:` exists if and only if the status is confirmed.
- confirmed needs its lines: when the status is confirmed, lines starting `Direction:`, `Spending:`, `Route:`, `Execution:` and `Evidence:` exist.
- open route sentence: when a line `Route: open` exists, the line `How these repositories get protection is not decided.` exists.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` passes against the page of Tasks 1 to 4.
- Each rule fails when the page is changed to break it: editing a temporary copy of the page text inside a test (not the real page) to add a `Decision:` line while the status is proposed makes the decision-only-when-confirmed rule fail; this check is a test of the helper functions with a string, kept as a small parametrized test in the same file.
- The file holds no list of private repository names.

## Task 8: Add the label, id, owner and link tests

Depends on: Task 7, Task 5, Task 6

In tests/docs/test_private_repo_protection_decision.py add these tests, reusing the helpers of Task 7:

- labeled figures: every line of the latest block that matches `USD`, the word `seat` or `seats`, or a number followed by `repositor` (optionally with `live`, `private` or `archived` between) also contains `observed`, `unverified` or `historical`.
- ids resolve: every token that matches `F\d+`, `FU-\d+`, `Q-\d+` or `R-\d+` in the latest block is the first cell of a table row of the block (a row that starts with `| <id> |`).
- owners: the latest block contains neither the word `scribe` nor the text `#839 worker`.
- page links: every relative Markdown link target of the page (a target that is not http, not an anchor) resolves to an existing file relative to the page.
- pointer links: docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md each contain a link to private-repo-protection-decision.md, and the index contains it exactly twice.

Acceptance criteria:
- `uv run pytest tests/docs/test_private_repo_protection_decision.py tests/org_rulesets/test_page.py tests/docs/test_branch_protection_rulesets.py -q` passes.
- `uv run ruff check tests/docs/test_private_repo_protection_decision.py` reports no errors.
- A grep of the three new or edited documentation files and the test file for the names of the private repositories finds nothing (the check is done by the executor with the names known to it and is not recorded in any file).
