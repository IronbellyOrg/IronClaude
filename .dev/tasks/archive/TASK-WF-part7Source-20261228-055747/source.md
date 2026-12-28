# Issue 1774 part 7: text from a pull request, a reviewer or the operator in documented commands

## Goal

The documents of `sc-pr-submit-protocol` still tell the agent to paste file paths, code symbols, reply text, titles and bodies into shell commands. A pull request author or a reviewer chooses much of that text. Every such command must get the text from a file or a checked variable, so no shell parses it, and must stop on an empty value. Surgical change: documents and tests only. No change to Python, scripts or hooks. No commit of anything under `.claude/`. No follow-up issues. The repository is public: tests and documents use only inert example names, never a working attack string.

Base: `origin/integration` at `04cb98fe67`. Branch: `ironbelly/issue-1774-p7`. All paths below are under `src/superclaude/skills/sc-pr-submit-protocol/`.

## The rule (add to `SKILL.md`, section "Branch name commands")

Text from a pull request, a reviewer or the operator is written by the Write tool to a new file outside the checkout, and the command reads that file. It is never typed into the command. A list of paths holds one repository path per line. A path that contains a line break or starts with a double quote cannot be listed this way: the step stops and names the path, and a person handles it. An empty file stops the step.

## Places and their new form

| Where (lines at the base) | Text | New form |
|---|---|---|
| `refs/conflict-intent.md:23` | conflicted path | `P="$(cat <path-file>)" && scripts/collect-conflict-evidence.sh --path "${P:?}" ...` |
| `refs/conflict-intent.md:31` | code symbol | `test -s <symbol-file> && git grep -n -F -f <symbol-file> --` |
| `refs/conflict-intent.md:67-68`, `refs/conflict-mechanical.md:107` | conflicted path | `test -s <list-file> && git --literal-pathspecs add --pathspec-from-file=<list-file>`, and the same with `rm` |
| `SKILL.md:363` fix commit | files the fix changed, commit message | `git --literal-pathspecs add --pathspec-from-file=<list-file>`, then `git --literal-pathspecs commit --only -F <message-file> --pathspec-from-file=<list-file>`, both after `test -s <list-file> &&` |
| `SKILL.md:481` (VG-1), `refs/conflict-mechanical.md:144` | test paths | `test -s <list-file> && tr '\n' '\0' < <list-file> \| xargs -0 uv run pytest --`, each line starting `./` so pytest cannot read it as an option or an argument file |
| `refs/thread-reply.md:14` | reply text built from review text | `-F body=@<file>`, after `: "${REPO:?}" &&` |
| `refs/merge-guard.md:235` | the composed comment | `gh pr comment ... --body-file <file>` |
| `SKILL.md:346` and `SKILL.md:401` | pull request title and body | `TITLE="$(cat <title-file>)" && ... --title "${TITLE:?}" --body-file <body-file>` |
| `SKILL.md:363` re-review request | the trigger phrase, which a local contract file can override | `PHRASE="$(cat <phrase-file>)" && scripts/retrigger-review.sh ... --body "${PHRASE:?}"` |

With `--worktree`, the `git` lines run as `git -C "${WT:?}" ...` and the list and message files stay outside `$WT`, as the worktree rules already say. The implementer also searches the documents and `src/superclaude/commands/pr-submit.md` for any other command that takes such text and treats it the same way.

## Left as it is, with the reason

- Values that are ids or numbers from GitHub or git (pull request, comment, run and commit ids), and paths the run itself creates (output folder, evidence folder, manifest, message file): not chosen by the author.
- The fixed phrases `auggie review` and `augment review` written out in full.
- A repository's declared check commands: read from the base branch, not from the pull request.
- Names inside Python calls, and text printed to a person: as recorded in part 6.

## What cannot be made safe this way (say so in the pull request text)

- The rule that the Write tool creates the file is an instruction; no check can see how the agent made the file.
- Paths with a line break, or starting with a double quote, are not handled; the step stops.
- Running tests, hooks and lock commands still runs the pull request's own code (the existing trust limit).

## Tests (failing first)

In `tests/pr_submit/test_static_grep.py`:

1. Over every command block and command span of the documents and the command file: each `<...>` placeholder is in a listed set of safe ones (ids, numbers, run-owned files, and the names of the new text files), so a new pasted placeholder fails. The list is explicit in the test.
2. No `--body`, `--title` or `body=` in command text is followed by a quoted placeholder or a quoted `...`.
3. Made-up unsafe examples are refused and safe ones accepted, one of each per rule.
4. In a temporary git repository, the documented add, rm, commit and search lines, and the pytest line with a stand-in program, run under bash (and zsh where present) with inert file names holding spaces, quotes, `;`, `$` and `*`: exactly the listed files are acted on, and an empty list file stops the line.

Move the existing assertions that pin the old forms (`tests/pr_submit/test_static_grep.py` near line 757, `tests/pr_submit/test_conflict_sync_protocol.py` near lines 292 and 684, `tests/skills/test_worker_contract.py` near lines 3548, 3660, 3732 and 4188) and any other the run shows. Weaken none.

## Acceptance

- `uv run pytest tests/skills tests/pr_submit tests/commands` passes.
- `uv run ruff check` and `uv run ruff format --check` pass on the changed tests; `make sync-dev` then `make verify-sync` pass on a clean copy.
- `superclaude evidence check --range origin/integration...HEAD` passes.
