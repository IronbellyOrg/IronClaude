# Wave 0: Intake

One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. No run folder exists yet; the verb makes it under the config's `run_root`. For a new run the default team file is `~/.config/superclaude/iteration-plan.json`, the install default of the config loader; with `--run` it is the file recorded in the run. `--session-model` defaults to the `ANTHROPIC_MODEL` variable, else `not reported`. Nothing is written until every read below has passed.

1. Load and check the team file: closed keys, a file larger than the loader accepts or holding a token-shaped value refused, a pointer file followed one level, the shipped example refused as it stands.
2. Check `gh` is signed in and that its account is the configured writer.
3. Read each configured repository live: full name, node id, default branch. The owner must be the configured organization, and a repository that is the fork parent of another configured one is refused (both are `E-ITER-REPO-REFUSED`). A renamed repository stops the run, and so does a node id that differs from the one a resumed run recorded (`E-ITER-REPO-RENAMED`).
4. Read the Project, its fields and its Iteration field. The target is the exact `--iteration` title, else the iteration with the earliest start after today in the team time zone; none is `E-ITER-NO-ITERATION`. Record the choice, and the ending iteration (the one whose dates hold today) in `facts.json`. On `intake --run` the recorded title is reused when `--iteration` is absent.
5. Check that `superclaude --version` runs and that `superclaude review --help` lists `merge`, `ledger` and `fixcheck`. The review loop has no fallback.
6. For each in-scope repository, resolve the `daily` role (and, for the handoff home, the handoff `pr_role` and `read_role`) from the identity file `.github/iteration-plan-identity.json` on the default branch. Only a repository with no identity file uses the `branches` map of the team file (a repository with both is `E-ITER-CONFIG-INVALID`). A role that neither gives is resolved by an approver `branch-role` ruling, and the last ruling for the key wins. A role never comes from the live default branch.
7. For each watched repository, read the watcher facts and the approver rule: the repository is watcher-ready when the trigger label exists and every configured Status, Pipeline and Approved name resolves live, and the approver rule is `yes`, `no` or `unknown`, read from the approver lists on the daily branch (`unknown` when there is no daily branch or no list can be read). Read each person's live access for the in-scope repositories; a difference from the team file is recorded, not refused.
8. Make the run folder: `config.lock.json` (a byte copy of the resolved team file), `facts.json`, `record.md` (a stub that lists the unbuilt waves), `state.json` and the run lock. The folder name is a slug of the iteration title and the UTC time; a name that already exists is `E-ITER-RUN-LOCKED`.

Print the result line to the person: the iteration, the number of repositories, the watcher-ready repositories, the approver rule of each watched repository, `project_write` (always `unknown`), the review engine, and `run=` and `dir=`.

## Waits and changes

- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming the repository and the role. The answer is an approver ruling: `ruling add --run <run dir> --kind branch-role --key <repository key>:<daily|staging|release> --value <branch> --reason <text> --source "<the approver's own words, in double quotes>"` (`--by <approver id>` is optional and, when given, must be the approver), then `intake --run <run dir>` again.
- The team file changed during a run: `intake --run <run dir> --amend` (`--run` is required; plain `intake --run` on a changed file is `E-ITER-CONFIG-INVALID`). It records one `config-change` ruling per changed top-level key, backs up the old `config.lock.json`, and marks stale the first wave that reads each changed key and every later wave. `schema`, `organization`, `project_number`, `iteration_field`, `run_root` and every repository key other than `watched` cannot change in a run: that is `E-ITER-CONFIG-INVALID`.
- `--resume <run-id>` finds the run folder `<run root>/<run-id>`: the run root is the `run_root` of the team file, or `~/.local/state/superclaude/iteration-plan/runs` when the file names none, and `--config` is refused with `--resume`. An unknown id is `E-ITER-RUN-NOT-FOUND`. Every built verb that has a run prints the absolute run folder as `dir=` (a verb not built in this version prints only `message=`); use that value as `<run dir>`. A second session adds `worker --take-over`.

## Ends when

The four files above exist and the `intake` receipt is `ok` (gate G1: config, access and branch roles).

## Stops

`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`, `E-ITER-GH-READ` (a live read failed three times, exit 3), `E-ITER-RUN-NOT-FOUND` (the `--run` folder is not a run) and `E-ITER-USAGE` (`--amend` without `--run`). Each prints the result block of `refs/return-contract.md`, except `E-ITER-USAGE`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
