sha256 of the file the reader was given: 9bbb55b747dfbed7bb16ac86c576b364b0c8c82fb38ff9ad6b24df6064669b83
reader prompt: ./artifacts/reader-prompts/guide-read-1.md

I found one wrong statement and two omissions or wording points. Every other claim in the guide section checks out against the code. Paths below are under `src/superclaude/skills/sc-iteration-plan-protocol/scripts/` unless full.

## Disagreements

**A1 (A, low): the `--status` row says it reads GitHub "once the plan files of waves 1 to 6 exist".**
- The code reads GitHub only when four things hold (`lib/closeout.py:380`, `lib/live.py:149-158`):
  - the team file and `facts.json` load;
  - `keys.tsv` exists (wave 1);
  - `manifest.tsv` exists (wave 2);
  - `plan/selection.tsv` (wave 5) and `plan/assignment.tsv` plus `plan/themes.tsv` (wave 6) exist.
- Nothing from waves 3 or 4 is required (`plan/buckets.md`, the links files). Neither are `carryover.tsv` or `ongoing.tsv` from wave 1.
- Without those files the report says "No live read: the plan files it compares with are not built yet", and the call still succeeds.

**O1 (O, low): the `ready-check` sentence reads as the full test and leaves out the blocker check.**
- The text says it judges "against what it can read of the watcher's rules".
- `lib/readycheck.py:192-193` also fails a story that has an open blocker, or whose blocker list could not be read. It reports that with the skill's own word `blocked`, and the module docstring calls it the claim's own check, not a watcher rule.
- It becomes `E-ITER-WATCH-NOT-READY` with exit 1 (`iterplan.py:2431-2442`; `data/error-codes.json`, the `E-ITER-WATCH-NOT-READY` row).
- A story the watcher would start can therefore still fail the verb.

## Notes (N)

- **N1:** "Waves 8 ... and 12 ... and the refresh are not built yet: the run records 'wave <n> not built in this version'". Only 8 and 12 get that record line (`vocabulary.json` `unbuilt_waves` [8,12]; `lib/intake.py:643-646`). The refresh only prints a "not built" message (`lib/qa.py:55-59`, `iterplan.py:671-676`) and writes nothing to the run record.
- **N2:** "an open Decision row" in the `accept-findings` description. The code also accepts rows whose status is `regressed` (`lib/review.py:360`).
- **N3:** "which can only read and fill one stub file". The worker registration takes a list of stubs (`lib/workers.py:304-309`), and every driver call registers one.

## What held

- **Default team file and example file:**
  - The default team file path is `~/.config/superclaude/iteration-plan.json` (`lib/config.py:20`).
  - `templates/team.example.json` holds 8 placeholder strings, which `config.validate` refuses (`lib/config.py:47-49`, `227-229`).
  - The default run root is `~/.local/state/superclaude/iteration-plan/runs`. A relative `run_root` is taken from the current folder (`lib/state.py:119-125`).
- **Run folder name and refusal:**
  - It is `slug(title)-yyyymmdd-hhmm` in UTC.
  - An existing folder is refused with `E-ITER-RUN-LOCKED` (`lib/state.py:119-131`).
- **Iteration choice** (`lib/intake.py:204-224`, `469`; `147-185`):
  - The default is the earliest iteration that starts after today, in the team file's `time_zone`.
  - A given title is matched exactly, case-sensitively, against the active and completed iterations.
  - Both failures give `E-ITER-NO-ITERATION`.
- **Waves in order** (`iterplan.py`):
  - One card per open issue of an in-scope repository.
  - The links review is capped at 3 rounds, and so is the plan review (`lib/qa.py:27`, `120-140`).
  - Wave 9, the plan review, needs `live` and `plan-writes` first. The reviewed text is `PLAN.md` plus `apply-plan.tsv`.
  - The brief is built last.
- **Approval line** (`lib/brief.py:448-520`, `368-369`):
  - The form is `approved ap-<run id>-plan-<12 hex>`.
  - It may be followed by `without <kinds>`, then `no-publish`, then `accept-findings`, in that order only. Anything else is refused.
  - The `without` kinds must be write kinds.
  - The chat channel is the person's own message. The relay channel needs `--relayed-by`.
- **`accept-findings` and the review cap** (`lib/review.py:365-386`; `iterplan.py:2287-2308`):
  - Only a blocking row whose category is `other` can be accepted, and only when the review is at its cap.
  - A plan review at its cap needs every open Decision row named. A links review is checked only for the rows named.
  - The cap state `escalate` arises only at the cap (`cli/review/ledger.py:119-122`).
- **`apply --approved` refusals** (`lib/apply.py:60-95`, `948-958`):
  - It refuses an approval id with no row, a changed plan, a stale write plan, and a live read not later than the approval.
  - It refuses an unresolved Missing, Safety, Data-loss or unreadable review row as exit 5 (a wait), a login that is not the configured writer, and a plan that holds a blocked-by kind.
  - It refuses a Project that differs from the one intake recorded.
  - Rows run in plan order, each read back.
- **`ready-check` scope** (`lib/readycheck.py:310-387`): it judges only stories whose `approved` row the journal last holds as `verified`. The watcher's own settings are not read (`readycheck.py:9-10`).
- **`--resume` and stopped runs:**
  - It continues at the first stale or unfinished wave (`lib/state.py:596-604`).
  - The install baseline covers `scripts`, `data`, `templates`, the agent, the guard and the team file. It is checked at the first start of a wave and at the end check (`lib/state.py:663-705`, `lib/workers.py:235-275`, `465-509`).
  - A stopped run is refused for verbs that hold the lock and for take-over (`iterplan.py:394-399`; `lib/state.py:716-723`).
  - A closed run has no lock (`lib/closeout.py:478-490`).
  - An unknown run id gives `E-ITER-RUN-NOT-FOUND` (`lib/state.py:109-116`).
- **`dir=` line** (`iterplan.py:411-415`): it is printed whenever a run is open.
- **`--take-over`** (`iterplan.py:837-847`; `lib/workers.py:51-57`, `599-616`):
  - It moves the lock first, then restores the stub of each `started` job from the wave backup. It starts nothing.
  - With `HOME` unset, the lock has already moved when `E-ITER-WORKER-STALLED` fires, before any stub is restored.
  - Session ids come from `--session`, then `ITERPLAN_SESSION`, then `session` (`iterplan.py:240-242`).
- **`--amend-config`** (`lib/intake.py:654-705`; `vocabulary.json` `config_amend_refused` and `config_amend_repository_keys_allowed`):
  - The refused keys are `schema`, `organization`, `project_number`, `iteration_field`, `run_root`, and repositories other than `watched`.
  - A no-value edit returns early, with no write and no baseline move.
  - The baseline is absent until the first worker wave starts. After that, a changed file stops the next wave start or the end check with `E-ITER-OVERWRITE-REFUSED`.
  - Without the flag, `intake --run` refuses an edited file with `E-ITER-CONFIG-INVALID` (`iterplan.py:576-585`).
- **`--status` other claims:**
  - It holds no lock (`register("status", ..., needs_run=False)`).
  - It tightens the run folder's permission bits (`state.open_run` calls `tighten`).
  - It writes a new `status/<stamp>.md` per call and writes nothing to GitHub.
  - A failed live read lands in the report and the call still exits 0 (`lib/closeout.py:392-401`).
- **Result block and waits:**
  - The block has 9 keys (`lib/closeout.py:30-40`).
  - A usage stop, `E-ITER-NOT-A-PERSON-SESSION` and the two wait codes print no block (`lib/closeout.py:42`, `65-72`).
  - A wait ends in a single `DECISION NEEDED:` line, including the branch-role wait at intake (`lib/intake.py:586-592`).
- **Unbuilt waves:** waves 8 and 12 record "wave <n> not built in this version", and the outcome is `partial` while that line is present (`lib/closeout.py:250-255`, `260-261`).

## Not checkable (no driver code)

- The usage block.
- `--resume` refused with `--config`.
- `--refresh` without `--resume`.
- Finding a run folder from the run id.
- "never a worker" and "no `--unattended`", which only SKILL.md and the command file state.

## Not verified

- Whether the guard script confines the `iterplan-worker` agent to one stub file. I did not read the guard or the agent file.
- Whether each card, theme, link and map check does what the guide's one-line summaries say. I traced the verbs that drive them in `iterplan.py`, but not the internals of `cards.py`, `themes.py`, `links.py`, `selection.py`, `assignment.py`, `workmap.py`, `mapcheck.py`, `planrecord.py` or `writeplan.py`.

## Not read

- `lib/gh.py` (only through its errors in `error-codes.json`), `lib/rulings.py`, `lib/tables.py`, `lib/keys.py`, `lib/render.py` (only its use sites), `lib/journal.py`.
- `lib/snapshot.py`: only the closeout-note lines.
- `cli/review/ledger.py`: only the cap and `ESCALATE` lines.
- `data/thresholds.json`, `data/tsv-schemas.json`, `data/qa-reads.json`, `data/release-pieces.json`, the templates and the refs.
