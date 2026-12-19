# Review 2

Re-review of the revised `design.md` (207 lines) and `overview.md` (37 lines). Same limits as review 1: read only, nothing dispatched, rerun, cancelled or written on GitHub. Line numbers of the design below are those of the revised `design.md`.

## Verdict

FAIL (one blocking finding, B1: the new "skip an unreadable log" rule of step 2 contradicts decision D8 and the acceptance criterion on resume).

## Blocking findings

### B1. Step 2 now skips an unreadable log and goes on to dispatch, which repeats a build the design says it must not repeat (Decision)

- Design section: 3.5 step 2 (`design.md:85`), against D8 (`:31`), section 6 (`:158`, `:168`) and test 8 (`:183`).
- Evidence:
  - D8 (`:31`) is unchanged: "An earlier dispatch that may be for this commit but cannot be proven is reported as uncertain, not repeated." The issue's fifth acceptance criterion says the same ("an uncertain prior dispatch is reported instead of silently repeated").
  - Step 2 (`:85`) now says: "A log that cannot be read (expired, or a failed read) is skipped with one `note:` line on stderr". The skip covers any failed read, and a timeout counts as a failed read (`:91`). It applies to every run of list (a) that is `completed` and `success`, including a run of event `workflow_dispatch` that an earlier call of this same session started a minute ago.
  - Nothing in the design says how the script tells an expired log from a failed or timed out read; the gh answer for both is a non-zero exit.
- Consequence: a successful dispatch run for this very commit whose log read fails once (network, timeout, rate limit) is skipped, no proof is found, no dispatch is in flight, and step 3 dispatches a second build for the same commit. That is the blind repeat D8 and the criterion forbid; the justification "one more inactive version" is the cost of the repeat, not a reason the decision no longer holds. Test 8 (`:183`) also contradicts step 2: it still says "a list read failure and a log read failure give `run_unreadable` with no dispatch" and, in the same list, "an expired log of an old run is skipped with a note and the scan goes on". Both cannot pass.
- Exact correction: split the cases and say so in step 2, D8, section 6 and test 8.
  - A failed or timed out read of a log of a run that is recent (for example created within the log retention the repository uses, stated as a constant of the script header, not in the text) or whose event is `workflow_dispatch` ends with `uncertain why=run_unreadable run=<id>`, exit 1, no dispatch (the earlier rule).
  - Only a log that GitHub says is gone (a recognised "expired / not found" answer), or a run older than that constant, is skipped with the note.
  - Test 8 gets one case for each, with the log read failing once for a fresh dispatch run (no `workflow run` call) and one for an old expired scheduled run (dispatch goes on).

## Medium findings

### M1. The `cancelled` rescan is almost always empty, so the case it was added for still reports a failure (3.5 step 6, `:89`; section 6 `:165`)

- Evidence: F3 says a run is cancelled when a newer run queues behind the same group. At that moment the newer run (the scheduled tick) is queued or just started; it needs minutes to finish (the job runs up to 30 minutes). The rescan (`look_first`) only counts runs that are `completed` and `success` and, for in-flight, only event `workflow_dispatch` (list (b)), so the tick is neither a proof nor an in-flight run. The rescan therefore returns "no proof" in the usual case and the result is `failed conclusion=cancelled`, which is the behaviour of the first design. The text "the newer one may have built the same commit, so call `look_first` once more" is true only after that run ends.
- Consequence: the stated fix of review 1 M7 does not change the outcome. The tick's build for the same commit appears later and is never reported in that session; a rerun does dispatch again (`:89` last sentence) while the tick is still running.
- Correction: either wait, inside the wait bound, until no run of the workflow is queued or in progress (any event) before the rescan, or drop the rescan and say plainly in `:89` and section 6 that a cancelled dispatch is reported as failed and that a rerun looks again. If the wait is kept, add a test with a tick run `in_progress` that later completes with a log for the commit.

### M2. `timeout` is called unconditionally, but the repository's own scripts guard it (3.5 `:91`)

- Evidence: `src/superclaude/skills/sc-pr-submit-protocol/scripts/probe-merge.sh:51` and `collect-conflict-evidence.sh:83` use `command -v timeout` first. The design says "Every `gh` call runs under `timeout <GH_TIMEOUT> gh ...`" with no guard, and the design removed the `jq` check on the ground that Wave 0 already checks it; Wave 0 does not check `timeout`.
- Consequence: on a machine without GNU `timeout` (the CLAUDE.md of this repository names macOS as a supported system) every `gh` call fails with exit 127, which counts as a failed read, so the helper prints `uncertain run_unreadable` every time and the feature never works there.
- Correction: follow the `probe-merge.sh` pattern (use `timeout` when on PATH, else run the call unbounded and keep the loop bounds) and say so in 3.5; add a test that runs the script with `timeout` hidden from PATH and still gets a normal result.

### M3. The text contradicts the design's own rule about backticked `not_started`, and the test it cites would fail (`:80`, `:116`, `:117`, `:191`)

- Evidence: `:80` and `:191` say the text never backticks `not_started` alone, because `tests/skills/test_release_testing_protocol.py:917-920` rejects a lone backticked snake_case span that is not a refusal token, a result key, a pr-submit status or `not_run`. The reactions row (`:116`: "`failed`, `timeout`, `not_started`, `uncertain`:") and the error-table row (`:117`: "`TEMPLATE_BUILD failed`, `timeout`, `not_started` or `uncertain`") both backtick `not_started` alone.
- Consequence: implemented as written, `:917-920` fails (the span fully matches `[a-z]+(?:_[a-z]+)+`).
- Correction: write both rows with the full form "`TEMPLATE_BUILD not_started`" (or plain words: "the build was not started"), and keep `:191` true.

### M4. `refs/run.md` row still starts a build at every merge, against the once-per-cycle rule of Wave 3 (4.2 `:122` against 4.1 `:115`, section 6 `:166`)

- Evidence: 4.2 says "on `MERGED ...` and `already_final merge ...` printed by `promote.sh merge`: run the build of Wave 1 step (e) for `<M2>`". The Wave 3 step in 4.1 says "Start the build once per fix cycle, for the `commit=` of the last `MERGED` or `already_final merge` line ... before the rows rerun".
- Consequence: two instructions in two files for the same line; a session that follows `refs/run.md` (the file it reads in Wave 2 to 4) starts a build at the first merge, so the second merge hits `dispatch_in_flight` again, which is the case review 1 M2 was about.
- Correction: make the `refs/run.md` row say "note the commit; start the build once for the last commit of the cycle, as Wave 3 of `SKILL.md` says" and add a text test that both files carry the same rule.

## Notes

- N1. `docs/user-guide/commands.md:853` says the command will not "write to the Coder repo" and that it "does not build ... the Coder test template: those are separate items". After this change both statements are false. Section 5 (`:150`) edits only lines 827-835 of that file; add `:853` to the edit.
- N2. `look_first` is described as a function that prints and exits (step 2) and that step 6 calls "once more ... anything else is `failed`". Say it returns a status for the step 6 call and prints its lines only at step 2, or the rescan would print an `uncertain` line and exit before `failed` is reported.
- N3. The script can run up to the sum of its bounds (about 5000 seconds with the stated defaults: scan 600, find 120, wait 3600, a log read, a rescan 600). The Wave 2 text says the wait is bounded; the owner may wait more than an hour before the first `live` row. Say in the reactions row or the parameter table meaning that this wait is expected, or shorten the wait bound.
- N4. `overview.md:29` ("Running the command again later finds a build that finished and reports it, instead of starting a second one") omits the new rule that a rerun after a red or cancelled build starts a new one; add half a sentence.
- N5. The design lists the HOW-WE-WORK rows `:239` and `:308` as edited "only if they list the options". They do list `[--commit <sha>] [--team <path>]` on `:239`, so the condition is met by the base text; decide now, because the edit brings the byte copy of the plugin and the level-table copy with it.

## Status of earlier findings

| Id | Status | Check against the new text |
|---|---|---|
| B1 (`main` in the skill folder) | Fixed | D4 (`:27`) names the test at `:623-627`, cuts exactly the `CODER_REF` table row before the scan, adds a check that `main` occurs nowhere else, and rewords the Will Not bullet in both files with the same words; section 7 (`:191`) lists the change. I re-read the test (`:623-627` scans `skill_files()` with `\bmain\b`), the parity test (`test_release_testing_command.py:173`), and searched for pins on the old bullet: none in tests (only `docs/user-guide/commands.md:853`, prose, N1). The `:1531-1542` parameter-table tests still hold with three more rows. |
| M1 (baseline mismatch) | Fixed | Step 2 takes the baseline from list (b), "the very query that step 4 repeats" (`:85`), and test 5 (`:180`) has the 25-run fixture. |
| M2 (in-flight guard on successive merges) | Fixed in `SKILL.md`, not in `refs/run.md` | Wave 3 text, section 6 and test 8 cover it; see new M4. |
| M3 (forgotten test edits) | Fixed | `:191` now lists `PLACEHOLDERS` (`:106-118`), `placeholder_values`/`concrete` (`:805-835`), `command_forms` (`:797`), `commands_of_text` (`:248`), the `ROLES` assertion (`:848`), `len(arms)` (`:899`), `:917-920`, the line-word and key-word tests, `:623-627` and the `:91` pin of the command test. The 3.1 sentence (`:44`) requires one quoted literal per state. Residual: new M3 (the text itself backticks `not_started`). |
| M4 (hang) | Fixed with a new weakness | Per-call timeout, scan bound and the sum of bounds are there (`:91`, test 8b); new M2 (`timeout` may not exist). |
| M5 (unreadable log blocks dispatch) | Fixed in a way that breaks D8 | See B1. |
| M6 (upstream refused after promotion) | Fixed | 4.5 (`:136`) adds the STOP rule for the upstream slug; the command text may name it (the command test only forbids `src/superclaude` and the `--repo` substring; `--coder-repo` does not contain `--repo`); `overview.md:33` is now true. |
| M7 (rerun after a red build, cancelled dispatch) | Half fixed | The reaction row and section 6 now say a rerun after a failed or cancelled build starts a new build. The cancelled rescan is weak: new M1. |
| N1 (run number) | Fixed | `overview.md:11` says run id. |
| N2 (`READ_ONLY` line) | Fixed | `:72`. |
| N3 (flag names) | Fixed | `--coder-workflow` in script and command. |
| N4 (url case) | Fixed | Step 5 says "in any letter case"; test 5 has the lower case repo. |
| N5 (`not_started` wording) | Fixed | `:73`. |
| N6 (Ends when) | Fixed | "launched in the background" (`:112`, `:113`). |
| N7 (`jq` refusal) | Fixed | `:60` removes the check and the `REFUSE` line. |
| N8 (A6 strings) | Fixed | `:149`, with a test that runs the A6 scan on the script. |
| N9 (user guide) | Partly fixed | `commands.md:827-835` and HOW-WE-WORK added; line 853 missed (new N1). |
| N10 (real `PROMOTED` line) | Fixed | Test 8c (`:185`). |
| N11 (Wave 2 wording) | Fixed | `:114` names the ending lines. |

## What I checked

1. Read the revised `design.md` and `overview.md` in full and compared each line that changed with the files it cites.
2. Step 2 and the in-flight rule: order is proof first, then in-flight (so a proven build wins); list (a) and list (b) are separate reads; B1 is the one place where the new skip rule defeats a stated decision. The `dispatch_in_flight` guard still protects a fresh dispatch run only when its log is not consulted before it.
3. The cancelled-run rescan against F3 and the workflow concurrency block (re-read in review 1): M1.
4. Timeout bounds: constants, test-only environment names, the sum of bounds; looked for existing use of `timeout` in shipped scripts (`probe-merge.sh:51`, `collect-conflict-evidence.sh:83`, `worker-stop-guard.sh:203`): M2.
5. `CODER_REF` exemption and the reworded Will Not bullet against `tests/skills/test_release_testing_protocol.py:623-627`, `:1531-1542`, `:1709-1719` (skill and command Will Not bullets equal), and `tests/commands/test_release_testing_command.py:84`, `:165`, `:173`, `:222`: consistent. The `:91` pin holds if the opening sentence of `SKILL.md:15` is extended after "`--commit <sha>` and `--team <path>`".
6. New section 7 text: consistent with the existing tests except test 8's two contradictory cases (B1) and the `not_started` span (M3). Test 8b (hangs) and 8c (real `PROMOTED` line) are new and sound; the fake `gh` in `tests/skills/release_testing_fakes.py` already supports `on_seq`, `after` and a rule that sleeps through a `run` command, and a wrapper that sleeps is within the ability of the existing harness.
7. Claims about the Coder workflow were not re-read: they are unchanged since review 1, where F1 to F7 were checked against the workflow file and run 49969847578.
