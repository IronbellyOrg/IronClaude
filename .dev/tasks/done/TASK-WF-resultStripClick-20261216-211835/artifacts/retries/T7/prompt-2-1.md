35c130c1479fd3cb00d8ead97611d59f79e41182
Review one task for spec compliance.

Task brief: ## Task 7: Trim the command file

Depends on: Task 1

Edit `src/superclaude/commands/iteration-clickup.md` (R19). In the forms table cut the "What it does" cells to one short sentence each (what the form starts or reads, no driver behaviour). Remove from Outputs the sentence about which run files start as stubs. Do not change the frontmatter, the title line, the section order, Usage, Examples, STOP rules, Boundaries (Will and Will Not word for word), Activation or Related Commands.

Acceptance criteria:
- T7.AC1: `uv run pytest tests/commands/test_iteration_clickup_command.py -q` passes with the positive checks (frontmatter, title, section order, Activation, usage flags and table forms, removed flags, STOP rules, worker stop, boundaries equal to the skill's).
- T7.AC2: The file is still paired with the skill for `make lint-architecture` (Activation names `sc:iteration-clickup-protocol` and both paths).
- T7.AC3: Start state: none, launch path unchanged: src/superclaude/commands/iteration-clickup.md:77
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: 35c130c1479fd3cb00d8ead97611d59f79e41182
Diff against the start snapshot: the output of `git diff 35c130c1479fd3cb00d8ead97611d59f79e41182` for the touched files is in the file /tmp/clk-impl/T7-diff-2-1.patch (Read it; it holds 26 lines)
Delta diff from the previous reviewed tree (empty on the first review): see the file /tmp/clk-impl/T7-delta-2-1.patch
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=src/superclaude/commands/iteration-clickup.md:35 anchor="cut the \"What it does\" cells to one short sentence each (what the form starts or reads, no driver behaviour)" chk=n,n,n,y family=forms-table-cell-length fix=Cut the --plan-run cell to one short sentence, for example "Starts a new run from an approved planning run and ends at the preview" first=A1 origin=new: The --plan-run cell still has two sentences, and the second one (the one accepted ruling and its wording) is driver behaviour; the --resume cell (line 36) adds behaviour (what --refresh re-reads, who may use --take-over); the --status cell ends with "writes one status file and prints the result block".
Saved-probe re-check hit locations (may be empty): src/superclaude/commands/iteration-clickup.md:21
src/superclaude/commands/iteration-clickup.md:27
src/superclaude/commands/iteration-clickup.md:36
src/superclaude/commands/iteration-clickup.md:50
src/superclaude/commands/iteration-clickup.md:90
src/superclaude/commands/iteration-clickup.md:97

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
