c499d25a49f965c505d5261a95f9991fa242ce23
Review one task for spec compliance.

Task brief: ## Task 5: Update the Agreement bullet and add the Lite sentence to the tier rule

Depends on: Task 4

In `docs/reference/complexity-framework.md`:
- In section "## Agreement", under "What this says, plainly", replace the last bullet (the one that starts "**Clay or a reviewer must re-score 5 items**") with one bullet saying the re-score was done, with these figures: 5 fit items re-scored blind by the same model family, all 5 within one band of the table; all 12 holdout items re-scored by a scorer of another model family, all 12 within one band of both the script band and the label, equal to the script band on 11 of 12, equal to the label on 7 of 12 (the table's own holdout agreement is 6 of 12), factor values equal on 58 of 84; Unknowns and Breadth are the factors that differ most between scorers; the labels are still one agent's. Link `./complexity-rescore-evidence.md`. Leave every other bullet unchanged.
- In section "## Tier rule for issue 921 (ready to post, NOT posted)", in the paragraph that starts "Checked on the five illustrative cases above", add one sentence at its end: for the same reason as in "Bands" (Simple is rarely reached from the text until the cutoffs are refitted), Lite, the tier that follows the Simple band, is rarely reached too. Link to the Bands section with `#bands`. Do not change the tier table.
Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria (ids T5.ACk):
- T5.AC1: The Agreement section has no sentence asking Clay or a reviewer to re-score 5 items, and the new bullet's figures equal those of `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/blind-rescore.md`.
- T5.AC2: `git diff HEAD -- docs/reference/complexity-framework.md` across Tasks 3 to 5 shows only the five edits of those tasks (the Bands and Labelled set insertions may show as one hunk), with no change to any table, and the "NOT posted" marker of the tier rule heading is intact.
- T5.AC3: No text of issue 921 is posted anywhere: `gh` is not called in this task.
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: c499d25a49f965c505d5261a95f9991fa242ce23
Diff against the start snapshot: git diff c499d25a49f965c505d5261a95f9991fa242ce23 -- docs/reference/complexity-framework.md:
diff --git a/docs/reference/complexity-framework.md b/docs/reference/complexity-framework.md
index 1bf544173..ed62e2fcf 100644
--- a/docs/reference/complexity-framework.md
+++ b/docs/reference/complexity-framework.md
@@ -336,7 +336,7 @@ What this says, plainly:
 - Bodies may have been edited after filing. 8 of the 36 were (517, 780, 607, 523, 323, 571, 574, 575); the scorer saw the present-day body, which can already hold the outcome. Agreement for these items is reported on its own line in the table above.
 - The referenced issues feed both sides: the reference-band writer listed them as part of the evidence (for the items without a pull request they are part of what the band rests on), and the scorer used them for Coupling. No band criterion counts them, but both sides saw them, so the bands and the scores are not fully independent.
 - Every field is a present-day value read when this was built. None is reconstructed filing-time evidence.
-- **Clay or a reviewer must re-score 5 items** (blind, from the issue text and the factor definitions only) and check that their scores and bands fall within one band of the table. Until that is done the table is one agent's work.
+- **The re-score was done.** 5 fit items were re-scored blind by a scorer of the same model family, and all 5 are within one band of the table. All 12 holdout items were re-scored by a scorer of another model family: all 12 are within one band of both the script band and the label, equal to the script band on 11 of 12, equal to the label on 7 of 12 (the table's own holdout agreement is 6 of 12), and equal on 58 of 84 factor values. Unknowns and Breadth are the factors that differ most between scorers. The labels are still one agent's reading. The evidence is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).
 
 ## Consumers
 
@@ -366,7 +366,7 @@ Score each decision on its own with the seven factors. The tier of an issue is t
 | Standard | Sum 14 or less, and Consequence 2 or less, and Authority 2 or less, and not (Options 3 and Unknowns 2 or more) | A table row per decision with the pick and the reason |
 | Full | Any other scores: sum 15 or more, or Consequence 3, or Authority 3, or Options 3 with Unknowns 2 or more | The decision needs its own card with options, evidence and a risk line |
 
-Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Standard (sum 7, above the Lite cutoff of 6), and the feature and the decision are Standard (sum 12 each, Authority 2). The sum cutoffs are the Bands cutoffs: None is the Trivial band, Lite is Simple (sum 6 or less) and Standard is Medium (sum 7 to 14); the Bands section says how they were fitted and how weak the fit is, so they are provisional. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide.
+Checked on the five illustrative cases above: the bug is None (sum 2), the task is Lite (sum 3 but Consequence 1), the question is Standard (sum 7, above the Lite cutoff of 6), and the feature and the decision are Standard (sum 12 each, Authority 2). The sum cutoffs are the Bands cutoffs: None is the Trivial band, Lite is Simple (sum 6 or less) and Standard is Medium (sum 7 to 14); the Bands section says how they were fitted and how weak the fit is, so they are provisional. The conditions on single factors (Consequence, Authority, Options with Unknowns) are overrides that a low sum cannot hide. For the same reason as in [Bands](#bands) (Simple is rarely reached from the text until the cutoffs are refitted), Lite, the tier that follows the Simple band, is rarely reached too.
 
 ## Nothing is wired in yet
 

Executor evidence logs (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t5-checks.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t5-pytest.log. Figures to check against: /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/holdout-rescore.md and /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/blind-rescore.md. The AC about 'git diff HEAD across Tasks 3 to 5' is evidenced by t5-checks.log (the reviewer has no git tool); the earlier tasks' hunks are the Meaning line (section 2), the Labelled set paragraph and the Bands paragraph.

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
