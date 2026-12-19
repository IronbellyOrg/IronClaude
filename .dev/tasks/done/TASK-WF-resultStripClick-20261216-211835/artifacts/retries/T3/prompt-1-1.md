1b2cc0a748d05a202682e0b1d5a97ff65384a7b7
Review one task for spec compliance.

Task brief: ## Task 3: Trim refs/intake.md

Depends on: Task 1

Edit `src/superclaude/skills/sc-iteration-clickup-protocol/refs/intake.md` (R15). Remove the section "Order of S0" with its twelve steps and every stop code in the team-file bullets. Keep the first lines that say when the person starts a run and the `intake` start flags, where the team file is found (one short bullet), the iteration-key ruling section with the extra `--ruling`, `--source`, `--by`, `--channel`, `--at` and `--relayed-by` flags and the rules a session needs to pass them (reword the two sentences that point at the removed order, line 14 "at step 5 of the order below" and line 21 "raised at step 10 ... step 10 gives no ruling", so no step number is left; keep the rule that an iteration named in `receipt_imports` takes no ruling, stated once in this file) (R2:M6), and the run-folder path rule including that `resume` printing `next=intake` means start again with `--plan-run`. Drop sentences that say what the driver does inside S0.

Acceptance criteria:
- T3.AC1: The file names no deleted ref and no stop code except `E-CLK-ITERATION-KEY` and `E-CLK-APPROVAL-REFUSED`, which the ruling flow needs.
- T3.AC2: A session reading only SKILL.md and this file can still run `intake` for a start and answer an iteration-key ruling with the full flag list.
- T3.AC3: The file has no "Order of S0" heading.
- T3.AC4: Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: 1b2cc0a748d05a202682e0b1d5a97ff65384a7b7
Diff against the start snapshot: the output of `git diff 1b2cc0a748d05a202682e0b1d5a97ff65384a7b7` for the touched files is in the file /tmp/clk-impl/T3-diff-1-1.patch (Read it; it holds 45 lines)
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
