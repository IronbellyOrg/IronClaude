# Private Repository Protection: Decision Record

This page holds the draft revisions of the decision record for issue 839 (how the private repositories of the IronbellyOrg organization get protection). Revision 1 (proposed, recommending option A) is superseded by revision 2, which records the owner's choice of option C on 2026-12-14. Neither revision is posted on the issue. The canonical copy is the latest unsuperseded revision comment on #839, and revision 2 still awaits posting and the owner's written confirmation (open question Q-1). Each revision is a bounded block, and a later revision is added below the last block, between markdownlint disable and enable comments for rule MD024, because it repeats the section headings of the block before it. Related pages: [Branch Protection](branch-protection.md) and [Branch Protection for Other Repos](branch-protection-multi-repo.md). Requirement ids (REQ-n, AC-n) refer to the merged requirements of the issue, kept as working notes in `.dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md` (a plain path, not a link, because that folder is not tracked).

Decision record rev 1

This decision record does not authorize billing changes, an upgrade click, repository transfers, visibility changes, or ruleset application. Each operational step needs separate approval. No repository may be made public for this purpose. The #900 choice to keep the approvers list in public IronClaude is not reopened.

A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839.

Status: proposed

Recommendation: A (Team upgrade for the whole organization)

Recommendation depends on: F1, F2, F3, F4, F5, F6, F8, F9, F11

Direction: A, pending (story owner: UNKNOWN, Q-1)

Spending: pending (Clay)

Execution: pending (ironbelly)

Route: open

How these repositories get protection is not decided.

Fallback: not chosen. If Clay declines A, the owner states the option and scope; nothing is applied automatically.

Conditions open: F3, F4, F5, F8, F9, F11

Scope: all private repositories in the organization

Event: confirmation not yet given. Predecessor: none.

## Reason

GitHub Free offers no rulesets or protected branches for private repositories, and IronbellyOrg is on the Free plan (facts F1 and F8), so its private repositories cannot be protected. Option A is the only option that removes the limit for every private repository at once and, if F5 holds, keeps both product repositories under one review tool. It is recommended, not authorized, because Clay decides the money and the organization owner clicks the upgrade.

## Options considered

| Option | Evidence for | Evidence against or unresolved cost | Facts cited |
|---|---|---|---|
| A, upgrade IronbellyOrg to Team | Covers every private repository without moving any; both product repositories stay under one review tool if the one-organization claim holds; the tool `scripts/apply_org_rulesets.py` and the steps of #702 already exist; the story owner recommends it (a recommendation, not Clay's approval) | A recurring cost of about USD 52 a month for 13 seats, both unverified as of 2026-12-11; ASSUMPTION: every seat is paid for even if few repositories need rules; some repositories may not need rulesets (count unknown, Q-10); needs Clay's money call | F2, F3, F4, F5, F9, F11 |
| B, move selected repositories to IronbellyGroup | IronbellyGroup is on Team (observed 2026-12-11), so it offers another place for selected repositories without a plan purchase; inference, not a verified total-cost comparison | A moved repository would split from the product repository because the review tool's self-serve plans serve one GitHub organization (unverified as of 2026-12-11); ASSUMPTION: each move is a separate migration; covers only the chosen repositories; migration effort and additional charges are unknown, not zero | F5, F6 |
| C, accept no protection | Avoids buying an upgrade or moving repositories for this decision; inference, not a verified total-cost comparison | Under the Free-plan limit private repositories stay without enforceable rulesets (F8); public repositories already enforce review rules (F11), so private ones stay weaker; #702 left this question to this issue; #900 found that on Free a private repository cannot protect a file inside itself (paraphrase, no quotation); no quantified risk cost is supplied | F8, F11 |

The owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen repositories to the IronbellyGroup organization, or accepting no protection is not made yet.

## Facts requiring refresh before reliance

The values of F1, F2, F6 and F10, and the filled-seat count of F3, were read on 2026-12-11 by read-only GitHub API calls that the executor ran through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. Using that account is access, not a billing check and not an approval to change any setting, and no billing page was read. REQ-20 (billing facts are refreshed by the organization owner) assigns the billing seat count of F3 and the price of F4 to the organization owner (FU-1): no call checked them, so they stay unverified.

| Id | Fact | Value | Label | Verifier |
|---|---|---|---|---|
| F1 | Plan of IronbellyOrg | Free (the API also reports 13 filled seats and 2 plan seats) | observed 2026-12-11; the November reading (Free) is historical | organization owner's account, read-only API call run by the executor |
| F2 | Private repositories of IronbellyOrg | 49 in total, of which 48 live and 1 archived | observed 2026-12-11; the November reading (46 in total, 45 live, 1 archived) is historical, so the count grew by 3 | read-only API call run by the executor through the organization owner's account |
| F3 | Billable seats if on Team | 13 (equal to the filled seats the API reports) | filled seats observed 2026-12-11; Team billing seat count unverified as of 2026-12-11 | executor for the filled seats, organization owner for the billing count (FU-1) |
| F4 | Price | About USD 52 a month (13 seats at the Team list price of USD 4, the figure of the sibling decision issue) | unverified as of 2026-12-11 (list price not re-read) | not run |
| F5 | The review tool's self-serve plans serve one GitHub organization | Claim of the sibling decision issue | unverified as of 2026-12-11 | not run (FU-2) |
| F6 | Plan of IronbellyGroup | Team | observed 2026-12-11 | organization owner's account, read-only API call run by the executor |
| F7 | Text and state of the sibling decision issue | Not read | unverified as of 2026-12-11 | not run (Q-3) |
| F8 | What GitHub documentation says about the Free plan | Free covers rulesets and protected branches for public repositories only | documentation read 2026-12-11, not decision evidence | executor |
| F9 | Team supports rulesets for private repositories | From the sibling decision issue's text | unverified as of 2026-12-11 | not run |
| F10 | Visibility of the sibling decision issue's repository | Private (treated as private, so this page never names that repository, its issue number or its URL) | observed 2026-12-11 | read-only API call run by the executor through the organization owner's account |
| F11 | #702 closed 2026-12-03 and left the plan question to this issue; #900 decided 2026-11-26; PR #1255 set the public-repository ruleset settings | Stated in the brief | unverified as of 2026-12-11 (not re-read) | not run |

## Refresh log

| Fact | Old value | New value | Date | Source | Verifier | Result |
|---|---|---|---|---|---|---|
| F1 | Free (observed 2026-11-20, historical) | Free (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F2 | 46 in total, 45 live, 1 archived (unverified, date unknown, historical: the November reading) | 49 in total, 48 live, 1 archived (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F3 | 13 seats (unverified, date unknown) | 13 filled seats (observed 2026-12-11); billing count unverified as of 2026-12-11 | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F6 | Team (unverified, date unknown) | Team (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F10 | UNKNOWN (unverified, date unknown) | private (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |

## Follow-ups

| Id | Step | Owner | Gate | State |
|---|---|---|---|---|
| FU-1 | Refresh F1, F3, F4 and F6 from the billing pages | ironbelly (organization owner) | Before Clay's money call | partly done 2026-12-11: F1 and F6 observed; F3 billing count and F4 price still unverified |
| FU-2 | Confirm the review tool's one-organization limit (F5) | unassigned (Q-9) | Before option B is compared again | open |
| FU-3 | Money decision on option A | Clay | After FU-1 | open |
| FU-4 | Post the record on the sibling decision issue | unassigned (Q-3) | A named poster with confirmed access (REQ-34) | open |
| FU-5 | Click the plan upgrade | ironbelly | Only after FU-3 is given and a separate execution approval exists | not started |
| FU-6 | Count how many private repositories need rulesets | unassigned (Q-10) | None | open |
| FU-7 | Choose the branch policy for mirror repositories and repositories with a non-standard default branch | unassigned (Q-10) | After FU-6 | open |
| FU-8 | Apply rulesets per repository, following the #702 steps with `scripts/apply_org_rulesets.py`, each repository or batch separately authorized | unassigned (Q-13) | FU-5 done, and FU-6 and FU-7 done | not started |
| FU-9 | Record F10 (visibility of the sibling decision issue's repository) | unassigned (Q-2) | Before any link or name is added (REQ-39) | done 2026-12-11: F10 recorded as private |

None of FU-5 to FU-8 is authorized by this record (REQ-42, REQ-45).

## Open questions

| Id | Question | Blocks | Who can answer |
|---|---|---|---|
| Q-1 | Who is the story owner of issue 839 (handle and evidence of the role)? | Any confirmed revision (REQ-14); AC-5 | The person who assigned the story (identity not stated in any source) |
| Q-2 | Is the sibling decision issue's repository public? Who records it as F10, and when? Answered: private (observed 2026-12-11), see F10 | Any name or link to it (REQ-39); FU-9 | A person with access to that repository |
| Q-3 | Who has write access to the sibling decision issue and can post and compare there? | FU-4; REQ-34; paired publication | A person with access to that repository |
| Q-4 | Who can close the sibling decision issue, and on what condition? | REQ-35 (sibling side) | Its owner (unknown) |
| Q-5 | Does a secret scan already exist (tool, who runs it)? | REQ-40 method | Unknown; to be assigned |
| Q-6 | Does an authorized private repository inventory exist, who holds it and who runs the deny-list search? | REQ-38 | Story owner or ironbelly (proposed, pending confirmation) |
| Q-7 | Does an owner-approved private scope reference exist for a subset decision? | REQ-41 | Story owner (proposed, pending confirmation) |
| Q-8 | Are 13 seats, USD 52 a month and the billing cycle still right? Only the filled seats were observed (2026-12-11); the rest is unverified as of 2026-12-11 | F3, F4; FU-1 | ironbelly |
| Q-9 | Does the Team upgrade keep both product repositories under one review-tool organization, and is the claim current? | F5; FU-2 | Unassigned |
| Q-10 | How many private repositories need rulesets, and which branch policy fits mirror repositories and repositories with a non-standard default branch? | FU-6, FU-7 | Unassigned |
| Q-11 | If Clay declines A, which option applies and for which scope (B or C)? | REQ-8; REQ-11 | Story owner, with Clay |
| Q-12 | Does the decision text live only in issue comments, or also in a guide section? Proposed: yes, as this page, pending the story owner | REQ-23 (location) | Story owner (proposed, pending confirmation) |
| Q-13 | Who owns the rollout? | FU-8 | Story owner (proposed, pending confirmation) |

## Risks

| Id | Risk | Impact | Mitigation | FU | Q |
|---|---|---|---|---|---|
| R-1 | The record is read as authorization, or protection is assumed active after the decision | An upgrade or rulesets proceed without approval; false sense of protection | Not-authorized sentence first; rollout and verification stated as separate | FU-5, FU-8 | none |
| R-2 | A stale price or seat count drives the money call | Spending approved on a wrong basis | Refresh before Clay relies; labels on every figure | FU-1 | Q-8 |
| R-3 | The two issues drift apart | Conflicting answers on two issues | Bounded body, byte comparison, receipt | FU-4 | Q-3 |
| R-4 | A private name leaks, including inside a quotation | Public exposure of a private name | Whole-payload name check, quotations cut or paraphrased | FU-9 | Q-6 |
| R-5 | The sibling decision issue's visibility is unknown | A name or link leaks, or is dropped silently | Neutral wording until F10 is recorded | FU-9 | Q-2 |
| R-6 | The review-tool claim is wrong | Option B's main drawback changes | Refresh F5 and re-run the comparison | FU-2 | Q-9 |
| R-7 | The sibling decision issue is unreadable or cannot be posted to | Publication stalls | Canonical on #839; receipt reads `pending` | FU-4 | Q-3 |
| R-8 | Clay declines after confirmation | A confirmed record reads as decided with no route | Decline revision; Route line | FU-3 | Q-11 |
| R-9 | The wrong role confirms | Confirmation does not satisfy REQ-839001 | Role rules; story owner named | none | Q-1 |
| R-10 | Zero refreshes succeed | Unconditional wording on stale facts | Claim-level rule; Conditions open line | FU-1 | Q-8 |
| R-11 | An old comment is read as current | A reader acts on a superseded revision | Fixed warning line in every revision | none | none |
| R-12 | A subset decision without a private reference | A public list, or a false "decided" | The subset stays `proposed` | none | Q-7 |
| R-13 | A secret in the payload | Credential exposure | Secret check with receipt line | none | Q-5 |
| R-14 | `Status: confirmed` with `Route: open` read as a route to protection | A reader believes protection is arranged | Printed sentence; the decision is not met until `Route: fixed` (AC-8) | FU-3 | Q-11 |

End of decision record rev 1

<!-- markdownlint-disable MD024 -->

Decision record rev 2

This decision record does not authorize billing changes, an upgrade click, repository transfers, visibility changes, or ruleset application. Each operational step needs separate approval. No repository may be made public for this purpose. The #900 choice to keep the approvers list in public IronClaude is not reopened.

A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839.

Status: confirmed

Decision: C: accepted, decided by the owner on 2026-12-14

Recommendation: none; the owner decided on option C, so the recommendation of option A in revision 1 is superseded

Recommendation depends on: F1, F2, F3, F4, F5, F6, F8, F9, F11

Direction: C, confirmed by the owner on 2026-12-14 (relayed to the drafter by the coordinator; the owner's handle is UNVERIFIED, Q-1)

Spending: not needed for option C (nothing is bought)

Execution: not needed for option C (no upgrade, no repository transfer, no ruleset)

Route: fixed (the owner's explicit acceptance of no branch protection for the scope below)

Evidence: UNVERIFIED. The choice was given by the owner on 2026-12-14 and relayed by the coordinator. No comment of the owner on #839 exists yet, so the evidence link that REQ-15 asks for is missing until the owner confirms in a #839 comment (FU-4).

Conditions open: F3, F4, F5, F8, F9, F11

Scope: all private repositories in the organization

Event: confirmation. Predecessor: rev 1. Supersedes rev 1: the owner chose option C.

## Reason

GitHub Free offers no rulesets or protected branches for private repositories, and IronbellyOrg is on the Free plan (facts F1 and F8), so its private repositories have no branch protection. On 2026-12-14 the owner chose option C, which accepts that and buys or moves nothing. The accepted risk is that anyone with write access can push to the main branch of a private repository or merge without review, and the project's own process rules and the pull request tool are the only guard.

## Options considered

| Option | Evidence for | Evidence against or unresolved cost | Facts cited |
|---|---|---|---|
| A, upgrade IronbellyOrg to Team (not chosen) | Covers every private repository without moving any; both product repositories stay under one review tool if the one-organization claim holds; the tool `scripts/apply_org_rulesets.py` and the steps of #702 already exist; the story owner recommended it in revision 1 (a recommendation, not Clay's approval) | A recurring cost of about USD 52 a month for 13 seats, both unverified as of 2026-12-11; ASSUMPTION: every seat is paid for even if few repositories need rules; some repositories may not need rulesets (count unknown, Q-10); needed Clay's money call, which the owner's choice makes unnecessary | F2, F3, F4, F5, F9, F11 |
| B, move selected repositories to IronbellyGroup (not chosen) | IronbellyGroup is on Team (observed 2026-12-11), so it offers another place for selected repositories without a plan purchase; inference, not a verified total-cost comparison | A moved repository would split from the product repository because the review tool's self-serve plans serve one GitHub organization (unverified as of 2026-12-11); ASSUMPTION: each move is a separate migration; covers only the chosen repositories; migration effort and additional charges are unknown, not zero | F5, F6 |
| C, accept no protection (chosen by the owner on 2026-12-14) | Avoids buying an upgrade or moving repositories for this decision; inference, not a verified total-cost comparison | Under the Free-plan limit private repositories stay without enforceable rulesets (F8); public repositories already enforce review rules (F11), so private ones stay weaker; #702 left this question to this issue; #900 found that on Free a private repository cannot protect a file inside itself (paraphrase, no quotation); no quantified risk cost is supplied | F8, F11 |

**What option C means.** Private repositories get no branch protection and no rulesets on the Free plan. Nothing is bought, moved or applied, and no repository changes visibility.

**What risk it accepts.** Anyone with write access to a private repository can push to its main branch or merge a pull request without a review, and nothing on the Free plan blocks it. The project's own process rules and the pull request tool are the only guard. UNVERIFIED: how many people hold write access, which private repositories hold sensitive work, and whether every private repository follows those process rules. No quantified risk cost is supplied.

**What stays in place.** The public repositories keep the rulesets set by PR #1255 (F11, unverified as of 2026-12-11, not re-read). Any protection that already exists on any repository stays as it is, because this decision applies and removes nothing; UNVERIFIED: whether any private repository has any protection today, because this record did not check. The process rules of the project stay.

**Not chosen.** Options A and B were considered and were not chosen. Their rows stay above as the record of what was weighed.

## Facts requiring refresh before reliance

The values of F1, F2, F6 and F10, and the filled-seat count of F3, were read on 2026-12-11 by read-only GitHub API calls that the executor ran through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. Using that account is access, not a billing check and not an approval to change any setting, and no billing page was read. REQ-20 (billing facts are refreshed by the organization owner) assigns the billing seat count of F3 and the price of F4 to the organization owner (FU-1): no call checked them, so they stay unverified. Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11.

| Id | Fact | Value | Label | Verifier |
|---|---|---|---|---|
| F1 | Plan of IronbellyOrg | Free (the API also reports 13 filled seats and 2 plan seats) | observed 2026-12-11; the November reading (Free) is historical | organization owner's account, read-only API call run by the executor |
| F2 | Private repositories of IronbellyOrg | 49 in total, of which 48 live and 1 archived | observed 2026-12-11; the November reading (46 in total, 45 live, 1 archived) is historical, so the count grew by 3 | read-only API call run by the executor through the organization owner's account |
| F3 | Billable seats if on Team | 13 (equal to the filled seats the API reports) | filled seats observed 2026-12-11; Team billing seat count unverified as of 2026-12-11 | executor for the filled seats, organization owner for the billing count (FU-1) |
| F4 | Price | About USD 52 a month (13 seats at the Team list price of USD 4, the figure of the sibling decision issue) | unverified as of 2026-12-11 (list price not re-read) | not run |
| F5 | The review tool's self-serve plans serve one GitHub organization | Claim of the sibling decision issue | unverified as of 2026-12-11 | not run (FU-2) |
| F6 | Plan of IronbellyGroup | Team | observed 2026-12-11 | organization owner's account, read-only API call run by the executor |
| F7 | Text and state of the sibling decision issue | Not read | unverified as of 2026-12-11 | not run (Q-3) |
| F8 | What GitHub documentation says about the Free plan | Free covers rulesets and protected branches for public repositories only | documentation read 2026-12-11, not decision evidence | executor |
| F9 | Team supports rulesets for private repositories | From the sibling decision issue's text | unverified as of 2026-12-11 | not run |
| F10 | Visibility of the sibling decision issue's repository | Private (treated as private, so this page never names that repository, its issue number or its URL) | observed 2026-12-11 | read-only API call run by the executor through the organization owner's account |
| F11 | #702 closed 2026-12-03 and left the plan question to this issue; #900 decided 2026-11-26; PR #1255 set the public-repository ruleset settings | Stated in the brief | unverified as of 2026-12-11 (not re-read) | not run |

## Refresh log

| Fact | Old value | New value | Date | Source | Verifier | Result |
|---|---|---|---|---|---|---|
| F1 | Free (observed 2026-11-20, historical) | Free (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F2 | 46 in total, 45 live, 1 archived (unverified, date unknown, historical: the November reading) | 49 in total, 48 live, 1 archived (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F3 | 13 seats (unverified, date unknown) | 13 filled seats (observed 2026-12-11); billing count unverified as of 2026-12-11 | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F6 | Team (unverified, date unknown) | Team (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |
| F10 | UNKNOWN (unverified, date unknown) | private (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | organization owner's account, run by the executor | read |

## Follow-ups

| Id | Step | Owner | Gate | State |
|---|---|---|---|---|
| FU-1 | Refresh F1, F3, F4 and F6 from the billing pages | ironbelly (organization owner) | Before Clay's money call | not needed for option C; F1 and F6 were observed 2026-12-11, F3 billing count and F4 price stay unverified |
| FU-2 | Confirm the review tool's one-organization limit (F5) | unassigned (Q-9) | Before option B is compared again | not needed for option C (option B not chosen) |
| FU-3 | Money decision on option A | Clay | After FU-1 | not needed for option C (nothing is bought) |
| FU-4 | Post revision 2 on #839 and on the sibling decision issue, with the owner's written confirmation in a #839 comment as its evidence link | unassigned (Q-3) | A named poster with confirmed access (REQ-34) | open: revision 2 is not posted and no owner comment exists |
| FU-5 | Click the plan upgrade | ironbelly | None | not needed for option C (no upgrade) |
| FU-6 | Count how many private repositories need rulesets | unassigned (Q-10) | None | not needed for option C (no rulesets are applied) |
| FU-7 | Choose the branch policy for mirror repositories and repositories with a non-standard default branch | unassigned (Q-10) | After FU-6 | not needed for option C |
| FU-8 | Apply rulesets per repository, following the #702 steps with `scripts/apply_org_rulesets.py` | unassigned (Q-13) | None | not needed for option C; nothing is applied |
| FU-9 | Record F10 (visibility of the sibling decision issue's repository) | unassigned (Q-2) | Before any link or name is added (REQ-39) | done 2026-12-11: F10 recorded as private |

None of FU-5 to FU-8 is needed for option C, and this record authorizes none of them (REQ-42, REQ-45). This record applies no protection to the private repositories and plans none. Whether any private repository has protection today is UNVERIFIED, because this record did not check.

## Open questions

| Id | Question | Blocks | Who can answer |
|---|---|---|---|
| Q-1 | Who is the story owner of issue 839 (handle and evidence of the role)? Partly answered: the owner chose option C on 2026-12-14, relayed by the coordinator; the handle and the evidence of the role are UNVERIFIED | The evidence link of this confirmed revision (REQ-14, REQ-15); AC-5 | The person who assigned the story (identity not stated in any source) |
| Q-2 | Is the sibling decision issue's repository public? Answered: private (observed 2026-12-11), see F10 | Any name or link to it (REQ-39); FU-9 | A person with access to that repository |
| Q-3 | Who has write access to the sibling decision issue and can post and compare there? | FU-4; REQ-34; paired publication | A person with access to that repository |
| Q-4 | Who can close the sibling decision issue, and on what condition? | REQ-35 (sibling side) | Its owner (unknown) |
| Q-5 | Does a secret scan already exist (tool, who runs it)? | REQ-40 method | Unknown; to be assigned |
| Q-6 | Does an authorized private repository inventory exist, who holds it and who runs the deny-list search? | REQ-38 | The owner or ironbelly (proposed, pending confirmation) |
| Q-7 | Does an owner-approved private scope reference exist for a subset decision? Not needed: the scope is all private repositories | None | Not needed for option C |
| Q-8 | Are 13 seats, USD 52 a month and the billing cycle still right? Not needed for option C; only the filled seats were observed (2026-12-11), the rest is unverified as of 2026-12-11 | F3, F4; FU-1 | ironbelly |
| Q-9 | Does the Team upgrade keep both product repositories under one review-tool organization? Not needed for option C | F5; FU-2 | Unassigned |
| Q-10 | How many private repositories need rulesets? Not needed for option C | FU-6, FU-7 | Unassigned |
| Q-11 | If Clay declines A, which option applies and for which scope? Not needed: the owner chose C | REQ-8; REQ-11 | Not needed for option C |
| Q-12 | Does the decision text live only in issue comments, or also in a guide section? Proposed: yes, as this page, pending the owner | REQ-23 (location) | The owner (proposed, pending confirmation) |
| Q-13 | Who owns the rollout? Not needed for option C: there is no rollout | FU-8 | Not needed for option C |

## Risks

| Id | Risk | Impact | Mitigation | FU | Q |
|---|---|---|---|---|---|
| R-1 | The record is read as authorization, or protection is assumed active after the decision | An upgrade, move or ruleset proceeds without approval; false sense of protection | Not-authorized sentence first; this record applies no protection and plans none, and says whether any private repository has protection today is UNVERIFIED | FU-5, FU-8 | none |
| R-3 | The two issues drift apart | Conflicting answers on two issues | Bounded body, byte comparison, receipt | FU-4 | Q-3 |
| R-4 | A private name leaks, including inside a quotation | Public exposure of a private name | Whole-payload name check, quotations cut or paraphrased | FU-9 | Q-6 |
| R-5 | The sibling decision issue's repository is private (F10) | A name or link leaks | Neutral wording kept; this page never names that repository | FU-9 | Q-2 |
| R-7 | The sibling decision issue is unreadable or cannot be posted to | Publication stalls | Canonical on #839; receipt reads `pending` | FU-4 | Q-3 |
| R-9 | The wrong role confirms, or the owner's choice is recorded without a comment of the owner | Confirmation does not satisfy REQ-839001; the evidence of this revision stays UNVERIFIED | The owner confirms in a #839 comment; story owner named | FU-4 | Q-1 |
| R-11 | An old comment is read as current | A reader acts on a superseded revision, including revision 1 that recommends option A | Fixed warning line in every revision; revision 1 is marked superseded in the page intro | none | none |
| R-13 | A secret in the payload | Credential exposure | Secret check with receipt line | none | Q-5 |
| R-15 | Accepted risk of option C: anyone with write access can push to the main branch of a private repository or merge without review | A mistaken or unwanted change reaches main with no second reader; the number of people with write access is UNVERIFIED and no quantified risk cost is supplied | The project's own process rules and the pull request tool are the only guard; the public repositories keep their rulesets | none | none |
| R-16 | The decision goes stale: GitHub changes what Free offers, or the repositories and who can write to them change | The accepted state no longer matches reality | A later revision replaces this one; re-read F8 before relying on it | none | none |

End of decision record rev 2

<!-- markdownlint-enable MD024 -->
