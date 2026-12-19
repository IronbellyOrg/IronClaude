# Round 2 rebuttal: advocate for Variant 2 (reviewer card 2, qa lens)

Path key, all under /home/coder/workspaces/worktrees/IronClaude/issue-790/: PLAN = .dev/tasks/to-do/TASK-WF-design-20261201-072839/TASK-WF-design-20261201-072839.md; SPEC = .dev/brainstorms/20261201-c9-handoff-prompt-template/merged-requirements.md; LP = src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md; ORCA = src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py; TIP = tests/skills/test_issue_protocol.py; TOW = tests/skills/test_issue_orca_worktree.py; V1 / V2 = the two cards in this folder; A1R1 / A1R2 = the other advocate's Round 1 and Round 2 files. Every line cited below was re-read in this round. I ran no command.

## Updated position

V2 is still the better card, but by less than my Round 1 claimed. After the other advocate's challenges and a fresh read of the code, I hold this:

- M1 stands as Medium and is stronger than V2 stated it (new evidence below).
- M2 stands as Medium, at the low end: a real ambiguity that can stall the run, not a certain stall.
- M3 stands as Medium only for the gap between the Goal and what Task 10 proves. The risk that something actually breaks unseen is low, and I withdraw the suggestion that four named test files read the changed template.
- M4 drops to Note.
- N1 to N5 stay Notes. N3, N4 and N5 add little over what V1 already implied, and I move those diff points to BOTH.

Both PASS verdicts are right. V1's zero-findings claim is not; the other advocate has already withdrawn it (A1R1:48, A1R2:5).

## Responses to criticisms of V2

### M1: "never specified" is too absolute (A1R1:30, A1R2:15)

**Concede the wording, keep the finding, and add evidence that makes it stronger.** Task 9's bullet does state the outcome (PLAN:140), and SPEC:254 says "no file written". So the requirement exists. What is missing is a task that tells the executor to write the test. My card's phrase "never specified" should read "never assigned to a task".

New evidence: Task 6's instruction "flag values go through `module.main([...])` and exit 2" (PLAN:98) is wrong for three of the ten cases it lists. The flag type `issue_number` rejects only non-digit text and values below 1 (ORCA:1973-1976). So `--round 2` with no prior, `--round 1` with a prior, and a repeated prior all parse cleanly, reach `render_prompt`, raise `ValueError`, and come back as `{"status": "failed"}` (ORCA:906-913) with return code 0, because `emit` always returns 0 (ORCA:209-212). An executor who sends those three cases through `main` and asserts exit 2, as PLAN:98 literally says, gets a worse result than a missing test. At Task 6 the assertion passes, because argparse rejects the then-unknown `--round` with exit 2 (PLAN:102). At Task 9 the same assertion turns red for good, since the case now returns `failed` with exit 0. PLAN:29 forbids changing the assertion, so the run stops. The fix in V2's M1 row (list these three cases as command-line refusals expecting `status: failed` and no file) removes exactly this trap.

**Concede the second clause.** As I said in Round 1, if the executor writes only what Task 6 lists, T10 can pass as a whole at Task 8, so Task 8's bullet is observable. That part of M1 is a clarity point, not a separate defect. **Grade: Medium, stands.**

### M2: an ambiguity, not a certain stall (A1R1:34)

**Concede that a stall is not certain.** Rendering T13 at level `full` passes, and the spec's own test_pr4 note (SPEC:271) steers toward `full`. Two facts keep it Medium rather than Note. First, SPEC:257 pairs "with and without `--submit`" with no level, and Task 6 copies only the name (PLAN:98). Second, Task 6 tells the executor to render through `render_prompt` directly (PLAN:35). The direct call has no `--submit needs --level full` guard (that guard is in `main`, ORCA:2037-2038), so `worktree` with or without `--submit` is a legal render there. That render always contains `git commit`, `git push` and `/sc:pr-submit` on the prohibition line (LP:27). test_pr4 has to exempt that line for this reason (TOW:1189-1193). If T13 renders `worktree`, Task 8's "T13 passes" (PLAN:128) can never be met. **Grade: Medium, low end, stands.**

### M3: naming a path is not reading the template; no regression shown (A1R1:40, A1R2:33)

**Concede the evidence point.** I re-checked the files my card listed:
- tests/hooks/test_launch_level_observations.py:248-267 reads saved probe evidence, not the template.
- tests/commands/test_issue_command.py:232-236 reads a row of the command file that names `launch-prompt.md`.
- tests/skills/test_model_alias_policy.py:49 names the skill folder as a path prefix.

Only tests/skills/test_issue_worker_agents.py:495-501 is a confirmed reader of every template. It checks only for an old summary path, which none of the new text contains. So the claim that "a break in a test file outside the six would ship unnoticed" names a gap in what the run proves, not a likely break.

**Keep the rest.** The Goal says "every existing pinned test still passes" (PLAN:15), and Task 10 can show this only for six files (PLAN:150, :155). The check also does not require each baseline test id to still exist (PLAN:155), and the plan cannot prove its own Goal as written. The repair is one line: a wider run, or narrowing the Goal to "the pinned tests in the six files". I accept the other advocate's point that a run over the whole repository is not the only possible repair (A1R2:33). **Grade: Medium, stands at moderate confidence. It is about evidence; no regression has been shown.**

### M4: issue number for an unfiled issue

**Concede the downgrade.** The same task names the audit as "a new issue for the closeout audit pending ruling R4" (PLAN:161), and SPEC:325 records R4's default as "Deferred". A sensible checker reads PLAN:165 against PLAN:161. **Grade: Note.**

### Notes N1 to N5

- **N1 stands, Note.** "full" is at TIP:298 and "submit" at TIP:299. Inserting "round" between them moves TIP:299 onward, not only lines "below 309" (PLAN:28). No later task cites those lines.
- **N2 stands, Note, with little value.** The check is empty at Task 1 (PLAN:44), and the names in Task 6 already comply (PLAN:98). It would only do something if moved to Task 6.
- **N3 stands, Note. I agree it is harmless.** PLAN:111 itself cites the old name, so a literal "nothing else cites it" is never true. Keeping the old name is allowed and breaks nothing (TIP:312-314). V1's reading of the guard as "safe" is just as correct.
- **N4 weakened to a bare Note.** SPEC:164 ("test T2 says so") sits inside section 5.2a, which PLAN:37 tells the executor to write from. The duty can be reached through that reference.
- **N5 stands, Note.** Direct rendering is set up at PLAN:35 before the matrix is used (PLAN:109, :123), and the meaning of "passed" is clear from PLAN:42.

## Updated view of V1

V1 is accurate wherever it makes a claim. Its renderer-selection argument checks out: `wanted` is a fixed list (ORCA:882-884), so an unused `round` block cannot change existing renders, and the keep-prompt guard tests `args.out` (ORCA:903). Those points belong in any merged card. It has two faults. It closes the earlier N1 on the same lines where M1 sits (V1:26). It also calls 48 labelled units "fully adherent" when it has only shown that each one has a task (V1:49), which the other advocate now concedes (A1R2:27). V1's "Task 9 completes the command-line tests" (V1:42) is fair shorthand for "makes them pass", but it assumes those tests exist. The new M1 evidence shows that a literal Task 6 test would be broken by Task 9 instead.

## Shared assumptions

- A-001: QUALIFY, no change. Neither card ran anything. The plan measures the baseline and requires zero failures (PLAN:39, :43), and it stops if the baseline is already red (PLAN:29).
- A-002: ACCEPT. A full re-read of PLAN this round confirms every PLAN line cited above. Line numbers inside the plan refer to the source files as committed before Task 1 (PLAN:28), and the ones I checked (ORCA:853-889, :892-914, :2007-2016; TIP:295-309; LP:27, :39) match.

## Per-point positions

| ID | V1\|V2\|BOTH | confidence | evidence |
|---|---|---|---|
| S-001 | V2 | 75 | V2's table pairs each claim with evidence and a fix (V2:13-23); V1's empty table (V1:14-17) cannot carry the T10 problem at PLAN:98/:140, though V1's task walk (V1:42) is worth keeping. |
| C-001 | BOTH | 95 | Both close F1, F2, F4 and F5 on PLAN:27, :42, :68, :70 and :98, and each of those lines holds the fix. |
| C-002 | V2 | 85 | The old N1 wording fix (PLAN:102, :140) leaves the refusal test with no task to write it, which V2 records and V1:26 misses. |
| C-003 | V2 | 90 | Three T10 cases parse cleanly through `issue_number` (ORCA:1973-1976) and come back `failed` with exit 0 (ORCA:209-212, :906-913), so Task 6's "exit 2" instruction (PLAN:98) is wrong for them and Task 9's refusal check (PLAN:140) has no test. |
| C-004 | V2 | 70 | T13 has no level (PLAN:98, SPEC:257), and a direct `render_prompt` call at `worktree` keeps PR tokens on LP:27 with no `main` guard (ORCA:2037-2038), so PLAN:128 can stall; rendering `full` avoids it. |
| C-005 | V2 | 65 | Task 10 proves six files (PLAN:150, :155) against a Goal of every pinned test (PLAN:15) and does not check that each test id still exists; the only confirmed outside reader (test_issue_worker_agents.py:495-501) is unaffected, so this is a gap in evidence, not a likely break. |
| C-006 | V2 | 65 | PLAN:165 asks for an issue number that PLAN:161 and SPEC:325 show does not exist yet; real, but Note weight. |
| C-007 | V2 | 85 | "full" is TIP:298 and "submit" TIP:299, so the shift starts at 299, not below 309 as PLAN:28 says; harmless. |
| C-008 | V2 | 55 | The naming bullet at PLAN:44 runs before any round test exists (PLAN:98); V2's note is correct, though the names prescribed in PLAN:98 already comply. |
| C-009 | BOTH | 65 | PLAN:111 cites the old name itself, so the rename never happens (V2), and keeping the name is allowed and harmless (V1, TIP:312-314). |
| C-010 | BOTH | 70 | PLAN:37 omits T2's commit-type clarification, but its pointer to section 5.2a reaches SPEC:164, which states it. |
| C-011 | BOTH | 70 | Direct rendering at PLAN:35 makes the `worktree`+`--submit` matrix achievable despite ORCA:2037-2038, and PLAN:42 settles what "passed" means. |
| C-012 | V2 | 80 | Both PASS verdicts stand, but V2's Mediums are grounded in re-read lines (PLAN:98/:140, :128, :150-155), while V1's zero count was marked down by its own calibrator (V1:68). |
| C-013 | BOTH | 90 | Both map D1-D6, E1-E12, T1-T18, B1-B8 and C-1 to C-4 to tasks (V1:40, V2:44); having a task does not prove each sub-requirement is specified (A1R2:27). |
| X-001 | V2 | 85 | M1 (now with the exit-0 evidence), M2 and M3 stand as Medium against PLAN:98/:140, :128 and :15/:150, so "no new or still-open findings" (V1:17) does not hold; M4 is a Note. |
| A-001 | BOTH | 85 | Neither card checked the baseline (V1:51, V2:45), and the plan measures it and stops if it is red (PLAN:29, :39, :43). |
| A-002 | BOTH | 90 | A full re-read confirms every cited PLAN line, and the pre-Task-1 source line numbers I checked (ORCA, TIP, LP) match as PLAN:28 defines them. |
