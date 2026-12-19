0ab9b74089bf9b5f160bbdea3fcef2e6690c42d8
Review one task for spec compliance.

Task brief: ## Task 6: Rewrite or cut the eight design page lines that describe deleted tests (B-3)

Edit `docs/designs/sc-iteration-plan.md` at the eight lines the check names, each rewritten or cut so that it says only what the two stripped tests do now (read `tests/skills/test_iteration_plan_protocol.py`, ten tests, and `tests/commands/test_iteration_plan_command.py`, nine tests, first). Delete, do not add. Line 279: the no-literal rule is enforced by a test in `tests/skills/test_iteration_plan_protocol.py` (drop the name `check_no_literals`). Line 571: the protocol test checks class A templates for the first line `Status: incomplete`, a fill marker and no marker of another class, class P for no stray `@@` and every name filled by a script, class B for no Status line and every `{{NAME}}` filled by a script; cut the sentence that says whether `card-file.md` and `links-report.md` fit the three-header rule is UNVERIFIED. Line 828 (R12): cut "One ref per built wave". Line 830 (R14): cut "Usage stops" and "command test", keeping the wave 0 config refusals and `test_config.py`. Line 852: say static checks of the folder and the command, not checks with paired negatives. Line 854: every example is a command line that uses only Usage flags. Line 855: rewrite to the checks of the ten protocol tests (frontmatter, headings and command paths; the nine result keys; the file table both ways; the error table against `data/error-codes.json` by code only; no source path, wide dash, Orca command, write verb, deny-listed name, literal or run of five digits outside code; the three template classes; the worker agent file, its tools and its guard), without the function names, the layout check, the paired negatives and the `check_*` names. Line 1195: cut "waves" from "files, codes, waves, keys".
Acceptance criteria:
- T6.AC1: Lines 279, 571, 828, 830, 852, 854, 855 and 1195 of `docs/designs/sc-iteration-plan.md` (as numbered at base 4cf7e6969) no longer name `check_no_literals`, `check_layout`, `check_file_table`, `check_error_codes`, `check_result_block`, `check_skill_md` or `check_templates_*`, no layout check of "the twelve built refs", no "paired negatives", no "usage stops" for the command test and no "waves" in the shapes the protocol test compares.
- T6.AC2: Every statement left in those lines is true of `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` as they are now: each named check has a test function there, and the page names no check that no test makes.
- T6.AC3: The only change in `docs/designs/sc-iteration-plan.md` is inside those lines; `git diff` shows no hunk elsewhere, and the file has no em dash or en dash.
Global constraints: ## Constraints

- Do not change driver code: nothing under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` or `templates/`, no data file, no hook, no worker agent, nothing under `tests/skills/iteration_plan/`. Those tests stay and must pass. The two stripped test files `tests/skills/test_iteration_plan_protocol.py` and `tests/commands/test_iteration_plan_command.py` are not edited unless a change below makes one fail, and then only that line.
- Delete, do not add, on the design page. Elsewhere add only the one-clause sentences that Tasks 1 to 5 name. Add no new file, section or rule.
- Add no size number as a limit anywhere. No em dash and no en dash in anything written; plain English.
- The list of changes in `./source.md` (section "Changes") is the scope of each task below; the same list was written into section 11.1 of `.dev/brainstorms/20261209-iteration-planning-skill/result-strip-planning.md` before any edit. M-15, the driver hazards D-1 to D-5, the old false statements of the design page (section 10.4 of the result file) and `refs/intake.md` are not touched.
- `src/superclaude/` is the source of truth; never stage anything under `.claude/` (run `make sync-dev` only to refresh the local copy). The path `src/superclaude/` is never written into a skill, command or ref.
- The eight names `DENY_BRANCHES`, `DENY_NAMES`, `LITERAL_PATTERNS`, `_files`, `_frontmatter`, `_rel`, `_section` and `_table_rows` stay importable from `tests/skills/test_iteration_plan_protocol.py`.
- Never run a live GitHub or ClickUp write. Do not touch the I-1 branch of pull request 1326. No pull request, no force push.
Start sha: 0ab9b74089bf9b5f160bbdea3fcef2e6690c42d8
Diff against the start snapshot: Start snapshot tree: 0ab9b74089bf9b5f160bbdea3fcef2e6690c42d8. Repo root: /home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2.
Changed files since the start snapshot (git diff --stat):
 .../fix-round-2-source.md                          | 51 ----------------------
 docs/designs/sc-iteration-plan.md                  | 16 +++----
 2 files changed, 8 insertions(+), 59 deletions(-)

Untracked files since the start: []
Read each changed file with the Read tool for its current content; judge the current content against the AC. A rewritten file is given as its current content in the repository, not as a line diff.

Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review): F1.1 ac=T6.AC2 at=docs/designs/sc-iteration-plan.md:855 anchor=tests/skills/test_iteration_plan_protocol.py:248 chk=amiss:n,false:y,harm:n,constraint:n family=line855-scope fix=say the git or gh write verb check applies to SKILL.md and the refs only: line 855 listed it with the folder-wide checks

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
F2.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
