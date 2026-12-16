e23178fe6d737ca0d00585217dd8ffd357cff8ab
Review one task for spec compliance.

Task brief: ## Task 1: Rewrite SKILL.md to the exemplar shape

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md` (removals R1 to R6 of `./source.md`, template item 2). Keep the frontmatter (`name: sc:iteration-clickup-protocol`, the same `allowed-tools` value, a description that says what the skill does) and the eight headings in their present order: Files of this skill, Rules, Steps, The three waits, Result block, Error handling, Will Do, Will Not Do. Keep Will Do and Will Not Do bullets word for word as they are (the command's Boundaries must stay equal). Shorten the rest: the Files table keeps one row per file or group with a short "Loaded or used" cell and drops the rows of the nine refs Task 2 deletes (errors, files, read, derive, rollover, handmade, import, approve, apply); Rules keep the worker check, driver verbs only, the one short rule that builds `--run <state root>/<key>/runs/<run id>`, never Read the owner files, never touch the token, start the text worker only after `texts --prepare` printed `ok`, person-run only. Steps keep the three start forms one line each, the step table with verb and ref, and one sentence for S5 to S8 that says they are not built in this version and that an approval line or ruling other than the iteration key is answered with "Approvals are not built in this version, so nothing can be approved and nothing is written to ClickUp." and no verb runs. The three waits keep the three `DECISION NEEDED:` cases without the driver reasons, plus one short sentence each for a block whose `stop` is null with `reason=unexpected` (say the run ended unexpectedly and relay the block) and for a call from the planning skill's wave 13 (it prints the block and ends with no `DECISION NEEDED:` line, because the wait travels in the contract file) (R2:M5). The Result block section is one or two sentences pointing at `refs/return-contract.md`. Error handling: one lead sentence that tells the session to print the told sentence of the code from `data/error-codes.json` (read that file; it holds exit, kind, steps, meaning and told for each code) plus the detail the `ITERCLICK` line gave, and relay the block unchanged and last; then the table with columns Scenario, Codes, What the session does, one short sentence per row. Remove the paragraph after the table about every verb that takes `--run` and the paragraph that says refs/errors.md holds every code.

Acceptance criteria:
- T1.AC1: Every code in `data/error-codes.json` appears in the Codes column of the Error handling table exactly once, and the table names no other `E-CLK-` code, so `check_error_codes` of `tests/skills/test_iteration_clickup_protocol.py` (the data side) holds.
- T1.AC2: SKILL.md names no file that does not exist after Task 2, and the Files table lists every file of the skill folder except SKILL.md (checked by `check_file_table`).
- T1.AC3: SKILL.md no longer states exit codes, which verb writes which file, per-code resume or take-over rules, or the key list of the result block; each of those lives in the driver, `data/error-codes.json` or `refs/return-contract.md`.
- T1.AC4: The Will Do and Will Not Do sections are unchanged, so `tests/commands/test_iteration_clickup_command.py` `test_boundaries_match_the_skill_will_do_and_will_not` passes.
- T1.AC5: No path under `src/superclaude` and no wide dash is in the file.
- T1.AC6: Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: e23178fe6d737ca0d00585217dd8ffd357cff8ab
Diff against the start snapshot: the output of `git diff e23178fe6d737ca0d00585217dd8ffd357cff8ab` for the touched files is in the file /tmp/clk-impl/T1-diff-2-1.patch (Read it; it holds 158 lines)
Delta diff from the previous reviewed tree (empty on the first review): see the file /tmp/clk-impl/T1-delta-2-1.patch
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T1.AC3 at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:89 anchor="per-code resume or take-over rules" chk=y,n,n,n family=ac3-per-code-rules fix=cut the clause after "relay the block" in the RUN-LOCKED row so the row reads "Stop and relay the block" first=A1 origin=new: the RUN-LOCKED row still says "a lock left by a session that ended is moved only by --take-over with the person's quoted words".
F1.2 sev=blocking trigger=B1 ac=T1.AC3 at=src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:91 anchor="per-code resume or take-over rules" chk=y,n,n,n family=ac3-per-code-rules fix=remove "; a plan that changed after S0 needs a new --plan-run" from line 91, and from line 96 the clauses on how the person settles E-CLK-UNMAPPED-MATCH first=A1 origin=new: per-code new-run and resume rules remain in the table cells.
Saved-probe re-check hit locations (may be empty): src/superclaude/skills/sc-iteration-clickup-protocol/SKILL.md:55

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
