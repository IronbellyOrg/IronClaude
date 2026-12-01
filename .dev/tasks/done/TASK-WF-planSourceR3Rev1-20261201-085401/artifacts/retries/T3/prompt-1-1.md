65c4d7fed631f52305f66e5b64ab872b4c6f75ac
Review one task for spec compliance.

Task brief: ## Task 3: Adopt the Breadth wording and note that the Labelled set was scored under the earlier wording

Depends on: Task 2

Edit `docs/reference/complexity-framework.md` in two places only.
- In section "### 2. Breadth", replace the single line that starts `Meaning: how many areas the work touches or must look at` with the block under the heading "Proposed text (exact replacement of that one line)" in `.dev/issues/923/breadth-fix.md` (the quoted block without the leading `> `, as one line, keeping `tests/` and `.dev/` in code formatting). The anchor table, the "Why" table and every other line of the section stay.
- In section "## Labelled set", insert one short paragraph (plain words) after the opening paragraph and before the table: the Breadth column of the table below was scored under the earlier wording of Breadth ("touches or must look at", with the first scorer counting the areas the text names), before the wording of section 2 was adopted; it has not been re-scored; a re-score of the 36 Breadth values by a scorer who sees the new wording, with the sums, computed bands, agreement figures and the cutoff fit that follow from them, waits for outcome-based labels (see "Bands"); the table and every figure derived from it are unchanged. Link `./complexity-rescore-evidence.md` once.
Then run `git add docs/reference/complexity-framework.md`.

Acceptance criteria (ids T3.ACk):
- T3.AC1: `git diff HEAD -- docs/reference/complexity-framework.md` shows, for this task, exactly one changed line in section 2 (the Meaning line, equal character for character to the "Proposed text" block of `.dev/issues/923/breadth-fix.md` without the leading `> `) and one added paragraph in "Labelled set"; no table row, anchor or score changes.
- T3.AC2: The new Meaning line still contains `tests/` and `.dev/` in code formatting, and the five illustrative-case Breadth values (1, 2, 1, 2, 1) still follow it.
- T3.AC3: `uv run pytest tests/complexity_facts -q` passes (the test that parses the Labelled set table is unaffected).
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: 65c4d7fed631f52305f66e5b64ab872b4c6f75ac
Diff against the start snapshot: git diff 65c4d7fed631f52305f66e5b64ab872b4c6f75ac -- docs/reference/complexity-framework.md:
diff --git a/docs/reference/complexity-framework.md b/docs/reference/complexity-framework.md
index 9d9872cb8..a53aea655 100644
--- a/docs/reference/complexity-framework.md
+++ b/docs/reference/complexity-framework.md
@@ -57,7 +57,7 @@ Meaning (from the claim rubric and issue 721): hours of active work, summed per
 
 ### 2. Breadth
 
-Meaning: how many areas the work touches or must look at, counted by the area rule below. Files under `tests/` and `.dev/`, and files at the repository root, never count.
+Meaning: how many areas the work changes, counted by the area rule below. For a bug, a feature or a task, an area counts when the work edits, adds, moves or deletes a file in it. For a decision or a question, an area counts when its files must be read or compared to reach the decision or the answer. An area that the text only mentions, or that a bug, feature or task only reads, does not count. Paths listed in the text are leads, not the count: write down the areas you counted and the step that puts the work in each. If the text names no path and you cannot tell which files change or are read, score the higher of the two nearest anchors. Files under `tests/` and `.dev/`, and files at the repository root, never count.
 
 | Score | Anchor |
 |---|---|
@@ -229,6 +229,8 @@ The Trivial floor is the same condition as the tier None below, so Trivial and N
 
 36 closed issues of this repository, 8 bugs, 9 features, 6 tasks, 7 decisions and 6 questions, picked from the closed issues for the five kinds. The kind follows the rule of the plan (see `artifacts/facts-notes.md`). `outcome` is `done` or `answered-no` (a decision or question closed as not planned, where the closure is the answer). The `evidence` column names the criterion that fixed the reference band; the full evidence of each row is in `artifacts/reference-bands.md`. The scores are the scorer's, unchanged.
 
+The Breadth column of the table below was scored under the earlier wording of Breadth ("touches or must look at", with the first scorer counting the areas the text names), before the wording of section 2 was adopted. It has not been re-scored. A re-score of the 36 Breadth values by a scorer who sees the new wording, with the sums, computed bands, agreement figures and cutoff fit that follow from them, waits for outcome-based labels (see "Bands"). The table and every figure derived from it are unchanged. The evidence of the re-scores that were run is in [complexity-rescore-evidence.md](./complexity-rescore-evidence.md).
+
 | item | kind | outcome | Size | Breadth | Unknowns | Consequence | Coupling | Authority | Options | sum | computed band | reference band | split | evidence |
 |---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
 | 545 | bug | done | 1 | 3 | 0 | 0 | 1 | 0 | 0 | 5 | Simple | Simple | fit | none reached |

Executor evidence logs (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t3-checks.log (Meaning line equals the Proposed text of /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/breadth-fix.md line 27 without the leading '> '), /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t3-pytest.log (uv run pytest tests/complexity_facts -q).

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
