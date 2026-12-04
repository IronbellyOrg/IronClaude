af12b98e1945d109c596f9cd1fa50aa5a4f6eedb
Review one task for spec compliance.

Task brief: ## Task 9: Fix the plan-stage Final-output text and section 14.4

Depends on: Task 7, Task 8

Replace the worktree Final-output text ("waits for a person to approve the plan") for the plan stage with "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." in `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (line 183), `docs/user-guide/commands.md` (line 338) and `docs/designs/sc-issue-claim-pipeline-flag.md` (line 232). In `docs/designs/issue-watcher-status-pipelines.md` section 14.4 replace the sentence "only the agent's chain starts the next stage" with the text of design spec section 6.4 (D11). Keep the phrase "waits for a person" in the `For `worktree`:` part of the `written` bullet of `claim.md` and out of the rest of that bullet (`tests/skills/test_issue_protocol.py` asserts both, about lines 1037 and 1038): add the plan-stage sentence as a separate clause that does not add the phrase to the `full` part. Update any pinned test in `tests/skills/test_issue_orca_worktree.py` that reads the changed text.

Acceptance criteria:
T9.AC1: The three Final-output texts agree word for word for the plan stage.
T9.AC2: Section 14.4 contains no sentence that contradicts the coordinator's continuation of a person's move in `WORKER-CONTRACT.md`.
T9.AC3: `uv run pytest tests/skills/test_issue_orca_worktree.py` passes.
Global constraints: ## Constraints
- Design spec: `.dev/brainstorms/20261202-issue-772-stage-flow/design-spec.md` is the authority for wording and behavior; its section numbers are cited per task. `.dev/brainstorms/20261202-issue-772-stage-flow/merged-requirements.md` is secondary context (R-D1 Full sentence, R-T1 relaunch line).
- No change to `src/superclaude/cli/issue_watch/cycle.py`, `record.py`, `launch.py`, the `END_STATUS` and `STAGE_MOVES` tables, or `orca_worktree.py`.
- Edit installed primitives at their source under `src/superclaude/` (never `.claude/`), then run `make sync-dev`. Never stage anything under `.claude/`. Primitives must not name `src/superclaude/...` paths for another primitive to read.
- Full Submit through the coordinator stays refused until amendment A5, and the ship gate is not changed. The five other out-of-date sentences go to issue 774 and are not touched here.
- The two UNVERIFIED items of the source (what a real stage claim writes into `next-steps.md`; the Pipeline field option text on the Project board) stay marked UNVERIFIED; no text may call Full verified end to end.
- Use `uv run` for every Python command. Make no commit, push or pull request in this plan; the submit step belongs to the caller.
Start sha: af12b98e1945d109c596f9cd1fa50aa5a4f6eedb
Diff against the start snapshot: ### src/superclaude/skills/sc-issue-protocol/refs/claim.md
diff --git aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 377b293e1..1a0e43132 100644
--- aa/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -188,7 +188,7 @@ Print, in this order:
 1. The `next-steps.md` path. For `--pipeline none` print no `Worktree:` line (none was created), skip item 2 and print only the `--pipeline none` line of item 3. Otherwise print `Worktree: <path> (<status>)`, adding `, matched by <match_key>` when `match_key` is not null (a newly created worktree has none). For `match_key` `basename` or `branch` add "reused a worktree not created by /sc:issue". For `record` after `W-ORCA-LIST-FAILED` add "unverified: Orca could not be listed".
 2. "`.dev/issues/<N>/` in the worktree is untracked: do not stage it" only when `tracked_known` is true and `tracked_files` is empty. When `tracked_known` is false, print nothing about tracking. Add "run `make sync-dev` there first" when `<wt>/.claude/` is absent and a step of `next-steps.md` needs a primitive that is not synced into the worktree.
 3. The handoff result:
-   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
+   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
    - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
    - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
    - A handoff written with `--outcome blocked` (Wave 5 step 4b): print no `Level:` line and not the sentence that the coordinator starts the agent; print the stored reason and the settle command (`superclaude issue-pipeline handoff-mark <D> --issue <N> --handoff-id <id> --expect-revision <rev> --to settled`, ids from `handoff-show`), and say that the same claim is then re-run by hand.

### docs/user-guide/commands.md
diff --git aa/docs/user-guide/commands.md b/docs/user-guide/commands.md
index f5712810c..1f12ee604 100644
--- aa/docs/user-guide/commands.md
+++ b/docs/user-guide/commands.md
@@ -335,8 +335,8 @@ With no `--pipeline` the claim picks `full` or `worktree` from the issue (see th
 
 | Level | What the coordinator-started agent does | Commit, push, PR |
 |-------|------------------------------|------------------|
-| `worktree` | Runs the steps of `next-steps.md` up to the plan boundary, prints the plan path and `Waiting for approval`, then waits until you run the printed implement command (a plain `approved` reply no longer releases it) | No |
-| `full` | Runs every step, implementation included, and leaves the changes in the working tree, nothing staged | No |
+| `worktree` | Runs the steps of `next-steps.md` up to the plan boundary, prints the plan path and `Waiting for approval`, then waits until you run the printed implement command (a plain `approved` reply no longer releases it). For the stage `plan`: The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement. | No |
+| `full` | Runs every step, implementation included, and leaves the changes in the working tree; the commands it runs may stage `.dev/tasks/` and nothing else is staged | No |
 | `full` with `--submit` | Does the same, then commits, pushes a feature branch to `origin` and opens a PR through `/sc:pr-submit --monitor 3` | Yes; never merges |
 | `none` | Stops after the comments: no worktree, no agent. You run `.dev/issues/<N>/next-steps.md` yourself from this checkout | No |
 

### docs/designs/sc-issue-claim-pipeline-flag.md
diff --git aa/docs/designs/sc-issue-claim-pipeline-flag.md b/docs/designs/sc-issue-claim-pipeline-flag.md
index dbd3f38da..e0f31407b 100644
--- aa/docs/designs/sc-issue-claim-pipeline-flag.md
+++ b/docs/designs/sc-issue-claim-pipeline-flag.md
@@ -229,8 +229,8 @@ Arguments `--number <N> --source <D> --level worktree|full [--submit]`. Output `
 | Block | Required statements |
 |---|---|
 | `common` | You were started by `/sc:issue --claim <N>`. Read `.dev/issues/<N>/issue-summary.md` and `.dev/issues/<N>/next-steps.md`. Run each step of `next-steps.md` in order by invoking its command through the Skill tool in this session, never by reading a command file and never inside a subagent. `next-steps.md` names the model tier it was written for; if this session runs on a lower one, say so in your first message. Never merge anything and never push to `master` or `main`. |
-| `worktree` | Follow the steps up to the `Plan boundary` line of `next-steps.md`. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`. When the plan exists, print its path and `Waiting for approval`, then wait. A human approves only by running the printed implement command (a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`); after that, run the remaining steps, still with no commit, push or `/sc:pr-submit`. |
-| `full` | Run every step through the last one. Leave the changes in the working tree, stage nothing, and finish by printing `git status --short`. |
+| `worktree` | Follow the steps up to the `Plan boundary` line of `next-steps.md`. Do not run `/sc:implement`, `/task`, `git commit`, `git push` or `/sc:pr-submit`. When the plan exists, print its path and `Waiting for approval`, then wait. A human approves only by running the printed implement command (a prompt whose first line starts `/sc:implement`, `/sc:task` or `/task`); after that, run the remaining steps, still with no commit, push or `/sc:pr-submit`. For the stage `plan`: The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement. |
+| `full` | Run every step through the last one. Leave the changes in the working tree and stage nothing yourself (the commands you run may stage `.dev/tasks/`), and finish by printing `git status --short`. |
 | `submit` | The owner asked for the commit and push by passing `--submit`. After the last step: check that no PR is already open or merged for this branch; commit with a conventional-commit message, staging `.dev/tasks` and the changed files, never anything under `.claude/` and never `.dev/issues/`; push the current feature branch to `origin` (never `master`); run `/sc:pr-submit --monitor 3 --head <branch> --title "..." --body "..."`. Never merge. |
 
 The `full` and `common` blocks never contain the tokens `/sc:pr-submit`, `git push`, `git commit` or `--monitor`; only the `worktree` block (as a prohibition) and the `submit` block (as the instruction) do. A test pins this.

### docs/designs/issue-watcher-status-pipelines.md
diff --git aa/docs/designs/issue-watcher-status-pipelines.md b/docs/designs/issue-watcher-status-pipelines.md
index 02042fdb0..5a39e6765 100644
--- aa/docs/designs/issue-watcher-status-pipelines.md
+++ b/docs/designs/issue-watcher-status-pipelines.md
@@ -186,6 +186,8 @@ Levels: none, worktree, full, full submit. Stages: research, spec, plan, impleme
 
 What the levels mean: `full` also implements without a commit or a push: it runs every step of `next-steps.md` through the last one, including `/sc:implement` when the chain reaches it, ignores the `Plan boundary` line, makes no pull request and does not waive command-owned safety stops; the commands it runs may stage `.dev/tasks/` and nothing else is staged; `full` with `--submit` adds the regression gate, one commit, a push of the feature branch and a pull request through `/sc:pr-submit --monitor 3`, and never merges. Manual versus watcher: the steps of a manual claim come from the recommended chain and its level may be picked from the issue; the steps of a watcher claim come from the stage table and its level is the Pipeline value.
 
+Status moves mirror progress. A stage chain runs only inside one agent session. After In review, a person's move to Research, Spec, Plan or Debug does not start a new run; the coordinator sends that stage's command into the live session. The watcher launches once per approval and re-arms only for Implement.
+
 ### 14.5 Progress files and the coordinator's moves
 
 All progress files are inside the issue's worktree, under `.dev/issues/<N>/`.

### tests/skills/test_issue_protocol.py
diff --git aa/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 1e05f2794..15b4cf68c 100644
--- aa/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -2534,3 +2534,42 @@ def test_the_full_sentence_is_not_in_the_launch_prompt_and_no_stale_full_text_re
         for base in (ROOT / "src", ROOT / "docs"):
             for path in base.rglob("*.md"):
                 assert stale not in path.read_text(encoding="utf-8"), (stale, path)
+
+
+_PLAN_STAGE_OUTPUT = (
+    "The agent writes the tasklist package and its result file and stops; "
+    "a person moves the Status to Implement."
+)
+
+
+def test_the_plan_stage_final_output_text_is_the_same_in_three_places():
+    for path in (
+        REFS / "claim.md",
+        ROOT / "docs/user-guide/commands.md",
+        ROOT / "docs/designs/sc-issue-claim-pipeline-flag.md",
+    ):
+        assert _PLAN_STAGE_OUTPUT in _text(path), path.name
+    claim = _text(REFS / "claim.md")
+    written = next(ln for ln in claim.splitlines() if "- `written`:" in ln)
+    before, rest = written.split("For `worktree`:", 1)
+    worktree, full = rest.split("For `full`:", 1)
+    # the plan-stage sentence is a clause of the worktree part; the pinned
+    # "waits for a person" stays in that part only
+    assert _PLAN_STAGE_OUTPUT in worktree and _PLAN_STAGE_OUTPUT not in before + full
+    assert "waits for a person" in worktree
+    assert "waits for a person" not in before + full
+
+
+def test_section_14_4_says_status_moves_mirror_progress_and_the_coordinator_continues():
+    design = _text(ROOT / "docs/designs/issue-watcher-status-pipelines.md")
+    section = design.split("### 14.4", 1)[1].split("### 14.5", 1)[0]
+    assert (
+        "Status moves mirror progress. A stage chain runs only inside one agent session. "
+        "After In review, a person's move to Research, Spec, Plan or Debug does not "
+        "start a new run; the coordinator sends that stage's command into the live "
+        "session. The watcher launches once per approval and re-arms only for Implement."
+    ) in section
+    assert "only the agent's chain starts the next stage" not in design
+    # the continuation it names is the contract's own rule
+    contract = _text(ROOT / "src/superclaude/core/WORKER-CONTRACT.md")
+    assert "Continuation of a person's move out of In review" in contract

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
