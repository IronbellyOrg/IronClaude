fb7658ea2ece6ce64ec80a4e761cbadb62e04b34
Review one task for spec compliance.

Task brief: ## Task 7: Name the filed follow-up issues and point the open decision at issue 996

Depends on: Task 6

In `docs/reference/complexity-evaluator-evaluation.md`:
- Part two introduction: the sentence "Everything below is a design. Nothing in it has been run, built or filed." keeps its meaning that nothing in part two has been run or built and that no live Jev call and no paid run happened, and no longer says "filed": add that the follow-up issues 991, 993, 994, 995 and 996 were filed on 2026-12-01.
- Section "### Follow-up issues, proposed as text only (none is filed)": rename the heading to "### Follow-up issues (filed)". Replace the sentence "Each is one issue per arm worth testing. Titles and the first lines are drafts for the owner to accept, change or drop." with one saying the issues were filed on 2026-12-01 and the numbers follow. Add the filed issue to each entry: entry 1 is issue 991, entry 2 is issue 993, entry 3 is issue 994, entry 4 is issue 995. In entry 1 replace "Needs: the framework's labelled set and the re-score of 5 items." so it no longer says the re-score is still needed. In entry 4 replace the last sentence ("One issue is proposed for both because they share the same inputs, and it is not worth filing before an earlier arm is kept.") with "Filed as one issue (995) because they share the same inputs; it does not start before an earlier arm is kept." After the list add one short paragraph: issue 996 moves the facts script into the package as the `superclaude complexity` command (candidate C of part one); it must not start before the owner confirms decision D2-c. Issue numbers are plain text.
- At the end of "### The decision that remains open (D2-c)", after "Until the owner answers, nothing here is wired into any caller.", add one sentence that issue 996 carries candidate C when the owner says yes.
- In both "### What this part did not check" lists (part one and part two) and in the "Status" paragraph near the top of the document, change only a line that is now untrue (for example a statement that nothing was filed); leave every other line.
Then run `git add docs/reference/complexity-evaluator-evaluation.md`.

Acceptance criteria (ids T7.ACk):
- T7.AC1: A search of the whole evaluation document for "filed", "none is filed", "proposed as text only", "not filed" and "nothing in it" finds no statement that is untrue after the edits, and the document names issues 991, 993, 994, 995 and 996 with the arm or purpose each carries (arm 0, arm 1, arm 2, arms 3a and 3b, the package move).
- T7.AC2: Part one still says that the owner decision D2-c is open and that nothing is wired into any caller.
- T7.AC3: `gh` is not called in this task; the numbers come from this task's text only.
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: fb7658ea2ece6ce64ec80a4e761cbadb62e04b34
Diff against the start snapshot: git diff fb7658ea2ece6ce64ec80a4e761cbadb62e04b34 -- docs/reference/complexity-evaluator-evaluation.md:
diff --git a/docs/reference/complexity-evaluator-evaluation.md b/docs/reference/complexity-evaluator-evaluation.md
index 5d564b58c..ed09e9729 100644
--- a/docs/reference/complexity-evaluator-evaluation.md
+++ b/docs/reference/complexity-evaluator-evaluation.md
@@ -2,7 +2,7 @@
 
 Issue 923 asks for one reusable way to score how complex a piece of work is. [complexity-framework.md](./complexity-framework.md) defines the factors, the area rule and the bands. This page answers the two questions that framework leaves open: where the evaluator that applies the framework should live (goal G2, part one), and how to test whether a model can score better than a script (goal G3, part two).
 
-**Status: an evaluation and a recommendation. Nothing is built or changed by it.** No live Jev call and no paid model run was made to write it, and nothing was posted to GitHub.
+**Status: an evaluation and a recommendation. Nothing is built or changed by it.** No live Jev call and no paid model run was made to write it, and nothing was posted to GitHub to write it. The follow-up issues named in part two were filed afterwards, on 2026-12-01.
 
 Issues read for part one, with read-only `gh issue view`: **520** (Centralized Review Panel, open) and **549** (Review-Panel Merged Efforts, open).
 
@@ -72,7 +72,7 @@ The owner answered decision D2 on issue 923 with `D2-c` on 2026-11-30: where the
   - No, B first: a skill is built first and carries a copy of the factor definitions.
   - No, A: the panel schema changes, which collides with issues 520 and 549.
 
-Until the owner answers, nothing here is wired into any caller.
+Until the owner answers, nothing here is wired into any caller. Issue 996 carries candidate C when the owner says yes.
 
 ### What this part did not check
 
@@ -84,7 +84,7 @@ Until the owner answers, nothing here is wired into any caller.
 
 Issues read for part two, with read-only `gh issue view`: **611** (Jev preflight step 2, open) and **346** (document review loops, closed). Issue 611 is the model for the structure: freeze the labels, fix the margin before the run, record every answer, then write the decision.
 
-**No live Jev call and no paid model run happened for this issue, and none may happen without Clay's go.** Everything below is a design. Nothing in it has been run, built or filed.
+**No live Jev call and no paid model run happened for this issue, and none may happen without Clay's go.** Everything below is a design. Nothing in it has been run or built, and no live Jev call and no paid run happened. The follow-up issues 991, 993, 994, 995 and 996 were filed on 2026-12-01.
 
 The owner's answer on issue 923 (decision D3, `D3-c`, 2026-11-30) fixes the order: scripts first as the baseline; a small model that gathers evidence, and Jev itself, are tested only after the scoring framework and a hand-labelled set exist, and each is kept only if it beats the scripts baseline on that set. Jev is used only if it is shown to work.
 
@@ -148,14 +148,16 @@ The arms run in this order: 0, 1, 2, then the combinations. An arm that is not a
 | The pass level of the precision gate, and whether to add fresh holdout items | 2, 3a, and the keep rule of every arm | See gates 2 and 5 |
 | A go for each arm | all | A go for one arm is not a go for the next |
 
-### Follow-up issues, proposed as text only (none is filed)
+### Follow-up issues (filed)
 
-Each is one issue per arm worth testing. Titles and the first lines are drafts for the owner to accept, change or drop.
+These issues were filed on 2026-12-01, one per arm worth testing; the issue number of each follows its entry.
 
-1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script facts into seven scores, run them on the labelled set of issue 923, and write the agreement next to the table of the framework document. Free to run, so it can start first. Done when: the baseline's agreement, miss sizes and run time are in the framework document and the rule file is hashed in the ledger. Needs: the framework's labelled set and the re-score of 5 items.
-2. **"Complexity evaluator: test a small model as evidence gatherer (arm 1)"** Run the fixed questions through the small model Clay names, on the fit items first and the holdout items once, and apply the keep rule. Blocked by 1 and by Clay's margin, budget and go.
-3. **"Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate"** Write the typed questions once, run them only with Clay's yes, key, budget and go, and read the result against the gate of the operations guide line 288. Blocked by 1, by 2 if arm 2 uses its evidence, and by the key on the gateway. No wiring into any consumer comes from this issue.
-4. **"Complexity evaluator: combinations (arms 3a and 3b)"** Only if arm 1 or arm 2 is kept. Two small runs (3a needs a kept arm 2, 3b needs arm 1 to compare with) and the person's reading of 5 explanations. One issue is proposed for both because they share the same inputs, and it is not worth filing before an earlier arm is kept.
+1. **"Complexity evaluator: build the scripts baseline (arm 0) and measure it on the labelled set"** Build the bucket rules that turn the script facts into seven scores, run them on the labelled set of issue 923, and write the agreement next to the table of the framework document. Free to run, so it can start first. Done when: the baseline's agreement, miss sizes and run time are in the framework document and the rule file is hashed in the ledger. Needs: the framework's labelled set; the re-scores it needed are done (see [complexity-rescore-evidence.md](./complexity-rescore-evidence.md)). Filed as issue 991.
+2. **"Complexity evaluator: test a small model as evidence gatherer (arm 1)"** Run the fixed questions through the small model Clay names, on the fit items first and the holdout items once, and apply the keep rule. Blocked by 1 and by Clay's margin, budget and go. Filed as issue 993.
+3. **"Complexity evaluator: test Jev on the typed factor questions (arm 2) against the precision gate"** Write the typed questions once, run them only with Clay's yes, key, budget and go, and read the result against the gate of the operations guide line 288. Blocked by 1, by 2 if arm 2 uses its evidence, and by the key on the gateway. No wiring into any consumer comes from this issue. Filed as issue 994.
+4. **"Complexity evaluator: combinations (arms 3a and 3b)"** Only if arm 1 or arm 2 is kept. Two small runs (3a needs a kept arm 2, 3b needs arm 1 to compare with) and the person's reading of 5 explanations. Filed as one issue (995) because they share the same inputs; it does not start before an earlier arm is kept.
+
+Issue 996 moves the facts script into the package as the `superclaude complexity` command (candidate C of part one). It must not start before the owner confirms decision D2-c.
 
 ### What this part did not check
 

Executor evidence log (read it): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t7-checks.log. Edited document: /home/coder/workspaces/worktrees/IronClaude/issue-923/docs/reference/complexity-evaluator-evaluation.md (read it whole for the search for untrue statements). The titles of the filed issues are the first lines of /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/991/description.md, 993, 994, 995 and 996 (same folder pattern).

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol changed (Markdown edits only).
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
