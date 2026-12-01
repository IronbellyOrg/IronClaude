c03fae53c78a01af25c96fa9fb08264ed17a0aa1
Review one task for spec compliance.

Task brief: ## Task 8: Add the README row and pass the repository gates

Depends on: Task 5, Task 7

In `docs/reference/README.md`, add one row for `complexity-rescore-evidence.md` next to the two existing complexity rows, in the same style (read them first; keep the table's column format); then run `git add docs/reference/README.md` and `git add .dev/tasks`. Then run the gates from the repository root: `make sync-dev` first (it writes only the gitignored `.claude/` mirrors, which are never staged), then `make verify-sync`, `make lint` and the tests. Fix only what this change caused.

Acceptance criteria (ids T8.ACk):
- T8.AC1: `docs/reference/README.md` lists `complexity-rescore-evidence.md` with a one-line description of the page, in the same format as the neighbouring rows.
- T8.AC2: `uv run pytest tests/complexity_facts tests/docs -q` passes; `make sync-dev` exits 0 and then `make verify-sync` exits 0; `make lint` passes.
- T8.AC3: The full `uv run pytest -q` shows no failure beyond the three known environment failures (two in `tests/cli/eval/test_claude_process_adapter.py` because ruff is not importable in the virtual environment, one in `tests/skills/test_issue_orca_worktree.py`); any failure is named with its test id, and none is in a path this change touches.
- T8.AC4: `git diff --name-only HEAD` lists only: `docs/reference/complexity-rescore-evidence.md`, `docs/reference/complexity-framework.md`, `docs/reference/complexity-evaluator-evaluation.md`, `docs/reference/README.md`, files under `.dev/issues/923/` and files under `.dev/tasks/`; nothing under `scripts/`, `tests/`, `src/` or `.claude/`. The untracked folders named in the Constraints are not listed and are not part of the criterion.
Global constraints: - Documents only. Do not change `scripts/complexity_facts.py`, anything under `tests/` or `src/`, the band cutoffs, the Labelled set table rows, the Bands table or the Consumers table. Do not change the claim rubric, the Complexity field logic, any issue template or any file of issues 721, 898, 899, 930 or 921. Do not post the tier rule for issue 921; it needs the owner's typed go.
- Never stage `.claude/` and never use `git add -f`. Running `make sync-dev` is allowed: it writes only the gitignored `.claude/` mirrors, which are not part of the change set. `.dev/tasks/` is always staged (`git add .dev/tasks`).
- Base for every diff: `HEAD` of this branch, which is 6cc2e8291258e25d6fce531a72137ee8a7b0002e (the branch was fast-forwarded to `origin/integration` and holds no commit of its own). The plan commits nothing, so `HEAD` stays the base. Source AC2, AC3, AC4, AC6 and AC7 name `origin/integration`; they are read as `HEAD` because that ref moves when other work merges (pull request 990 moved it while this work ran). A diff criterion in this plan is `git diff HEAD -- <file>` for the hunks of one document and `git diff --name-only HEAD` for the changed-file list.
- Python only through UV (`uv run pytest`, `uv run python`). Do not commit or push in this plan; the pull request is opened afterwards by `/sc:pr-submit --monitor 3`. A task stages the files it creates with `git add <path>` so that `git diff --name-only HEAD` lists them. Untracked folders made by other work (`.dev/issues/991`, `.dev/issues/993` to `.dev/issues/996`, `.dev/reflect/`) are outside every file-list criterion.
- No live Jev call, no paid run and no GitHub write in this plan; `gh` is not called.
- New text uses no em dashes and no en-dash ranges, and is plain English. Every number in new text equals the number in the local record it comes from: `.dev/issues/923/blind-rescore.md`, `.dev/issues/923/holdout-rescore.md` and `.dev/issues/923/breadth-fix.md`. Nothing is re-derived.
- A statement about the holdout scorer's model is limited to what the records show: the gateway proxy log shows `gpt-6.1-sol` served both holdout batches with no fallback line, and the log has no run id.
- Issue numbers are plain text (for example "issue 991"); never pass a link flag to any tool.
- Where a task quotes text of a document to replace, it finds the text by that quoted wording, not by a line number: line numbers move when another task edits the same document.
Start sha: c03fae53c78a01af25c96fa9fb08264ed17a0aa1
Diff against the start snapshot: git diff c03fae53c78a01af25c96fa9fb08264ed17a0aa1 -- docs/reference/README.md:
diff --git a/docs/reference/README.md b/docs/reference/README.md
index 7f183be5d..739b29115 100644
--- a/docs/reference/README.md
+++ b/docs/reference/README.md
@@ -20,3 +20,4 @@ This folder holds reference material: troubleshooting guides, diagnostic procedu
 | [model-aliases.md](./model-aliases.md) | How `opus`, `sonnet` and `haiku` map to ccsession tiers, and the allow-list of the model-alias policy test |
 | [complexity-framework.md](./complexity-framework.md) | How complexity is scored: seven factors from 0 to 3, the area rule, the bands, the labelled examples, the consumers and the tier rule for issue templates (a document only; nothing reads it yet) |
 | [complexity-evaluator-evaluation.md](./complexity-evaluator-evaluation.md) | Where the complexity evaluator should live (Review Panel, skill or script library) and how to compare a script baseline, a small model and Jev |
+| [complexity-rescore-evidence.md](./complexity-rescore-evidence.md) | The evidence of the blind re-scores of the complexity framework: 5 fit items by the same model family and all 12 holdout items by another model family, with the figures and the proxy-log lines |

Executor evidence logs (read them): /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-sync-dev.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-verify-sync.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-lint.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-pytest-targeted.log, /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-pytest-full.log (large; read its last 20 lines), /home/coder/workspaces/worktrees/IronClaude/issue-923/.dev/tasks/to-do/TASK-WF-planSourceR3Rev1-20261201-085401/artifacts/t8-checks.log. The three known environment failures named in the AC appear in the full log; no failure is in a path this change touches.

Codegraph context: index_state: fresh; checked_at: 2026-12-01T08:57:58Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-923; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-923. Call codegraph only when index_state: fresh, never to widen scope. Q2b: no symbol changed.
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
