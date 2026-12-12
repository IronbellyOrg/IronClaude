# Wave 0: Intake

One verb does the whole wave: `intake [--config <path>] [--iteration "<title>"] [--session-model <model>]`. No run folder exists yet; the verb makes it under the config's `run_root`. The default team file is the install default of the config loader. Nothing is written until every read below has passed.

1. Load and check the team file: closed keys, a pointer file followed one level, the shipped example refused as it stands.
2. Check `gh` is signed in and that its account is the configured writer.
3. Read each configured repository live: full name, node id, default branch. A name the config does not list is refused, and a renamed repository stops the run.
4. Read the Project, its fields and the target iteration (`--iteration`, else the next one by start date). Record the choice.
5. Resolve each repository's branch roles from its identity file. A role never comes from the live default branch.
6. Read the watcher facts and the approver rule of each watched repository, and each person's live access.
7. Check that `superclaude --version` runs and that `superclaude review --help` lists `merge`, `ledger` and `fixcheck`. The review loop has no fallback.
8. Make the run folder: `config.lock.json`, `facts.json`, `record.md` (a stub that lists the unbuilt waves), `state.json` and the run lock.

Print the result line to the person: iteration, repositories, watcher-ready repositories, approver rule, review engine.

## Waits and changes

- A role that resolved nowhere exits 5 with one `DECISION NEEDED:` line naming the repository and the role. The answer is an approver ruling: `ruling add --kind branch-role --key <repository>:<role> --value <branch> --reason <text> --source <the approver's words> --by <person id>`, then `intake --run <run dir>` again.
- The team file changed during a run: `intake --run <run dir> --amend`. It records one `config-change` ruling per changed key and marks only the waves those keys feed as stale. A change to a repository key the run cannot take in is `E-ITER-CONFIG-INVALID`.
- `--resume <run-id>` finds the run folder; an unknown id is `E-ITER-RUN-NOT-FOUND`. A second session adds `worker --take-over`.

## Ends when

The four files above exist and the `intake` receipt is `ok` (gate G1: config, access and branch roles).

## Stops

`E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RUN-LOCKED`. Each prints the result block of `refs/return-contract.md`; `E-ITER-ROLE-UNRESOLVED` is the wait above and prints none.
