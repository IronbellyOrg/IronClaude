c2bc95f70da484418fba80541863a7dfc3a3fc34
Review one task for spec compliance.

Task brief: ## Task 2: Write the evidence page docs/reference/complexity-rescore-evidence.md

Depends on: Task 1

Create `docs/reference/complexity-rescore-evidence.md`, in the style of the two existing pages `docs/reference/complexity-framework.md` and `docs/reference/complexity-evaluator-evaluation.md` (a title, an opening paragraph with a status line, plain headings, tables). It carries, in repository-facing form, the content of `.dev/issues/923/blind-rescore.md` and `.dev/issues/923/holdout-rescore.md` (read both in full; their wording is the source; do not add a claim they do not make and do not change a figure). Sections, in this order:
- What was run: the three runs (5 fit items by a scorer of the same model family as the first scorer; 12 holdout items in two batches by a scorer of another model family, `gpt-6.1-sol`), the fixed rule that chose the holdout items (batch 1 the 5 lowest-numbered, batch 2 the other 7), what the scorers saw (the framework text cut off before "Bands", the item fields, no cutoffs, labels, reference bands or earlier scores), that bands were computed afterwards with `band()` from `scripts/complexity_facts.py`, that blindness is an instruction and not enforced, and the hashes of the inputs. Say that the raw inputs, scores, comparison scripts and proxy lines are in `.dev/issues/923/rescore/` and give the two commands that reproduce the figures the scripts print (`uv run python .dev/issues/923/rescore/compare.py` and `uv run python .dev/issues/923/rescore/compare-all12.py`, from the repository root); say that the Trivial-as-Simple blind figures and the 17-item per-factor counts are not printed by those scripts and are taken from the two records. Refer to that folder as code-formatted paths, not as links.
- Blind re-score of 5 fit items (545, 463, 703, 826, 323): items and why those, the scores table (blind against first scorer), the bands table, agreement (blind equals script band on 4 of 5 strictly and 5 of 5 counting a computed Trivial as Simple; equals the label on 2 of 5 strictly and 3 of 5 counting Trivial as Simple; all 5 within one band; factor values equal on 27 of 35 and within 1 on 34 of 35), and what it means (the points of `blind-rescore.md`, "What it means for the bands"). Add one sentence that the later holdout run showed that "Breadth is the least stable factor" is too strong: Unknowns also differs.
- Holdout re-score by another model family: which model served it (the proxy log reading of `holdout-rescore.md`, with both blocks of proxy lines printed in full, 20 lines and 25 lines, and the limits of that evidence), batch 1 (290, 320, 324, 375, 387) scores and bands, batch 2 (438, 551, 571, 573, 607, 610, 926) scores and bands, with the Breadth notes of each batch.
- Totals for all 12 holdout items: the agreement table (new band against script band 11 of 12; against the label 7 of 12; script band against label 6 of 12; factor values equal 58 of 84, within 1 80 of 84), the by-reference-band table, the sorted new sums, the per-factor difference table, and the 17-item figures (Unknowns differed on 8, Breadth on 7, Authority on 6, Options on 5, Consequence on 3, Coupling on 3, Size on 2).
- What it means: the six points of the "What it means" section of `holdout-rescore.md`, with the same figures.
- The Breadth wording: two sentences that the reading difference (areas named in the text against areas the work edits) is why the framework now carries the Breadth wording of `.dev/issues/923/breadth-fix.md`, which has not been applied to the Labelled set table (see the framework document).
- What was not checked: the lists of both records, merged without losing an item.
Link the framework and the evaluation document with relative links (`./complexity-framework.md`, `./complexity-evaluator-evaluation.md`). Do not edit the framework or the evaluation document in this task. Then run `git add docs/reference/complexity-rescore-evidence.md`.

Acceptance criteria (ids T2.ACk):
- T2.AC1: `docs/reference/complexity-rescore-evidence.md` exists with the seven sections above in that order, and contains both proxy-line blocks (20 and 25 lines, identical to `proxy-lines-a.txt` and `proxy-lines-b.txt`).
- T2.AC2: Spot-check figures equal the records: 5 of 5 within one band (blind run); 11 of 12 equal to the script band; 7 of 12 equal to the label; 6 of 12 for the script band against the label; 58 of 84 equal and 80 of 84 within one; per reference band Simple 0 of 3, Medium 5 of 5, Complex 2 of 4; all 12 new sums sorted 9, 10, 10, 10, 11, 11, 12, 13, 13, 13, 15, 18.
- T2.AC3: The page contains no em dash, no en-dash range and no claim about the scorer model beyond "served by `gpt-6.1-sol` per the proxy log, no fallback line, no run id in the log".
- T2.AC4: The page names the folder `.dev/issues/923/rescore/` and both commands, and says which figures those scripts print and which come from the records; the figures the scripts print equal the figures the page quotes for them (the lines named in Task 1's criteria).
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: c2bc95f70da484418fba80541863a7dfc3a3fc34
Diff against the start snapshot: Changed since start (c2bc95f70da484418fba80541863a7dfc3a3fc34):
 .../progress.md                                    |   4 -
 .../return-contract.yaml                           |  18 --
 .../source.md                                      |  66 ------
 docs/reference/complexity-rescore-evidence.md      | 264 +++++++++++++++++++++
 136 files changed, 264 insertions(+), 5469 deletions(-)

The task created one file, staged; read it in full: /home/coder/workspaces/worktrees/IronClaude/issue-923/docs/reference/complexity-rescore-evidence.md (264 lines). Section list:
7:## What was run
37:## Blind re-score of 5 fit items (545, 463, 703, 826, 323)
84:## Holdout re-score by another model family
203:## Totals for all 12 holdout items
239:## What it means
248:## The Breadth wording
252:## What was not checked

Sources the page copies from (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/blind-rescore.md and /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/holdout-rescore.md. Files kept by Task 1: /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/issues/923/rescore/ (proxy-lines-a.txt, proxy-lines-b.txt).
Executor evidence logs (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-compare.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t1-compare-all12.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t2-checks.log (proxy-block identity, dash count, figure counts), /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t2-sections.log.

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol changed (new Markdown page).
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
