c7351e081356ef7c714f01f809171d35db8bc820
Review one task for spec compliance.

Task brief: ## Task 6: Run the full issue list for the forms that advanced

Depends on: Task 5

Ask the coordinator to run `send --step full --forms <the letters score named>`, then run `score`. If no form advanced, send nothing and record that the present form stays.

Decision this step can change: which form, if any, replaces the present one.

Covers: REQ-1731001

Acceptance criteria:

- `./artifacts/t6-full.log` holds per form the five measures over 31 checks and 43 pairs, its limit, pass or fail, and the present form's saved figures beside them.
- Total spent Jev tokens are stated and are at most 40 million. No request used a list larger than the case's own issue list.

AC ids: T6.AC1 = bullet 1; T6.AC2 = bullet 2

(Plan file: /home/coder/workspaces/worktrees/IronClaude/issue-1731/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/TASK-WF-issueSummary-20261224-032925.md)

Explicit instructions on this task from the coordinator, also binding:
# Coordinator message after the sample steps (2026-12-24, verbatim)

"Coordinator (issue 1731): both sample steps are done, 6,596,974 Jev tokens in all, no stop. The frozen rule gives order=[], advance=[], winner=A: no form beats the present one, so nothing goes to the full list. Run score yourself for the figures (B to F passed, but with longer lists: 1101, 1394, 747, 1515 and 771 against 412). Finish Task 5, record Task 6 as 'nothing sent, the present form stays', and write Task 7. Put one fault of my rule in it: the other forms had to take off the 0.08 margin and the present form kept 0.23 without one. I compared all six on equal terms from the saved scores, without a call; script and output: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/investigations/jev-forms-equal-terms-1731-20261224.py and .txt. The result holds: with the same margin the present form lists 510 and the best other one (D) 747; with no margin 379 against 445 (D) and 512 (F). Please check that and give it as exploratory. Say also what it suggests: repeating the issue text in each question seems to lift the weakest matches, and D keeps nearly the same list for about 61 percent of the tokens only if two of the 111 protected issues may be lost. For issue 1728: the trial script needs the four-copy form back; give the exact request shape, limit 0.23, and the token estimate of one filing on today's list against its limits (1,000,000 a filing may be too low). Then the final review; tell me when it has passed."

Global constraints: ## Constraints

- Coordinator direction, 2026-12-24, which narrows ./source.md: "This issue changes no file of issue 1728. Its result is one file with the winning request form (questions, criteria, entry text, order, limit) and the measured figures. The issue 1728 worker, who is building jev_trial.py now, puts the form in and updates the test that pins the wording."
- Coordinator direction, 2026-12-24: the present form is the four-copy form measured by the study of issue 1104. Its saved results are the reference; it is never sent again.
- There are 57 pair runs but 43 different pairs. Tune on the 43 pairs (sets `s0` and `holdout`). Sets `s1k` and `s10k` are never read: they are larger than the real issue list and hold issues of another repository.
- Those 43 pairs are only 31 different checks (one new issue against one issue list: 14 in `s0`, 17 in `holdout`). Send each check once and score all its pairs from it.
- Allowed files: `.dev/issues/1731/research/`, `tests/skills/test_issue_jev_forms*.py`, and this package. The folder `.dev/issues/1104/research/` and the raw data folder of that study (named in ./source.md, "Relevant files and systems") are read-only.
- Paid calls are run only by the coordinator. A task that needs one asks the coordinator with the exact command and waits for the answer. The executor never sends a request to Jev.
- Limits: at most 5 million Jev input tokens per form in the sample step and 40 million in all. No made-up issues, nothing above the real issue list, no retry loop, stop on HTTP 402 or a rate limit.
- No large-model call of any kind, and no GLM model anywhere. Only the saved rulings are used.
- Issue text, raw replies and per-issue scores stay in `.dev/issues/1731/research/data/`, which ignores itself in git. Only counts and totals go into tracked files.
- The Jev address and key are read from the environment variables `JEV_API_URL` and `JEV_API_KEY`. Neither value is printed, logged or written anywhere.
- Results on these pairs are tuning results, never proof of accuracy on new filings.
- Coordinator direction, 2026-12-24, which replaces the winner rule the issue was filed with (reason given: "Jev costs a few cents a filing, the larger model that reads Jev's list is the real cost"): "New rule, before anything is frozen: 1) a form must keep every protected issue; 2) a form whose total list over the 31 checks is longer than the present form's cannot win; 3) among the rest the shortest total list wins; 4) lists within 5 percent of each other count as equal, and then the fewest Jev tokens win. The same order picks which form goes from the sample to the full list (use the kept share of the sample), inside the token limits. The limit of a form is its lowest protected score minus 0.08, the movement you measured on protected issues, never below 0.05; it may be above 0.23."
Start sha: c7351e081356ef7c714f01f809171d35db8bc820
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t6-full.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t6-full.log
new file mode 100644
index 000000000..9d3b99123
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t6-full.log
@@ -0,0 +1,17 @@
+Task 6: the full-list step. Nothing sent, the present form stays.
+The sample step gave advance=[] and winner=A (t5-sample.log): every other form had a longer list than
+the present form, so no form goes to the full list and the full-list send was not run.
+Coordinator, 2026-12-24: "record Task 6 as 'nothing sent, the present form stays'".
+
+Full list, 31 checks and 43 pairs (form: targets kept, saved Overlap or Duplicate kept, median list,
+total list, Jev input tokens, summed screen seconds, limit, result):
+  A (present, saved figures): targets=42/43 marked=95/96 list_median=82 list_total=2531 tokens=21558442 seconds=50.9 limit=0.23 stays
+  B: not sent, so no full-list figures, limit or pass/fail (sample figures: t5-sample.log)
+  C: not sent, so no full-list figures, limit or pass/fail (sample figures: t5-sample.log)
+  D: not sent, so no full-list figures, limit or pass/fail (sample figures: t5-sample.log)
+  E: not sent, so no full-list figures, limit or pass/fail (sample figures: t5-sample.log)
+  F: not sent, so no full-list figures, limit or pass/fail (sample figures: t5-sample.log)
+
+Total spent Jev input tokens, all steps: 6596974 (limit 40000000).
+Requests logged for the full step: 0. Size lines for the full step: 0.
+Saved records that hold an issue outside their check's own issue list: 0.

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
