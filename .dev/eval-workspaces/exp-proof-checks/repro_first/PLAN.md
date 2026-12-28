# Check 2: show the bug first (`repro_first`)

## What it does

Each reproducible bug is given to a model session twice, in a one-commit folder of the old code; an already fixed bug runs arm B only, on the fixed code. Arm A is asked for the root cause. Arm B must first write a pytest file that fails because of the bug. Neither repairs anything. A script scores B's test (fails before the fix, passes with it), two blind readers judge each named cause against the written cause, and `score.py` gives PASS or FAIL.

## How to run it

Live runs cost money and need the coordinator's word.

1. Part 11 writes `repro_first/private/bugs.json`, then `proof.py prepare --check repro_first` (writes `cases.json` and `refused.json`; both must exist before the freeze).
2. `PROOF_REPRO_LIVE=1 proof.py pilot --check repro_first`.
3. `proof.py freeze --check repro_first --round 1`, committed on its own. The freeze lists `results/fix_removed.jsonl`, which git ignores: it must be the file of check 1's run, in this checkout, or the freeze stops with "missing file".
4. `PROOF_REPRO_LIVE=1 proof.py run --check repro_first --round 1`, then `repro_first/judge.py --round 1 --live`, then `proof.py score` and `report`. `read` and `history` are not used.

## Not a sandbox

A test file a session writes runs on this machine as this user, outside any isolation but its own `HOME`, `TMPDIR` and a short environment. A session can reach the network; web tools, `gh` and pushes are denied to it, and reading this checkout is denied to its file tools, not to its shell.

## Limits

- The freeze lists every `superclaude` file a run loads, which is many because importing the package loads its command line. A change to any listed file between the freeze and the reading stops the reading, so do not update the branch in between.
- One bug more or less decides the cause line. That is weak evidence.
- When arm A names all eight causes, arm B cannot win.
- A reader can often guess the arm from the answer, which may mention the test.
- A reader sees the first 20,000 characters of an answer. A reader call starts only with 1 US dollar left under the limit; the caller has no cap of its own, so this is an estimate of the most a call can cost, not a hard cap.
- Only the highest frozen round can run.
- An unread answer counts as wrong. When more of arm A's answers go unread than arm B's, B's lead grows: `judge.py` prints both counts, and nothing stops the score.
- A transcript that names this checkout outside `.venv` marks the session broken; a path printed by the editable install would do that too. Look at the pilot's transcripts.
- The symptom cut is a pattern match: `PRs 1, and 2` keeps the last number, and a bulleted bold "Proposed" label is not cut. Read the drawn texts in part 11.
- A repeated pilot reuses its journal, so it pays nothing and does not run changed code again. To run it anew, delete the pilot journal, knowing that its cost then drops out of the money ceiling and that a reserve bug it used can be drawn again.
- A session that hits its time, turn or money limit is a miss and is not repeated.
