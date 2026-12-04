82d5be0ff06b766223e226bd06f7a2f2c60a1500
Review one task for spec compliance.

Task brief: ## Task 8: Correct the remaining sweep attribution in the design notes

Depends on: Task 6

In `docs/designs/issue-watcher-status-pipelines.md`, in the section on the completion update, replace the sentence that the result file is noticed by the `/sc:sweep` report the coordinator already reads at each wake with the `pending-list` reading; keep the closed three-line `result.md` format, the rename-to-done rules and the presence-not-time rule as they stand. In `docs/designs/issue-closeout-coordinator-route.md`, in the saved-number item that says the `result.md` is "noticed through the `/sc:sweep` report as in the Completion duty", replace that clause with the `pending-list` reading. Do not change `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`: it names no discovery step to correct (its scaffolding stays scaffolding).

Acceptance criteria:
- A search of `src/` and `docs/` finds no sentence that names `/sc:sweep` together with `result.md` or `stage.md` and says the sweep notices or finds the file; other `/sc:sweep` mentions stay, since the sweep command is not changed (finding B3).
- `test_the_closeout_design_names_the_commit_of_its_f12_line_numbers` and the rest of `tests/skills/test_worker_contract.py` pass; `git diff` shows no change to `wake.md`, the sweep package, or the sweep skill and command.

AC ids (source order):
T8.AC1: A search of `src/` and `docs/` finds no sentence that names `/sc:sweep` together with `result.md` or `stage.md` and says the sweep notices or finds the file; other `/sc:sweep` mentions stay, since the sweep command is not changed (finding B3).
T8.AC2: `test_the_closeout_design_names_the_commit_of_its_f12_line_numbers` and the rest of `tests/skills/test_worker_contract.py` pass; `git diff` shows no change to `wake.md`, the sweep package, or the sweep skill and command.
Global constraints: ## Constraints

- Scope is option (c) of the source (section 1). Governed levels (`worktree`, `full`, `full-submit`) stay with the handoff duty (steps H1 to H10 of `src/superclaude/core/WORKER-CONTRACT.md`) and are only counted by the new command. Out of scope, each its own issue: a scheduler or wake timer (issue 757), any change to `/sc:sweep` or `src/superclaude/cli/sweep/`, any change to watcher launching, to the adoption row schema or to `dispatch.json`, a second claim store, and the proposed verbs of `src/superclaude/skills/sc-coordinator-protocol/refs/wake.md`.
- The command is read-only: no write, no lock, no rename, no subprocess, no network, no GitHub or ClickUp call, no migration save. Its output is data and authorizes nothing; claim-status, steps-check, the grant row and `adopt-create` still decide.
- Edit sources only under `src/superclaude/`, `tests/` and `docs/designs/`. The generated project mirrors made by `make sync-dev` are never edited by hand.
- Existing pinned tests must stay green. The wake-order bullet of the contract must stay word for word inside `docs/designs/issue-watcher-status-pipelines.md` (parity test in `tests/skills/test_worker_contract.py`); the step markers `(1) read` of `claim-status`, `(2) Leftover files`, `(3) Stage progress` and `(4) Continuations` keep their order. The write-sign scan of `tests/issue_watch/test_security_invariants.py` (only `complete.py` and `repo_init.py` may contain a write sign), the membership scan of `tests/issue_watch/test_membership_single_path.py`, and the import-boundary scan of `tests/issue_watch/test_module_boundaries.py` all cover the new module and the edited watcher files.
- The closed `report` word set is one module constant with seven words: `level-unknown`, `level-conflict`, `launch-prompt-invalid`, `stage-no-brief`, `adoption-row-invalid`, `next-steps-unreadable` (source section 4.1) and `worktree-too-large` (source section 5, step 5, which section 4.1 omits). A `worktree-too-large` row carries the `worktree` path in place of an `issue`.
- The live run of source section 10 needs a test issue named by the owner and the outward-action grants of the contract. This plan only prepares its record; no task runs it, and every row stays `Not observed` until a run exists.
Start sha: 82d5be0ff06b766223e226bd06f7a2f2c60a1500
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index a6655d9fa..8ca1c4055 100644
--- a/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -88,7 +88,7 @@ The claim worker that writes `issue-summary.md` judges it, from the Complexity i
 
 Only the coordinator writes to an issue, a label or a Project item, and only under that issue's grant row (`WORKER-CONTRACT.md` lines 241 to 243 and 300). An agent launched at any level and every worker reports through its result file and never runs `issue-pipeline complete`.
 
-- **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, noticed by the `/sc:sweep` report the coordinator already reads at each wake (WC-16).
+- **How the coordinator learns a run finished.** At level `none`: the worker's `worker_done` contract. At the other levels: the result file `.dev/issues/<N>/result.md` in the issue's worktree, listed in the `files` rows of `pending-list`, which the coordinator runs at each wake (see the wake order below).
 - **Closed format of `result.md`.** Three lines, no free text: `outcome: succeeded|failed|blocked|partial`, `artifacts: <repo-relative paths, comma separated, may be empty>`, `pull_request: <number or none>`. The coordinator reads only these three keys; nothing else of the file is posted. The run id (the approval event id) is not in the file: the agent cannot know it and must not choose it, so the coordinator takes it from the issue's entry in `dispatch.json` (Task 10 amended this from four lines).
 - **The result comment.** One comment per run, carrying the per-run marker `<!-- sc:issue:result issue=<N> run=<approval_event_id> -->` and the outcome word, the artifact paths and the pull request number. The marker never contains the claim marker. The approval event id keys it, so a run started on a later approval has a different id; a marker already written by the coordinator's own login for the same run suppresses a second comment (idempotency).
 - **Only `succeeded` moves the Status**, with a compare-and-set that has two sets by run type: a stage run (the default, no `--began-at`) moves the Status only from `Research`, `Spec`, `Plan`, `Implement` or `Debug`, and a Ready run (`--began-at ready`, section 14.11) moves it only from `Ready` or `In progress`; outside the set of its run type, any other current Status (for example a person moved it to `Done`) posts the comment and returns `status_moved_by_person` without a move. A `failed`, `blocked` or `partial` outcome posts the comment only. The end Status comes from one table keyed by the allowed Status (all six, and `In progress`, end at `In review`), so an exception is a one-line change. For a Ready claim the coordinator passes `--began-at ready`; without that flag a person's move to Ready or In progress during one of the five stage runs is left alone. The read then write is not atomic; the module says so.
diff --git a/docs/designs/issue-closeout-coordinator-route.md b/docs/designs/issue-closeout-coordinator-route.md
index 3fbfbc92a..ec22f450f 100644
--- a/docs/designs/issue-closeout-coordinator-route.md
+++ b/docs/designs/issue-closeout-coordinator-route.md
@@ -31,7 +31,7 @@ After a person merges an issue's pull request, nothing tells the coordinator wha
 
 Two prompts, both ending in the person's say-so. The coordinator never runs closeout unprompted.
 
-1. **Saved number, then notice.** Whenever a launched agent's `result.md` exists with `outcome: succeeded` and a `pull_request:` line that holds a number (not `none`), noticed through the `/sc:sweep` report as in the Completion duty, the coordinator first saves that number in its run note for the issue ("pull request `<N>`"). It does this at the wake that first reads the file, before the Completion duty runs `complete` and renames `result.md` to `result.done`, and the save never waits for `complete`: a refused `complete` (for example with no grant row) does not lose the number. The run note is the durable record of the number, because `result.md` is gone after the rename (`WORKER-CONTRACT.md:324`); `result.done` keeps the same line and is the fallback if the run note has no number. A later completion for the same issue (for example the pull request that D3's continued work produces) replaces the saved number; a `pull_request: none` line never replaces one. Every mark below is keyed by pull request number, so an earlier number's marks never apply to the new one.
+1. **Saved number, then notice.** Whenever a launched agent's `result.md` exists with `outcome: succeeded` and a `pull_request:` line that holds a number (not `none`), listed in the `files` rows of `pending-list` as in the Completion duty, the coordinator first saves that number in its run note for the issue ("pull request `<N>`"). It does this at the wake that first reads the file, before the Completion duty runs `complete` and renames `result.md` to `result.done`, and the save never waits for `complete`: a refused `complete` (for example with no grant row) does not lose the number. The run note is the durable record of the number, because `result.md` is gone after the rename (`WORKER-CONTRACT.md:324`); `result.done` keeps the same line and is the fallback if the run note has no number. A later completion for the same issue (for example the pull request that D3's continued work produces) replaces the saved number; a `pull_request: none` line never replaces one. Every mark below is keyed by pull request number, so an earlier number's marks never apply to the new one.
 
    The notice keys on the saved number, never on `result.md`. At each wake, for an issue whose run note holds a pull request number (fallback `result.done`) and has no "notice sent" mark for that number, when the agent is idle (the idle-prompt probe, F11) and the checks read of that pull request is green, the coordinator tells the person: work done, pull request `<N>` up and green, agent idle. It then sets the "notice sent" mark in the run note, so the notice is sent once per pull request number, at whichever wake first finds the agent idle and the checks green, and no later wake repeats it. The checks read is `gh pr checks <N> --repo <origin owner/repo> --json name,state,bucket` (read-only; the read `sc-pr-submit` already uses, `refs/ci-poll.md`): green means at least one check and every `bucket` is `pass` or `skipping`; `pending`, `fail`, `cancel`, no checks or a failed read mean not green, and the read is tried again at the next wake (once per wake, never in a loop). The merge check of item 2 runs first at each wake, and no notice is sent for a number that has a "merge asked" mark or whose merge check did not read `OPEN` at this wake, so a pull request that merged before the first green wake gets the merge question and never this notice. The person merges it, then types `/sc:closeout <N>` themselves.
 2. **Merged.** At a wake, for an issue whose run note holds a pull request number (or, as the fallback, whose `result.done` names one) and whose run note has no "merge asked" mark for that pull request number, the coordinator runs `branch-landed.sh <PR>` once (read-only, F2). On `MERGED` it asks the person: "Pull request `<N>` merged. Run `/sc:closeout <N>`?" and sets the "merge asked" mark in the run note. On yes, in chat, it runs `/sc:closeout <N>` under that issue's grant row. Other tokens: `OPEN` no action and no mark (asked again at a later wake); `CLOSED` it tells the person once that the pull request was closed without a merge and sets the mark; `NONE` it tells the person once that GitHub cannot find that pull request and sets the mark (so it is not repeated at the next wake); `UNKNOWN` no action, retried at a later wake (at most once per wake, never in a loop).

Codegraph context
index_state: fresh
checked_at: 2026-12-04T06:54:23Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-770
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-770
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff (Q2b): the two design notes are plain documents; tests/skills/test_worker_contract.py, tests/issue_pipeline/test_brief.py and tests/skills/test_issue_protocol.py read them or the contract (the last two found by a grep of tests/ for the two file names). The search for the attribution that the acceptance criteria name was run as a grep over src/ and docs/ (`*.md`, `*.py`) and is saved at .dev/tasks/to-do/TASK-WF-designSpec-20261204-064630/artifacts/t8-search.log: it finds no line that names `/sc:sweep` with result.md, stage.md, result file or stage file, and none that pairs sweep with notice, found or discover and result.md or stage.md. `git diff --stat` for docs, src/superclaude/skills, src/superclaude/commands and src/superclaude/cli/sweep shows only the two design notes changed, so wake.md, the sweep package, the sweep skill and the sweep command are untouched. Test runs: `tests/skills/test_worker_contract.py`, `test_coordinator_startup_contract.py` and `test_issue_handoff_agreement.py` gave 1151 passed; `tests/issue_pipeline/test_brief.py` and `tests/skills/test_issue_protocol.py` gave 559 passed.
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
