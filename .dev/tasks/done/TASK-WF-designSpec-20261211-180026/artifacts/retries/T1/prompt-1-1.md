69eba54f0727d68c9e8e567b12e1640a984c49d0
Review one task for spec compliance.

Task brief:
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
Start sha: 69eba54f0727d68c9e8e567b12e1640a984c49d0
Diff against the start snapshot:
diff --git a/docs/developer-guide/private-repo-protection-decision.md b/docs/developer-guide/private-repo-protection-decision.md
new file mode 100644
index 000000000..a394d9e5d
--- /dev/null
+++ b/docs/developer-guide/private-repo-protection-decision.md
@@ -0,0 +1,37 @@
+# Private Repository Protection: Decision Record
+
+This page is a draft of revision 1 of the decision record for issue 839 (how the private repositories of the IronbellyOrg organization get protection). It is not posted on the issue. The canonical copy is the latest unsuperseded revision comment on #839, and this draft awaits the story owner's confirmation (open question Q-1). Related pages: [Branch Protection](branch-protection.md) and [Branch Protection for Other Repos](branch-protection-multi-repo.md). Requirement ids (REQ-n, AC-n) refer to the merged requirements of the issue, kept as working notes in `.dev/brainstorms/20261211-owner-decision-private-repo-protection-839/merged-requirements.md` (a plain path, not a link, because that folder is not tracked).
+
+Decision record rev 1
+
+This decision record does not authorize billing changes, an upgrade click, repository transfers, visibility changes, or ruleset application. Each operational step needs separate approval. No repository may be made public for this purpose. The #900 choice to keep the approvers list in public IronClaude is not reopened.
+
+A later revision may replace this one; the canonical copy is the latest unsuperseded revision on #839.
+
+Status: proposed
+
+Recommendation: A (Team upgrade for the whole organization)
+
+Recommendation depends on: F1, F2, F3, F4, F5, F6, F8, F9, F11
+
+Direction: A, pending (story owner: UNKNOWN, Q-1)
+
+Spending: pending (Clay)
+
+Execution: pending (ironbelly)
+
+Route: open
+
+How these repositories get protection is not decided.
+
+Fallback: not chosen. If Clay declines A, the owner states the option and scope; nothing is applied automatically.
+
+Conditions open: F3, F4, F5, F8, F9, F11
+
+Scope: all private repositories in the organization
+
+Event: confirmation not yet given. Predecessor: none.
+
+<!-- record content continues in the next tasks -->
+
+End of decision record rev 1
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
