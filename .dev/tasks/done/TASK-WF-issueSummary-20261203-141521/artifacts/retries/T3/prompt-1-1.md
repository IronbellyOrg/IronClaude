2ec12ce55047e92028dc9228b40c5e74069fed1d
Review one task for spec compliance.

Task brief: ## Task 3: Replace the stale reason in the manual-launch output of claim.md

In `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, "Final output", item 3, bullet `written` (line 191 at origin/integration `27e91dc2d`), the text "never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty" gives only a mechanism. Read `src/superclaude/core/WORKER-CONTRACT.md` (Git and GitHub ownership, line 301) and `src/superclaude/cli/issue_pipeline/handoff.py` (lines 528 and 623) first, then state the real rule in one clause: the Full Submit go is the owner's Pipeline value plus an approval in the `Approved` field for that issue, only a governed agent started from that handoff carries it, and a hand launch carries no go, so a manual launch never passes `--submit`. Keep the rest of the bullet (the `launch --number <N> --source <D> --level <L>` form for level `worktree` or `full`, the open-handoff warning and the `Level:` line instruction) and the `--submit` sentence for level `full` ("It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges.") unchanged.

Acceptance criteria:
- The `written` bullet of `src/superclaude/skills/sc-issue-protocol/refs/claim.md` explains the ban by the missing go (Pipeline value plus an `Approved` approval, carried only by the handoff-started governed agent) and no longer rests on "the coordinator starts level `full-submit` through the handoff duty" alone.
- `tests/skills/test_issue_protocol.py::test_the_full_sentence_and_the_manual_versus_watcher_sentence_are_in_five_files` and `test_the_plan_stage_final_output_text_is_the_same_in_three_places` still pass, and `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 1085 (the retired manual path note) does not contradict the new wording.

AC ids: T3.AC1 = bullet 1; T3.AC2 = bullet 2
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: 2ec12ce55047e92028dc9228b40c5e74069fed1d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 9144210ae..8fd014a4a 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -188,7 +188,7 @@ Print, in this order:
 1. The `next-steps.md` path. For `--pipeline none` print no `Worktree:` line (none was created), skip item 2 and print only the `--pipeline none` line of item 3. Otherwise print `Worktree: <path> (<status>)`, adding `, matched by <match_key>` when `match_key` is not null (a newly created worktree has none). For `match_key` `basename` or `branch` add "reused a worktree not created by /sc:issue". For `record` after `W-ORCA-LIST-FAILED` add "unverified: Orca could not be listed".
 2. "`.dev/issues/<N>/` in the worktree is untracked: do not stage it" only when `tracked_known` is true and `tracked_files` is empty. When `tracked_known` is false, print nothing about tracking. Add "run `make sync-dev` there first" when `<wt>/.claude/` is absent and a step of `next-steps.md` needs a primitive that is not synced into the worktree.
 3. The handoff result:
-   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the coordinator starts level `full-submit` through the handoff duty). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
+   - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand: the Full Submit go is the owner's Pipeline value plus an approval in the `Approved` field for that issue, only the governed agent that the coordinator starts from the handoff carries it, and a hand launch has no such go). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `worktree` with the stage `plan`: "The agent writes the tasklist package and its result file and stops; a person moves the Status to Implement." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "It commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
    - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
    - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
    - A handoff written with `--outcome blocked` (Wave 5 step 4b): print no `Level:` line and not the sentence that the coordinator starts the agent; print the stored reason and the settle command (`superclaude issue-pipeline handoff-mark <D> --issue <N> --handoff-id <id> --expect-revision <rev> --to settled`, ids from `handoff-show`), and say that the same claim is then re-run by hand.


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor): tests/skills/test_issue_protocol.py splits claim.md line 191 on "For `worktree`:" and "For `full`:" (lines 2545-2560) and pins _FULL_SENTENCE and _MANUAL_VS_WATCHER; docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:1085 describes the retired manual launch path. No other file contains the edited clause.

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
