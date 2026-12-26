# Round 1 statement: advocate for variant 1

Paths: "plan" is `/home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-052357/TASK-WF-plan07SmallGuard-20261226-052357.md`, "source" is `source.md` beside it, and code and test paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1766/`.

## Position summary
The plan should fail, because its scaffold guard still lets a write land inside `.claude/` when `.claude` is itself a link. Variant 2 found a real problem that variant 1 missed (the Task 4 test run), but was wrong to clear the guard and the rule for keeping the previous codegraph version.

## Steelman of the other variant
Variant 2 asked what the plan's own commands actually execute. A temporary home protects files but not the network, and the dependent-test run at plan:149 includes a test that runs the real installer and fakes only the codegraph step (`tests/cli/test_install_failures.py:132-139`). The browser step can then call `npx` to download Chromium (`src/superclaude/cli/install_user_setup.py:620-643, 685`), and that test's assertions would never notice.

## Strengths claimed
1. **The guard hole is real.** Let `.claude` link to a folder D, `project-guidance/refs` link straight to `D/skills/x`, and `README.md` there link to a missing outside file. The old check follows the link out of D and passes (`src/superclaude/cli/init_lite.py:206-216`). The new helper compares only with the spelled path `<root>/.claude` (plan:83-89) and passes too. The write then replaces the entry inside the real `.claude` (`init_lite.py:229-233`).
2. **It can also destroy file contents.** If `D/skills/x` is itself a link to a shared folder, a run with `--force` overwrites the user's `README.md` there. Both checks pass for the same reason.
3. **The stated limit does not cover it.** plan:15 speaks of a folder outside `.claude/`, but `D/skills/x` is physically inside it.
4. **The by-hand check is likely to fail as written.** plan:26 gives a `uv run env ... HOME=<seeded>` prefix and plan:106 then runs `uv run superclaude` under it. The inner `uv` would put its cache in the seeded home, so plan:111's "same listings" fails. I found no `UV_CACHE_DIR` in `/etc` or the project files.
5. **The advice words are untested.** The only test of that advice covers core files (`tests/cli/test_install_keep.py:437-443`).
6. **A version rollback deletes the newer folder at once.** The reuse path leaves `fresh` (the "keep the previous version one more run" mark) false, so cleanup removes it (`src/superclaude/cli/install_codegraph.py:377-399`). Today's download path sets it true (`:352`).

## Weaknesses identified in the other variant
1. "No additional defect in the proposed scaffold guard" is wrong: see strengths 1 to 3.
2. "No additional defect in freshness handling" misses the rollback case in strength 6.
3. It checked the warning names but not the advice words, and did not trace the nested `uv run`.
4. Its safety grade assumes `npx` is present. I found none in `/usr/bin`, `/usr/local/bin`, `~/.local/bin` or `~/.nvm`. The plan neither adds nor edits that test, and the download would land in a temporary home.
5. Its note on the coverage record is about the review's own paperwork, not the plan.

## Concessions
- **Variant 1 missed the Task 4 run completely.** It only said the dependent tests were unverified.
- **The same test also reaches a real program here.** `/home/coder/.local/bin/orca` exists, the prefix leaves the program search path alone, and the installer's Orca step runs it (`install_user_setup.py:315-349, 375, 713`). I did not check whether it uses the network. The real `claude` program is not reached, because no plugin is marked wanted when `settings.json` cannot be written (`:457-460`).
- **Variant 1's claim that a linked-`.claude` test would also protect the old check is wrong.** Once the helper is repaired it refuses that case alone. Only a scaffold file that is itself a link would exercise the old check.
- **Variant 1's proposed repair for the rollback is wrong.** "Set `fresh` whenever a link moves" counts the re-created link in the fourth call, where plan:54 requires `fresh` to stay false.
- **The advice-words finding is overgraded.** plan:139-140 does require the words, so nothing required is absent. It is a test gap, so Medium.
- Nothing was run. The `uv` cache behaviour comes from my knowledge of `uv`, not from a run.

## Position per diff point
- **S-001:** neither; no finding. Repair: none.
- **C-001:** variant 1; **Blocking (Safety)**. Repair: the helper also refuses any step under `claude.resolve()`. Add a separate linked-`.claude` test and raise the failing count at plan:67 from seven to eight.
- **C-002:** variant 1; **Blocking (Decision: the acceptance line at plan:111)**, resting on the unrun `uv` behaviour. Repair: call `superclaude` directly after the prefix.
- **C-003:** variant 1 on substance; Medium. Repair: assert `superclaude update` and `saved as <name>.bak.<time> first` for agents and templates.
- **C-004:** variant 1; Medium (the safety claim is wider than the guard). Repair: pass `target` instead of `target.parent`, which still meets the source's rule.
- **C-005:** variant 1; Medium (only a re-downloadable folder is lost, in a narrow window). Repair: also set `fresh` true when `current` pointed at a different folder before the links were reset.
- **C-006:** variant 2 found it; Medium. It becomes Blocking (Safety) if `npx` is on the build machine's search path or the Orca step turns out to use the network. Repair: leave that one test out of the Task 4 run, or run it with `npx` and `orca` off the search path. plan:29's full run needs the same care.
- **C-007:** variant 2 is accurate, but it is not a plan defect; no finding. Repair: none.
- **X-001:** variant 1; same finding as C-001, Blocking (Safety). Repair: as C-001.
- **X-002:** variant 1; same finding as C-005, Medium. Repair: as C-005.

## Shared assumptions
- **A-001: QUALIFY.** The prefix covers only pytest commands that a task names (plan:26). The criteria omit it, and the full run at plan:29 is not a task's command.
- **A-002: REJECT.** The source's own helper has the hole in C-001, and its own `fresh` rule has the gap in C-005.
- **A-003: REJECT.** The `box` guard does not reach `test_install_failures.py`. The other two dependent files have their own isolation (`tests/cli/test_update_command.py:35-60`, `tests/unit/test_cli_install.py:465-472`), which I only partly read.
