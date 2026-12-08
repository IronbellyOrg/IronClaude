733ca4fd96cbdf1c2cdfabfa34697b8a3fbb51bf
Review one task for spec compliance.

Task brief: ## Task 1: Add section 14.1.2 "Permission-mode record" to the runbook

Edit `docs/designs/issue-watcher-setup.md`: insert a new `#### 14.1.2 Permission-mode record` after the paragraph that starts `You commit the record as` and before `### 14.2 Permissions of the launched session`, with the text of edit E4 in the design (spec R-1 to R-6). It defines the session kinds `claim`, `worker` and `coordinator`; the row fields (session kind, session id or "unavailable", timestamp with timezone, launch method `hand` or `poll`, evidence reference, acceptance reference, verdict); the five verdicts `bypass (at launch)`, `default`, `other: <mode>`, `conflict`, `unobserved`; what is never evidence (missing flag, missing `mode=` item, the hook fallback, environment values, source code, launch receipt, absence of prompts); the exact-token rule that names `--allow-dangerously-skip-permissions` as not bypass; the ban on reading the process environment; the rule that the `claim` row with launch method `poll` stays `unobserved` until the first real cycle after `enabled` is `true`; and the existing worker row (2026-11-17, `docs/designs/issue-pipeline-fu1.md` section 6, line a, Orca 1.4.245, throwaway issue 452).

Acceptance criteria:
T1.AC1: Run before the edit: `grep -n "^#### 14" docs/designs/issue-watcher-setup.md` shows only 14.1.1, so the number 14.1.2 is free.
T1.AC2: `grep -c` over `docs/designs/issue-watcher-setup.md` returns at least 1 for each of: `session id`, `timezone`, `launch method`, `evidence reference`, `acceptance reference`, `bypass (at launch)`, `other: `, `conflict`, `unobserved`, `allow-dangerously-skip-permissions`; the table text names `claim`, `worker` and `coordinator` (spec AC-6).
T1.AC3: The new section states that the `poll` row stays `unobserved` until the first real cycle after enabling (spec AC-8) and cites `2026-11-17` for the worker row (spec AC-9).
T1.AC4: `grep -n "/proc/" docs/designs/issue-watcher-setup.md` prints nothing (spec AC-5, runbook half).
T1.AC5: `docs/designs/issue-watcher-live-test.md` still does not exist (spec AC-17).

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 733ca4fd96cbdf1c2cdfabfa34697b8a3fbb51bf
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher-setup.md b/docs/designs/issue-watcher-setup.md
index 7577e3e58..055addb2c 100644
--- a/docs/designs/issue-watcher-setup.md
+++ b/docs/designs/issue-watcher-setup.md
@@ -618,6 +618,36 @@ These are owner-run commands, not commands run by the implementation. Replace an
 
 You commit the record as `docs/designs/issue-watcher-live-test.md`. The design and the implementation do not write it. The design says only "one owner-run launch on a test issue" and does not say how to run it while `enabled` is `false`. Launch it by hand with the Orca CLI while `enabled` is still `false`, and say in the record exactly how you did it. Do not run a real `once` with `enabled` set to `true` for the test: such a cycle examines up to 10 candidates and launches the first eligible one, which need not be the test issue, and the safeguards of section 8.6 (list the issues that carry both labels first, keep the kill switch of section 9 at hand) apply only once the test has passed. `enabled` changes to `true` only in section 8.6.
 
+#### 14.1.2 Permission-mode record
+
+The live test records the permission mode of every session kind it starts, in a table in `docs/designs/issue-watcher-live-test.md`. The agent that runs the test writes the rows from what it observed. You give your go and any acceptance in chat and write no file.
+
+Session kinds: `claim` (started by the launch command, `orca agent launch --agent claude`), `worker` (started by the coordinator with `orca orchestration worker-start`), and `coordinator` (`COORD-<RepoName>`) when the test starts one. A row for one kind never covers another kind.
+
+Write one row for each session kind and each observation, with these fields:
+
+- session kind;
+- session id, or another demonstrated terminal or session association; write "unavailable" when there is none, and never infer one from timing;
+- timestamp with timezone;
+- launch method: `hand` or `poll`;
+- evidence reference: the argv line, the in-session indicator text or the raw hook value, exactly as seen;
+- acceptance reference: the line of `docs/designs/issue-pipeline-fu1.md` that covers this kind, or "none";
+- verdict.
+
+The verdict is exactly one of these:
+
+- `bypass (at launch)`: the argv of the live `claude` process (for example `ps -o args= -p <pid>`) holds the token `--dangerously-skip-permissions` or the token pair `--permission-mode bypassPermissions`, or the in-session indicator shows bypass. It says nothing about later changes.
+- `default`: only an explicit in-session observation of default mode on that session, or a raw hook payload of that session that holds `permission_mode: "default"`.
+- `other: <mode>`: an explicit other mode read from the argv or the indicator, for example `acceptEdits` or `plan`.
+- `conflict`: two sources you read disagree. Record both values and pick neither.
+- `unobserved`: no acceptable source was read. Say what was tried.
+
+Never take a verdict from a missing flag, a missing `mode=` item in the session-context envelope, the hook's fallback to `default`, an environment value, the ccsession or Orca source, the launch receipt, or the absence of prompts. Match tokens exactly: `--allow-dangerously-skip-permissions` is not bypass. Do not read the process environment, because it can carry auth tokens; both ccsession knobs (`CCSESSION_PERMISSIONS`, `CC_CLAUDE_FLAGS`) end up on the argv.
+
+A `hand` row answers only the hand launch. The watcher's own launch is a `poll` launch, which this test must not run (section 14.1). The record therefore keeps a `claim` row with launch method `poll` and verdict `unobserved` until the first real cycle after `enabled` is `true`, and says so.
+
+The worker already has a row from 2026-11-17: kind `worker`, launch method `hand`, verdict `bypass (at launch)`, cited from `docs/designs/issue-pipeline-fu1.md` section 6, line a (Orca 1.4.245, throwaway issue 452). The claim row starts as `unobserved`.
+
 ### 14.2 Permissions of the launched session
 
 The launch command carries no permission flag; a test pins it to its 12 elements with nothing extra (threat T10). So the session runs in its default, interactive mode, which keeps a human between the session and any write. That matters because the session reads text that anyone with comment access can write: the claim reads the issue's title, body and comments (risks R13 and R18). The rules are:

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
