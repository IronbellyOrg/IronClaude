sha256 of the file the reader was given: 37af83200a67c8246a69aea0ebfbd4a0ca041773a944ce09dbff8f8be1697c32 (SKILL.md); 863613fb1feab8ebd99d457e4e18c3fbb6a9db5f750fb1956f0b862d046f455e (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-A-read-5.md

I found one disagreement and a few wording-only notes. The JSON entries match the SKILL.md rows word for word on the 19 codes.

## Disagreements (A and O)

**A-1. The `E-ITER-GH-READ` row says two kinds of failed read never stop the run, but each has a read that does.**

The text, in the `When` cell of `E-ITER-GH-READ` (SKILL.md line 144, JSON `E-ITER-GH-READ.when`): "(the reads of people access, approver list files, the blocked-by list and the trigger label time are recorded as `unknown` instead and do not stop the run)". It reads as the whole rule, so it is COMPLETE-CLAIMING. It holds for the reads it was written about but not for two others.

- **People access:**
  - Intake does turn a failed read into `unknown`: `intake.py:437-438`, where `people_access` catches `GhError` and sets `got = "unknown"`.
  - The access read inside `prepare qa --target plan` has no such handling. `qa.py:488-492` calls `api_json_optional(.../collaborators/{login}/permission)` with no try block.
  - `_qa_round` and `_prepare_qa` (`iterplan.py:1884`, `1896-1996`) only catch `QaRefused`.
  - So after three failed tries the error goes to `_main` (`iterplan.py:406`) and the verb stops with `E-ITER-GH-READ`, exit 3.
- **Trigger label time:**
  - `live.trigger_time` does return `"unknown"` on failure (`live.py:197-198`), and `apply` and `live` use it.
  - `ready-check` does not use it. It reads the label events itself with `g.api_json(.../events?per_page=100, paginate=True)` (`readycheck.py:227-230`).
  - Nothing in `read_story` or `check` (`readycheck.py:219-387`) or in `_ready_check` (`iterplan.py:2416-2445`) catches `GhError`.
  - So a failed events read stops `ready-check` with `E-ITER-GH-READ`, exit 3.
- **What a reader would get wrong:** someone relying on the sentence would expect `unknown` and a run that continues from `prepare qa` and `ready-check`. They would get a stop instead.
- **Grade:** Medium. I found no later step that depends on the sentence, so I'd tag it consumer-unknown.

I found no O items. Where a row lists causes as the whole rule, I grepped every raise site of the code and found no cause the row leaves out.

## Notes (N)

- **N-1.** `E-ITER-REPO-REFUSED`, "any argument that holds `orca`": the code lowercases the joined arguments before testing (`gh.py:122` for reads, `gh.py:407` for writes). The match is case-insensitive and runs across the joined arguments. No condition a reader acts on changes.
- **N-2.** `E-ITER-SNAPSHOT-COUNT`, "a verb that needs the snapshot (`carryover`, `ongoing`, `prepare`, `live`) finds none": the exact tests differ by verb.
  - `carryover` tests for no snapshot or a missing `board.tsv` (`iterplan.py:716`).
  - `prepare` tests for no snapshot or a missing `keys.tsv` (`iterplan.py:927`).
  - `live` tests only for a missing `keys.tsv` (`iterplan.py:1731`).
- **N-3.** `E-ITER-NO-REVIEW-ENGINE`: the code also fails when `superclaude review --help` returns non-zero (`intake.py:316`). The row's "`superclaude --version` does not run" also covers the command being missing from PATH (`intake.py:289-295`). Both are inside the row's meaning.
- **N-4.** `E-ITER-GH-AUTH`: the row says no token scope is checked, and the logic agrees (only the return code is tested, `gh.py:353-358`). The code's own message, though, says "or lacks a scope this skill needs" (`intake.py:57`). That is a code-side wording issue, not a text error.
- **N-5.** `E-ITER-GH-AUTH`: `gh auth status` goes through the three-try read (`gh.py:288-315`), so "fails" means failed three times. This changes nothing a reader acts on.

## What held (compared and found equal)

- **JSON against SKILL.md:** all 19 codes match in the wave, when, effect and exit cells. The exit for `E-ITER-NOT-A-PERSON-SESSION` is `none` in the table and `null` in the JSON.
- **`E-ITER-NOT-A-PERSON-SESSION`:**
  - No driver code raises it. The only references are `NO_BLOCK` and a docstring in `closeout.py:4,42`.
  - "No result block" holds (`closeout.py:70-72`).
- **`E-ITER-RUN-NOT-FOUND`:**
  - Each listed cause is a raise site with exit 2:
    - `state.py:112`: no folder or no `state.json`.
    - `iterplan.py:651`: no `facts.json`.
    - `iterplan.py:195,203`: no readable `config.lock.json`.
    - `workers.py:246`: not a worker wave.
    - `workers.py:318,366`: bad or reused id.
    - `workers.py:324`: no `--stub`.
    - `workers.py:336`: missing stub.
    - `workers.py:341`: stub written after the wave started.
    - `workers.py:349`: first line is not exactly `Status: incomplete`.
    - `workers.py:377`: prompt name already used for the same stubs.
    - `workers.py:293`, `state.py:61,66`: path outside the run folder.
    - `iterplan.py:519`: `quiet` path that is not a file.
  - `status` swallows the `facts.json` and `config.lock.json` errors (`iterplan.py:2483-2484`).
  - `worker --end-check` has no wave-number check, and a wave with no start record gives `E-ITER-WORKER-STALLED` (`workers.py:480-481`).
  - `status --stop` without `--run`, or with an existing run, prints the block (`iterplan.py:2513-2524`, `2525-2548`).
- **`E-ITER-USAGE`:**
  - It covers no verb or a leading dash (`iterplan.py:233,365-374`), an unknown verb (`iterplan.py:375-381`), and a missing or unknown flag or bad flag value (`iterplan.py:176-180,404-405`).
  - A key or table refusal gets this code with exit 1 because `KeysError` and `TablesError` have no `code` and set `exit_code = 1` (`keys.py:16-22`, `tables.py:20-24`, `iterplan.py:310`).
- **`E-ITER-CONFIG-MISSING`:** only the two causes the row names (`config.py:108-109`).
- **`E-ITER-CONFIG-INVALID`:**
  - Team-file rule failures (`config.py:101-102`).
  - The sha mismatch without `--amend` (`iterplan.py:576-585`).
  - Refused amend keys and repository changes (`intake.py:655-676`).
  - `branches` beside an identity file, and a malformed identity file (`branches.py:57-91`), both only for in-scope repositories (`intake.py:478-493`).
  - A bad saved `config.lock.json` is `E-ITER-CONFIG-INVALID`, because `ConfigError` is not a `ValueError` and so is not caught at `iterplan.py:201`.
  - The two internal guards are at `gh.py:107-108` and `branches.py:85-86`.
  - Branch roles come from config-validated values and a fixed list.
- **`E-ITER-GH-AUTH`:** gh missing, not signed in or timed out all end as a failed read (`gh.py:66-82,353-358`).
- **`E-ITER-WRITER`:**
  - The login check is at `intake.py:62-70`, and `apply` calls it before any row (`apply.py:86`).
  - The writer-person check is at `gh.py:671-672`.
  - Inside a row it is journaled `failed` (`apply.py:510-513`, `apply.py:519-524`) and the verdict is `E-ITER-WRITE-FAILED` with exit 1 (`apply.py:1037-1049`).
  - `approved_refusals` is used only in `apply.py` and `gh.py`, so the approver case is never a verb stop.
- **`E-ITER-REPO-REFUSED`:**
  - Every listed refusal is at `gh.py:105-285` and `gh.py:392-617`.
  - Owner, fork parent and recorded-Project refusals are at `intake.py:96-100,131-138` and `apply.py:948-957`.
  - The "URL in a read" limit is real: only reads test `://` (`gh.py:116`).
  - In a row the refusal is journaled `failed` (`apply.py:396-402`).
- **`E-ITER-REPO-UNREADABLE`, `E-ITER-REPO-RENAMED`:**
  - Unreadable gives exit 3 (`intake.py:89-94`).
  - Renamed gives exit 4, compared case-insensitively.
  - The node-id check applies only when one was recorded.
  - The owner check comes first (`intake.py:95-115`).
- **`E-ITER-PROJECT-FIELD`:** the two raise sites at `intake.py:153,189` are also reached at wave 11 through `project_of` (`apply.py:950`). A missing Status, Pipeline or Approved name only makes a repository not watcher-ready (`intake.py:239-283`, `intake.py:498-521`).
- **`E-ITER-NO-ITERATION`:** both causes (`intake.py:215,221`).
- **`E-ITER-ROLE-UNRESOLVED`:**
  - The role sources match `branches.resolve` (`branches.py:92-112`).
  - The needed roles match `needed_roles` (`intake.py:355-363`).
  - It exits 5 as a wait (`branches.py:43`, `iterplan.py:631-639`).
- **`E-ITER-NO-REVIEW-ENGINE`:** the engine spec is `superclaude`, `--version`, and `review --help` with `merge`, `ledger` and `fixcheck` (`vocabulary.json:458-472`, `intake.py:287-325`).
- **`E-ITER-RUN-LOCKED`:**
  - Another session, no lock, or an existing run folder name (`state.py:131,184,188,198`).
  - `status` takes no lock (`iterplan.py:2551`).
  - `status --final` is refused only when another session holds the lock and the run is not stopped (`closeout.py:463-475`).
- **`E-ITER-GH-READ`:** the unaffected parts hold.
  - Three tries (`gh.py:24,288-315`).
  - A failed listing of the approver folder stops the run (`intake.py:374-376`, not caught in `gather`).
  - Per-file approver reads and the blocked-by read become `unknown` (`intake.py:392-396`, `snapshot.py:125-134`).
  - `E-ITER-REPO-UNREADABLE`, `E-ITER-GH-AUTH`, the `status` behaviour and the apply-row journaling all hold.
  - The `apply` resume path skips failed reads (`apply.py:662-663`).
  - The missing Date header is raised only from `apply`'s `_clock_after` (`gh.py:382`, `apply.py:572-580`).
  - A second page of board field values raises it (`snapshot.py:185-192`). `pull` and `live` return exit 1 (`iterplan.py:685-694`, `1750-1756`), `status` swallows it (`closeout.py:392-401`), and `apply` journals it inside a row and exits 3 outside one.
- **`E-ITER-RULING-INVALID`:** exit 2 by default and exit 4 for the two missing-quote refusals (`rulings.py:250-259`). No other raise site.
- **`E-ITER-SNAPSHOT-COUNT`:**
  - The second live count and the board total, after one re-pull (`snapshot.py:230-256`).
  - `status` writes it into its report and exits 0 (`closeout.py:392-401`).
  - `carryover`'s incomplete board read (`iterplan.py:718-727`) and `ongoing`'s row-count mismatch (`iterplan.py:758-768`).
  - Waves 1, 2 and 10 match the registrations (`iterplan.py:784-786,1110,1783`).
- **`E-ITER-OVERWRITE-REFUSED`:**
  - The file-change check at `end-check` (`workers.py:511-536`).
  - The overwrite check without `--rebuild` (`state.py:650-659`).
  - The installed-hash set: scripts, data, templates, agent, guard and config (`state.py:663-678`).
  - It is checked at the first start of a wave and at `end-check` (`workers.py:254-262,497-509`). A hash failure marks the run stopped (`state.py:687-705`).
  - Later lock-holding verbs and `worker --take-over` get this code (`state.py:192,716-723`, `iterplan.py:394-396`).
  - `status` does not.

## Not verified

- **`E-ITER-NOT-A-PERSON-SESSION`:** that the command file stops a worker-started session. The command files were not in my list.
- **"No verb reaches either guard with user input" (`E-ITER-CONFIG-INVALID`):** I checked the branch-role callers (only `intake.py:486`, with roles from the vocabulary or a validated config) and that `Gh.validate` receives only code-built arguments. I did not read every module end to end.
- **Modules I only searched for error codes, not read in full:** `cards.py`, `links.py`, `themes.py`, `selection.py`, `workmap.py`, `mapcheck.py`, `writeplan.py`, `render.py`, `assignment.py`, `journal.py` and `planrecord.py`. There are no matches for the 19 codes in them except `live.py`, `qa.py` and `review.py`, which are not in my set of 19. `brief.py`, `qa.py` and `review.py` I read only in the parts that touch these rows.
- **`superclaude/cli/review/ledger.py`:** it has no `E-ITER` codes.
- **Real `gh` and `superclaude` behaviour,** such as what counts as a 404 or how `--help` exits.

Files read (all under `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/`):
- `SKILL.md`
- `data/error-codes.json`
- `data/vocabulary.json` (the relevant entries)
- `scripts/iterplan.py`
- `scripts/lib/state.py`
- `scripts/lib/gh.py`
- `scripts/lib/intake.py`
- `scripts/lib/config.py`
- `scripts/lib/branches.py`
- `scripts/lib/snapshot.py`
- `scripts/lib/closeout.py`
- `scripts/lib/workers.py`
- `scripts/lib/apply.py`
- `scripts/lib/rulings.py`
- `scripts/lib/readycheck.py`
- `scripts/lib/live.py`
- `scripts/lib/qa.py`
- `scripts/lib/keys.py`
- `scripts/lib/tables.py`
