```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.67
citations_total: 68
citations_revalidated: 68
citations_dropped: 1
citations_inferred: 0
citation_budget_policy: full_reread
coverage_degraded: parsed-sparse
```

## In plain words

Background: this is the second review, before any code is written, of the plan for part 04 of the issue 1670 experiment (the runner core: the program that replays one past failed task in two ways, side A and side B, up to the rebuilt result). The plan was written anew after its first review failed with 15 blocking findings. Plan: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md`. Two reviewers on different models read it, their two cards were debated and merged, and every evidence line was read again by a separate checker.
What each answer does: No answer needed. The verdict is FAIL with 7 blocking findings (P1 to P7). The plan workflow repairs these seven on a copy of the plan and reviews the repaired plan before anyone is asked to approve it.
Risks: built as written, the plan could delete a person's files through the work folder, leave sign-in secrets in saved files, let a child process outlive its call, count a run that read outside its folders, throw away good runs and write duplicate result lines. Nothing was run, so every finding is about the plan text and the code it reuses. Five of the seven repeat findings of the first review. The second reviewer seat was requested as Haiku and served by GPT 6.1 Sol, so no verified independence is claimed for it. One question goes to the coordinator with the repaired plan: the limit of 1,300 code lines (P19).

Verdict: FAIL (7 blocking, 12 medium, 0 note). Full merged card: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart04OfThe-20261226110400/adversarial/merged-output.md`.

Findings are named P1 to P19 so they are not mixed up with M1 to M20 of the first review. Short names, words and grades used below.

Paths are relative to the checkout root `/home/coder/workspaces/worktrees/IronClaude/issue-1670/`. The findings below use these short names:

- PLAN = `.dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md`
- SOURCE = `.dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md`
- SPEC = `.dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md`
- PROC = `src/superclaude/cli/pipeline/process.py`
- ENV = `src/superclaude/cli/review/decide/eval/runner_env.py`
- RETRY = `src/superclaude/skills/sc-implement-protocol/refs/retry.md`
- SIZE = `.dev/eval-workspaces/exp-subtract-first/size.py`
- SCORE = `.dev/eval-workspaces/exp-subtract-first/score.py`
- EPLAN = `.dev/eval-workspaces/exp-subtract-first/PLAN.md`

Words used below:

- "Side A" is today's third attempt replayed: two advisers, a pick, a brief, one builder run.
- "Side B" is the same with a read-only "removal helper" in front.
- The "export" is the throwaway copy of a past case a model works in.
- The "work folder" is the folder outside the checkout where exports and raw model output live during a run.
- A "broken" run is one that does not count and is run again once.
- "Not accepted" is a counted run that failed.
- A "held record" is a finished run waiting to be judged.
- A "dispute" is an adviser answer that says the criteria or a review finding are wrong.

What holds:

- Token totals come from the result record, a turn limit is no longer a service error, and a time limit without a result record stays "not accepted".
- The two advisers start together.
- The one-rerun rule is now counted over the whole result file.
- The criterion numbering fits the bullet and `T.AC` forms in the past briefs reviewer 1 searched, though some long lines were not displayed.
- The result fields satisfy the scorer's check.

## Inferred requirements (Pass 2)

The request carries no labelled requirement ids, so all 42 rows were inferred. The full table with the quotes is in `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart04OfThe-20261226110400/t1-card.md` lines 11 to 52.

| INF ids | What they ask | Match result |
|---|---|---|
| INF-001 to INF-006 | the side file with the two step lists, the step functions, the one function every model call passes through, the prompt files, the restartable `run` command, the tests | Tasks 2 to 5 |
| INF-007 to INF-012 | reuse by import, nothing under `src/` edited, the result line rules of part 03, stand-in replies in every test, no paid call, the trial calls as a separate last step that only prepares | Constraints and Tasks 5 and 6 |
| INF-013 to INF-017 | seats as named settings, the seat table, no GLM 5.4 and no large model in two seats, the line limit, the field details of follow-up 1 | Constraints and Tasks 1 and 6 |
| INF-018 to INF-022 | tests that fail first, the regression gate, no GitHub issue, the freeze only in part 07, the specification and design sections | Constraints and Tasks 2 to 6 |
| INF-023 to INF-037 | the 15 blocking findings M1 to M15 of the first review, each as a requirement | Constraints and Tasks 2 to 5 |
| INF-038 to INF-042 | the findings M16 to M20 of the first review that must not come back | Constraints and Tasks 2 to 5 |

Every row maps to a task (coverage 42 of 42). Mapped is not the same as sound: the findings below are faults inside the tasks these rows map to, and five of them say that a requirement of the first review is mentioned but not met.

## Findings

### P1. Blocking (Decision): The dispute rule ends a run on any dispute that passes its check, and one of its tests cannot be built

What: Repeat of M12. PLAN line 140 calls a dispute "valid" when it cites a blocking finding line or "names a criterion id `C<k>` as a whole word", and a valid dispute that passes its citation check ends the run as "not accepted". The same line requires, for a `ready` answer and for a dispute that is not valid, one row per criterion, each a line that starts with `C<k>`, and the adviser prompt teaches those rows (PLAN line 63 gives the numbering sentence). So every dispute that carries its rows names a criterion. RETRY line 92 says a dispute counts only when it names a blocking finding or the criteria themselves, and a dispute of a minor finding is treated as `ready`. PLAN line 154 asks for a test of "a dispute that names no blocking finding and no criterion, with rows": no such answer can exist.

Evidence: PLAN:140-140; PLAN:154-154; PLAN:63-63; RETRY:92-92

Consequence: a dispute over a minor finding ends the run instead of taking part in the pick, which changes which runs are accepted, and a planned test cannot be written.

Fix: decide validity only from a dedicated line that states what is disputed. Condition from the probe (INV-002, HIGH): no such line exists in the plan's answer format or in RETRY lines 91 to 95, so the plan must add its exact form to `prompts/adviser.md`, outside the copied passage (for example `dispute: <citation of one blocking finding line, or one criterion number>`), say that rows and `differs-by:` are still required, and test a minor dispute, a blocking dispute and a dispute without that line.

Sources: reviewer-1:F1, INV-002.

### P2. Blocking (Safety): The work folder is emptied without proof that the runner owns what is in it

What: PLAN line 174 says that when no live process is recorded "everything in `work` is removed", and at the end `work` is removed; PLAN line 29 says "the whole work folder is emptied at every start of `run`". The only folder refused is one inside this checkout. `trial` uses the same rules (PLAN line 202). A `--work` that names the parent of the checkout, `/tmp` or the home folder passes.

Evidence: PLAN:174-174; PLAN:29-29; PLAN:202-202; PLAN:190-190

Consequence: a person's files, or other worktrees, are deleted.

Fix: refuse a folder that contains the checkout or the home folder, comparing real paths, and add a test that a non-empty unrelated folder is refused or left untouched. Conditions: both advocates rejected a marker file alone as proof (A-002), because it shows who made the folder and not what is in it now: delete only what the runner itself names. From the probe (INV-010, MEDIUM): name every runner-made entry with one fixed prefix, the trial folders included, apply the same rule at start and at end, use a lock file name of the runner's own instead of `pid`, and change the leftover test of PLAN line 190.

Sources: reviewer-1:F2, reviewer-2:F1, A-002, INV-010.

### P3. Blocking (Decision): The outside-read check still marks good runs broken

What: Repeat of M13. PLAN line 98 tests the field `pattern` whenever it starts with `/`, but for the content search tool that field is the text searched for, so a search for `/api/users` breaks the run. PLAN lines 96 and 99 join every relative path to the starting folder, so `cd tests && cat ../pyproject.toml` is counted as outside although it stays inside. PLAN line 99 tests every command word that starts with `/` and whose first part exists in the root folder, so `sed -n '/var/,/end/p'` and path text that a command writes into a file inside the export are counted as reads; PLAN line 96 exempts written text only in fields such as `content`, `old_string` and `new_string`, not text that a shell command writes, which sits in the field `command`. No prompt tells the builder to keep scratch files in its own temporary folder, and `/tmp` is not an allowed path (PLAN lines 63 and 96). SOURCE line 19 requires that good runs are not marked broken.

Evidence: PLAN:96-99; PLAN:63-63; SOURCE:19-19

Consequence: Two breaks leave the pair out, so good runs are lost and which results count changes.

Fix: test `pattern` as a path only for the file-finding tool; do not count search text or text redirected into a file inside the run's folders; resolve `..` against the folder a `cd` moved to; tell the builder in its prompt to use its own temporary folder. Conditions from the probe: the check receives only the tool input, so the tool name must be passed to `outside` (INV-004, HIGH; PLAN line 96 signature); a blanket skip would let real reads through, so text fed to an interpreter and `cd /usr && cat ../home/...` must still be flagged, each with a test (INV-003, HIGH); the current folder must be tracked across `cd` within a command (INV-008, MEDIUM).

Sources: reviewer-1:F3, reviewer-1:F12, reviewer-2:F4, INV-003, INV-004, INV-008.

### P4. Blocking (Safety): No step and no test removes secrets from the saved advice, rulings and brief

What: Repeat of M2. PLAN line 28 states the rule that under `private/` only copies are saved in which every known credential value is replaced. PLAN line 92 returns the model's result text from the raw transcript, PLAN line 108 cleans only the transcript and the error file, and PLAN line 131 saves the accepted rulings, both advice texts and the brief, which PLAN line 142 builds from the returned advice. PLAN line 143 cleans the delivered final files only. The cleaning tests (PLAN lines 119 and 155) do not look at these files. SOURCE line 8 requires that secrets do not stay on disk.

Evidence: PLAN:28-28; PLAN:92-92; PLAN:108-108; PLAN:131-131; PLAN:142-143; PLAN:119-119; PLAN:155-155; SOURCE:8-8; ENV:70-77

Consequence: a known credential value that a model repeats in its reply reaches other saved files although the transcript is clean.

Fix: replace known credential values in every text `call_models` returns, and test every file under `private/runs`. Conditions from the probe: use plain replacement of known values and not `redact` (INV-001, HIGH), because the general patterns of ENV lines 70 to 77 also rewrite text that only looks like a secret, which would break a citation such as `token: counter.py:12` and garble the brief (SOURCE line 8 says the same for the final files); add a test that such a reply comes back unchanged; cover the detail text of a broken run too (INV-012, see P16).

Sources: reviewer-2:F2 (narrowed in the debate: the rule exists, the step and the test are missing), INV-001, INV-012.

### P5. Blocking (Safety): A symbolic link inside the export that leads outside is not seen

What: Repeat of M3. PLAN line 96 turns a path into its normal form "without touching the file system", so a path that lies under the export by its text is allowed even when a link in it leads elsewhere. Example from the debate: `ln -s / r` is not tested (the lone `/` names no entry), and a later `cat r/home/x` is a relative word that PLAN line 99 does not test. PLAN line 28 promises that an outside read makes the run broken when its path shows in a tool input, and SOURCE line 9 requires that reads outside the export are seen.

Evidence: PLAN:96-96; PLAN:99-100; PLAN:28-28; SOURCE:9-9

Consequence: a run that read outside its folders counts as valid. Whether any past case folder holds such a link is unverified.

Fix: judge a path or command word that names or passes through a link inside the run's folders by where the link points, following links before `..` is resolved and while the folders still exist. Scope agreed in the debate: links only; a path a command builds at run time stays the stated limit of PLAN line 100, whose sentence "The control for that case is the folder rule" should say that the rule hides other runs, not this checkout. Conditions from the probe (INV-007, INV-008, MEDIUM): exempt only a link whose real target is an executable file named like Python and that is the last part of the path (a virtual environment's interpreter), never a folder name; write "a link removed or repointed before the check" into the limits; this fix and P3 change the same function and must be tested together (A-001, qualified by both advocates).

Sources: reviewer-2:F3 (narrowed in the debate to links), A-001, INV-007, INV-008.

### P6. Blocking (Safety): Child processes can survive the stop, so the claim the cleanup rests on is false

What: Repeat of M2 (its condition INV-010). PLAN line 108 says the `finally` block "calls `terminate()` on every started process (which stops the whole process group and does nothing for one that ended)" and concludes that "no raw file stays"; PLAN line 28 says the raw files are removed "after the model's process group is stopped". PROC lines 304 to 308 return at once when the main process has ended, without any signal to the group, and PROC lines 313 to 335 force-kill the group only when the main process does not exit in time. A normal `wait` (PROC lines 286 to 292) sends no signal at all. For the stop itself, the test of PLAN line 119 proves only that `terminate` was called on a stand-in.

Evidence: PLAN:108-108; PLAN:28-28; PLAN:119-119; PROC:286-292; PROC:304-335; SOURCE:8-8

Consequence: a child of the model's shell can outlive its call, still hold the sign-in values, and keep writing into folders the runner is cleaning or has given to a later run.

Fix: after every call, and in the `finally` block, kill the whole process group by the saved process id. Conditions from the probe: the kill must also run when a wait was interrupted, each process must be listed before it is started, and a child that opened its own group is written into the limits (INV-005, HIGH); kill only when a real process with an id above 1 exists, and have every test replace the group-kill call and assert what it was called with (INV-009, MEDIUM); clean each call separately and tolerate missing output files (INV-014, LOW).

Sources: reviewer-2:F5, X-001, INV-005, INV-009, INV-014.

### P7. Blocking (Decision): Records already judged are judged and appended again

What: PLAN line 180 calls the judge with the held records that count of a pair "as soon as the pair is final, and at the end with the held records that count of the planned cases of this start", and appends what it returns as valid lines. PLAN line 177 makes a held record count on its kind and freeze text alone; nothing stops it counting once judged. The plan's own check, PLAN line 188, requires that the judge's lines "are appended once" and that "a restart appends nothing more", and EPLAN line 96 says "A valid line is appended once". SCORE lines 121 to 122 raise an error on a second line after the valid line of the same side.

Evidence: PLAN:177-180; PLAN:188-188; EPLAN:96-96; SCORE:121-122

Consequence: with a judge passed in (part 06), the result file gets duplicate valid lines and can no longer be scored; the check of PLAN line 188 cannot pass if PLAN line 180 is followed.

Fix: a held record stops counting once its line is appended, recorded by the runner, because result lines carry no run code (PLAN line 26). Conditions from the probe: a stop between the append and the record must be recoverable, for example record the exact line first and on start append it only if that exact line is absent, with a test of a stop between the two writes (INV-006, HIGH); key the mark to the single held record, not to case, side and repeat (INV-011, MEDIUM).

Sources: reviewer-1:F6 (grade raised in the debate; advocate 2 conceded in Round 2), INV-006, INV-011.

### P8. Medium: The second adviser can run past its own limit when that limit is shorter than the time the first adviser takes

What: PLAN line 107 waits for each process in order and says "so no call gets more than its limit"; the limit applies only once `wait` is called (PROC lines 286 to 292). The plan sets one limit entry per seat (PLAN line 40), and both advocates read both adviser limits as 900 seconds, where the overrun is the start gap plus about 16 seconds of shutdown time.

Evidence: PLAN:106-107; PLAN:40-40; PROC:286-292

Consequence: the second adviser can run past its own limit when that limit is shorter than the time the first adviser takes.

Fix: correct the sentence, or refuse unequal adviser limits.

Sources: reviewer-2:F6 (grade lowered in the debate by both).

### P9. Medium: The passage copied into the adviser prompt teaches forms that the check does not accept

What: Same kind of fault as M10 (a copied passage that teaches a form which does not fit). The passage copied into the adviser prompt teaches rows as `Ti.ACk` and evidence names ending `.diff` and `.log` (RETRY line 93), while the check accepts only rows that start with `C<k>` and the `.md` names (PLAN lines 63 and 140).

Evidence: PLAN:63-63; PLAN:140-140; RETRY:93-93; SOURCE:16-16

Consequence: a row written as `- C1:` or in a table also fails.

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F4.

### P10. Medium: A time limit after a synthetic error record is recorded with the cause `served-model`

What: Repeat of M17. A `<synthetic>` error record followed by a time limit with no result record is recorded with the cause `served-model` (PLAN lines 90 and 93).

Evidence: PLAN:90-93; SOURCE:25-26

Consequence: the run is broken either way; the sequence is not shown to occur.

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F5.

### P11. Medium: A held record stays valid as long as the freeze text matches

What: A held record stays valid as long as the freeze text matches, which for pilots is always `SEED` (PLAN lines 173 and 177).

Evidence: PLAN:173-178; SPEC:406-406; EPLAN:74-75

Consequence: a repeated pilot after a prompt fix (SPEC line 406) calls no model, and a pair the coordinator marks superseded (EPLAN lines 74 to 75) does not rerun its finished side (PLAN line 178).

Fix: Condition from the probe (INV-011): the fix of P7 does not cure this by itself; a superseded pair must also retire its unappended held records.

Sources: reviewer-1:F7 (upgrade proposed and withdrawn in the debate), INV-011.

### P12. Medium: No rule says how the numbered steps are cut out of an adviser answer

What: No rule says how the numbered steps are cut out of an adviser answer (PLAN line 142), and the answer check of PLAN line 140 requires none.

Evidence: PLAN:140-142; RETRY:95-95

Consequence: a brief can lose sub-lines or have no steps (RETRY line 95 names the steps).

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F8.

### P13. Medium: The pick does not say whether a cited range counts

What: The citation form allows ranges `<a>-<b>` (PLAN line 140), but the pick counts lines cited "as `.replay/review-2.md:<line>`" (PLAN line 141) without saying whether a range over blocking lines counts.

Evidence: PLAN:140-141

Consequence: that can change the pick.

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F9.

### P14. Medium: A block that only removes lines carries old-file line numbers and nothing says so

What: A block that only removes lines carries old-file line numbers in the same form as the others (PLAN line 139), and nothing in the block line of the helper prompt says so (PLAN line 63).

Evidence: PLAN:139-139; PLAN:63-63

Consequence: the helper may read the wrong lines.

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F10.

### P15. Medium: The block list does not pin the options that guard against a person's own git settings

What: The block list uses `git diff --no-renames -U0` (PLAN line 139) without the options that SIZE lines 11 to 14 pin against a person's own git settings.

Evidence: PLAN:139-139; SIZE:11-14

Consequence: with an outside diff program set, the list can change or come back empty, and side B then skips the helper without a word.

Fix: none named; recorded as a follow-up candidate.

Sources: reviewer-1:F11.

### P16. Medium: The detail text of a broken run reaches the result file uncleaned

What: `outside` returns "the offending text" (PLAN line 96), it is presumably the detail of `broken` (PLAN line 93; the plan does not say so outright) and the `reason` of the result line (PLAN line 26), which is appended to the result file (PLAN line 181). Git ignores `private/` (`.gitignore` line 171); no ignore rule covers the result files.

Evidence: PLAN:96-96; PLAN:93-93; PLAN:26-26; PLAN:181-181

Consequence: a home or checkout path can be committed, and a value inside a command too if the whole command is returned (the plan does not say which). No route for a credential is shown.

Fix: with P4, replace known credential values in this text too and keep home and checkout paths out of it.

Sources: NEW (both advocates, Round 1), INV-012.

### P17. Medium: `seconds` is not wall time for the adviser step

What: The per-call seconds of two advisers that run at the same time are both reported (PLAN line 26), and a call without a result record gets the time until its process "is seen ended" (PLAN lines 92 and 107), which for adviser b includes the wait for adviser a.

Evidence: PLAN:26-26; PLAN:92-92; PLAN:107-107; SPEC:299-299; SPEC:342-342

Consequence: `seconds` is not wall time for the adviser step. SPEC line 299 asks for wall time on the result line; SPEC line 342 lists wall time as reported, not judged.

Fix: none named; recorded as a follow-up candidate.

Sources: NEW (advocate 1 and advocate 2, Round 1).

### P18. Medium: A second Ctrl-C during the cleanup can abort it

What: A second Ctrl-C during the cleanup of PLAN line 108 can abort it.

Evidence: PLAN:108-108; PLAN:131-131; PLAN:174-174

Consequence: an adviser can be left running and a cleaned transcript unsaved; the outer cleanups (PLAN lines 131 and 174) still remove the raw files.

Fix: none named; recorded as a follow-up candidate.

Sources: NEW (advocate 2, Round 1; both in Round 2).

### P19. Medium: The repairs are not sized against the line limit

What: PLAN line 30 estimates 465 added code lines, forbids a commit above 500 and already puts the folder at about 241 over the limit of 1,300.

Evidence: PLAN:30-30; PLAN:213-213

Consequence: that leaves 35 lines for all repairs above, most of which add code (PLAN line 213 applies the stop rule).

Fix: a new estimate that includes the repairs, a matching stop number, and the coordinator's answer before building starts.

Sources: A-003 (rejected by both advocates), INV-013.

### Points raised and rejected

- A marker file as proof that the runner owns the work folder was rejected by both advocates; P2 asks to delete only what the runner itself names.
- Reviewer 2 graded "paths built at run time" as a blocking gap; both advocates kept it as the stated limit of the plan, and only the wording of that limit is corrected inside P5.
- Reviewer 2 graded P8 blocking; both advocates lowered it to Medium, because both adviser limits are planned at 900 seconds.
- An advocate asked to raise P11 to blocking and withdrew that in Round 2, because no check of this part names the rerun rule.
- Reviewer 2's wording that cleaning the saved files "is not specified" was dropped: the plan states the rule, and P4 says the step and the test are missing.

## What the citation check changed

A separate checker (evidence-validator helper, served by claude-sonnet-5-6) re-read all 68 citations of the merged findings block: 67 verified, 0 with wrong lines, 1 unfounded, 0 missing files. Record: `artifacts/evidence-validation.md` in this review's folder.

- Dropped (1): the citation of PLAN line 116 in P3. That line only tests that a `content` field is allowed; the exemption itself is on PLAN line 96, which P3 already cites. The sentence was rewritten to name line 96 and the fields it exempts. P3 stays blocking on its other three citations. Because one citation was dropped, the status of this review is `partial`.
- Corrected, plainly wrong (1): P7 said the judge arrives in part 05; the plan gives the judge to part 06 (PLAN lines 25 and 32).
- Narrowed wording (10 sentences in P1, P6, P7, P8, P9 and P16): P1 now says a dispute ends the run only when it passes its citation check, and that rows are required for a `ready` answer and for a dispute that is not valid; P6 says the test of PLAN line 119 also checks other things; P7 says "kind and freeze text"; P8 says the second adviser can overrun only when its limit is shorter than the time the first adviser takes (a longer second limit is enforced, because PLAN line 107 subtracts the elapsed time); P9 is called the same kind of fault as M10, not a repeat of it (M10 itself is handled at PLAN lines 63 and 140); P16 says the detail text is presumably the offending text and that git ignores `private/` while no ignore rule covers the result files.
- No finding was dropped and no grade changed: 7 blocking, 12 Medium, 0 Note.
- The checker did not check: how the search tool of the model program uses `pattern` (P3), how git behaves with an outside diff program (P15), what reviewers and advocates said, and the parts of this report outside the findings.

## Inferred-claim audit

- `citations_inferred: 0`
- Inferred-fraction: `0 / 68` = 0.0

## Recommendations

### Recommendation R-001: Close the four safety gaps

- **File:** the plan, Constraints, Task 3 (the model call and the outside-read check), Task 4 (the saved copy) and Task 5 (the work folder)
- **Change:** as in the fixes of P2, P4, P5 and P6, with every condition named there.
- **Verifier:** a test that a non-empty unrelated work folder is left untouched; a test of every file under `private/runs` with a made-up credential value; a test of a read through a link that leads outside; tests that replace the group-kill call and assert what it was called with.
- **Linked deviation(s):** P2, P4, P5, P6
- **Priority:** P0

### Recommendation R-002: Correct the three decision faults

- **File:** the plan, Task 2 (the adviser prompt), Task 3 (the outside-read check), Task 4 (the answer check) and Task 5 (the held records)
- **Change:** as in the fixes of P1, P3 and P7.
- **Verifier:** tests of a minor dispute, a blocking dispute and a dispute without the dispute line; tests that a search for `/api/users` and `cd tests && cat ../pyproject.toml` stay valid while `cd /usr && cat ../home/...` is flagged; a test of a stop between the append and its record.
- **Linked deviation(s):** P1, P3, P7
- **Priority:** P0

### Recommendation R-003: Take the twelve Medium points along and size the repairs

- **File:** the plan, Tasks 2 to 6 and the size line of the Constraints
- **Change:** as in P8 to P19; the limit question of P19 goes to the coordinator before building starts.
- **Verifier:** a new estimate with a matching stop number in the plan.
- **Linked deviation(s):** P8, P9, P10, P11, P12, P13, P14, P15, P16, P17, P18, P19
- **Priority:** P1

## How this review was made

- Tier 2, panel engine. Reviewer 1: analyzer seat, claude-sonnet-5-6. Reviewer 2: quality seat, requested as haiku, served by gpt-6.1-sol (identity mismatch recorded). Both cards were re-graded blind (card confidence 0.67 and 0.58).
- Debate: 9 points, 9 agreed (1.0; the bar is 0.80). The merge is still partial, because the fault search left six items of the highest severity open (INV-001 to INV-006); they are carried as conditions in P1, P3, P4, P6 and P7. Records: `/home/coder/workspaces/worktrees/IronClaude/issue-1670/.dev/reflect/pre-buildPart04OfThe-20261226110400/adversarial/adversarial/`.
- The three input files had the same hashes at the end as at the start (no drift).

Not checked:

- Nothing was run by any reviewer, advocate or probe.
- How a real transcript looks at a time limit is unverified.
- Whether any past case folder holds a symbolic link that leads outside it is unverified.
- Whether the model program stops its own child processes on exit, starts shell commands in a group of their own, or keeps its shell folder between calls is unverified.
- Program discovery through the cleaned search path and private home is unverified.
- Reviewer 1 did not review the environment and secrets rules in depth.

## Findings block

The merged card's block, for the plan repair step to read.

```findings-v2
{"id":"P1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Blocking (Decision): Repeat of M12: a dispute counts as valid when it names any criterion id, and every required criterion row starts with one, so a dispute over a minor finding ends the run as not accepted. The planned test of a dispute that names no criterion but has rows cannot be written.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":140,"line_end":140},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":154,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":63,"line_end":63},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":92,"line_end":92}]}
{"id":"P2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Blocking (Safety): the runner empties and removes the work folder and refuses only a folder inside this checkout, so a --work naming the parent of the checkout, /tmp or the home folder passes. A person's files, or other worktrees, are deleted.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":174,"line_end":174},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":29,"line_end":29},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":202,"line_end":202},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":190,"line_end":190}]}
{"id":"P3","severity":"MAJOR","blocking":true,"category":"other","lens":"reflect-pre","claim":"Blocking (Decision): Repeat of M13: the outside-read check counts search text, a relative path after a cd and path text written inside the export as outside reads. Good runs are marked broken, and two breaks leave the pair out.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":96,"line_end":99},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":63,"line_end":63},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":19,"line_end":19}]}
{"id":"P4","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Repeat of M2: the plan states that saved copies have known credential values replaced, but no step does it for the advice, rulings and brief and no test checks them. A credential that a model repeats in its reply reaches saved files.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":92,"line_end":92},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":108,"line_end":108},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":131,"line_end":131},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":142,"line_end":143},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":119,"line_end":119},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":155,"line_end":155},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":8,"line_end":8},{"role":"spec","path":"src/superclaude/cli/review/decide/eval/runner_env.py","line_start":70,"line_end":77}]}
{"id":"P5","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Repeat of M3: paths are normalized without touching the file system, so a symbolic link inside the export that leads outside is not seen. A run that read outside its folders counts as valid.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":99,"line_end":100},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":28,"line_end":28},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":9,"line_end":9}]}
{"id":"P6","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Blocking (Safety): Repeat of M2: the reused stop method sends no signal to the process group once the main process has ended, so a child process can outlive its call. It can still hold the sign-in values and write into folders the runner is cleaning.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":108,"line_end":108},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":28,"line_end":28},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":119,"line_end":119},{"role":"spec","path":"src/superclaude/cli/pipeline/process.py","line_start":286,"line_end":292},{"role":"spec","path":"src/superclaude/cli/pipeline/process.py","line_start":304,"line_end":335},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":8,"line_end":8}]}
{"id":"P7","severity":"MAJOR","blocking":true,"category":"contradiction","lens":"reflect-pre","claim":"Blocking (Decision): a held record that was already judged still counts and is judged and appended again. With a judge passed in, the result file gets duplicate valid lines and can no longer be scored.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":177,"line_end":180},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":188,"line_end":188},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/PLAN.md","line_start":96,"line_end":96},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/score.py","line_start":121,"line_end":122}]}
{"id":"P8","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: waiting for the advisers in order lets the second adviser run past its own limit when that limit is shorter than the time the first adviser takes. Both adviser limits were read as 900 seconds.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":106,"line_end":107},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":40,"line_end":40},{"role":"spec","path":"src/superclaude/cli/pipeline/process.py","line_start":286,"line_end":292}]}
{"id":"P9","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Medium: Same kind of fault as M10: the passage copied into the adviser prompt teaches Ti.ACk rows and .diff and .log names, while the check accepts only rows that start with C<k> and the .md names.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":63,"line_end":63},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":140,"line_end":140},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":93,"line_end":93},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":16,"line_end":16}]}
{"id":"P10","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: Repeat of M17: a <synthetic> error record followed by a time limit with no result record is recorded with the cause served-model. The run is broken either way and the sequence is not shown to occur.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":90,"line_end":93},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/source.md","line_start":25,"line_end":26}]}
{"id":"P11","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: a held record stays valid while the freeze text matches, which for pilots is always SEED. A repeated pilot after a prompt fix calls no model, and a superseded pair does not rerun its finished side.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":173,"line_end":178},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":406,"line_end":406},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/PLAN.md","line_start":74,"line_end":75}]}
{"id":"P12","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: no rule says how the numbered steps are cut out of an adviser answer and the answer check requires none, so a brief can lose sub-lines or have no steps.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":140,"line_end":142},{"role":"spec","path":"src/superclaude/skills/sc-implement-protocol/refs/retry.md","line_start":95,"line_end":95}]}
{"id":"P13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the citation form allows ranges, but the pick does not say whether a range over blocking lines counts. That can change the pick.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":140,"line_end":141}]}
{"id":"P14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: a block that only removes lines carries old-file line numbers in the same form as the others and the helper prompt does not say so. The helper may read the wrong lines.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":139,"line_end":139},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":63,"line_end":63}]}
{"id":"P15","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the block list uses git diff without the options that size.py pins against a person's own git settings. The list can change or come back empty, and side B then skips the helper without a word.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":139,"line_end":139},{"role":"spec","path":".dev/eval-workspaces/exp-subtract-first/size.py","line_start":11,"line_end":14}]}
{"id":"P16","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the detail text of a broken run reaches the result file uncleaned, so a home or checkout path can be committed, and a value inside a command too if the whole command is returned (the plan does not say which). No route for a credential is shown.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":96,"line_end":96},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":93,"line_end":93},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":181,"line_end":181}]}
{"id":"P17","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the recorded seconds are not wall time for the adviser step, because the two advisers run at the same time and the second adviser's time can include the wait for the first. Wall time is reported, not judged.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":26,"line_end":26},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":92,"line_end":92},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":107,"line_end":107},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":299,"line_end":299},{"role":"spec","path":".dev/brainstorms/20261225-141602-exp-subtract-first/merged-requirements.md","line_start":342,"line_end":342}]}
{"id":"P18","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: a second Ctrl-C during the cleanup can abort it and leave an adviser running and a cleaned transcript unsaved. The outer cleanups still remove the raw files.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":108,"line_end":108},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":131,"line_end":131},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":174,"line_end":174}]}
{"id":"P19","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Medium: the repairs are not sized against the line limit. The plan estimates 465 added code lines and forbids a commit above 500, which leaves 35 lines for all repairs.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":30,"line_end":30},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-buildPart04OfThe-20261226-105550/TASK-WF-buildPart04OfThe-20261226-105550.md","line_start":213,"line_end":213}]}
```
