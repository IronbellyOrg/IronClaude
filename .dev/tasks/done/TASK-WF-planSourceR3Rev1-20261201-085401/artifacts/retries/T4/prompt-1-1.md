149d853301e49dd33ea5e656b9b9388615033481
Review one task for spec compliance.

Task brief: ## Task 4: State in Bands that Simple is rarely reached and that the cutoffs wait for outcome-based labels

Depends on: Task 3

In `docs/reference/complexity-framework.md`, add one paragraph at the end of section "## Bands", after the paragraph that starts "The Trivial floor is the same condition" and before "## Labelled set". Plain words. It states, with these exact figures: in the Labelled set table 4 of 36 items compute as Simple (545, 404, 610 and 60), none as Trivial, 26 as Medium and 6 as Complex; 9 items are labelled Simple and 7 of them compute Medium (the "Reference band against computed band" counts of the Agreement section); in the re-score of the 12 holdout items by a scorer of another model family no item came out Simple (its lowest sum was 9) and all 3 holdout items labelled Simple (324, 387 and 573) came out Medium, as they did for the first scorer; the two scorers (different model families) gave the same band on 11 of the 12 holdout items, so the gap is between the labels and the text-based bands and not scoring noise; some Simple labels are defaults (the evidence "none reached") and some Complex labels reflect how big the work turned out to be, which the text did not show when the issue was filed. It then states that the cutoffs are not changed: they are refitted, on the fit items and checked on the holdout items as before, only when outcome-based labels exist (labels built from recorded outcome evidence by a rule agreed before scoring, not one agent's reading); until then a computed Medium is the usual result and says little. It links `./complexity-rescore-evidence.md`. Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria (ids T4.ACk):
- T4.AC1: The new paragraph sits between the Trivial-floor paragraph and the "## Labelled set" heading, and every figure in it equals the figure in the Agreement section of the same document or in `.dev/issues/923/holdout-rescore.md`.
- T4.AC2: `git diff HEAD -- docs/reference/complexity-framework.md` shows no change to the Bands table, the override line or the five steps of "How the cutoffs were set".
- T4.AC3: The paragraph contains no em dash and says in plain words that the cutoffs are not changed.
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: 149d853301e49dd33ea5e656b9b9388615033481
Diff against the start snapshot: git diff 149d853301e49dd33ea5e656b9b9388615033481 -- docs/reference/complexity-framework.md:
diff --git a/docs/reference/complexity-framework.md b/docs/reference/complexity-framework.md
index a53aea655..1bf544173 100644
--- a/docs/reference/complexity-framework.md
+++ b/docs/reference/complexity-framework.md
@@ -225,6 +225,8 @@ How the cutoffs were set, in this order:
 
 The Trivial floor is the same condition as the tier None below, so Trivial and None are one rule. No labelled item has a sum under 4, so the floor is not tested by any example, and the Consequence override changes no labelled item. Both are reasoned, not validated.
 
+Simple is rarely reached from the text, and the cutoffs wait for outcome-based labels. In the Labelled set table 4 of 36 items compute as Simple (545, 404, 610 and 60), none as Trivial, 26 as Medium and 6 as Complex. 9 items are labelled Simple, and 7 of them compute Medium (see "Reference band against computed band" in Agreement). In the re-score of the 12 holdout items by a scorer of another model family, no item came out Simple (its lowest sum was 9), and all 3 holdout items labelled Simple (324, 387 and 573) came out Medium, as they did for the first scorer. The two scorers, from different model families, gave the same band on 11 of the 12 holdout items, so the gap is between the labels and the bands computed from the text, and not scoring noise. Some Simple labels are defaults (the evidence "none reached" means no outcome criterion fired), and some Complex labels reflect how big the work turned out to be, which the text did not show when the issue was filed. The cutoffs are not changed here. They are refitted on the fit items, and checked on the holdout items as before, only when outcome-based labels exist: labels built from recorded outcome evidence by a rule agreed before scoring, not from one agent's reading. Until then a computed Medium is the usual result and says little. The evidence is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).
+
 ## Labelled set
 
 36 closed issues of this repository, 8 bugs, 9 features, 6 tasks, 7 decisions and 6 questions, picked from the closed issues for the five kinds. The kind follows the rule of the plan (see `artifacts/facts-notes.md`). `outcome` is `done` or `answered-no` (a decision or question closed as not planned, where the closure is the answer). The `evidence` column names the criterion that fixed the reference band; the full evidence of each row is in `artifacts/reference-bands.md`. The scores are the scorer's, unchanged.

Executor evidence logs (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t4-checks.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t4-pytest.log. Figures to check against: the Agreement section of /home/coder/workspaces/worktrees/IronClaude/issue-923/docs/reference/complexity-framework.md (the 'Reference band against computed band' table and the group table) and /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/holdout-rescore.md.

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol changed (Markdown edit only).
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
