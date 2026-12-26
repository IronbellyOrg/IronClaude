# Round 2 rebuttal: advocate for variant 1

"Plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md` and "source" is `source.md` beside it. Code and test paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`.

## Response to criticisms
- **My repair for the `fresh` mark (which keeps the previous codegraph version for one more run) breaks the plan's test: conceded.** The fourth call at plan:54 creates a missing link and expects `fresh` to stay false.
- **A linked-`.claude` test would not protect the old protected-path check: conceded.** The repaired new helper refuses that layout by itself.
- **Variant 2's substitute test has a limit.** A `SKILL.md` linked into `.claude/skills/` needs the old check only while the helper is given the folder. With the repair in (a), the helper catches it too. A link to `CLAUDE.md` needs the old check either way.
- **I missed the unguarded regression run: conceded.**

## Updated assessment of variant 2
Its Task 4 finding is its best and is now confirmed: `npx` (the Node package runner) is on the search path and Google Chrome is absent. Its Round 1 remark that a browser download "probably cannot happen here" is wrong. Its search-path repair does not work, because `npx` stays in `/usr/local/bin` and `pytest` drops off.

## New evidence
- The download is reached with no further condition. The browser step needs only Linux, no set browser, no Chrome, no browser in the home and `npx` (`src/superclaude/cli/install_user_setup.py:667-685`, `:618-643`).
- Of the three dependent test files, the other two are guarded. `tests/cli/test_update_command.py:35-61` stubs the plugin, browser, Orca and codegraph steps for every test. `tests/unit/test_cli_install.py:465-472` isolates the home.
- A nested `uv run` under the seeded home is now confirmed to matter: `uv`'s cache follows `HOME` on this machine.

## Open items
**(a) Claim wider than the guard: Medium. Pass `target`.** I traced the helper (plan:81-97):
- A target that does not exist yet: `is_symlink()` is false, so it returns false.
- A plain file as target: the same.
- A plain file as parent (the partial-failure test): the not-a-directory error reads as "not a link", so the test still ends in `FileExistsError`.
- The other tests at plan:109 use no links, so nothing changes for them.

It refuses everything `target.parent` refuses, plus a scaffold file that is itself a link through `.claude/`. So it still meets source:109.
- Repair, plan:100: "or when `_leads_into_claude(root, target)` is true."
- If the source's exact call must stay, change "the way to a scaffold file" to "the way to a scaffold file's folder, or the file's final destination" at plan:15 and :161. This is weaker.

**(b) Version set back: Medium. Leave the code as the source prescribes and record the gap.** Source:147 says "otherwise `fresh` is left as it is", and the loss is a folder that can be downloaded again.
- Add after plan:125: "Known limit, not changed here: when the pinned version is set back to an older listed folder while `current` points at a newer one, `fresh` is left as it is, so the cleanup of the same run can delete the newer folder."
- If the owner wants it fixed, plan:123's last sentence becomes: "`fresh` is set to true when the receipt as read was not `complete`, or when `current`, read before the links are set, was a link to another folder in the receipt's list; otherwise `fresh` is left as it is."
- That wording holds all four calls. Call 2 is true because the receipt is incomplete. In calls 3 and 4 `current` already points at the same folder.

**(c) Task 4 run: Blocking (Safety).** Following plan:149 starts a real download, against source:62 and plan:27. The same test can also start `orca` if it is on the search path (not verified). Leave the one test out.
- Plan:149: "`uv run pytest tests/unit/test_cli_install.py tests/cli/test_install_failures.py tests/cli/test_update_command.py -q --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback` passes without an edit to those files. The left-out test fakes only codegraph, so it would start real outside programs."
- Plan:29, append: "The full run passes the same `--deselect` option."
- Plan:32, add to what was not checked: that test.
- Little is lost for Task 4: its new code runs only when files are skipped, and a read-only folder skips none.

**(d) Linked `.claude`: Blocking (Safety).**
- Plan:100, add: "The helper also answers true for a step under `(root / ".claude").resolve()`." In the code, plan:88 becomes `if here.is_relative_to(claude) or here.is_relative_to(claude.resolve()):`.
- Plan:47, add case "linked-claude": move `.claude` to `tmp_path / "real-claude"` and link `.claude` to it. `project-guidance/` is real, `refs` links straight to `real-claude/skills/x`, and `README.md` there links to a missing `tmp_path / "missing.md"`. The "unchanged" record is taken of `real-claude`. The same "no scaffold file exists" checks apply.
- It fails today (no check) and also fails with the helper as printed.
- Plan:67 becomes **eight failing, five passing**. Change "four cases" to "five" at plan:24, 43, 48, 67 and 110, and "seven" at plan:68.

**Case for the old check: Medium, worth one case.** Plan:100 requires the old check, and no test notices if it is dropped.
- Case "claude-md-link": `project-guidance/SKILL.md` is a link to the project's `CLAUDE.md`, run without `--force`.
- Assert the refusal, unchanged `CLAUDE.md` bytes and no `refs/README.md`. It is excluded from the "`SKILL.md` does not exist" check.
- It fails today. With this too, plan:67 reads **nine failing, five passing**, and there are six scaffold cases.

**(e) Extra points**
- **E-1, link-loop limit untested: Medium.** Plan:104 covers only Python 3.10 to 3.12, but `pyproject.toml:16` allows newer. Add: "On later versions the helper is expected to refuse after 40 links (not tried)."
- **E-2, letter case: Medium, open for verification.** By reading the code, both checks compare case exactly, so `.Claude` on a disk that ignores case would likely pass. The gap already exists in the old check. Add to plan:23 and :161: "A link that spells `.claude` in other letter case, on a disk that ignores case, was not tried and may not be refused."
- **E-3, listings compare paths only: no finding.** The by-hand run has no `--force`, so existing files are skipped (`src/superclaude/cli/init_lite.py:276`). The tests compare bytes.
- **E-4, false sentence in the first-pass card: no finding on the plan.**

## Final position per diff point
- **S-001** (card shape): no finding.
- **C-001** (linked `.claude`): Blocking (Safety), repair in (d).
- **C-002** (by-hand run): Blocking (Decision). At plan:106 run `superclaude` directly after the prefix, with no second `uv run`.
- **C-003** (advice words untested): Medium. Assert `superclaude update` and `saved as <name>.bak.<time> first`.
- **C-004** (claim too wide): Medium, pass `target`.
- **C-005** (version set back): Medium, record it.
- **C-006** (real download in Task 4): Blocking (Safety), deselect the test.
- **C-007** (review's coverage record): no finding.
- **X-001** (guard free of defects?): no, same as C-001.
- **X-002** (freshness free of defects?): no, same as C-005.
- **A-001** (the command prefix protects every run): QUALIFY.
- **A-002** (a repair is right because the source says it): REJECT.
- **A-003** (the download guard covers all test files): REJECT.

Not checked: nothing was run, including the new test cases and the `--deselect` command. I did not search the rest of the full test suite for other tests that start outside programs.
