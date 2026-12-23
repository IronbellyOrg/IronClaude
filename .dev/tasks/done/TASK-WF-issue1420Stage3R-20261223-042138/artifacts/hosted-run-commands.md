# Hosted runs for issue 1420, stage 3 (the coordinator starts every one)

## In plain words

Background: issue 1420 asks for the Python 3.10 CI test job to be at least five times faster. This stage changes the test groups and the jobs around them, and prepares nine trial patches. Nothing here has run on GitHub runners from this plan, except the pull request's own check; every saving so far is a prediction.
What each answer does: run the "after" side: the report then says PASS, FAIL or BORDERLINE for both goals (223.2 s for the slowest test group, 233.1 s for the total wait). Run a trial: it measures one speed idea on one batch; keeping a trial that skips, moves or merges a test needs the owner's yes. Run nothing: no speed-up is claimed.
Risks: runs use runner time, and the repository's limit on jobs running at once is not verified; one pair of trial runs is indicative only; the 12 test groups change the job names that the staging parity check compares, so the new count must be merged into `integration` before the next staging proof is cut.

## Preconditions

- The fix for `tests/cli/eval/test_panel_slots.py` (pull request 1676) is on `integration` and in this branch.
- `ironbelly/issue-1420` is pushed, its pull request holds these changes, and its run is green.

## The checkout

Run everything from your own clean checkout of the branch, at its root, never from a worker's folder.

```bash
git fetch origin
git switch ironbelly/issue-1420
PKG=.dev/tasks/done/TASK-WF-issue1420Stage3R-20261223-042138
SHA=$(git rev-parse origin/ironbelly/issue-1420)
mkdir -p .dev/issues/1420/final .dev/issues/1420/baseline .dev/issues/1420/trials
```

`SHA` is the final commit: the head of the green pull request run. Check that the run named on the pull request has this `headSha`.

## After side (coordinator action: pushes a branch and starts runs)

```bash
git push origin "$SHA:refs/heads/measure/ci-1420"
```

Then three times, one at a time (N = 1, 2, 3):

```bash
gh workflow run test.yml --repo IronbellyOrg/IronClaude --ref measure/ci-1420
gh run list --repo IronbellyOrg/IronClaude --workflow test.yml --branch measure/ci-1420 --limit 3 --json databaseId,headSha,status,conclusion
gh run view <id> --repo IronbellyOrg/IronClaude --json headSha -q .headSha
```

The last command must print `$SHA`; a run with another commit is not used. When the run has finished:

```bash
gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/final/final-N.json
gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/final/run-N
```

A run with a red job is not usable (`report` refuses it).

## The report

```bash
uv run python scripts/ci_selection.py report --baseline .dev/tasks/done/TASK-WF-issue1420Stage2R-20261222-200827/artifacts/baseline/run-*.json --candidate .dev/issues/1420/final/final-*.json
```

The "before" side is the six saved runs; no new "before" run is started.

## The comparison of collected tests and outcomes

```bash
gh run download 51151346015 --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/baseline/run-51151346015
jq -r '.collected[]' .dev/issues/1420/baseline/run-51151346015/*/record.json | sort -u > .dev/issues/1420/before-ids.txt
jq -r '.collected[]' .dev/issues/1420/final/run-1/*/record.json | sort -u > .dev/issues/1420/after-ids.txt
comm -23 .dev/issues/1420/before-ids.txt .dev/issues/1420/after-ids.txt
comm -13 .dev/issues/1420/before-ids.txt .dev/issues/1420/after-ids.txt
```

The first `comm` prints removed ids, the second added ids. Write every printed id into `.dev/issues/1420/expected-differences.txt` as the full node id, a tab and a named reason, never a whole file path. An id with no reason stops the comparison. Then:

```bash
uv run python scripts/ci_selection.py check --phase compare --baseline-records .dev/issues/1420/baseline/run-51151346015 --candidate-records .dev/issues/1420/final/run-1 --expected .dev/issues/1420/expected-differences.txt
```

A changed outcome is never listed and stops the comparison.

## Trials (coordinator action: pushes a branch and starts runs)

First, once:

```bash
uv run python scripts/ci_selection.py trials --verify
```

Then for each of S-01, S-03, S-04, S-05, S-06, S-07, S-08, S-09 and S-10 (write the number for `S-xx`):

```bash
git switch -c trial/S-xx origin/measure/ci-1420
git apply --index "$PKG/artifacts/trials/S-xx.patch"
uv run python scripts/ci_selection.py trials --verify
git commit -m "trial S-xx, never merged"
git rev-parse HEAD
git push origin trial/S-xx
gh workflow run ci-trial.yml --repo IronbellyOrg/IronClaude --ref measure/ci-1420 -f strategy=S-xx -f arm=baseline -f manifest=tests/ci_support/trials/S-xx.txt
gh workflow run ci-trial.yml --repo IronbellyOrg/IronClaude --ref trial/S-xx -f strategy=S-xx -f arm=candidate -f manifest=tests/ci_support/trials/S-xx.txt
```

The `headSha` of the baseline run must be `$SHA`, and that of the candidate run the commit that `git rev-parse HEAD` printed:

```bash
gh run view <id> --repo IronbellyOrg/IronClaude --json headSha -q .headSha
```

When both runs have finished, for each arm (`<arm>` is `baseline` or `candidate`):

```bash
mkdir -p .dev/issues/1420/trials/S-xx/<arm>
gh run view <id> --repo IronbellyOrg/IronClaude --json jobs > .dev/issues/1420/trials/S-xx/<arm>/jobs.json
gh run download <id> --repo IronbellyOrg/IronClaude --dir .dev/issues/1420/trials/S-xx/<arm>
find .dev/issues/1420/trials/S-xx/<arm> -name 'timing-*.json' -exec jq -r '.items|to_entries[]|"\(.key)\t\(.value.outcome)"' {} + | sort > .dev/issues/1420/trials/S-xx/<arm>.tsv
```

S-04 and S-07 rename tests. For those two only, first give the old ids in `baseline.tsv` their new names, so a renamed test is compared with its own old outcome:

```bash
# pair <file of "old -> new" lines> <test file> <trial>
pair() {
  f=.dev/issues/1420/trials/$3/baseline.tsv
  awk -F'\t' -v OFS='\t' -v p="$2::" 'NR==FNR { if (split($0, m, " -> ") == 2) new[p m[1]] = p m[2]; next }
    $1 in new { $1 = new[$1]; n++ } { print }
    END { print n+0 " ids renamed" > "/dev/stderr" }' "$1" "$f" | LC_ALL=C sort -u -o "$f"
  LC_ALL=C sort -u -o .dev/issues/1420/trials/$3/candidate.tsv .dev/issues/1420/trials/$3/candidate.tsv
}
# S-04 only, must print 2572
pair "$PKG/artifacts/trials/S-04-id-map.md" tests/hooks/test_launch_level_guard.py S-04
# S-07 only, must print 2 (two tests became one, so two equal old outcomes fold into one line)
new=test_a_parent_without_a_type_or_of_another_type_is_unset_type
pair <(printf '%s -> %s\n' test_a_parent_without_a_type_is_unset_type $new test_a_parent_of_another_type_is_unset_type $new) tests/skills/test_release_testing_file_tests.py S-07
```

If the printed number differs, stop. Then:

```bash
diff .dev/issues/1420/trials/S-xx/baseline.tsv .dev/issues/1420/trials/S-xx/candidate.tsv
git switch ironbelly/issue-1420
git branch -D trial/S-xx
git push origin --delete trial/S-xx
```

Every id on one side only must be in the strategy's left-out list under `$PKG/artifacts/trials/`; any other difference, a changed outcome included, means reject. Where each list is: S-04 the "Step 2" list in `S-04-id-map.md`; S-05 the ids of `S-05-collect-imm.txt` and `S-05-collect-inv.txt`; S-06 the table in `S-06.md`; the other strategies leave no id out.

Then add a row to the results table below. One pair of runs is indicative only. The commit above holds only the patched files (no `-a`), so rows you have added and not committed stay in your checkout when you switch branches.

| Strategy | Baseline run | Candidate run | Baseline job time | Candidate job time | Ids that differ | Risk (from `S-xx.md`) | Keep or reject |
|---|---|---|---|---|---|---|---|

S-02 has no run of its own: splitting into test groups is its change, merged in pull request 1653 and measured by the after side.

## Closing notes

- S-03, S-04, S-05, S-06 and S-07 cannot land without the owner's yes: they reduce, drop, move or merge tests. S-01, S-08, S-09 and S-10 need none.
- A red run is not usable.
- The new shard count (12) changes the job names that the staging parity check compares.
