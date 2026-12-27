model: gpt-6.1-sol family: gpt rung: T1 launch: sonnet family-fallback: no verified spawn path for a GPT T1 model on this install
outcome: ready

| AC | why earlier attempts missed it (path:line) | change |
|---|---|---|
| T2.AC1 | Met, but the 1999 passing tests held none of the four blocking shapes (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/extras-2.md:8, /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:6) | Keep the seven test names. Inside them, add a table of file shapes compared against plain git, written first (step 1) |
| T2.AC2 | Only the last `core.worktree` value was kept, and the refusal of a linked `HEAD` also ran at folders that are not git folders (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:19, /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:21) | Judge every record, and look for `objects` and `refs` before refusing an odd `HEAD` (steps 2 and 3) |
| T2.AC3 | A shape the shell test did not accept usually meant "go up a folder", and one patch per reviewer probe left similar shapes open (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-1.md:17, /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:12, /home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:14) | Reverse the default: go up only on a shape git is shown to walk past. Any other unfamiliar shape is "not checked" (step 2) |
| T2.AC4 | Met: the scan and the helper prompt were untouched (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:9) | Change neither file |
| T2.AC5 | A start-state line with nothing to deliver (/home/coder/workspaces/worktrees/IronClaude/issue-1779/.dev/tasks/to-do/TASK-WF-plan06ScanGitHar-20261226-220906/artifacts/retries/T2/review-2.md:10) | None |

differs-by: The search may go up a folder only when the script can show that git would go up. Everything it does not fully recognise ends as "not checked", and one comparison with plain git over a table of file shapes tests this, instead of one patch per probe.

steps:
1. Write the tests first. I ran nothing (I have no shell), so git's rules below are from memory and the plain-git control runs decide.
   - Add one helper and use it in the folder-search cases of `test_guarded_call_finds_the_repository_as_git_does` and `test_guarded_call_names_what_it_does_not_check`: if the script's `status --porcelain -- .` ends 0, plain git must end 0 with the same output.
   - Put each hand-made shape inside an outer repository with one untracked file, so walking past it shows in the output. Use three places: a nested `.git` folder, the folder a `.git` file names, and a bare-shaped subfolder.
   - `HEAD` shapes: `ref: refs/heads/main`; no blank, a tab or a line end after `ref:`; 40 hex characters; 40 uppercase hex; 40 hex plus ` junk`; empty; garbage; a folder; mode 000; a link to `refs/heads/main`, to an outside file, and to nowhere.
   - `commondir` shapes: good; extra lines; empty; a link to nowhere; a folder; mode 000; a NUL byte inside the path.
   - `objects` and `refs` shapes: folder; missing; mode 000; an executable regular file.
   - Add the plain subfolder that holds only a link named `HEAD`. It must answer like git.
   - If a control shows git accepting a regular `HEAD` that starts with neither `ref:` nor 40 hex characters, stop and report.
2. Write one function that decides "is this a git folder", and use it at all three places instead of `linked_head` plus the pass/fail test. Apply in this order:
   - a. Walk past if `HEAD` is absent (neither -e nor -L), a folder, unreadable, or a regular file whose first line starts with neither `ref:` nor 40 hex characters of either case. Never read a `HEAD` that is not a regular file.
   - b. If `commondir` is present (-e or -L), read it whole. Also fail on a NUL byte, because bash silently drops it while git stops at it. A failed read is "not checked".
   - c. Walk past if -x is false for `objects` or `refs` in the shared folder (I recall this as git's own test).
   - d. Accept only a regular, non-link `HEAD` holding `ref: refs/...` or exactly 40 or 64 lowercase hex characters, with `objects` and `refs` both folders. Anything else is "not checked".
   - At a nested `.git` folder: a `commondir` present by -e or -L is "not checked" before anything else, and "walk past" sets the flag for a passed bad entry.
   - At the folder a `.git` file names: "walk past" becomes "not checked".
   - At the folder itself: "walk past" goes up, and "accept" means the path is inside a git folder.
   - The reason stays `the .git entry names no git folder`; the `.git` folder with `commondir` keeps its own reason. For the `HEAD` finding (F2.2), this is the first of the two fixes the reviewer offered.
3. Settings:
   - In an ordinary repository, compare each `core.worktree` record with the top folder as it is read, and keep a flag if any record differs (F2.3).
   - Give "not checked: the repository's settings cannot be read" when one file lists `core.bare`, `core.repositoryformatversion` or `extensions.worktreeConfig` twice. The plan's `--get` judges only the last value, so an earlier bad value would be answered. This refuses more, keeps the plan's commands as written and needs no new test name.
   - Add cases, each with a plain-git control: `config` names another folder while `config.worktree` names the top folder, without `extensions.worktreeConfig`; `bare = maybe` then `bare = false`; format version `abc` then `0`.
4. Rebuild the rest as attempt 2 had it: the private folder, the filter rule, the run step, the whole-file read of `.git`, the three cases from the first review and both coordinator additions.
5. Record `t2-fail.md` before the script exists. Then run `bash -n`, set mode 755, and record the three test files passing in `t2-test.md`.
