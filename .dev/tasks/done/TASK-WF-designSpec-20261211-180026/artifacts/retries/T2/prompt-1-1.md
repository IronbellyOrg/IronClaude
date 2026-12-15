9c7265f600b117ca943b182376ee4c36dfaa4a06
Review one task for spec compliance.

Task brief:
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
Start sha: 9c7265f600b117ca943b182376ee4c36dfaa4a06
Diff against the start snapshot:
diff --git aa/docs/developer-guide/private-repo-protection-decision.md b/docs/developer-guide/private-repo-protection-decision.md
index a394d9e5d..ebe05982e 100644
--- aa/docs/developer-guide/private-repo-protection-decision.md
+++ b/docs/developer-guide/private-repo-protection-decision.md
@@ -32,6 +32,20 @@ Scope: all private repositories in the organization
 
 Event: confirmation not yet given. Predecessor: none.
 
+## Reason
+
+GitHub Free offers no rulesets or protected branches for private repositories, and IronbellyOrg is on the Free plan (facts F1 and F8), so its private repositories cannot be protected. Option A is the only option that removes the limit for every private repository at once and, if F5 holds, keeps both product repositories under one review tool. It is recommended, not authorized, because Clay decides the money and the organization owner clicks the upgrade.
+
+## Options considered
+
+| Option | Evidence for | Evidence against or unresolved cost | Facts cited |
+|---|---|---|---|
+| A, upgrade IronbellyOrg to Team | Covers every private repository without moving any; both product repositories stay under one review tool if the one-organization claim holds; the tool `scripts/apply_org_rulesets.py` and the steps of #702 already exist; the story owner recommends it (a recommendation, not Clay's approval) | A recurring cost of about USD 52 a month for 13 seats, both unverified as of 2026-12-11; some repositories may not need rulesets (count unknown, Q-10); needs Clay's money call | F2, F3, F4, F5, F9, F11 |
+| B, move selected repositories to IronbellyGroup | IronbellyGroup is on Team (observed 2026-12-11), so it offers another place for selected repositories without a plan purchase; inference, not a verified total-cost comparison | A moved repository would split from the product repository because the review tool's self-serve plans serve one GitHub organization (unverified as of 2026-12-11); each move is a separate migration; migration effort and additional charges are unknown, not zero | F5, F6 |
+| C, accept no protection | Avoids buying an upgrade or moving repositories for this decision; inference, not a verified total-cost comparison | Under the Free-plan limit private repositories stay without enforceable rulesets (F8); public repositories already enforce review rules (F11), so private ones stay weaker; #702 left this question to this issue; #900 found that on Free a private repository cannot protect a file inside itself (paraphrase, no quotation); no quantified risk cost is supplied | F8, F11 |
+
+The owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen repositories to the IronbellyGroup organization, or accepting no protection is not made yet.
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
