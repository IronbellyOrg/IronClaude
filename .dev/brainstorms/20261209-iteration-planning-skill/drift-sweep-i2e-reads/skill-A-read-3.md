sha256 of the file the reader was given: 8fd0527ec11e54db5a6b67b1960c54c2f7d3fee7c5bfbb73f5b59fd56777bca0 (SKILL.md); 2f1630f3c1cd8e5175fcbb1402bc5b47ef118d28dd83118a9eae45a9d013068c (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-3.md

I found no place where the text states something the code contradicts (no A items). I found two places where the text reads as a full list but the code has more (O), and some wording-only points (N). Line numbers for the text are in `SKILL.md` (rows at lines 129-147). All code paths are under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`.

## Disagreements

**O1. E-ITER-REPO-REFUSED, COMPLETE-CLAIMING** (`SKILL.md:136`, same words in `data/error-codes.json:55`)
- Text: "the `{owner}/{repo}` placeholder".
- Code: `scripts/lib/gh.py:38` defines the placeholder as `\{owner\}|\{repo\}|:owner|:repo`. `gh.py:110` applies it to the joined arguments of every read, and `gh.py:405` applies it to every write.
- Wrong: the code refuses a lone `{owner}`, a lone `{repo}`, and the colon forms `:owner` and `:repo`. It refuses any argument that contains one of those substrings. The text names one combined form and reads as the whole rule.

**O2. E-ITER-GH-READ, COMPLETE-CLAIMING** (`SKILL.md:144`, `data/error-codes.json:111`)
- Text: after "unless the caller changes it:" it lists three caller overrides. They are the wave 0 repository read becoming `E-ITER-REPO-UNREADABLE`, `status` writing the failure into its report, and a failed `apply` row being journaled `failed`. This reads as the full list.
- Code, first missing case: a failed `gh auth status` is not `E-ITER-GH-READ`. `scripts/lib/gh.py:353-358` (`auth_status`) swallows the `GhError`, and `scripts/lib/intake.py:53-59` raises `E-ITER-GH-AUTH` with exit 4. This is documented only in the GH-AUTH row.
- Code, second missing case: `Applier.resume` (`scripts/lib/apply.py:655-663`) catches `GhError` and `SnapshotError`, then `continue`s without journaling anything. The row is retried later in its order. The text's "inside an `apply` row it is journaled `failed`" does not cover this, because `resume` runs before the rows.

## Notes (wording only)

- **N1. E-ITER-CONFIG-INVALID**, "the team file changed since the run was made". `scripts/iterplan.py:576-580` compares the team file's hash with `config.lock.json`, and `--amend` replaces that file (`scripts/lib/intake.py:703`). The real condition is "differs from the run's saved copy". The action is the same: rerun with `--amend`.
- **N2. E-ITER-GH-AUTH**. The text "(no token scope is checked)" is correct for the behaviour. The code's own message at `intake.py:57` says "or lacks a scope this skill needs", which the code never checks. This is a code message, not a text defect.
- **N3. E-ITER-REPO-REFUSED**, "a URL". Only reads refuse `://` (`gh.py:116`). The closed `project item-add` write must carry a `https://github.com/...` URL (`gh.py:441-446`).
- **N4. E-ITER-NO-REVIEW-ENGINE**, "is not available". The code checks that `superclaude review --help` exits 0 and that the words `merge`, `ledger` and `fixcheck` appear in its output (`intake.py:314-321`). A missing executable and a 60-second timeout both fall under "does not run" (`intake.py:289-305`).
- **N5. E-ITER-RULING-INVALID**, "4 when the approver quote is missing". The "4" is an exit code sitting in the When column. The code does it at `scripts/lib/rulings.py:254` and `rulings.py:257-258`. It also covers approver-or-cited kinds recorded as the approver's.
- **N6. E-ITER-OVERWRITE-REFUSED**, "or after a rebuild". The wave's start record is dropped by `reset_wave` whenever a worker row for that wave exists (`iterplan.py:944`, `1130`, `1282`). `check_overwrite` already refuses started or filled stubs without `--rebuild`. The two agree in practice.

## What held

- **JSON against SKILL.md.** Every When, Wave, Effect and Exit cell of the 19 rows matches the matching `error-codes.json` entry word for word. `none` in SKILL.md corresponds to `null` in the JSON (`closeout.py:63-66` reads it that way).
- **E-ITER-NOT-A-PERSON-SESSION.** No driver code raises it. It appears only in `closeout.NO_BLOCK` (`closeout.py:42`). It prints no block.
- **E-ITER-RUN-NOT-FOUND.**
  - All raise sites are in the text:
    - `state.py:61`, `state.py:66` and `state.py:112`.
    - `iterplan.py:195`, `iterplan.py:203`, `iterplan.py:519` and `iterplan.py:651`.
    - `workers.py:246`, `workers.py:293` and `workers.py:319-378`.
  - The listed worker-argument refusals are the actual ones.
  - `worker --end-check` makes none of these checks. A wave with no start record gives `E-ITER-WORKER-STALLED` (`workers.py:481`).
  - `status` swallows the missing `facts.json` and unreadable `config.lock.json` cases (`iterplan.py:2478-2484`).
  - `status --stop` prints the block without `--run` or with an existing run (`iterplan.py:2513-2534`, `closeout.prints_block`).
- **E-ITER-USAGE.** The cases are these: no verb or a leading dash (`iterplan.py:365-374`), an unknown verb (`iterplan.py:375-381`), `UsageError` (`iterplan.py:404-405`), and `KeysError` and `TablesError` falling back to this code with exit 1 (`iterplan.py:310-314`, `keys.py:21`, `tables.py:23`).
- **E-ITER-CONFIG-MISSING.** The wave, exit and condition match `config.py:108-109`.
- **E-ITER-CONFIG-INVALID.**
  - All raise sites are in the text:
    - `config._bad` (`config.py:101-102`).
    - `intake.py:581-585` and `intake.py:662-675`.
    - `branches.py:66`, `branches.py:86` and `branches.py:89`.
    - `gh.py:108`.
  - Both identity-file cases apply only to in-scope repositories (`intake.py:479-480`, `intake.py:485`).
  - The two internal guards are unreachable with user input.
  - `Ctx.config` lets `ConfigError` pass, so a saved copy that fails the rules gives this code (`iterplan.py:190-204`).
- **E-ITER-WRITER.**
  - Wave 0: the login is checked at `intake.py:62-70`.
  - Wave 11: `check_approved` makes the same check as a verb stop before any row (`apply.py:86`).
  - Inside a row: `approved_refusals` (`gh.py:667-672`) is journaled `failed` (`apply.py:510-513`, `apply.py:519-524`), and the verb exits 1 with `E-ITER-WRITE-FAILED` (`apply.py:1037-1049`).
  - Config validation forces the writer to be the approver (`config.py:371-372`), so the approver case can only be journaled.
- **E-ITER-REPO-REFUSED.**
  - Every refusal the text lists exists in `gh.py:105-285`, `gh.py:392-474` and `gh.py:542-611`.
  - The two extra cases are real: owner and fork parent (`intake.py:95-101`, `intake.py:131-138`), and the Project id (`apply.py:948-957`).
- **E-ITER-REPO-UNREADABLE.** Wave 0, exit 3, matches `intake.py:88-94`.
- **E-ITER-REPO-RENAMED.** The owner check comes first (`intake.py:95-101`). The name check is case-insensitive (`intake.py:102-108`). The node id check needs a recorded id (`intake.py:109-115`).
- **E-ITER-PROJECT-FIELD.** Raised at `intake.py:153` and `intake.py:186-193`. Wave 11 reaches it through `project_of` (`apply.py:950`). A missing Status, Pipeline or Approved name only goes into `problems` (`intake.py:239-283`).
- **E-ITER-NO-ITERATION.** Two causes, wave 0, exit 2 (`intake.py:215-222`).
- **E-ITER-ROLE-UNRESOLVED.**
  - `daily` is the only in-scope role (`vocabulary.json`). The handoff roles are added for the handoff home only (`intake.py:355-363`).
  - The config `branches` map counts only without an identity file (`branches.py:92-100`).
  - The ruling must be of kind `branch-role` (`branches.py:101-112`).
  - It returns a wait with exit 5 (`iterplan.py:631-639`).
- **E-ITER-NO-REVIEW-ENGINE.** Command and subcommands match `vocabulary.json`, and the exits are 2 (`intake.py:287-325`).
- **E-ITER-RUN-LOCKED.**
  - Raised at `state.py:130-131`, `state.py:169`, `state.py:183-191`, `state.py:198` and `closeout.py:463-475`.
  - `status` has `needs_run=False` (`iterplan.py:2551`).
  - `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:466-470`).
- **E-ITER-GH-READ.**
  - Three tries, exit 3 (`gh.py:24`, `gh.py:294-315`).
  - The places that turn a failed read into `unknown` are exactly those listed: people access (`intake.py:437-438`), approver list files (`intake.py:395-396`), blocked-by (`snapshot.py:132-133`) and trigger label time (`live.py:197-198`).
  - The approver folder listing is not caught (`intake.py:374-386`).
  - The Date-header case is raised at `gh.py:382`, only reachable from `_clock_after` inside a row.
  - The board-spill case is at `snapshot.py:185-192`. `pull` and `live` print it with exit 1 (`iterplan.py:685-694`, `iterplan.py:1750-1756`). `status` writes it into the report (`closeout.py:392-401`). `apply` journals it in a row and exits 3 outside a row (`apply.py:395-402`, `apply.py:1079`, `apply.py:998`).
- **E-ITER-RULING-INVALID.** Exit 2 by default, 4 for a missing approver quote (`rulings.py:53-58`, `rulings.py:250-259`).
- **E-ITER-SNAPSHOT-COUNT.**
  - The second count and the board total are checked after one re-pull (`snapshot.py:230-256`).
  - `_no_snapshot` is used by `carryover`, `ongoing`, `prepare` and `live` (`iterplan.py:717`, `iterplan.py:748`, `iterplan.py:928`, `iterplan.py:1732`).
  - The incomplete-board check is at `iterplan.py:718-727` and the row-count check at `iterplan.py:758-768`.
  - `status` catches the error in `live_text` (`closeout.py:392-401`).
- **E-ITER-OVERWRITE-REFUSED.**
  - The hashed set is exactly the scripts, data, templates, agent, guard and team file (`state.py:663-678`).
  - It is compared at wave start (`workers.py:256-263`) and at end-check (`workers.py:499-509`).
  - `check_install` marks the run stopped (`state.py:696-705`).
  - A stopped run refuses any verb that holds the lock (`state.py:192`, `state.py:716-723`).
  - `worker --take-over` skips the lock but still checks the stop (`iterplan.py:394-396`).
  - `status` does not check it.
  - Foreign file changes at end-check use the same code (`workers.py:522-536`).
  - The `--rebuild` refusal is at `state.py:650-659`.

## Not verified

- Real `gh` behaviour, for example whether a missing Project surfaces as `E-ITER-PROJECT-FIELD` or as `E-ITER-GH-READ` (when `gh api graphql` exits non-zero).
- The command file's own stop for `E-ITER-NOT-A-PERSON-SESSION`.
- The real output of `superclaude review --help`.
- Parts of `iterplan.py` that I did not read: lines 1860-2355 (`prepare qa`, `check qa`, `brief`, `ruling approve`).
- Some library files I did not read in full: `brief.py`, `qa.py`, `review.py`, `cards.py`, `links.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `readycheck.py`, `writeplan.py`, `render.py`, `themes.py`, `assignment.py`, `journal.py`, `planrecord.py` and `cli/review/ledger.py`. For my 19 codes I relied on a search of every raise site across `scripts/lib`.
- The Grep tool skipped `scripts/lib/` until I passed that folder explicitly, so the site list comes from that second search.
