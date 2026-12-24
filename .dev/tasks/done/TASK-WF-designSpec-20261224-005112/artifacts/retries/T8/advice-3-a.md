model: claude-opus-5-6 family: claude rung: top launch: opus

outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T8.AC1 | Met before (`review-2.md:3`). Two claims are too wide. The list at `attempt-2.diff:19-25` is given as enough for a project to be served, but a checkout under `/tmp` is skipped (`src/superclaude/cli/issue_watch/repos.py:72-74`) and the first run must also pass. | Steps 2 to 5 |
| T8.AC2 | Met before (`review-2.md:4`). `attempt-2.diff:75` says a generated config has no list. An existing config is never rewritten (`src/superclaude/cli/issue_watch/generate.py:186-187`), so an older one keeps its local list. | Step 7 |
| T8.AC3 | Met before (`review-2.md:5`). I checked every table row against `src/superclaude/cli/issue_watch/cycle.py:355-368` and `src/superclaude/cli/issue_watch/predicates.py:298-314`. All are true. | None |
| T8.AC4 | Met before (`review-2.md:6`). `attempt-2.diff:115` says the cycle stores "the wait GitHub asked for". With no usable time it stores 3600 seconds (`src/superclaude/cli/issue_watch/github.py:679-692`), and a dry run does not save the store (`src/superclaude/cli/issue_watch/cycle.py:2215-2218`). | Step 8 |
| T8.AC5 | Missed (`review-2.md:10`). `attempt-2.diff:236` offers a local `approvers_file` as enough for a new `IronbellyGroup` project, but the old version's built-in owner is `IronbellyOrg` only (`docs/testing/v6.4.0/sysop/E03-issue-watch.md:458`). Steps 2, 3, 5 and 7 of the runbook also have gaps (`attempt-2.diff:191-196`). | Steps 11 to 16 |
| T8.AC6 | Met before (`review-2.md:8`). | None. The new `allowed_owners` advice in step 16 names only the two organizations. |

differs-by: Every statement about the old version is checked against the old version's own source, and the way back is split by kind of project. Earlier attempts patched one sentence at a time.

I read the old source in `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/`, a checkout that still has the code from before this change.

steps:

1. Restore `/home/coder/workspaces/worktrees/IronClaude/issue-1715/docs/designs/issue-watcher-setup.md` to its state before the task, then apply `attempt-2.diff`. Make only the replacements below. Each "old" text appears once.

2. Section 0.1, eligibility (two replacements).
   - Old: `A project is served when all of these hold:`
   - New: `A project is eligible when all of these hold:`
   - Old: ``- Orca has a record of the checkout, the `Coordinator` worktree exists,``
   - New: ``- Orca has a record of the checkout (one that is not under `/tmp`), the `Coordinator` worktree exists,``

3. Section 0.1, item 1. Older configs may still name that local file (`cycle.py:522-524`).
   - Old: ``A leftover local `<name>-approvers.txt` is never read by a generated config.``
   - New: ``A config generated this way never reads a leftover local `<name>-approvers.txt`. An existing config is never rewritten, so one that names a local file in `approvers_file` goes on reading it.``

4. Section 0.1, item 2. A usable local list passes the step even when the role read fails (`first_run.py:269-276`, `cycle.py:758-764`).
   - Old: ``The `approvers` step fails when nobody could approve (`no_approver_evidence`) or the role list cannot be read (`approvers_unreadable`); no label is created then.``
   - New: ``The `approvers` step fails when no one can be shown to be an approver: with the reason `approvers_unreadable` when the role list could not be read, else `no_approver_evidence`. A local list with a usable id passes the step even when the role read fails. After a failed `approvers` step no label is created.``

5. Section 0.1, approving an issue. Roles count only when switched on, and the retired list still counts with roles off.
   - Old: `(holding the maintain or admin role, or listed in a local approvers file)`
   - New: ``(holding the maintain or admin role while `approver_roles` is `"on"`, or on a list that the config reads)``

6. Section 2 table. With roles off, the retired source also satisfies the loader (`cycle.py:356-366`).
   - Old: ``| `approvers_file` | only with `approver_roles` off | none |``
   - New: ``| `approvers_file` | when `approver_roles` is off and there is no `approvers_source` | none |``

7. Section 3 (three replacements). `check-config` prints a holder count, and the ids appear only on the gain lines (`cycle.py:793-811`).
   - Old: `**A generated config has no list.**`
   - New: `**A config that the generator writes now has no list.**`
   - Old: ``Read the holders with `check-config`, and remove one``
   - New: ``Read who can approve with `check-config` (with no list, its `approver_gains_authority` lines name every account id that can approve), and remove one``
   - Old: `A hand-written config may add a static list in a local file,`
   - New: `A config may add a static list in a local file,`

8. Section 3.2.
   - Old: `a rate limit ends it with exit 5 and stores the wait GitHub asked for;`
   - New: `a rate limit ends it with exit 5, and a real cycle stores the wait GitHub asked for (3600 seconds when GitHub gives no usable time);`

9. Section 3.3. An unreadable role list means "not shown", not "nobody" (`cycle.py:822-823`).
   - Old: `none of the listed ids and role holders may approve (all excluded, none readable, or none at all), so as it stands nobody can approve.`
   - New: `none of the listed ids and role holders can be shown to be an approver (for example all are excluded, the role list is unreadable, or there are none).`

10. Section 3.4, rollback. This is outside the task's listed sections, but this branch made the sentence false and section 3.8 sends readers there (`cycle.py:362-366`).
    - Old: ``The next cycle gives the earlier answers; no code is removed.``
    - New: ``The next cycle gives the earlier answers; no code is removed. This works only for a config that names a list. With roles off, a config with neither `approvers_file` nor `approvers_source` is `config_invalid`, so give it an `approvers_file` first.``

11. Section 3.8, opening paragraph (two replacements). Configs with a local list are not affected, and projects of both organizations can start.
    - Old: `a config with roles on stops reading the list:`
    - New: `a config with roles on that names one of these lists stops reading it:`
    - Old: ``Eligible `IronbellyGroup` projects also start by themselves from that moment (section 0.1).``
    - New: ``After the upgrade, eligible projects that had no list, `IronbellyGroup` projects included, also start by themselves, unless the computer's `allowed_owners` leaves their organization out (section 0.1).``

12. Section 3.8, step 2. The old dry run shows `IronbellyGroup` projects as `foreign_owner`, so recording only `would_generate` misses the ones that will start.
    - Old: ``the projects marked `would_generate`, and the computer's `allowed_owners`. Neither command prints `allowed_owners`: read `issue-watch-defaults.json` in the config directory.``
    - New: ``the projects marked `would_generate` or `skipped foreign_owner`, each config's `repo`, and the computer's `allowed_owners`. An `IronbellyGroup` project can show as `foreign_owner` on the old version and start after the upgrade; the line gives only the project's name, so look up its owner. Neither command prints a config's `repo` or the `allowed_owners`: read the config file, and `issue-watch-defaults.json` in the config directory. With no such file or key, the old version serves `IronbellyOrg` only and the new version serves both organizations.``

13. Section 3.8, step 3, gate (c). Only removing the source stops the old version, which refuses a config with neither key (`attempt-2.diff:53`). The new version also refuses a foreign `repo` (`cycle.py:334-335`).
    - Old: ``(c) a source that is not the retired one is changed or removed by a person, and `allowed_owners` names nothing outside `IronbellyOrg` and `IronbellyGroup` (the new version refuses both).``
    - New: ``(c) a person replaces a source that is not the retired one with a local `approvers_file` or with the retired source (do not only delete it: the old version refuses a config with neither), and no config's `repo` and no `allowed_owners` entry names an owner outside `IronbellyOrg` and `IronbellyGroup`. The new version refuses all three.``

14. Section 3.8, step 5. This also settles the advisory note that the proof step names no command (`cli.py:145-156`, `cycle.py:1410-1437`).
    - Old: ``the automatic setup ends enabled, a dry run would launch an issue a maintain holder approved, and an approval by a write-only account gives `not_approved`.``
    - New: ``the automatic setup ends with `"enabled": true` in the config. Then run `superclaude issue-watch once --dry-run --config <file>`: for an issue a maintain holder approved it prints `would_launch: <issue number>`, and the decision line of an issue approved by a write-only account has the reason `not_approved`. A dry run stops at the first issue it would launch, so run it again if the other issue has no decision line yet. The project is enabled, so a timed sweep can launch the approved issue for real.``

15. Section 3.8, step 7. Configs with a local list do not stop.
    - Old: ``A forgotten computer on the old version uses its saved copy for at most 3600 seconds, then exits 3 with `approvers_unreadable`: an error, not silence.``
    - New: ``On a forgotten computer with the old version, a config that names one of the lists uses its saved copy for at most 3600 seconds, then its cycles exit 3 with `approvers_unreadable`: an error, not silence.``

16. Section 3.8, way back (F2.3). Replace the whole paragraph that starts `**Going back.**` with this text:

    ```markdown
    **Going back.** Here the old version means the one just before this change. Until the lists are deleted it still works for old configs. It refuses a config that names no list (`config_invalid`), while its sweep can still say clean. So a project that the new version set up does not run on the old version until a person edits its config:

    - **The project has one of the three list files:** add `approvers_source` (section 2) to its config. That works only while the lists exist.
    - **The project has no list file:** add a local `approvers_file` (section 3) to its config.
    - **The project belongs to `IronbellyGroup`:** it needs one thing more. The old version's built-in owner list is `IronbellyOrg` only, so its sweep skips the project as `foreign_owner` unless `allowed_owners` in that computer's `issue-watch-defaults.json` names it. Write both names, `["IronbellyOrg", "IronbellyGroup"]`, because the key replaces the built-in list.
    ```

17. Section 10.1. A repository set up in the same sweep gets two lines, and a stored wait gives only the overall line (`cli.py:558-592`, `dispatch.py:379-383`).
    - Old: `` `run-all` prints one line per repository and one overall line.``
    - New: `` `run-all` prints the result of each repository it considered and then one overall line.``

18. Section 12, the bullet that starts ``Under `run-all`, the sweep writes no `cycle` line``. This is also outside the listed sections and was made false by this branch (`cli.py:575-582`).
    - Old: `a repository that is not enabled or whose configuration is unreadable or invalid, and a failed pre-check`
    - New: ``a repository that is not enabled, a configuration that is unreadable or invalid (the exit code of `run-all` covers this one too: `sweep: unhealthy (a config was refused)`, exit 1), and a failed pre-check``

19. Run `uv run pytest tests/docs/test_watcher_runbook_unified.py tests/issue_watch`. Then search the guide for `no_approvers_in_repo` and `approvers_read_failed`, and expect no match.

I checked the other attempt-2 statements about current behaviour and found no further false one. I ran no command or test.

Left alone, for the parent to log:
- **Section 3.6:** it says `approver_roles: "on"` "has not been done on any host". That sentence predates this task and conflicts with `.dev/brainstorms/20261223-191039-issue-1715-watcher-no-project-file/merged-requirements.md:238`.
- **Section 12:** its `dispatch.py` line numbers have moved by about ten lines. The text already warns that they move.
