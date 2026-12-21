0667cfd88c75f67e43059754d7917aa008282ad8
Review one task for spec compliance.

Task brief: T1 "Add the pure helper pr_open_ok with its pure tests". Edit src/superclaude/pr_submit/fsm.py: add the function pr_open_ok(state, head_branch, remote_refs) after pr_head_ok (which ends at line 689), reusing the existing _SHA40 and _BAD_BRANCH_NAMES (lines 634-635). It returns True only when state is a str whose stripped value equals OPEN, head_branch is a str that is not empty, null or HEAD, remote_refs is a str, and some line of remote_refs splits on the tab into exactly two parts, the first a full 40-hex commit id and the second exactly equal to refs/heads/ plus head_branch. It compares by equality, never by pattern, and fails closed on every other input. Its text, docstring and comments contain no gh or git word. Add the matching pure tests to tests/pr_submit/test_pre_pr_checks.py (add pr_open_ok to its import of superclaude.pr_submit.fsm at lines 19-27), including fixtures built from the captured live values in .dev/troubleshoot/bug-pr-submit-pushes-remediation-without-20261220224305/repro/live-merged-pr-observation.txt and repro/ls-remote-measure.txt.
Acceptance criteria:
- T1.AC1: pr_open_ok returns True for state OPEN (also OPEN followed by a newline) with a real branch and the line of a 40-hex commit id, a tab and refs/heads/ plus the branch, and returns True when that exact line appears among decoy lines
- T1.AC2: pr_open_ok returns False for the states MERGED, CLOSED, open, an empty string, None, null, True and 1, and for unusable output: an empty string, None, a lone newline, a line for the branch with a suffix, the decoy refs/heads/refs/heads/branch, a refs/tags line, a bare branch name, a 7-character commit id, a space in place of the tab, and a fatal message
- T1.AC3: Branch names containing + ( ) . $ { } and | are compared by equality, a line for a different branch never matches, and the names empty, null and HEAD and the Python value None never give True even when a matching line exists, while the string "None" is a legal branch name and is accepted
- T1.AC4: The live fixtures hold: for pull request 1556 (branch clayphi/issue-1472, commit id 8337fa9dfd3185eac3330c16965f4744154787b5, empty branch read) pr_head_ok is True and pr_open_ok with state MERGED is False; for pull request 1559 the captured line 2e6168b6e4f57fd6d38984107818c1daf8d3d500 tab refs/heads/ironbelly/ember-seat-5c with state MERGED is False; the measured decoy line 5ad93b4daf6b25ba82a3123f351acf2f8901d3f0 tab refs/heads/refs/heads/fix/x with state OPEN and branch fix/x is False; each fixture comment names its capture file and run time
- T1.AC5: tests/pr_submit/test_static_grep.py::test_tn50_core_pure_no_gh_git_tokens still passes, so fsm.py holds no gh or git word, and tests/pr_submit/test_pre_pr_checks.py passes
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical; the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read.
- Every new gh command keeps --repo "$REPO"; a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text.
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: 0667cfd88c75f67e43059754d7917aa008282ad8
Diff against the start snapshot: (the orchestrator pasted the output of `git diff 0667cfd88c75f67e43059754d7917aa008282ad8 -U2 -- src tests`; it is reproduced in the review request that carried this prompt)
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
