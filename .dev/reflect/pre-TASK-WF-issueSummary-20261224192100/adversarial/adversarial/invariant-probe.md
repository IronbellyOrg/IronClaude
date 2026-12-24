# Invariant Probe Results

## Round 2.5: fault-finder analysis

I found six problems, all still open in the plan with the six agreed fixes applied. I checked them by reading the code and ran no tests.

Paths used below:
- Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1700/.dev/tasks/to-do/TASK-WF-issueSummary-20261224-191500/TASK-WF-issueSummary-20261224-191500.md`
- "Scan" file (lists open worker questions): `/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/sweep/asks.py`
- "Record" file (saves those questions): `/home/coder/workspaces/worktrees/IronClaude/issue-1700/src/superclaude/cli/asks/decision_ingest.py`

**INV-001 | guard condition | UNADDRESSED | HIGH**
- **Assumption:** any leftover text from reading a job's output file is the job's answer.
- **Failure:** the read itself can fail, or find nothing. A missing file gives an error message. An empty file gives a Claude Code placeholder such as an "empty contents" reminder or "(Bash completed with no output)". An unchanged file can give a "file unchanged" notice. All are non-empty and are not receipts, timeouts or Orca notices, so a successful job would close the question with no answer.
- **Evidence:** scan file 278-287 and 455-458; plan line 64. None of the agreed conditions requires the read itself to succeed.
- **Fix:** require the read result not to be an error, strip reminder blocks, reject the placeholder texts, and test an empty output file.

**INV-002 | state variable | UNADDRESSED | HIGH**
- **Assumption:** a background job notice affects only how questions are joined.
- **Failure:** for a question the worker printed as a `DECISION NEEDED:` line, the notice still counts as a person's reply, so the question disappears from the scan. A late question file then cannot join it and is marked "never announced". The plan only tests an announcement made by shell command. This also breaks the plan's own rule that a notice answers nothing (line 22).
- **Evidence:** scan file 96 and 114 (notices are not in the machine-text list at 44-52); plan line 20 keeps this behaviour.
- **Fix:** ignore notices in the printed-question check too (scan file 114), leave the machine-text list unchanged, and add a test with a printed announcement.

**INV-003 | count divergence | UNADDRESSED | MEDIUM**
- **Assumption:** the "already pending from an earlier read" check can match a printed copy to its shell question the same way the scan does.
- **Failure:** the scan compares a one-line copy by first line, ignoring letter case. The record file's existing comparison is case-sensitive over the whole block, so reusing it still records some copies twice. The saved pending entry also drops the "question could not be read exactly" flag, so a badly read question could hide a real printed one.
- **Evidence:** scan file 853-877; record file 877-885 and 915-923.
- **Fix:** reuse the scan's copy rule and keep that flag in the pending entry.

**INV-004 | collection boundary | UNADDRESSED | MEDIUM**
- **Assumption:** a late output file holds either check replies or an ask result.
- **Failure:** one background command can check for replies and then ask. Replies printed above the send receipt are older than the question. The current code splits the text at the receipt, but the plan does not say the late read does. Because the new question is already waiting when the job notice arrives, an old reply can close it.
- **Evidence:** scan file 450-454; plan line 62.
- **Fix:** apply the same split to late text and add a test.

**INV-005 | interaction effect | UNADDRESSED | MEDIUM**
- **Assumption:** Orca never returns, in a later check, a reply already given to a resumed question. I did not verify this.
- **Failure:** with questions A and B open, resuming A closes A but does not mark A's reply as used. If a later check or late read shows that reply, it closes B.
- **Evidence:** scan file 462-468.
- **Fix:** treat a reply whose text equals an answer already returned by resume as used, and test it with two open questions.

**INV-006 | sufficiency | UNADDRESSED | MEDIUM**
- **Assumption:** real transcripts look like the made-up test data: the output path sentence, the job notice stored as an ordinary user message, the exit code line, and Read line numbers.
- **What would prove the plan insufficient:** a real worker whose job notice is stored as another record type (the scan drops those), with no exit code line in the output file. The late answer then never closes the question, although every new test passes. A worker that collects output with `tail`, `grep` or the task output tool would also stay open.
- **Evidence:** scan file 72-78; plan lines 60-64 and 69.
- **Fix:** build one test from a real captured transcript of a background ask and check, which needs no paid run.

I raised nothing new against agreed fixes 4 (which results get the structured-answer rule) and 6 (the combined test run). I did not inspect real transcripts, so INV-005 and INV-006 rest on unverified behaviour of Orca and Claude Code, and the placeholder wording in INV-001 comes from my knowledge of Claude Code, not from this repository.

## Summary
- Total findings: 6, all UNADDRESSED; HIGH 2 (INV-001, INV-002), MEDIUM 4, LOW 0
