review: final, outside the 4-review cap

## Evidence block

Source: `/tmp/diff-1670-c2.txt`. For long lines only the changed sentences are quoted.

BEFORE (baseline)

```
slug: TASK-WF-buildSubIssue188-20261225-162147
`census(root: Path) -> list[dict]` ports the ledger reading of `.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` (lines 28 to 105), without its line-count fields.
- `tests/test_cases.py` builds a throwaway repository and ledgers under `tmp_path` and shows that `census` returns the expected row for a task with a third attempt, and no row for a task without one.
So that no case without protected snapshots is drawn (finding M2), it reads the starting list before the draw (option `--snapshot-list`, default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`) and leaves out every eligible case whose `package` and `task` have no row there; it names each one in its output and records it with the reason in `frozen/cases.json` under `left_out`.
When the list file is absent it stops with a clear error, a non-zero exit code and no file.
Then run the command once in this checkout and keep the file it writes.
- Tests on a throwaway repository show that an eligible case missing from the list is named in the output, is not in the draw order and is in `left_out` with its reason, and that an absent list file gives a clear error, a non-zero exit and no file (finding M2).
A case with a missing snapshot is named on its own output line, gets no entry, and makes the exit code non-zero; the other cases are still saved.
After the coordinator's reply this task checks the result and saves the checks.
```

AFTER (candidate)

```
slug: TASK-WF-buildSubIssue188-20261225-162822
`census(root: Path) -> list[dict]` ports the ledger reading of `.dev/brainstorms/20261225-141602-exp-subtract-first/enrichment/case-census.py` (lines 28 to 105), without its line-count fields and with one change (finding M5): `ruling` is true only for a line that holds `Ruling` and `T<task>` as a whole word (`T1` does not match `T10`), and a line saying `no Ruling recorded` does not count.
- `tests/test_cases.py` builds a throwaway repository and ledgers under `tmp_path` and shows that `census` returns the expected row for a task with a third attempt, and no row for a task without one. The fixtures also hold a halted task, a task with a Ruling line and a ledger with two later `start sha` lines of other tasks, and the test checks every field of each row, including `halts`, `ruling` and which id is `accepted` (finding M4).
- A test with a Ruling line for T10 and a `no Ruling recorded` line for T1 shows `ruling` true for T10 and false for T1 (finding M5).
So that no case without protected snapshots is drawn (finding M2), it reads the starting list before the draw (option `--snapshot-list`, default `<root>/.dev/issues/1670/worker-spec/snapshot-list.tsv`) and leaves out every eligible case that has no row there with the same `package`, `task`, `start`, `failed` and `accepted` ids (list columns `start_tree`, `failed_tree`, `accepted_tree`; findings F1, M3); it names each one, with any id that differs, in its output and records it with the reason in `frozen/cases.json` under `left_out`.
With `cases.json` it writes a copy of the list it read to `frozen/snapshot-list.tsv`, and it reads that copy when no `--snapshot-list` is given and the default file is absent (finding F2). When there is no list to read it stops with a clear error, a non-zero exit code and no file.
Then run the command once in this checkout and keep the files it writes (finding F2).
- Tests on a throwaway repository show that an eligible case missing from the list is named in the output, is not in the draw order and is in `left_out` with its reason, that a listed case with one differing id is treated the same way with that id named (findings F1, M3), and that an absent list file with no copy gives a clear error, a non-zero exit and no file (finding M2), while a run after the list is removed reads the copy and writes the same `cases.json` (finding F2).
It keeps an entry already in the file when each of its archives is on disk with the recorded `sha256`; this run's entries replace or add to those (finding M6). A case with a missing snapshot is named on its own output line, gets no new entry, and makes the exit code non-zero; the other cases are still saved.
- A test saves a reserve with `--case`, then runs a plain `save`, and finds its entry still in `snapshots.json` (finding M6).
The request also asks for the sha256 of every archive in that second copy (finding M7). After the coordinator's reply this task checks the result, compares those hashes with `snapshots.json` and saves the checks.
- `./artifacts/t7-save.log` lists every archive with two equal hashes, the one in `snapshots.json` and the one the coordinator reports for the second copy (finding M7).
```

## In plain words

Background: this is the last review of the revised plan for sub-issue 1886, the first part of the issue 1670 experiment (pick past tasks and save their file snapshots).
What each answer does: No answer needed. No blocking fault was found.
Risks: one new rule, dropping a saved hash entry whose archive file no longer matches, is only half tested.

## Findings

No blocking finding.

**F1. Medium, origin=changed: the new rule for old hash entries is tested only for keeping them.**
- Plan line 92 keeps an old entry in `snapshots.json` only "when each of its archives is on disk with the recorded `sha256`".
- The only new test (line 96) checks that a good entry is kept. No test checks that an entry with a deleted or damaged archive is dropped.
- Consequence: a `save` command that keeps every old entry without looking at the files passes all of Task 4's checks. A reserve case whose archive was later lost would stay listed as saved.
- The real run is partly protected: Task 7 (line 135) checks every entry's file, hash and size. Later runs are not.
- Fix: extend the test so that it damages the reserve's archive, runs a plain `save`, and finds the entry gone.

**F2. Note, origin=unchanged, tied to the changed sentence on line 56: `left_out` is still not in the list of keys.**
- Line 56 requires cases to be recorded in `cases.json` "under `left_out`", then lists the file's keys without it.
- It does not say whether the key is written as an empty list when nothing is left out. The new tests pass either way.

## Follow-up candidates

- F1: add the test for dropping a bad old entry.
- F2 (note): add `left_out` to the list of keys.

## What I covered

- Every changed hunk in the diff, read against the full candidate, specification sections 5.5, 5.9 and FR-1 to FR-4, the design, the sub-issue, the starting list, both census and list scripts, and the reused helpers in `runner_env.py`.
- **List comparison:** it uses the same ids and the same "next task's start" rule that built the list. I spot-checked two rows (tasks 4 and 22 of `TASK-WF-designSpec-20261217-230952`) against their ledger and they match.
- **Copy of the list:** its test can pass as written. No ignore rule I found would keep `frozen/snapshot-list.tsv` out of a commit. It does not clash with the file-location limit or with the rule that only the coordinator makes the real save.
- **Ruling rule:** the ported reading can meet it with a whole-word match plus the one excluded phrase. The only "no Ruling" line my search found in the ledgers is the kind the rule means to skip. A real ruling line that also contained that phrase would be missed; I found none, so I did not grade it.
- **Counts, size limit and second-copy hashes:** no contradiction. The plan already says the real counts stand if they differ from 26 and 22, and the hash check agrees with its task text.
- **Not done:** no command was run, so live case counts, file hashes, git behaviour and line budgets are unverified. I did not open the baseline file; I relied on the supplied diff.
- A copy of this result to `team-lead` was blocked by the session's launch guard, so this reply is the only hand-off.

verdict: PASS

## Findings block

```findings-v1
{"id": "F1", "severity": "MAJOR", "blocking": false, "category": "other", "anchor": "A test saves a reserve with `--case`, then runs a plain `save`, and finds its entry still in `snapshots.json` (finding M6).", "refs": ["FR-1"], "claim": "A save command that keeps every old entry without checking its archive passes all Task 4 checks, so a lost or damaged reserve archive stays listed as saved."}
{"id": "F2", "severity": "MINOR", "blocking": false, "category": "other", "anchor": "The file holds the keys of the design (section 5): `seed`, `eligible_before_cap`, `eligible_after_cap`", "refs": [], "claim": "The list of keys omits left_out, so whether it is written when empty is left open."}
```
