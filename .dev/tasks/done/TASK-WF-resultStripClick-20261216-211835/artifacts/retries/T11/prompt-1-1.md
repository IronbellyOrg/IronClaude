a4d9391f4d6ce65ca920ec5a1ca6b08c7c7490c2
Review one task for spec compliance.

Task brief: ## Task 11: Trim the restating tables of the design page

Depends on: Task 2

Edit `docs/designs/sc-iteration-clickup.md` (R20). Replace by one sentence each, naming where the truth is: the table of section 5.2 "Every file" (the driver writes the files; the one-writer rule and the sentence after the table stay); the exit-code paragraph and the table of section 11.3 "All 32 codes" (the codes, exits, kinds, steps and told sentences are in `data/error-codes.json`; keep the closing paragraph on where the exit numbers came from only if it records a design decision, otherwise shorten it); in section 14 the exit-code paragraph of "Rules every verb follows", the table "Verb and arguments" (keep one line each for the verbs the driver does not have: `ruling approve`, `ruling add`, `apply`, the write half of `probe` and `probe --cleanup`, which that table alone records), and the section 14 table of library modules and public functions (not the section 4 table "Library modules, one owner per outside system", a design decision that stays) (R2:M4). Correct section 11's statement that the codes live in three places and the mentions of `refs/errors.md`, `refs/files.md` and the other deleted refs found by `grep -n "refs/" docs/designs/sc-iteration-clickup.md`; also correct the file tree at lines 204-206 (the deleted refs listed without `refs/`) and "one ref per step group" at lines 204 and 241, and update the row of `tests/skills/test_iteration_clickup_protocol.py` at line 1263 and the paragraph "How the size checks were replaced" at line 1289, which describe checks Task 8 removes (R2:M3). Keep every decision, reason, open question and departure of the page. Do not edit `.dev/brainstorms/20261210-iteration-clickup-skill/design-spec.md`.

Acceptance criteria:
- T11.AC1: `grep -n "refs/\(errors\|files\|read\|derive\|rollover\|handmade\|import\|approve\|apply\)" docs/designs/sc-iteration-clickup.md` prints nothing.
- T11.AC2: The page has no section 11.3 table of the 32 codes, no section 5.2 table of the files of a run, no section 14 table of the verbs with their stops or of the library modules; the section 4 library table stays, and the not-built verbs keep their one line each (R2:M4).
- T11.AC3: Section numbers and headings of the page are unchanged, so references such as "section 11.3" and "section 14" in the rest of the page still resolve.
Global constraints: - The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), the data files, the templates and every driver and library test under `tests/skills/iteration_clickup/` are not changed, except the one test file named in Task 10. Their tests must still pass.
- Delete, do not move. No new file, no new section, no new rule, no size number used as a limit in any file or test. A sentence that is removed but is the only place a needed session behaviour is stated is replaced by one short sentence in the place the exemplars put it.
- Edit only `src/`, `tests/` and `docs/`. The `.claude/` mirrors are produced by `make sync-dev` and are not edited by hand, except that Task 12 removes the mirror copies of the nine deleted refs (B2).
- Plain English, no wide dashes (en or em) in any file written.
- The removal list R1 to R24 and the template of `./source.md` sections 1 and 2 are the scope. Sections 3 to 8 of the source (counts, check rounds, test output, deviations, not verified) are the builder's report and are written by the person running this plan, outside these tasks.
Start sha: a4d9391f4d6ce65ca920ec5a1ca6b08c7c7490c2
Diff against the start snapshot: the output of `git diff a4d9391f4d6ce65ca920ec5a1ca6b08c7c7490c2` for the touched files is in the file /tmp/clk-impl/T11-diff-1-1.patch (Read it; it holds 292 lines)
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
