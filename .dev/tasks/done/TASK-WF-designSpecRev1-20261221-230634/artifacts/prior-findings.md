review: 3 of 4

# Re-review of the repaired plan TASK-WF-designSpecRev1-20261221-224625

Candidate: /home/coder/workspaces/worktrees/IronClaude/issue-1436/.dev/tasks/to-do/TASK-WF-designSpecRev1-20261221-224625/TASK-WF-designSpecRev1-20261221-224625.md
Baseline: /home/coder/workspaces/worktrees/IronClaude/issue-1436/.dev/tasks/archive/TASK-WF-designSpecRev1-20261221-210251/TASK-WF-designSpecRev1-20261221-210251.md
Diff used: /tmp/sc-cycle1-placed.diff
Reviewer: reflect-reviewer agent (read-only), report saved verbatim by the coordinator (HTML entities in the findings text decoded).

## Step 1: Evidence block

The changed lines run to about 35 KB, so I give the changed regions and the exact changed phrases that matter. Line numbers are candidate line numbers.

BEFORE (baseline), by hunk:
- slug line: `slug: TASK-WF-designSpecRev1-20261221-210251`
- Constraints deviation bullet (line 21) ended at: `... no expected number and no verbatim text changes.`
- Allowed files (line 23): the plan's own folder was `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/`, and the only archived package was `.dev/tasks/archive/TASK-WF-designSpec-20261221-195257/`.
- Stop rule (line 26): `Stop rule and fallback for the research chain (Tasks 4 to 7).` It had four triggers. The restore list was relative `RP/...` paths plus `any other file under RP/renderings that the trial run changed`. It said `Keep the edits of Task 2 ... and Task 3 ... and the PLAN path fix of Task 6 ...; leave README row 2.5, build_recommendation.py and recommendation.md unchanged (Task 7 is skipped).` It had no marker command, no closing-check line and no FALLBACK line.
- Task 1 bullet 4: `... prints nothing, and `git diff --cached --name-only` prints nothing.`
- Task 3 bullet 2: `A mismatch found here, before any re-render, is a research finding: ... the research chain takes the fallback of the Constraints (nothing to restore yet; Tasks 4 to 7 are skipped).`
- Task 4 paragraph began `Work in ...` with no skip rule. Its last bullet was `When the fallback was taken here: ... the stop reason is saved in ./artifacts/t4-probe.log, and no other file changed; the bullets above that need the edits do not apply.`
- Task 5 paragraph began `Run ... render.py once` with no skip rule. Its last bullet was `When the fallback or the recount stop was taken here: ...`
- Task 6: `(only when Task 5 did not fall back)`
- Task 7: `Skip this task entirely when Task 5 fell back.` Its last bullet was `When Task 5 fell back and this task was skipped: ...`
- Task 8: `(a skipped Task 5, 6 or 7 counts as met)`
- Task 10: `When the research chain took the fallback (Task 4 or Task 5 stopped, or the Task 3 count self-test showed a difference), the T1, T2 and T7 entries use the fallback drafts ... and the T3 and T5 entries still say fixed.` Bullet 1 ended `(or the fallback entries say a fix was attempted and open)`.

AFTER (candidate), same hunks:
- slug: `slug: TASK-WF-designSpecRev1-20261221-224625`
- Line 21 gained: `The stop rule below goes beyond ./source.md section 8.6 in one place and beyond section 8.1 in another: its restore list also covers a file that the Task 5 re-render changed ... and Task 8 reads 'a skipped task counts as met' ... (M-02).`
- Line 23: the own folder is `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-224625/`. The archived 210251 package and the archived first package are both allowed.
- Line 26: `Stop rule and fallback for the research chain (Tasks 3 to 7) (M-02).` It now has these parts:
  - **Triggers:** a Task 3 self-test difference; a Task 4 trial-run stop (changed file, nonzero exit, or no `N body lines` line); Task 5 triggers (render exit, per-file gate, status list, `FAILURES: 0`, `SELFTEST OK missed=0`, count self-test still differing after the recount rule); and a recount that moves a cited number.
  - **Three ordered steps:** restore from HEAD with full paths, including "every other path that `git diff HEAD --name-only -- .../renderings` prints, whether the trial run of Task 4 or the re-render of Task 5 changed it". Then run the closing check over `renderings`, `variants` and `counts.json` and append `closing check: 0 paths`. Then append `FALLBACK: Task <n>: <reason>` as the last line.
  - **Marker command:** `grep -l '^FALLBACK:' .dev/tasks/*/TASK-WF-designSpecRev1-20261221-224625/artifacts/*.log`. It exits 0 with a name, 1 with none, and 2 for a wrong path. The Task 1 logs make sure a file always exists.
  - **Skip rules:** "Tasks 4, 5 and 7 each run the marker command first and are skipped entirely when it prints a log name." "Task 6 runs on every path ... edits row 2.5 only when the marker command prints nothing." "Tasks 8 to 11 run on every path. A skipped task writes nothing and counts as met."
- Task 1 bullet 4: `... and `git diff --cached --name-only -- . ':(exclude).dev/tasks'` prints nothing, run from the repository root (the package folders under `.dev/tasks` may already be staged ... a staged path outside `.dev/tasks` ... is a deviation) (M-01).`
- Task 3 bullet 2: `When the self-test printed a difference ...: the difference lines are saved in ./artifacts/t3-selftest.log, followed by the lines closing check: 0 paths and FALLBACK: Task 3: count self-test difference (the last line of that log) ... the first bullet does not apply, and the FALLBACK: line ..., cited by path:line, is the evidence for this bullet (M-02).`
- Task 4 begins `Run the marker command of the Constraints first and skip this task entirely when it prints a log name (M-02).` Its last bullet is `When the marker command of the Constraints prints a log name, the FALLBACK: line of that stop log, cited by path:line, is the evidence ... If the line is in ./artifacts/t3-selftest.log or ./artifacts/t4-probe.log, the bullets above that need the trial run or the edits do not apply (M-02).`
- Task 5 begins with the same skip sentence. Its last bullet is `When the chain took the fallback (this task, Task 3 or Task 4 wrote a FALLBACK: line): that line, cited by path:line, is the stop reason ..., the line closing check: 0 paths of the same log shows ..., and the bullets above that need the re-render do not apply (M-02).`
- Task 6: `(only when the marker command of the Constraints prints no log name; this task runs on every path) (M-02)`
- Task 7 has the skip sentence. Its last bullet is `When the marker command printed a log name and this task was skipped: the bullets above do not apply, the stop reason is the FALLBACK: line of that stop log, cited by path:line (...) ... (M-02).`
- Task 8: `(a skipped task counts as met) (M-02)`
- Task 10: `When the research chain took the fallback (the marker command of the Constraints prints a log name) (M-02), the T1, T2 and T7 entries use the fallback drafts ... and the T3, T5 and T6 entries still say fixed, because Tasks 2, 3 and 6 run on every path (M-02).` Bullet 1 now ends `(or the fallback entries say the fix is open) (M-02)`.

## Prior blocking findings

**M-01: resolved.**
- The Task 1 bullet now reads `git diff --cached --name-only -- . ':(exclude).dev/tasks'` and says it runs from the repository root.
- The exclude pathspec is valid git syntax. It drops every staged `.dev/tasks/...` path and prints only staged paths outside it. At the start of the session nothing outside `.dev/tasks` is staged, so it prints nothing and exits 0.
- A staged package folder no longer fails Task 1. A staged path outside `.dev/tasks` is correctly named a deviation.

**M-02: resolved.** All four defects are repaired in the AFTER text:
- **(a) Task 3 stop skipped Task 6.** Task 6 now "runs on every path". Its row 2.5 edit is conditioned on the marker command printing nothing, and the Task 10 T6 entry still says fixed. The Constraints, Task 6 and Task 10 agree.
- **(b) Task 4 stop left Tasks 5 and 7 without a skip rule.** Tasks 4, 5 and 7 now each start with the marker command and a skip. Task 8 treats a skipped task as met.
- **(c) Success and fallback bullets were not exclusive.** Each of Tasks 3, 4, 5 and 7 now has a fallback bullet that names the stop log and cites the `FALLBACK:` line by `path:line`. Task 3's bullet 2 says the first bullet does not apply. Task 4's last bullet exempts the bullets that need the trial run or the edits. Task 5's last bullet exempts the bullets that need the re-render. Task 7's bullet exempts the bullets above it.
- **(d) The restore list ignored Task 5 re-render changes.** It now includes every path that `git diff HEAD --name-only -- .../renderings` prints, "whether the trial run of Task 4 or the re-render of Task 5 changed it". The closing check also covers `variants` and `counts.json`, and its paths are spelled out in full.
- The requested pieces are all present: the marker command with the package glob, the `closing check: 0 paths` line, and the skip bullets citing `FALLBACK:` by `path:line`.

## Walk of every stop path (AFTER text only)

All five paths below are free of contradictions between texts.

1. **Success path.**
   - The marker command prints nothing. It exits 1 because the Task 1 logs exist, so there is no false exit 2. Tasks 4 to 7 run.
   - Task 6 edits row 2.5 and the README gate is at most `5 5`.
   - All fallback bullets in Tasks 3, 4, 5 and 7 are conditional and exempt.

2. **Task 3 self-test difference.**
   - `./artifacts/t3-selftest.log` ends with the difference lines, `closing check: 0 paths`, and `FALLBACK: Task 3: ...` as its last line.
   - Task 3 bullet 1 is exempt in its own words. Bullets 3 and 4 still hold, because `count.py` keeps its edit.
   - The marker command prints `t3-selftest.log`. Tasks 4, 5 and 7 are skipped. Task 4's last bullet exempts its other bullets, and Task 5's last bullet does the same.
   - Task 6 runs and makes only the `PLAN` fix. Its README gate reads `4 4` and the `FAILURES: 0` bullet still applies.
   - Task 7's skip bullet applies. Tasks 8 to 11 run. Task 10 uses the "fix was not started" opening for T1, T2 and T7, and T3, T5 and T6 say fixed.

3. **Task 4 trial-run stop.**
   - The stop is triggered before any edit. Restore, closing check and `FALLBACK:` are written to `t4-probe.log`.
   - Task 4 bullet 1 is exempt by the last bullet. Bullet 2 would pass anyway, and bullets 3 and 4 are exempt.
   - Task 5 and Task 7 are skipped by the marker command. Task 6 runs with the row 2.5 edit off.

4. **Task 5 gate, validator or recount stop.**
   - The restore reverts the Task 4 edits (`render.py`, `validate.py` and the variant file) and the re-rendered files. It restores `counts.json` if the recount ran.
   - The closing check, an optional `DECISION NEEDED:` line and `FALLBACK:` are appended in the order the Constraints give. This matches the "above it" wording in Task 5's last bullet.
   - Task 7 is skipped. Task 6 runs with row 2.5 off.
   - Task 4's bullets 3 and 4 no longer hold after the restore. That is the known M-03, not repaired in this cycle, and the changed text does not make it worse.

5. **Task 6 README gate failure.** This is not a stop trigger. The hand edit applies and the chain goes on. Nothing in the changed text conflicts with it.

6. **Recount with no cited number moving.**
   - The Task 5 body still does not tell the executor to rerun `count.py --selftest` after the bare recount. Bullet 2 therefore still depends on the saved output.
   - This is the known M-04, not repaired in this cycle. The new trigger wording "still prints a difference after the recount rule" does not make it worse and slightly helps. It is not reported as blocking.

Plan gate rules checked on the changed text, against `/home/coder/.claude/skills/sc-workflow-protocol/refs/quality-gates.md`:
- There are no new checkbox or numbered lines.
- The `(M-01)` and `(M-02)` tags are not REQ ids. They are clutter in the text and do not break a gate.
- The `to-do` mentions are explanatory text, not operational links with a prefix.
- Task numbers stay contiguous, `Depends on` still names a lower task, and Task 3's `Start state` bullet is present.

The paths in the closing check and the restore list exist on disk, checked by Glob: `counts.json`, the variant file, `renderings/README.md`, and `render.py`, `validate.py` and `write_readme.py` under `renderings/tools`.

## Findings

**N1 (Medium, origin=unchanged, non-blocking, depends on a changed line).**
- Task 10's scope-check sentence still says "(this plan's package folder is matched by its pattern, the archived first package by its folder name, ...)". The changed Allowed files line now also allows the archived 210251 package `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/`, which is untracked and will show in `git ls-files --others`.
- Task 10 does say to compare each path with "the allowed files of the Constraints", so a careful executor passes. A literal reader of the parenthetical could list the 210251 folder as a deviation.
- Nothing named rests on it, so it stays Medium and is not repaired in this cycle.

**N2 (Note, form).**
- Task 7 says "Run the marker command ... first" but the sentence sits after the edit instructions. The word "first" governs.
- Tags like `(M-02)` are left in the plan text.
- A render crash (traceback) in Task 3 is not literally "prints a difference". The Task 4 and Task 5 triggers do cover nonzero exits.
- Untracked files that the trial render might create are "reported" but nowhere recorded. The closing check cannot see them.

No new blocking finding. Every changed hunk was checked for contradictions, unreachable stop paths, unmet bullets and commands that fail from the repository root.

## Verdict

PASS

Coverage: scoped PASS: changed lines + prior blockers; 0 critical or major finding(s) deferred, demoted or withdrawn

Covered:
- All 18 changed hunks of the diff.
- The two prior blockers, M-01 and M-02.
- The six walked paths above.
- The plan gate rules.
- The correctness of the marker command and the closing-check commands from the repository root.

Follow-up candidates, none of them blocking:
- N1.
- N2.
- The already-known M-03 and M-04, unchanged.

## Findings block

```findings-v1
{"id": "F1", "severity": "MINOR", "blocking": false, "category": "contradiction", "anchor": "the archived first package by its folder name", "anchor2": "the archived earlier packages `.dev/tasks/*/TASK-WF-designSpecRev1-20261221-210251/`", "refs": ["M-02"], "claim": "Task 10's scope-check sentence names only the archived first package while the changed Allowed files line also allows the untracked 210251 package, so a literal reader could report that folder as a deviation."}
{"prior": "M-01", "status": "resolved"}
{"prior": "M-02", "status": "resolved"}
```
