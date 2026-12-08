798ec2c76c7450d5a071e1790c65bf0b8eeee9d5
Review one task for spec compliance.

Task brief: ## Task 11: Draft the pull request body

Depends on: Task 10

Write `./artifacts/pr-body-draft.md`. It holds a suggested title and a body that lists the changed files, the issue line `Refs IronbellyOrg/IronClaude#790` exactly once, the limits of source section 9 (the sentences reach only `--pipeline full --submit` runs; a pull request a person opens by typing `/sc:pr-submit` gets none; no script checks the Fixes or Refs choice; text tests prove the sentence is present, not that an agent obeys it), the release note that already-launched agents keep their old prompt, the evidence that closeout already reports `already_closed` (`tests/skills/test_closeout_protocol.py`, test `test_issue_closed_is_already_final_and_never_closed_twice`), the deferred items with their issues (#792 gate field, #733 level-none gate, #799 round loop and cap, a new issue for the closeout audit pending ruling R4) and the rulings still open with their defaults (source section 8). It names no closing keyword next to issue 790.

Acceptance criteria (ids as written here):
T11.AC1: `./artifacts/pr-body-draft.md` exists and contains the line `Refs IronbellyOrg/IronClaude#790` once and none of close, closes, closed, fix, fixes, fixed, resolve, resolves, resolved next to `#790`.
T11.AC2: It names each deferred item with its issue number and states each of the four limits above.
T11.AC3: No pull request is opened and nothing is pushed by this task.
Global constraints: - Plan A of the source is the design to build: the owner answered R7 (accept the scope cut) yes and R2 (ship the round renderer) yes in chat on 2026-12-01 (source section 8). The other rulings keep the spec's defaults.
- Every sentence of prompt text is normative in `.dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md` (called "the spec"): section 5.1 (Secrets), 5.2 (the six `submit` steps), 5.2a (the Fixes or Refs sentence), 5.3 (the skill sentence) and section 6 (the `round` block). Copy the fenced text byte for byte. Add no wording of your own. Use plain punctuation: no em dashes and no en-dash ranges.
- Edit only files under `src/superclaude/` and `tests/`, apart from the files a task writes to its own `./artifacts/` folder. The `.claude/` copies are produced by `make sync-dev` and are never edited by hand.
- Do not change `src/superclaude/cli/issue_pipeline/templates/worker-brief.txt`, `src/superclaude/cli/issue_pipeline/brief.py` or `tests/issue_pipeline/test_brief.py` (source section 4.4 and test T18).
- No issue text may reach a prompt. The only slots are `<N>` and `<R>` everywhere, plus `<ROUND>` and `<PRS>` inside the `round` block only. The literal `<K>` in the `worktree` block of `launch-prompt.md` (line 27) is left untouched.
- Step 1 of the `submit` block (the `gh pr list --repo <R> --head <branch> --state all` step, line 39 today) stays byte-identical, so `test_pr425`, `test_st12` and its classification key keep their text.
- The `launch` subcommand of `orca_worktree.py` and the keep logic of `cmd_prompt` (lines 893-905) are not changed.
- Run Python and tests with `uv run`. This run makes no commit, no push and no pull request; the owner opens the pull request.
- Run the tasks in numeric order. A `Depends on:` line names only the minimum a task needs, not the order.
- Every line number in this plan is a line of the file as it is committed before Task 1. Once an earlier task has edited the same file, find the text, not the number: Task 2 moves the lines of `launch-prompt.md` below line 22 down by two, Task 7 moves the lines of `tests/skills/test_issue_protocol.py` below line 309 down by one, and Task 8 moves the lines of `orca_worktree.py` below line 853.
- If an acceptance check cannot be met without changing what a test asserts, or a baseline file or `make lint` is already red for a reason this plan did not cause, stop and report it in `./artifacts/`; never weaken a test to make a check pass.
Start sha: 798ec2c76c7450d5a071e1790c65bf0b8eeee9d5
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/pr-body-draft.md b/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/pr-body-draft.md
new file mode 100644
index 000000000..e204f3240
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-design-20261201-072839/artifacts/pr-body-draft.md
@@ -0,0 +1,73 @@
+# Pull request draft for the C9 handoff rules (written by the implement run; not opened)
+
+This file is a draft. No pull request was opened and nothing was pushed. The owner opens the pull request with `/sc:pr-submit --monitor 3` after reading this text.
+
+## Suggested title
+
+feat(issue-protocol): add the C9 handoff rules to the launch prompt
+
+## Suggested body
+
+### What this changes
+
+The prompt a launched agent reads (`templates/launch-prompt.md`, rendered by `scripts/orca_worktree.py`) now carries these rules:
+
+- A `Secrets:` line in the `common` block: never print, log, commit or write a credential; name the file that holds one. The same line sits in the brief template of `WORKER-CONTRACT.md` (section 5), and a test pins the two equal.
+- The `submit` block is six steps: the existing pull-request check, a regression gate that fails closed (no commit and no push when a check fails or cannot run; result outcome `failed` or `blocked`), a step that names the issue on one line of the pull request body (the `Fixes` form only when every acceptance criterion is delivered, otherwise `Refs`), the commit, a push that never uses `--force` or `--force-with-lease`, and `/sc:pr-submit --monitor 3`.
+- A `round` block for hand-back rounds, rendered by `prompt --round N --prior-pr P` (repeatable). It names `.dev/issues/<N>/remaining.md` by a fixed path, never quotes issue text, and tells the agent that the pull requests of earlier rounds do not stop step 1. `render_prompt` validates the round and the prior pull requests with fixed refusal details (`bad round`, `bad prior pull requests`) that never repeat the input.
+- One sentence in the Wave 8 paragraph of `SKILL.md`: no script checks whether the body says `Fixes` or `Refs`.
+- Golden tests for every sentence and for the block order, and two edited classification keys for the renumbered `git commit` and `git push` steps.
+
+### Changed files
+
+- `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md`
+- `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`
+- `src/superclaude/core/WORKER-CONTRACT.md`
+- `src/superclaude/skills/sc-issue-protocol/SKILL.md`
+- `tests/skills/test_launch_prompt_handoff.py` (new)
+- `tests/skills/test_issue_orca_worktree.py`
+- `tests/skills/test_issue_protocol.py`
+- `tests/skills/test_worker_contract.py`
+
+### Issue link
+
+Refs IronbellyOrg/IronClaude#790
+
+### Limits (read before merging)
+
+- The sentences reach only `--pipeline full --submit` runs. A pull request that a person opens by typing `/sc:pr-submit` gets none of them, so this change does not close the wrong-close hazard on that route.
+- No script checks the choice between the `Fixes` form and the `Refs` form. The agent that writes the body decides, and a wrong `Fixes` still closes the issue when the pull request merges into the default branch.
+- The text tests prove that each sentence is present in the rendered prompt and in the right order. They do not prove that an agent obeys it.
+- The gate output is saved under `.dev/issues/<N>/` and can hold a secret before anyone avoids copying it; a redactor belongs to #802 (text hygiene and secrets).
+
+### Release note
+
+Agents that were already launched keep the prompt they were started with (the keep rule of `cmd_prompt`). The new rules reach only a newly rendered launch.
+
+### Closeout evidence
+
+Closeout already reports `already_closed` for an issue that GitHub closed at merge: `tests/skills/test_closeout_protocol.py`, test `test_issue_closed_is_already_final_and_never_closed_twice` (it expects `how="already_closed"`). This change touches no closeout code.
+
+### Deferred items
+
+- #792 (Coordinator C11, the `worker_done` message): the gate result as a field of that message. Until then a failed gate shows only as `outcome: failed` in the three-line result file.
+- #733 (unattended mode for `/sc:implement`): the spec names it as the first issue that gives the level-none brief a caller, so a gate and a `Secrets:` line for that brief belong there. The brief is not changed here.
+- #799 (Coordinator C18, hand-back rounds): the round loop, the round cap, the re-approval before round 2 or more, and the launch side (`already_launched`, `stale_prompt`, the launch text). The round prompt is written to its own file (`launch-prompt-round-<ROUND>.md`) so the keep rule does not apply; a launch from that file is #799's work.
+- A new issue for the closeout audit (a done-check on an issue that GitHub closed from a `Fixes` line), pending owner ruling R4. Not filed by this run.
+
+### Rulings still open, with the defaults used
+
+The owner answered R7 (accept the scope cut) and R2 (ship the round renderer) with yes in chat on 2026-12-01. The others keep the spec's defaults until the owner rules:
+
+- R1: no nine headings as text; block order plus the mapping in the spec.
+- R3: wiring `brief.build` to a coordinator verb is not part of this change.
+- R4: the closeout audit is deferred and stated here.
+- R6: the gate is a judgment sentence (the commands the repository's `Makefile`, `CLAUDE.md` or `README` names), not one fixed command per repository.
+- R8: accept that this change covers the `--submit` route only (see the limits).
+- R9: a distinct round file per round; the launch side is #799's.
+- R10: the round index is not capped in the renderer; #799's loop refuses a round above its hand-back maximum plus one.
+- R11: no gate exemption for documentation-only runs.
+
+### Verification
+
+`make verify-sync` and `make lint` pass. The five test files of the plan plus the new file pass (1627 tests; the 1574 that passed before this change still pass). `.claude/` mirrors were refreshed by `make sync-dev` and are not staged.

Codegraph context
index_state: fresh
checked_at: 2026-12-01T07:57:03Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-790
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-790
call codegraph only when index_state: fresh, never to widen scope
Q2b: this task writes one document and changes no symbol; the new file is the diff above (./artifacts/pr-body-draft.md under .dev/tasks/to-do/TASK-WF-design-20261201-072839/).
Task-owned evidence (read it yourself; a task artifact, not a retry file): ./artifacts/t11-checks.log holds HEAD at the start of Task 1 and of Task 11 and now (all equal, so no commit was made), the branch line without an upstream, zero staged entries, zero pull requests for this branch (a read-only list), the lines of the draft that hold the issue number, and a check for closing words on the same line as that number.
To verify the draft's claims, read: the plan source (./source.md, sections 8 and 9), tests/skills/test_closeout_protocol.py (the test the draft names), and the issue titles the author read from GitHub for the deferred items: #792 "Coordinator C11: Define and validate a valid worker_done message", #733 "Unattended mode for /sc:implement" (the spec names it as the first issue that gives the level-none brief a caller; spec section 5.5 and risk table), #799 "Coordinator C18: Hand-back rounds: fresh branch in the reused worktree and named stops", #802 "Coordinator C21: Text hygiene: no em or en dashes and no secrets in what the coordinator writes".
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
