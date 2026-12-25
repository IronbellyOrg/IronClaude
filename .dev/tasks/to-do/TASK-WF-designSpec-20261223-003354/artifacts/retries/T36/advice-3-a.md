model: claude-opus-5-5 family: claude rung: top launch: opus
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T36.AC1 | Attempt 2 met it (review-2.md:5). The attempt failed on two false sentences in the same guide section: who starts the agents (review-2.md:8, attempt-2.diff:74 against src/superclaude/skills/sc-handoff-protocol/SKILL.md:15) and the code 2 row (review-2.md:9, attempt-2.diff:86 against src/superclaude/skills/sc-handoff-protocol/SKILL.md:134). | Restore the four docs files, replace the section text as in steps 2 to 10, then run the searches again and record them. |
| T36.AC2 | Attempt 2 met it (review-2.md:6). The test reads only the command file (tests/commands/test_handoff_command.py:11), so it cannot catch a false guide sentence. | Leave `src/` and `tests/` alone. Run the test again after the last edit. |
| T36.AC3 | Attempt 2 met it (review-2.md:7). The recorded checks do not compare the guide with the source (extras-2.log:1-4). | Run lint and sync again after the last edit and record what you see. Record `make test` as left to CI on the coordinator's authority. |

differs-by: every sentence of the guide section is set in advance from a source line and replaced in one pass, instead of patching only the sentences a reviewer flagged.

steps:

1. Restore the four docs files from the failed attempt:
   `git restore --source=742f63483425d463a3d4d54a08e83e3c6a5deed6 --worktree -- docs/user-guide/commands.md docs/developer-guide/coordinator-standing-interface.md docs/testing/v6.4.1/post-release-manifest.json docs/testing/v6.4.1/post-release-report.md`
   Make no further change to the last three (attempt-2.diff:10, :23, :36). All edits below are in `docs/user-guide/commands.md`, and its line numbers are those of the restored file.

2. Line 258, "When to use" (attempt-2.diff:61). This drops the "too large for one session" promise, which the command file does not make. Support: src/superclaude/commands/handoff.md:12 and docs/getting-started/upgrading.md:18-19.
   ```
   **When to use:** The coordinator restarts an agent in a worktree and gives the new agent a handoff document made from the prior agent's session log. Merging several logs, scoring and an unattended mode are a separate issue and are not part of this command. The command first shipped in 6.4.1.
   ```

3. Line 269, "How it works" (attempt-2.diff:74). This fixes F36.6. Support:
   - Roles of the program and the session: src/superclaude/skills/sc-handoff-protocol/SKILL.md:15 and :24.
   - Three at a time: SKILL.md:114.
   - Draft and review: SKILL.md:68 and :82.
   - Redaction before chunking: src/superclaude/cli/review/handoff_cmd.py:447-452.
   - Gateway: handoff_cmd.py:292.
   - Run folder: src/superclaude/commands/handoff.md:41.
   ```
   **How it works:** your session never reads the log. A helper program (`superclaude review handoff`) reads it, removes the secrets it recognizes, cuts the result into chunks and decides each next step. Your session starts the agents the program names and hands their replies back to it: first agents that summarize the chunks, up to three at a time, then an agent that writes a draft, then a review panel that checks the draft against the redacted log. The redacted log text is therefore sent to several models through the gateway. The run's working files go to the hidden folder `.handoff-runs/` beside the output.
   ```

4. Line 271, "Requirements" (attempt-2.diff:77). The program also requires the agent files. Support: src/superclaude/cli/review/handoff_cmd.py:292-309 and src/superclaude/cli/review/handoff/roles.py:213-224.
   ```
   **Requirements:** a session that runs against the gateway, and enough models that have passed the live route check recorded in the handoff roles file, with their agent files installed.
   ```

5. Line 273, "What it writes" (attempt-2.diff:79). Replace only the sentence "It states only what the log shows." The program cannot guarantee that; it checks marks and citations. Support: src/superclaude/cli/review/handoff/contract.py:102-113 and :198-201. The list of parts is correct (contract.py:36-44), and so is the secret warning (src/superclaude/cli/review/handoff/safety.py:39-40).
   ```
   Each bullet in these parts carries a mark (observed, reported or unknown) and cites log lines.
   ```

6. Line 275, "Result line" (attempt-2.diff:81). The old text called the result one last line and then described a second line. Support:
   - Line format: src/superclaude/cli/review/handoff/publish.py:498-518.
   - Meaning of PARTIAL: publish.py:228-236.
   - Gaps list: publish.py:347-349.
   - Missing program: src/superclaude/skills/sc-handoff-protocol/SKILL.md:25.
   ```
   **Result line:** the command ends by printing a line that starts `handoff:`. On success it says `status=COMPLETE` or `status=PARTIAL` (part of the log was not summarized by a model, which the document's Gaps section lists, or a reviewer failed once), and the next line is the document's absolute path. On failure it gives an exit code and a reason. If the `superclaude` command is not installed, you see the shell's error instead.
   ```

7. Lines 279 and 280, codes 0 and 2 (attempt-2.diff:85-86). The code 2 row fixes F36.7. An unchanged rerun writes nothing, so the code 0 row was also too narrow. Support:
   - Code 0: src/superclaude/skills/sc-handoff-protocol/SKILL.md:38 and src/superclaude/cli/review/handoff_cmd.py:413-428.
   - Code 2: SKILL.md:23, :128 and :134, and src/superclaude/cli/review/handoff/publish.py:58-62.
   - No conversation: src/superclaude/cli/review/handoff/intake.py:400-401.
   ```
   | 0 | The document was written, or the document of an earlier run was still current and was kept |
   | 2 | Wrong arguments; the log cannot be read, is empty or is a transcript with no conversation; the output folder cannot be written; or a step of the helper program itself failed (`reason=internal_usage`, which wrong arguments also give) |
   ```

8. Keep line 281, code 3, as it is (attempt-2.diff:87; publish.py:666-671). Replace lines 282 and 283, codes 4 and 5 (attempt-2.diff:88-89). Support:
   - Code 4: publish.py:664-665.
   - Code 5 causes: publish.py:192-217 and :656-661.
   - Time or token limit: src/superclaude/skills/sc-handoff-protocol/SKILL.md:67.
   - Diagnostic file: SKILL.md:131.
   ```
   | 4 | The final scan still found a secret, so the document was not written |
   | 5 | The result is not good enough to publish: too little was summarized or reviewed, a serious review finding stayed open, the draft could not be completed or fitted to the size limits, the document failed its final check, or the run reached its time or token limit first; nothing is written to the output path and the line names a diagnostic file |
   ```

9. Lines 284 and 285, codes 6 and 7 (attempt-2.diff:90-91). Code 6 also covers a missing agent file. Code 7 covers any change to the output file during the run, not only one by another run. Support: src/superclaude/cli/review/handoff_cmd.py:292-309, and publish.py:676-678 and :702-706.
   ```
   | 6 | The session is not on the gateway, a model the run needs has not passed the route check, or its agent file is not installed |
   | 7 | The output file was changed while the run was working, or edited since the last run |
   ```

10. Line 287, "It does not" (attempt-2.diff:93). The program does not judge whether a log says anything about the work. It refuses only an unreadable log, an empty log or a transcript with no conversation. Support: src/superclaude/cli/review/handoff/intake.py:131-134, :364-365 and :400-401, and src/superclaude/commands/handoff.md:46 and :48.
    ```
    **It does not:** change the log, the code or git, or write anything at the output path other than the handoff document; merge several logs, score a log or pick the most relevant one (the caller picks one log first); or write a document when the log cannot be read, is empty or is a transcript with no conversation (the result line gives the reason).
    ```

11. Leave the rest of the section as restored: the heading, the table row at line 47, the usage line and the two argument bullets. They match src/superclaude/commands/handoff.md:17-21.

12. Write `artifacts/t36-docs.md` again from fresh output of these three searches, and name all four changed docs files in it:
    - `grep -rn -i "temporary v0\|temporary-v0" docs`
    - `grep -rn "schandoff---session-log" docs`
    - `grep -rn -i "temporary.*handoff" docs`

13. Run these, then write the observed results to `artifacts/t36-offline-suite.txt`, with `make test` recorded as not run locally and left to CI on the coordinator's authority:
    - `uv run pytest tests/commands/test_handoff_command.py -v`
    - `uv run pytest tests/cli/test_coordinator_standing_interface_doc.py tests/docs -v`
    - `make lint`
    - `make verify-sync`

Not checked: I ran no command or test; this comes from reading the files only.
Risk for the coordinator: every model in the shipped roles file is still marked as not having passed the route check (src/superclaude/cli/review/data/handoff-roles.default.json:8-15). Until that changes, every real run ends with code 6. I left this out of the guide because it describes the current data, not the command.
