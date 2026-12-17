ee7bfbac0001c2a3d1b6a6a0b917b1fb9df752e9
Review one task for spec compliance.

Task brief:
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
Global constraints:
## Constraints

- This repository is public. No file written by this plan may name a private repository: not the sibling decision issue's repository, not the two repositories named in that issue's quotation, and not the repository at the start of the #900 quotation. Refer to the sibling issue only as "the sibling decision issue". Write counts, never lists of repository names.
- The plan posts nothing on issue 839 or on the sibling decision issue, and changes no billing, repository, ruleset or visibility. The record stays `Status: proposed`; no `Decision:` line is written.
- The brainstorm folder under .dev/brainstorms is working notes and is not tracked by git. This plan does not stage it, does not link to it, and the new page must not contain a Markdown link whose target is inside a folder named .dev. The page may name the merged requirements file as plain text in backticks.
- Do not edit docs/developer-guide/branch-protection.md, scripts/apply_org_rulesets.py or any ruleset file under .github/rulesets.
- Existing pins stay green: tests/org_rulesets/test_page.py reads docs/developer-guide/branch-protection-multi-repo.md and docs/developer-guide/documentation-index.md, and tests/docs/test_branch_protection_rulesets.py reads the guide and the rulesets.
- Every id pattern in the new test is a whole token with a word boundary on both sides, so `Q-14` is never read out of `REQ-14`. A figure is a number followed by a counting word, or the word USD; the bare word seat is not a figure.
- The final pull request says `Refs #839`, not `Fixes #839`, because the issue closes only on a confirmed record whose route is fixed. The honest outcome of this plan is partial: a reviewed draft and its test, with the human confirmation still pending.
- Reference for the record's wording (not linked from the page): the file .dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md, with requirements REQ-1 to REQ-47, facts F1 to F11, follow-ups FU-1 to FU-9, open questions Q-1 to Q-13 and risks R-1 to R-14.
Start sha: ee7bfbac0001c2a3d1b6a6a0b917b1fb9df752e9
Diff against the start snapshot:
diff --git aa/docs/developer-guide/private-repo-protection-decision.md b/docs/developer-guide/private-repo-protection-decision.md
index 0c50219ea..fe7cb430f 100644
--- aa/docs/developer-guide/private-repo-protection-decision.md
+++ b/docs/developer-guide/private-repo-protection-decision.md
@@ -74,6 +74,57 @@ The values of F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub
 | F6 | Team (unverified) | Team (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
 | F10 | UNKNOWN (unverified) | private (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
 
-<!-- record content continues in the next tasks -->
+## Follow-ups
+
+| Id | Step | Owner | Gate | State |
+|---|---|---|---|---|
+| FU-1 | Refresh F1, F3, F4 and F6 from the billing pages | ironbelly (organization owner) | Before Clay's money call | partly done 2026-12-11: F1 and F6 observed; F3 billing count and F4 price still unverified |
+| FU-2 | Confirm the review tool's one-organization limit (F5) | unassigned (Q-9) | Before option B is compared again | open |
+| FU-3 | Money decision on option A | Clay | After FU-1 | open |
+| FU-4 | Post the record on the sibling decision issue | unassigned (Q-3) | A named poster with confirmed access (REQ-34) | open |
+| FU-5 | Click the plan upgrade | ironbelly | Only after FU-3 is given and a separate execution approval exists | not started |
+| FU-6 | Count how many private repositories need rulesets | unassigned (Q-10) | None | open |
+| FU-7 | Choose the branch policy for mirror repositories and repositories with a non-standard default branch | unassigned (Q-10) | After FU-6 | open |
+| FU-8 | Apply rulesets per repository, following the #702 steps with `scripts/apply_org_rulesets.py`, each repository or batch separately authorized | unassigned (Q-13) | FU-5 done, and FU-6 and FU-7 done | not started |
+| FU-9 | Record F10 (visibility of the sibling decision issue's repository) | unassigned (Q-2) | Before any link or name is added (REQ-39) | done 2026-12-11: F10 recorded as private |
+
+None of FU-5 to FU-8 is authorized by this record (REQ-42, REQ-45).
+
+## Open questions
+
+| Id | Question | Blocks | Who can answer |
+|---|---|---|---|
+| Q-1 | Who is the story owner of issue 839 (handle and evidence of the role)? | Any confirmed revision (REQ-14); AC-5 | The person who assigned the story (identity not stated in any source) |
+| Q-2 | Is the sibling decision issue's repository public? Who records it as F10, and when? Answered: private (observed 2026-12-11), see F10 | Any name or link to it (REQ-39); FU-9 | A person with access to that repository |
+| Q-3 | Who has write access to the sibling decision issue and can post and compare there? | FU-4; REQ-34; paired publication | A person with access to that repository |
+| Q-4 | Who can close the sibling decision issue, and on what condition? | REQ-35 (sibling side) | Its owner (unknown) |
+| Q-5 | Does a secret scan already exist (tool, who runs it)? | REQ-40 method | Unknown; to be assigned |
+| Q-6 | Does an authorized private repository inventory exist, who holds it and who runs the deny-list search? | REQ-38 | Story owner or ironbelly (proposed, pending confirmation) |
+| Q-7 | Does an owner-approved private scope reference exist for a subset decision? | REQ-41 | Story owner (proposed, pending confirmation) |
+| Q-8 | Are 13 seats, USD 52 a month and the billing cycle still right? Only the filled seats were observed (2026-12-11); the rest is unverified as of 2026-12-11 | F3, F4; FU-1 | ironbelly |
+| Q-9 | Does the Team upgrade keep both product repositories under one review-tool organization, and is the claim current? | F5; FU-2 | Unassigned |
+| Q-10 | How many private repositories need rulesets, and which branch policy fits mirror repositories and repositories with a non-standard default branch? | FU-6, FU-7 | Unassigned |
+| Q-11 | If Clay declines A, which option applies and for which scope (B or C)? | REQ-8; REQ-11 | Story owner, with Clay |
+| Q-12 | Does the decision text live only in issue comments, or also in a guide section? Proposed: yes, as this page, pending the story owner | REQ-23 (location) | Story owner (proposed, pending confirmation) |
+| Q-13 | Who owns the rollout? | FU-8 | Story owner (proposed, pending confirmation) |
+
+## Risks
+
+| Id | Risk | Impact | Mitigation | FU | Q |
+|---|---|---|---|---|---|
+| R-1 | The record is read as authorization, or protection is assumed active after the decision | An upgrade or rulesets proceed without approval; false sense of protection | Not-authorized sentence first; rollout and verification stated as separate | FU-5, FU-8 | none |
+| R-2 | A stale price or seat count drives the money call | Spending approved on a wrong basis | Refresh before Clay relies; labels on every figure | FU-1 | Q-8 |
+| R-3 | The two issues drift apart | Conflicting answers on two issues | Bounded body, byte comparison, receipt | FU-4 | Q-3 |
+| R-4 | A private name leaks, including inside a quotation | Public exposure of a private name | Whole-payload name check, quotations cut or paraphrased | FU-9 | Q-6 |
+| R-5 | The sibling decision issue's visibility is unknown | A name or link leaks, or is dropped silently | Neutral wording until F10 is recorded | FU-9 | Q-2 |
+| R-6 | The review-tool claim is wrong | Option B's main drawback changes | Refresh F5 and re-run the comparison | FU-2 | Q-9 |
+| R-7 | The sibling decision issue is unreadable or cannot be posted to | Publication stalls | Canonical on #839; receipt reads `pending` | FU-4 | Q-3 |
+| R-8 | Clay declines after confirmation | A confirmed record reads as decided with no route | Decline revision; Route line | FU-3 | Q-11 |
+| R-9 | The wrong role confirms | Confirmation does not satisfy REQ-839001 | Role rules; story owner named | none | Q-1 |
+| R-10 | Zero refreshes succeed | Unconditional wording on stale facts | Claim-level rule; Conditions open line | FU-1 | Q-8 |
+| R-11 | An old comment is read as current | A reader acts on a superseded revision | Fixed warning line in every revision | none | none |
+| R-12 | A subset decision without a private reference | A public list, or a false "decided" | The subset stays `proposed` | none | Q-7 |
+| R-13 | A secret in the payload | Credential exposure | Secret check with receipt line | none | Q-5 |
+| R-14 | `Status: confirmed` with `Route: open` read as a route to protection | A reader believes protection is arranged | Printed sentence; the decision is not met until `Route: fixed` (AC-8) | FU-3 | Q-11 |
 
 End of decision record rev 1
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
Saved-probe re-check hit locations (may be empty):

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
