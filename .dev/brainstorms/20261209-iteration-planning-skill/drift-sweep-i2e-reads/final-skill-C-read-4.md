sha256 of the file the reader was given: SKILL.md 0526e8c8bd0832684ba21ce7c3b08c28c025dc4d456680d30ae531cbc6870fe8; error-codes.json 0e4a7dc99e676334f76295aac4a818ac89e9bc89071cde20142dad5167d537ab
reader prompt: ./artifacts/reader-prompts/final-skill-C-read-4.md

| Status | Result |
|---|---|
| DONE | Read the whole of SKILL.md outside the 38 error rows against the code it names. Found no A or O disagreement. Four wording notes (N). |
| NEXT | None from me. |

## Disagreements (A and O)

None. Every sentence, bullet and table row in the region that I could tie to code matched it.

## Notes (N, wording only)

1. **"Five actors", line 15.** The text counts "the `iterplan-worker` agents ... (a card, a theme grouping, a link report or a review report)" and then "one fresh reviewer" as separate actors.
   - In the code the reviewer is a worker. `_qa_round` registers it with `workers.register_worker` (`iterplan.py:1966-1975`).
   - `qa.py:1-8` says a round "has one fresh reviewer".
   - `review.py:3-6` says the session runs `superclaude review merge` and the other engine calls through Bash.
   - So the review report is written by a worker, and I found no separate reviewer agent in the code.

2. **"a card", line 15, and "Run every step as `... <verb> --run <run dir> --session <id>`", line 44.**
   - One worker fills one `cards/batch-NN.md` stub holding up to `card_batch_size` (14) cards (`iterplan.py:941-1024`, `thresholds.json`). It does not fill one card.
   - `intake` for a new run takes no `--run` (`iterplan.py:643`, `needs_run=False`). `status --stop <code>` may leave `--run` out (`iterplan.py:2513-2524`). `--session` is optional (`iterplan.py:240-242`). The Inputs table itself shows `intake` without `--run`.

3. **Line 175, "one a repeat `apply --approved` found already set holds `already-correct`".**
   - An `approved` row becomes `already-correct` only when the journal already holds that row as `verified` and the value is still the configured option (`apply.py:477-481`).
   - An issue found already approved on a run's first attempt is journaled `drift` (`apply.py:489-499`).
   - A later repeat also gives `drift`, because the prior state is `already-correct` (`apply.py:489-499`). The text states that part correctly.

4. **Line 36, the parenthetical after "a `status` call that does not end ok".** It names three cases: a refused `--final`, a saved team file that fails its rules, and a `--stop` for a wait code or a code with no block.
   - Other not-ok `status` calls also print no `dir=`, for example an unknown run folder (`state.py:109-112`) or a missing `--run` (`iterplan.py:2513-2517`).
   - The sentence's own condition ("does not end ok") covers them, so nothing a reader would act on changes.

## What held

**Opening, Inputs and Terms**
- The five command forms and their first driver calls match `_intake_args`, `_status`, `_worker` and `_pull_args` (`iterplan.py`).
  - Result line: `wave=` and `next=` are in the `status` kv (`iterplan.py:2538-2547`).
  - Report: `status/<stamp>.md` carries "Resume at wave N" (`closeout.py:408-422`).
  - Take-over with no `HOME`: `take_over` moves the lock first, then `abandon_started` calls `pointer_dir`, which raises `E-ITER-WORKER-STALLED` (`iterplan.py:839-841`, `state.py:195-201`, `workers.py:51-57, 599-616`).
  - Take-over also restores stubs from the wave backup.
- `DEFAULT_RUN_ROOT` and the default `run_root` match (`config.py:21`, `config.py:528`).
- `dir=` and `run=`:
  - `dir=` comes from `kv.setdefault("dir", ...)` for any opened run (`iterplan.py:411-415`).
  - `intake --run` sets `res.run` only after `gather` (`iterplan.py:596-612`, `iterplan.py:608`).
  - A refused `--final` raises before `run` is set (`iterplan.py:2525-2527`, `closeout.py:463-475`).
  - Wait codes and no-block codes return before `open_run` (`iterplan.py:2503-2512`).
  - `ConfigError` is not a `ValueError`, so it escapes `Ctx.config` and `_status_inputs` and stops `status` with `E-ITER-CONFIG-INVALID` and no `dir=` (`config.py:90`, `iterplan.py:199-204`, `iterplan.py:2478-2485`).
  - The five unregistered verbs are exactly `ALL_VERBS` minus the registered ones. They print only `message=` (`iterplan.py:74-108`, `iterplan.py:320-338`).
  - The not-built forms print `message=` first, then `run=` and `dir=` (`iterplan.py:672-677`, `iterplan.py:1237-1243`, `iterplan.py:1876-1879`, `iterplan.py:2013-2016`).
  - `fmt_value` quotes a space, `"` or `=` (`iterplan.py:208-212`).
- `apply --approved` `run=`:
  - It is the count `got["run"]` once rows are reached, and the run name on the dry run and on refusals (`iterplan.py:2394-2401`).
  - A refused call such as the `GhError` from `project_of` falls to `kv.setdefault`.
- `--session` fallback order matches (`iterplan.py:240-242`).
- `<checkout>` matches `preflight` (`workers.py:131-213`):
  - A project copy must be byte-identical to the user copy or to `src/superclaude/agents/...`, else the wave stops.
  - The guard path is `~/.claude/hooks/...`.
  - `--root` defaults to `.`.
- The worker guard does refuse a `~` path (`iterplan-worker-guard.sh:197-199`).

**Rules**
- Exit codes, the `ITERPLAN` line shape, the `DECISION NEEDED` line and the result block position match `emit` (`iterplan.py:221-227`). `ruling list` writes its rows before the line (`iterplan.py:494-503`).
- Replacement worker rules:
  - End-check path: `failed_jobs_stall` and the "already replaced" refusal in `register_worker` give `E-ITER-WORKER-STALLED` exit 4 (`workers.py:589-596`, `workers.py:371-374`).
  - Review path: `check qa` stalls when two or more worker ids have ever held the stub, in any state (`iterplan.py:2055-2060`, `workers.py:636-642`).
  - A second `prepare qa` creates a second id (`iterplan.py:1942-1943`). Neither path sets `stopped`.
  - Worker waves are `(2, 3, 4, 9)` (`workers.py:23`).
- Prompt path `prompts/<worker id>.md` matches (`iterplan.py:1000`, `iterplan.py:1144`, `iterplan.py:1346`, `iterplan.py:1944`).
- Stubs:
  - All five class A templates start `Status: incomplete`, and the whole-built ones carry no Status line (grep of `templates/`).
  - Flips happen only in `check cards`, `check buckets`, `check links` and `check qa`.
  - `status --final` flips `record.md` (`closeout.py:478-490`).
- `ruling approve` refusals match `_approve` (`iterplan.py:2242-2352`) and `parse_line` (`brief.py:454-520`):
  - Refusal checks: approver id, relay name, `--relayed-by` on the chat channel, ISO `--at` with `Z` mapped to `+00:00`, exact line, run name, and plan code.
  - `E-ITER-LIVE-STALE` is the same `stale_reason`/`plan_stale` pair `brief` uses. Its causes match `live.py:349-355, 416-428` and `qa.py:62-81`.
  - Accepted findings, review blocking, the review-state test with "names every open Decision row", and the brief check also match.
- The naive `--at` crash is real. `check_approved` compares the aware newest live read with a naive approval time (`apply.py:41-42, 73-84`), a `TypeError` that no handler catches (`iterplan.py:2392`, `iterplan.py:404-407`).
- Approval writes only `approvals.tsv`.
- Overwrite rule:
  - `Backlog` counts as not set only for Status (`writeplan.py:409`).
  - Iteration overwrite only for a `move` ruling (`writeplan.py:483-521`).
  - Assignee removal only for an `assignee-remove` ruling (`writeplan.py:277-300`).
  - No other piece is written over a set value.
- Pointer folder is `~/.local/state/superclaude/iteration-plan/pointers` (`workers.py:60-68`). The run root is created in `create_run` (`state.py:123-124`).
- `publish_skill` and `clickup_skill` have loader defaults (`config.py:535-547`). I found no person, repository or branch names in the skill folder (grep).
- Resume bullet matches `state.py`:
  - Receipts carry a wave only for verbs registered with a wave (`iterplan.py:291`).
  - Waves 8 and 12 end by their record line, wave 9 by `ledger_gate`, wave 13 by record and `result.md` (`state.py:842-924`).
  - `release_lock` is called by `status --final`.
  - `hold` refuses a run with no lock.

**Files table**
- All 29 `scripts/lib/*.py` files, 16 refs, 6 data files and 19 templates on disk are named in the table, with no extras and nothing missing (folder listing).
- The 38 codes in `error-codes.json` are all present.
- `qa-reads.json` has live reads per target. `release-pieces.json` holds the release vocabularies.
- `apply-journal.tsv` is written only through `journal.append`; the only other hits are readers and the `writes=` declaration (grep).
- `ready-check` reads through `ReadOnly`.
- The five wave 11 files have exactly the writers named (`apply.py:231-271`, `apply.py:918-945`).
- `team.example.json` fails config validation on its placeholders and `project_number 0` (`config.py:47-48`, `config.py:234`).

**Waves table, wave note and the four waits**
- Wave 0:
  - The gather steps and the branch-role wait (explanation line per role, then one `DECISION NEEDED` line) match `intake.gather` and `wait_text` (`intake.py:454-592`).
  - A wait receipt has no wave, so wave 0 does not end on a wait.
- Wave 1:
  - Matches the `ends_1` files and receipt test.
  - The second live count and the board total check match `snapshot.py:223-254`, and `count_agrees` matches.
- Wave 3: the rule list matches `themes.check_text` (`themes.py:205-305`). The size limit is `link_slice_size`, and only order kinds are followed for cycles.
- Wave 4, 5, 6, 7, 9, 10, 11 and 13 `Ends when` cells match `ends_4` to `ends_13` (`state.py:792-924`).
  - Wave 5 and wave 6 match `selection.check` and `assignment.assign` (`selection.py:263-279`, `iterplan.py:1549-1560`).
  - Wave 9 matches `review.loop_state` and `qa.loop_hash` (`review.py:294-326`, `qa.py:89-99`).
  - Wave 11: only a receipt with `wave=11` and an `approval` extra counts, so a refused call (exit 4, no wave) is skipped. A strict mtime comparison (`<=` fails) applies only when a journal exists (`state.py:907-913`).
- Gates: no code defines `G4`; only the docstrings at `iterplan.py:1656` (G8) and `review.py:324` (G5, G10) mention a label.
- Review-cap wait text matches `qa.check_cap` and `review.refuse_while_blocking` (`qa.py:120-140`, `review.py:399-411`). The default cap is 3 (`cli/review/ledger.py:63, 122`).
- The brief wait names the exact line (`iterplan.py:2203`).
- Waves 8 and 12 have an unbuilt record line. A run with unbuilt waves and no stop reports `partial` (`closeout.py:250-257, 260-261`).

**Return contract and Will Do / Will Not Do**
- Return contract:
  - The nine keys and their order match `BLOCK_KEYS`, and the root key `iteration_plan_return` matches `templates/build/result.md`.
  - The outcome set matches `OUTCOMES`.
  - `NO_BLOCK` and `WAIT_CODES` match (the exit-5 codes are `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`).
- Will Do / Will Not Do:
  - The `apply --approved` refusals match `check_approved` and `project_of` (`apply.py:60-95, 948-959`).
  - The `Approved` guard order matches `approved_refusals` (account, writer role, approval, then conditions a to g) (`gh.py:661-755`).
  - The extra refusals for closed, restricted, required-row and already-approved match `Applier._execute` and `Applier._approve` (`apply.py:404-558`).
  - `ready-check` judges only rows journaled `verified`; `already-correct` and `drift` go to "left to a person" (`readycheck.py:344-357`).

## Not verified, and not read

- The error table rows (out of region).
- Whether the file-table test ignores `scripts/__pycache__/*.pyc` and `scripts/lib/__pycache__/*.pyc`. They are on disk and not named in the table. I did not open tests, as instructed.
- `data/tsv-schemas.json`, `agents/iterplan-worker.md` (including the "no `model` parameter" claim), and every `refs/*.md`.
- Only parts of these were read, for the claims above: `snapshot.py`, `selection.py`, `assignment.py`, `live.py` (only `_digest` and `stale_reason`), `brief.py` (only `approval_line` and `parse_line`), `rulings.py`, `links.py` (only symbol locations).
- I did not read `cards.py` (only the `@@` marker lines), `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py` or `keys.py`.
- I did not exhaustively grep the raise sites of every error code, since the error rows are outside the region. I confirmed raise sites only for the codes the region sentences name. `E-ITER-NOT-A-PERSON-SESSION` has no driver raise site, matching the text.

Absolute paths: the text is `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/skills/sc-iteration-plan-protocol/SKILL.md`. The code is under the same skill folder (`scripts/iterplan.py`, `scripts/lib/*.py`, `data/*.json`) plus `/home/coder/workspaces/worktrees/IronClaude/iteration-plan-build-i2/src/superclaude/commands/iteration-plan.md` and `.../src/superclaude/cli/review/ledger.py`.

Skipped: the unread files above. Risk: a mismatch in a sentence that depends only on an unread file would not show up here.
