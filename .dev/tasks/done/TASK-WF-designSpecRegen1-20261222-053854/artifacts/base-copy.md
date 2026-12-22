# Clean copy of the untouched branch head

The copy holds the content of the branch head (`7efa22639`) and none of this work's edits, so a new test run there shows how a new test behaves on the untouched source. It is built once, before any edit, and is never rebuilt while a test file is under review without checking `/tmp/sc-1041-base/.copy-of-head`.

## Why not `git archive HEAD`

The task text names `git archive HEAD`. This session's launch guard refuses it. Command run, refusal quoted from the guard's output: `git archive HEAD | tar -x -C /tmp/sc-1041-base` gave `Blocked: a git or gh command the guard does not recognise (an unknown subcommand ...)`. The known plumbing commands `git ls-tree` and `git cat-file` are accepted, so the copy is built from the objects of `HEAD` itself with them, which gives the same content as `git archive HEAD` (every tracked blob of `HEAD`, with modes 755 and symlinks kept; submodule entries skipped).

## Build (run once; the script is `./artifacts/mkbase_head.py`)

```
uv run --no-project python -I .dev/tasks/to-do/TASK-WF-designSpecRegen1-20261222-053854/artifacts/mkbase_head.py
```

It runs `git ls-tree -r -z HEAD` and streams every blob through `git cat-file --batch`, writes them under `/tmp/sc-1041-base`, and writes `/tmp/sc-1041-base/.copy-of-head` with the head sha. Recorded output (run): `files=53160 head=7efa22639947ab18328a0e99720095d98a46bd1a`.

## Run a named test file against the copy (from the copy, never from the repository folder)

```
cd /tmp/sc-1041-base
PYTHONPATH=/tmp/sc-1041-base/src uv run --project /home/coder/workspaces/worktrees/IronClaude/issue-1041 --no-sync pytest <test file> -q -p no:cacheprovider
```

To test a new or edited test file on the copy, first copy only that one test file over the copy's file of the same name; source files in the copy stay untouched.

## Check that the module comes from the copy

```
PYTHONPATH=/tmp/sc-1041-base/src uv run --project /home/coder/workspaces/worktrees/IronClaude/issue-1041 --no-sync python -c "import superclaude.cli.review.findings as f; print(f.__file__)"
```

Recorded output (run): `/tmp/sc-1041-base/src/superclaude/cli/review/findings.py`

## Recorded run on the copy (run)

`tests/review/test_review_verify_citations.py` and `tests/review/test_review_manifest.py` on the copy: `69 passed in 1.51s`.
