9bf622307e89cef6d03da89670551d4ebf3c2afa
Review one task for spec compliance.

Task brief: ## Task 7: Update the watcher design document

Depends on: Task 1

Edit `docs/designs/issue-watcher.md` with edits E11 to E14 of the design (spec R-3, R-10, R-13): on the deployment gate line (line 33) replace `records the session's permission mode` with `records the permission mode of each session kind it starts` and replace the sentence that says the owner commits the record with the sentence that the agent that runs the test writes it with the owner's go given in chat; on the T10 row (line 673) extend `Deployment gate; no permission flag in the argv` with `; the mode itself is the recorded verdict per session kind (runbook section 14.1.2)` and leave the test column unchanged; on the FU-1 row (line 860) append `; trace Orca's default agent arguments`. The FU-6 row (edit E14) is Task 8, because it is part of DROP.

Acceptance criteria:
T7.AC1: `grep -n "owner commits that record" docs/designs/issue-watcher.md` and `grep -n "the session's permission mode" docs/designs/issue-watcher.md` print nothing (spec AC-7 and AC-12, design half).
T7.AC2: `grep -n "^| FU-1 |" docs/designs/issue-watcher.md` prints a line containing `default agent arguments`.
T7.AC3: The T10 row no longer gives `no permission flag in the argv` as the whole mitigation and its test column still says `launch argv equality test (12 elements, no extra flag)`.
T7.AC4: The FU-9 row of `docs/designs/issue-watcher.md` is unchanged.

Global constraints: - Documentation only. Nothing under `src/` or `tests/` changes. `launch_argv` stays 12 elements and `retry_argv` 14 (`src/superclaude/cli/issue_watch/launch.py`), and every T10 assertion in `tests/issue_watch/test_launch.py` and `tests/issue_watch/test_security_invariants.py` stays byte-identical (spec R-16).
- The edit text comes from `.dev/brainstorms/20261201-081956-issue-818-permission-mode/design.md` (edits E1 to E15, each applied by text, not by line number) and the requirements R-1 to R-16 in `.dev/brainstorms/20261201-081956-issue-818-permission-mode/merged-requirements.md`.
- Open owner decision on item 2: the issue asks that a second approver be refused or flagged, but the merged brainstorm recommends DROP (no block, no flag; the rule is deleted, the real risk is written down as a proposed residual risk, and FU-6 is re-keyed to #722). The owner said yes to DROP in chat on 2026-12-01 at 13:37, so the second-approver rule is dropped as this plan is written and the owner gates on Tasks 4, 5, 6 and 8 are cleared. The DROP edits are Task 4, the heading, sentence and R19 row of Task 5, Task 6 and Task 8.
- Open owner decisions D-1 to D-4 of the merged requirements (delivery route, whether a settings-only bypass entry proves bypass, the automatic path that enables without the record, acceptance for later session kinds) follow the spec defaults in every task. None is decided here.
- Item 1 is met by the rule and table the runbook defines; the live-test record file `docs/designs/issue-watcher-live-test.md` is not created by this work (the agent that runs the live test creates it), and no observation or acceptance is written on the owner's behalf.
- No GitHub write is made. `.dev/issues/` is not staged by this work.
Start sha: 9bf622307e89cef6d03da89670551d4ebf3c2afa
Diff against the start snapshot: diff --git a/docs/designs/issue-watcher.md b/docs/designs/issue-watcher.md
index 21423db16..debb8e3bb 100644
--- a/docs/designs/issue-watcher.md
+++ b/docs/designs/issue-watcher.md
@@ -30,7 +30,7 @@ The binding requirements are `.dev/brainstorms/20261107-064825-github-issue-watc
 | This design doc, plus `docs/designs/issue-watcher-setup.md` (label, approver and scheduler setup, operator runbook) | The Coder template and its `coder_script` cron (FU-2) |
 | `_assumed_shape` JSON fixtures standing in for unverified GitHub and Orca reply shapes | Writes to GitHub of any kind (NG-2), Project writes (NG-3) |
 
-**Deployment gate (spec section 1; T10).** No cron entry is enabled and `enabled` stays `false` until an owner-run live test (FU-1) shows the prompt running as a slash command, records the session's permission mode, and replaces every `_assumed_shape` fixture with captured replies under which `tests/issue_watch/` still passes. The owner commits that record as `docs/designs/issue-watcher-live-test.md`; neither this design nor its implementation writes it.
+**Deployment gate (spec section 1; T10).** No cron entry is enabled and `enabled` stays `false` until an owner-run live test (FU-1) shows the prompt running as a slash command, records the permission mode of each session kind it starts, and replaces every `_assumed_shape` fixture with captured replies under which `tests/issue_watch/` still passes. The agent that runs the test writes that record as `docs/designs/issue-watcher-live-test.md` from what it observed, with the owner's go given in chat; neither this design nor its implementation writes it.
 
 ## 2. Binding decisions
 
@@ -670,7 +670,7 @@ The worst case is therefore 120 s of reads, then a 120 s launch, ending at 240 s
 | T7 | `host` (`socket.gethostname()`) and `login` on every line | `audit.py` | audit schema test |
 | T8 | 0600/0700; `created_at` floor; exit 6 on damage | `record.py` | `test_record.py`, truncated and missing fixtures |
 | T9 | Only G1 to G7 forms | `github.py` | `FakeRunner` exits 99 on any other argv; NFR-002 prefix test |
-| T10 | Deployment gate; no permission flag in the argv | runbook | launch argv equality test (12 elements, no extra flag) |
+| T10 | Deployment gate; no permission flag in the argv; the mode itself is the recorded verdict per session kind (runbook section 14.1.2) | runbook | launch argv equality test (12 elements, no extra flag) |
 | T11 | Closed audit schema; stderr capped at 500 bytes and kept out of audit lines | `runner.py`, `audit.py` | `test_no_text.py` with a `PWNED-TITLE` stderr |
 | T12 | `max_candidates`, call cap, day cap, exit 4 at 100 | `cycle.py`, `record.py` | `test_cycle.py` budget and acceptance tests |
 | T13 | `lstat`, `S_ISREG`, `st_uid`, mode `& 0o022 == 0`, line regex, at least one ID | `cycle.validate_approvers` | `test_cycle.py` (0664, empty, foreign owner, login line, symlink) |
@@ -857,7 +857,7 @@ The implementer records each UNVERIFIED answer in the matching `_assumed_shape`
 
 | Id | Item | Trigger |
 |---|---|---|
-| FU-1 | Live test; replace every `_assumed_shape` fixture | before any cron entry |
+| FU-1 | Live test; replace every `_assumed_shape` fixture; trace Orca's default agent arguments | before any cron entry |
 | FU-2 | Cron `"0 */5 * * * *"` (six fields, seconds first) | after FU-1 and the shadow run |
 | FU-3 | Fine-grained token scope | when the owner moves off the CLI login |
 | FU-4 | Alerting after three bad cycles | sink chosen |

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
