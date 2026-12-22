ef2c7796d8ac02f3251b149a90489dd76c07c8ac
Review one task for spec compliance.

Task brief: Task 1 of the plan /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/TASK-WF-remediationSourc-20261221-220700.md ("Task 1: Replace the billing-check paragraph in both revisions of the record"), with its acceptance criteria numbered T1.AC1 to T1.AC5 in source order. The exact new text is under "Files to change", item 1, of ./source.md in the same folder.

Task text: Edit `docs/developer-guide/private-repo-protection-decision.md`. The paragraph that starts "The values of F1, F2, F3, F6 and F10 were read on 2026-12-11" occurs twice, in revision 1 at line 51 and in revision 2 at line 186 (revision 2 continues with two more sentences that stay). Replace the exact old text with the exact new text given under "Files to change", item 1, of `./source.md` (replace both occurrences with one replace-all, since the old text is identical). This addresses note 2: the new wording keeps three things apart (access through the owner's account, a billing check, approval to change a setting) and states that only the filled-seat count of F3 was read.

Acceptance criteria:
- T1.AC1: The phrase "This is how REQ-20" no longer occurs in the record, and the new sentence "Using that account is access, not a billing check and not an approval to change any setting" occurs exactly twice (a search of the page shows both).
- T1.AC2: Revision 2's trailing sentences "Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11." are still present on the same physical line, immediately after the new text (record line 186); the line is not split.
- T1.AC3: A `git diff` of the record shows only those two paragraph lines changed; record lines 136 and 138, every `ASSUMPTION` marker (lines 43, 44, 172, 173), every `UNVERIFIED` marker, option C and the two markdownlint comments (lines 132 and 263) are untouched.
- T1.AC4: `uv run pytest tests/docs/test_private_repo_protection_decision.py -q` still passes, including `test_every_figure_carries_a_label`, `test_every_id_is_defined_by_a_table_row` and `test_no_owner_is_an_assumed_agent`, which read this paragraph.
- T1.AC5: `npx markdownlint-cli@0.38.0 docs/developer-guide/private-repo-protection-decision.md` exits 0 (the version pinned at `.pre-commit-config.yaml` lines 87 to 91).

Global constraints: The accepted decision (option C: no branch protection, nothing bought, moved or applied) stays unchanged. The record keeps its not-authorized sentence (record line 136) and its staleness line (record line 138) byte for byte, because the test pins them. Name no private or sibling repository in any file. Keep every `ASSUMPTION` and `UNVERIFIED` marker. Do not edit `.markdownlint.json`. Change only the two files named in Tasks 1 to 3 and the one evidence file named in Task 4. Do not touch `.claude/`. The new test cases are predictions from hand-tracing. If one fails on its first run, correct the case (its input or its `match=` text), never weaken the rule it tests.

Start sha: ef2c7796d8ac02f3251b149a90489dd76c07c8ac

Diff against the start snapshot: `git diff ef2c7796d8ac02f3251b149a90489dd76c07c8ac -- docs/developer-guide/private-repo-protection-decision.md`, the whole task diff (2 hunks, one changed paragraph line each; no other file is touched or created by this task):
```diff
@@ -48,7 +48,7 @@ The owner's choice among upgrading IronbellyOrg to the Team plan, moving chosen
 
 ## Facts requiring refresh before reliance
 
-The values of F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls made through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. This is how REQ-20 (billing facts are refreshed by the organization owner) is read here: the calls ran through the organization owner's logged-in account but the executor ran them, and no billing page was read, so the billing seat count of F3 and the price of F4 stay unverified.
+The values of F1, F2, F6 and F10, and the filled-seat count of F3, were read on 2026-12-11 by read-only GitHub API calls that the executor ran through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. Using that account is access, not a billing check and not an approval to change any setting, and no billing page was read. REQ-20 (billing facts are refreshed by the organization owner) assigns the billing seat count of F3 and the price of F4 to the organization owner (FU-1): no call checked them, so they stay unverified.
 
 | Id | Fact | Value | Label | Verifier |
 |---|---|---|---|---|
@@ -183,7 +183,7 @@ GitHub Free offers no rulesets or protected branches for private repositories, a
 
 ## Facts requiring refresh before reliance
 
-The values of F1, F2, F3, F6 and F10 were read on 2026-12-11 by read-only GitHub API calls made through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. This is how REQ-20 (billing facts are refreshed by the organization owner) is read here: the calls ran through the organization owner's logged-in account but the executor ran them, and no billing page was read, so the billing seat count of F3 and the price of F4 stay unverified. Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11.
+The values of F1, F2, F6 and F10, and the filled-seat count of F3, were read on 2026-12-11 by read-only GitHub API calls that the executor ran through the organization owner's logged-in account, aggregate numbers only; no repository name was printed or recorded. Using that account is access, not a billing check and not an approval to change any setting, and no billing page was read. REQ-20 (billing facts are refreshed by the organization owner) assigns the billing seat count of F3 and the price of F4 to the organization owner (FU-1): no call checked them, so they stay unverified. Option C needs neither of those two facts. No fact was refreshed for revision 2, so every label below is as of 2026-12-11.
 
 | Id | Fact | Value | Label | Verifier |
 |---|---|---|---|---|
```
Evidence log for the evidence-type criteria T1.AC1 to T1.AC5, produced by the executor with the commands the criteria name: /home/coder/workspaces/worktrees/IronClaude/issue-1367/.dev/tasks/to-do/TASK-WF-remediationSourc-20261221-220700/artifacts/t1-checks.log (cite it as ./artifacts/t1-checks.log:<line>); you may re-check the live file yourself.
Codegraph context: index_state: fresh; checked_at: 2026-12-21T22:10:07Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1367; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1367. Call codegraph only when index_state: fresh, never to widen scope. Q2b ran on the Grep/Read floor: the change is prose in one Markdown file (not indexed), it changes no symbol, and the only readers of the changed paragraph are the tests named in T1.AC4.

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
