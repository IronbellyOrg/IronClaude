8b726ac93d64145dcfe88b7576cc2be52d0fdf91
Review one task for spec compliance.

Task brief: ## Task 12: Correct the developer guide sentence

Depends on: Task 2

Edit `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md` (R21), the bullet for `sc-iteration-clickup-protocol` near line 712: replace "It is a router `SKILL.md` with one ref per step" by wording true of the new shape (a `SKILL.md` with a few refs for the steps the session performs itself, one driver script, closed data files and templates), and keep the rest of the bullet (design page, test files) correct against the files that exist. Check `docs/user-guide/commands.md` section `/sc:iteration-clickup` for any sentence that names a deleted ref or a removed behaviour and correct it only if found. Before `make sync-dev`, remove the nine mirror files named in Task 2 from `.claude/skills/sc-iteration-clickup-protocol/refs/` with `rm` of each named file, because `sync-dev` only copies and `verify-sync` reports a mirror file with no source as drift; this is the one allowed change under `.claude/` (B2).

Acceptance criteria:
- T12.AC1: The bullet names only test files that exist after Tasks 8 to 10.
- T12.AC2: `grep -rn "one ref per step" docs/developer-guide` finds nothing for this skill.
- T12.AC3: `make lint-architecture`, `make sync-dev` and `make verify-sync` complete without a new error from this skill's files.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: 8b726ac93d64145dcfe88b7576cc2be52d0fdf91
Diff against the start snapshot: the output of `git diff 8b726ac93d64145dcfe88b7576cc2be52d0fdf91` for the touched files is in the file /tmp/clk-impl/T12-diff-1-1.patch (Read it; it holds 13 lines)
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
