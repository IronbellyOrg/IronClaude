fd52d590097eef10acbcde5fa0a2632710622f73
Review one task for spec compliance.

Task brief: ## Task 5: One check first, then the whole sample step

Depends on: Task 4

Ask the coordinator to run `send --step sample --forms BCDEF --first 1`. From its reported tokens, project the rest of the sample step and the full list for each form and record the projection. Only then ask for `send --step sample --forms BCDEF`. A form whose projection passes 5 million in the sample step is left out and the reason recorded. Then run `score`, which names the one or two forms that go to the full list.

Decision the one check can change: which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million.

Covers: REQ-1731001

Acceptance criteria:

- `./artifacts/t5-sample.log` holds the one-check measured tokens, the projection, and per form the five measures, its limit, and pass or fail, with counts and totals only.
- `research/sizes.jsonl` has a line before each send, and no form passed 5 million tokens.
- If a send stopped on a refusal, the log says which status and the task is reported blocked; the executor starts no rerun.

AC ids: T5.AC1 = bullet 1; T5.AC2 = bullet 2; T5.AC3 = bullet 3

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
Start sha: fd52d590097eef10acbcde5fa0a2632710622f73
Diff against the start snapshot: 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log
new file mode 100644
index 000000000..c327dbc7a
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log
@@ -0,0 +1,49 @@
+Task 5: the sample step, sent by the coordinator on 2026-12-24 (coordinator: no stop).
+freeze.json sha256: 803bf16a790fb8060d73c3f6f8d8167f05e82342b32e8fe4267ce10edfb9e9d0
+
+Sizes written before each send (research/sizes.jsonl):
+  step=sample forms=BCDEF checks=1 requests=12 estimated_tokens=214133
+  decision: which forms are worth sampling, and whether one or two forms can fit on the full list inside 40 million tokens
+  step=sample forms=BCDEF checks=30 requests=396 estimated_tokens=6709460
+  decision: which one or two forms go to the full list
+
+One-check run: measured tokens of that check, and the projection from it alone
+(worked out afterwards from the saved record of that check with the frozen project()):
+  form B: measured=39996 projected_sample=1293641 projected_full=10820557
+  form C: measured=33896 projected_sample=1096341 projected_full=9170257
+  form D: measured=49848 projected_sample=1619910 projected_full=13471056
+  form E: measured=42480 projected_sample=1373984 projected_full=11492581
+  form F: measured=37251 projected_sample=1204856 projected_full=10077922
+  No form's projected sample passed 5000000, so all five were sampled.
+  Order missed: the task asked for this projection to be recorded before the second send
+  was asked for. It was recorded after it. The second send followed step 2 of
+  research/RUNBOOK.md; this session asked only for the one-check send. The miss could not
+  have changed which forms were sent: the highest projected sample is 1619910.
+
+Spent by form, as logged (reported input tokens):
+  form B: sample=1308775 (limit 5000000)
+  form C: sample=1110932 (limit 5000000)
+  form D: sample=1578896 (limit 5000000)
+  form E: sample=1378381 (limit 5000000)
+  form F: sample=1219990 (limit 5000000)
+  all: 6596974 (limit 40000000)
+  every one of the 31 checks of B, C, D, E and F is saved; no refused or stopped send was reported.
+
+score output:
+  pairs=43 checks=31 targets_protected=42/43 withheld_lines=0
+  sample A: checks=31 targets=42/43 marked=95/96 list_median=12 list_total=412 tokens=21558442 seconds=50.9 limit=0.23 pass
+  sample B: checks=31 targets=43/43 marked=96/96 list_median=34 list_total=1101 tokens=1308775 seconds=7.2 limit=0.10 pass
+  sample C: checks=31 targets=43/43 marked=96/96 list_median=47 list_total=1394 tokens=1110932 seconds=7.5 limit=0.08 pass
+  sample D: checks=31 targets=43/43 marked=96/96 list_median=23 list_total=747 tokens=1578896 seconds=13.6 limit=0.13 pass
+  sample E: checks=31 targets=43/43 marked=96/96 list_median=51 list_total=1515 tokens=1378381 seconds=8.0 limit=0.08 pass
+  sample F: checks=31 targets=43/43 marked=96/96 list_median=23 list_total=771 tokens=1219990 seconds=6.9 limit=0.19 pass
+  full A: checks=31 targets=42/43 marked=95/96 list_median=82 list_total=2531 tokens=21558442 seconds=50.9 limit=0.23 pass
+  projected B: sample=1308775 full=10956688
+  projected C: sample=1110932 full=9300994
+  projected D: sample=1578896 full=13098626
+  projected E: sample=1378381 full=11531297
+  projected F: sample=1219990 full=10214053
+  order=[]
+  advance=[]
+  winner=A
+  spent=6596974

Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log
index 607c7ed46..c327dbc7a 100644
--- a/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log
+++ b/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log
@@ -15,6 +15,10 @@ One-check run: measured tokens of that check, and the projection from it alone
   form E: measured=42480 projected_sample=1373984 projected_full=11492581
   form F: measured=37251 projected_sample=1204856 projected_full=10077922
   No form's projected sample passed 5000000, so all five were sampled.
+  Order missed: the task asked for this projection to be recorded before the second send
+  was asked for. It was recorded after it. The second send followed step 2 of
+  research/RUNBOOK.md; this session asked only for the one-check send. The miss could not
+  have changed which forms were sent: the highest projected sample is 1619910.
 
 Spent by form, as logged (reported input tokens):
   form B: sample=1308775 (limit 5000000)

Earlier blocking findings of this start (empty on the first review): 
F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-issueSummary-20261224-032925/artifacts/t5-sample.log:10 anchor="record the projection. Only then ask for `send --step sample --forms BCDEF`" chk=n,n,n,y family=projection-order fix=add to the log that the projection was to be recorded before the second send, that this was not done, and that it could not have changed which forms were sent. covers="record the projection. Only then ask" first=A1 origin=new: the log says the projection was worked out afterwards, so the required order was not followed; the sends cannot be undone and no number or decision changes.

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
