# Reviewer 1 brief (persona: analyzer)

You review a plan BEFORE it is executed. The plan is the file `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md`; the document it must fulfil is `.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md`. You are read-only: return your card as your reply, write no file, run nothing. Look for concrete defects: an acceptance line that cannot be met as written, a requirement of the spec the plan drops or contradicts, a step that would let a command pass that a guard refuses today, a task that cannot be done from what it names, a wrong file or line. Grade each finding by what changes if the flawed text is corrected: Blocking only when a named decision, required behaviour, acceptance check or quoted number rests on it, when a required deliverable is missing in substance, or when following the text would break a safety boundary; a real weakness nothing rests on is Medium (severity MAJOR, blocking false); wording only is a Note (MINOR). A zero-finding card is valid: then say what you checked. Do not invent findings. Cite plan and spec lines you have read (line numbers are in the hunks below; you may also Read the repository files the plan names, for example the test files and the two guard scripts under src/superclaude/hooks/scripts/). The Tier 1 card below was written by the plan's author; treat it as a claim to test, not as a finding list to copy.

Persona lens: analyzer. Check the logic of each task against the real code and tests: are the listed rows really refused or allowed today as the plan says, can each acceptance line be met, do the task dependencies and the order of failing and passing tests hold, are the named lines right.

## T1 card excerpt

## Findings

- T1-F1 (candidate Blocking, an acceptance line that cannot be met as written). Task 1 lists "the swapped rows of the lists named above" under "rows that must fail today" (plan line 50), and the lists include the timing list `test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit` (plan line 44). Every command of that list starts with `git push origin x; ` (tests/hooks/test_launch_level_guard_worker.py:93-96), so it is refused today whatever program word follows. The acceptance line "every must-fail-today row fails with exit code 0 where 2 was expected" (plan line 72) cannot hold for those rows. The same applies to the extra timing row of plan line 68 if a reader files it under "must fail today". Repair: say that swapped rows already refused today for another reason pass before and after, and that the fail-first log shows a failure for every swapped row whose `orca` form is refused only because of the Orca call.
- T1-F2 (Medium, discovery left to the executor). Task 1 says to re-run "the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal" (plan line 44) without naming the lists. The spec asks for the `orca-ide` form of every call the existing lists refuse (spec line 54). The executor has to find the lists; two executors could pick different sets.
- T1-F3 (Note). Task 5 demands a compared count "above 300" (plan line 155); the spec gives no number (spec line 106). The number is the planner's; the load-bearing check is the zero on `refused-today-now-allowed`.
- T1-F4 (Note). Tasks 1 to 3 end with failing tests by design. A per-task reviewer that only sees one task could read that as a defect; the Constraints say it is expected (plan line 21).
- T1-F5 (Note). Task 3's fail-first command uses a `-k` filter by words (plan line 111); if a pin test has none of those words in its name the log will not show it. The pin tests are named `test_script_is_executable_with_version_line` and `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` (tests/hooks/test_launch_level_guard.py:263 and :4927), which the words `version` and `stamp` select.


## Risks checked

- A command that names the guard source file is allowed in this supervised session: `bash -n` and `diff` on `src/superclaude/hooks/scripts/launch-level-guard.sh` ran (exit 0) during this review, so Tasks 4 and 5 are executable here.
- The staging parity tests use a temporary hooks folder fixture (tests/identity/test_staging_parity.py:408-432), so the installed version 6 guard of this machine does not fail them after the source moves to 7.
- The version constant has two production dependents, both in the same file (src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1169-1170).
- [INFERRED] `make test` may show failures unrelated to this change; the plan records them against the base commit (plan line 199).

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T14:23:10Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1853 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1853

### .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/TASK-WF-remediationSourc-20261225-141708.md:1-201

````markdown
1	---
2	schema: workflow-plan/1.2
3	source: ./source.md
4	strategy: systematic
5	depth: standard
6	slug: TASK-WF-remediationSourc-20261225-141708
7	version: "1"
8	priority: Medium
9	created_date: "2026-12-25"
10	---
11	
12	# Both guards recognise the program name orca-ide (issue 1853)
13	
14	Source: ./source.md
15	Goal: The launch guard and the worktree guard refuse, under the program name `orca-ide` (bare or at the end of a path), every call they refuse under `orca`; no command that either guard refuses today becomes allowed; the launch guard version moves from 6 to 7 together with every test, script and document that states it.
16	
17	## Constraints
18	
19	- Hard limit from the owner's order for this issue: the fix may not make any command allowed that either guard refuses today. A task that would do so stops and reports with the evidence; no guard is weakened or worked around.
20	- The command `orca-ide orchestration send --body "orca orchestration send"` is refused today and stays refused.
21	- Tests come first: Tasks 1 to 3 change only test files and must leave the new tests failing; Tasks 4 to 6 make them pass. A failing new test at the end of Tasks 1 to 3 is the expected result, not a defect.
22	- Only the files each task names may change. Evidence goes under `./artifacts/` of this package.
23	- Never stage anything under `.claude/` (generated by `make sync-dev`) and never anything under `.dev/issues/`. `.dev/tasks` is staged as usual.
24	- The refusal text of the worktree guard (`BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py`) stays byte-for-byte as it is.
25	- In `src/superclaude/hooks/scripts/launch-level-guard.sh` the new variable is named `LL_PN`. The name `LL_SI` is already used as a word index and must not be reused. The script keeps exactly one `sed` call and four `tr` calls.
26	- The pre-push hook stamp (`src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2, and the constant on the line after `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) is a different stamp and stays at its present value. No search and replace of the text "version: 6": change each named place by hand.
27	- Existing test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`, because `tests/ci_support/trials/S-04.txt` lists test names.
28	- Not pinned either way, on purpose (allowed today, a known gap, no test asserts it): `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, `orca status () orca-ide worktree create --name x`, `orca-ide status() orca-ide worktree create --name x`, `orca worktree create() orca-ide status --agent`, `orca worktree create() orca-ide status --help`.
29	- Out of scope, recorded as follow-ups and not changed here: the names `orca-dev` and `orca.cmd` and any name in the environment variable `ORCA_CLI_COMMAND`; the empty `()` gap in the worktree guard; whether the worktree guard's refusal text should name `orca-ide`; a version line for the worktree guard; upper case, renamed copies, names built from a variable, calls through `bash -c`, `eval` or `xargs`.
30	- Python runs through `uv run` only.
31	- pipeline_hardening_verdict: blocked
32	- waiver_status: none
33	- Downstream stages must not re-green a blocked or advisory closure. The sibling sweep failed because two other documented names of the program stay unseen, so the result of this plan is rendered as success_with_hardening_blocker, never as a plain success.
34	- Reference material (read-only, never copied over a source file without review): the diagnosis report `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md`, the fixed reference copies of both scripts under `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/scratch/` (their version line still reads 6), and the comparison scripts `probe3.py`, `probe4.py` and `probe6.py` in the same folder, which show the old-against-new comparison method.
35	
36	## Phase 1: Failing tests that describe the wanted behaviour
37	
38	## Task 1: Add orca-ide tests for the launch guard
39	
40	Covers: REQ-1853007
41	
42	Change only `tests/hooks/test_launch_level_guard.py` and `tests/hooks/test_launch_level_guard_worker.py`. Do not change any script. The script under test is `src/superclaude/hooks/scripts/launch-level-guard.sh`, run through the existing helpers `_run`, `_bash`, `_bind` (first file) and `_bind_worker`, `_allowed`, `_assert_decision` (second file).
43	
44	Add a small helper that swaps the program word of a command from `orca` to another name (bare `orca-ide`, and the path form `/opt/Orca/resources/bin/orca-ide`), and use it to re-run the existing refuse lists under the second name instead of copying rows by hand. The lists to re-run are the parametrised commands of `test_every_other_orca_word_stays_blocked_for_a_bound_worker`, `test_a_bound_worker_cannot_address_another_worker_or_a_group` and `test_a_command_with_very_many_orca_words_is_blocked_inside_the_time_limit` in `tests/hooks/test_launch_level_guard_worker.py`, and the rows of `tests/hooks/test_launch_level_guard.py` whose command starts a call of `orca` and whose expected result is a refusal. A swapped row is asserted refused wherever its `orca` row is refused. The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its helpers `ORCA_NAMES`, `_orca_as` and `_second_name_rows`; it is an input to reuse in part, never to apply as a patch. Its test `test_a_send_whose_quoted_text_holds_the_first_names_send_words` expects the wrong result and is turned around as described below.
45	
46	Rows that must fail today and pass after Task 4 (exit code 2 expected, exit code 0 today), each for a bound worker:
47	
48	- `orca-ide agent launch`, `/opt/Orca/resources/bin/orca-ide agent launch`, `orca-ide terminal send --text hi`, `orca-ide orchestration worker-start --spec x`.
49	- `orca-ide orchestration send --from term_1 --type heartbeat --subject alive --to dispatch:x`.
50	- The swapped rows of the lists named above.
51	
52	Rows that are refused today and must stay refused (they pass before and after the script change and protect the owner's limit):
53	
54	- `orca-ide orchestration send --body "orca orchestration send"`.
55	- `orca-ide orchestration send --body 'orca orchestration ask'`.
56	- `orca-ide orchestration ask --question "orca orchestration ask"`.
57	- `orca-ide orchestration send --body "orca orchestration send" --subject "orca-ide orchestration send"`.
58	- A plain send under `orca` followed by a plain send under `orca-ide` in one command, and the same in the reverse order.
59	
60	Rows that are allowed today and must stay allowed:
61	
62	- `orca-ide orchestration send --from term_1 --type heartbeat --subject alive` and `orca-ide orchestration ask --from term_1 --question plan-ready`.
63	- `orca orchestration send --from term_1 --type heartbeat --subject alive --body "use orca-ide orchestration send"` and the same command with `orca-ide` as the program word.
64	- `orca orchestration send --body "orca orchestration send"`.
65	- `orca-ide status`.
66	- Lookalikes: `orca-idex agent launch`, `cat notes/orca-ide.md`.
67	
68	Timing: one more row in the timing test of `tests/hooks/test_launch_level_guard_worker.py`, `"git push origin x; " + "orca-ide status " * 5000`, under the same limit as the existing rows.
69	
70	Acceptance criteria:
71	- Both test files contain the rows above; no existing test is removed or renamed; no row from the "not pinned" list of the Constraints is asserted.
72	- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py` was run against the unchanged scripts and its output is saved as `./artifacts/t1-fail-first.log`. In that run every "must fail today" row fails with exit code 0 where 2 was expected, and every "stay refused" and "stay allowed" row passes.
73	- The test that states the quoted-message example asserts that the `orca-ide` form is refused and the `orca` form is allowed.
74	- `git diff --name-only` for this task lists only the two test files and files under `./artifacts/`.
75	
76	## Task 2: Add orca-ide tests for the worktree guard
77	
78	Covers: REQ-1853007
79	
80	Change only `tests/hooks/test_require_orca_worktree_agent.py`. The script under test is `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh`; do not change it here. The file holds the dictionaries `BLOCKED` and `ALLOWED`, the constant `BLOCK_MESSAGE`, and the tests `test_blocked` and `test_allowed`.
81	
82	Add a second pair of dictionaries for the name `orca-ide` and parametrised tests over them, built by swapping the program word of the existing `BLOCKED` rows (every row whose command word is the literal `orca`, bare or at the end of a path; the rows whose command word is a `$` substitution or variable are not swapped). The draft `.dev/issues/1853/task1-1816-tests.patch` may be read for its `BLOCKED_IDE` and `ALLOWED_IDE` lists; its rewrite of `BLOCK_MESSAGE` is dropped.
83	
84	Rows that must fail today and pass after Task 5 (exit code 2 and the unchanged `BLOCK_MESSAGE` expected):
85	
86	- `orca-ide worktree create --name x`, `/opt/Orca/resources/bin/orca-ide worktree create --name x`, `sudo orca-ide worktree create --name x`.
87	- The swapped rows of `BLOCKED`.
88	
89	Row that is refused today and must stay refused: `orca worktree create() orca-ide status`.
90	
91	Rows that are allowed today and must stay allowed: `orca-ide worktree create --name x --agent claude --prompt t`, `orca-ide status`, `orca-idex worktree create --name x`, `cat notes/orca-ide.md`.
92	
93	Acceptance criteria:
94	- `BLOCK_MESSAGE` and every existing row and test of the file are unchanged; the new blocked rows assert exit code 2, empty output and exactly `BLOCK_MESSAGE` on the error stream.
95	- `uv run pytest tests/hooks/test_require_orca_worktree_agent.py` was run against the unchanged script and its output is saved as `./artifacts/t2-fail-first.log`. In that run the "must fail today" rows fail and all other rows pass.
96	- No row from the "not pinned" list of the Constraints is asserted.
97	- `git diff --name-only` for this task lists only this test file and files under `./artifacts/`.
98	
99	## Task 3: Move the version pins in the tests to 7
100	
101	Depends on: Task 1
102	
103	Change only `tests/hooks/test_launch_level_guard.py` and `tests/skills/test_issue_orca_worktree.py`.
104	
105	In `tests/hooks/test_launch_level_guard.py`: the assertion near line 267 and the assertion near line 4930 expect the line `# launch-level-guard-version: 7`; the tuple of old stamps in the loop after it (today `"1"` to `"5"`) gains `"6"`. The test name `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` stays.
106	
107	In `tests/skills/test_issue_orca_worktree.py`: the fixture near line 1491 writes a guard with version 7; the expected message fragments near lines 2314, 2320, 2326, 2332 and 2338 and the assertion near line 2496 read `launch-level-guard-version: 7`; the list near lines 2310 to 2340 gains one case in which the installed guard reads `# launch-level-guard-version: 6` and the expected fragments are `launch-level-guard-version: 7`, `stale` and `superclaude install --force`.
108	
109	Acceptance criteria:
110	- Every place named above reads 7, and the new stale-6 case exists in the same list as the other stale cases.
111	- `uv run pytest tests/skills/test_issue_orca_worktree.py tests/hooks/test_launch_level_guard.py -k "stamp or version or stale or preflight or enforcement"` was run against the unchanged source and its output is saved as `./artifacts/t3-fail-first.log`; the tests that read the changed pins fail because the source still says 6.
112	- No test name changes, and no sentence or stamp about the pre-push hook changes.
113	- `git diff --name-only` for this task lists only the two test files and files under `./artifacts/`.
114	
115	## Phase 2: The launch guard sees orca-ide
116	
117	## Task 4: Change the launch guard and its plugin copy
118	
119	Depends on: Task 3
120	
121	Covers: REQ-1853001, REQ-1853009
122	
123	Change `src/superclaude/hooks/scripts/launch-level-guard.sh` and make `plugins/superclaude/hooks/scripts/launch-level-guard.sh` byte-for-byte equal to it. Read each line before editing; the line numbers are those of the unchanged file.
124	
125	- Line 10: `# launch-level-guard-version: 6` becomes `# launch-level-guard-version: 7`.
126	- Line 584 (the line that sets `LL_CL=0 LL_CF=0 LL_SA=0`): add the assignment `LL_PN=orca-ide`.
127	- Line 600: the case label `orca)` becomes `orca | orca-ide)`.
128	- Line 628: becomes `'orchestration send' | 'orchestration ask') LL_SA=1; [ "$b" = orca ] && LL_PN=orca ;;` with its trailing comment kept.
129	- Line 645: the literal word `orca` inside the pattern `LL_RE_CALL` becomes `${LL_PN}`. No bracket is added before the third bracket of the pattern, because line 650 reads `BASH_REMATCH[3]`. Line 643 does not change.
130	- No other line changes.
131	
132	Why this keeps the owner's limit: words inside quotes are scanned because the script deletes quote characters before splitting words, so a send under `orca` named inside a message sets the send flag; the raw-text pattern then demands the program name at the start of the real call. With `LL_PN` starting as `orca-ide` and switching to `orca` once any scanned send or ask is under `orca` (never back), the pattern is at least as strict as today for every command.
133	
134	Acceptance criteria:
135	- `diff src/superclaude/hooks/scripts/launch-level-guard.sh plugins/superclaude/hooks/scripts/launch-level-guard.sh` prints nothing, and `bash -n` accepts the script.
136	- `git diff` of the source script shows changes on exactly the five lines named above; the script still holds one `sed` call and four `tr` calls; the name `LL_SI` appears in no changed line.
137	- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_launch_level_guard_l2_tokens.py tests/identity/test_staging_parity.py` passes, including every row Task 1 added; output saved as `./artifacts/t4-tests.log`.
138	- `orca-ide orchestration send --body "orca orchestration send"` and the four other "stay refused" rows of Task 1 are still refused; `orca orchestration send --body "orca orchestration send"` is still allowed.
139	- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:67
140	
141	## Phase 3: The worktree guard and the claim check follow
142	
143	## Task 5: Change the worktree guard and its plugin copy, and prove no refusal was lost
144	
145	Depends on: Task 2, Task 4
146	
147	Covers: REQ-1853001, REQ-1853008, REQ-1853009
148	
149	Change `src/superclaude/hooks/scripts/require-orca-worktree-agent.sh` and make `plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` byte-for-byte equal to it. At line 145 the condition of the `if` becomes `b == "orca" || b ~ /^\$/ || (b == "orca-ide" && !isorca[o])`; the body in braces does not change. The printed word near line 102, the refusal text and the test of the printed word near line 349 do not change.
150	
151	Then write the comparison `./artifacts/t5-compare.py` (following the method of `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/probe3.py` and `probe4.py`): it takes the unchanged copies of both guard scripts from the base commit (`git show <base>:<path>` into a temporary folder; the base commit is the merge base with `origin/integration`), runs old and new scripts over the command lists of the four test files in both name forms (the launch guard for a bound worker and for a session with no record), and prints one line per command whose result changed plus a last line `compared=<n> changed=<n> refused-today-now-allowed=<n>`. Save its output as `./artifacts/t5-compare.log`.
152	
153	Acceptance criteria:
154	- `diff src/superclaude/hooks/scripts/require-orca-worktree-agent.sh plugins/superclaude/hooks/scripts/require-orca-worktree-agent.sh` prints nothing, and `git diff` of the source script shows a change on line 145 only.
155	- `./artifacts/t5-compare.log` ends with `refused-today-now-allowed=0` and a compared count above 300. Any other count stops the task and is reported with the changed rows; the scripts are not adjusted to hide it.
156	- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/cli/test_install_hooks.py` passes; output saved as `./artifacts/t5-tests.log`. The rows of Task 2 that failed in `./artifacts/t2-fail-first.log` pass now.
157	- `BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py` is unchanged and still equals the script's refusal text.
158	- Start state: none, launch path unchanged: src/superclaude/hooks/hooks.json:110
159	
160	## Task 6: Move the claim-time version check to 7
161	
162	Depends on: Task 4
163	
164	Covers: REQ-1853005, REQ-1853009
165	
166	Change `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` line 1022 only: `GUARD_VERSION_LINE = "# launch-level-guard-version: 7"`. The pre-push constant on the next line stays. The constant is read in `enforcement_preflight` (lines 1169 and 1170), which `check_enforcement` uses; both must keep working unchanged. No plugin copy of this script holds the constant; confirm that with a search of `plugins/` for `GUARD_VERSION_LINE` and record the result in the task log.
167	
168	Acceptance criteria:
169	- `git diff` of `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` shows one changed line.
170	- `uv run pytest tests/hooks/test_launch_level_guard.py tests/hooks/test_launch_level_guard_worker.py tests/hooks/test_require_orca_worktree_agent.py tests/skills/test_issue_orca_worktree.py` passes; output saved as `./artifacts/t6-four-files.log`. This is the four-file run the issue asks for; the before-fix failures are the three fail-first logs of Tasks 1 to 3.
171	- In that run the claim check accepts an installed guard at version 7 and refuses one at version 6 as stale with the hint `superclaude install --force` (the case Task 3 added).
172	- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:1170
173	
174	## Phase 4: Documents, the pull request notice and the whole-repository checks
175	
176	## Task 7: Update the documents that state the version and write the pull request notes
177	
178	Depends on: Task 5, Task 6
179	
180	Covers: REQ-1853002, REQ-1853003, REQ-1853004, REQ-1853005, REQ-1853006, REQ-1853010
181	
182	Documents. In each file below, the sentence or table row that states the launch guard version is updated to version 7 and says what version 7 adds (both guards see the program name `orca-ide`). Sentences about the pre-push hook version stay.
183	
184	- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 230. In the same file the two rows that record the defect (near lines 1696 and 2044) are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. Dated probe tables and the older row at line 208 are history and stay.
185	- `docs/developer-guide/branch-protection.md` line 133.
186	- `docs/developer-guide/release-pipeline.md` line 56.
187	- `docs/user-guide/freshness-hooks.md` line 62.
188	
189	Then search `src`, `plugins`, `tests`, `scripts` and `docs` (outside `docs/testing/` and `docs/releases/`, which are dated records) for `launch-level-guard-version` and for sentences that state the guard version, and write every hit to `./artifacts/t7-version-hits.md` as changed, or left with the reason. Known hits that stay: `docs/designs/peer-coordinator-hook-feasibility-check.md` line 29 (a dated environment record) and `docs/designs/sc-issue-launch-level-hook.md` line 36 (a design record; listed as a follow-up if it reads as current). A further file may change only if a repository test or a sentence that states the current version requires it, and the file is then named in `./artifacts/t7-version-hits.md` with that test or sentence.
190	
191	Pull request notes. Write `./artifacts/pr-notes.md` holding, as plain text for the pull request body: the notice that after the merge every machine must run `superclaude install --force` before its next supervised launch, because the claim-time check now refuses an installed launch guard at version 6; a pointer to the diagnosis report `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md` (quote removal, word scanning, the differing program-name tests, the intended behaviour); the record of who ordered the work, copied from the criteria block of `./source.md` (the heading line that introduces the owner's words, the owner's quoted sentence, and the coordinator's reading of "the cement flag", each labelled with whose words they are); the statement that the plan was reviewed before implementation and that the pull request is opened through `/sc:pr-submit --monitor 3` and never merged by the worker; the hardening verdict `blocked` with its reason and the follow-ups listed in the Constraints; and the statement that nothing under `.claude/` is staged.
192	
193	Whole-repository checks, run after the document edits: `make sync-dev`, then `make verify-sync`, `make lint` and `make test`, each output saved under `./artifacts/` (`t7-verify-sync.log`, `t7-lint.log`, `t7-test.log`).
194	
195	Acceptance criteria:
196	- The four documents state version 7 and what it adds; the two defect rows name `orca-ide` as seen and `orca-dev` and `orca.cmd` as still unseen; no sentence about the pre-push hook changed.
197	- `./artifacts/t7-version-hits.md` accounts for every hit of the search, and no file outside the Files list of `./source.md` changed without an entry there.
198	- `./artifacts/pr-notes.md` holds the reinstall notice with the exact command `superclaude install --force`, the owner's sentence copied character for character from `./source.md`, the coordinator's reading labelled as the coordinator's, the pointer to the diagnosis report, and the hardening verdict.
199	- `make verify-sync` and `make lint` pass and `make test` passes; a test that fails for a reason unrelated to this change is recorded in `./artifacts/t7-test.log` with evidence that it fails the same way on the base commit. No new lint or type error is introduced.
200	- `git status --short` shows no staged path under `.claude/` or `.dev/issues/`.
201	
````

## Coverage slice

| id | source | matched tasks | method | citation | best ratio | constraints ratio | best task | quote |
|---|---|---|---|---|---|---|---|---|
| REQ-1853001 | parsed | [4, 5] | exact |  | 0 |  |  |  |
| REQ-1853005 | parsed | [6, 7] | exact |  | 0 |  |  |  |
| REQ-1853007 | parsed | [1, 2] | exact |  | 0 |  |  |  |
| REQ-1853008 | parsed | [5] | exact |  | 0 |  |  |  |
| REQ-1853009 | parsed | [4, 5, 6] | exact |  | 0 |  |  |  |
| REQ-1853006 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853010 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853002 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853003 | parsed | [7] | exact |  | 0 |  |  |  |
| REQ-1853004 | parsed | [7] | exact |  | 0 |  |  |  |
| INF-001 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:17 | 0.44 | 1.0 | 1 | the fix may not make any command allowed that either guard refuses today. |
| INF-004 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:24 | 0.5 | 0.62 | 1 | Do not use the name `LL_SI`: the script already uses it as a word index. |
| INF-010 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:33 | 0.5 | 0.75 | 7 | The refusal text is pinned by a test and stays as it is (coordinator's decision for this issue). |
| INF-014 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:42 | 0.5 | 1.0 | 1 | The test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree` |
| INF-019 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:50 | 0.53 | 0.6 | 7 | the new tests are written and run before any script line changes, and the failing run is saved as evidence under the plan's artifacts folder. |
| INF-032 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:75 | 0.5 | 0.83 | 1 | Not pinned either way, on purpose: commands with an empty `()` between two calls that are allowed today and stay allowed |
| INF-037 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:106 | 0.55 | 0.45 | 7 | shows no command that was refused and is now allowed; the comparison output is saved under the plan's artifacts folder. |
| INF-046 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:119 | 0.54 | 0.85 | 7 | The names `orca-dev` and `orca.cmd` and any name set in the environment variable `ORCA_CLI_COMMAND` stay unseen by both guards. |
| INF-047 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:155 | 0.5 | 1.0 | 2 | pipeline_hardening_verdict: blocked |
| INF-048 | inferred | [] | none | .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-141708/source.md:156 | 0.5 | 1.0 | 4 | waiver_status: none |
