c0f62e0d23563534bca619b943241839539faa81
Review one task for spec compliance.

Task brief: 
## Task 14: Write the pull request description text, including the comment for issue 721

Depends on: Task 13

Create `./artifacts/pr-description.md` (package-relative) holding the text the implementer pastes into the pull request description, and nothing that posts to GitHub:
- A short summary of the seven items and their tests.
- The three owner answers of 2026-12-04 (raise only: yes; item 5 document only: yes; item 6: a separately authorized investigation, not "no investigation").
- The pasted output of the acceptance block of Task 13 (copy `./artifacts/t13-table-acceptance.txt`).
- A section with the exact heading `## Comment for issue 721 (posted by the coordinator)` followed by the comment text, copied verbatim, without the fence lines, from the fenced block in the section `## Item 1 text` of `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (it begins "Owner decision of 3 December 2026, recorded here because this issue's earlier comment" and ends "Follow-ups from the review of pull request 1181 are in issue 1183."), preceded by one sentence saying the coordinator posts it as a new comment on issue 721 with `gh issue comment 721 --repo <origin repository> --body-file <file holding that text>`.
- The pull request target is the fork, `IronbellyOrg/IronClaude`, never the upstream; the file does not itself run any `gh` command.

Acceptance criteria:
- T14.AC1: `grep -c '^## Comment for issue 721 (posted by the coordinator)$' ./artifacts/pr-description.md` prints 1 and the file contains the sentence "decided on 3 December 2026 not to wait for shadow data".
- T14.AC2: The file contains the line `NO_OTHER_CHANGE`.
- T14.AC3: No GitHub write was made by this task (no `gh issue comment` or `gh pr` command was run).

Global constraints: 
- Requirements live in `.dev/brainstorms/20261204-113924-issue-1183-followups/merged-requirements.md` (called MR below; it holds FR-001 to FR-018, tests T-01 to T-28 and the acceptance matrix). `./source.md` is the design that points to it. Line numbers below were read on base `048751421`; locate each place by its quoted text when a number has moved.
- Path shorthand used by every task: SK is `src/superclaude/skills/sc-issue-protocol`; LK is `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`; ET is `src/superclaude/cli/estimate/estimate_table.py`; EV is `.dev/estimation/evidence`.
- Owner answers of 2026-12-04 (in chat to the coordinator): the route raise is one-way, `brainstorm` is never lowered to `design` by code; item 5 is document only, the headline grammar stays; item 6 is not left as "no investigation planned": the decision record says the cause of the refused rebuild is to be investigated as separate, separately authorized work, and the rebuild keeps refusing; the coordinator, not the implementer, posts the owner's 3 December 2026 decision on issue 721.
- Non-goals: no change to who writes `Complexity:` or `Effort estimate:`; no change to the headline line grammar, to `RESULT_KEYS`, to the `headline` dict or to the shadow record `result.json`; no change to the route floor, the launch level rule, `src/superclaude/cli/issue_pipeline/brief.py`, `SK/templates/issue-summary.md` or `SK/templates/launch-prompt.md`; no GitHub write by the implementer; no investigation of `survey-local.json` in this change; no change to the code or error text of the rebuild refusal.
- The reference table `SK/data/estimate-table.json` is tied to the text of `SK/refs/estimate.md` by a hash that ignores only the constants block. Every edit of `SK/refs/estimate.md` therefore needs the table regenerated afterwards (the last edit task before regeneration is Task 6).
- Edit sources under `src/`, `docs/`, `tests/` and `.dev/estimation/`; the sync-dev mirror folder is changed only by `make sync-dev` in Task 15. Run Python through `uv run`. Write each test first and see it fail for the stated reason before the code change that makes it pass.

Start sha: c0f62e0d23563534bca619b943241839539faa81
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/pr-description.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/pr-description.md
new file mode 100644
index 000000000..dcd5d1eb6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/pr-description.md
@@ -0,0 +1,44 @@
+# Pull request description: issue 1183 follow-ups to the evidence-based claim estimate
+
+Target: the fork `IronbellyOrg/IronClaude`, base `integration`, never the upstream. This file runs no `gh` command; the person who opens the pull request pastes it.
+
+## Summary
+
+Seven follow-ups from the review of pull request 1181 (issue 1183):
+
+1. **Owner decision on issue 721.** The comment of 1 December 2026 said the switch waits for shadow data. A corrected comment is below; the coordinator posts it.
+2. **Complex issues go to brainstorm.** When the lookup script sets `Complexity:` to `complex`, it now raises the `spec-route:` line to `brainstorm` in the same write and keeps the worker's text on the line. It never writes `design` and never lowers a route. Tests: `tests/skills/test_issue_estimate_apply.py` (route tests, including the form the brief accepts) and the end-to-end test in `tests/skills/test_issue_estimate_claim_wiring.py`. Texts updated: `refs/estimate.md`, `refs/claim.md` (step 4b), `SKILL.md`, `docs/designs/issue-watcher-status-pipelines.md` and `.dev/estimation/evidence/estimator-status.md`.
+3. **Table header values.** `estimate build-table` now reads `primary_idle_s`, `clock_end` and `range_quantiles` from the constants block of `refs/estimate.md` instead of writing null and illustration values, and refuses a missing, duplicated or malformed block. The shipped `estimate-table.json` was regenerated with the command (only the header changed). Tests: `tests/estimate/test_estimate_table.py`.
+4. **Class median printing.** The headline prints the class p50 with at most two decimals, rounded half up; a `Total:` headline is never rounded. Tests: `tests/skills/test_issue_estimate_apply.py`.
+5. **Working hours, documented only.** `refs/estimate.md` now says the `Effort estimate:` hours are working time and when the launch level rule uses them. No rule changed.
+6. **Refused rebuild, decision record only.** `.dev/estimation/evidence/dataset-rebuild-20261203.md` records that the refusal is the hash guard working as designed. No code changed.
+7. **Five minor notes.** The stale path in two evidence files, the dated-record note in `launch-before-after.md`, the runnable reproduction command in `band-simple-medium.md`, the restored `overhead` assertion and a hermetic thin-class test in `tests/skills/test_issue_estimate_record.py`, and the corrected docstring of `src/superclaude/cli/estimate/rebuild.py` with a test.
+
+## Owner answers of 2026-12-04
+
+- Raise only (item 2): yes.
+- Item 5, working hours: document only: yes.
+- Item 6, refused rebuild: not "plan nothing". The cause (why `survey-local.json` no longer hashes to the manifest value) is a separately authorized investigation; this change only records the decision and the rebuild keeps refusing.
+
+## Table regeneration check (output of the acceptance block of the plan, task 13)
+
+```text
+NO_OTHER_CHANGE
+{"primary_idle_s":900,"clock_end":"merge","range_quantiles":["p25","p75"]}
+```
+
+## Comment for issue 721 (posted by the coordinator)
+
+The coordinator posts the text below as a new comment on issue 721 with `gh issue comment 721 --repo <origin repository> --body-file <file holding that text>`.
+
+Owner decision of 3 December 2026, recorded here because this issue's earlier comment (1 December 2026, after pull request 982) said the switch "waits for shadow data".
+
+The owner decided on 3 December 2026 not to wait for shadow data. There is no earlier estimator, so the class figure has nothing to beat: the acceptance margin, the confusion cap and the minimum evaluable coverage of the proposal are not applicable, no back-test gate was built, and adoption does not wait for prospective shadow records. The same decisions set the owner values of the constants block and stand as the approval of the switch.
+
+What shipped on that basis, in pull request 1181 (merged 4 December 2026, commit 2a73d55):
+- Phase 2, the switch: the claim takes its Complexity word from the evidence-based estimate (complex for a change that spans two or more subsystems or carries the security or data-migration flag, else simple or medium by the 4 hour band on the breakdown total).
+- Phase 3, adoption: the claim's Effort estimate is the median of working hours (active time at the 900 second idle threshold) of the exact class (issue type and structural word) when it reaches the floor of 3 records, else of all issue types with the same structural word when that reaches the floor, else the worker breakdown total.
+
+Where it is written down: refs/estimate.md of the sc-issue-protocol skill (section Phases), .dev/estimation/evidence/estimator-status.md (section 3) and .dev/estimation/policy.json (the three entries marked "not applicable: no earlier estimator, owner decision 3 Dec 2026").
+
+Claims still compute, record and report an estimate, so shadow records accumulate as claims run. Follow-ups from the review of pull request 1181 are in issue 1183.


Codegraph context
index_state: fresh
checked_at: 2026-12-04T19:02:34Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1183
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1183
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents: the task creates one new text file, `.dev/tasks/to-do/TASK-WF-designSpec-20261204-185644/artifacts/pr-description.md` (written at the explicit package path per the M-1 item); no symbol or existing file changed and nothing reads it. Checks run by the implementer: the heading `## Comment for issue 721 (posted by the coordinator)` occurs once, the sentence "decided on 3 December 2026 not to wait for shadow data" occurs once, `NO_OTHER_CHANGE` occurs once on its own line, and a `diff` of the comment text against lines 325 to 335 of merged-requirements.md printed nothing (verbatim). No GitHub command was run: the first check command was blocked by the launch-level guard because its search pattern contained the words of a GitHub write, and it was rerun with a different pattern; the blocked call never executed.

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
