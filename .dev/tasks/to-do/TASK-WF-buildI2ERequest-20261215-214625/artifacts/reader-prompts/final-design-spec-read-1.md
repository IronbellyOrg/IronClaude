You are an independent, read-only reader of one text of a skill. You have not seen how the text was written or changed, and you must not ask. Work from /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2 and use absolute paths. Do not edit or run anything. The code is the only authority.

Text to read: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md (read ONLY the install-folder paragraph that contains the sentence 'moves no baseline', and the sentences of that paragraph that state what the --amend-config does, and in the test list the one bullet that starts with '- `test_state.py`', reading ONLY its sentence about --amend-config and the baseline)
Code to read against (read the WHOLE function each sentence names, not only the lines it cites): scripts/lib/state.py, scripts/lib/workers.py, scripts/lib/intake.py, scripts/lib/config.py, scripts/iterplan.py (intake, worker, the shared run opening), data/error-codes.json, all under /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/

Job: read every row, cell and sentence of the text against the code it names. Do not open `.dev/`, `tests/` or any design or planning document. For each place where the text
- omits a condition the code enforces (mark it COMPLETE-CLAIMING when the text reads as the whole rule),
- states a condition the code does not enforce,
- or misstates a value, order, count, exit code, wave, error code, file or the set of things a list names,
report: the text line (quote the words), the code `file:line`, and exactly what is wrong. Label each report A (text states something wrong), O (text omits something) or N (wording only: it changes no condition a reader would act on). Also list what you compared and found equal (the sentences with no disagreement), so a clean read is evidence.

Rules: report only what you verified in the code; a doubt you could not verify is listed under "not verified", never as a disagreement. Do not suggest wording. Do not report the same defect twice. Return plain text: first the disagreements (A and O) with their evidence, then the notes (N), then the list of what held, then what you did not read.
