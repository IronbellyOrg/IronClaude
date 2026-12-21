1c4341cd838ac383d2f45c03dd3921b35b072457
Review one task for spec compliance.

Task brief: T5 "Align the guard reference, the state machine text and the developer page" (Depends on Task 3, Task 4). Edit three texts: src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md section 3 gets one sentence saying that the same open check runs without the guard through the Wave 6 open check of SKILL.md, keeping the tokens OPEN, pr_not_open, before push_decision and disabled that tests/pr_submit/test_merge_guard_protocol.py lines 172-177 pin; src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md gets one sentence after the pre-push exception paragraph (it ends at line 220) saying that the open check appends terminal_halted with reason pr_not_open and writes no push_decision record, using no gh or git word; docs/developer-guide/pr-submit-merge-guard.md gets one sentence under the heading When the guard acts saying that mode_off does not disable the universal open check. Then run make sync-dev so the project mirror copies the edited skill files and make verify-sync so it reports agreement.
Acceptance criteria:
- T5.AC1: The three sentences are present and name the Wave 6 open check and step 10(d) of the conflict publication reference where relevant
- T5.AC2: tests/pr_submit/test_merge_guard_protocol.py and tests/pr_submit/test_static_grep.py pass, so refs/state-machine.md still holds no gh or git word and the pinned tokens of refs/merge-guard.md are intact
- T5.AC3: make verify-sync reports that src and the project mirror agree, and no file of the mirror folder is staged
- T5.AC4: tests/skills/test_worker_contract.py passes, with a key for every new line of refs/merge-guard.md that matches the write-verb pattern
Global constraints: ## Constraints of the plan:
- Edit no sentence that tests pin: the Wave 6 line of src/superclaude/skills/sc-pr-submit-protocol/SKILL.md stays byte-identical (tests/pr_submit/test_merge_guard_protocol.py lines 682-687 and 849-857 and the key at tests/skills/test_worker_contract.py lines 3472-3475); the new SKILL.md text is a new bullet on its own line, and the step 10(a) read of src/superclaude/skills/sc-pr-submit-protocol/refs/conflict-mechanical.md stays unchanged.
- The helper in src/superclaude/pr_submit/fsm.py and every new line of src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md contain no gh or git word (tests/pr_submit/test_static_grep.py lines 136-147); the reads live in protocol prose, the decision in the pure helper.
- Reuse the existing stop code pr_not_open; add no second code. Use neither the deprecated heads option nor the exit-code option of the remote branch read: the exit-code form was measured to report a deleted branch as present when a decoy ref refs/heads/refs/heads/branch exists.
- Every new gh command keeps --repo "$REPO" (tests/pr_submit/test_static_grep.py lines 107-133); a line of SKILL.md that contains merge-guard or merge_guard holds no gh pr or gh api text (tests/pr_submit/test_merge_guard_protocol.py lines 652-666).
- Never push, never merge, and never stage the project mirror folder that make sync-dev fills; no change touches the other readers of ls-remote output (release.sh and promote.sh), which are a follow-up.
- Review the finished change with a reviewer that did not write it (the per-task review of the executor and the post-execution reflect gate); no waiver is recorded.
Start sha: 1c4341cd838ac383d2f45c03dd3921b35b072457
Diff against the start snapshot:
diff --git a/docs/developer-guide/pr-submit-merge-guard.md b/docs/developer-guide/pr-submit-merge-guard.md
index 5bcb122e6..c39136c20 100644
--- a/docs/developer-guide/pr-submit-merge-guard.md
+++ b/docs/developer-guide/pr-submit-merge-guard.md
@@ -27,4 +27,6 @@ The guard acts only at `--monitor 3` (`_MIN_ORDINAL = 3`, `merge_guard.py:45,418
 `--merge-guard off` also makes the skill print "Remediation is unprotected: --merge-guard off." once and make no draft-state call (`SKILL.md:241,327`).
 
+`mode_off` does not disable the universal open check: the Wave 6 open check of `SKILL.md` (and step 10(d) of `refs/conflict-mechanical.md` before a sync push) still reads the PR state and the head branch on origin before every remediation push and halts with `pr_not_open`, whatever `--merge-guard` says.
+
 ## The lifecycle of a guarded run
 
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
index 8f6662ba9..469f68cd6 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/merge-guard.md
@@ -156,6 +156,9 @@ Read with the script. The PR must show `OPEN`; otherwise halt `terminal_halted`
 `pr_not_open`, push nothing, and report the local commit `<target_sha>` that holds the fixes. This
 read applies whatever the guard phase is, including `disabled`, and at every ordinal that reaches the
-push. It comes in addition to the head check of the pre-push head guard, never in place of it. After
-the pre-push check comes the checkpoint of section 4.
+push. It comes in addition to the head check of the pre-push head guard, never in place of it. The
+same open check also runs without the guard (`--merge-guard off`), through the Wave 6 open check of
+`SKILL.md`, which reads the head branch on origin as well, and step 10(d) of
+`refs/conflict-mechanical.md` runs it before a sync push. After the pre-push check comes the
+checkpoint of section 4.
 
 ## 4. Checkpoint, final release and post-ready window
diff --git a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
index d29e2463c..68bf1aa51 100644
--- a/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
+++ b/src/superclaude/skills/sc-pr-submit-protocol/refs/state-machine.md
@@ -218,5 +218,8 @@ The merge guard's phases (`ENGAGE_PENDING`, `HELD`, `RELEASE_PENDING`, `RELEASED
 > `push_range_mismatch` and HALTs, and no `push_decision` record is written. The parent check applies
 > only when the cycle applied edits: a zero-edit cycle has no fix commit, so predicate (5) blocks its
-> push and the `push_decision` record is still written.
+> push and the `push_decision` record is still written. The open check that follows the head guard
+> (the Wave 6 open check of the SKILL, and step 10(d) of the conflict publication reference before a
+> sync push) is not a push decision either: a failure appends `terminal_halted` with reason
+> `pr_not_open` and writes no `push_decision` record.
 
 Predicate (5) closes the "announce-resolved with nothing actually changed" hole. The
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
