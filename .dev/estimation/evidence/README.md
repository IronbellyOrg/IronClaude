# Evidence folder of the claim-estimate work (issue #721, phase P0)

This folder holds the written evidence and the proposal for Clay. It is project data, not product code, and nothing here is read when a claim runs. Start with `proposal.md`.

Snapshot identifier: `4ee616f7a807`. Every figure in these files comes from the snapshot folder `../dataset/4ee616f7a807/`. The proposal lists the SHA-256 of the four files of that snapshot, so an approval that names the identifier and the proposal version names exact bytes.

## The files in this folder

- `proposal.md`: the proposal for Clay. It opens with what is done and what is next, says what the evidence shows and does not show, lists what the later phases would build and what each waits for, and then lists every decision (O-1 to O-21 and A-1 to A-6) with its answers and, where the data informs it, a recommendation. It ends with where Clay records the approval. It is written by `../tools/proposal_figures.py` from a prose template, so every number in it is copied from the evidence.
- `findings.md`: what the dataset says about today's recorded estimates (against the scout's guess, against the claim-to-close time, how they cluster, the line at the hours cutoff), the comparison with the figures the debate quoted, the section on how time varies with complexity, and the section on overhead on top of working time.
- `findings-figures.json`: the saved figures behind `findings.md`. The text of `findings.md` is filled in from this file, and a machine check fails on any number it does not hold.
- `baseline-arm0.md`: today's recorded estimate measured against the time the work took (elapsed, active, and active plus overhead), with n for every row. It judges nothing and says which comparisons cannot be made yet.
- `source-survey.md`: a read-only survey of the other places that could hold time data (worker records, watcher records, pull-request monitor logs, plan ledgers), with what each covers and what could not be read.
- `source-survey-commands.sh`: the exact read-only commands that produced the numbers of `source-survey.md`.
- `registry-per-claim.md`: for every completed claim of a public repository with a linked merged pull request, the recorded complexity word against the structural word of the draft subsystem registry. It is a draft for Clay to review.
- `estimator-status.md`: what phase 1 of the claim estimator delivers and where each piece lives, how Clay's two requirements are met and what the evidence shows about growth with complexity, the blocked work (the switch commit, adoption and the deferred `backtest` command) with what unblocks each, the owner values that are still `null`, and what was not verified. `tests/estimate/test_estimator_status.py` keeps it consistent with the constants block of the definitions file and with `table-report.md`.
- `README.md`: this index.

## Files next to this folder that the evidence uses

- `../dataset/4ee616f7a807/dataset.jsonl`: one line per finished issue (public repositories only), with the start, the end, the elapsed hours and the working hours at each idle threshold.
- `../dataset/4ee616f7a807/manifest.json`: how the snapshot was built: the policy hash, the source hashes, the queries and the counts.
- `../dataset/4ee616f7a807/rejects.jsonl`: every issue that was left out, with its reason.
- `../dataset/4ee616f7a807/table.json` and `table-report.md`: the class table, with the sample size of every class and which classes are thin.
- `../dataset/4af79006e845/`: the first snapshot (raw pages and records before the subsystem registry was added). The snapshot `4ee616f7a807` was rebuilt from it.
- `../policy.json` and `../policy-hash.txt`: the measurement rules, with every value that belongs to Clay stored as an illustration and never as a choice.
- `../subsystems.json`: the draft registry of subsystems. `../preregistration.draft.json`: the draft pre-registration of the back-test.

Everything under `../local/` stays on this host and is never committed. It holds per-record data of any repository that is not public and the session-transcript interval file, because transcripts are private to the host.

## How to rebuild the snapshot

Run every command from the repository root. The tools use only the Python standard library.

1. Read the repositories (read-only GitHub calls) and write the raw pages and the survey into the pending folders:

   ```text
   uv run python .dev/estimation/tools/survey.py
   uv run python .dev/estimation/tools/acquire.py
   uv run python .dev/estimation/tools/transcripts.py
   ```

2. Build the records, compute working time at every idle threshold, and finalize the first snapshot (the last line prints its identifier):

   ```text
   uv run python .dev/estimation/tools/build_dataset.py
   uv run python -I .dev/estimation/tools/table.py .dev/estimation/dataset/<first snapshot id>
   ```

3. Add the draft registry, so that every record carries its subsystems. This reads the first snapshot, makes no GitHub call, and finalizes the second snapshot with the table:

   ```text
   uv run python -I .dev/estimation/tools/rebuild.py <first snapshot id>
   ```

   `4ee616f7a807` was made this way from `4af79006e845`. A finished snapshot folder is never overwritten, so repeating step 3 on the same inputs stops with a named error unless `dataset/4ee616f7a807/` and `local/4ee616f7a807/` are moved away first. Step 3 also needs the local files of the first snapshot (`../local/4af79006e845/`), which are not committed, so only the host that holds them can repeat it.

Reading the repositories again later gives different raw pages and so a different snapshot identifier. The identifier changes whenever the policy, the raw sources, the transcript interval file or the registry change.

## How to regenerate and check the written files

```text
uv run python -I .dev/estimation/tools/per_claim.py 4ee616f7a807
uv run python -I .dev/estimation/tools/findings_figures.py figures
uv run python -I .dev/estimation/tools/findings_figures.py render
uv run python -I .dev/estimation/tools/findings_figures.py check
uv run python -I .dev/estimation/tools/backtest_baseline.py draft
uv run python -I .dev/estimation/tools/backtest_baseline.py report
uv run python -I .dev/estimation/tools/backtest_baseline.py check
uv run python -I .dev/estimation/tools/proposal_figures.py render
uv run python -I .dev/estimation/tools/proposal_figures.py check
uv run python -I .dev/estimation/tools/proposal_figures.py hashes
uv run python -I .dev/estimation/tools/scope_check.py
```

`proposal_figures.py check` fails when a number of the proposal is not in `findings.md`, `table-report.md` or `baseline-arm0.md`, when a figure lacks its n, its source or its thin status, when a listed SHA-256 differs from its file, or when a decision entry is missing. `scope_check.py` lists every path changed since the saved start of the plan that lies outside the places the plan may write to.

`scope_check.py` reads three baseline files that Task 1 saved in the package's `artifacts/` folder and one more, `tracked-baseline.txt`, that was added afterwards (the plan named only three). It holds the 45 files staged under `.dev/tasks/archive/` by earlier planning runs, which were already in the checkout when this plan started (the git status printed at the start of the session lists them, and their file times are 2026-11-28 and 2026-11-29). The check subtracts them from the tracked changes and still prints them in their own list, so they are not hidden. `tracked-baseline-note.txt` in the same folder says the same. This is a departure from the plan, made so the check can pass; without that file the check fails on those 45 paths.

The tests run with `uv run pytest .dev/estimation/tools -q`. The project's own test run does not collect them.
