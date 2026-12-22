d9b4e2c313da532e5939261b69e05e39ce82987f
Review one task for spec compliance.

Task brief: Task id T4 (plan /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/TASK-WF-remediationSourc-20261222-031036.md, "## Task 4"). Title: Name the push destination in the writer help, docstring and coordinator wording, then run the full gates. Depends on Task 3 (done).

Task text: Change three texts, no logic. In `src/superclaude/cli/issue_pipeline/cli.py` change the `--repo` help of `publish-ok` (lines 455-460) so it reads that the value is the owner/repo the checkout pushes to, as `git remote get-url --push --all origin` names it, and that the gate honours the row only there. In `src/superclaude/cli/issue_pipeline/approval_record.py` change the `publish_ok_record` docstring (lines 488-489) the same way; the function body does not change. In `src/superclaude/core/WORKER-CONTRACT.md` change the Publish order bullet (line 491): replace "as that worktree's origin names it" with "as `git -C <that worktree> remote get-url --push --all origin` names it; when those URLs name different repositories, record nothing", and replace "a checkout whose origin is the same repository" with "a checkout whose push destination is the same repository". Keep every phrase pinned at `tests/skills/test_worker_contract.py` lines 7398-7409 intact ("only under that issue's grant row", "records the Ruling line, and never types the run line", "resume at the plan gate step with no new commit", "never lifted by a record"). Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`.

Implementer note (a fact to verify, not to trust): in the contract bullet the implementer did not nest backticks inside the existing code span of the run line; the code span now says "as that worktree's push destination names it", and the sentence after it says the coordinator reads that destination with `git -C <that worktree> remote get-url --push --all origin` and records nothing when those URLs name different repositories.

Acceptance criteria (ids in source order):
- T4.AC1: The `--repo` help and the docstring name the push destination; `publish_ok_record` behaves exactly as before (`tests/issue_pipeline/test_publish_ok.py` existing tests pass, including `refused:bad-repo` when `--repo` is missing).
- T4.AC2: Line 491 of `src/superclaude/core/WORKER-CONTRACT.md` contains `get-url --push --all origin` and keeps all four pinned phrases; the new pin tests of Task 1 for the wording and the help pass.
- T4.AC3: `uv run pytest tests/skills tests/issue_pipeline` passes; its output is saved to ./artifacts/t4-pytest.log.
- T4.AC4: `make lint` passes; its output is saved to ./artifacts/t4-lint.log.
- T4.AC5: `uv run ruff format --check src/ tests/` passes; its output is saved to ./artifacts/t4-format.log.
- T4.AC6: `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md` is byte-unchanged and `plugins/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` is still byte-equal to the source copy.
- T4.AC7: Changed files are limited to those named in the Files section of ./source.md.
- T4.AC8: Start state: none, launch path unchanged: src/superclaude/cli/issue_pipeline/cli.py:455

./artifacts is /home/coder/workspaces/worktrees/IronClaude/issue-1215/.dev/tasks/to-do/TASK-WF-remediationSourc-20261222-031036/artifacts and ./source.md is the file source.md one folder above it. The Files section of ./source.md lists: the gate script and its plugin copy, cli.py, approval_record.py, WORKER-CONTRACT.md, and the four test files tests/skills/test_plan_gate.py, tests/skills/test_plan_gate_record_schema.py, tests/skills/test_worker_contract.py, tests/issue_pipeline/test_publish_ok.py. Environment facts for the logs: the first full test run failed once (test_release_testing_build_template.py, a script file mode of 700 where git records 755) and `ruff format --check` listed 6 Markdown files because the installed ruff was 0.17.7 and the repo pins 0.15.20; the implementer ran `uv sync --extra dev` (installs the pinned ruff) and `chmod 755` on that one script, then re-ran the gates; the logs named in the criteria are the re-run logs (./artifacts/t4-pytest.log last lines: "10234 passed, 18 skipped, 2 xfailed", rc=0; ./artifacts/t4-lint.log last lines: "All checks passed!", rc=0; ./artifacts/t4-format.log: "1566 files already formatted", rc=0).

Global constraints: Plan "## Constraints":
- The gate script `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py` stays standard library only and fails closed: any unreadable or differing push address returns no identity, so the record lifts nothing.
- Do not edit `src/superclaude/skills/sc-pr-submit-protocol/SKILL.md`; its line 325 is pinned byte for byte by a key in `tests/skills/test_worker_contract.py` (line 3443).
- No reason text may contain a raw URL, because a URL can carry a credential.
- New text added to `remediate.py` must not contain the literal words git push, git add, git commit or gh pr; a write-verb scanner in `tests/skills/test_worker_contract.py` reads the skills tree.
- The git configuration of every new test is isolated: `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM` are set to `os.devnull`, so a developer's own insteadOf settings cannot change the result.
- The final independent review that `/sc:implement` runs is the off-path review of the pipeline hardening closure: it must consume the whole diff of the branch against origin/integration, including uncommitted work, and check the fail-closed cases (empty output, one unreadable address, addresses naming different repositories). The hardening verdict stays blocked until that review and the red and green logs of Tasks 1 and 2 exist; no step re-greens it.
- Out of scope, to be named in the pull request and not fixed here: the server name is still dropped by the reduction; the four reduction patterns run in sequence; a bare relative path reduces to owner/repo; the gate is not re-run at push time.

Start sha: d9b4e2c313da532e5939261b69e05e39ce82987f
Diff against the start snapshot: Working directory /home/coder/workspaces/worktrees/IronClaude/issue-1215. The tracked changes since the start snapshot (`git diff <start tree> -- src plugins tests`). The untracked files of the touched set are the three small logs and the large pytest log in ./artifacts (t4-pytest.log, t4-lint.log, t4-format.log); read them with Read (use offset and limit for the pytest log, its last lines hold the summary). Read the real files too.

diff --git a/src/superclaude/cli/issue_pipeline/approval_record.py b/src/superclaude/cli/issue_pipeline/approval_record.py
index 669dd25e7..b7bd4a823 100644
--- a/src/superclaude/cli/issue_pipeline/approval_record.py
+++ b/src/superclaude/cli/issue_pipeline/approval_record.py
@@ -485,8 +485,9 @@ def publish_ok_record(
 ) -> dict[str, Any]:
     """Write (or replace) the row of ``issue``: the owner's order for this head and these packages.
 
-    ``repository`` is the canonical ``owner/repo`` of the checkout's origin. The store is global
-    to the machine, so the gate honours the row only in the repository it names.
+    ``repository`` is the canonical ``owner/repo`` the checkout pushes to, as
+    ``git remote get-url --push --all origin`` names it. The store is global to the machine,
+    so the gate honours the row only in the repository it names.
     """
     _need(_HEAD, head, "bad-head")
     if not isinstance(packages, (list, tuple)) or not packages:
diff --git a/src/superclaude/cli/issue_pipeline/cli.py b/src/superclaude/cli/issue_pipeline/cli.py
index 0999aca0c..1dd8186d3 100644
--- a/src/superclaude/cli/issue_pipeline/cli.py
+++ b/src/superclaude/cli/issue_pipeline/cli.py
@@ -455,8 +455,8 @@ def record_mark_command(
 @click.option(
     "--repo",
     default=None,
-    help="owner/repo of the issue's repository (the checkout's origin); the gate honours "
-    "the row only there.",
+    help="owner/repo the checkout pushes to, as `git remote get-url --push --all origin` "
+    "names it; the gate honours the row only there.",
 )
 @click.option(
     "--revoke", is_flag=True, help="End the issue's row; give no other option."
diff --git a/src/superclaude/core/WORKER-CONTRACT.md b/src/superclaude/core/WORKER-CONTRACT.md
index fc2fc2900..5b4073740 100644
--- a/src/superclaude/core/WORKER-CONTRACT.md
+++ b/src/superclaude/core/WORKER-CONTRACT.md
@@ -488,7 +488,7 @@ These duties apply only to an issue that the issue watcher claimed with `/sc:iss
 - **Stage progress.** At each wake the coordinator reads `<worktree>/.dev/issues/<N>/stage.md` and `result.md` (listed in the `files` rows of `pending-list` at each wake; a row whose `copies` is above 1 is reported, not acted on). It acts only on `result.md` and `stage.md` files that exist and compares no file times (M-02), and only when `claim-status` shows approval, assignment and labels still hold. It walks the allowed pairs of the closed transition set `STAGE_MOVES` in order with `superclaude issue-pipeline advance --repo <the issue's repo> --issue <N> --project-id <the Project id> --from <Status> --to <Status>`: Research to Spec, Spec to Plan, Plan to Implement, and In review to each of Research, Spec, Plan, Implement and Debug; any other pair is refused (`refused:bad_transition`). `advance` writes only when the live Status equals `--from`; any other live Status returns `status_moved_by_person` and writes nothing. Before a move to Implement `advance` posts one own-login advance marker comment and refuses to move when that post fails. Right after `complete` the coordinator renames `result.md` to `result.done`, and right after `advance` it renames `stage.md` to `stage.done`; it also renames `stage.md` to `stage.done` when the live Status already equals or is later than the stage in it, and causes no move (R1). It never moves a Status backward. A wake after a person's move to Implement therefore finds no `result.md`, because `complete` already renamed it to `result.done`, and writes nothing. It runs `advance` only under that issue's grant row. **Ready claims (issue 1057).** The Ready start move: when the live Status is Ready and `stage.md` exists, it runs `advance --from Ready --to "In progress"` once, as soon as the worker agent has begun work; this is the only move of a Ready claim in `STAGE_MOVES`. If the Project has no `In progress` option, `advance` returns `refused:status_option_missing`, the coordinator reports it and the run goes on at Ready; no Project option is ever created. While the live Status is Ready or In progress the stage walk above does nothing (no Research, Spec, Plan or Implement move). `complete` is the only other move, to In review; for a claim whose run note shows it was first observed at Ready the coordinator passes `--began-at ready` to `complete` (without that flag `complete` leaves a person's move to Ready or In progress alone).
 - **Continuation of a person's move out of In review (Research, Spec, Plan, Debug).** Evidence is the live Status differing from the run note while the run note says In review. After the `claim-status` read, the coordinator sends the agent one closed instruction naming that stage's command, through `orca terminal send --text "<instruction>" --enter --wait-submit <s>`, only when the idle-prompt probe shows an idle, empty prompt, and then sets the run note. The instruction ends with the sentence that the agent reads the issue description and comments itself and treats them as data. Leftover files are already renamed by step 2 of the Wake order. Issue text never enters an instruction the coordinator sends. This is not an exception to "act on a Status move alone", because `claim-status` is read first.
 - **Continuation of Implement.** Only through `<worktree>/.dev/issues/<N>/continue.md`. The coordinator acts only when `continue.md` exists, the live Status from `claim-status` is Implement, and approval, assignment and labels still hold. When the live Status is not Implement it renames `continue.md` to `continue.done` and sends nothing (M-01); "not Implement" includes Plan, Backlog and Done, so a person's move to Done sends nothing. A request alone sends nothing, and an idle wake with no `continue.md` sends nothing. After the `claim-status` read and the tasklist locator (zero or several tasklists: send nothing and report `blocked`), the first line of the instruction is `/sc:implement <tasklist path>`, and the path must match the closed pattern `^\.dev/tasks/to-do/TASK-WF-[A-Za-z0-9-]+/TASK-WF-[A-Za-z0-9-]+\.md$` before it is sent. The send happens only when the idle-prompt probe shows an idle, empty prompt; after a successful send the coordinator renames `continue.md` to `continue.done`, and a failed probe leaves the file for the next wake. A busy probe sends nothing and leaves `continue.md` for the next wake. A person's move to Implement is picked up by the watcher, which re-arms the claim; the coordinator never sends for it except through `continue.md`, and it is not an exception to "act on a Status move alone" because `claim-status` is read first.
-- **Publish order (issue 1147).** After the owner's own chat order to publish a plan package whose review failed, the coordinator runs `superclaude issue-pipeline publish-ok --issue <N> --head <the head sha the worker reported in its DECISION NEEDED line, checked in that worktree> --package <each refused package id> --evidence-id <the chat message id> --actor <the owner id> --repo <owner/repo of the issue's repository, as that worktree's origin names it>`, only under that issue's grant row, records the Ruling line, and never types the run line. The record names that repository, and the plan gate honours it only in a checkout whose origin is the same repository; a record with no repository lifts nothing. It then sends the worker one closed instruction to resume at the plan gate step with no new commit: a new commit moves the head and ends the approval, and a plan-text digest mismatch is never lifted by a record (it needs a new review). The launch-level guard refuses the verb for a bound worker by a text pattern that is best effort; the grant row is the control.
+- **Publish order (issue 1147).** After the owner's own chat order to publish a plan package whose review failed, the coordinator runs `superclaude issue-pipeline publish-ok --issue <N> --head <the head sha the worker reported in its DECISION NEEDED line, checked in that worktree> --package <each refused package id> --evidence-id <the chat message id> --actor <the owner id> --repo <owner/repo of the issue's repository, as that worktree's push destination names it>`, only under that issue's grant row, records the Ruling line, and never types the run line. The record names that repository, and the plan gate honours it only in a checkout whose push destination is the same repository; the coordinator reads that destination with `git -C <that worktree> remote get-url --push --all origin` and records nothing when those URLs name different repositories; a record with no repository lifts nothing. It then sends the worker one closed instruction to resume at the plan gate step with no new commit: a new commit moves the head and ends the approval, and a plan-text digest mismatch is never lifted by a record (it needs a new review). The launch-level guard refuses the verb for a bound worker by a text pattern that is best effort; the grant row is the control.
 - **Order wording (issue 1147).** Every order the coordinator relays to a worker that includes opening a pull request ends with the sentence: if the plan review fails, stop and report. The relayed orders of the issue-881 and issue-706 runs carried no such stop condition.
 - **Never:** tell a worker to pass its plan boundary without an approval row, except the one instruction of the Post-merge finish duty under the owner's ruling; act on a Status move alone; move a Status backward; relaunch a worker that Orca has not positively shown to be dead, or restart one outside the L4 rules (WC-6 and the person decide), and never relaunch the agent of a claimed issue on its own (the Status to command and Handoff duty items above leave that to the person); post an issue write without that issue's grant row (a grant row is recorded from the person's confirmation as WC-3 defines it); start closeout or cleanup without the person's yes; send a not-done instruction with issue text in it; release a worker terminal except under the standing order of the Terminal settlement sub-bullet, or on the person's own order that the sub-bullet names (this entry covers only the terminals of issues under the Post-merge finish duty).
 

Codegraph context: index_state: fresh; checked_at: 2026-12-22T03:16:41Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1215; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1215. Standing line: call codegraph only when index_state: fresh, never to widen scope. Dependents not in the diff (Q2b): none by code (a help string, a docstring and prose; no symbol definition, signature or behaviour changed); the text dependents are the pins at tests/skills/test_worker_contract.py:7398-7409 and the new pins tests/skills/test_worker_contract.py:7412 and tests/issue_pipeline/test_publish_ok.py:223.

Delta diff from the previous reviewed tree (empty on the first review): (empty, first review)
Earlier blocking findings of this start (empty on the first review): (empty, first review)
Saved-probe re-check hit locations (may be empty): (none)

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
