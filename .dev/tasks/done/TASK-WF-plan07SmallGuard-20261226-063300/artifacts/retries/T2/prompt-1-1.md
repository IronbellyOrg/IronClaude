b0b94a97d11cc103049e94b4334ecc7baa8a0754
Review one task for spec compliance.

Task brief: (plan: /home/coder/workspaces/worktrees/IronClaude/issue-1766/.dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/TASK-WF-plan07SmallGuard-20261226-063300.md, repository root: /home/coder/workspaces/worktrees/IronClaude/issue-1766)
## Task 2: Make init-lite --scaffold refuse a target whose way leads through the .claude folder

Depends on: Task 1

In `src/superclaude/cli/init_lite.py`:

- A new private helper stands beside `_is_protected_context_path` (`:200-218`). It walks a folder path one part at a time, follows each link it meets by one step, and answers true as soon as a step lies in `<project root>/.claude` or in the folder `.claude` links to. It was written during the plan review and was never run:

```python
def _leads_into_claude(root: Path, folder: Path) -> bool:
    """True when following ``folder`` one link at a time touches ``root/.claude`` or the folder it links to."""
    claude = root / ".claude"
    real = claude.resolve()
    here, todo, hops = Path(folder.anchor), list(folder.parts[1:]), 0
    while todo:
        part = todo.pop(0)
        here = here.parent if part == ".." else here / part
        if here.is_relative_to(claude) or here.is_relative_to(real):
            return True
        if here.is_symlink():
            hops += 1
            if hops > 40:  # link loop: refuse
                return True
            link = Path(os.readlink(here))
            todo = list(link.parts[1:] if link.is_absolute() else link.parts) + todo
            here = Path(link.anchor) if link.is_absolute() else here.parent
    return False
```

- Before any file is written in a run with `--scaffold` (before the report is written at `:354`, and not in a `--dry-run` run, which returns at `:348-352` without writing), both scaffold targets of `_write_scaffold` (`:267-282`: `SKILL.md` and `refs/README.md` under `SCAFFOLD_DIR_RELPATH`, `:29`) are checked. A target is refused when `_is_protected_context_path(root, target)` is true, or when `_leads_into_claude(root, target.parent)` is true. On a refusal the command stops with a `click.ClickException` whose text is the refusal of `_write_report` (`:247-251`) with that target's path: `Refusing to write <path>: target-project context inputs (CLAUDE.md, .mcp.json, .claude/**) are read-only.` Click turns that into exit code 1.
- The list of the two targets is written once and used by both the check and `_write_scaffold`, so a later third scaffold file cannot be written without being checked.
- A run whose targets are not refused behaves as today: the report is written, then the scaffold files, each with its `Scaffold: ` line. A run without `--scaffold` is not checked and behaves as today.
- `_is_protected_context_path` and `_write_report` are not changed.
- Known behaviour, not changed here: on Python 3.10 to 3.12 a loop of links makes `_is_protected_context_path` raise before the helper is reached, so such a run ends with a traceback and writes nothing.

Then save the by-hand result of the source's acceptance check 2 in `./artifacts/t2-byhand.md`. First the seeded throwaway home of the source is made (`mktemp -d`, then `.claude/skills/`, `.claude/hooks/mine.sh` and `.claude/settings.json` as the source's two lines write them). A scratch project made with a second `mktemp -d` holds `.claude/skills/` with one file and `.dev/superclaude/project-guidance` as a link to its `.claude/skills`. With the command prefix of the Constraints section and `HOME` set to the seeded home, `superclaude init-lite --context-optimized --scaffold --project-root <that project>` is run through `superclaude evidence capture --kind command`. The command follows the prefix directly, whose own `uv run` supplies the program; there is no second `uv run`, which would create `uv`'s cache folder in the seeded home. A sorted listing of every path under the scratch project's `.claude/` and `.dev/superclaude/`, and of every path under the seeded home, taken before and after the run, is added to the summary.

AC ids:
T2.AC1 = `uv run pytest tests/cli/test_init_lite.py -q` passes in full, including all six cases of `test_scaffold_refuses_a_link_into_the_claude_folder` and, unchanged, `test_scaffold_creates_only_two_files`, `test_scaffold_partial_failure_prints_written_file` (a `refs` that is a plain file is not refused and still ends in the same `FileExistsError` after `SKILL.md` was written), `test_scaffold_rerun_does_not_fail`, `test_no_claude_dir_created_when_absent`, `test_existing_claude_dir_is_not_written` and `test_dry_run_writes_nothing`.
T2.AC2 = In a refused run nothing is written: no report file (`.dev/superclaude/context-audit.md` does not exist, as the test asserts in all six cases), no scaffold file and nothing under `.claude/`.
T2.AC3 = `./artifacts/t2-byhand.md` shows exit code 1, the refusal text, and the same listings before and after for the scratch project's `.claude/`, for its `.dev/superclaude/` (no `context-audit.md` in either listing) and for the seeded home.
T2.AC4 = `git diff -- src/superclaude/cli/init_lite.py` shows no change inside `_is_protected_context_path` or `_write_report`.
T2.AC5 = Start state: none, reads no runtime id at start: src/superclaude/cli/init_lite.py:324
Global constraints: - Delivery files: `src/superclaude/cli/init_lite.py`, `src/superclaude/cli/install_codegraph.py`, `src/superclaude/cli/install_agents.py`, `src/superclaude/cli/install_templates.py`, `tests/cli/test_init_lite.py`, `tests/cli/test_install_codegraph.py`, `tests/cli/test_install_keep.py` and `CHANGELOG.md`. `tests/unit/test_cli_install.py` is not edited. `src/superclaude/cli/install_core.py`, `src/superclaude/cli/install_commands.py`, `src/superclaude/cli/install_keep.py` and `src/superclaude/cli/install_mcp.py` are read and not edited.
- The source's rule "New tests go in new files where possible" is not followed here, for a stated reason: the source's own table of failing-first tests names the three existing test files, and one of its rows changes an existing test in `tests/cli/test_install_keep.py`.
- Merging the repeated copy loops of the installers into one is deliverable 11 of issue 1766 and is not part of this work: each of the two installers only gains its note. This work goes before deliverable 11, which edits the same two installers and `tests/cli/test_install_keep.py`, and never runs alongside it.
- This plan replaces the first plan of this deliverable after its review. The source section "Findings of the first plan review" lists what that review found; every repair it names is part of this plan.
- Two departures from the source, found by the review of this plan: the helper `_leads_into_claude` also refuses a step inside the folder `.claude` links to, and the scaffold test has six cases, not four, so the failing-first run shows nine failing and five passing, not seven and five.
- Limit of the scaffold check, stated wherever the check is described: it follows the way to each scaffold file's folder one link at a time and refuses when a step lies in the project's `.claude/` folder or in the folder `.claude` links to; it also refuses a scaffold file that finally points at `CLAUDE.md`, `.mcp.json` or a file under `.claude/`. Not checked: a link that points straight at a folder outside `.claude/`, which a link inside `.claude/` also points to; and, on a disk that ignores letter case, a link that spells `.claude` in other letter case (not tried). The report write of `init-lite` (`_write_report`) is not changed by this work.
- The helper `_leads_into_claude` printed in Task 2 was written during the plan review and was never run. The six cases of `test_scaffold_refuses_a_link_into_the_claude_folder` are its check; when one of them fails after Task 2, the helper is corrected, not the test.
- Line numbers in this plan were read at head 753b36196. The source's own numbers are from commit 62c0bbaaf. The table of places is in `./artifacts/codegraph-grounding.md`.
- Never run the installer, `install-skill`, `update` or `doctor --fix` against the real home folder or the real `~/.claude`. `superclaude install`, `update` and `doctor` are never run by hand on this machine. The only by-hand product command of this plan is `superclaude init-lite` in Task 2, against a scratch project made with `mktemp -d`. Each pytest run on this machine is started as `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" ...`, so the temporary home and the unset folder overrides hold before the code is loaded; the criteria below leave this prefix out. The Task 2 by-hand command uses the same prefix with one difference: its `HOME` is the seeded throwaway home that the source prescribes under "Safety rules for this work" (a folder from `mktemp -d` holding `.claude/skills/`, `.claude/hooks/mine.sh` and `.claude/settings.json`), made before the run, in place of the empty one.
- Every test of the three test files runs with a home under pytest's `tmp_path`: `tests/cli/test_install_codegraph.py` already has the autouse fixture `box` (`:64-79`), and Task 1 adds an autouse fixture to each of the other two files. No test uses the network, Docker or the real `claude` program; `box` already fails a test on any download that `serve` (`:82-93`) did not fake.
- Files shared with other open work, read on 2026-12-26: issue 1785 (open, templates and examples) is named by the source and has no open pull request; no open pull request lists any delivery file of this plan. A task that finds another open change on the same lines stops and asks the coordinator first.
- While building, run only the test files a task names. The full test run happens once, before the first commit, on a tree that holds commit 704c96b49 (the repair of the nine session-settings tests), and belongs to the executor's regression gate, not to a task. Every pytest run on this machine, whoever starts it (a task, the executor's own checks, a reviewer, the full run), starts with the command prefix above and passes `--deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`, because that test runs the real installer with only the codegraph step replaced and so starts real outside programs; `make test` and a bare `uv run pytest` are not used. The full run is `uv run env -u CLAUDE_CONFIG_DIR -u XDG_CACHE_HOME -u PLAYWRIGHT_BROWSERS_PATH HOME="$(mktemp -d)" pytest --deselect tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback`. Before it, the same command with `--collect-only -q` added reports `1 deselected`; if it does not, the full run is not started. A test that fails only under the temporary home is reported to the coordinator; neither the prefix nor the `--deselect` is dropped to get a pass. The criteria below leave the `--deselect` out as they leave the prefix out, except the one that spells it. This work edits no shared file writer and not the shared function that starts programs, so the safety tests of deliverables 1 to 3 need no extra run beyond that full run.
- Evidence a task owns is a Markdown summary under `./artifacts/` in this package, written by `superclaude evidence capture --kind <pytest|command> --out <name>.md --owner TASK-WF-plan07SmallGuard-20261226-063300 -- <command>`. `.dev/tasks/` is staged with the change, except a generated record of more than 1,000 lines, which is left out of the tracked set and listed with its sha256 in a `raw-records.md` beside it.
- For whoever commits this work: take in `origin/integration` before each commit and never while a task is open. The Task 5 changelog entry is committed on its own, as the last commit, after taking in the newest `origin/integration`; when that step changes `CHANGELOG.md`, the entry is removed from the working tree first and written again afterwards.
- For whoever opens the pull request: paste the failing lines of `./artifacts/t1-failing.md`, the passing run `./artifacts/t4-passing.md` and the by-hand result `./artifacts/t2-byhand.md`; name the three audit statements the source lists as settled (C-0525, C-0526, C-1239); state the limit of the scaffold check in the words of this section; link issue 1766 with one `Refs` line that says "part 07" and never with a closing keyword; and say what was not checked: `superclaude install` and `update` were not run by hand on any machine, no real codegraph download was made, and a `--dry-run` run with `--scaffold` was not tried. Also say that `tests/cli/test_install_failures.py::test_install_into_read_only_claude_folder_fails_without_traceback` was left out of every local run because it starts real outside programs, and that the CI test job (the automatic checks on the pull request) is expected to run it.
Start sha: b0b94a97d11cc103049e94b4334ecc7baa8a0754
Diff against the start snapshot: Run `git diff b0b94a97d11cc103049e94b4334ecc7baa8a0754 -- src` from the repository root to read the increment (one tracked file): src/superclaude/cli/init_lite.py (the new helpers `_leads_into_claude`, `_scaffold_targets` and `_refuse_protected_scaffold`; `_write_scaffold` now takes its list from `_scaffold_targets`; `init_lite_command` calls `_refuse_protected_scaffold` before the report is written when `--scaffold` is given). Read the file from disk for its current text. The task also added these untracked evidence files, to be Read in full and cited as ./artifacts/<name>:<line>:
- .dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/artifacts/t2-tests.md (the summary of `pytest tests/cli/test_init_lite.py -q` after the change; its first line is the command)
- .dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/artifacts/t2-byhand.md (the captured by-hand command, then the listings before and after; it was written by .dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/artifacts/t2-byhand.sh, which you may read)
The tests were written in Task 1 (tests/cli/test_init_lite.py, unchanged in this task). The test run was started through .dev/tasks/to-do/TASK-WF-plan07SmallGuard-20261226-063300/artifacts/run.sh (a temporary home, the one left-out test deselected). You may run read-only commands (`git diff`, `git status`, `grep`), but do not run the tests in a way that writes into the checkout, never run `superclaude install`, `update`, `install-skill`, `init-lite` or `doctor`, and never run anything against the real home folder.
Note on reading that diff: the start snapshot holds the files that are untracked in this checkout, so `git diff <start sha>` prints an untracked file as deleted when the task did not change it. Files this task added are untracked and are not in that diff; Read them from disk.

Codegraph context
index_state: fresh
checked_at: 2026-12-26T06:46:28Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1766
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1766
call codegraph only when index_state: fresh, never to widen scope
Dependents not in the diff: Codegraph run state: index_state=fresh access=mcp checked_at=2026-12-26T06:46:28Z; rows about src/superclaude/cli/init_lite.py are leads because this run changed that file, so the list below was confirmed by Grep and Read. `init_lite_command` is registered as the `init-lite` command at src/superclaude/cli/main.py:593-595 (not edited) and has no other caller in product code. `_write_scaffold` is called only at src/superclaude/cli/init_lite.py:397. Its dependents are the tests of tests/cli/test_init_lite.py (not edited in this task). `_is_protected_context_path` and `_write_report` are unchanged.
Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
