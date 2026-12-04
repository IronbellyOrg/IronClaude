24a06acdf5276ccccd2956542ce40ff6777c3325
Review one task for spec compliance.

Task brief: ## Task 5: Label row F12 and the opening baseline line consistently

Depends on: Task 1

In `docs/designs/issue-closeout-coordinator-route.md`, the opening paragraph (line 3) declares the baseline `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` and says "every line number below is a line of that commit's file". Row F12 of the facts table (line 26) cites `handoff.py:525-528,623` as "lines on this branch, after the A5 change" and marks `WORKER-CONTRACT.md:300` and `launch-prompt.md:46-53,80-86` as "(this branch)". Make the two agree: state in line 3 that F12 is the one row that cites files after PR 1125, at `origin/integration` commit `27e91dc2d3e70d3da4e1c62e165f54983313793e` (name the commit in F12 in place of "this branch"), and re-read `src/superclaude/cli/issue_pipeline/handoff.py`, `src/superclaude/core/WORKER-CONTRACT.md` and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` so every line number F12 quotes is correct for that commit. Do not change any other row, decision or section of the design.

Acceptance criteria:
- `grep -n "this branch" docs/designs/issue-closeout-coordinator-route.md` finds no match in row F12 or line 3, and the file names commit `27e91dc2d3e70d3da4e1c62e165f54983313793e` as the source of F12's line numbers.
- Each line number cited in F12 was read in the named file at that commit and points at the text F12 claims (SUBMIT_AUTHORIZED, the A5 sentence of WORKER-CONTRACT.md, the `submit` and `result` blocks of launch-prompt.md).

AC ids: T5.AC1 = bullet 1; T5.AC2 = bullet 2
Global constraints: - Text only. `src/superclaude/cli/issue_pipeline/handoff.py` (`SUBMIT_AUTHORIZED = True`) and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` keep their behavior; no code change.
- The corrected text must not widen approval: the Full Submit go stays limited to a governed work agent at level `full-submit` running `/sc:pr-submit --monitor 3` in its own top-level session; every other worker and the coordinator stay barred, and a merge, a force push and a push to the default or a protected branch stay uncovered.
- Edit `src/superclaude/` sources only; never stage or edit anything under `.claude/` (run `make sync-dev` only if a later step needs the dev copy).
- Find each sentence by its content, because the line numbers in the issue have moved.
Start sha: 24a06acdf5276ccccd2956542ce40ff6777c3325
Diff against the start snapshot: diff --git a/docs/designs/issue-closeout-coordinator-route.md b/docs/designs/issue-closeout-coordinator-route.md
index 060915fa7..3fbfbc92a 100644
--- a/docs/designs/issue-closeout-coordinator-route.md
+++ b/docs/designs/issue-closeout-coordinator-route.md
@@ -1,6 +1,6 @@
 # Coordinator route after a merge: closeout, unfinished work and cleanup (issue 771)
 
-Status: design, revised 2026-12-01 after the owner's three answers and all four follow-up confirmations, and revised again 2026-12-01 13:37 after the owner's ruling on the review of the plan (section 8, item 5); no open items remain. Nothing here is implemented. Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` (read 2026-12-01); this checkout is master-derived, so every line number below is a line of that commit's file.
+Status: design, revised 2026-12-01 after the owner's three answers and all four follow-up confirmations, and revised again 2026-12-01 13:37 after the owner's ruling on the review of the plan (section 8, item 5); no open items remain. Nothing here is implemented. Baseline: `origin/integration` at `2eba2d81fabbfcc8e437470500e4b21cbb446237` (read 2026-12-01); this checkout is master-derived, so every line number below is a line of that commit's file, except row F12 of section 2: it cites files after PR 1125 (the A5 change), so its line numbers are lines of `origin/integration` at `27e91dc2d3e70d3da4e1c62e165f54983313793e`.
 
 Grounding: `index_state: fresh` (`codegraph_status` only, checked 2026-12-01T05:27:22Z, with a note that 173167 references are unresolved from an interrupted index run); no lookup tool was used, so every claim below rests on Grep/Read of the files named. Not run: tests, closeout, cleanup, any GitHub write.
 
@@ -23,7 +23,7 @@ After a person merges an issue's pull request, nothing tells the coordinator wha
 | F9 | `/sc:issue --plan` (named in `docs/designs/sc-closeout.md` D22) is not in `src/superclaude/commands/issue.md` on this baseline, so unfinished work cannot be routed through it. | `git grep -e '--plan' origin/integration -- src/superclaude/commands/issue.md` |
 | F10 | `continue.md` is an Implement-stage continuation request for a tasklist, not a closeout result. | `WORKER-CONTRACT.md:325` |
 | F11 | A coordinator instruction to an agent goes through `orca terminal send` only when the idle-prompt probe shows an idle, empty prompt; the instruction is closed text, and "issue text never enters an instruction the coordinator sends"; the agent reads issue text itself and treats it as data. A worker is never told to pass its plan boundary without an approval row. | `WORKER-CONTRACT.md:322-327` |
-| F12 | A launched agent at level `full-submit` writes its pull request number: the owner approved amendment A5 on 2026-12-03 (issue 771) and `SUBMIT_AUTHORIZED` is `True`, so the `submit` block of the launch prompt opens the pull request through `/sc:pr-submit --monitor 3` and the `result` block writes the `pull_request:` line. Level `full` opens no pull request and level `worktree` bans `/sc:pr-submit`. D1 therefore runs as soon as a `full-submit` agent finishes. | `src/superclaude/cli/issue_pipeline/handoff.py:525-528,623` (lines on this branch, after the A5 change); `src/superclaude/core/WORKER-CONTRACT.md:300` (this branch); `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:46-53,80-86` (this branch) |
+| F12 | A launched agent at level `full-submit` writes its pull request number: the owner approved amendment A5 on 2026-12-03 (issue 771) and `SUBMIT_AUTHORIZED` is `True`, so the `submit` block of the launch prompt opens the pull request through `/sc:pr-submit --monitor 3` and the `result` block writes the `pull_request:` line. Level `full` opens no pull request and level `worktree` bans `/sc:pr-submit`. D1 therefore runs as soon as a `full-submit` agent finishes. | `src/superclaude/cli/issue_pipeline/handoff.py:525-528,623` (lines at `27e91dc2d3e70d3da4e1c62e165f54983313793e`, after the A5 change); `src/superclaude/core/WORKER-CONTRACT.md:300` (same commit); `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:46-53,80-86` (same commit) |
 
 ## 3. Decisions (as answered by the owner, section 8)
 


Codegraph context:
index_state: fresh
checked_at: 2026-12-03T14:18:30Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1144
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1144
call codegraph only when index_state: fresh, never to widen scope
Q2b dependents (Grep, floor): no file under src or tests references docs/designs/issue-closeout-coordinator-route.md. The F12 line numbers were re-read by the implementer: handoff.py:525-528 (SUBMIT_AUTHORIZED comment and assignment) and 623 (refusal), WORKER-CONTRACT.md:300, launch-prompt.md:46-53 (block:submit) and 80-86 (block:result).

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
