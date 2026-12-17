3929238ded0c1fef8ad7b66b799bb48a532b6577
Review one task for spec compliance.

Task brief:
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
Start sha: 3929238ded0c1fef8ad7b66b799bb48a532b6577
Diff against the start snapshot:
diff --git aa/docs/developer-guide/private-repo-protection-decision.md b/docs/developer-guide/private-repo-protection-decision.md
index ebe05982e..0c50219ea 100644
--- aa/docs/developer-guide/private-repo-protection-decision.md
+++ b/docs/developer-guide/private-repo-protection-decision.md
@@ -46,6 +46,34 @@ GitHub Free offers no rulesets or protected branches for private repositories, a
 
 The owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen repositories to the IronbellyGroup organization, or accepting no protection is not made yet.
 
+## Facts requiring refresh before reliance
+
+The values of F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls made through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded.
+
+| Id | Fact | Value | Label | Verifier |
+|---|---|---|---|---|
+| F1 | Plan of IronbellyOrg | Free (the API also reports 13 filled seats and 2 plan seats) | observed 2026-12-11; the November reading (Free) is historical | read-only API call run by the executor through the organization owner's account |
+| F2 | Private repositories of IronbellyOrg | 49 in total, of which 48 live and 1 archived | observed 2026-12-11; the November reading (46 in total, 45 live, 1 archived) is historical, so the count grew by 3 | read-only API call run by the executor through the organization owner's account |
+| F3 | Billable seats if on Team | 13 (equal to the filled seats the API reports) | filled seats observed 2026-12-11; Team billing seat count unverified as of 2026-12-11 | executor for the filled seats, organization owner for the billing count (FU-1) |
+| F4 | Price | About USD 52 a month (13 seats at the Team list price of USD 4, the figure of the sibling decision issue) | unverified as of 2026-12-11 (list price not re-read) | not run |
+| F5 | The review tool's self-serve plans serve one GitHub organization | Claim of the sibling decision issue | unverified as of 2026-12-11 | not run (FU-2) |
+| F6 | Plan of IronbellyGroup | Team | observed 2026-12-11 | read-only API call run by the executor through the organization owner's account |
+| F7 | Text and state of the sibling decision issue | Not read | unverified as of 2026-12-11 | not run (Q-3) |
+| F8 | What GitHub documentation says about the Free plan | Free covers rulesets and protected branches for public repositories only | documentation read 2026-12-11, not decision evidence | executor |
+| F9 | Team supports rulesets for private repositories | From the sibling decision issue's text | unverified as of 2026-12-11 | not run |
+| F10 | Visibility of the sibling decision issue's repository | Private (treated as private, so this page never names that repository, its issue number or its URL) | observed 2026-12-11 | read-only API call run by the executor through the organization owner's account |
+| F11 | #702 closed 2026-12-03 and left the plan question to this issue; #900 decided 2026-11-26; PR #1255 set the public-repository ruleset settings | Stated in the brief | unverified as of 2026-12-11 (not re-read) | not run |
+
+## Refresh log
+
+| Fact | Old value | New value | Date | Source | Verifier | Result |
+|---|---|---|---|---|---|---|
+| F1 | Free (observed 2026-11-20, historical) | Free (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
+| F2 | 46 in total, 45 live, 1 archived (historical, November) | 49 in total, 48 live, 1 archived (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
+| F3 | 13 seats (unverified) | 13 filled seats (observed 2026-12-11); billing count unverified as of 2026-12-11 | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
+| F6 | Team (unverified) | Team (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
+| F10 | UNKNOWN (unverified) | private (observed 2026-12-11) | 2026-12-11 | GitHub API, read-only, aggregate | executor | read |
+
 <!-- record content continues in the next tasks -->
 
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
