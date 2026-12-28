# Issue 1774 part 7: text from a pull request, a reviewer or the operator in documented commands

## Goal

The documents of `sc-pr-submit-protocol` still tell the agent to paste file paths, code symbols, reply text, titles, bodies and search text into shell commands. A pull request author or a reviewer chooses much of that text. Every such command must get the text from a file or a checked variable, so no shell parses it, and must stop on an empty value. Surgical change: documents and tests only. No change to Python, scripts or hooks. No commit of anything under `.claude/`. No follow-up issues. The repository is public: tests and documents use only inert example names, never a working attack string.

Base: `origin/integration` at `04cb98fe67`. Branch: `ironbelly/issue-1774-p7`. Paths below are under `src/superclaude/skills/sc-pr-submit-protocol/` (written `S/`).

## The rule (add to `S/SKILL.md`, section "Branch name commands")

Text from a pull request, a reviewer or the operator, and the trigger phrase from the detection contract, is written by the Write tool to a new file outside the checkout, and the command reads that file. It is never typed into the command. A list of paths holds one repository path per line; a path with a line break or a leading double quote cannot be listed, so the step stops and names it. A file that is empty or holds only blanks stops the step.

## Command forms (tried on git 2.47 and jq in a temporary folder)

Every command line in a block starts with `git`, `gh`, `uv`, `make`, `jq` or `scripts/`, because an existing test and the skill's allowed tools require it.

- Check a file: `jq -Rse 'test("\\S")' <file> >/dev/null &&`
- Read one value: `NAME="$(jq -Rsr 'rtrimstr("\n")' <file>)" &&`, then `"${NAME:?}"`
- Act on listed paths: `git --literal-pathspecs add --pathspec-from-file=<list-file>` (also `rm`, and `commit --only -F <message-file>`)
- Run listed tests: `uv run python -c 'import sys, pytest; sys.argv[1:] = ["--", *open(sys.argv[1]).read().splitlines()]; sys.exit(pytest.console_main())' <list-file>`, each line starting `./`

## Places

| Where (lines at the base) | Text | New form |
|---|---|---|
| `S/refs/conflict-intent.md:23` | conflicted path | read into `P`, then a second line starting `scripts/collect-conflict-evidence.sh --path "${P:?}"` |
| `S/refs/conflict-intent.md:31` | code symbol | check, then `git grep -n -F -f <symbol-file> --` |
| `S/refs/conflict-intent.md:67-68`, `S/refs/conflict-mechanical.md:107` | conflicted path | check, then the listed-paths git form |
| `S/SKILL.md:363` fix commit | changed files, commit message | check both files, then the listed-paths `add` and `commit` |
| `S/SKILL.md:481`, `S/refs/conflict-mechanical.md:144` | test paths | check, then the listed-tests form |
| `S/refs/merge-guard.md:205` | issue search text built from a finding | read into `QUERY`, then `gh issue list ... --search "${QUERY:?}"` |
| `S/refs/thread-reply.md:14` | reply text | `: "${REPO:?}" &&`, check, `-F body=@<reply-file>` |
| `S/refs/thread-reply.md:100`, `:109` | summary and follow-up files | add the check |
| `S/refs/merge-guard.md:235` | composed comment | check, then `--body-file <file>` |
| `S/SKILL.md:346`, `S/SKILL.md:401` | pull request title and body | read `TITLE`, check the body file, `--title "${TITLE:?}" --body-file <body-file>` |
| `S/SKILL.md:363`, `S/refs/review-retrigger.md:53` | trigger phrase | read into `PHRASE`, `--body "${PHRASE:?}"` |
| `S/SKILL.md:357`, `S/refs/merge-guard.md:144-149` | trigger phrase described in words | one sentence in each: the phrase is passed only as the read `PHRASE` |
| `S/SKILL.md:350` | sentence that calls `--body-file` an exception to `--body "..."` | reword to the new form |
| `S/refs/thread-reply.md:42` | placeholder `<path>` of a body file | check, then `--body-file <reply-file>` (the script stays unchanged) (M2) |

With `--worktree`, git lines run as `git -C "${WT:?}" ...`, uv lines as `uv --directory "${WT:?}" run ...`, and the list and message files stay outside `$WT`. The implementer also searches all the documents and `src/superclaude/commands/pr-submit.md` for any other command, written or described, that takes such text.

## Two existing checks to keep strong

- `tests/skills/test_worker_contract.py` near line 3299: the pattern that finds documented write commands does not see `git --literal-pathspecs add`. Widen it (and the verb clean-up near line 3349) to accept that option, and classify every line it newly finds, including any in `src/superclaude/skills/sc-git-protocol/refs/commit.md` and `refs/submodule.md`. Delete no classification.
- `tests/pr_submit/test_conflict_sync_protocol.py` near lines 43 and 735: unchanged.

## Left as it is, with the reason (say so in the pull request text)

- Ids and numbers from GitHub or git, and the fixed phrases `auggie review` and `augment review`.
- The checkout folder, the fixed body template name, and an output folder the operator chooses with `--output-dir`: typed by the operator about their own machine.
- A review thread's path compared against the diff, which the document describes in words and runs no command for.
- A repository's declared check commands (read from the base branch), names inside Python calls, and text printed to a person.
- The rule that the Write tool creates each file is an instruction; no check can see how the file was made.
- Running tests, hooks and lock commands still runs the pull request's own code (the existing trust limit). The listed-tests form also puts the current folder on Python's search path, as running that code already does.

## Tests (failing first)

1. Over every command block and command span of the documents and the command file: each `<...>` placeholder is in an explicit list of safe ones.
2. No `--body`, `--title`, `--search` or `body=` in command text is followed by a quoted placeholder or a quoted `...`.
3. Every `--body-file` or `body=@` command block and command span has the file check; the bare text at `S/refs/thread-reply.md:109` is matched (M3).
4. Made-up unsafe examples are refused and safe ones accepted.
5. In a temporary git repository, the documented add, rm, commit, search and test lines run under bash (and zsh where present) with inert file names holding spaces, quotes, `;`, `$` and `*`: exactly the listed files are acted on, and an empty or blank file stops the line.
6. The four places that mention the trigger phrase, and the issue search, are pinned.

Move, never delete or loosen, the existing assertions that pin changed text: `tests/pr_submit/test_static_grep.py` near lines 757 and 1574-1590, `test_conflict_sync_protocol.py` near line 292, `test_worktree_protocol.py` near line 130, `test_pr_submit_template.py` near line 96, `tests/skills/test_worker_contract.py` near lines 3500, 3548, 3588, 3660, 3732, 4188, 4204 and the `merge-guard.md` comment entry.

## Acceptance

- `uv run pytest tests/skills tests/pr_submit tests/commands` passes.
- `uv run ruff check` and `uv run ruff format --check` pass on the changed tests; `make sync-dev` then `make verify-sync` pass on a clean copy.
- `superclaude evidence check --range origin/integration...HEAD` passes.

## Revision 1

- Replaces package: TASK-WF-part7Source-20261228-060344 (archived under .dev/tasks/archive/TASK-WF-part7Source-20261228-060344/)
- Review report: .dev/reflect/pre-part7Source-20261228-060900/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-part7Source-20261228-060841 (archived under .dev/tasks/archive/TASK-WF-part7Source-20261228-060841/)
- Review report: /home/coder/workspaces/worktrees/IronClaude/Coordinator/.dev/reflect/o1-1774-p7-20261228T061348Z/REPORT.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
