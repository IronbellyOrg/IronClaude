## Verdict

FAIL. There are 9 blocking findings and 6 that do not block.

## What I checked

I read the whole brief, the spec, and plan lines 130-219. In the code I read the relevant parts of:

- `scripts/worktree_cleanup.py`: allowed commands, removal rules, save and removal steps, single-worktree commands.
- The plan check that runs before a push (`remediate.py`).
- The sweep, a read-only status report across worktrees (`probes.py`).
- The rules for bulky files (`vcs_evidence.py`) and the issue launcher's copy step (`orca_worktree.py`).
- `.gitignore`, `tests/test_precommit_evidence_exclusions.py`, and the places that say "always staged".

I ran nothing. Where a finding depends on how git behaves, it rests on git's documentation as I know it, and a run should confirm it. I did not open `tests/sweep/`, `tests/skills/test_plan_gate.py` or the analysis files. I have no finding on the six rule files the staging-rule task names: they match my search. Sending this card with SendMessage was blocked by the session's launch-level guard, so it is returned only here.

## Findings

**F1. A second packing run for the same week or month can destroy data.** Task 3 (plan line 73) writes "one archive per period", reads back the new items, then removes the originals. Nothing says what happens when that period's archive or index already exists. This would happen in normal use, because items from one week reach the 7-day age on different days. Overwriting loses the items whose originals an earlier run removed. Every acceptance check (lines 77-82) would still pass.

**F2. Removal can delete the only copy of commits inside `.dev`.** Line 152 defines unsaved work as commits not on any remote "on any branch of the `.dev` checkout". A submodule is normally checked out with no branch, so commits made there are on no branch, and neither are stashes. The same line calls a checkout "clean" only when every commit is on the remote, so the two definitions disagree. The test at line 159 would pass with a commit made on a branch.

**F3. Ignored files and secrets can be published inside an archive.** Packing reads the folder on disk, and no task limits it to tracked files or scans for secrets. Ignored files in a finished task package (`.env`, `*.pem`, `secrets/`, see `.gitignore:166-174`) would go into a `.zip` that Task 5 makes committable and Task 6 stages. The plan says this repository is public (line 262), and commit checks cannot read inside a zip. The cleanup script scans for secrets before its own save (`worktree_cleanup.py:4565-4582`).

**F4. Task 5's first check cannot pass.** Task 5 adds an ignore exception (a `!` rule) and requires `git check-ignore -v <archive>.zip` to print nothing (lines 104, 109). With `-v`, git also prints a matching `!` rule. The spec uses the same command (line 65), so the plan should use `git check-ignore -q`, expect exit code 1, and say why.

**F5. Task 8 needs git behaviour that Task 7 never observes.**
- Line 154 removes the `.dev` checkout with "the git command that file shows to work". None of Task 7's cases (line 139) runs such a command, or retries removal afterwards.
- The cases also omit `orca worktree rm`, which the script uses for Orca worktrees (`worktree_cleanup.py:5197-5201`).
- They also omit what the script's `git clean` step does with saved files inside a submodule (lines 5182-5186).

Line 31 then requires Task 8 to halt. `git submodule deinit`, the obvious candidate, also changes configuration that all worktrees share.

**F6. The plan check can miss a failed plan inside `.dev`.** Line 169 reads "committed" paths inside `.dev` without saying which commit to compare against. Comparing with `.dev`'s own latest commit shows nothing as committed. That choice passes all three submodule tests (lines 174-176), yet misses a failed package that is committed in `.dev` and still on disk. A plain folder refuses that today.

**F7. The sweep's safety inspection has a hole.** Line 198 reads configuration with `git config --file <path> --list`. With `--file`, git does not follow included files unless `--includes` is given. A filter program defined in an included file passes the inspection, and the following `git status` can run it. The existing inspection reads without `--file` (`probes.py:118`). The tests at line 202 would not catch this if the setting is written directly in the file.

**F8. Task 12's reason for not testing removal is partly false, and one pass condition cannot fail.**
- Line 211 says archive and retire need a merged pull request. With the `--as oneoff` option they do not (`worktree_cleanup.py:2413-2415`, `4394`).
- The "not our repo" block depends only on the owner name in the origin address (lines 88, 1357, 2377), so a scratch copy can be set up to pass it. Actually applying retire also writes to the evidence repository, so it needs the coordinator's go.
- As written, nothing attempts removal, so "no worktree was removed while..." (line 219) is always true. Whether retire still works (spec line 71) is not learned before the move.

**F9. Task 15 never checks that the new repository holds everything it removes.** The content is copied (line 266), the plan waits for the coordinator and owner, then stops tracking `.dev/`. No step or check (lines 271-277) compares the two file lists. A partial copy, or records merged in the meantime, can pass, since tests that need `.dev` skip.

**F10 (not blocking).** No task says which `.dev` branch a worker commits to or who pushes it. Nor does any say which `.dev` branch counts for Decide's saved results (Decide answers worker questions for the owner).

**F11 (not blocking).** No task looks for product code that asks the main repository about `.dev`. After the move, `orca_worktree.py:440` reports nothing tracked, and the launcher copies issue files into a `.dev` that has not been fetched.

**F12 (not blocking).** Tasks 3 to 6 never name "the archive folder", or say how an item's finish date is read. File times in a fresh checkout are the checkout time.

**F13 (not blocking).** Task 14 changes rule text installed for every project before those projects have moved. It does not require the wording to stay correct where `.dev` is a plain folder.

**F14 (not blocking).** Nothing checks what the new repository's ignore rules contain (lines 188-191). Missing entries would let raw evidence, sweep reports or run logs be committed there.

**F15 (not blocking).** Task 15 saves local `.dev` files elsewhere and deletes none (line 264), then fetches the submodule. If git refuses a non-empty folder, no step moves the files aside or puts them back.

## Findings block

```findings-v2
{"id":"F1","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 3 writes one archive per period with no rule for an existing one; a second run in the same period can overwrite it after the earlier originals were already removed.","refs":["REQ-1442010"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":82},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":63,"line_end":63}]}
{"id":"F2","severity":"CRITICAL","blocking":true,"category":"data-loss","lens":"reflect-pre","claim":"Task 8 counts unpushed commits only 'on any branch' of .dev; detached-HEAD commits (normal for submodules) and stashes are missed, so worktree removal can delete them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":152,"line_end":152},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":159,"line_end":159}]}
{"id":"F3","severity":"CRITICAL","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Packing has no tracked-only limit or secret scan, so ignored files such as .env or *.pem can enter a committed zip in this public repository, unseen by commit checks.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":123,"line_end":123},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":262,"line_end":262}]}
{"id":"F4","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 5 adds a '!' re-include rule, then requires 'git check-ignore -v' on the zip to print nothing; with -v git prints the matching '!' rule, so the check cannot pass.","refs":["REQ-1442012"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":104,"line_end":109},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":65,"line_end":65}]}
{"id":"F5","severity":"CRITICAL","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 8 relies on a Task 7 observation of how to remove the .dev checkout; Task 7 has no such case, nor orca worktree rm or git clean inside a submodule, so Task 8 must halt.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":139,"line_end":139},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":154,"line_end":154},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":31,"line_end":31}]}
{"id":"F6","severity":"CRITICAL","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 9 names no compare commit inside .dev; using .dev HEAD passes every listed check yet misses a failed plan package that is committed there and still on disk.","refs":["REQ-1442016"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":169,"line_end":177},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":69,"line_end":69}]}
{"id":"F7","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"Task 11 inspects config with 'git config --file', which skips include files; a filter defined in an included file passes and the following git status can run its program.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":198,"line_end":202}]}
{"id":"F8","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 12 wrongly says retire needs a merged PR (--as does not), attempts no removal, so 'no worktree was removed' cannot fail and retire stays untested before the move.","refs":["REQ-1442018"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":211,"line_end":211},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":219,"line_end":219},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/source.md","line_start":71,"line_end":71}]}
{"id":"F9","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 15 has no step or check that the new .dev repository holds every file removed from tracking; a partial or stale copy can pass all its acceptance checks.","refs":["REQ-1442013"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":266,"line_end":277}]}
{"id":"F10","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task says which .dev branch workers commit to, who pushes it, or which .dev branch counts for Decide results, while Task 8 keeps worktrees with unpushed .dev commits.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":152,"line_end":152},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":247,"line_end":247}]}
{"id":"F11","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No task searches product code that queries the parent repository about .dev; after the move the issue launcher sees nothing tracked and writes into an unfetched .dev.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":232,"line_end":232}]}
{"id":"F12","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Tasks 3 to 6 never name the archive folder or say how an item's finish date is read; file times in a fresh checkout are the checkout time.","refs":["REQ-1442006"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":73,"line_end":73},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":104,"line_end":109}]}
{"id":"F13","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 14 changes the staging rule installed for all projects without requiring the wording to stay correct where .dev is still a plain folder.","refs":["REQ-1442017"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":247,"line_end":247}]}
{"id":"F14","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 10 never lists or checks the content of the new repository's ignore rules, so raw evidence, sweep reports or run logs could become committable there.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":185,"line_end":191}]}
{"id":"F15","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"Task 15 saves local .dev files but deletes none, with no step to move them aside and restore them if git refuses to fetch a submodule into a non-empty folder.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-issueSummary-20261225-041602/TASK-WF-issueSummary-20261225-041602.md","line_start":264,"line_end":264}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m] (the environment's model id; the system prompt also calls it Claude Fable 5.2)
