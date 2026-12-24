model: gpt-6.1-sol family: gpt rung: T1 launch: opus family-fallback: no verified GPT spawn path

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Met before (review-2.md:3). The text still overstates three things: "served when all of these hold" also covers switched-off projects (attempt-2.diff:19), the loop runs "for every repository Orca knows" although other owners are skipped (attempt-2.diff:29, src/superclaude/cli/issue_watch/repos.py:140-141), and a switched-off project does not start by itself (attempt-2.diff:27). | Steps 2, 3, 4 |
| T8.AC2 | Met before (review-2.md:4). "A generated config has no list" (attempt-2.diff:75) is false for older generated configs that name a local file (attempt-2.diff:180), which the loader still reads (src/superclaude/cli/issue_watch/cycle.py:390). | Steps 5, 7, 9, 10 |
| T8.AC3 | Met before (review-2.md:5). I checked all seven table rows against the source and found none false. | None: keep the table as it is |
| T8.AC4 | Met before (review-2.md:6). Two sentences are too broad. The `approvers` step does not fail on every unreadable role list (attempt-2.diff:32, src/superclaude/cli/issue_watch/first_run.py:270-276). The stored wait is not always the one GitHub asked for (attempt-2.diff:115, src/superclaude/cli/issue_watch/github.py:686-692). | Steps 6, 11, 21 |
| T8.AC5 | The way back covered only the missing list (attempt-2.diff:236). The old version checks the owner first, and its built-in owner is `IronbellyOrg` only (review-2.md:10, docs/testing/v6.4.0/sysop/E03-issue-watch.md:458). The baseline step has the same gap (attempt-2.diff:192). Step 3(c) lets a person remove a source, which the old version refuses (attempt-2.diff:193, docs/testing/v6.4.0/sysop/E03-issue-watch.md:196). | Steps 15 to 20 |
| T8.AC6 | Met before (review-2.md:8). | None. Step 20 names only the two allowed organizations and adds no list file |

differs-by: every sentence about the old version is written from all the checks its sweep makes, in order (allowed owner, then list key, then list read), instead of patching the one sentence the reviewer quoted.

steps:

1. Restore `docs/designs/issue-watcher-setup.md` to its state before the task, then apply attempt-2.diff. Make the replacements below. Each old text occurs once. Change nothing else.

2. Section 0.1.
   - Old: `A project is served when all of these hold:`
   - New: `A project is eligible when all of these hold:`

3. Section 0.1.
   - Old: ``(unless that computer's `allowed_owners` leaves the organization out).``
   - New: ``(unless that computer's `allowed_owners` leaves the organization out, or the project is switched off as described below).``

4. Section 0.1.
   - Old: `For every repository Orca knows, the loop does this:`
   - New: `For every repository Orca knows whose owner is allowed, the loop does this:`

5. Section 0.1, item 1.
   - Old: ``A leftover local `<name>-approvers.txt` is never read by a generated config.``
   - New: ``A local `<name>-approvers.txt` left by an earlier version is read only by a config that names it in `approvers_file`.``

6. Section 0.1, item 2.
   - Old: ``The `approvers` step fails when nobody could approve (`no_approver_evidence`) or the role list cannot be read (`approvers_unreadable`); no label is created then.``
   - New: ``The `approvers` step fails when nobody can be shown to be able to approve: the reason is `approvers_unreadable` when the role list could not be read, else `no_approver_evidence`. No label is created then. A config whose local list holds a usable id passes this step even when the role list cannot be read.``

7. Section 0.1, "To approve an issue". The old text leaves out the retired list, which is still read with roles off (src/superclaude/cli/issue_watch/cycle.py:356-361).
   - Old: `(holding the maintain or admin role, or listed in a local approvers file)`
   - New: ``(holding the maintain or admin role when `approver_roles` is `"on"`, or on a list that the config reads)``

8. Section 2 table. The key is allowed with roles on, and not needed with roles off when the retired source is given (src/superclaude/cli/issue_watch/cycle.py:346-368).
   - Old: ``| `approvers_file` | only with `approver_roles` off | none |``
   - New: ``| `approvers_file` | with `approver_roles` off, unless `approvers_source` is given | none |``

9. Section 3.
   - Old: `**A generated config has no list.** The maintain and admin role holders of the repository approve. Three things follow:`
   - New: ``**A config that this version generates has no list.** The maintain and admin role holders of the repository approve. (A config from an earlier version that names a local `approvers_file` still reads that file.) Three things follow:``

10. Section 3.
    - Old: `A hand-written config may add a static list in a local file, an additional list of accounts whose approval counts.`
    - New: `A config may also name a static list in a local file, an additional list of accounts whose approval counts.`

11. Section 3.2. Exit 3 counts as a failed child, but a sweep that also hits a rate limit reports the wait instead (src/superclaude/cli/issue_watch/cli.py:583-587).
    - Old: ``stores the wait GitHub asked for; any other failure ends it with exit 3, `approvers_unreadable`, which makes the sweep unhealthy.``
    - New: ``stores the wait GitHub asked for (3600 seconds when GitHub gives no usable time); any other failure ends it with exit 3, `approvers_unreadable`, which `run-all` counts as a failed child (section 10.1).``

12. Section 3.3. The bracket reads as a full list but omits a launch account that is opted out or dropped (src/superclaude/cli/issue_watch/cycle.py:690-699, 758-764).
    - Old: `(all excluded, none readable, or none at all)`
    - New: `(for example all are excluded, the role list could not be read, or there are none)`

13. Section 3.4. These inherited sentences became false with this change (src/superclaude/cli/issue_watch/cycle.py:356-366).
    - Old: `accounts on the approvers file still approve.`
    - New: `accounts on a local approvers file still approve, and a config with no list stops instead (section 3.2).`
    - Old: ``(or remove the key). The next cycle gives the earlier answers; no code is removed.``
    - New: ``(or remove the key) in a config that names a local `approvers_file`. The next cycle gives the earlier answers; no code is removed. A config that names the retired source reads that list again, which works only while the list exists. A config with no list is refused with roles off (`config_invalid`), so give it a local `approvers_file` first.``

14. Section 3.6. The generator writes roles on (src/superclaude/cli/issue_watch/generate.py:210).
    - Old: ``The switch to `approver_roles: "on"` is a separate step that needs the owner's answer (section 3.4, step 5); it has not been done on any host.``
    - New: ``In a config you wrote by hand, the switch to `approver_roles: "on"` is a separate step that needs the owner's answer (section 3.4, step 5); a generated config already has it on.``

15. Section 3.8, the paragraph before the steps. This carries the instruction added at approval.
    - Old: the whole paragraph that starts `**Before the first upgrade, check the roles.**`
    - New: ``**Before the first upgrade, check the roles.** The moment a computer runs the new version, a config with roles on stops reading its list in IronClaude: **a listed approver who holds no maintain or admin role stops being an approver on that computer at once.** (A local `approvers_file` is still read.) Eligible `IronbellyGroup` projects also start by themselves after the upgrade, and so do eligible `IronbellyOrg` projects that had no list, unless that computer's `allowed_owners` leaves the organization out (section 0.1).``

16. Section 3.8. Steps 2, 5 and 7 state no gate.
    - Old: `Do these steps in order. Each has a gate; do not go on until it holds.`
    - New: `Do these steps in order. Where a step has a gate, do not go on until it holds.`

17. Section 3.8, step 2. The old version hides the `IronbellyGroup` projects that will start.
    - Old: ``the projects marked `would_generate`, and the computer's `allowed_owners`. Neither command prints `allowed_owners`: read `issue-watch-defaults.json` in the config directory.``
    - New: ``the projects marked `would_generate`, the `IronbellyGroup` projects marked `skipped foreign_owner`, and the computer's `allowed_owners`. Neither command prints `allowed_owners`: read `issue-watch-defaults.json` in the config directory. When that file or key is absent, the old version serves only `IronbellyOrg` and the new version serves both organizations. When the key names only `IronbellyOrg`, `IronbellyGroup` projects stay off after the upgrade too, until a person adds that name.``

18. Section 3.8, step 3(c).
    - Old: ``(c) a source that is not the retired one is changed or removed by a person, and `allowed_owners` names nothing outside `IronbellyOrg` and `IronbellyGroup` (the new version refuses both).``
    - New: ``(c) a person replaces any source that is not the retired one, either with the retired one (when the project has one of the three lists) or with a local `approvers_file` (only removing the key would make the old version refuse the config), and `allowed_owners` names nothing outside `IronbellyOrg` and `IronbellyGroup`. The new version refuses any other source and any other owner.``

19. Section 3.8, steps 5 and 7. The first replacement also answers the open note that no command is named. The command output is at src/superclaude/cli/issue_watch/cli.py:145-156.
    - Old: ``the automatic setup ends enabled, a dry run would launch an issue a maintain holder approved, and an approval by a write-only account gives `not_approved`.``
    - New: ``the automatic setup ends enabled (`first-run.txt` starts with `first-run: passed`). Then run `superclaude issue-watch once --dry-run --config <file>`: it prints `would_launch: <issue number>` for an issue that a maintain holder approved, and the `decision` line in `<state_dir>/audit.jsonl` for an issue that a write-only account approved has the reason `not_approved`. A cycle stops at the first issue it would launch, so run it a second time if the `not_approved` line is missing.``
    - Old: `A forgotten computer on the old version uses its saved copy for at most 3600 seconds, then exits 3`
    - New: `For each config that names one of the lists, a forgotten computer on the old version uses its saved copy for at most 3600 seconds, then exits 3`

20. Section 3.8, the way back. This fixes F2.3. The owner rule must cover every `IronbellyGroup` project: GFxAI has one of the three lists and belongs to `IronbellyGroup` (docs/designs/sc-issue-command.md:280).
    - Old: the whole paragraph that starts `**Going back.**`
    - New: ``**Going back.** Go back to the old version only while the three lists exist: after step 7 it stops on every config that names one of them. Until then it runs the old configs as before. It refuses a config that the new version generated without a list (`config_invalid`), while its sweep can still say `sweep: clean`. For each such config a person does this by hand. (1) Give the config a list: for a project that has one of the three list files, add `approvers_source` (the value in the table of section 2); for any other project, add a local `approvers_file` (section 3). (2) For an `IronbellyGroup` project, also check `allowed_owners` in `issue-watch-defaults.json`. Without that key the old version's sweep serves only `IronbellyOrg`, and it skips a project whose owner the key does not name as `foreign_owner`. Write `["IronbellyOrg", "IronbellyGroup"]` there to serve both. Until this is done, the old version's sweep does not run that project.``

21. Section 10.1. A project that was just generated can print two lines, and the overall line has a fixed order (src/superclaude/cli/issue_watch/cli.py:558-592).
    - Old: `` `run-all` prints one line per repository and one overall line.`` (without the leading space)
    - New: `` `run-all` prints its result lines for the repositories and then one overall line.`` (without the leading space)
    - Old: ``A sweep that skips a config as `config_invalid` or `config_unreadable` ends `sweep: unhealthy (a config was refused)` with exit 1.``
    - New: ``The overall line is the first of these that applies: `sweep: error <reason>` (exit 1); `sweep: unhealthy (a config was refused)` (exit 1: a config was skipped as `config_invalid` or `config_unreadable`); `sweep: waiting until <time>` (exit 0: a rate limit); `sweep: unhealthy (a child failed)` (exit 1: a child could not start, was killed, or ended with an exit other than 0, 5 or 75); `sweep: clean` (exit 0).``

22. Section 12, the "Under `run-all`" bullet. It says only the age rule covers a refused config, which contradicts section 10.1 (src/superclaude/cli/issue_watch/cli.py:575-582).
    - Old: `a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check`
    - New: `a repository that is not enabled, and a failed pre-check`
    - Old: ``it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`).``
    - New: ``it prints `sweep: unhealthy (a child failed)` and exits 1 (`_report` in `cli.py`). So is a configuration that the sweep skips as unreadable or invalid: it prints `sweep: unhealthy (a config was refused)` and exits 1.``

23. Check the result.
    - Run `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/issue_watch`. That first test pins headings of this guide, and no step touches them.
    - Search the guide for each old text above and for `no_approvers_in_repo` and `approvers_read_failed`. All must be absent.

Notes for the parent:
- **Outside the named sections:** steps 13, 14 and 22 touch sections 3.4, 3.6 and 12, which the task does not list. Review 1 blocked on the same kind of inherited sentence, so I included them. Drop them if you want the strict section list.
- **Old version:** I read its code in `/home/coder/workspaces/worktrees/IronClaude/issue-1728/src/superclaude/cli/issue_watch/`. It confirms the owner list, the refusals and the clean sweep. The citations above use only files you allowed.
- **Left alone:** the `dispatch.py` line numbers in section 12 are out of date. That paragraph already warns that they move.
- **Not checked:** I ran no test or command, and I did not check any computer's real config.

Files: the guide is `/home/coder/workspaces/worktrees/IronClaude/issue-1715/docs/designs/issue-watcher-setup.md`. The review and diff are in `/home/coder/workspaces/worktrees/IronClaude/issue-1715/.dev/tasks/to-do/TASK-WF-designSpec-20261224-005112/artifacts/retries/T8/`.
