7c160c86413c635e0b9f30fff640c427cb30639c
Review one task for spec compliance.

Task brief: ## Task 3: Rewrite the 14.2 mode paragraph, acceptance bullet and record bullet

Depends on: Task 2

Edit `docs/designs/issue-watcher-setup.md` section 14.2 with edits E5, E6 and E7 of the design (spec R-7, R-8, R-11): replace the paragraph that says the session `runs in its default, interactive mode, which keeps a human between the session and any write` with the text that the argv pin does not fix the mode, names what decides the mode (Orca's Claude command and its environment, `CC_CLAUDE_FLAGS`, Claude Code settings, and ccsession's default of `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default`), cites the worker observed with bypass on 2026-11-17, and says the claim session's mode is unread; replace the acceptance bullet so the agent records the owner's chat acceptance in `docs/designs/issue-pipeline-fu1.md` as the one home; replace the `Record the mode you saw` bullet so it points at section 14.1.2 and moves the trace of Orca's default agent arguments to FU-1. Leave the `Default: no override.` bullet and the 2026-11-14 acceptance bullet unchanged. Also edit section 15.3 of the same file (the FU-1 half of edit E10): the FU-1 row gains `; trace whether Orca applies default agent arguments to a launched agent`, with its "When" cell unchanged. This half is not DROP-dependent, so the line 628 pointer to FU-1 is never left dangling.

Acceptance criteria:
T3.AC1: `grep -n "^| FU-1 |" docs/designs/issue-watcher-setup.md` prints a line that contains `default agent arguments` (spec AC-4, FU-1 half).
T3.AC2: `grep -n "default, interactive mode" docs/designs/issue-watcher-setup.md` and `grep -n "keeps a human between" docs/designs/issue-watcher-setup.md` print nothing (spec AC-1 and AC-2).
T3.AC3: `grep -n "recording that acceptance in the live-test record" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-10).
T3.AC4: The 14.2 paragraph cites `docs/designs/issue-pipeline-fu1.md` with the date `2026-11-17` for the worker observation.

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 7c160c86413c635e0b9f30fff640c427cb30639c
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 67d4df04e..a8738ab9f 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -650,12 +650,12 @@ The worker already has a row from 2026-11-17: kind `worker`, launch method `hand
 
 ### 14.2 Permissions of the launched session
 
-The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10). So the session runs in its default, interactive mode, which keeps a human between the session and any write. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:
+The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10), and the retry command to 14. That pins the argv, not the mode. The mode comes from Orca's Claude command and its environment (when that command is `ccsession-orca`, ccsession adds `--dangerously-skip-permissions` unless `CCSESSION_PERMISSIONS=default` is set), from `CC_CLAUDE_FLAGS`, and from Claude Code settings. The worker the coordinator starts was observed with `--dangerously-skip-permissions` on 2026-11-17 (`docs/designs/issue-pipeline-fu1.md`, section 6, line a). The mode of the claim session that the watcher launches has not been read. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:
 
 - **Default: no override.** Do not add a permission flag or a default argument to the launch.
-- **A bypass mode needs your written acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk in writing. This runbook suggests recording that acceptance in the live-test record.
+- **A bypass mode needs your acceptance.** Any mode that skips permission prompts is allowed only after you have accepted the risk, in chat. The agent records the acceptance in `docs/designs/issue-pipeline-fu1.md`, which is the one home for acceptances.
 - **Owner acceptance recorded 2026-11-14.** The owner's written words: "Yes, first test session runs with permission checks off". It names the first test session only. Since 2026-11-17 the first session is the claim, which ends after its comments (design decision D2, superseded 2026-11-14 and again 2026-11-17), and the second session is a worker the coordinator starts, with no launch-level guard for the one test issue (owner decision Q34, guard G1). This acceptance is not assumed to cover that worker or the loss of the guard: give your acceptance for both in chat, where the agent records it in `docs/designs/issue-pipeline-fu1.md`; see section 8.5.
-- **Record the mode you saw.** Owner check: the design asks to trace whether Orca applies its own default arguments to a launched agent (follow-up FU-6). Read the mode off the session in the live test and do not assume it.
+- **Record the mode you saw.** Read the mode off each session kind in the live test with the rule of section 14.1.2, and do not assume it. Tracing whether Orca applies its own default arguments to a launched agent is part of FU-1 (section 15.3).
 - **Do not add a second approver before FU-6.** Per-actor permission checks inside the launched session are not built.
 
 ## 15. Residual risks and follow-ups
@@ -696,7 +696,7 @@ None of these is built by this work.
 
 | Id | Item | When |
 |---|---|---|
-| FU-1 | Live test; replace every `_assumed_shape` fixture | Before any cron entry (section 14) |
+| FU-1 | Live test; replace every `_assumed_shape` fixture; trace whether Orca applies default agent arguments to a launched agent | Before any cron entry (section 14) |
 | FU-2 | Cron entry `"0 */5 * * * *"` (six fields, seconds first), and a persisted `state_dir` if `$HOME` is not | After FU-1 and the shadow run |
 | FU-3 | Fine-grained token scope; confirm the `read:project` scope and the Project read with a workspace token. A GitHub label relay (option D) is the first fallback if workspace Project access fails | When you move off the CLI login |
 | FU-4 | Alerting on staleness, and after three bad cycles in a row; the sink is not chosen | When a sink is chosen |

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
