sha256 of the file the reader was given: 0d9064ce97763467c9f12f2664fa8ba5f7d302ec72dc444a7394473714f43e57 (SKILL.md); c323d7d7968c709c96b1fee84ae92bc4babfa69e9af3f3d9e69d0bb117a13e28 (data/error-codes.json)
reader prompt: ./artifacts/reader-prompts/skill-C-read-1.md

I found one wrong statement (A), one omission (O), and a few wording-only notes (N). I did not read every named file in full, and the list at the end says which ones I skipped.

## Disagreements

**1. A (low impact: it changes no action a reader takes).**
- Text, in the paragraph after the wave table: "no code reads a label (only docstrings name one: G5 and G10 for the review ledger test, G8 for `check map`)".
- Code: `scripts/lib/brief.py:207` has a docstring that reads `"""The paragraph that must carry any plan with a story on the `watcher` route (DV6, G12)."""`.
- What is wrong: a grep for `\bG<n>\b` over all `scripts/**/*.py` finds three docstrings: `review.py:324` (G5, G10), `iterplan.py:1656` (G8) and `brief.py:207` (G12). "Only" is false because G12 is also named.
- Held: no code reads a label, and no code defines G4.

**2. O (the sentence reads as the whole refusal list).**
- Text, rule on `ruling approve`: "it refuses ... a plan review that has not passed (`E-ITER-REVIEW-STALE`)".
- Code: `iterplan.py:2300-2308` lets a review in state `escalate` (at its cap) go through when it has open Decision rows and every one is named in `accept-findings`. `_brief` at `iterplan.py:2148-2151` has the same carve-out.
- What is wrong: "has not passed" omits the carve-out. The carve-out is stated only in other places: the wave 9 row says "deferred Decision rows count as accepted at the cap", the earlier part of the same sentence mentions `accept-findings`, and the error table covers it.

## Notes (N)

- **Every-step form.** The rule says "Run every step as `... <verb> --run <run dir> --session <id>`".
  - `intake` without `--run` makes the run (`iterplan.py:533-543`, `558-561`, `needs_run=False`).
  - `status --stop <code>` without `--run` is allowed (`iterplan.py:2513-2524`).
  - `quiet` takes a positional file (`iterplan.py:506-508`).
  - The "first driver call of each" table already shows the no-`--run` forms.
- **Status report wave.** The files table puts `templates/build/status.md` under "the result block and the status report (wave 13)". The `status` verb is registered with no wave (`iterplan.py:2551`) and writes a report on every call at any wave (`iterplan.py:2487-2496`).
- **"Every file of the first build".** The folder on disk also holds `scripts/__pycache__/*.pyc` and `scripts/lib/__pycache__/*.pyc`, which the table does not name. `state.tree_hash` ignores them (`state.py:233`). I could not see the test, so I cannot say whether it ignores them too.
- **"Fixes no other skill or command".** The code does fix the `superclaude` review-engine command (`vocabulary.json` `review_engine`) and `gh`. The text names `superclaude review` itself, so it most likely means the publish and ClickUp skills only.
- **Review cap rounds.** "Three rounds" is the default in `qa.py:27` and `qa.py:123`, but the cap read from the ledger (`cap_reviews`) can differ. The ledger writer in `cli/review/ledger.py` was not read.

## What held (compared and found equal)

**Waves and files**
- **Wave table:** the wave list 0-13 and the unbuilt waves 8 and 12 match `vocabulary.json`; the "wave <n> not built in this version" line matches; wave 13 reports `outcome: partial` because of `closeout.escalations`.
- **Wave end checks:** these match `state.ends_0` to `ends_13` (`state.py:775-924`):
  - waves 1-7 and 10;
  - wave 4: `no-pairs` with no slices file, `check links` and `apply links` ok, and the dry-run repeat-safe check;
  - wave 9: the ledger gate, its loop-hash inputs and the `accepted-at-cap` case in `review.py:271-326`;
  - wave 11: strictly newer `ready-check.md`, no journal needed only when every row was taken out, and a refused attempt not counting;
  - wave 13.
- **Files table:**
  - both directions of the folder compare are clean, apart from the `.pyc` note: 16 refs, 29 lib files, 6 data files, 5 class-A templates, 4 prompts, 2 check lists, 6 build templates and `team.example.json`;
  - the wave-11 run files and their writer verbs match;
  - `journal.py` is the only writer of the journal;
  - `readycheck.py` reads GitHub only.

**Driver and exit codes**
- **Verbs and usage:**
  - the unhandled verbs are exactly `prepare place`, `build handoffs`, `check handoffs`, `publish-prep` and `prs`, and they print only `message=`;
  - the not-built forms of built verbs are exactly `pull --refresh`, `pairs --new`, and `prepare qa` / `check qa --target handoffs|refresh`, and they print `run=` and `dir=` after `message=`;
  - `dir=` is printed whenever a run exists, and `fmt_value` quoting matches;
  - `apply --approved` puts a row count in `run=`;
  - exit codes 0 to 5;
  - `ruling list` rows come before the `ITERPLAN` line.
- **Run root and session:** `DEFAULT_RUN_ROOT` and its value; `--session` fallback order; no `--unattended`; no driver check for `E-ITER-NOT-A-PERSON-SESSION`.
- **Config defaults:** the config loader gives defaults for `publish_skill` and `clickup_skill` (`config.py:23-25`, `535-547`).

**Workers**
- **`--take-over`:** it moves the lock, then restores stubs from the wave backup, and with no `HOME` it stops after the lock has moved (`state.py:195-201`, `workers.py:51-57`, `599-616`).
- **Replacement and stall rules:**
  - worker waves are 2, 3, 4 and 9;
  - `--end-check` stalls on a `replaced` row, and starting a worker on such a stub stalls too;
  - `check qa` stalls when two or more worker ids ever held the stub;
  - none of these marks the run stopped.
- **Preflight and pointers:** `--root` and the project-copy rule (`workers.py:131-213`), including the guard coming from the user's hooks folder; pointer folder path.
- **Stubs and prompts:** prompt file naming (`prompts/<worker id>.md`); the stub first line and the `check` verbs that flip it; `status --final` flips `record.md` (`closeout.close`); the driver-built files carry no `Status:` line.

**Approval and apply**
- **`ruling approve` refusals:** relay without a name, `--relayed-by` on chat, non-ISO `--at`, inexact line, another run, old plan code, stale live read, bad `accept-findings` token, unresolved strict row, and missing or old brief all match (`iterplan.py:2242-2319`, `brief.py:448-520`).
- **Naive `--at`:** a time without an offset reaches `apply.py:79`, where comparing it with an aware time raises an uncaught `TypeError`, with no `ITERPLAN` line.
- **`apply --approved` refusals:** all of them (`apply.py:60-95`, `apply.py:948-959`).
- **No overwrite of set values:** the three exceptions are exactly the `move` Iteration, an `assignee-remove` login, and Status `Backlog` (`writeplan.py:247-265`, `277-300`, `409`, `483-522`).
- **`Approved` guard:** the account is checked, then the writer's role, then the approval (`gh.py:661-680`, `758-774`).
- **No `gh pr` command:** the code runs none.

**Waits and the result block**
- **Waits:** the four waits; the exit-5 codes in `error-codes.json` are exactly `E-ITER-ROLE-UNRESOLVED` and `E-ITER-REVIEW-CAP`; the branch-role wait prints one explanation line per role and then one `DECISION NEEDED:` line; `prepare qa` and `refuse_while_blocking` raise the cap wait; the brief is the approval wait.
- **Result block:** nine keys, in the stated order, with outcomes `complete`, `partial` and `stopped`; the block is printed for `status --final`, `status --stop` and a plain `status`; the no-block codes match; a verb that stops prints only its `ITERPLAN` line.
- **Other counts:** 38 error codes; `live` and `plan-writes` come before the plan review because `apply-plan.tsv` is in the candidate (`qa.py:144-155`, `qa.plan_stale`).

## Not read or not verified

- **Not opened:**
  - the worker guard script and the `iterplan-worker` agent file, so "the worker guard refuses any path that starts with `~`" rests only on the comment at `state.py:80`;
  - `refs/*` and the tests, so I cannot confirm the claim that a test compares the files table, the error table and the code lists;
  - `cli/review/ledger.py`, so the ledger cap and ESCALATE behaviour rest on `qa.py` and `review.py` alone.
- **Read only by grep or in part:**
  - `intake.py`, read in part; `check_review_engine` and the identity-file reads were not read;
  - `snapshot.py`, `themes.py`, `rulings.py` and `brief.py`, read only by grep or in part;
  - `cards.py`, `links.py`, `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py`, `render.py`, `tables.py`, `keys.py` and `lib/__init__.py`, not read beyond call sites;
  - `data/tsv-schemas.json` and `data/qa-reads.json`, not read in full.
- **Therefore unverified:** wave 1 claims such as the second live count and the board total, wave 5 "its accounting held" and wave 6 "one owner per story", all beyond the call sites in `iterplan.py`.
