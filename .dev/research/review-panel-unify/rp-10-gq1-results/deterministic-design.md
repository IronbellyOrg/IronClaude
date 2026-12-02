# Deterministic changes for the G-Q1 pilot findings: design (issue 1007)

Date: 2026-12-02. Input: `deterministic-alternatives.md` and `debug-log.md` (P1, P2, P5, P6) in this folder. This is a design only; nothing in it is implemented yet.

Grounding: `index_state: fresh` (one `codegraph_status` at 16:30Z, 0 files changed since the index); design reads were done with Read and Grep, no codegraph lookup was needed, so no graph row is quoted. Every `file:line` below was read in this session.

## 0. Scope and decisions already taken

- Two changes. **Change 1** is in the repo (a gate in code). **Change 2** is in the eval harness only (a `Stop` hook guard).
- Rule (g) "Run to the end" is removed from the skill once Change 2 is in (it asks the model to do what the hook enforces, and it sits on the panel text only). Rule (h) "Record every attempt" is corrected and shortened to a pointer at the gate.
- Contract 1.9.0, `contract.py`, `panel_lint.py`, the verdict tests and the default engine (`legacy`) are unchanged.
- Files outside the issue's allowed list that this design touches: `src/superclaude/cli/review/manifest.py` and `tests/review/test_review_manifest.py`. The owner asked for deterministic changes after reading the alternatives; the PR body must say so.
- Change 2 is a departure from the frozen rule's "one fresh process, no help" (a fixed message is shown to the model when it tries to stop early). It is symmetric for both arms. Owner ruling pending: **departure 6**. It is not applied to the 12 runs already finished.

## 1. Change 1: the manifest gate

### 1.1 Facts (read)

- `advance_stage(m, stage, payload)` is at `src/superclaude/cli/review/manifest.py:277`. It raises `Invalid`, `OutOfOrder` or `Conflict` (classes at lines 71, 75, 83).
- `record_attempt` (`manifest.py:331`) accepts attempts only for `PER_REVIEWER_STAGES = ("dispatched", "collected", "calibrated")` (line 53), only while the stage is open: `if stage in m["stages"] or _next_state(m["state"]) != stage: raise OutOfOrder` (line 371). So a missed `collected` attempt cannot be recorded after `collected` is committed.
- `COMPLETIONS = ("complete", "truncated", "invalid", "failed", "timed_out")` (line 52). `reviewers_complete` counts reviewers whose latest `collected` attempt is `complete` (`_recount`, line 269).
- The manifest records the engine in `m["t2_engine_effective"]` (`manifest.py:127`); the `resolved` stage stores `m["reviewers_resolved"]` (line 316).
- Existing tests that use the panel engine value only advance to `resolved` (`tests/cli/reflect/test_panel_engine.py:86,116`); the manifest tests walk all stages with the default engine `shadow` (`tests/review/test_review_manifest.py:fresh()`), so the gate does not change any existing test.

### 1.2 Interface

In `advance_stage`, after the order check and before the stage is stored, add:

```
if stage == "collected" and m.get("t2_engine_effective") == "panel":
    recorded = {a["reviewer_id"] for a in m["attempts"] if a["stage"] == "collected"}
    resolved = m.get("reviewers_resolved") or 0
    if len(recorded) < resolved:
        raise Invalid(<message>)
```

Message (one line, fixed text): `collected needs a recorded attempt for every resolved reviewer: {n} recorded, {resolved} resolved; record each missing one with: superclaude review manifest advance --out <dir> --stage collected --reviewer-id <id> --attempt-id 1 --completion complete (use the reviewer_id values of panel/resolution.json)`.

Properties:

- Any recorded completion counts (`failed`, `timed_out` and so on), so a reviewer that really failed can still be recorded and the run can degrade to the N=2 floor; a reviewer never recorded blocks. The count of complete reviewers stays honest in `reviewers_complete`.
- Restricted to `t2_engine_effective == "panel"`: shadow and legacy manifests are unchanged.
- An identical replay of an already committed `collected` stage returns before the gate (existing code at line 294), so resuming a finished run does not fail.
- The CLI wrapper (`manifest_cmd.py`) already turns `Invalid` into a non-zero exit with the message; no change there.

### 1.3 Tests (`tests/review/test_review_manifest.py`)

1. A panel manifest walked to `dispatched` refuses `collected` with no attempts (`mf.Invalid`, message names `0 recorded, 3 resolved`).
2. The same manifest accepts `collected` once every resolved reviewer has a recorded attempt, including one recorded as `failed` and one as `timed_out`.
3. Two of three recorded: refused; the third recorded: accepted.
4. A shadow manifest and a legacy manifest advance `collected` with no attempts (unchanged).
5. `reviewers_complete` stays 2 when one of three attempts is `failed` (the gate counts attempts, not completes).
6. A replay of the committed `collected` stage on a panel manifest still returns `False`.
7. CLI: `review manifest advance --stage collected` on a panel manifest with no attempts exits non-zero and prints the message.

### 1.4 Skill text (`SKILL.md` section 4.3a, panel block, only)

Rule (h) is replaced by a short pointer, no rule the model has to remember:
`- **(h) Record every attempt.** For each reviewer kept, record its attempt with --reviewer-id (the reviewer_id of panel/resolution.json), --attempt-id 1 and --completion, for the dispatched stage and for the collected stage; advancing collected is refused until every resolved reviewer has a collected attempt (a failed reviewer is recorded as failed).`
`tests/cli/reflect/test_panel_engine.py`: the (h) test checks this wording, the three flags on the command, and that the text no longer says "before you advance `calibrated`".

### 1.5 Acceptance

- The 7 tests above pass; the whole manifest and panel test files pass; `make lint`, `make verify-sync` and the G-A gate pass.
- A replay of run `u02`'s manifest (`attempts: []`, `reviewers_resolved: 2`) through `advance_stage` raises `Invalid`.

## 2. Change 2: the `Stop` hook guard (harness only)

### 2.1 Facts (documentation check done: `stophook-facts.md` in this folder; installed binary 2.1.334, not tested)

- **From the logs:** the early stops end a turn with `stop_reason end_turn` and exit 0 while background agents work (`t02-a1`, `l03-a1`, `l04-a1`: the last message says "I'm waiting for ..."), or right after a finished debate with a "Next is Wave 5" message (`r01-a1`); runs that did not stop reached `REPORT.md`.
- **From the documentation (F2):** a `claude -p` run waits for background subagents only until **10 minutes of continuous idle waiting** have passed, then stops and drops the partial result; `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` waits without that cap. The Wave 4 debate runs 15 to 25 minutes in the background, so this cap is a documented, likely cause of the "I'm waiting" stops. It does not explain `r01-a1` (nothing was pending; the model ended its own turn).
- **From the documentation (F1, F3):** project `Stop` hooks run in `-p` mode without a trust prompt; the Stop input carries `background_tasks`; blocking works with exit 0 plus `{"decision":"block","reason":...}` (recommended) or exit 2 plus stderr; Claude Code's own cap is 8 consecutive continuations, reset by any tool call.
- **Unverified:** that either mechanism fixes the runs on this binary; the trial in 2.6 is the test. Both mechanisms are kept because they cover different stops.

### 2.1a Part A: the wait-ceiling variable (no hook, no message)

The runner exports `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` to every `claude` process (done in `run-set-n.sh`, and in `run-set-h.sh`). The per-run limit of 7200 s (`timeout`) still bounds the run. It changes no prompt and no model-visible text; it asks the platform to keep waiting for the debate agents. Applied to both arms. It covers the "I'm waiting" stops.

### 2.1b Part B: the Stop-hook guard (below) covers the stops where nothing is pending (`r01-a1`).

### 2.2 `stop-guard.sh`

Path: `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard.sh`. Input: the hook JSON on stdin (it reads `background_tasks`; `stop_hook_active` is recorded, not relied on). Environment: `GQ1_OUT` (the run's output folder, set by the runner), `GQ1_STOP_FORM` (`json` by default, as the documentation recommends; `exit2` kept as the alternative).

```
done = -s "$GQ1_OUT/REPORT.md" and -s "$GQ1_OUT/return-contract.yaml"
if done: exit 0                                      # allow the stop
if the stdin JSON has a non-empty background_tasks array: exit 0   # work is pending; the platform waits for it (Part A), do not fight it
n = number in "$GQ1_OUT/../stop-guard.count" (0 if absent) + 1; write it back
log "<utc time> block <n> of 6: REPORT.md or return-contract.yaml missing" to "$GQ1_OUT/../stop-guard.log"
if n > 6: log "gave up after 6 blocks"; exit 0       # the cap: the run can end and will fail the validity check
message = "The reflect run is not finished: REPORT.md or return-contract.yaml is missing in the output folder. Continue with the next wave now, and do not stop until both files exist."
exit2 form: print message to stderr, exit 2
json form:  print {"decision":"block","reason": message} to stdout, exit 0
```

- The message is fixed text and the same for both arms.
- The hook needs no model, no network and no tool; it only reads two paths.
- A stop caused by an error of the run itself (for example the process is killed) is not a Stop-hook event and is unaffected.

### 2.3 Registration

The runner writes the sandbox `.claude/settings.json` (today `{}`) before the sandbox snapshot commit, so it becomes the committed baseline and does not trigger the P6 "tracked file changed" check:
`{"hooks":{"Stop":[{"hooks":[{"type":"command","command":"/home/coder/workspaces/worktrees/IronClaude/issue-1007/.dev/eval-workspaces/tasklist-review-panel/20261202-gq1/stop-guard.sh"}]}]}}`
The runner exports `GQ1_OUT=<run folder>/out` and `GQ1_STOP_FORM` to the `claude` process. Sandbox only; the repo's own `.claude/settings.json` is not touched.

### 2.4 Runner variant `run-set-h.sh` (set name AH)

- Based on `run-set-n.sh` (own sandbox folder, own home, sandbox-status capture, session persistence on).
- Differences: writes the hook settings; exports `GQ1_OUT`, `GQ1_STOP_FORM` and `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`; keeps the guard's count and log next to each run folder; the preflight requires that the synced skill copy has **no** `(g) Run to the end` line and has the corrected (h) line; the status line carries the number of blocks the guard made for each run.
- Runs: 2 panel runs `h01`, `h02`, S1 spec, anthropic-only, `--reviewers 2`. Wrapper `run-A-panel-trial-3.sh`; status `status-A-panel-trial-3.tsv`.
- No resume of the earlier trial runs: they stay as recorded.

### 2.5 Skill text change tied to Change 2

Rule (g) is removed from the panel block. Its test becomes a test that the panel block does **not** carry a headless-only workaround sentence and still carries (h). If the trial in 2.6 fails, rule (g) is restored from the commit `b7f445e7c` and the resume loop (alternative B2) is designed next.

### 2.6 Acceptance trial

- Both `h01` and `h02` reach `REPORT.md` and `return-contract.yaml`, pass the frozen validity check (reviewers sonnet and haiku, `reviewers_complete` 2, `t2_engine_effective: panel`), and the sandbox check is clean.
- The block log shows whether the guard fired. Both outcomes are informative: fired and recovered (the guard works), not fired (the stop did not happen this time; one clean run is not proof), fired up to the cap (the hook does not work in this mode).
- `h01` and `h02` count toward the pilot only if the owner rules that departure 6 is accepted; they are reported separately either way.

## 3. What is verified and what is not

| Item | Status |
|---|---|
| `advance_stage` and `record_attempt` lines and rules in 1.1 | Verified by reading the code in this session |
| No existing test advances a panel manifest past `resolved` | Verified by Grep (only `test_panel_engine.py:86,116`) |
| The early stop also happened on the legacy arm | Verified from the logs (`l03-a1`, `l04-a1`) |
| A `Stop` hook runs in `claude -p` with background agents and can continue the session | **Unverified**; documentation check pending; the trial decides |
| The hook form (exit 2 or JSON) | **Unverified**; both supported behind `GQ1_STOP_FORM` |
| Project hooks run under bypassPermissions in headless mode | **Unverified** |
| The model keeps going after the guard's message | **Unverified**; the trial decides |
| Rule (h) as rewritten makes the model record attempts | **Unverified**; the gate makes a skip fail loudly, which the rule alone did not |

## 4. Order of implementation

1. Gate in `manifest.py` and its 7 tests (Change 1.2, 1.3).
2. Skill text: rewrite (h), remove (g), update their tests (1.4, 2.5); `make sync-dev`, the G-A gate, commit, plain push.
3. `stop-guard.sh`, `run-set-h.sh`, `run-A-panel-trial-3.sh` and a script test of the guard (fed a temporary output folder with and without the two files) (2.2 to 2.4).
4. Hand the trial script to the coordinator to start (the launch level does not allow starting processes); report the result.
