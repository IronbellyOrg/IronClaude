ce5ca38f97574e6bd10d7888bcfd784f7458c9a2
Review one task for spec compliance.

Task brief: ## Task 4: Check the M-5 and M-6 leftovers and delete the design page statements about missing files

Depends on: Task 3

Edit `docs/user-guide/commands.md` (only the table row of `/sc:iteration-clickup`, and only if a statement in it is false) and `docs/designs/sc-iteration-clickup.md`. Source sections: Part D and Part E.

Part D: the user guide table row must say the run folder, the iteration records under `state_root` and one return contract file are written and nothing to ClickUp or GitHub; the design page paragraph "The protocol file" in section 4 must match the headings of `SKILL.md` (Files of this skill, Rules, Steps, The three waits, Result block, Error handling, Will Do, Will Not Do). Change a statement only if it is false; record in Task 5 what you found.

Part E: find each of the 13 statements by its text and delete exactly these and nothing else:
- Row D7 (about line 70): the clause "`test_inv001_fresh_state_root.py` pins it" with its leading "; ".
- Row of `templates/build/close-comment.md` (about line 261): the name `test_no_delete_no_time.py` and its separating comma in the "Checked by" cell.
- Row of `templates/build/probe-results.md` (about line 266): the name `test_no_delete_no_time.py` and its separating "; " in the "Checked by" cell.
- The pre-create search paragraph (about line 508): the third part, the clause with `test_inv001_fresh_state_root.py`, and change "three parts" to "two parts" with the "; and" moved so the sentence reads correctly; and delete the last sentence of the paragraph, the one that starts "The test's cases:" and ends "plans zero creates." (F3: it lists the cases of the deleted test; it is on the same line, so the count of changed places stays 13). Leave "each pinned by a test" (about line 1000) as it is: it speaks of the six differences of `lib/clickup_api.py`, not of a deleted test (F3).
- The crash-point table lead-in (about line 512): the parenthesis "(each row is a case of `test_reconcile_resume.py`)".
- The receipt paragraph (about line 534): the parenthesis "(a case of `test_reconcile_resume.py`)", keeping the full stop.
- Section 14 (about line 1002): the whole sentence that starts "`test_no_delete_no_time.py` proves this statically" and ends "`refs/` and `templates/` are not matched."
- Section 16 table (about lines 1172, 1174 and 1175): the three whole rows whose first cell is `test_no_delete_no_time.py`, `test_reconcile_resume.py` and `test_inv001_fresh_state_root.py`.
- Row "C-0 write half" (about line 1253): the item `test_no_delete_no_time.py` and one comma in "Builds (files)", and in "Accepted when" the clause "`test_no_delete_no_time.py` passes, ..." up to "before the create);" with its trailing "; ".
- Row "C-2 Push with journal" (about line 1256): the clause "`test_inv001_fresh_state_root.py` passes;".
- Risk row 2 (about line 1339), "Mitigation" cell: the clause "`test_no_delete_no_time.py` with its static scan ..." up to its trailing "; ".

Do not touch the lines the audit lists as not candidates (about lines 119, 111, 639, 103 and 198).

Acceptance criteria:
- T4.AC1: `grep -c "test_no_delete_no_time\|test_reconcile_resume\|test_inv001_fresh_state_root" docs/designs/sc-iteration-clickup.md` prints 0.
- T4.AC2: Each design page table row that was edited has the same number of cells as the rows around it, and the whole table rows of section 16 are gone with their neighbours intact.
- T4.AC3: `git diff --word-diff docs/designs/sc-iteration-clickup.md`, counting changed rows and lines and not hunks, shows 13 changed places in all: three whole rows removed (section 16) and ten lines shortened in place, one of them also changing "three parts" to "two parts" with the moved "; and" (F2).
Global constraints: - Edit only under `src/superclaude/` (never `.claude/`), plus `docs/user-guide/commands.md`, `docs/designs/sc-iteration-clickup.md` and the result file `.dev/brainstorms/20261210-iteration-clickup-skill/result-strip-clickup.md`.
- The driver (`src/superclaude/skills/sc-iteration-clickup-protocol/scripts/`), its data files and its templates are not changed.
- Plain English, no em dash and no en dash, and no size number written as a limit in any new text.
- Edit a file only after reading it; find each statement by its text and use the line numbers of the source only as a hint.
Start sha: ce5ca38f97574e6bd10d7888bcfd784f7458c9a2
Diff against the start snapshot: the output of `git diff ce5ca38f97574e6bd10d7888bcfd784f7458c9a2` for the touched files is in the file /tmp/clk-impl/T4-diff-1-1.patch (Read it; it holds 93 lines)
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
