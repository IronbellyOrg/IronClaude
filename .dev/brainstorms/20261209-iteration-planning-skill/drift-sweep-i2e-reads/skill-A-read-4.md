sha256 of the file the reader was given: 37ea8290124afb2a40e415be57a84291d0585958b3e3fd0435ffdcf3cf6b83ba (SKILL.md); 34b0a64d046624ba3bfea4b13ed50ee544291b5c0593018d5bde0d1bc05b8d27 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-4.md

I found one real disagreement (an omission) in the 19 rows and the matching JSON entries, plus four wording notes. Everything else I checked agrees with the code.

## Disagreements (A and O)

**O1. `E-ITER-OVERWRITE-REFUSED`: which stops mark the run stopped.**
- Text, in both the table row and the JSON entry: "compared when a wave records its start, which is at its first worker or after a rebuild, and at `worker --end-check`; this last stop marks the run stopped".
- Code: `state.check_install` (`state.py:687-705`) writes `state["stopped"]` and then raises. `workers.start_wave` calls it at wave start (`workers.py:256`), and `workers.end_check` calls it at the end check (`workers.py:500`). So an installed-file hash difference found at wave start also marks the run stopped, and later verbs get this code through `state.refuse_if_stopped` (`state.py:716-723`).
- Why it matters: "this last stop" reads as if only the end-check stop does this. The sentence reads as the whole rule (COMPLETE-CLAIMING).
- The other stop, a changed or new run file (`workers.py:522-536`), writes a record line and raises but does not mark the run stopped.

## Notes (N)

- **N1. `E-ITER-OVERWRITE-REFUSED`, "compared when a wave records its start".** At the first wave start of a run nothing is compared. `check_install` returns at once when `state["install"]` is empty (`state.py:689-690`), and `record_install` then sets the baseline (`workers.py:256-263`). The first comparison happens at a later wave start or at the end check. Each wave start also replaces the baseline.
- **N2. `E-ITER-CONFIG-INVALID`, "an empty or non-text `gh` call (`gh.py`)".** Only the read check raises this code (`gh.py:107-108`). The write check raises `E-ITER-REPO-REFUSED` for an empty or non-text call (`gh.py:402-403`). The `E-ITER-REPO-REFUSED` row does not list that case. It is internal only.
- **N3. `E-ITER-REPO-REFUSED`, "any argument that holds `orca`".** The code lowercases the joined arguments and searches that string (`gh.py:122`, `gh.py:407`). The match is case-insensitive and runs over the joined text.
- **N4. `E-ITER-RUN-LOCKED`.** Two raise sites are not named: "the run already has a lock" (`state.py:169`) and "no lock to take over" (`state.py:198`). The first cannot be reached, because the run folder was just created. The second is covered by "the run has no lock".

## What held

Codes, waves, exit codes, effects, and the JSON entry against its table row:
- All 19 JSON entries equal their table rows word for word: code, wave, when, effect and exit (null equals "none").
- Exit codes match the raise sites: 2 for `E-ITER-RUN-NOT-FOUND`, `E-ITER-CONFIG-MISSING`, `E-ITER-CONFIG-INVALID`, `E-ITER-PROJECT-FIELD`, `E-ITER-NO-ITERATION`, `E-ITER-NO-REVIEW-ENGINE`, `E-ITER-RULING-INVALID` and `E-ITER-USAGE`. 3 for `E-ITER-REPO-UNREADABLE` and `E-ITER-GH-READ`. 4 for `E-ITER-GH-AUTH`, `E-ITER-WRITER`, `E-ITER-REPO-REFUSED`, `E-ITER-REPO-RENAMED`, `E-ITER-RUN-LOCKED` and `E-ITER-OVERWRITE-REFUSED`. 5 for `E-ITER-ROLE-UNRESOLVED`. 1 for `E-ITER-SNAPSHOT-COUNT`.
- `E-ITER-NOT-A-PERSON-SESSION`: no driver code raises it. It appears only in `closeout.NO_BLOCK` and in docstrings.

`E-ITER-RUN-NOT-FOUND`:
- No folder, or no `state.json` (`state.py:111-112`).
- No `facts.json` (`iterplan.py:650`).
- `config.lock.json` missing, or not valid JSON or not decodable (`iterplan.py:193-204`). `ConfigError` is not a `ValueError`, so a lock that fails the rules goes to `E-ITER-CONFIG-INVALID`, as the `E-ITER-CONFIG-INVALID` row says.
- `status` swallows both the missing `facts.json` and the unreadable `config.lock.json` (`_status_inputs`, `iterplan.py:2478-2484`).
- Worker start refusals, each checked: not a worker wave (`workers.py:244`), bad id (317), reused id (365), no `--stub` (323), missing stub (335), stub not in the start snapshot (341), first line not exactly `Status: incomplete` (347), reused prompt name (375), path outside the run folder (`_rel`, 287-294).
- `quiet` with a path that is not an existing file (`iterplan.py:515-522`).
- `worker --end-check` makes none of these argument checks, and a wave with no start record gives `E-ITER-WORKER-STALLED` (`workers.py:479-481`).
- `status --stop` without `--run`, or with an existing run, prints the block (`iterplan.py:2513-2524`, `closeout.prints_block`).

`E-ITER-USAGE`:
- No verb or a leading dash (`iterplan.py:365-374`), an unknown verb (375-381), and argparse errors turned into `UsageError` (176-180, 404-405).
- `KeysError` and `TablesError` have no code and `exit_code = 1`, so `_error_result` prints `E-ITER-USAGE` with exit 1 (`iterplan.py:309-317`).
- No block for this code (`closeout.NO_BLOCK`).

`E-ITER-CONFIG-MISSING` and `E-ITER-CONFIG-INVALID`:
- `E-ITER-CONFIG-MISSING` is raised only for a missing file or pointer target (`config.py:108-109`).
- `E-ITER-CONFIG-INVALID` covers: team file changed without `--amend` (`iterplan.py:576-585`); amend changing a key the run cannot take in (`intake.py:654-678`); non-empty `branches` beside an identity file (`branches.py:87-91`); a malformed identity file (`branches.py:57-68`); a bad branch role (`branches.py:85-86`); and the lock failing the rules in `Ctx.config`.
- The identity-file cases apply only to in-scope repositories (`intake.needed_roles`, `intake.py:476-479`).

`E-ITER-GH-AUTH` and `E-ITER-WRITER`:
- `E-ITER-GH-AUTH` fires for any failure of `gh auth status`: not signed in, `gh` missing (rc 127), or timed out (rc 124). No scope is checked (`gh.py:353-358`, `intake.py:53-59`).
- `E-ITER-WRITER`: the login is compared case-insensitively (`intake.py:62-69`). The Approved guard checks the login and then the writer's role (`gh.py:667-672`).
- Inside a row the guard refusal is journaled `failed` (`apply.py:509-513`, `apply.py:519-524`), and the verb exits 1 with `E-ITER-WRITE-FAILED` (`apply.py:1037-1049`). `read_writer` checks only the login, so the approver case never stops the verb.

`E-ITER-REPO-REFUSED`:
- Every listed refusal exists in `gh.py:105-285` or `gh.py:392-474` and `gh.py:542-612`: method or `--input`, field flags outside GraphQL, GraphQL mutation, item edit for another Project, label and Approved body checks, repo not configured, missing or doubled `--repo`, Project call without org and number, placeholder, URL, host, `orca`, input file not directly in `tmp/`, and an Approved write not made by `set_approved`.
- Owner is not the configured org (case-insensitive) and fork parent (`intake.py:95-101`, `intake.py:131-138`).
- Project differs from the one intake recorded, at wave 11 (`apply.py:948-957`).

`E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`:
- The order is unreadable, then owner (`E-ITER-REPO-REFUSED`), then name (case-insensitive), then node id (`intake.py:86-115`).

`E-ITER-PROJECT-FIELD` and `E-ITER-NO-ITERATION`:
- `E-ITER-PROJECT-FIELD` fires for an unresolved Project and a missing or non-iteration field (`intake.py:152-193`). It is also reached at wave 11 through `apply.project_of`. A missing Status, Pipeline or Approved name only adds `problems`, which makes a watched repository not watcher-ready (`intake.py:239-283`, `intake.py:512-517`).
- `E-ITER-NO-ITERATION` has two raise sites (`intake.py:215`, `intake.py:221`).

`E-ITER-ROLE-UNRESOLVED`:
- Needed roles are `daily` for each in-scope repository, plus the handoff `pr_role` and `read_role` for the handoff home (`intake.py:355-363`).
- The order is identity entry, then `branches` map only when there is no identity file, then ruling (`branches.py:92-112`). Result is a wait with exit 5.

`E-ITER-NO-REVIEW-ENGINE`:
- `superclaude --version` failing, the command missing, or `review --help` failing or lacking `merge`, `ledger` or `fixcheck` (`intake.py:287-325`, `vocabulary.json:458-472`).

`E-ITER-RUN-LOCKED`:
- Another session holds the lock, no lock, or the run folder name already exists (`state.py:130`, `state.py:183-191`).
- `status` takes no lock. `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).

`E-ITER-GH-READ`:
- Three tries (`gh.py:24`, `gh.py:311-315`).
- Reads recorded as `unknown` instead: people access (`intake.py:437-438`), approver list files (`intake.py:395-396`, `intake.py:407`), blocked-by list (`snapshot.py:125-134`), trigger label time (`live.py:188-198`).
- A failed approver folder listing stops the run (`intake.py:374-376`).
- A wave 0 repository read becomes `E-ITER-REPO-UNREADABLE`, and a failed `gh auth status` becomes `E-ITER-GH-AUTH`.
- A missing Date header is raised only from `read_with_date`, which is used only inside the row `_context` (`gh.py:382`, `apply.py:572-580`).
- A second page of board field values raises `E-ITER-GH-READ` with exit 3 (`snapshot.py:185-192`). `pull` and `live` return exit 1 (`iterplan.py:685-694`, `iterplan.py:1748-1756`). `status` writes it into its report (`closeout.py:392-401`). `apply` journals it inside a row (`apply.py:398-402`) and stops with exit 3 outside a row.
- During `resume` a failed read is skipped (`apply.py:662-663`).

`E-ITER-RULING-INVALID`:
- Exit 2 by default and exit 4 for a missing approver quote (`rulings.py:250-259`).

`E-ITER-SNAPSHOT-COUNT`:
- Second count differs, or board items differ from the total, both after one re-pull (`snapshot.py:230-256`).
- A verb that needs the snapshot finds none: `carryover`, `ongoing`, `prepare` and `live` (`iterplan.py:716`, `iterplan.py:747`, `iterplan.py:927`, `iterplan.py:1731`).
- `carryover` finds the board incomplete (`iterplan.py:718`), and `ongoing` row count differs (`iterplan.py:758`).
- `status` swallows it in `live_text`.

`E-ITER-OVERWRITE-REFUSED` (the parts that agree):
- Stub overwrite without `--rebuild` (`state.py:650-659`) and foreign or new run files at the end check (`workers.py:510-536`).
- Hashed items: `scripts/`, `data/`, `templates/`, agent copy, guard, config (`state.py:663-678`).
- The end check also runs the compare.
- A later verb that holds the lock of a stopped run gets this code (`state.hold` calls `refuse_if_stopped`).
- `worker --take-over` gets it whoever holds the lock (`iterplan.py:394-396`). `status` does not.

## Not verified

- The claim in the `E-ITER-NOT-A-PERSON-SESSION` row that "the command file stops the session". It is about a command file, not code.
- The claim that a test compares the table and the JSON in both directions. `tests/` was out of scope. I compared the two by hand.
- `brief.py`, `qa.py`, `review.py`, `readycheck.py`, `writeplan.py` and similar files. I grepped them for these 19 codes and found no raise sites, so I did not read them in full.
- `cli/review/ledger.py`. It does not appear in the rows.
- `E-ITER-REPO-REFUSED`: that the wrapper is the only place a write could slip through. I checked each listed refusal but did not search for writes that bypass `Gh`.

Files read:
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/error-codes.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/data/vocabulary.json`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/state.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/gh.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/config.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/branches.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workers.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/closeout.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/rulings.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/apply.py`
- `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py` (lines 150-260)

I did not read the `iterplan.py` section between lines 1598 and 1704. I grepped the whole `scripts` tree for these 19 codes and found no raise site there.

Ponytail note: I skipped a full read of `qa.py`, `review.py` and `brief.py`, and the one real disagreement is O1.
