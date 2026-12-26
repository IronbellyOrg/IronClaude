persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

# Reflect Reviewer: Deviation Findings

**Reviewer persona**: analyzer (is the planned change correct against the real code)
**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1766
**Diff scope**: plan review before any code (head 12af8d09e)
**Timestamp**: 2026-12-25
**Total deviations**: 5 (2 blocking)

## Deviations

| # | Category | Location | What diverged | Evidence (file:line) | Severity |
|---|----------|----------|---------------|----------------------|----------|
| 1 | Regression | plan Task 3, lines 94-106 | Blocking (Decision): Task 3 misses an existing test that its change breaks. The test switches off both of today's pinned plugins (Ponytail and TypeSafe), then asserts that no catalogue folder is written. The new pinned Understand-Anything stays on, so the folder is written. This affects the Task 3 test run, the Task 6 full run and the source's acceptance check 3. The plan cites this test as `:282-303`, but it runs to line 323 and the failing assertion is on that line. | `tests/cli/test_install_user_setup.py:304-323`; `src/superclaude/cli/install_user_setup.py:474-478` | HIGH |
| 2 | Drift | plan line 105 | Blocking (Decision): the Task 3 test filter includes the word `pin`, which also selects `test_playwright_installer_is_version_pinned`. Task 2 adds that test and it fails until Task 5, so Task 3's acceptance check cannot pass. | plan lines 73, 105, 129; `src/superclaude/cli/install_user_setup.py:594` | HIGH |
| 3 | Drift | plan lines 34 and 169 | Medium: nobody is given the source's check 4 (a fresh install on a throwaway workspace). The plan's "by-hand" run only tests the settings merge. The plan does say check 4 was not run, and the source forbids running it on this machine, but it names no one to run it before the issue is closed. | `source.md:66`, `source.md:90` | MEDIUM |
| 4 | Drift | plan lines 34 and 72 | Medium: the installer answers "already installed" only if Claude Code records the pinned commit. Nobody has checked what it records for a plugin taken from a subfolder. | `src/superclaude/cli/install_user_setup.py:462-469` | LOW |
| 5 | Drift | plan line 19 (list of files to change) | Medium: two documents will still say the Orca check crashes on odd output. | `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2075`; `docs/designs/issue-watcher.md:106` | LOW |

## Adherence summary

- Spec units audited: 21
- Fully adherent: 18
- Authorized expansion: 0 | Necessary deviation: 1 (the subfolder source form, already decided) | Drift: 2 (acceptance checks 3 and 4) | Regression: 0 as spec units. Row 1 is the broken test behind check 3.

## Notes

**Fixes**
- **Row 1:** in Task 3, also switch off `understand-anything@ironclaude` in that test, at lines 307-311.
- **Row 2:** add `and not playwright` to the filter, or name that test as a second expected failure.
- **Rows 3 and 4:** say who runs check 4 before the issue is closed, and have them run the installer twice. The second run should report "already installed".

**What I checked and found sound**
- The settings count of 28.
- The single match for acceptance check 1.
- The six new tests should each fail on today's code.
- The nine-plus-one split of odd Orca replies against `launch.py`.
- The only Playwright command argument the Task 5 search would find.

**Not checked**
- I ran no tests or code; the failures in rows 1 and 2 come from reading the code.
- I did not verify the upstream plugin, its commit, or how Claude Code treats a subfolder source.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3 misses a test (test_install_user_setup.py:304-323) that switches off only two pinned plugins and asserts no catalogue folder exists. Understand-Anything stays on, the folder is written, and the Task 3 run and Task 6 full run fail.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":96,"line_end":105},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":65,"line_end":65}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"unpassable-check","lens":"reflect-pre","claim":"Task 3's test filter word 'pin' also selects test_playwright_installer_is_version_pinned, added in Task 2 and failing until Task 5. The criterion excepts only the both-copies test, so it cannot pass.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":105,"line_end":105},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":73,"line_end":73}]}
{"id":"F3","severity":"MAJOR","blocking":false,"category":"missing-requirement","lens":"reflect-pre","claim":"No one is assigned source check 4 (fresh install on a throwaway workspace); the plan's by-hand run only tests the settings merge. Every plan check can pass while Claude Code never installs the subfolder plugin entry.","refs":[],"citations":[{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":66,"line_end":66},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/source.md","line_start":90,"line_end":90},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":34,"line_end":34}]}
{"id":"F4","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"'Already installed' needs the recorded commit to equal the pin (install_user_setup.py:462-469). Unverified for a subfolder plugin; if it differs, every run updates over the network again. The workspace check should run the installer twice.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":34,"line_end":34},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":72,"line_end":72}]}
{"id":"F5","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"After Task 6, SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md:2075 and issue-watcher.md:106 still say the Orca check raises on odd output; no task updates or mentions them.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan03PinnedPlug-20261225-190230/TASK-WF-plan03PinnedPlug-20261225-190230.md","line_start":19,"line_end":19}]}
```

reviewer_model_self_report: claude-gw-tier1b[1m]
