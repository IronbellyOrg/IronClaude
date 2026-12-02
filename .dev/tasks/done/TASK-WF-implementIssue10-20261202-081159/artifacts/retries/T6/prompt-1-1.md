2bfc3e17693ccf786d27b412b3d8e25ce30720f9
Review one task for spec compliance.

Task brief: ## Task 6: Write the pull request evidence file

Depends on: Task 3, Task 5

Write `./artifacts/pr-evidence.md` in this package. It is the source of the pull request description and of the coordinator's final comment; it holds only facts from commands run in this task.

- Contract locations: for each of the three contracts (changed-surface review, held-count line, changed-hunk fix map), the file, section and exact quoted line in the source prompt copy, the plugin prompt copy, and the two spec-panel command copies (bullet 5 for surface and held count, bullet 6 for the fix map), each found with Grep and Read now.
- Gate run, in this order, with `git rev-parse origin/integration` printed first: `make sync-dev`, `make verify-sync`, `make lint`, `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q`, and `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` (minimum 38). Each line carries its exit code and the pass, skip and fail counts. Note that pull requests 953 and 951 were open when checked (`gh pr view <n> --repo IronbellyOrg/IronClaude --json state`), and re-run the gate if either has merged.
- Scope evidence: `git status --short` and `git diff --stat origin/integration` showing only the allowed files and this package, the changed-line total against the 400-line estimate, and a statement that nothing under `.claude/` is staged.
- The plugin prompt copy addition and the reason for it (byte-equality test), and either "no production edit needed" or the exact production edit the no-fourth-review proof would need.

Acceptance criteria:
- `./artifacts/pr-evidence.md` exists, names the integration commit SHA, and shows exit code 0 for every gate command, or states each failing command with its output and marks the evidence as failed.
- Every quoted contract line in the file was copied from a file read in this task, in all four files named above.
- The changed-line total of the allowed files is stated as a number, with the diff command that produced it.

AC ids:
T6.AC1: `./artifacts/pr-evidence.md` exists, names the integration commit SHA, and shows exit code 0 for every gate command, or states each failing command with its output and marks the evidence as failed.
T6.AC2: Every quoted contract line in the file was copied from a file read in this task, in all four files named above.
T6.AC3: The changed-line total of the allowed files is stated as a number, with the diff command that produced it.
Global constraints: ## Constraints

- Do exactly what the accuracy check in `.dev/issues/1003/accuracy-check.md` says remains: the shared prompt file and the one loop test. Do not redo the command-file fold of pull request 1048: leave `src/superclaude/commands/spec-panel.md` and `plugins/superclaude/commands/spec-panel.md` unchanged.
- Allowed files: `src/superclaude/rules/prompts/document_review_loop_prompts.md`, its tracked byte copy `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`, the new `tests/review/test_review_loop_end_to_end.py`, the existing `tests/skills/test_spec_panel_review_loop.py`, and this package. The plugin prompt copy is not on the issue's allowed list; it is included because `tests/skills/test_review_brief_placement.py` (`test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it`) requires it to be byte-equal to the source copy, so editing only the source copy breaks that test. Record this addition in the evidence file of Task 6.
- Prose only for the prompt file: keep the cap (2 fix cycles, 3 reviews), the grading rules, the findings-v1 and fixmap-v1 formats and the review-panel paragraph as they are. Port nothing from stoprule or the archived diffgate program.
- Do not change the review engine (`src/superclaude/cli/review/`), the reflect contract 1.9.0 stable fields, the tier file or the panel templates. If the no-fourth-review proof needs a production edit outside the allowed files, stop that task, write the need into the evidence file of Task 6 for the pull request body, and do not widen the scope.
- A brief inside the prompt file is a single quoted line that may hold no double quote character (`tests/skills/test_review_prompt_overrides.py` matches it with the pattern `- <label>: "([^"]+)"`), and it may not use quota, any-severity-FAIL, assume-defects or apply-all wording.
- The prompt file may not contain the text `src/superclaude` (`tests/review/test_review_rules_text.py`).
- Never stage anything under `.claude/`; `make sync-dev` output there is not a deliverable.
- Run Python through `uv run`. Changed-line budget for the whole change: under 400 lines (an estimate to check in Task 6, not a verified size).
Start sha: 2bfc3e17693ccf786d27b412b3d8e25ce30720f9
Diff against the start snapshot: 

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/pr-evidence.md (full contents) ---
# Pull request evidence for issue 1003 (RP-6)

Every fact below comes from a command run in Task 6 of the plan. The raw output is in `./t6-gate.log` and `./t6-facts.log` (both in this folder); line numbers in brackets point into those logs.

## 1. Gate run (G-A), in the plan's order

Tested commit `14e9b2b2b` (the branch head before this evidence file); `origin/integration` is `213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56` and is an ancestor of that commit (`./t6-gate.log:2-4`). The run started 2026-12-02T13:22:42Z and ended 13:23:42Z.

| Command | Exit code | Result | Log |
|---|---|---|---|
| `make sync-dev` | 0 | synced; writes only the gitignored `.claude/` copy | `./t6-gate.log:5-8` |
| `make verify-sync` | 0 | "All components in sync." | `./t6-gate.log:9-12` |
| `make lint` | 0 | "All checks passed!" | `./t6-gate.log:13-16` |
| `uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q` | 0 | 1330 passed, 1 skipped, 5 warnings in 54.52s | `./t6-gate.log:17-20` |
| `grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py` | 0 | 38 (minimum 38) | `./t6-gate.log:21-22` |

The plan's RP-4 section 7.2 recorded 1326 passed, 1 skipped and 38 on the same integration commit. This run adds 4 passing cases: the 2 parametrized cases of the new static test (`tests/skills/test_spec_panel_review_loop.py`) and the 2 tests of `tests/review/test_review_loop_end_to_end.py`. No earlier case fails.

Pull requests 953 and 951 were both still OPEN with `mergedAt` null when checked (`./t6-facts.log:36-37`), so no re-run for a merge of either is due.

## 2. Where the three contracts are (read with `grep -n -o` in this task)

Fragments are verbatim from the files; line numbers are the file lines.

| Contract | File | Line | Quoted text |
|---|---|---|---|
| Changed-surface review | `src/superclaude/rules/prompts/document_review_loop_prompts.md` | 46 | the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings |
| Changed-surface review | `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` | 46 | the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings |
| Changed-surface review | `src/superclaude/commands/spec-panel.md` (bullet 5) | 262 | the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings |
| Changed-surface review | `plugins/superclaude/commands/spec-panel.md` (bullet 5) | 260 | the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings |
| Held-count line | `src/superclaude/rules/prompts/document_review_loop_prompts.md` | 46 | `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0) |
| Held-count line | `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` | 46 | the same sentence as the line above |
| Held-count line | `src/superclaude/commands/spec-panel.md` (bullet 5) | 262 | ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0) |
| Held-count line | `plugins/superclaude/commands/spec-panel.md` (bullet 5) | 260 | the same sentence as the line above |
| Changed-hunk fix map | `src/superclaude/rules/prompts/document_review_loop_prompts.md` (Revise brief) | 54 | name the changed hunk you edited inside the reason of that id's line |
| Changed-hunk fix map | `src/superclaude/rules/prompts/document_review_loop_prompts.md` (Fix map paragraph) | 67 | An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>` |
| Changed-hunk fix map | `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` (Revise brief and Fix map paragraph) | 54 and 67 | the same two sentences as the two lines above |
| Changed-hunk fix map | `src/superclaude/commands/spec-panel.md` (bullet 6) | 263 | names, for each blocking finding id it applied, the changed hunk it edited; and `declined <id>` with a reason for each it did not apply |
| Changed-hunk fix map | `plugins/superclaude/commands/spec-panel.md` (bullet 6) | 261 | the same two fragments as the line above |

Log lines: surface `./t6-facts.log:4-10`; held count in the prompt files `./t6-facts.log:13-15` and in the command files `./t6-facts.log:58-62`; fix map `./t6-facts.log:20-34`.

The two command files were already changed by pull request 1048 and are not changed here (`./t6-facts.log:57`: 0 changed-file lines against integration).

## 3. Scope

- Changed-line total of the four delivery files against `origin/integration`: **267** (259 added, 8 deleted), well under the plan's estimate of 400. Command: `git diff --numstat origin/integration -- <the four files>` (`./t6-facts.log:40-45`):
  - `src/superclaude/rules/prompts/document_review_loop_prompts.md`: 5 added, 4 deleted;
  - `plugins/superclaude/rules/prompts/document_review_loop_prompts.md`: 5 added, 4 deleted;
  - `tests/review/test_review_loop_end_to_end.py`: 221 added (new file);
  - `tests/skills/test_spec_panel_review_loop.py`: 28 added.
- Every file this branch changes against integration is in one of three places: those four files, the task package `.dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/` (23 files) and the reflect run `.dev/reflect/pre-TASK-WF-implementIssue10-20261202081631/` (30 files). No other path (`./t6-facts.log:46-54`).
- Tracked files under the `.claude` folder changed against integration: 0; files staged when the check ran: 0 (`./t6-facts.log:55-56`). `make sync-dev` wrote only the gitignored copy.
- Unchanged: the review engine, the reflect code and the reflect skill (`./t6-facts.log:57`: 0), and the two skill files read by the workflow-path test.
- **Plugin prompt copy.** `plugins/superclaude/rules/prompts/document_review_loop_prompts.md` is not on the issue's allowed-files list. It is edited because `tests/skills/test_review_brief_placement.py::test_plugin_bundles_the_rules_file_and_the_gate_falls_back_to_it` requires it to be byte-equal to the source copy (it failed after Task 1, as the plan expected, and passes after Task 3; `./t3-checks.log:6` shows 102 passed). The coordinator's launch message for this implement run also told the agent to include the plugin mirror.
- **Production edit.** None was needed for the "no fourth review" proof: the count is made at the caller boundary of `review ledger verdict` with stub reports, and `git diff` of the review engine is empty. The test proves the script contract (exit codes 10, 10, 11 obeyed by the test's own coordinator), not that a model coordinator obeys escalation; its docstring says so.

## 4. Process deviations (kept in the open)

- The Q0 start pins and per-task review prompts are saved in `./retries/`. Reviewers for T1 returned two AC marks without a `path:line`; the run continued and `./process-notes.md` records why and what the evidence tokens rest on.
- Codegraph was `stale` for the whole run (`./codegraph.md`); every lookup used Grep and Read.

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t6-facts.log (full contents) ---
# T6 facts (task-owned evidence), read now with grep -n -o
## Contract 1: changed-surface review
src/superclaude/rules/prompts/document_review_loop_prompts.md | surface
    line 46:the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings
plugins/superclaude/rules/prompts/document_review_loop_prompts.md | surface
    line 46:the hunks changed against BASELINE (ignoring whitespace-only changes) plus the prior blocking findings
src/superclaude/commands/spec-panel.md | surface
    line 262:the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings
plugins/superclaude/commands/spec-panel.md | surface
    line 260:the hunks changed against the baseline (ignoring whitespace-only changes) plus the prior blocking findings
## Contract 2: held-count line
src/superclaude/rules/prompts/document_review_loop_prompts.md | held count
    line 46:`scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0)
plugins/superclaude/rules/prompts/document_review_loop_prompts.md | held count
    line 46:`scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn`, where `<N>` counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0)
src/superclaude/commands/spec-panel.md | held count
plugins/superclaude/commands/spec-panel.md | held count
## Contract 3: changed-hunk fix map
src/superclaude/rules/prompts/document_review_loop_prompts.md | revise brief
    line 54:name the changed hunk you edited inside the reason of that id's line
src/superclaude/rules/prompts/document_review_loop_prompts.md | fix map paragraph
    line 67:An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>`
plugins/superclaude/rules/prompts/document_review_loop_prompts.md | revise brief
    line 54:name the changed hunk you edited inside the reason of that id's line
plugins/superclaude/rules/prompts/document_review_loop_prompts.md | fix map paragraph
    line 67:An applied line's one-sentence reason names the changed hunk the reviser edited; a rejected line's reason starts with `declined <id>`
src/superclaude/commands/spec-panel.md | bullet 6
    line 263:names, for each blocking finding id it applied, the changed hunk it edited
src/superclaude/commands/spec-panel.md | bullet 6 declined
    line 263:`declined <id>` with a reason for each it did not apply
plugins/superclaude/commands/spec-panel.md | bullet 6
    line 261:names, for each blocking finding id it applied, the changed hunk it edited
plugins/superclaude/commands/spec-panel.md | bullet 6 declined
    line 261:`declined <id>` with a reason for each it did not apply
## Pull requests 953 and 951 (re-check of the plan's open-PR note)
PR 953: state=OPEN mergedAt=null
PR 951: state=OPEN mergedAt=null
## Scope
origin/integration = 213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56
$ git diff --numstat origin/integration -- (the allowed delivery files)
5	4	plugins/superclaude/rules/prompts/document_review_loop_prompts.md
5	4	src/superclaude/rules/prompts/document_review_loop_prompts.md
221	0	tests/review/test_review_loop_end_to_end.py
28	0	tests/skills/test_spec_panel_review_loop.py
added 259, deleted 8, changed-line total 267 (the plan estimate was under 400)
$ git diff --name-only origin/integration, listed (every file this branch changes against integration)
     30 .dev/reflect/pre-TASK-WF-implementIssue10-20261202081631/...
     23 .dev/tasks/to-do/...
      1 plugins/superclaude/rules/prompts/document_review_loop_prompts.md
      1 src/superclaude/rules/prompts/document_review_loop_prompts.md
      1 tests/review/test_review_loop_end_to_end.py
      1 tests/skills/test_spec_panel_review_loop.py
$ files of that diff outside the allowed list and outside the package folder, the reflect folder and the claim folder
(end of that list)
tracked files under the .claude folder changed against integration: 0
files staged right now: 0
review engine unchanged: 0 changed-file lines (0 means unchanged); command files of PR 1048 unchanged: 0
## Contract 2, command files (second read: the wording differs from the prompt files)
src/superclaude/commands/spec-panel.md | held count
    line 262:ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0)
plugins/superclaude/commands/spec-panel.md | held count
    line 260:ends `verdict: PASS` with the coverage line `scoped PASS: changed lines + prior blockers`, extended by `; <N> critical or major finding(s) deferred, demoted or withdrawn` where <N> counts the critical or major findings deferred, demoted or withdrawn in this review (zero is written as 0)

--- new untracked file .dev/tasks/to-do/TASK-WF-implementIssue10-20261202-081159/artifacts/t6-gate.log (full contents) ---
# T6 gate run (G-A) started 2026-12-02T13:22:42Z
origin/integration = 213dea05479e29f0ad3b5cb37dc5dabaf8ab8a56
HEAD = 14e9b2b2bc4be1ece1fd72a5a54b5d6b8a8a7ae2
integration is an ancestor of HEAD: yes
$ make sync-dev
exit 0
   Hooks:     20 files
   Templates: 52 files
$ make verify-sync
exit 0

✅ All components in sync.
$ make lint
exit 0
uv run ruff check .
All checks passed!
$ uv run pytest tests/review tests/cli/reflect tests/skills/test_spec_panel_review_loop.py tests/commands/test_workflow_command.py tests/skills/test_model_alias_policy.py -q
exit 0
-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
================= 1330 passed, 1 skipped, 5 warnings in 54.52s =================
$ grep -c "def test_" tests/cli/reflect/test_verdict_mapping.py
38
# gate run finished 2026-12-02T13:23:42Z


Codegraph context
index_state: stale
checked_at: 2026-12-02T13:10:07Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1003
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1003
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep and Read floor: no dependent outside the touched set was found that the diff leaves unreached (documentation and test-pin files only; the pin tests tests/review/test_review_rules_text.py, tests/skills/test_review_prompt_overrides.py, tests/skills/test_review_brief_placement.py read the prompt file).

Evidence index (where each AC outcome shows in the task-owned evidence log; a location aid for citations, not a claim; check it against the log itself):
T6.AC1: the integration SHA at ./artifacts/pr-evidence.md:7 and the gate table at ./artifacts/pr-evidence.md:9-15; the raw exit codes at ./artifacts/t6-gate.log:6,10,14,18
T6.AC2: the contract quote table at ./artifacts/pr-evidence.md:25-39; the lines it was read from at ./artifacts/t6-facts.log:3-34,58-62
T6.AC3: the changed-line total at ./artifacts/pr-evidence.md:47 and its command output at ./artifacts/t6-facts.log:40-45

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
