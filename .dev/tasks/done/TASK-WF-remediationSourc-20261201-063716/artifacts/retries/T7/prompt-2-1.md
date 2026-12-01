f29421e4e00e6b1966e519694c82c9b01309e841
Review one task for spec compliance.

Task brief: Task 7 (T7) of the plan /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/TASK-WF-remediationSourc-20261201-063716.md (package folder: /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/ ; the token ./artifacts/ means that folder plus artifacts/). Task text:

"Replay the PR 964 verdict through the old and the fixed script in an isolated harness

Depends on: Task 4

Look for the saved evidence.md and verdict of the PR 964 closeout (the evidence step prints a dir= value under a private temporary directory); if they exist, use them. If they cannot be recovered, reconstruct the PR 964 records with the fake gh harness: a merged target PR 964 and its linked PR records, with the files tests/skills/test_model_alias_policy.py and docs/reference/model-aliases.md listed under PR 964 among enough other file records to put the parsed table above the 17.6 KB failure step, and a done verdict citing those two files; label the replay as reconstructed. Write the replay as a pytest file at ./artifacts/t7-replay.py (task-owned evidence, not added to the repository suite) that runs the old script (a copy of the skill directory made from git show of the commit before this change) and the fixed script through the same harness with no live writes. Record the evidence table size first. Write the outcome to ./artifacts/t7-replay.md."

Acceptance criteria (ids in source order):
T7.AC1: ./artifacts/t7-replay.md states whether the artifacts were recovered or reconstructed, the evidence table size in bytes, the old-script result (expected: refusal with why=no_verdict) and the fixed-script result (expected: ISSUE settled) for both cited files, and that no live GitHub, issue or Orca write happened.
T7.AC2: ./artifacts/t7-replay.py runs with uv run pytest and its result matches the table in t7-replay.md.

Global constraints:
- Keep set -u -o pipefail at src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh line 34. Do not add set -e, and do not add a blanket "|| true".
- Text in settle.sh, comments included, must hold no em dash, no en dash, no "/home/", no "src/superclaude" and none of the words banned by test_settle_script_source_scan and test_scripts_hold_none_of_the_forbidden_commands in tests/skills/test_closeout_protocol.py.
- Edit only src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh, tests/skills/test_closeout_protocol.py, tests/commands/test_closeout_command.py, tests/skills/test_worker_contract.py (one row, Task 4) and, optionally, docs/designs/sc-closeout.md. The .claude mirror copies come from make sync-dev and are never staged.
- The new tests build their evidence with the existing fake gh harness (Scratch, make_world, add_extra_pr); nothing writes to a real GitHub issue, report entry or Orca task.
- The existing tests that must stay green: test_settle_script_source_scan, test_scripts_hold_none_of_the_forbidden_commands, test_verdict_cites_only_facts_in_the_evidence (case a_file_the_pr_does_not_list), test_verdict_with_cited_facts_that_are_in_the_evidence_passes (it holds the existing truncated-list case) and every test in tests/commands/test_closeout_command.py.
- Plugin delivery parity follows Option A (record and pin the absence of a plugin mirror) unless the issue owner records Option B; the plan does not add a plugin copy.
- Line 616 and the write-verb table: branch (a) is recorded. The line 616 conversion stays, because the issue asks for all 15 pipelines, and the one pinned row for that line in tests/skills/test_worker_contract.py (WRITE_VERB_CLASSIFICATION, key text at line 3589) is replaced with the new line text. This departs from the Files list of ./source.md, which omits that test file. If the issue owner prefers branch (b), line 616 is kept as it is: remove it from Task 4 and mark its row of the Task 8 audit table 'kept: its text is pinned by the write-verb test', before Task 4 starts.

Start sha: f29421e4e00e6b1966e519694c82c9b01309e841
Diff against the start snapshot: (this task changes no tracked file; its output is the set of untracked task-owned files readable by path under /home/coder/workspaces/worktrees/IronClaude/issue-970/.dev/tasks/to-do/TASK-WF-remediationSourc-20261201-063716/artifacts/ : t7-replay.py, t7-replay.md, t7-replay-run.log (regenerated after the fix), t7-recovered/evidence.md and t7-recovered/done-verdict.md (byte copies of the saved artifacts of the live PR 964 closeout in /tmp/sc-closeout-IronbellyOrg__IronClaude__964.38jUEM/). Run the replay yourself from the repository root with: PYTHONPATH=. uv run pytest <package>/artifacts/t7-replay.py -s -v -p no:cacheprovider)

Delta diff from the previous reviewed tree (empty on the first review): the change since the previous reviewed tree, in untracked files:
t7-replay.py line 72:  -    return len(out.encode("utf-8")) + 1   /   +    return len(out.encode("utf-8"))
t7-replay.md line 7:  -  ... awk program): 45652 bytes.   /   +  ... awk program, trailing newline included, which is what the here-string hands to grep): 45651 bytes.
t7-replay-run.log: regenerated by a re-run (6 passed); its RESULT lines now carry table_bytes=45651.

Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B2 ac=T7.AC1 at=./artifacts/t7-replay.md:7 anchor=src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:562 chk=n,y,n,n family=measured-value-off-by-one fix=remove the "+ 1" at t7-replay.py:72, rerun to regenerate t7-replay-run.log, and change 45652 to 45651 at t7-replay.md:7 covers="the evidence table size in bytes" first=A1 origin=new: The reported size, 45652, is one byte too high. table=$(awk ...) drops the trailing newline and the here-string adds one back, so grep receives 45651 bytes, the same as the awk output that t7-replay.py:72 already measures before adding 1.

Saved-probe re-check hit locations (may be empty): ./artifacts/t7-replay.md:7, ./artifacts/t7-replay.py:62 and :145 (locations of the saved read-only search for the table size figure; locations only, no evidence that an AC is met)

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
