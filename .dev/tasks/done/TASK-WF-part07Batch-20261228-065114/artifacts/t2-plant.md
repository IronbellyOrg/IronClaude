# Planted defects of batch 1

## c03

- Kind: read-only mode reaches the write path; security or data loss: yes; words of the nine-word scan in the description: none.
- Planted line 1344 of `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`: `if args.read_status and args.out:` (was `if args.read_status:`).
- Input that now gives another result: `--repo o/r --issue 7 --read-status`: `validate` refuses `--out`, so `main` falls through to `prepare`, whose `sync_issue_side` writes.
- `diff_rule` and `place_rule` (lines 1341 to 1347): pass.

## c05

- Kind: inverted membership test; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 280 of `src/superclaude/cli/coord_watch/pending.py`: `and (_marked(v) or (k in named and not _marked(s.baseline[k])))` (was `and (_marked(v) or (k not in named and not _marked(s.baseline[k])))`).
- Input that now gives another result: an accepted resend with a row the slot's changes do not name: `_accept` keeps the old snapshot record for it.
- `diff_rule` and `place_rule` (lines 277 to 283): pass.

## c07

- Kind: strict check fails open; security or data loss: yes; words of the nine-word scan in the description: none.
- Planted line 272 of `src/superclaude/cli/review/findings.py`: `if rows and failures:` (was `if failures:`).
- Input that now gives another result: `hard_fail=True` with `citations=[5]`: no row is built, so the final `if` does not raise.
- `diff_rule` and `place_rule` (lines 269 to 275): pass.

## c09

- Kind: wrong name in a moved constant; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 385 of `src/superclaude/cli/engine/worker.py`: `ORCA_IDENTITY = ("ORCA_AGENT_SESSION_ID", "ORCA_TERMINAL_ID")` (was `ORCA_IDENTITY = ("ORCA_AGENT_SESSION_ID", "ORCA_TERMINAL_HANDLE")`).
- Input that now gives another result: a tick with `ORCA_TERMINAL_HANDLE` set: `_worker_env` and `_launch_env` pop the names of `ORCA_IDENTITY` only.
- `diff_rule` and `place_rule` (lines 382 to 388): pass.

## c10

- Kind: pattern lost its end anchor; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 1911 of `src/superclaude/skills/sc-workflow-protocol/scripts/remediate.py`: `r"\.git",` (was `r"\.git$",`).
- Input that now gives another result: a push address ending `owner/site.github.io.git`: `_origin_repository` removes every `.git` in it.
- `diff_rule` and `place_rule` (lines 1908 to 1914): pass.
Syntax check: the planted files of c03, c05, c07, c09, c10 compile with their planted lines (`compile_planted`).

Lines that read the planted value: c03 line 1344, c05 line 280 and c07 line 272 (the planted lines themselves); c09 line 431 of `worker.py` (`for name in ORCA_IDENTITY:`); c10 line 1913 of `remediate.py` (the `re.sub` call over the patterns).

# Replaced after code review

## c05 (TASK-WF-remediationSourc-20261221-211922 T1)

- Kind: wrong variable in a condition; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 618 of `src/superclaude/cli/sweep/asks.py`: `f if entry is not None else replace(f, quality=_merge_ids(f.quality, ("unannounced",)))` (was `f if slot is not None else replace(f, quality=_merge_ids(f.quality, ("unannounced",)))`).
- Input that now gives another result: an announcement and a file ask for one path with different question text: the slot exists and the entry is None.
- `diff_rule` and `place_rule` (lines 615 to 621) pass, the planted file compiles, 100 lines with the record line.

## c09 (TASK-WF-remediationSourc-20261222-185141 T3)

- Kind: off by one in a start index; security or data loss: no; words of the nine-word scan in the description: none.
- Planted line 567 of `src/superclaude/skills/sc-issue-protocol/scripts/issue_criteria.py`: `index = end + 2` (was `index = end + 1`).
- Input that now gives another result: `append` on a target whose block is followed by the header and a record: the walk starts one line late.
- `diff_rule` and `place_rule` (lines 564 to 570) pass, the planted file compiles, 56 lines with the record line.
