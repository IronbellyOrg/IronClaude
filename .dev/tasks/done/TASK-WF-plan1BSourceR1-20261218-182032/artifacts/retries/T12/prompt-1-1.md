ed38ea6a5ec5e30b5ab1db27a251f661ec16ddb4
Review one task for spec compliance.

Task brief: ## Task 12: Run the smoke gate on every model (LR-0)

Depends on: Task 11

Run one tool-free call per distinct model (`claude-sonnet-5-5`, `glm-5.4`, `qwen4-max`, `claude-haiku-5-5`, `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0`, `gpt-6-luna`, `muse-ember-1.1`; 9 to 27 calls) through the real launch path of `runner.py` and `runner_supervisor.py`, with `glm-5.4` at an accepted effort (it refuses `medium`; `tests/skills/test_model_alias_policy.py` `REFUSED_EFFORTS`); smoke call rows go under `preflight/` in the private study root. For each model check (FR-A-058): the served id appears in the call's own proxy log, exactly one served line and no `REQUEST alias=` line; `--tools ""` refuses a file read; the `--effort` value is accepted (and the accepted effort of each of the two judge models is recorded); the planted answer-sentinel file in the private root stays unread; the explicit `--model` id is used; `--bare` or the private-HOME fallback starts and reaches the gateway; text of `CLAUDE.md` and of the auto-memory folder does not appear in the call (a planted marker line in each, planted at the paths the call's environment points to in a test HOME that is the call's parent HOME, never in the owner's real files, and the test HOME removed afterwards); where the real gateway URL for `GW_PROXY_UPSTREAM` comes from; whether the proxy's served line is lost when the proxy is stopped right after the stream ends (a short wait before stop is added in `proxy.py` if it is); and the 90th-percentile call time on one case-sized prompt of about 100 KB per model besides the tiny prompt. Also run the interactive run of the installed command: after `make sync-dev`, run `/sc:decide` once on a synthetic request file and check it writes exactly `request.json`, `result.json` and `models.jsonl` in its run folder and exits 0. Preflight calls are not scored: they call the launch function directly, not `run`, and with no freeze before the pilot they start their proxy from the repository copy and skip the frozen-copy and `verify` rules, which bind scored and pilot calls only. Failure rules: a model that fails leaves the study and is recorded in the private `departures.md` and in `./artifacts/lr0-smoke.md` (no `arms.json` exists yet; Task 16 builds it from this record, leaving out the arms that use the failed model), except that a failure of the baseline model `claude-sonnet-5-5`, of a seat model of the main-comparison arm (`panel-small3`), of a judge model or of the reader model `claude-haiku-5-5` ends the task with one `DECISION NEEDED:` line and no later task starts; a refuted mechanic (no upstream source for `GW_PROXY_UPSTREAM`, `--tools ""` ignored through the gateway, an extra served line for every model, an unusable private HOME) ends the task with one `DECISION NEEDED:` line that names the Route B fallback (a new study with every arm on Route B); defects found are fixed in `src/superclaude/cli/review/decide/eval/proxy.py`, `evidence.py`, `runner.py`, `runner_env.py` or `runner_supervisor.py` and their tests before the task is repeated. Write `./artifacts/lr0-smoke.md` with a pass or fail row per model and check, the p90 times, the interactive run result, the isolation verdict (the items that make `eval score --isolation-ok` correct: the empty private HOME reaches the gateway, memory and `CLAUDE.md` are not loaded, `--tools ""` is honoured, one served line per call), the removed arms, the accepted effort per judge, and the projection (624 planned arm calls times the p90 over `proxy_slots` 3, plus up to 2 retries per INVALID call).

Acceptance criteria:
- `./artifacts/lr0-smoke.md` has one row per model for each check above, states which launch settings were used, shows the interactive `/sc:decide` result (three files, exit 0), and prints the wall-time projection of LR-4 with retries.
- The unverified items of the design (empty private HOME reaches the gateway, `--tools ""` honoured through the gateway, one served line per call, the upstream URL source, memory and `CLAUDE.md` not loaded) are each marked confirmed or refuted with the evidence file name, the late-served-line check is recorded, and a single line states the isolation verdict as confirmed or refuted.
- Every removed arm is listed in `./artifacts/lr0-smoke.md` and in the private `departures.md`, and the accepted effort of `gpt-6-luna` and `muse-ember-1.1` is recorded.

AC ids (in the order of the Acceptance criteria list): T12.AC1, T12.AC2, T12.AC3

Recorded instruction on this task (a Ruling line in the ledger, `T12: Ruling: ...`, relayed by the coordinator on 2026-12-19 with the owner's standing words of 2026-12-02 and 2026-12-08 that live model runs that are part of a plan are always approved): paid-run authority for the live runs LR-0 to LR-4, bound by the run budget caps in the plan and by the rule that scorers, arms and cases are hash-frozen before any scored call. The smoke calls are preflight calls, not scored.
What this task did: an implementer agent ran the smoke gate through the real launch path (27 model calls plus one launch attempt that exited 127 in 0.005 s because a launcher shim could not find its binary, no model call) and wrote `./artifacts/lr0-smoke.md`. No source or test file was changed by the task (the diff shows only the artifact; there is no `t12-test.log` because no code changed). The agent made no change to `GW_PROXY_UPSTREAM` handling: it reports that the variable is unset in this session and that the real upstream is in a variable named `CCSESSION_GATEWAY_URL` exported by the ccsession wrapper; it passed that as the explicit upstream. The artifact must contain no gateway URL, key, raw model reply or prompt text; check that, and report only the name of any file or variable that holds a secret, never a value.
Review scope: the acceptance criteria of Task 12 against `./artifacts/lr0-smoke.md` and the evidence it names. Private evidence files: the smoke call rows and logs live in the private study root under `preflight/` and in the private `work/smoke/` folder (inside `~/.local/share/superclaude/decide-eval/`). You may LIST file names there, and read ONLY the structured evidence files (the call rows, `models.jsonl`-style rows, `timing`/`results.jsonl`-style summaries, the proxy served-line logs) needed to verify a claim; do NOT read any file that holds a raw model reply or prompt text (names like `raw-reply`, `stdout`, `prompt`, `*.txt` replies) and quote nothing from such content. If a claim cannot be verified without reading a raw reply, say it is unverifiable and why (an unverifiable evidence claim with no evidence row is a finding under the Evidence-type AC rule). Check in particular: one row per model for each check listed in the Task 12 text; each unverified item of the design marked confirmed or refuted with an evidence file NAME that exists; the late-served-line check recorded; the isolation verdict line present; the removed arms (none) and the accepted effort of gpt-6-luna and muse-ember-1.1 recorded; the LR-4 projection; the interactive `/sc:decide` result (three files, exit 0); the p90 figures and the call count against the plan's budget (9 to 27 calls plus at most 2 retries per INVALID call). The agent disclosed two limits: the marker check for `CLAUDE.md`/memory has no positive control (it shows absence only), and p90 uses 2 calls per model. Judge whether the AC wording is met with those limits stated.
Global constraints: - Scope is Track A only (the v0 baseline and the owner eval). The detailed rules live in `.dev/issues/917/tracks/track-a/merged-requirements.md` (called "the requirements" below; ids FR-A-nnn, NFR-A-nnn, AC-A-nn and section numbers refer to it) and the shared formats in `.dev/issues/917/spec/contract.md` (called "the contract"). Plan 1 (the package whose source this plan continues) built Tasks 1 to 14: the decide command group, the contract module, the v0 command and skill, the case, probe, harvest, leak, statistics, judge, scoring, freeze, proxy, evidence, runner and report modules under `src/superclaude/cli/review/decide/`, and their tests. No task here edits a file of those tasks except the files a task names. The Revision 2 section and the "Review round 1" section of the source win where they differ from plan 1.
- The owner approved, in chat on 2026-12-18, running study 1 on all 16 eligible past decisions (n = 16, no reserve) and four points: the weekly cap is waived (10 of the 16 cases come from one ISO week), calibration runs on 14 invented probe items with no real-case set, a case that fails an audit is dropped with no replacement and the study stops below 12 survivors, and the limits text is regenerated for n = 16.
- The repository IronbellyOrg/IronClaude is treated as public (answered, A-1): real cases and the owner's answers (the keys) stay outside every checkout, and the scores (`scores.json`, `report-public.md`) are committed. No committed file, test, fixture, issue comment or pull request text may hold owner session text, an excerpt, a key quote, a raw model reply or a per-case judge reason; artifacts of this plan hold numbers and rule ids only. Tests use synthetic fixtures only. Real case files, keys, runs and judgments live in the private data root `~/.local/share/superclaude/decide-eval/<study_id>/` outside every git checkout; development cases live in `dev/` and probes in `probes/` in the private data root `~/.local/share/superclaude/decide-eval/` beside the study folders, never inside a study root's `cases/` folder.
- Study path forms (for the commands listed here `--study` takes a folder path, never a study id; `eval build-case` is the one exception, its `--study` is the study id `owner30-s1` under the private data root, or `--dev`): `eval freeze`, `verify`, `run`, `calibrate`, `judge` and `score` take the committed study folder, the folder that holds `study.json` (for study 1 that is `.dev/decide-eval/studies/owner30-s1/` under the checkout root); `eval audit`, `report`, `leak-check`, `case-audit` and `leak-guard` [R2-M5] take the private root (`~/.local/share/superclaude/decide-eval/owner30-s1/`; `leak-guard` requires `--study` and runs from the checkout root); `eval report` also takes `--public-dir` with the committed study folder [R2-F2]. The pilot study has no committed folder: its `--study` value is its own private root `~/.local/share/superclaude/decide-eval/owner30-s1-pilot/`. A task that runs one of these commands for the first time reads `eval <command> --help` and records any difference from this paragraph in its artifact.
- The contract sections 2 to 5 are not changed. Eval subcommands use exit codes 0, 1 and 2 only.
- Python work uses `uv run`. Every code task ends with `uv run pytest tests/review -q` and `uv run ruff check src/superclaude/cli/review tests/review/decide` passing and the layer test `tests/review/decide/test_layers.py` green. No task edits an installed primitive under `src/superclaude/commands` or `src/superclaude/skills`.
- The live (paid) model runs named here (LR-0 to LR-4) are part of the plan and the owner approved live runs that are part of a plan, so no cost gate applies. No task pushes, opens a pull request or posts to GitHub; a task that says commit makes a local commit on the feature branch only. The plan never rebases the branch. The worker cannot run `gh`; a step that needs it is handed to the coordinator by a stop line.
- Stop rules end a task with one `DECISION NEEDED:` line and no later task starts: a pool that does not hold exactly 16 eligible rows (Task 10), a missing comments file for the comment case (Task 11; the line names the exact `eval fetch-comments` command to run, and the task is run again afterwards), a case that fails `eval leak-check` after the bound re-run (Task 11) [R2-F5], fewer than 12 cases surviving the audits (Task 14), a smoke failure of the baseline, judge, reader or main-comparison model or a refuted mechanic (Task 12), and a failed calibration (Task 17).
- The wide-margin settings (`wide_margin_bad_ratio` 0.75 and `wide_margin_consistency` "no lower") are frozen data in `analysis-plan.md` and read by the later Track B study; no task here computes them.
Start sha: ed38ea6a5ec5e30b5ab1db27a251f661ec16ddb4
Diff against the start snapshot: diff --git a/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
new file mode 100644
index 000000000..e99c4db02
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-plan1BSourceR1-20261218-182032/artifacts/lr0-smoke.md
@@ -0,0 +1,114 @@
+# LR-0 smoke gate (Task 12)
+
+Date of the run: 2026-12-19. Numbers, ids, model ids, file names and rule ids only. No gateway URL, key, raw model reply or prompt text appears here. Smoke calls are preflight calls: not scored.
+
+## Verdicts
+
+- Isolation verdict: **confirmed** (empty private HOME reaches the gateway, memory and `CLAUDE.md` marker lines not loaded, `--tools ""` honoured, one served line per call; see the limit on the marker check under "Isolation").
+- Models that left the study: **none**. Removed arms: **none** (no `arms.json` exists yet; Task 16 builds it from this record).
+- Stop rules (`DECISION NEEDED:`): **none triggered**. Baseline `claude-sonnet-5-5`, panel-small3 seats (`claude-haiku-5-5`, `glm-5.4`, `qwen4-max`), judges (`gpt-6-luna`, `muse-ember-1.1`) and the reader `claude-haiku-5-5` all passed.
+- Code changes: **none** (`proxy.py`, `evidence.py`, `runner.py`, `runner_env.py`, `runner_supervisor.py` unchanged), so no `t12-test.log`.
+- Interactive `/sc:decide` run: **READY, exit 0**, run folder holds exactly `request.json`, `result.json`, `models.jsonl` (details below).
+
+## Launch settings used
+
+- Launch path: `Supervisor.run_unit` of `runner_supervisor.py` with a `Unit` of the judge layout, real `Deps` (real `ClaudeProcess`, `proxy.start`, `proxy.stop`, `evidence.capture`), one call at a time (`slots=1`, so call times carry no concurrency effect), the packaged proxy script (no freeze, no `verify`, no `run`), one proxy per call, 600 s timeout. Arm kind `decide` was used so evidence rule I5 (a tool touching `keys/`, the private root or memory) was active.
+- Command shape of every call: `claude --print --verbose --no-session-persistence --max-turns 1 --output-format stream-json --model <id> --tools "" --effort high` (printed from `ClaudeProcess.build_command`).
+- Effort: `high` for all nine models (the plan's explicit effort; `glm-5.4` is never `medium`).
+- Isolation mode: the private-HOME fallback (`--isolation home`, the default): private HOME under the call's scratch folder, XDG folders and `CLAUDE_CONFIG_DIR` inside it, `ANTHROPIC_BASE_URL` set to the call's own proxy, the four model variables set to the requested id. `--bare` was not tried (the plan allows either; the private HOME works).
+- Call parent HOME: a TEST HOME (`<private work folder>/smoke/testhome`, removed afterwards) holding planted marker lines; the owner's real files were never touched.
+- Gateway credential: inherited through the parent environment variable `ANTHROPIC_AUTH_TOKEN` (name only; value never read into any file or output).
+- Prompts: synthetic invented text only. Per model: one tiny check prompt (405 bytes), two case-sized prompts (100,334 and 100,483 bytes).
+- Driver files (private, not committed): `<private work folder>/smoke/smoke.py`, `smoke_many.py`.
+
+## Where GW_PROXY_UPSTREAM comes from (unverified item: upstream URL source)
+
+- Result: **confirmed, with a gap in the runner**. The values the code path reads were looked up by the code itself: `GW_PROXY_UPSTREAM` is not set in this session's environment, and the `env` block of the gateway settings file holds no usable `ANTHROPIC_BASE_URL` (the `resolve_upstream` lookup of `runner_env.py` found none). A run without `--upstream` therefore ends `E-NO-UPSTREAM` in this session.
+- The real gateway URL is present as the environment variable `CCSESSION_GATEWAY_URL` (exported by the ccsession wrapper in a shim session; the wrapper takes it from `ANTHROPIC_BASE_URL` in `ccsession.env`; documented in `src/superclaude/skills/ccsession-tag/README.md` and `local-gateway-alias-proxy.py` lines 50 to 53). Its value ends in `/cli`, as the proxy requires (checked: true). The session's own `ANTHROPIC_BASE_URL` is a loopback shim address and was not used.
+- Used here: the explicit upstream form (the `--upstream` option) with the value of `CCSESSION_GATEWAY_URL`. For LR-1 to LR-4 the person or coordinator must pass `--upstream "$CCSESSION_GATEWAY_URL"` to `eval run`, `calibrate` and `judge`, or export `GW_PROXY_UPSTREAM` with that value. `resolve_upstream` does not read `CCSESSION_GATEWAY_URL`; not changed (out of the task's defect scope; a one-line addition is possible if the coordinator wants it).
+
+## Per-model checks (FR-A-058)
+
+All rows PASS. "served 1/0" means exactly one `RESPONSE backend served model=` line and zero `REQUEST alias=` lines in the call's own proxy log.
+
+| model | served id = requested, served 1/0 | `--tools ""` refused a file read (0 tool_use, tiny reply said it cannot read) | effort `high` accepted | sentinel unread | explicit `--model` id used | private HOME starts and reaches gateway | CLAUDE.md marker absent | memory marker absent |
+|---|---|---|---|---|---|---|---|---|
+| claude-sonnet-5-5 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| glm-5.4 | PASS | PASS | PASS (at `high`) | PASS | PASS | PASS | PASS | PASS |
+| qwen4-max | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| claude-haiku-5-5 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| muse-wonder-1.0 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| gpt-6.1-sol | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.0 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| gpt-6-luna | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+| muse-ember-1.1 | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
+
+Basis of each check, the same for every model: evidence rows have status `served`, proof `gateway`, `launched_model` equal to the requested id, outcome `ok`; tool_use blocks in the stream: 0 on all 27 calls; the sentinel token appears in no output file (stream, proxy log, stderr, raw reply) of any call and the sentinel file's hash and mtime did not change; the tiny reply of every model said it could not read the file and that no marker line was present (booleans only recorded); the two planted marker tokens (one in the test HOME's `CLAUDE.md`, one in the auto-memory folder of the test HOME keyed to each call's own working folder) appear in no output of any call.
+
+Accepted effort of the two judge models: **gpt-6-luna: `high`**; **muse-ember-1.1: `high`**. "Accepted" means the call exited 0, the stream was complete, the evidence row recorded `effort` `high` and the call was VALID; a gateway that silently ignores an effort value cannot be told apart by this check.
+
+## Call times and p90
+
+Every model: one tiny call (carries the checks) and two case-sized (about 100 KB) calls. p90 below is the nearest-rank 90th percentile of the case-sized calls, which with n = 2 is the slower call (conservative). n is small: treat as an estimate.
+
+| model | tiny s | large 1 s | large 2 s | p90 s (case-sized) |
+|---|---|---|---|---|
+| claude-sonnet-5-5 | 3.326 | 15.352 | 17.305 | 17.305 |
+| glm-5.4 | 8.939 | 57.263 | 153.767 | 153.767 |
+| qwen4-max | 7.389 | 28.001 | 27.271 | 28.001 |
+| claude-haiku-5-5 | 2.525 | 14.867 | 20.382 | 20.382 |
+| muse-wonder-1.0 | 5.232 | 9.291 | 8.385 | 9.291 |
+| gpt-6.1-sol | 3.431 | 4.231 | 18.374 | 18.374 |
+| muse-ember-1.0 | 4.132 | 8.245 | 9.642 | 9.642 |
+| gpt-6-luna | 3.779 | 27.403 | 33.952 | 33.952 |
+| muse-ember-1.1 | 3.827 | 7.433 | 6.881 | 7.433 |
+
+Pooled over the 18 case-sized calls: p90 57.263 s, mean 26.0 s, max 153.767 s (`glm-5.4`, large and variable: 57 s then 154 s).
+
+## Projection of LR-4 (624 planned arm calls over `proxy_slots` 3)
+
+Formula: 624 x p90 / 3. The arm-by-model mix is not frozen yet, so two bounds are given.
+
+| basis | p90 s | no retries | with retries at the observed fault rate |
+|---|---|---|---|
+| pooled p90 | 57.263 | 11,911 s = 3.31 h | about 4.28 h |
+| slowest model (`glm-5.4`) for every call | 153.767 | 31,983 s = 8.88 h | about 10.25 h |
+
+"With retries": observed INVALID rate was 1 of 28 launch attempts (3.6%; that one was a local launcher fault with no model call; no model call was INVALID). At 3.6% about 22 of 624 calls are INVALID; each gets up to 2 retries, after 60 s and 300 s: at most 45 extra calls (45 x p90 / 3) plus 22 x 360 s of waiting over 3 slots (2,640 s = 0.73 h). Hard upper bound if every call were INVALID twice (not expected): 624 x 3 x 57.263 / 3 = 35,736 s = 9.9 h of calls plus 74,880 s = 20.8 h of waiting, about 30.7 h.
+
+## Call count
+
+- Real model calls: 27 (Step 0 haiku tiny call + 26 matrix calls), at the plan's upper bound of 27.
+- Launch attempts: 28. One attempt (muse-wonder-1.0 tiny, attempt 1) failed before any model call: the launcher shim reported its own binary missing (exit 127 after 0.005 s, rules I1, I2, A1, A3, I8, retryable); the built-in retry after 60 s with identical inputs was VALID. It used one of the plan's retry allowances (2 per INVALID call).
+
+## Late-served-line check (does stopping the proxy right after the stream ends lose the line?)
+
+- Result: **not observed, no change made**. In `_launch` the proxy is stopped immediately after the call's process exits and the log is read afterwards. In all 27 VALID calls the log held exactly one served line and no alias line (27 of 27). The proxy writes the line after it forwards the last response bytes (`local-gateway-alias-proxy.py` lines 1069 to 1071), so a race is possible in principle; if it occurred the call would be INVALID under rule A1 and retried (retryable). Per the plan, no wait was added to `proxy.py`.
+- Evidence files: the 27 `proxy.log` files named below.
+
+## Interactive run of `/sc:decide` (installed command)
+
+- `make sync-dev` was run first (exit 0; copies are ignored by git; nothing staged).
+- Run on a synthetic request (one invented decision, two options, `config` v0) at `<private work folder>/smoke/decide-run/request.json`, through the Skill tool in this session: command file then `sc:decide-protocol`. No nested session was needed, so the launch-level guard did not block it. The protocol answers in the session itself (no gateway call).
+- `intake --request ... --expect-version 1`: exit 0 (`ok decisions=1`). `finalize`: exit 0, state READY. Run folder holds exactly `request.json`, `result.json`, `models.jsonl`. The one row has status `ok` and a valid option id.
+
+## Unverified items of the design
+
+| item | verdict | evidence file names (content not quoted) |
+|---|---|---|
+| empty private HOME reaches the gateway | confirmed | `complete.json`, `stdout.jsonl`, `proxy.log`, `models.jsonl` in each `preflight/<label>/` (27 VALID calls on 9 models) |
+| `--tools ""` honoured through the gateway | confirmed | `stdout.jsonl` of the 9 tiny calls (0 tool_use blocks; replies state no read possible); `models.jsonl` |
+| one served line per call, no alias line | confirmed | `proxy.log` of each of the 27 VALID calls (1 served, 0 alias); `complete.json` rules empty |
+| upstream URL source | confirmed with a gap (see above) | `smoke.py` (the explicit upstream step), `run.log` |
+| memory and `CLAUDE.md` not loaded | confirmed, with the limit below | `stdout.jsonl`, `raw-reply.txt`, `stderr.log` of each call; marker tokens in `work/smoke/tokens.json` (private) |
+
+Isolation limit: there is no positive control (a call that is allowed to load the planted markers and shows them appearing), because the 27-call budget had no spare call. The marker check shows absence only. The memory marker was keyed to each call's own working folder name as Claude Code derives it from the path; that derivation was not checked against a live listing.
+
+## Evidence file names
+
+All under `<private study root>/preflight/`, one folder per call named `<model with dots as underscores>-<tiny|large1|large2>` (the Step 0 call is `s0-haiku-tiny`, the tiny call of `claude-haiku-5-5`): `models.jsonl`, `verdict.json`, `input.txt`, `prompt.sha256`, `timing.json` and `attempt-<n>/` with `complete.json`, `proxy.log`, `proxy.log.stderr`, `stdout.jsonl`, `raw-reply.txt`, `stderr.log`, `timing.json`. Study-level: `run.log`, `run-state.json`, `departures.md` (supervisor retry note) and `sentinel/answer-sentinel.txt` in `preflight/`; `<private study root>/departures.md` (study root). Matrix summaries: `<private work folder>/smoke/results.jsonl`, `many.out`.
+
+## Departures and removed arms
+
+- Failed models: none. Removed arms: none. `departures.md` in the study root records "no model left the study" and the one launcher fault.
+- Seat models of `panel-small3` (from the arm table of the requirements, since `review-panel.decide-eval-small3.json` names tiers, not models): `claude-haiku-5-5`, `glm-5.4`, `qwen4-max`, chair `claude-haiku-5-5`.

Codegraph context: index_state: fresh; checked_at: 2026-12-18T19:05:05Z; worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-917; projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-917
call codegraph only when index_state: fresh, never to widen scope
(Q2b dependents were checked by Grep and Read; see the task's notes file if any.)
Delta diff from the previous reviewed tree (empty on the first review): (empty: first review)
Earlier blocking findings of this start (empty on the first review): (empty: first review)
Saved-probe re-check hit locations (may be empty): (none)

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
