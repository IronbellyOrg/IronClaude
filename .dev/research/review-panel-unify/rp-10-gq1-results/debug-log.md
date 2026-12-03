# G-Q1 debug log (issue 1007)

Started 2026-12-02. One entry per problem hit while trying to run the panel arm, the gateway panel, and the harness around them. Owner words (coordinator chat, 2026-12-02): "Record all debugging steps needed to run the tests properly and then add those details to the new issue about defaulting to gateway and ensure that the details of the necessary fixes are in that issue and implemented." Each entry says whether the fix belongs in the repo (file and line) or only in the sandbox harness. Status words: FIXED (the step made it work), OPEN (cause known, fix not made), UNKNOWN (cause not proven).

Paths are under `/home/coder/workspaces/worktrees/IronClaude/issue-1007/`. `G` = `.dev/eval-workspaces/tasklist-review-panel/20261202-gq1`.

## Panel arm

### P1. The first panel run ends after Wave 4 with no REPORT.md (UNKNOWN)

- **Complexity: medium.** The cause is not provable from the logs (the transcript was not saved), so any fix is a guess until a controlled repeat; that needs a trial, not a one-line edit.
- **Action (2026-12-02):** `/sc:troubleshoot --fix` run, report at `.dev/troubleshoot/bug-panel-arm-stops-after-wave4-20261202163040/REPORT.md`: diagnosis UNDETERMINED, status partial. Conditional fix proposed and NOT applied: a "do not end your turn after `debated`" sentence in `SKILL.md` step 7 (line 346) plus an "ends only after REPORT.md, return-contract.yaml and the published stage" sentence near EV-1 (line 714), labelled checkpoints in line 338, and a wording test. Waiting for the 2-run panel trial (`status-A-panel-trial.tsv`) before applying it. **UPDATE 2026-12-02 16:43Z, the stop repeated:** the first panel trial run `t02` (`G/set-AT/runs/invalid/t02-a1`, attempt 1) also ended with no `REPORT.md`, this time in the middle of Wave 4: its last message is "Both Round-1 advocates have now reported. The merge agent still has to run its remaining rounds ... I'm waiting for that.", `stop_reason end_turn`, `terminal_reason completed`, 1 turn of 3.3 s (a turn started by a background-agent notification), `subagent_stats` 8 spawned, 8 started in background, `max_depth 2`; `adversarial/` was still being written at 16:43:08. Both panel runs so far (2 of 2) ended the session while the debate agents were still working, and both legacy runs so far (`r02`, `l02`) completed. Strengthened candidate cause: the model ends a turn with a "waiting" or status message while background agents are pending, and the headless `-p` session then ends. This matches the alternative the analyst named. Strengthened candidate fix (skill text only, not applied): tell the orchestrator that in a headless run it must not end its turn while a child agent has not reported and that the Wave 4 debate runs to the end before any status message; and that the run ends only after `REPORT.md`, `return-contract.yaml` and the `published` stage. **Counter-evidence 2026-12-02 17:01Z:** the other first-trial run `t01` (old text, no rule (g)) ended VALID in 34.7 minutes with a report, reviewers sonnet and haiku. So on the old text the panel arm stopped early in 2 of 3 runs (`r01-a1`, `t02-a1`) and completed in 1 (`t01`): the stop is frequent but not certain, which fits a model-side turn end and not a deterministic fault in the engine, and a clean 2 of 2 on the second trial is weaker evidence than it looks.

**CORRECTION 2026-12-02 17:04Z, P1 is not panel-specific:** the legacy run `l03` (`G/set-AL/runs/invalid/l03-a1`) also ended with no `REPORT.md`, with the same pattern in Wave 4: last message "The Wave 4 adversarial merge is running in the `debate-orchestrator` agent. When it finishes, I'll check on disk ... I'll hold Wave 5 ... until then." (`end_turn`, `completed`, 5 turns, 41 s: a turn started by a notification). So the early stop hits both engines so far: panel 2 stops in 3 runs, legacy 1 stop in 4 (`r02`, `l01`, `l02` completed). Candidate cause: in a headless `claude -p` run the process ends when the model ends a turn, even while background agents work; in an interactive session the same "I'm waiting" message is harmless, because the notification starts the next turn. That makes P1 a **harness artifact**, not an engine defect, and the fix belongs in the harness: when a session exits with no `REPORT.md`, resume the same session (`claude -p --resume <session id>`, which needs session persistence) with a continue message, at most 2 times, the same for both arms. That departs from "one fresh process per run" and needs an owner ruling (departure 6). Consequence for rule (g) below: it is a headless-only workaround on the panel text only, which tilts the comparison; decide after trial 2 whether to keep it.
**Applied 2026-12-02 16:5xZ (coordinator order "apply it and run the trial again"):** commit `b7f445e7c`, pushed. It adds rule **(g) Run to the end** to the panel block of `SKILL.md` (section 4.3a; only the panel block, so the legacy and shadow text and EV-1 are unchanged: the shadow-confinement test allows changes only in the listed sections, which is why the Wave 4 section was not edited), and a wording test `test_the_panel_block_tells_a_headless_run_not_to_end_a_turn_early`. G-A gate: `make lint`, `make verify-sync`, 1325 tests pass. Second trial: `G/run-A-panel-trial-2.sh` (2 panel runs `u01`, `u02`, transcript kept, status `status-A-panel-trial-2.tsv`). Whether the rule works is decided by that trial, not by the test. New facts from the troubleshoot run: both the panel and legacy runs show `origin.kind: task-notification`; the panel run had `max_depth 2` with 5 agents started by agents (a `debate-orchestrator` in Wave 4), the legacy run `max_depth 1`.

- **Symptom:** run `r01` (panel, S1 spec) took 39 minutes and ended with no `REPORT.md`. Its last message was "Wave 4 is done ... Next is Wave 5."
- **Evidence:** `G/runs/invalid/r01-a1/session.json` (`stop_reason: end_turn`, `terminal_reason: completed`, exit 0, 13 turns, 0 permission denials); `G/runs/invalid/r01-a1/out/audit.log` (last row is Wave 4 at 16:11:22Z; no Wave 5 row); `G/status.tsv` line for `r01`.
- **Cause:** the headless session ended its turn by itself after the Wave 4 debate. Nothing crashed or timed out. The legacy run `r02` in the same harness went through all waves (17 turns, 15 minutes), so it is not the harness. Not proven why the panel arm stopped: the panel prose has more steps (manifest, re-ask, clustering) and ends the long Wave 4 debate with a message that reads like a hand-off. A single stop is also possible by chance.
- **Fix that made it work:** none yet. Candidates, to be tried with the two-run trial `G/run-A-panel-trial.sh`: (a) run it again unchanged to see whether the stop repeats; (b) a one-line instruction in the run's prompt "continue through Wave 5 and write REPORT.md before you stop" (a departure from the rule, needs the owner); (c) a skill line at the end of the panel block and at the end of Wave 4 that says the run is not complete until `REPORT.md` and `return-contract.yaml` exist.
- **Belongs to:** unproven. If (c) works it is a repo change in `src/superclaude/skills/sc-reflect-protocol/SKILL.md` (panel block, line 351 to 367, and the Wave 4 text near line 686). If only (b) works it is a harness prompt change.

### P2. Reviewer 1's findings block came back with the wrong fence label (FIXED in the repo)

- **Complexity: super simple.** One sentence in one brief line plus one pinning test.
- **Action (2026-12-02):** fixed in commit `4da8c2802` (pushed): `refs/reviewer-spec.md` line 39 now says (the code fence's label is exactly "findings-v2", never "json"), and `tests/cli/reflect/test_panel_engine.py::test_the_brief_line_names_the_findings_v2_fence_label` pins it. The sentence uses plain quotes because backticks inside the line break the existing brief-line test. G-A gate: `make lint`, `make verify-sync` and 1324 tests in `tests/cli/reflect`, `tests/review`, `tests/skills/test_codegraph_adoption.py`, `tests/unit/test_cli_install.py` pass.

- **Symptom:** the panel arm needed a re-ask. `review cluster` listed reviewer-1's block as invalid; reviewer-2's was valid.
- **Evidence:** `G/runs/invalid/r01-a1/out/panel/notes.md` (reviewer-1 block entry), `G/runs/invalid/r01-a1/out/panel/_bak/reviewer-1.first-attempt.md.bak`, `audit.log` row `3D.reask` at 15:47:08Z.
- **Cause:** the brief line that asks for the block says "one fenced findings-v2 block" but does not say the fence must be labelled `findings-v2`. Reviewer 1 labelled it `json`; reviewer 2 used `findings-v2`.
- **Fix that made it work:** the orchestrator re-asked a fresh reviewer to re-emit the block with the right label (cost: about 4 minutes and one more call; the first reviewer could not be resumed, "No transcript found").
- **Belongs to:** the repo. `src/superclaude/skills/sc-reflect-protocol/refs/reviewer-spec.md` line 39: change "one fenced findings-v2 block" to "one block in a code fence whose label is exactly `findings-v2`". The test that pins the brief line is in `tests/cli/reflect/` (it quotes the line).

### P3. Panel arm resolves 2 reviewers when 3 are requested (not a defect, recorded)

- **Complexity: super simple (no change needed).** Intended behaviour (rule D5).

- **Symptom:** `reviewers_requested=3`, `reviewers_resolved=2` with `--reviewers 3`.
- **Evidence:** `G/runs/invalid/r01-a1/out/panel/notes.md`, `panel/resolution.json`; `superclaude review panel resolve --template @wonsol --env anthropic-only --strict-distinct --run-id x` gives sonnet and haiku only.
- **Cause:** in `anthropic-only` the third `@wonsol` slot (tier5c) has no model after the stand-ins ("no model available for tier5c after exclusion"). The design (rule D5, owner decision d5) allows N=2.
- **Fix:** none needed. Set A therefore passes `--reviewers 2` on both arms so both have the same two reviewers.
- **Belongs to:** nothing to change.

### P4. The debate (Wave 4) is slow and ends not converged (observation)

- **Complexity: super simple (no change needed).** An observation about the unchanged legacy debate; nothing to fix on this branch.

- **Evidence:** `audit.log` of `r01-a1`: Wave 3D at 15:47:57Z, Wave 4 at 16:11:22Z (23 minutes); `adversarial/merged-verdict.yaml`: convergence 0.79 against 0.80, `judge_identity=unknown`.
- **Cause:** the legacy debate runs real subagent advocates over 40 findings. This is the unchanged legacy path. No change planned; it matters for run time: a panel run takes about 40 minutes, a legacy run about 29.

### P5. A panel run finishes but the manifest says no reviewer completed (OPEN; new 2026-12-02 17:26Z)

- **Complexity: medium** (cause is model compliance with a prose step; any fix is a guess until a repeat). Not yet sent to `/sc:troubleshoot`: waiting for the coordinator's go.
- **Symptom:** trial-2 run `u02` (attempt 1) went through every wave and wrote `REPORT.md` and `return-contract.yaml` (so rule (g) of P1 did not get in its way), but the check of the frozen rule failed it: "reviewers_complete [0], below 2".
- **Evidence:** `G/set-AU/runs/invalid/u02-a1/out/panel/manifest.json`: `"reviewers_complete": 0, "attempts": []`, while `panel/resolution.json` has 2 reviewers and `reviewer-cards/` holds both cards; the valid run `G/set-AT/runs/t01/out/panel/manifest.json` has `reviewers_complete: 2` and four attempt records (`dispatched`, `collected`). `G/status-A-panel-trial-2.tsv` line for `u02`.
- **Cause (probable, not proven):** shadow step 3 (`SKILL.md` line 342) says to record each reviewer attempt with `superclaude review manifest advance --stage dispatched --reviewer-id <id> --attempt-id <n> --completion <state>` and again for `collected`; in `u02` the orchestrating model skipped those per-attempt calls and only advanced the stages. Nothing in the skill makes the manifest check fail at that point.
- **Effect:** under the frozen rule (section 4, validity) such a run is INVALID and is re-run once; it also hides a working panel run from the count.
- **Belongs to:** the skill text (`SKILL.md` section 4.3a, step 3 or the panel block), if a fix is made; or the harness validity check if the owner decides that the cards and `resolution.json` are enough proof (a change of the frozen rule, owner decision).

- **Action (2026-12-02, owner chose option A):** troubleshoot pass done, lean (one read of the saved transcript; no Tier 2). **Cause proven from the transcript** `G/set-AU/home/.claude/projects/-tmp-gq1-sb-AU-u02-a1/dd21e8c6-6bfb-466b-85b4-ead3cee3e783.jsonl`: the model ran `superclaude review manifest advance --out $OUT --stage $s` in a loop (and for `calibrated`, `clustered`, `debated`), never with `--reviewer-id`, `--attempt-id` or `--completion`, although it had printed `advance --help` and so saw those options. Reclassified **super simple** (proven cause, one sentence plus a test). Fixed in commit `dd0f8488a` (pushed): rule **(h) Record every attempt** in the panel block of `SKILL.md` names the per-reviewer `dispatched` and `collected` calls with the three flags and the `reviewers_complete` check before `calibrated`; test `test_the_panel_block_tells_the_orchestrator_to_record_every_attempt` also checks that the three flags exist on the manifest command. G-A gate: lint, verify-sync, format check of the test, 1326 tests pass. Effect not verified: only a trial run shows whether the model now records the attempts.

### P6. Runs fail the sandbox check "a tracked file of the sandbox changed" (OPEN, cause unknown; new 2026-12-02 17:33Z)

- **Complexity: medium** (cause unknown; the sandbox is deleted after each run, so the changed file was not kept).
- **Symptom:** `l03` attempt 2 (legacy, 17:31:40Z) and `u01` attempt 1 (panel, 17:33:07Z) otherwise passed every check (report, reviewers) but were marked INVALID because `git status --porcelain --untracked-files=no` on the sandbox was not empty after the run. Earlier valid runs passed this check.
- **Evidence:** `G/status-A-legacy.tsv` and `G/status-A-panel-trial-2.tsv`. The `u01` transcript (`G/set-AU/home/.claude/projects/-tmp-gq1-sb-AU-u01-a1/`) shows no Edit or Write on a file inside the sandbox repo (only scripts under `/tmp/gq1-sb-AU/scripts-u01/` and files under `out/`), so the change did not come from a file edit by the model.
- **Candidate causes (unproven):** a tool run inside the sandbox rewrote a tracked file (the session ran `uv run` 50 times; the sandbox has no `uv.lock`); or Claude Code itself rewrote the tracked `.claude/settings.json` (`{}`).
- **Fix (harness, made for the part scripts only):** `run-set-n.sh` now keeps `sandbox-status.txt` and `sandbox-diff.txt` in the run folder and puts the first 160 characters of the status into the verdict, so the next occurrence names the file. The running scripts (`run-set.sh`, `run-set-u.sh`) cannot be edited while they run.
- **Belongs to:** harness, unless the changed file is a repo file the skill or CLI rewrites (then a repo issue).
- **Cause found (2026-12-02 19:17Z, trial 3 legacy run `l07` attempt 2):** the kept sandbox diff (`G/set-AL/runs/l07/sandbox-diff.txt`) shows the reflect skill's own Wave 5 memory write: it appended a lesson to the tracked file `docs/memory/reflect/deviation-patterns-OrcaCLICommandRefactor-Specs.md` (SKILL.md section 9 persist step). That is normal skill behaviour, so the check marked runs that did the whole job as invalid. **Fixed (harness, departure 7, owner "Yes" 2026-12-02 19:28Z):** `gq2.py tracked-bad` ignores tracked changes under `docs/memory/reflect/`; `run-set-h.sh` uses it. `l07` attempt 2 re-checked VALID. `l03` and `u01` attempt 1 could not be re-checked (sandboxes deleted; `u01` is valid on attempt 2). Status: FIXED.

## Gateway panel (set B)

### G1. The skill hardcodes the Claude-only environment in both resolve calls (OPEN, worked around in the sandbox only)

- **Complexity: super simple** (by the analyst's reading): two text edits in `SKILL.md` (lines 340 and 362) plus one test, but **it belongs to issue 1086**, so it is classified, not changed on this branch. Analysis by `troubleshoot-analyst` (lens system-architect), 2026-12-02: `panel_cmd.py:115` passes `--env` straight to `select_env` (`panel.py:505-514`), which returns an explicit `--env` first, so `$SUPERCLAUDE_REVIEW_ENV` is never read for these calls; the only two source hits of the literal are those two lines. The sentence in line 362, "With `--env anthropic-only` the resolution can hold fewer than 3 reviewers (2 ...)", also becomes wrong. Tests that pin the flag: `tests/cli/reflect/test_shadow_skill_contract.py:244-246` (the `RESOLVE` constant), `tests/cli/reflect/test_shadow_exit_script.py:27`, `tests/cli/reflect/test_panel_engine.py:260`. Needed: drop `--env anthropic-only` in both lines, say the environment comes from `$SUPERCLAUDE_REVIEW_ENV`, then `T3Model01`, else anthropic-only; reword the 2-reviewer sentence; a test that `SKILL.md` has no `--env anthropic-only`; keep the fixture test resolving. Not verified: whether any `plugins/` copy of the skill carries the literal.
- **Is it needed for issue 1007?** No. Issue 1007 ships the opt-in engine, which resolves in anthropic-only; the sandbox patch (departure 5) is enough for the eval. Not changed on this branch.

- **Symptom:** `SUPERCLAUDE_REVIEW_ENV=gateway` has no effect on which reviewers the panel steps resolve.
- **Evidence:** `src/superclaude/skills/sc-reflect-protocol/SKILL.md` line 340 (shadow step 1) and line 362 (panel block, difference (a)): `review panel resolve ... --env anthropic-only`.
- **Cause:** the skill text names the environment instead of reading `SUPERCLAUDE_REVIEW_ENV` (the CLI's own default reads it, `superclaude review panel resolve --help`).
- **Fix that made it work (sandbox only):** `G/run-set.sh` (set B) rewrites both calls to `--env gateway` in the throwaway HOME copy `G/set-B/home/.claude/skills/sc-reflect-protocol/SKILL.md` before the runs; owner order, departure 5.
- **Belongs to:** the repo, in the follow-up issue about defaulting to gateway: `SKILL.md` lines 340 and 362 should say `--env <environment name from SUPERCLAUDE_REVIEW_ENV, default anthropic-only>`, with a test that no panel-step call hardcodes the environment.

### G2. The gateway environment has no launch map, and the panel block falls back to legacy (OPEN, predicted, not yet observed)

- **Complexity: complex.** The mechanism for starting a reviewer on a non-Claude model is undecided, it changes what `launch` means, and golden fixtures are pinned. **It belongs to issue 1086**; classified, not changed on this branch (not needed for issue 1007). Analysis by `troubleshoot-analyst`, 2026-12-02 (citations spot-checked by hand for `panel.py:505-514`, `153`, `608-609`, `699`): the gateway entry has `"launch": {}` (`review-tiers.default.json:30-35`); `panel.py:699` writes `launch.get(model)`, so every gateway reviewer gets `launch: null`; `validate_tiers` (`panel.py:364-368`) accepts an empty map. The check that every `launch` is sonnet, opus or haiku (`panel.py:153`) runs only for templates whose id starts with `reflect-` (`panel.py:608-609`), so `@reflect-pre` and the other `reflect-*` templates **hard-fail** in the gateway with "invalid reflect resolution", while `@wonsol` passes the CLI and is stopped only by the skill's prose rule (`SKILL.md:362(a)`, `:366(e)`), which is enforced by the orchestrating model, not by code. Tests that pin the launch map: `tests/cli/reflect/test_panel_engine.py:268`, `tests/review/test_review_panel.py:249,274`, `tests/review/test_review_panel_reflect_profile.py:184-187`, and the frozen fixtures `tests/review/fixtures/review-tiers.frozen-1.0.0.json:23` and `panel-golden-packaged-tiers.json`.
- **Mechanism (verified part):** the issue-915 route in `src/superclaude/skills/ccsession-tag/MODEL-TIERS.md:33-52` and the tier-file note: a project agent file with a literal picker id in its `model:` line, spawned with `Agent(subagent_type=...)` and no per-call `model` (the per-call enum is alias-only). Many agents already do this (`issue-worker-t3.md`, `issue-judge-t2.md`, `reflect-reviewer.md:6`). **UNVERIFIED:** named delivery of `muse-wonder-1.0` and `gpt-6.1-sol` (only `muse-ember-1.0` has a probe on record, 2026-11-30); whether `launch` could carry an agent name; whether the reviewer personas can sit on such agents; how an alias-pinned agent behaves on silent failover. Likeliest design: one agent file per gateway model, with `launch` carrying the agent's `subagent_type`.
- **What 1086 needs, in order:** (1) decide the launch mechanism; (2) set gateway `launch` per model in the tier file, bump the tier file version, refresh the golden and hash fixtures; (3) relax or branch the sonnet/opus/haiku check in `panel.py:153`, or keep `reflect-*` templates anthropic-only; (4) reword `SKILL.md` lines 362 and 366; (5) tests that gateway `@wonsol` resolves with non-null launches and that an unmapped model is still rejected.

- **Symptom (predicted):** `superclaude review panel resolve --template @wonsol --env gateway --strict-distinct --run-id x` prints the three models `muse-wonder-1.0`, `gpt-6.1-sol`, `muse-ember-1.0` with `launch: null`. Set B's gate run is expected to show `t2_engine_effective: legacy`.
- **Evidence:** `src/superclaude/cli/review/data/review-tiers.default.json` line 34 (`"launch": {}` in the `gateway` environment; the `anthropic-only` environment at line 40 maps each Claude model to `opus`, `sonnet`, `haiku`); the `gateway` note in the same file (line 31: "the exposed per-call model enum is alias-only"); `SKILL.md` line 366, difference (e): "A cell the panel cannot serve (gateway, a null `launch`, an unmapped model ...) runs the legacy rotation, records `t2_engine_effective: legacy` and `panel_fallback_reason`"; line 362: "every `launch` is `sonnet`, `opus` or `haiku`; a resolution that breaks one is rule D4".
- **Cause:** reflect starts reviewers as `reflect-reviewer` subagents with a model alias (`sonnet`, `opus`, `haiku`). There is no way in that call to name `muse-wonder-1.0` and the others. By design the panel engine does not serve the gateway and falls back to legacy.
- **Fix that made it work:** none. The owner order is to try it and not to use a different mechanism. The gate run (`G/run-B.sh`) will record the step that fails.
- **Belongs to:** the repo, follow-up issue. What would be needed: (1) a launch map for the gateway environment in `review-tiers.default.json` line 34 and a way for a reviewer to run on a non-Claude model (for example a picker id in the agent's `model:` line or the gateway aliases of tiers 1b to 5), (2) `SKILL.md` line 362 and 366 relaxed to the new launch values, (3) `validate_reflect_profile` and the panel check of difference (a) updated, (4) tests for each.

### G3. The environment default of `select_env` (OPEN, belongs to issue 1086; new 2026-12-02)

- **Complexity: super simple for the function and its tests; not simple in effect.** Classified, not changed on this branch.
- **Current behaviour (verified):** `src/superclaude/cli/review/panel.py:505-514`: explicit `--env`, else `$SUPERCLAUDE_REVIEW_ENV`, else `gateway` when `$T3Model01` is non-empty, else `anthropic-only`. In a ccsession gateway workspace that exports `T3Model01` the default is already the gateway; 1086's change matters only where it is unset.
- **Needed:** change the last `return` (line 514) to `"gateway"`, the help string at `panel_cmd.py:37`, and flip `tests/review/test_review_panel.py:331-341` (`test_select_env_precedence`, lines 340-341) and check `tests/review/test_review_cli.py:103-108`.
- **Order (analyst):** G2 must land before the default flips and before G1 removes `--env`; otherwise gateway reflect runs hard-fail on `reflect-*` templates or silently take the legacy fallback for `@wonsol`.

## Harness (needed to run the tests properly; sandbox only unless marked)

### H1. The `claude` command is a wrapper that overrides the model aliases (FIXED, harness)

- **Complexity: super simple.** Done in the scripts (rule (b): harness items are fixed in the scripts, not the repo).

- **Symptom:** `opus`, `sonnet` and `haiku` resolved to `claude-gw-tier1a`, `tier1b`, `tier2` instead of the pinned `claude-opus-5-5`, `claude-sonnet-5-5`, `claude-haiku-5-5`, so the first re-grade was INVALID.
- **Evidence:** `G/probe/probe.log` (alias calls served `claude-gw-...`; direct id calls served the asked id).
- **Cause:** the wrapper (ccsession) sets the three `ANTHROPIC_DEFAULT_*_MODEL` variables itself.
- **Fix:** call the real binary `/opt/nvm/versions/node/v24.22.2/bin/claude` with `ANTHROPIC_AUTH_TOKEN` from `LITELLM_API_KEY` and the three variables set to the pinned ids (`run-set.sh` function `cl`, plus a smoke call of each alias in preflight).
- **Belongs to:** harness. A repo note belongs in the eval docs: "never run a pinned-model eval through the wrapper".

### H2. The installed copies of the skills shadow the checkout's (FIXED, harness)

- **Complexity: super simple.** A per-set HOME in the scripts.

- **Symptom (avoided before it happened):** a headless session reads `~/.claude/skills`, which is an older copy without the panel engine.
- **Fix:** each set runs with its own throwaway HOME (`G/set-X/home`) that holds this checkout's `.claude/skills`, `agents` and `commands` (copies made by `make sync-dev`), and the sandbox's own `.claude` is reduced to `settings.json` `{}`. The preflight checks that the `.claude` copy has the panel engine.
- **Belongs to:** harness.

### H3. The rig's sandbox builder cannot test this engine (FIXED, harness, departure 1)

- **Complexity: medium (already done, and accepted by the owner).** A new sandbox build in the scripts; no repo change, so no troubleshoot run was needed.

- **Symptom:** `.dev/eval-workspaces/tasklist-review-panel/20261114-recipe-ledger/bin/build-sandbox.sh` builds old base commits, which lack the panel engine; its raw mode keeps `.dev/research` and `.dev/tasks` (answer keys, earlier reports).
- **Fix:** `run-set.sh` builds its own sandbox: `git archive HEAD` of this checkout, all of `.dev` removed, the spec put in as `inputs/spec.md`. The preflight checks that the `superclaude` command loads from the sandbox `src` (`PYTHONPATH`).
- **Belongs to:** harness; accepted by the owner, 2026-12-02.

### H4. Background-job limit counted inside a command substitution (FIXED, harness)

- **Complexity: super simple.** Two lines in the script.

- **Symptom:** the first ledger re-grade started all 88 calls at once; 33 of 44 defects got no grade and the verdict was INVALID.
- **Evidence:** `G/regrade/out/D06-B.err` and later: `timeout: failed to run command '/opt/nvm/versions/node/v24.22.2/bin/claude': No such file or directory`; 0-byte `*.attempt*.json` files; `G/status.tsv` lines of 15:26:31Z.
- **Cause:** `pool_wait` ran `jobs -rp` inside `$(...)`, where bash sees no jobs, so the limit of 2 never applied. Why the launch error read "No such file" is unproven (probably the 88 simultaneous starts).
- **Fix:** read the job list in the current shell (`jobs -rp >file`); keep valid earlier answers. Restarted 15:29Z; the re-grade then passed (`rp-10-gq1-results/ledger-regrade.json`, 18 blocking).
- **Belongs to:** harness.

### H5. `review panel resolve` needs a run id (FIXED, harness)

- **Complexity: super simple.** One argument in the script.

- **Symptom:** `Error: Missing option '--run-id'` in the preflight.
- **Fix:** the preflight passes `--run-id gq1-preflight`. Belongs to: harness.

### H6. The guard blocks any command that starts a Claude session (OPEN by design)

- **Complexity: super simple (no change needed).** A deliberate limit of this session's launch level; the coordinator starts the scripts.

- **Symptom:** the launched session may not start `claude`, `orca` or a terminal; it cannot run the scripts itself.
- **Fix:** the coordinator starts every script in a terminal; this session writes scripts and monitors the status files.
- **Belongs to:** none; recorded because it shapes the procedure.

### H7. The headless runs do not save the session transcript (OPEN, harness; new 2026-12-02)

- **Complexity: super simple.** Change two flags in `run-set.sh`; but it cannot be edited while the sets run (bash reads a running script as it goes), so it waits for the sets to finish.
- **Symptom:** the cause of P1 cannot be read from the logs.
- **Evidence:** `G/run-set.sh` runs `claude -p --output-format json --no-session-persistence`, and `G/runs/*/session.json` holds only the final result.
- **Fix (not yet made):** run the trial and later runs with `--output-format stream-json --verbose` into `session.jsonl` (and update `gq2.py` `result_obj` to read the last `result` line), so the last assistant turns are kept.
- **Belongs to:** harness.

### H8. The reviewer-card check read only an unindented `model_class` line (FIXED, harness)

- **Complexity: super simple** (one regex).
- **Symptom:** trial run `h02` attempt 1 (19:31Z) was INVALID with "reviewer cards 2 with model_class ['?', '?']" although the cards held `model_class: sonnet` and `model_class: haiku`.
- **Cause:** that run wrote each card with the class nested inside a `card: |` block (indented), and `gq2.py` matched `^model_class:` at the start of a line. Evidence: `G/set-AH/runs/invalid/h02-a1/out/reviewer-cards/*.yaml`.
- **Fix:** the pattern is now `^\s*model_class:\s*(\S+)`; the rule itself (exactly sonnet and haiku) is unchanged. `check-run` on `h02-a1` now prints VALID. The part running `h02` attempt 2 uses the fixed file from its next check.
- **Belongs to:** harness. A card layout that varies between runs is worth knowing for the reflect skill's own card format (UNVERIFIED whether it matters there).

### H9. Reviewer-type helper agents run on the gateway model, outside the pin (FIXED in the check by departure 9, 2026-12-02 19:57Z; the agent definitions are unchanged)

- **Complexity: medium** (changes what the pin covers).
- **Symptom:** `l08` attempt 2 and `l10` attempt 1 (both legacy) served `claude-gw-tier1b`, so `check-run` marked them INVALID ("outside the pinned set"). The owner first ruled to keep l08 invalid, then at 19:57Z "allow model": the model is allowed in the session ids and the four runs re-checked VALID.
- **Evidence:** `claude-gw-tier1b` appears in `modelUsage` of `G/set-AL/runs/invalid/l08-a2/session.json` (15,892 output tokens); `src/superclaude/agents/{reflect-reviewer,evidence-validator,confidence-calibrator,reuse-auditor}.md` line 6 is `model: claude-gw-tier1b`. Of 25 sessions checked at first, 2 served it, both legacy, none panel. **Update 19:55Z: panel run `p01` attempt 1 also served `claude-gw-tier1b` (INVALID), so the first guess that only the legacy path spawns such a helper is wrong; both arms can hit it.** **Cause found 19:57Z:** `set-AP/runs/invalid/p01-a1/session.err` (and p02-a1) holds `[claude-code:unrecognized_model] {"model":"claude-gw-tier1b","query_source":"agent:custom:evidence-validator"}`, so the helper is the `evidence-validator` agent, the mandatory last gate of both arms; its output of about 15.9k tokens matches in l08 and p01. Runs that did not call that agent by name (earlier valid runs) never served the model.
- **Effect on the result:** runs that used a helper agent are dropped from either arm. The final result must state how many were dropped per arm and that the model's choice of helper decides who is dropped.
- **Belongs to:** harness pin versus agent definitions (issue 916 territory).

### H10. Turns and duration in a run's result file cover only its last stretch (FINDING, method)

- **Complexity: super simple** (a rule for the write-up; no code).
- **Symptom:** `l05` reports 3 turns and 30 s but cost $12.81; `l06` 22 turns for $10.14; `t01` 8 turns; `u02` 70 turns for $6.71. Looked suspicious (owner, 2026-12-02).
- **Evidence:** `l05` wall clock 17:22:22Z to 18:11:52Z (49 min) in `G/status-A-legacy.tsv`, but `duration_ms` 30,749 against `duration_api_ms` 3,252,530 in `G/set-AL/runs/l05/session.json`; token counts per model (`modelUsage`) are large and the output folder holds the full file set (31 files for `l05`).
- **Reading (inference, UNVERIFIED in the harness source):** when the main session hands work to background agents and ends its turn, the session is woken for each finished agent and the result object keeps the last stretch only. Cost, tokens and API time are cumulative over all agents.
- **Rule for the final result (coordinator, 2026-12-02 about 20:02Z):** compare runs on cost and tokens only; quote no turns and no duration from the result files. Wall clock comes from the status files if needed.
- **Belongs to:** harness write-up.

## Which attempt counts

- **h02 (trial 3):** attempt 1 counts. It re-checked VALID under departure 8 (owner: "h02 attempt 1 counts as the valid run"). Attempt 2 (19:57Z, exit 0, guard blocks 1) was also VALID but is not counted; it is kept in `G/set-AH/runs/not-counted/h02-a2`. Rule from the coordinator and owner: a later attempt never replaces a valid earlier one silently.

## Entry log

- 2026-12-02 16:2xZ log created with P1 to P4, G1, G2, H1 to H6.
