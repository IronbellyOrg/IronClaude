d3103aab45dfc83376179d3c328887506ab7b117
Review one task for spec compliance.

Task brief: ## Task 1: Copy the decided cap inventory into this package

Covers: REQ-1379001

Copy `.dev/issues/1379/cap-inventory.md` byte for byte to `./artifacts/cap-inventory.md` with the Write tool. The original lives under `.dev/issues/`, which is not staged, so this copy is what the pull request carries. Do not edit the inventory text.

Acceptance criteria:
- T1.AC1: `./artifacts/cap-inventory.md` exists and has a table row for each of R1 to R17 under the REMOVE heading and for each of K1 to K4 under the KEEP heading, each with a path and line, the limit, its real source and a decision.
- T1.AC2: The same file has the sections "Checked, no cap found", "Not edited here" and "Counts", and it was written before any file under `tests/` or `docs/` was edited.
Global constraints: - Remove only the entries the inventory in ./source.md marks REMOVE (nine in tests, eight in the design text). Do not touch any entry marked KEEP: the 49-row filing bound, the 64 KB and list-size read bounds, the 200-character and output-line bounds, and the two-fix-cycle rule with its `pass_cap` refusal.
- Do not edit any skill, command, script or template under `src/superclaude/`, `tests/skills/test_coordinator_protocol.py`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py`, `tests/skills/test_release_testing_coverage.py`, `docs/developer-guide/`, any `CLAUDE.md`, or anything under `.claude/`. The `.claude/` copies are generated and never staged.
- Keep every behavior test. A test that checks only a size or a file count is deleted whole; a test that also checks behavior loses only its size assertion and the values that become unused.
- Task-owned evidence goes under `./artifacts/` in this package. The decided inventory is `.dev/issues/1379/cap-inventory.md`, which is never staged, so Task 1 puts a copy in this package.
- Run every Python command through `uv run`, and never use `rm` in a command.
Start sha: d3103aab45dfc83376179d3c328887506ab7b117
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/cap-inventory.md b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/cap-inventory.md
new file mode 100644
index 000000000..957bbbdd6
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-workflowSource-20261215-015308/artifacts/cap-inventory.md
@@ -0,0 +1,57 @@
+# Cap inventory for issue 1379
+
+Written 15 Dec 2026, before any edit, from `origin/integration` at `65a0fe5f1` (this worktree's HEAD). Every path and line was read on that tree.
+
+Real guidance (the only one): `docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md:53-54` says a command is about 80 to 150 lines and a skill about 200 to 500 lines, in a column headed "Typical Size". It is guidance, not a test, and it is not touched here.
+
+Where the invented numbers came from: `sc-closeout-protocol` (SKILL.md 127 lines) and `commands/closeout.md` (99 lines), two model skills. `docs/designs/sc-release-testing.md:3` says so itself.
+
+Rule used: REMOVE a limit whose only reason is "a model skill is this long", a file count or a line budget. KEEP a limit that bounds what a script reads, writes or prints, or that follows a repo-wide rule, because removing it would change what a script or skill does. When unsure: REMOVE and say why. Nothing below was marked unsure.
+
+## REMOVE (17 entries)
+
+| # | Path:line | The limit | Real source | Decision |
+|---|---|---|---|---|
+| R1 | `tests/skills/test_release_prep_protocol.py:56-57` | `test_skill_is_at_most_80_lines`: prep skill at most 80 lines | none (closeout-sized) | REMOVE the whole test (it checks nothing else) |
+| R2 | `tests/skills/test_release_prep_protocol.py:60-61` | `test_the_folder_holds_exactly_one_file`: prep skill folder holds only `SKILL.md` | none (a file-count cap) | REMOVE the whole test |
+| R3 | `tests/commands/test_release_prep_command.py:66-67` | `test_command_is_at_most_70_lines` | none | REMOVE the whole test |
+| R4 | `tests/skills/test_release_testing_protocol.py:58-60` | constants `SKILL_CAP = 110`, `PROMOTE_CAP = 45`, `RUN_CAP = 90` | none | REMOVE the three constants |
+| R5 | `tests/skills/test_release_testing_protocol.py:268-271` | `test_line_caps_are_asserted` | none | REMOVE the whole test (it checks nothing else) |
+| R6 | `tests/commands/test_release_testing_command.py:15` | `COMMAND_CAP = 95` | none | REMOVE the constant |
+| R7 | `tests/commands/test_release_testing_command.py:124-125` | `test_command_is_at_most_95_lines` | none | REMOVE the whole test |
+| R8 | `tests/skills/test_release_testing_templates.py:28-40` | line budgets 20 (parent) and 36 (test) inside `BODIES`, and the comment naming them | none | REMOVE the budget value from each tuple |
+| R9 | `tests/skills/test_release_testing_templates.py:71-76` | `assert len(text.splitlines()) <= budget` in a test that also checks headings and markers | none | REMOVE that one assertion and the unpacking of the unused `budget` (also the unpack at about line 94); keep the heading and marker checks |
+| R10 | `docs/designs/sc-release-testing.md:3` | cites the model skills' sizes ("SKILL.md 127 lines", "99 lines") | the source of the cap | REMOVE the two size remarks, keep the names of the models |
+| R11 | `docs/designs/sc-release-testing.md:13` | "Files" row: "11 in the skill folder plus the command (closeout: 13)" | a file-count comparison | REMOVE the row |
+| R12 | `docs/designs/sc-release-testing.md:14` | "about 650 lines in all against closeout's 1,575" | a size comparison with a model | REMOVE the clause, keep "10 (3 scripts: ...)" |
+| R13 | `docs/designs/sc-release-testing.md:29` | "(two of closeout's 13 files); all 11 files do work" | a file-count comparison | REMOVE the count remark, keep "no `LICENSE` and no `PROVENANCE.md`" |
+| R14 | `docs/designs/sc-release-testing.md:31-42` | the "Budget (lines)" column: 95, 110, 45, 90, 70, 20/36, 30/25, 150, 260, 260 | none | REMOVE the column |
+| R15 | `docs/designs/sc-release-testing.md:44` | "Script budgets are guidance, not a ceiling: the brief caps only SKILL.md (127) and the command (about 100)." | the invented cap | REMOVE the sentence, keep "Which existing skills it models, and why: ..." |
+| R16 | `docs/designs/sc-release-testing.md:236` | "so the skill stays at 11 files" | a file-count cap | REMOVE the clause |
+| R17 | `docs/designs/sc-release-testing.md:398` | "keep SKILL.md under 110 lines (the draft had three)" | the invented cap | REMOVE the line limit from the remark |
+
+## KEEP (4 entries)
+
+| # | Path:line | The limit | Real source | Why it stays |
+|---|---|---|---|---|
+| K1 | `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:882,1198-1199`; tests `tests/skills/test_release_testing_file_tests.py:2830-2870` and `tests/skills/test_release_testing_coverage.py:441`; design `docs/designs/sc-release-testing.md:19,130,134,280` | `ROW_CAP=49` and the refusal `too_many_rows`: one run files at most 49 issues | bounds how many GitHub issues one run writes; the design names GitHub's own limit of 100 sub-issues per parent (that figure is marked UNVERIFIED in the design) | it changes what the script does (a write bound). Removing it is a behavior change, outside this issue. One doubt for the owner: 49 equals today's catalogue size, so adding a row needs the constant raised. That is a design question, not a skill-size cap |
+| K2 | `file-tests.sh:743`, `:334` (`--limit 500`), `:770` (`--limit 1000`) | the assignee table file is read only when it is at most 64 KB; the open-issue list and the label list are read 500 and 1000 at a time | a fixed bound on what a script reads | the safety bound the owner named as the example to keep |
+| K3 | `file-tests.sh:573`, `record.sh:593`, `tests/skills/test_release_testing_record.py:2056,2082,2085`, `tests/skills/test_release_testing_file_tests.py:1600,3080` | text pulled into a message or a record is cut to 200 characters; a script output line is under 300 (or 430 or 520) characters | a bound on what a script prints and posts | output safety bound, not a skill size |
+| K4 | `record.sh:48,527-550` (`pass_cap`), `refs/run.md:28,38-42`, `SKILL.md:18,46,84`, `commands/release-testing.md:4,18`, `docs/designs/sc-release-testing.md:19,274,422,515`, tests `test_release_testing_record.py:526-647,959,1032` and `test_release_testing_protocol.py:790-791,955` | at most 2 fix cycles (3 passes), a fourth head is refused | the repo-wide review-loop rule (`output-styles/pragmatic.md`, stop rule) | a behavior rule that is not about size. Note: open pull request 1378 (issue 733) proposes raising the repo rule to 3 fix cycles; if it merges, this entry follows it in its own pull request, not here |
+
+## Checked, no cap found (nothing to do)
+
+`src/superclaude/commands/release-testing.md` (89 lines), `src/superclaude/commands/release-prep.md` (69), `src/superclaude/commands/post-release.md` (85), `sc-release-prep-protocol/SKILL.md` (61), `sc-release-testing-protocol/SKILL.md` (105) and its `refs/promote.md` (45) and `refs/run.md` (80), `sc-post-release-protocol/` (SKILL.md 350; its refs and templates), `scripts/release_prep.py`, `scripts/staging_parity.py` (`PARITY_OK items=21` is an output count, not a limit), `src/superclaude/cli/branch_roles.py`, `.github/branch-roles.conf`, `docs/developer-guide/release-procedure.md`, `tests/release_prep/`, `tests/identity/test_staging_parity.py`, `tests/identity/test_roles_file.py`, `tests/skills/test_post_release_base_branch.py`, `tests/docs/test_release_procedure.py`, and the new `/sc:release` from pull request 1377 (`src/superclaude/commands/release.md` 84 lines, `src/superclaude/skills/sc-release-protocol/SKILL.md` 88, `tests/commands/test_release_command.py`, `tests/skills/test_release_protocol.py`: no line ceiling, budget or file-count assertion). The skill, command and reference texts are not capped by any sentence; their sizes are only measured by R1 to R9. No skill text is changed, so `make sync-dev` has nothing to copy.
+
+## Not edited here
+
+- Pull requests 1375 and 1377 (issue 1269's page and command): their own worker.
+- `tests/skills/test_coordinator_protocol.py` `MAX_*` caps: the coordinator's own.
+- The iteration-planning design on `clayphi/iteration-plan-build-i1` and `-i2` (`.dev/brainstorms/20261209-iteration-planning-skill/design-spec.md` and its design parts): D13 "SKILL.md is a router of at most 127 lines; each ref holds one wave in at most 60 lines", the command "at most 100 lines", requirement R7 "thin command: at most 100 lines", the "about 68 files" file table, and "pinned by its own test". Fix in the iteration review unit.
+- `clayphi/iteration-clickup-build-c0` (pull request 1322): its `page_cap` and `max_pages` limits bound ClickUp paging (a real read bound), not skill size. Listed for the iteration review unit to decide.
+- History records that quote the old numbers: `.dev/tasks/to-do/TASK-WF-releaseTesting-20261212-052702/` and its archive twins, `.dev/issues/1267/`, `.dev/brainstorms/20261210-release-testing/`. They record what was planned and done on those days; rewriting them would falsify the record.
+- The developer guide lines 53-54 (the real guidance): left as it is.
+
+## Counts
+
+REMOVE 17 entries (9 in tests, 8 in the design). KEEP 4 entries. No source, skill or command text changes, only 5 test files and 1 design file.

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
