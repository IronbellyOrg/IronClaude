persona: analyzer
model_class: sonnet
model: claude-sonnet-5-6

# Reflect Reviewer: Deviation Findings

**Reviewer persona**: analyzer (plan review before code, checked against the real code)
**Grounding root**: /home/coder/workspaces/worktrees/IronClaude/issue-1766
**Diff scope**: none (plan against its source and the code)
**Timestamp**: 2026-12-26
**Total deviations**: 7
**Verdict**: FAIL (4 blocking, 1 medium, 2 notes)

"plan:N" means line N of `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md`. `source.md` sits in the same folder. The code files are under `src/superclaude/cli/`.

## Deviations

| # | Category | Location | What diverged | Evidence | Severity |
|---|---|---|---|---|---|
| 1 | Drift | plan:64 | Blocking (Safety): affected action: `init-lite --scaffold` can still write into `.claude/` and replace a link the user keeps there | `init_lite.py:206` follows the whole path; `init_lite.py:233` replaces the last entry itself | HIGH |
| 2 | Drift | plan:42, 91 | Blocking (Decision): affected action: accepting Task 3; the reuse test passes without the required link reset or "complete" mark | `install_codegraph.py:351-353` | MEDIUM |
| 3 | Drift | plan:47-49, 110 | Blocking (Decision): affected action: accepting Task 4; no check looks at which files the new note names | `tests/cli/test_install_keep.py:432-434` | MEDIUM |
| 4 | Drift | plan:38, 73 | Blocking (Decision): affected action: accepting Task 2; "no report file when refused" has no check | `init_lite.py:354-359` | MEDIUM |
| 5 | Drift | plan:86 | Medium: the previous codegraph version can be deleted one run early | `install_codegraph.py:343, 375-380` | MEDIUM |
| 6 | Drift | plan:69 | Note: the by-hand test home is empty, not pre-filled as the source says | `source.md:69-74` | LOW |
| 7 | Drift | plan:103 | Note: wrong line numbers for the templates "Skipped" block | `install_templates.py:100-105` | LOW |

**1. The scaffold check misses two folder layouts.** The check asks where the full target path ends up after following every link. The write does not follow the last link; it replaces that directory entry.
- **Link inside `.claude/`:** `project-guidance/refs` links to `.claude/skills/x` (the plan's own "refs" case), and `.claude/skills/x/README.md` is itself a link to a file outside `.claude/`.
  - The full path ends outside, so the check allows it.
  - With `--force`, or without it if that link is broken, scaffold text replaces the entry inside `.claude/`.
  - `SKILL.md` lands in the real `.dev` folder, so it triggers no refusal either.
  - Fix: also run the same unchanged check on `path.parent`, and add this as a test case. Normal runs and the existing "refs is a plain file" test are unaffected.
- **Linked skills folder:** `.claude/skills` links to a shared folder, and `project-guidance` links to `.claude/skills`.
  - The target resolves outside `.claude/`, so the files appear under `.claude/skills/`.
  - The parent check does not catch this. Either handle it, or say in the plan and changelog that it is not covered.

Today's code does the same. The defect is that the plan's goal (plan:15) and changelog line (plan:124) would claim it is fixed.

**2. The reuse test cannot fail for two things the source requires** (`source.md:26`: set the links again and mark the receipt, the installer's record, complete).
- After the first install, the `~/.codegraph/current` link already points at the version folder, and the receipt already says complete.
- A reuse path that only returns success therefore passes, and no other listed test reaches this path.
- Fix: before the second run, delete `current` and set `complete` to false, then assert both are restored.

**3. The file names in the new note are untested.**
- The existing test looks only for the words `differ from this version`, and the new guard test edits no file.
- A build passes everything if it prints the header with no names, or lists every skipped file once one differs.
- So plan:110 is wrong that the guard shows unchanged files are not named.
- Fix: in the edited-file case, assert that the list after that header holds exactly the edited file. plan:49 ("Nothing else in the file changes") must allow this.

**4. The test never asserts that the report file is absent.**
- The by-hand check lists only `.claude/`, so it does not cover this either.
- A build can keep today's order (report first) and refuse only inside the scaffold step. It passes every check while writing the report, against `source.md:25` ("before writing anything").
- Fix: assert that `.dev/superclaude/context-audit.md` does not exist.
- The first-pass card in the brief called this medium. I grade it blocking, because the review rule names a missing "no output written" check as blocking.

**5. Early deletion of the old version.**
- A version upgrade can stop between renaming the new folder into place and the final receipt write. The receipt then holds `complete=false, fresh=false`; `fresh` is the flag that keeps the previous version for one more run.
- Today the next run downloads again and sets `fresh=true`.
- The planned reuse path leaves `fresh=false`, so the previous version is deleted in that same run, possibly while a session still uses it.
- Fix: set `fresh = True` when the receipt was not complete before.

## Adherence summary

- Spec units audited: 18 (3 rules, 2 acceptance checks, 4 tests, 9 safety rules)
- Fully adherent: 14
- Authorized expansion: 0 | Necessary deviation: 0 | Drift: 4 units (7 findings) | Regression: 0

## Notes

- **Checked and correct:**
  - The other cited lines and symbols that I checked match the code.
  - The new tests and switched rows should fail or pass on today's code as the plan says.
  - `install_mcp.py:949` is the only production caller of the codegraph install function.
  - `main.py:209, 240, 409, 430` are the callers that print the installer messages.
  - No existing codegraph test relies on downloading a valid recorded folder a second time.
  - `install_commands.py:101` already prints the kept-file note.
  - `CHANGELOG.md:7` is the top entry.
- **Not checked:** nothing was run, so the pass and fail predictions come from reading the code. I did not look up open pull requests (plan:24).
- **Delivery:** a launch guard hook blocked my `SendMessage` to `team-lead`, so this reply is the only copy of the card. I did not retry.

## Findings block

```findings-v2
{"id":"F1","severity":"MAJOR","blocking":true,"category":"safety","lens":"reflect-pre","claim":"The check resolves only the full target, so it still writes into .claude/ if the entry there is a link pointing out (refs linked into .claude, README.md there a link: --force replaces it) or if .claude/skills is itself a link.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":64,"line_end":67},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":124,"line_end":124},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":15,"line_end":15}]}
{"id":"F2","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The reuse test cannot fail if the reuse path skips setting the links again or marking the receipt complete: the first install already did both, yet the source requires both.","refs":["C-0526"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":42,"line_end":43},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":26,"line_end":26}]}
{"id":"F3","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"No check fails if the new note names no file or names unchanged files too: the existing test looks only for the header words and the guard edits nothing, yet Task 4 cites the guard as proof equal files are not named.","refs":["C-1239"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":47,"line_end":49},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":110,"line_end":110},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":27,"line_end":29}]}
{"id":"F4","severity":"MAJOR","blocking":true,"category":"missing-requirement","lens":"reflect-pre","claim":"The scaffold test never asserts that no report file exists, so a build that writes the report and then refuses passes every test and the by-hand check, although nothing may be written.","refs":["C-0525"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":38,"line_end":38},{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":73,"line_end":74},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":25,"line_end":25}]}
{"id":"F5","severity":"MAJOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Leaving fresh unchanged on reuse drops the one-run keep of the previous version after an interrupted version-bump install: the receipt has fresh=False, so pruning deletes the old folder in the same run.","refs":["C-0526"],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":86,"line_end":86}]}
{"id":"F6","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"The by-hand check uses an empty temporary home, not the seeded one (settings.json and hooks/mine.sh) that the source says to use first.","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":69,"line_end":69},{"role":"spec","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/source.md","line_start":69,"line_end":74}]}
{"id":"F7","severity":"MINOR","blocking":false,"category":"other","lens":"reflect-pre","claim":"Task 4 cites the templates Skipped block as lines 101-106; it is lines 100-105 (line 106 starts the backup block).","refs":[],"citations":[{"role":"plan","path":".dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-042844/TASK-WF-plan07SmallGuard-20261226-042844.md","line_start":103,"line_end":103}]}
```
reviewer_model_self_report: claude-gw-tier1b[1m] (the harness model id; the harness text also names Claude Fable 5.2)
