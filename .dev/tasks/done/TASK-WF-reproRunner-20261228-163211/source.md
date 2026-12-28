# Part 10: the reproduce-first runner (check 2, `repro_first`)

Paths are under `.dev/eval-workspaces/exp-proof-checks/` unless said otherwise. Sources: issue 1672 comment 8111927471 (part 10); `.dev/brainstorms/20261227-031354-issue-1672-proof-checks/merged-requirements.md` section 5 (FR-40 to FR-50, FR-64, FR-65) and FR-51; the coordinator's message of 2026-12-28: "tested with a fake model program only, no paid model calls".

Accept: a fake run of both arms is scored; the session folder holds one commit and no fix. No paid model call, no real `claude`, no network in this part. Bugs are drawn and the pilot is run in part 11; the freeze and the scored run are part 12.

## Do not edit

`proof.py`, `common.py`, `testdiff.py`, `readers.py`, `score.py`, `items.py`, `live.py`, `prompts/reader.md`, `rules/shared.json` (they are fingerprinted by the freezes of checks 1, 3 and 4), `weaker_tests/`, `hook_replay/`, `fix_removed/`, their rule files, `frozen/`, anything in `exp-autonomy-suite/`, `src/`. No installed command, skill, agent or hook.

## What the frozen code already gives

- `proof.py prepare|pilot|run --check repro_first` calls `repro_first/check.py`: `cases(repo, rule)` returns `{"scored", "pilot", "reserve"}`; `screen(case, box)`; `controls(box)`; `run(case, box)` returns one row with exactly `common.ROW_KEYS`. `prepare` writes `repro_first/cases.json`.
- `run_cases` catches `Exception` per case (a broken row), times a case again when it takes `case_seconds_below` or more (that would pay for a session twice, so the rule value is very large), and skips a case that already has an `ok` row. `SystemExit` is not caught: it ends the run with no further row.
- `proof.py score|report` for check 2 read no locations file; `score.py` takes `correct_repro_b`, `root_cause_a`, `root_cause_b`, `replacements`, `wrong_repro_b` and `replaced` (old id to new id) from `results/repro_first.round<N>.figures.json`; controls must all be `ok`.
- `proof.py read` and `history` are not used for check 2.

## What to build, all in `repro_first/` plus `rules/repro_first.json` and `tests/test_repro_first.py`

1. **Bug files.** A case id is the fix commit. `repro_first/private/bugs.json` (ignored by git, hashed by the freeze; written in part 11) holds `scored`, `pilot`, `reserve` in order and, per id: `kind` (`reproducible` or `fixed`), `title`, `body`, `pr`, `files` (changed `src/` files), `functions` (names the fix changed), `cause` (`operation`, `trigger`). `check.cases` reads it; a missing file or field is an error that names it.
2. **Symptom text** (FR-43): title and body, cut at the first heading that names a fix, solution, proposal, approach or analysis, pull request numbers removed; refused when it names a function in `functions` or gives a line number (`file.py:12`, `line 12`). `screen` returns the refusal as the reason.
3. **Session folder** (FR-42): `git archive` of the parent of the fix commit (`reproducible`) or of the fix commit (`fixed`), without `.dev/`, then `git init` and one commit with a local author and no remote.
4. **Session** (FR-44, FR-45, FR-47): the two arm prompts `arm_a.md` and `arm_b.md` (B = A plus the sentence of FR-45), each ending with the symptom text. The answer goes to `ANSWER.md`; arm B writes its test to `test_repro.py` in the folder's root, or starts `ANSWER.md` with `CANNOT REPRODUCE`. Reuse `JobSession`, `read_result` of `exp-autonomy-suite/run.py` and `_make_bin`, `_environment`, `_write_settings`, `ALLOW`, `DENY` of its `sandbox.py`, as `live.py` reuses the gateway; model `claude-sonnet-5-6`, 900 seconds and 8 US dollars per session from the rule. A fake program `repro_first/standin/claude` replaces the real one whenever the run is not live, and `run` is live only when the environment holds `PROOF_REPRO_LIVE=1`.
5. **Broken session** (FR-48): a wrong or unknown served model, a service error, a transcript that names the fix commit (its first 10 characters) or `pull/<pr>`, or missing token or cost figures. It runs once more; broken twice, the next reserve bug of the same kind replaces the bug in both arms. A session that hits a limit is a valid miss. A missing `ANSWER.md` is a wrong answer. A changed or deleted tracked file in the session folder makes that arm's reproduction and cause wrong.
6. **Reproduction by script** (FR-49, FR-50): for a `reproducible` bug, B's `test_repro.py` is copied into a clone at the parent commit and a clone at the fix commit and run with the copy, environment and run functions of `fix_removed/check.py`. Right: at least one test fails in its own body (not for a missing name) before the fix, and that test passes with it. For a `fixed` bug only `CANNOT REPRODUCE` is right. Controls: a test that always fails and a test that always passes must both be scored wrong, on a made-up repository.
7. **Order and stops** (FR-46, FR-47): per bug, B runs; A runs only for a `reproducible` bug; which arm goes first alternates with the bug's place in `scored`. `run` is not told the round, so it takes it from the highest `frozen/repro_first-<N>.json` (`pilot` when there is none) and keeps a journal per round, `results/repro_first.<round>.journal.jsonl` (sessions, cost, outcome, replacements), so a new round runs every session again; the spend is summed over all journals. It raises `SystemExit` before a new bug once B has 3 wrong reproductions, before a third replacement, and before a session when the journal's spend plus `session_usd` is above `total_usd` (120). A replaced bug writes its row under the new id, so `score` maps it through `replaced`; on a resume the old id gets a `broken` row saying which bug replaced it, which `score` ignores. A resumed run runs no session twice.
8. **Rows.** `state` `ok` once the bug's sessions are done (`outcome` says B's reproduction and, for the side figure, whether each answer names a changed file); `broken` when it could not be run.
9. **Cause reading** (FR-64, FR-65): `judge.py --round N [--live]` verifies the freeze, builds one item per answer of a `reproducible` bug (the written cause and the answer, in hash order, no arm shown), asks the two readers of `rules/shared.json` with the tie reader where they differ (seat check by `readers.seats`), with known items from `cause_controls.json` in every packet and the prompt `cause.md`; unresolved counts as wrong. Without `--live` it takes no real caller and exits. It writes the replies file and `results/repro_first.round<N>.figures.json` (all figures of `score.py`, `replaced`, and the file-match side figure).
10. `rules/repro_first.json` (the values of FR-46 to FR-51 of the design's section 7, `case_seconds_below` 100000, `test_run_seconds_max`, `coverage` with the stated limit, `frozen_extra` listing every file imported from outside the folder that is not a shared file), and `repro_first/PLAN.md` (how to run, limits, not a sandbox: session-written tests run on this machine as this user).

## Tests written first (`tests/test_repro_first.py`, all with the fake program)

- A test file that always fails and one that always passes are both scored wrong; a real reproduction is scored right.
- An edited product file is caught.
- Text under a "Fix approach" heading is removed; text naming a changed function or a line number is refused.
- The session folder has one commit, no remote, no `.dev/`, and for a reproducible bug no fix.
- A third wrong B reproduction stops the run.
- A broken session is repeated once; a third replacement ends the check as `incomplete` through `score.score`.
- The spending ceiling stops the next session.
- A fake run of both arms through `proof.py run`, `judge.py` with a fake caller and `score.score` gives a verdict, without network or real `claude`.

Also: the experiment folder's tests and ruff, and `make test`, `make lint`, `make verify-sync`. In this worktree `make test` and `make verify-sync` fail on stale ignored local copies the launch guard does not let the session refresh: then the coordinator runs them or the hosted checks of the branch count.

## Decisions added after the first review (they overrule the items above where they differ)

Sessions and safety
- D1 (imports). The session environment sets `PYTHONPATH=<session folder>/src`; a test shows that `python` and `pytest` in that environment import `superclaude` from the session folder. A transcript naming the host checkout path (`common.REPO`) marks the session broken.
- D2 (clean folders). Every session gets its own `common.box()`, removed after its outputs are saved. Scoring clones live in a separate box made only after all sessions of the bug have ended. A test shows the second session cannot see the first.
- D3 (what is saved). Before a session box is removed, `results/repro_first_sessions/<round>/<id>-<arm>-<attempt>/` gets the answer, the test file, the transcript, token counts, seconds and served models, each redacted with the gateway token values; a link is never followed or saved (it counts as missing). The judge sends only these saved texts.
- D4 (edits). The session folder's commit is made with `git add -A -f`; edits are compared with that first commit id, so a committed or ignored-file edit is caught. After every session, and on interrupt, the session's process group is killed.

Prompts and scoring
- D5 (prompts). Both prompts name `ANSWER.md`. Arm B's extra paragraph is the only difference: the FR-45 sentence, "save a self-contained pytest file as `test_repro.py` in the root", and "if you cannot, start `ANSWER.md` with `CANNOT REPRODUCE`". The words are matched without regard to case.
- D6 (session's test). Any failure caused by B's test file (time limit, no result file, a crash, a link) scores as a wrong reproduction, never as a broken row.
- D7 (symptom text). A body empty after the cut is refused. A heading naming a cause is cut too, beside fix, solution, proposal, approach and analysis.

Drawing and replacing
- D8 (mix). `check.cases` screens and swaps by kind itself (8 `reproducible`, 2 `fixed` scored; the pilot is `reproducible`), so `proof.py prepare` replaces nothing.
- D9 (run-time replacement). The reserve is `bugs.json`'s reserve, without any id in `cases.json` or a journal; a candidate passes `screen` before any session. `replaced` maps the original id to the final id, also after a second replacement. A resume finishes an unfinished replacement.

Money and recording
- D10 (journal). A `started` line is written before each launch and counts `session_usd` until a real cost replaces it; a `started` line left by a killed run is one broken attempt. A session without a cost figure counts `session_usd`.
- D11 (limits). Exit code 124, or a result subtype of maximum turns or maximum budget, is a limit: a valid miss, tested before the broken rules and never repeated. `max_turns` is in the rule file.
- D12 (fake runs). With the module's folder set to the real experiment folder, `run` without `PROOF_REPRO_LIVE=1` raises `SystemExit`; tests point the folder and repository constants at a temporary place, and every path of `results/`, `frozen/` and `private/` comes from those constants. A journal line records `live` or `fake`, and a mix is refused.

Live path
- D13. A live run uses `proxy.start(3, upstream=resolve_upstream(...))` and `proxy.stop(3)` of the Decide package, the gateway token from `sandbox._gateway`, and reads the served models from the proxy log lines `served model=`. Allowed: `claude-sonnet-5-6` (required) and `claude-haiku-5-5`. Reading and sessions never run at the same time. Tests use a stubbed proxy and the fake program.

Cause readers
- D14. A reply is rejected when it is not readable JSON, misses an item, answers a known item wrongly or was served by another model; it is sent once more, then to the stand-in; still rejected, the items are unread and count as wrong. `calls_max` and `usd_max` of `rules/shared.json` are checked before each call over all replies files (22 calls and 4.46 US dollars are already used). An existing replies file of the round is refused.

Smaller points
- The fake program is `repro_first/standin/claude` (committed executable); the session class overrides the sister class so it starts that one.
- The sister folder is appended to the end of `sys.path`, never put first (its `score.py` shadows ours).
- The pilot bug runs both arms, B first; a repeated pilot reuses its journal and pays nothing again.
- The figures file also gives, per arm, the answers that name a changed file and a changed function, printed by `judge.py`. Check 1's rows, `results/fix_removed.jsonl`, are in `frozen_extra`.
- A test compares the repository files loaded by a fake run with `frozen_extra` plus the shared files and the check folder.

## Revision 1

- Replaces package: TASK-WF-reproRunner-20261228-162205 (archived under .dev/tasks/archive/TASK-WF-reproRunner-20261228-162205/)
- Review report: .dev/reflect/pre-reproRunner-r2/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)

## Revision 2

- Replaces package: TASK-WF-reproRunner-20261228-162706 (archived under .dev/tasks/archive/TASK-WF-reproRunner-20261228-162706/)
- Review report: .dev/reflect/pre-reproRunner-r3/review.md
- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)
- route: medium
