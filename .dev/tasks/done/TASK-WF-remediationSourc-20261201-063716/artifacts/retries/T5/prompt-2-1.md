86b07d16ec535f86f9318484d8515b8fd5ca4928
Review one task for spec compliance.

Task brief: Task 5 (T5) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Add the static early-exit-pipe scan test to tests/skills/test_closeout_protocol.py

Depends on: Task 4

Add test_settle_script_has_no_early_exit_pipe_from_printf to tests/skills/test_closeout_protocol.py next to test_settle_script_source_scan. It reads SETTLE text and fails for any non-comment line in which a printf writer is piped into an early-exit reader: grep with any flag group containing q or --quiet, head with -n or a number, or awk whose program holds exit. It must not flag grep with a file argument (lines 163, 169, 173, 183 and 320 of settle.sh) or command-writer pipelines that remain. The test text and docstring must not contain an em dash, an en dash or any banned word of the source scans if the test file is also scanned by them."

Acceptance criteria (ids in source order):
T5.AC1: The test passes on the fixed settle.sh with zero hits.
T5.AC2: Running the same pattern against the old script text (git show of the commit before this change, for example HEAD:src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh) reports the status-consuming sites, and the result is written to ./artifacts/t5-old-script-scan.log.
T5.AC3: make lint reports no new error for tests/skills/test_closeout_protocol.py.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: 86b07d16ec535f86f9318484d8515b8fd5ca4928
Diff against the start snapshot: (git diff of the start snapshot tree against the working tree, limited to src and tests; one tracked file changed, tests/skills/test_closeout_protocol.py, new block at lines 1264 to 1297 holding EARLY_EXIT_PIPE, early_exit_pipes and test_settle_script_has_no_early_exit_pipe_from_printf. The start snapshot already holds Tasks 1 to 4. Untracked task-owned evidence files, readable by path under /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/ : t5-old-script-scan.log (re-run after the fix) and t5-old-script-scan.py. Read the live test file for the exact text; in the file the backslash sequences inside the triple-quoted strings are written as \\n and \\t.)

The block as it stands now:

EARLY_EXIT_PIPE = re.compile(
    r"printf\b[^|]*\|\s*(?:grep(?:\s+-[A-Za-z]+)*\s+(?:-[A-Za-z]*q[A-Za-z]*|--quiet)\b"
    r"|head\s+-(?:n\s*)?\d|awk\b[^|]*\bexit\b)"
)

def early_exit_pipes(text: str) -> list[tuple[int, str]]:
    return [
        (n, line.strip())
        for n, line in enumerate(text.splitlines(), 1)
        if not line.lstrip().startswith("#") and EARLY_EXIT_PIPE.search(line)
    ]

def test_settle_script_has_no_early_exit_pipe_from_printf() -> None:
    (five positive samples: grep -Fxq, grep -F -q, grep -Fx --quiet, awk with exit, head -n 1; four negative samples: grep -q with a file argument, printf into awk without exit, a here-string grep, a comment line; then the assert that the live script has zero hits)

Delta diff from the previous reviewed tree (empty on the first review): the change since the previous reviewed tree:

--- tests/skills/test_closeout_protocol.py
-    r"printf\b[^|]*\|\s*(?:grep\s+(?:-[A-Za-z]*q[A-Za-z]*|--quiet)\b"
+    r"printf\b[^|]*\|\s*(?:grep(?:\s+-[A-Za-z]+)*\s+(?:-[A-Za-z]*q[A-Za-z]*|--quiet)\b"
 (and two new positive samples in the old tuple)
+        """if ! printf '%s\\n' "$t" | grep -F -q -- "$x"; then""",
+        """if ! printf '%s\\n' "$t" | grep -Fx --quiet -- "$x"; then""",

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=tests/skills/test_closeout_protocol.py:1268 anchor="grep with any flag group containing q or --quiet" chk=n,n,n,y family=regex-first-flag-group-only fix=change the grep branch to scan every flag group before the pattern, for example grep(?:\s+-[A-Za-z]+)*\s+(?:-[A-Za-z]*q[A-Za-z]*|--quiet)\b, and add a grep -F -q sample to the old tuple covers="grep with any flag group containing q or --quiet" first=A1 origin=new: The regex only tests the first flag group after grep. Probe by the reviewer: printf '%s\n' "$t" | grep -F -q -- "$x" and printf '%s\n' "$t" | grep -Fx --quiet -- "$x" are not flagged. (The reviewer wrote the id F5.1; the orchestrator records it as F1.1: k=1, j=1.)

Saved-probe re-check hit locations (may be empty): tests/skills/test_closeout_protocol.py:1267, :1277, :1284 and :1294 (hits of the saved read-only search for EARLY_EXIT_PIPE and the grep -Fxq samples; they are locations only and no evidence that an AC is met)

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
