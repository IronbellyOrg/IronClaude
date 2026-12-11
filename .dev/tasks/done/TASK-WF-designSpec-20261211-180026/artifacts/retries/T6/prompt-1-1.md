3a4a8be33e28052a2562a8e8597117354663d98d
Review one task for spec compliance.

Task brief:
## Task 6: Add the new page to the documentation index

Depends on: Task 1

In docs/developer-guide/documentation-index.md make two additions, both naming only the new page. First, in the section "### 🔒 [Branch Protection](branch-protection.md)", add a line after the existing "**See also**" line: `**Decision record**: [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - the open decision on protecting the private repositories of the organization (issue 839)`. Second, in the flat list under "**Release**:", add after the line for "Branch Protection for Other Repos" the line `- [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - Draft decision record for protecting private repositories (issue 839)`. Do not touch any existing line: the file name branch-protection-multi-repo.md must still occur exactly twice and the link text "[Branch Protection for Other Repos](branch-protection-multi-repo.md)" exactly twice, as tests/org_rulesets/test_page.py pins.

Acceptance criteria:
- The index holds exactly two new links to private-repo-protection-decision.md and every existing line is byte for byte unchanged.
- `uv run pytest tests/org_rulesets/test_page.py -q` passes, including the two tests that count the index links.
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
Start sha: 3a4a8be33e28052a2562a8e8597117354663d98d
Diff against the start snapshot:
diff --git aa/docs/developer-guide/documentation-index.md b/docs/developer-guide/documentation-index.md
index 20eb87385..26c364bdb 100644
--- aa/docs/developer-guide/documentation-index.md
+++ b/docs/developer-guide/documentation-index.md
@@ -41,6 +41,8 @@ This index provides comprehensive access to all SuperClaude Framework developmen
 
 **See also**: [Branch Protection for Other Repos](branch-protection-multi-repo.md) - the same rulesets on other repos of an organization, one repo per run
 
+**Decision record**: [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - the open decision on protecting the private repositories of the organization (issue 839)
+
 ### 🌿 [Git Standards and Repository Protocols](git-standards-protocols.md) (imported, not IronClaude's process)
 
 **Status**: This file was copied from another project and is not IronClaude's process. Its branches, environments and links belong to that project. It is kept until it is rewritten for IronClaude or deleted. Do not follow it.
@@ -170,6 +172,7 @@ For IronClaude, the branch model is `master` ← `integration` ← `feature/*`,
 - [Release Procedure](release-procedure.md) - Version bump, release notes, G1-G9 gate, tag and GitHub release
 - [Branch Protection](branch-protection.md) - Rulesets for `master`, `integration` and `v*` tags; apply, check, break glass
 - [Branch Protection for Other Repos](branch-protection-multi-repo.md) - Apply the rulesets to other repos, one repo per run
+- [Private Repository Protection: Decision Record](private-repo-protection-decision.md) - Draft decision record for protecting private repositories (issue 839)
 
 ### 🛠️ MCP Integration
 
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
