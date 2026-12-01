# Replay of the PR 964 verdict (Task 7)

## What was replayed

- Source of the inputs: RECOVERED, not reconstructed. The live closeout of PR 964 (issue 915) left its private working folder in the temporary directory: `evidence.md` (85938 bytes, 470 file rows, 7 pull requests read, PR 935 and PR 960 with truncated file lists) and `done-verdict.md` (a not_done verdict that cites `PR #964: tests/skills/test_model_alias_policy.py, docs/reference/model-aliases.md`). Both were copied unchanged to `./artifacts/t7-recovered/`.
- One adaptation only: the repository name on the header line of each file (`IronbellyOrg/IronClaude#915`) is mapped to the fake repository of the test harness (`acme/widgets#915`), because the script compares that line with the repository it runs in.
- Evidence table size (the parsed table that settle.sh builds with its own awk program, trailing newline included, which is what the here-string hands to grep): 45651 bytes.
- Old script: a copy of the skill folder whose settle.sh is `git show 2eba2d81fabbfcc8e437470500e4b21cbb446237:...settle.sh` (the commit before this change). Fixed script: the working tree settle.sh.
- Harness: `./artifacts/t7-replay.py` (pytest, run with `PYTHONPATH=. uv run pytest`), output in `./artifacts/t7-replay-run.log` (6 passed). Three verdict variants per script: the tests file only, the docs file only, both files.
- No live GitHub, issue or Orca write happened: every gh call went to the fake gh of the harness, and the only writes seen were the fake issue comment of the fixed runs.

## Result

| Script | Cited file | Exit code | Result line | Fake writes |
|---|---|---|---|---|
| old | tests/skills/test_model_alias_policy.py | 1 | `ISSUE escalated n=915 links=closing why=no_verdict`, stderr "PR #964 is cited with a file the evidence does not list: tests/skills/test_model_alias_policy.py" | none |
| old | docs/reference/model-aliases.md | 1 | `ISSUE escalated n=915 links=closing why=no_verdict`, stderr names docs/reference/model-aliases.md | none |
| old | both files | 1 | `ISSUE escalated n=915 links=closing why=no_verdict`, stderr names tests/skills/test_model_alias_policy.py (the first file checked) | none |
| fixed | tests/skills/test_model_alias_policy.py | 0 | `ISSUE settled n=915 links=closing how=left_open note=posted remaining=3` | issue comment (fake) |
| fixed | docs/reference/model-aliases.md | 0 | `ISSUE settled n=915 links=closing how=left_open note=posted remaining=3` | issue comment (fake) |
| fixed | both files | 0 | `ISSUE settled n=915 links=closing how=left_open note=posted remaining=3` | issue comment (fake) |

The old-script refusal text for the both-files case is the one the live run printed (issue body of 970), so the replay reproduces the reported failure on the real artifacts. The verdict word of PR 964 is not_done, so the fixed script settles the issue by leaving it open and posting the note (how=left_open), not by closing it.
