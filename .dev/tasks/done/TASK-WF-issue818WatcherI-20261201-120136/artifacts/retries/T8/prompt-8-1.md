ff0dc33990dded8cc638861188087b2a81fa8172
Review one task for spec compliance.

Task brief: ## Task 8: Re-key FU-6 in the watcher design document

Depends on: Task 7

Owner gate: cleared, the owner said yes to DROP on 2026-12-01 at 13:37; the FU-6 re-key is part of DROP.

Edit `docs/designs/issue-watcher.md` with edit E14 of the design (spec R-10): the FU-6 row (line 865) `| FU-6 | Launched-session permissions | before a second approver |` becomes `| FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |`.

Acceptance criteria:
T8.AC1: `grep -n "^| FU-6 |" docs/designs/issue-watcher.md` prints one line containing `#722`.
T8.AC2: `grep -in "second approver" docs/designs/issue-watcher.md` prints nothing (spec AC-3, design half).

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: ff0dc33990dded8cc638861188087b2a81fa8172
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index debb8e3bb..eb2b8dfd8 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -862,7 +862,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 | FU-3 | Fine-grained token scope | when the owner moves off the CLI login |
 | FU-4 | Alerting after three bad cycles | sink chosen |
 | FU-5 | ETag conditional reads | call budget pressure |
-| FU-6 | Launched-session permissions | before a second approver |
+| FU-6 | Per-actor permission checks in launched sessions | after #722 gives agents their own login |
 | FU-7 | Revisit D1 and D2 (D2 was revised twice: 2026-11-14 claim at its default level, then 2026-11-17 claim-only again, with a coordinator handoff) | spec section 2 conditions |
 | FU-8 | Automatic `--retry-launch` | C20 argv confirmed in FU-1 |
 | FU-9 | Approver role check (T14) | approver set grows |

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
