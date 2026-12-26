# Round 2 rebuttal: advocate for variant 2

"Plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`, "source" is `source.md` beside it, and other paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`.

## Response to criticisms
- **A browser download "probably cannot happen here": conceded, I was wrong.** `npx` (the Node package runner) is at `/usr/local/bin/npx`.
- **My search-path repair does not work: conceded.** `uv` is in `/usr/local/bin` too, so no folder filter keeps `uv` and drops `npx`.
- **My substitute test for the old protected-path check is fragile: conceded.** The `CLAUDE.md` link case is better, because it holds whichever way (a) is decided.
- **The guard and the keep-one-more-run mark (`fresh`) were not free of defects: already conceded.** The coverage-record note is not a fault of the plan.

## Updated assessment of variant 1 and its Round 2 repairs
The linked-`.claude` hole and the nested `uv run` are real and blocking. The repairs mostly hold. The weak spots are the code change for the claim that is too wide, and a list of count lines that misses plan:109.

## New evidence
- CI runs the whole suite and excludes only one hook-rewriting file by name (`.github/workflows/test.yml:122`). I did not read how its file lists are built.
- With `.claude` as a link, the record rule at plan:48 ("following no link out") could record nothing and compare empty with empty. The new case must say it records `real-claude`.
- The other dependent tests start only local programs: packaged scripts (`install_ccsession.py:93-140`, their contents not read) and one `python -c`. The retired-entry step returns early on an empty home (`install_retired_mcp.py:397-399`).
- The three delivery test files fake downloads or start no outside program. The codegraph tests run local stubs and `sleep`.

## Open items (a) to (e) and C-002
**(a) Passing `target` to the new helper: QUALIFY. Grade: Note.**
- It is safe. The walk of the file is the walk of its folder plus one step, so nothing refused today becomes allowed.
- Every test named at plan:109 still passes. In the partial-failure test, asking whether a path under a plain file is a link answers no.
- The four planned cases are still refused.
- It newly refuses a user's own scaffold-file link that goes through `.claude/` and ends outside. Nothing would be written into `.claude/` there, and source:109 prescribes `target.parent`. Fix the sentence, not the code.
- Repair at plan:15 and :161: "when the way to a scaffold file's folder passes through the project's `.claude/` folder, link by link, or a scaffold file finally points at a protected path".

**(b) Version set back: ACCEPT "record it, do not change the rule". Grade: Medium.**
- source:147 says "otherwise `fresh` is left as it is", so changing that is the owner's call. The proposed known-limit sentence is accurate.
- The optional rule also holds for all four calls of plan:54. Call 1 downloads, call 2 has an incomplete receipt, and in calls 3 and 4 `current` already points at the same folder.
- It would still miss the case where `current` is absent. That is one more reason not to adopt it unasked.

**(c) Leaving one test out: ACCEPT. Grade: Blocking (Safety).**
- The test id exists (`tests/cli/test_install_failures.py:117`, not parametrized).
- Task 4 loses nothing. A read-only folder skips no files, so the new note code is never reached.
- For the full run, leave it out too. Running it locally breaks source:62, and CI still runs it on the pull request.
- A fake browser folder could stop the download, but not the Orca step, so deselecting is the simplest repair.
- Plan:29, append: "The full run passes the same `--deselect` option, because that test starts real outside programs. CI on the pull request still runs it. The other tests of the full run were not checked for this."

**(d) The two new scaffold cases: ACCEPT. Grades: Blocking (Safety) for `linked-claude`, Medium for `claude-md-link`.**
- `linked-claude` fails today: exit 0, and `README.md` inside `real-claude` is replaced. It also fails with the helper as printed. It passes once the real folder is refused.
- `claude-md-link` fails today: `SKILL.md` is skipped, `refs/README.md` is written, exit 0. It passes after the fix and fails if the old check is dropped.
- With no `.claude`, `resolve()` returns the same path, because the project root is already resolved (`init_lite.py:338`). The four planned cases are unaffected.
- A `.claude` linked to a parent of the project is already refused by the old check (`init_lite.py:213-216`).
- Compute it once: `real = claude.resolve()`, then `if here.is_relative_to(claude) or here.is_relative_to(real):`.
- **Nine failing and five passing is right**, with six cases. Change the counts at plan:24, 43, 48, 67, 68, **109** and 110.
- At plan:49, `linked-claude` joins the "neither file exists" list. For `claude-md-link`, check only `refs/README.md`.
- State in the Constraints that the plan departs from the source's four cases and seven failures (source:131, :137).

**(e) Extra points**
- **E-1 (40-link loop limit untested): Medium.** The proposed sentence is enough. A write through a looping link fails anyway.
- **E-2 (`.Claude` on a disk that ignores case): Medium, open for verification.** The gap already exists today. Add the limit sentence to the Goal (plan:15) as well as :23 and :161, because source:138 requires all three.
- **E-3 (by-hand listings compare paths only): no finding.** The run has no `--force`, so existing files are skipped.
- **E-4 (false sentence in the first-pass card): no finding on the plan.**

**C-002 (by-hand run): ACCEPT. Grade: Blocking (Decision: the acceptance line at plan:111).**
- Calling `superclaude` directly works. The outer `uv run` puts the project environment on the search path before `env` changes `HOME`, and `superclaude` is an installed command (`pyproject.toml:65-66`).
- Repair at plan:106: "`superclaude init-lite ...` follows the prefix, whose own `uv run` supplies the program. No second `uv run`: it would create `uv`'s cache in the seeded home."

## Final position per diff point
- **S-001** (card layout): no finding.
- **C-001** (linked `.claude`): Blocking (Safety), add `linked-claude` and refuse the real folder.
- **C-002** (by-hand run): Blocking (Decision), no second `uv run`.
- **C-003** (advice words untested): Medium, assert both phrases.
- **C-004** (claim too wide): Note, fix the wording and keep `target.parent`.
- **C-005** (version set back): Medium, record it.
- **C-006** (real download in Task 4): Blocking (Safety), deselect the test.
- **C-007** (review's coverage record): no finding.
- **X-001** (is the guard free of defects): no, as C-001.
- **X-002** (is the freshness rule free of defects): no, as C-005.
- **A-001** (the command prefix protects every run): QUALIFY, it does not limit which programs are found.
- **A-002** (a repair is right because the source says it): REJECT.
- **A-003** (the download guard covers all test files): REJECT.

Not checked: nothing was run, and the rest of the full suite was not searched for outside programs. Besides Read, Grep and Glob, I made one read-only code-index lookup (the doctor's codegraph check), which was outside the tool limit in the brief.
