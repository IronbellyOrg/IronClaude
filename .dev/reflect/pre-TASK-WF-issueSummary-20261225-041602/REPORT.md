```yaml
contract_version: 1.9.0
status: partial
mode: pre
tier_reached: 2
confidence_calibrated: 0.73
citations_total: 99
citations_revalidated: 99
citations_dropped: 0
citations_inferred: 13
citation_budget_policy: full_reread
coverage_degraded: null
```

# Second review of the plan for issue 1442 (pre-execution, Tier 2)

## In plain words

Background: This is the second review of the plan for issue 1442 (research whether one file can be read from a `.zip` without unpacking it, add a workflow that packs old `.dev` records, and move `.dev` into its own repository as a submodule, a separate repository shown as a folder). The first plan failed its review and was rebuilt once; this review is of the rebuilt plan. Two independent reviewers read it against the issue summary, their cards were debated and merged, a fault-finding pass probed the result, and every file and line the merged review cites was re-read.
What each answer does: No answer needed. The verdict is FAIL with 8 blocking findings. A rebuilt plan is never rebuilt a second time, so the blocking findings are repaired on a copy of the plan and the copy is reviewed again, for at most two more rounds, before anyone is asked to approve it.
Risks: Nobody ran a git or hook behaviour test (the one attempt was refused by this session's launch guard), so five blocking findings rest in part on git's documented behaviour. If one is wrong, a repair would be unnecessary; none would make the plan less safe. The first two tasks (the `.zip` research) have no finding against them.

## Inferred requirements (Pass 2)

| Id | Quote | Citation | Match |
|---|---|---|---|
| INF-001 | "Give each project's `.dev` folder its own GitHub repository, mounted into the project as a submodule (a separate repository shown as a folder), starting with this one." | source.md:28 | none by the string rule |
| INF-002 | "Add repeatable workflows that pack old `.dev` data into single files that can still be searched and read, and remove the originals only after checking the archive." | source.md:28 | none by the string rule |
| INF-003 | "First answer whether `.zip` allows reading one file without unpacking the rest; if yes, use `.zip`." | source.md:28 | Task 2 |
| INF-004 | "These must be fixed and tested before anything is moved." | source.md:20 | none by the string rule |
| INF-005 | "Unsaved work inside a `.dev` submodule can be lost at worktree removal. Nothing checks commits made inside `.dev` but not pushed (outside the Decide results), and nothing saves ignored files inside `.dev`, although today's backup includes them." | source.md:81 | Task 8 |
| INF-006 | "A new worktree does not fetch submodules, so `.dev` is an empty folder that workers write plain files into. No task checked or saved those files before removal." | source.md:82 | Task 8 |
| INF-007 | "A worktree with `.dev` fetched holds a `.git` file, so the cleanup script keeps it as "holds another checkout" for ever, and git may refuse to remove a worktree with submodules unless forced. No task changed either." | source.md:83 | Task 8 |
| INF-008 | "The scratch worktree test could not fail: a local scratch clone is kept as "not our repo" whatever the fix does, and archive and retire need a merged pull request. The repair must be designed together with M3, and it must say who records the layout answer after the test (a conditional answer recorded before the test must not open the move by itself)." | source.md:84 | none by the string rule |
| INF-009 | "The plan gate also reads each package as committed, so that an uncommitted delete cannot hide a failed review. That read sees nothing inside a submodule, and the only planned test used an untracked package." | source.md:85 | none by the string rule |
| INF-010 | "The large-file test ran the hook on an unstaged file, which the hook does not check, so it would always report "no change needed". An acceptance check that cannot fail is blocking." | source.md:86 | none by the string rule |
| INF-011 | "The staging rule task updated one pinning test, while other tests pin the same sentences, and its acceptance check ("no installed primitive still states the old rule") contradicted a test that requires the old words. Name the files;" | source.md:87 | none by the string rule |
| INF-012 | "A test that runs an ignore check on a path under `.dev/` would fail once `.dev` is a submodule; the search for tests that need `.dev` missed it, and the only check that would expose it ran after the move." | source.md:88 | Task 13 |
| INF-013 | "The move had no step for untracked and ignored local files already in `.dev` in existing checkouts, nor for committed `.dev` work on open branches." | source.md:89 | Task 8 |
| INF-014 | "`restore` wrote files without a write flag, although the criteria say a flag is needed to write or remove anything." | source.md:90 | none by the string rule |
| INF-015 | "Converting the old archives without updating the index and the restore instructions leaves lookup and restore pointing at removed files." | source.md:94 | none by the string rule |
| INF-016 | "The sweep task's acceptance check asked for detection (a monitor setting, a filter no tracked file selects) that its design did not add." | source.md:95 | Task 11 |
| INF-017 | "The template workflow for the new repository did not make the evidence rules file available, so the check would stop with a missing-policy error." | source.md:96 | Task 10 |
| INF-018 | "Six statements rest on knowledge of the tools and must be observed, not assumed." | source.md:100 | none by the string rule |

Summary: parsed 19 of 19 (coverage_pct 1.0000); union 27 of 37 (coverage_pct_union 0.7297); unmapped_requirements: none; unmapped_requirements_union: INF-001, INF-002, INF-004, INF-008, INF-009, INF-010, INF-011, INF-014, INF-015, INF-018; inferred 18, parsed 19, so the parse-density guard does not fire; S_dev_density 0.270.

No inferred row was dropped: each quote was matched against its cited line of `source.md` when the coverage table was built. Coverage: 19 of 19 labelled requirements have a task (1.0000); with the 18 inferred rows, 27 of 37 (0.7297). The ten unmatched rows (INF-001, INF-002, INF-004, INF-008, INF-009, INF-010, INF-011, INF-014, INF-015, INF-018) are unmatched by the string rule only; reading the plan, each has a task that addresses it (Tasks 5, 9, 12, 14 and 15 among them), and the findings below say where those tasks fall short.

## Deviations and findings (merged review)


<!-- Source: Base modified per Change 1 and Change 6 (verdict and counts), with the statements the refactoring plan requires under "Also required in the merged card" -->
**Verdict: FAIL.** This card holds 18 findings: 8 are blocking (M1 to M8), 10 are Medium (M9 to M18, real weaknesses that do not block), and none is a note; 6 carry the reviewer label CRITICAL (M1 to M6). Tasks 1 and 2 (the archive format research, the only tasks before the first stop-and-ask point at Task 3) have no finding against them. All paths are relative to /home/coder/workspaces/worktrees/IronClaude/issue-1442, "Plan" means .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md and "Spec" means source.md in the same folder, and as a reading note: reviewer 1 wrote the base card, reviewer 2 wrote the second card, and "the probe" is the fault-finding pass whose points are numbered INV-001 to INV-009.

### Grading rule used for every finding

<!-- Source: refactoring plan, section "Grading rule used for every finding", copied word for word -->
A finding is blocking when correcting the plan text would change a named task step or acceptance check that a later step rests on, when a required step is absent in substance, or when following the text could lose or expose data. A finding about data loss or a safety boundary is not downgraded because it rests on git behaviour nobody ran; it stays open until a run settles it. A real weakness that nothing named rests on is Medium (`"severity":"MAJOR","blocking":false`). A form-only defect is a note (`MINOR`).

### Blocking findings

<!-- Source: Base modified per Change 1 (id) and Change 4 (repair, invariant probe INV-002) -->
**M1. A second packing run for the same week or month can destroy data (data-loss).**
Task 3 (plan:73) writes "one archive per period", reads back the new items, then removes the originals. Nothing says what happens when that period's archive or index already exists.
This would happen in normal use, because items from one week reach the 7-day age on different days. Overwriting loses the items whose originals an earlier run removed, and every acceptance check (plan:77-82) would still pass.
The probe (INV-002) shows that the one-clause repair named in the debate, "append to, or refuse, an existing period archive", is not complete: refusing leaves later items of that period never packed, and appending needs rules that plan:73-82 lack.
Repair needed: a rule for a period whose archive or index already exists that never overwrites (for example a new numbered part and appended index rows), with a test of two runs in one period.

<!-- Source: Base modified per Change 1 (id) and Change 3 (kept at full scope and widened, invariant probe INV-003) -->
**M2. The list of unsaved work and the definition of a clean checkout disagree, so removing a worktree can delete the only copy of commits inside `.dev` (data-loss).**
Reviewer 1 wrote: plan:152 defines unsaved work as commits not on any remote "on any branch of the `.dev` checkout". A submodule (a separate repository shown as a folder) is normally checked out with no branch, so commits made there are on no branch, and neither are stashes (a stash is a set of changes set aside with git's stash command). The same line calls a checkout "clean" only when every commit is on the remote. The test at plan:159 would pass with a commit made on a branch.
The finding in this card is: the "unsaved work" list and the "clean" definition of plan:152 disagree, the list names no stash, and neither the list nor the test at plan:159 covers a commit reachable only from another local branch, the reflog (git's local record of where a branch pointed before) or a stash.
Both advocates in the debate narrowed this finding to stashes, because the "clean" definition covers commits on no branch (reviewer 1's advocate: "Only the stash is a real gap."; reviewer 2's advocate: "F2: blocking, stash only.").
This card does not narrow it, because the probe shows the narrowing is unsafe. The pattern the cleanup script uses today (`rev-list HEAD --not --remotes`, `scripts/worktree_cleanup.py:383`, `394-395`) sees only commits reachable from the current commit. A commit on another local branch, or one left behind when the checkout moves back to the recorded commit, is missed by the check and by the bundle (the file the script saves commits into), and the test at plan:159 passes anyway. The script already uses `--all --reflog` for nested repositories (line 417).
Repair needed: one definition used by both the rule and the bundle (every commit reachable from any local ref, the current commit, the reflog or a stash that is not reachable from a remote ref), and one test per kind.

<!-- Source: Base modified per Change 1 (id) and Change 4 (repair, invariant probe INV-001) -->
**M3. Ignored files and secrets can be published inside an archive (safety).**
Packing reads the folder on disk, and no task limits it to tracked files (files git already records) or scans for secrets.
Ignored files in a finished task package (`.env`, `*.pem`, `secrets/`, see `.gitignore:166-174`; the debate corrected this citation to lines 166-175) would go into a `.zip` that Task 5 makes committable and Task 6 stages.
The plan says this repository is public (plan:262), and commit checks cannot read inside a zip. The cleanup script scans for secrets before its own save (`worktree_cleanup.py:4565-4582`).
The probe (INV-001) shows that the one-clause repair is not complete. With tracked-only packing or a secret scan, the plan still removes originals (plan:73) and requires packed items gone (plan:128), so ignored files in a packed item are either deleted without being archived or left behind, and a scan hit has no stated outcome.
Repair needed: pack tracked files only, or scan first; and say what happens to an item that holds an ignored file or a scan hit (it is skipped and reported, and nothing in it is removed), with a test.

<!-- Source: Base modified per Change 1 (id); repair is the base's own, as the refactoring plan requires under "Also required in the merged card" -->
**M4. The first check of Task 5 cannot pass (unpassable-check).**
Task 5 adds an ignore exception (a rule starting with `!` that makes git stop ignoring a path) and requires `git check-ignore -v <archive>.zip` to print nothing (plan:104, plan:109).
With `-v`, git also prints a matching `!` rule, so the command prints something even when the archive is not ignored. The spec uses the same command (spec line 65).
Repair needed: use `git check-ignore -q`, expect exit code 1 for the archive and 0 for a `.zip` elsewhere, and say that the spec's wording "prints nothing" is met in substance by "not ignored".

<!-- Source: Base modified per Change 1 (id); Variant 2 per Change 2 (same defect, citations and repair) -->
**M5. Task 8 needs git behaviour that Task 7 never observes (missing-requirement).**
- plan:154 removes the `.dev` checkout with "the git command that file shows to work". None of Task 7's cases (plan:139) runs such a command, or retries removal afterwards.
- The cases also omit `orca worktree rm` (the Orca tool's command for removing a worktree), which the script uses for Orca worktrees (`worktree_cleanup.py:5197-5201`).
- They also omit what the script's `git clean` step does with saved files inside a submodule (lines 5182-5186).

plan:31 then requires Task 8 to halt. `git submodule deinit`, the obvious candidate, also changes configuration that all worktrees share.
Reviewer 2 reported the same defect as its finding F1, and cited plan:139, plan:154, plan:31, the acceptance check that rests on it (plan:160, which requires successful removal without force) and spec lines 83-84.
Repair needed, in reviewer 2's words: "Add a probe case that observes the fallback procedure and verifies subsequent unforced removal before the implementation task relies on it." Also add cases for `orca worktree rm` and for `git clean` inside a submodule.

<!-- Source: Base modified per Change 1 (id) and Change 7 (kept blocking, orchestrator's decision recorded) -->
**M6. The plan check that runs before a push can miss a failed plan inside `.dev` (unpassable-check).**
plan:169 reads "committed" paths inside `.dev` without saying which commit to compare against. Comparing with `.dev`'s own latest commit shows nothing as committed. That choice passes all three submodule tests (plan:174-176), yet misses a failed package that is committed in `.dev` and still on disk. A plain folder refuses that today.
The two advocates disagreed on the grade (blocking against Medium), and the orchestrator decided to keep it blocking. Both advocates agree on the facts, and the orchestrator read them in `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py:1847-1873`: today's code compares against the merge base (the last commit two branches share) with the base branch, and plan:169 names no commit.
The spec requires that the gate "still counts the task packages" after the move (REQ-1442016). Correcting the text adds a named compare commit and one acceptance check, so the finding meets the first test of the grading rule. Reviewer 2's advocate called it "a close call".
Repair needed: name the commit to compare against (the `.dev` commit recorded in this repository at the merge base), and add the test "a failed package committed in `.dev` after that commit and still on disk is refused".

<!-- Source: Base modified per Change 1 (id) and Change 4 (repair, invariant probe INV-007) -->
**M7. The safety inspection of the sweep (a read-only status report across worktrees) has a hole (safety).**
plan:198 reads configuration with `git config --file <path> --list`. With `--file`, git does not follow included files unless `--includes` is given.
A filter program (a program that git runs on file content) defined in an included file passes the inspection, and the following `git status` can run it. The existing inspection reads without `--file` (`probes.py:118`).
The tests at plan:202 would not catch this if the setting is written directly in the file.
The probe (INV-007) adds that the new `.dev` read of plan:198 does not carry `--ignore-submodules=all`, so a submodule nested inside `.dev` brings settings the inspection never reads.
Repair needed: read configuration so that included files are seen (or report unknown when any include key is present), and keep `--ignore-submodules=all` on the new read; one test for each.

<!-- Source: invariant probe per Change 5 (INV-005; new finding, no reviewer id) -->
**M8. The check before the move misses modified and staged `.dev` files (data-loss).**
plan:264 lists untracked and ignored files under `.dev/` and the commits of open branches. Modified or staged tracked `.dev` files (files git records that have changes not yet committed) are in neither list.
plan:26 keeps `.dev/tasks/` staged, so staged but uncommitted records are the normal state of a worktree.
The plan's own goal (plan:15) is that no unsaved `.dev` work can be lost in any state a worktree can be in, so a missing state is a required step absent in substance.
What git does to such files when the checkout takes the commit that replaces `.dev` is not observed by any case of Task 7 (plan:139 covers a committed change only).
This finding comes from the probe (INV-005), not from a reviewer, and the orchestrator confirmed the two plan lines.
Repair needed: add modified and staged tracked files to the preflight list and to the saved archive of plan:264, and add the matching case to Task 7.

### Findings that do not block (Medium)

<!-- Source: Base modified per Change 1 (id) and Change 6 (regraded Medium) -->
**M9. The reason Task 12 gives for not testing removal is partly false, and one pass condition cannot fail (unpassable-check).**
plan:211 says archive and retire (the cleanup script's save step and removal step) need a merged pull request. With the `--as oneoff` option they do not (`worktree_cleanup.py:2413-2415`, `4394`). Nothing attempts removal, so "no worktree was removed while..." (plan:219) is always true, and whether retire still works (spec line 71) is not learned before the move. The "not our repo" block depends only on the owner name in the origin address (lines 88, 1357, 2377).
It is Medium because both advocates graded it "F8: not blocking, Medium": the reason "not our repo" alone supports the plan's decision not to claim a real removal, the other clauses of plan:219 can fail, and plan:275 repeats archive and retire on the real repository.
The false sentence comes from the spec itself (`source.md` line 84), so the plan copied it.

<!-- Source: Base modified per Change 1 (id) and Change 6 (regraded Medium) -->
**M10. Task 15 never checks that the new repository holds everything it removes (missing-requirement).**
The content is copied (plan:266), the plan waits for the coordinator and owner, then stops tracking `.dev/`. No step or check (plan:271-277) compares the two file lists, so a partial copy, or records merged in the meantime, can pass, since tests that need `.dev` skip.
It is Medium because both advocates graded it "F9: not blocking, Medium": history is not rewritten (plan:266) and local files are saved (plan:264), so nothing is lost for good, and the spec requires no content comparison.

<!-- Source: Base modified per Change 1 (id) -->
**M11. No task says which `.dev` branch workers use (missing-requirement).**
No task says which `.dev` branch a worker commits to or who pushes it. Nor does any say which `.dev` branch counts for the saved results of Decide (the tool that answers worker questions for the owner). The findings block cites plan:152 and plan:247.

<!-- Source: Base modified per Change 1 (id) -->
**M12. No task looks for product code that asks the main repository about `.dev` (missing-requirement).**
After the move, `orca_worktree.py:440` reports nothing tracked, and the issue launcher copies issue files into a `.dev` that has not been fetched. The findings block cites plan:232.

<!-- Source: Base modified per Change 1 (id) -->
**M13. The archive folder and the finish date of an item are never defined (missing-requirement).**
Tasks 3 to 6 never name "the archive folder", or say how an item's finish date is read. File times in a fresh checkout are the checkout time. The findings block cites plan:73 and plan:104-109.

<!-- Source: Base modified per Change 1 (id) -->
**M14. Task 14 changes rule text for projects that have not moved yet (other).**
Task 14 changes rule text installed for every project before those projects have moved (plan:247). It does not require the wording to stay correct where `.dev` is a plain folder.

<!-- Source: Base modified per Change 1 (id) and Change 8 (widened, invariant probe INV-006) -->
**M15. Nothing checks what the ignore rules of the new repository contain (other).**
Nothing checks what the new repository's ignore rules contain (plan:188-191). Missing entries would let raw evidence, sweep reports or run logs be committed there.
The probe (INV-006) adds that after the move new archives are governed by the template ignore rules, so a template that ignores `*.zip` would let a later packing run commit deletions without the archive.

<!-- Source: Base modified per Change 1 (id) -->
**M16. Task 15 has no step for a `.dev` folder that is not empty when the submodule is fetched (missing-requirement).**
Task 15 saves local `.dev` files elsewhere and deletes none (plan:264), then fetches the submodule. If git refuses a non-empty folder, no step moves the files aside or puts them back.

<!-- Source: invariant probe per Change 8 (INV-004; new finding, no reviewer id) -->
**M17. The `.dev` state is read once and removal can stop halfway (missing-requirement).**
The `.dev` state is read once (plan:152) and the `.dev` checkout is removed before the worktree (plan:154). There is no re-read before removal and no case for a worktree removal that fails after `.dev` is gone (plan:159-163).

<!-- Source: invariant probe per Change 8 (INV-008; new finding, no reviewer id) -->
**M18. Two edge cases of packing have no rule (missing-requirement).**
There is no rule for a single item over the 100 MB part limit (plan:73, plan:81, plan:113), and Task 6 requires an archive and fewer files even when nothing is selected (plan:128-129).

### What was checked and what was not

<!-- Source: Base original (reviewer 1's account of what it read) -->
Reviewer 1 says it read the whole brief, the spec, and plan lines 130-219. In the code it read the relevant parts of:

- `scripts/worktree_cleanup.py`: allowed commands, removal rules, save and removal steps, single-worktree commands.
- The plan check that runs before a push (`remediate.py`).
- The sweep, a read-only status report across worktrees (`probes.py`).
- The rules for bulky files (`vcs_evidence.py`) and the issue launcher's copy step (`orca_worktree.py`).
- `.gitignore`, `tests/test_precommit_evidence_exclusions.py`, and the places that say "always staged".

Reviewer 1 ran nothing. It did not open `tests/sweep/`, `tests/skills/test_plan_gate.py` or the analysis files. It has no finding on the six rule files the staging-rule task names, because they match its search.

<!-- Source: Variant 2 per the refactoring plan's "Changes NOT Being Made" rows X-001 and C-005 (recorded as reviewer 2's own claims only) -->
Reviewer 2's own claims are that it read the complete brief, the plan and the spec, checked all 19 acceptance criteria against the acceptance bullets of the covering tasks, and checked all 13 carried-forward review findings and the six tool behaviours that the spec requires execution to observe. Reviewer 2 also says it ran no command; this card does not adopt the claim about the 13 carried-forward findings, because it has no evidence per item, and reviewer 2's advocate conceded in the debate that the check of the 19 criteria missed the Task 5 defect (M4).

<!-- Source: refactoring plan, "Also required in the merged card" (limits) -->
Limits of this review:

- No reviewer, advocate or fault-finder ran a git or hook behaviour test.
- The orchestrator's one attempt to observe `git check-ignore -v` in a throwaway folder was refused by this session's launch guard (a block set when the session was started).
- M2, M4, M5, M7 and M8 rest in part on git's documented behaviour, so a run should confirm them.

<!-- Source: refactoring plan, "Also required in the merged card" (corrections to the base found in the debate) -->
Corrections to the base card found in the debate:

- The `.gitignore` citation in reviewer 1's finding F3 (now M3) is lines 166-175, not 166-174.
- The base card says it read plan lines 130-219, while it cites plan lines 73 to 277.

### Origin of each finding

<!-- Source: Base modified per Change 1 (one numbering with an origin table; invariant probe INV-009) -->
"F" ids are the ids each reviewer used in its own card. "INV" ids are points of the probe. The reviewer label is the severity word the reviewer wrote; it is information and not the grade.

| Id | Origin | Reviewer label | Grade in this card |
|----|--------|----------------|--------------------|
| M1 | Reviewer 1, F1 | CRITICAL | Blocking |
| M2 | Reviewer 1, F2, kept at full scope and widened by INV-003 | CRITICAL | Blocking |
| M3 | Reviewer 1, F3, repair widened by INV-001 | CRITICAL | Blocking |
| M4 | Reviewer 1, F4 | CRITICAL | Blocking |
| M5 | Reviewer 1, F5, with reviewer 2, F1 | CRITICAL (reviewer 1), MAJOR (reviewer 2) | Blocking |
| M6 | Reviewer 1, F6 | CRITICAL | Blocking |
| M7 | Reviewer 1, F7, repair widened by INV-007 | MAJOR | Blocking |
| M8 | New, from the probe (INV-005) | None (no reviewer id; labelled MAJOR in the findings block) | Blocking |
| M9 | Reviewer 1, F8 | MAJOR, marked blocking by reviewer 1 | Medium |
| M10 | Reviewer 1, F9 | MAJOR, marked blocking by reviewer 1 | Medium |
| M11 | Reviewer 1, F10 | MAJOR | Medium |
| M12 | Reviewer 1, F11 | MAJOR | Medium |
| M13 | Reviewer 1, F12 | MAJOR | Medium |
| M14 | Reviewer 1, F13 | MAJOR | Medium |
| M15 | Reviewer 1, F14, widened by INV-006 | MAJOR | Medium |
| M16 | Reviewer 1, F15 | MAJOR | Medium |
| M17 | New, from the probe (INV-004) | None (no reviewer id; labelled MAJOR in the findings block) | Medium |
| M18 | New, from the probe (INV-008) | None (no reviewer id; labelled MAJOR in the findings block) | Medium |

### Findings block

<!-- Source: Base modified per Change 1 (the content of merged-findings-block.txt, copied byte for byte) -->
```findings-v2
{"id":"M1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 3 writes one archive per period with no rule for an existing archive or index; a second run in the same period can overwrite it after the earlier originals were already removed.","refs":["REQ-1442010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":63,"line_end":63}]}
{"id":"M2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 8 lists unsaved commits only 'on any branch' and names no stash; commits reachable only from another local branch, a detached HEAD, the reflog or a stash can be removed with the worktree.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":152,"line_end":152},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":159,"line_end":159}]}
{"id":"M3","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Packing has no tracked-only limit, secret scan or rule for ignored files in a packed item, so an ignored .env or *.pem can enter a committed archive in this public repository.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":123,"line_end":123},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":262,"line_end":262}]}
{"id":"M4","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 adds a '!' re-include rule, then requires 'git check-ignore -v' on the zip to print nothing; with -v git prints the matching '!' rule, so the check cannot pass.","refs":["REQ-1442012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":104,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":65,"line_end":65}]}
{"id":"M5","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 relies on a Task 7 observation of how to remove the .dev checkout and then the worktree unforced; Task 7 has no such case, nor orca worktree rm or git clean inside a submodule, so Task 8 must halt.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":139,"line_end":143},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":154,"line_end":160},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":31,"line_end":31},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":83,"line_end":84}]}
{"id":"M6","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 9 names no compare commit inside .dev; using .dev HEAD passes every listed check yet misses a failed plan package that is committed there and still on disk.","refs":["REQ-1442016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":169,"line_end":177},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":69,"line_end":69}]}
{"id":"M7","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Task 11 inspects config with 'git config --file', which skips included files, and its new read drops --ignore-submodules=all; a filter in an included file or a nested submodule's settings can start a program.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":198,"line_end":203}]}
{"id":"M8","severity":"MAJOR","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 15's preflight lists untracked and ignored .dev files and open branches' commits, but not modified or staged tracked .dev files, the normal state while .dev/tasks is always staged.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":264,"line_end":264},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":26,"line_end":26}]}
{"id":"M9","severity":"MAJOR","blocking":false,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 says archive and retire need a merged pull request (false with the --as option), and its clause 'no worktree was removed' cannot fail because nothing attempts removal.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":211,"line_end":211},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":219,"line_end":219},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":84,"line_end":84}]}
{"id":"M10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 15 has no step or check that the new .dev repository holds every file removed from tracking; a partial or stale copy can pass all its acceptance checks.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":266,"line_end":277}]}
{"id":"M11","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task says which .dev branch workers commit to, who pushes it, or which .dev branch counts for Decide results, while Task 8 keeps worktrees with unpushed .dev commits.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":152,"line_end":152},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":247,"line_end":247}]}
{"id":"M12","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task searches product code that queries the parent repository about .dev; after the move the issue launcher sees nothing tracked and writes into an unfetched .dev.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":232,"line_end":232}]}
{"id":"M13","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Tasks 3 to 6 never name the archive folder or say how an item's finish date is read; file times in a fresh checkout are the checkout time.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":104,"line_end":109}]}
{"id":"M14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 14 changes the staging rule installed for all projects without requiring the wording to stay correct where .dev is still a plain folder.","refs":["REQ-1442017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":247,"line_end":247}]}
{"id":"M15","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 10 never lists or checks the content of the new repository's ignore rules, so raw evidence could become committable there and new archives could be ignored after the move.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":185,"line_end":191}]}
{"id":"M16","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 15 saves local .dev files but deletes none, with no step to move them aside and restore them if git refuses to fetch a submodule into a non-empty folder.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":264,"line_end":264}]}
{"id":"M17","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 reads the .dev state once and removes the .dev checkout before the worktree, with no re-read before removal and no case for a worktree removal that fails after .dev is gone.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":152,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":159,"line_end":163}]}
{"id":"M18","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No rule covers a single item larger than the 100 MB part limit, and Task 6 requires an archive and fewer files even when the recorded packing age selects nothing.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":81,"line_end":81},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":113,"line_end":113},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":128,"line_end":129}]}
```

## Evidence check

An independent validator re-read all 99 file and line citations of the merged review (63 in the finding text, 36 in the findings block). None was unfounded and all 18 findings are kept. Seven citations are right in substance but imprecise:

- M2: `scripts/worktree_cleanup.py:394-395` is the count and object read; the bundle pattern the text also describes is at line 412.
- M3: `.gitignore:166-174` should read 166-175.
- M5 (text and findings block): of spec lines 83-84, line 83 carries the claim; line 84 is about the scratch test.
- M11 (text and findings block): pushing inside `.dev` is discussed at plan line 245, so the citation should read 245-247.
- M12: `orca_worktree.py:440` shows the tracked-file query only; the copy step is at lines 463-530.

The validator also found sentences that go further than their cited lines. They do not remove a finding, and a repair must not rest on them:

- M2: plan line 152 says "on any branch of the `.dev` checkout", so the list does cover a commit on another local branch; only the test at plan line 159 fails to pin it. What the plan text still leaves out is a stash and a commit that only the reflog or a detached checkout holds, and the two definitions on that line still disagree.
- M5: Task 8 must halt only on the branch where unforced removal is refused (plan line 154).
- M7: plan line 198 says nothing about `--ignore-submodules=all` on the new read; "drops" should read "does not require".
- M8: plan line 26 says only that `.dev/tasks/` is staged; that staged, uncommitted records are the normal state of a worktree is an inference.
- M9: plan lines 209-211 do have retire run on the scratch copy; it is expected to refuse as "not our repo".
- M17: the `.dev` checkout is removed before the worktree only after a refusal, and "one read" in plan line 152 means one shared read, not necessarily a single moment.
- M18: plan line 128 asks for archives per period of packed data; only the fewer-files check at plan line 129 clearly fails when nothing is selected.

Not checked by the validator: the quotes from the debate and the reviewer cards, the reviewers' accounts of what they read, and any git or hook run.

## Inferred-claim audit

- `citations_inferred: 13`
- Inferred-fraction: `13 / 99` = 0.13

Thirteen statements about how git behaves cannot be proved by any cited line (in M2 twice, M3, M4 twice, M5, M6, M7 twice, M12, M13, M15 and M16). The card's limits section names the blocking ones; the validator listed all thirteen.

## Recommendations

### Recommendation R-001: Repair the 8 blocking findings on a copy of the plan

- **File:** .dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md (repaired on a copy that is placed as a new package; this one is archived, never edited)
- **Change:** Apply the "Repair needed" line of each of M1 to M8, and nothing else.
- **Verifier:** A re-review of the placed plan marks M1 to M8 resolved and reports no new blocking finding; `remediate.py route` prints `none` or `medium`.
- **Linked deviation(s):** M1, M2, M3, M4, M5, M6, M7, M8
- **Priority:** P0

### Recommendation R-002: Observe the git behaviours the findings rest on

- **File:** scripts/dev_submodule_probe.py (named by the plan's Task 7; created only when the plan is executed)
- **Change:** Task 7's cases must cover the removal fallback and the unforced removal after it, `orca worktree rm`, `git clean` inside a submodule, and a checkout with modified or staged `.dev` files taking the commit that replaces `.dev`.
- **Verifier:** The repaired plan's Task 7 lists each case, and Task 8 quotes each from the observation file.
- **Linked deviation(s):** M5, M8
- **Priority:** P0

### Recommendation R-003: Repair the Medium findings in the one Medium pass

- **File:** the repaired plan
- **Change:** After no blocking finding is open, repair M9 to M18 in one separate pass, then run one final review.
- **Verifier:** The final review reports no blocking finding.
- **Linked deviation(s):** M9, M10, M11, M12, M13, M14, M15, M16, M17, M18
- **Priority:** P1
