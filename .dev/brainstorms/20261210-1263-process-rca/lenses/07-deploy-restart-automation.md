# Lens 07: deploy, restart and automation environment (issue 1263 process RCA)

Read 2026-12-10. Tags: V verified, I inferred, U unverified, M missing. Paths are relative to the Coordinator checkout.

## 1. Stage and scope
The stage is everything between "merged on integration" and "running on a workspace": the copy and install steps, the Orca state that survives a restart, the recurring job, and the release path.

- Copies: `Makefile` `sync-dev` (skills, agents, commands, hooks, templates; no core documents); `src/superclaude/cli/install_core.py:36-73` (`core/*.md` to `~/.claude/`); `update.sh:7-10`.
- The job: `src/superclaude/cli/asks/net.py:17-54` (`*/5 * * * *`, `--fresh-session`, no `--run`); created by `install-net` after the owner's go (`WORKER-CONTRACT.md:155`).
- The ledger hook `src/superclaude/hooks/scripts/run-ledger-record.sh` (registered at `~/.claude/settings.json:281`).
- Release: `docs/developer-guide/release-procedure.md` (G1-G9), PR #1229, `/sc:post-release` (`post-release.md:42-44`).
- Only live gate: `tests/paid/harness.py:370-378,526-562`, `tests/paid/overlay.py`.
## 2. Evidence reviewed
Opened (V): the three enrichment files; `net.py`; `relay.py:28-140,195-260`; `tests/paid/{harness,overlay,test_terminal_asks_real,test_harness}.py` near the cited lines; `run-ledger-record.sh`; `Makefile` sync-dev; `install_core.py`; `update.sh`; `release-procedure.md`; `post-release.md`; `WORKER-CONTRACT.md:97-108,150-158,377,450`; `docs/user-guide/run-ledger.md`; issue 1263; issue 1094 close comment `IC_kwDOPOT5c88AAAABt3B8qA`; PRs #1229, #1257 bodies; PR #1090 comments 4774103699, 4774124662.
Read-only commands run: `orca orchestration run-current|run-list`, `orca automations list|show|runs`, `diff -q` installed vs source, `superclaude --version`, `jq` on `~/.local/state/superclaude/*.json`, `git show <sha>:pyproject.toml`. Not run: `asks relay`.
## 3. What this stage should have caught
The stage's own text promised independence from any one session, so a fresh unbound session was in scope.

- `net.py:3`: "Orca owns the schedule, so no coordinator session re-arms it and no session's memory holds it." The contract says the agent "relays each ask once to the Run's inbox" (`WORKER-CONTRACT.md:157`) [V]. "The Run's inbox" has no source for a session that holds no Run.
- The design states that every tick is a new session: `--fresh-session` (`net.py:44`) and `reuseSession: false` in the live job [V].
- Gate G7 is "Upgrade path on an existing workspace" and says "Start a new session" (`release-procedure.md:127,135`) [V]. The process knew new sessions behave differently; it applied that to `/sc:graph status` only.
- The installed-versus-source gap was already known: Codex on PR #1090 said `sync-dev` copies "no core files" [V]; issue 1094's close comment found "0 hits" of WC-19 in the installed copy on 2026-12-03 [V]. The answer was local (paid overlay installs into an isolated config dir, `overlay.py:6-12`) [V], not a pipeline rule.
## 4. What it actually checked
No gate ran the production command in a fresh unbound session. By gate:

- Unit tests: `net.create_args` goes through `FakeOrca` (`tests/asks/test_asks.py:384`, asserts at 419); sweep and sender are lambdas; `PROMPT` and `PRECHECK` are never executed (grep) [V]. Not the real command.
- Paid suite: the relay shell is "not bound to the Run" and `--run` "names the Run instead" (`harness.py:377-378`); every relay command carries `--run` (`harness.py:526-532`); C5 builds the real job from `net.create_args` and rewrites `--precheck` and `--prompt` to add `--run` (`harness.py:547-550`), pinned by `tests/paid/test_harness.py:283-286` [V]. Not the real command; the suite saw the unbound shell and routed around it.
- `install-net`: returns `exists` without comparing the stored prompt (`net.py:87-88`) [V].
- Release PR #1229: "Promotion only ... No version bump and no tag" [V]. G1-G9 are defined for tagged releases (`release-procedure.md:23`); G7 runs `./update.sh`, `doctor`, `install --list`, `/sc:graph status` (:127) [V]. Whether any gate ran for #1229 is [U]. `/sc:post-release` needs an existing tag (`release-procedure.md:196`) [V]; #1229 had none, so it was not run [I].
- `superclaude doctor`: `doctor.py` has no hit for core, hash, sha or `WORKER-CONTRACT` [V].

Cases the matrix would have needed, and what the host shows now (all read this run):
- Unbound: `orca orchestration run-current` in a new terminal of this very worktree printed "No Run is bound to this terminal." [V]
- Several Runs and projects: `run-list` returns 92 Runs; 22 are named "issue 980 paid suite" (`harness.py:370`); others name other projects (COORD-IronOrca, Ironbrain, Ironeye) [V]. Orca cannot delete a Run (`docs/user-guide/run-ledger.md:52`) [V].
- Run ledger: 14 Runs, every `live_worktree_ids` empty, 4 of them paid-suite Runs, `hook_added` 0; the hook log has 20 lines, all "no Run id found in the result", the last 2026-12-08T19:07:21Z [V].
- Restart: `coordinator.md` has no `run-current`, `run-use` or `run-list` (grep) [V]. The restart text is only `WORKER-CONTRACT.md:103,450`; the launch prompt lives in the Coder image `/usr/local/bin/coordinator-ensure`, outside this repo (1094 close comment) [V].
- Installed older than source: no gap today. The installed package is commit `51f0c9a13` (`direct_url.json`), installed 2026-12-09 22:07, with `single_run`; `~/.claude/WORKER-CONTRACT.md` and the hook are byte-identical to source [V]. The version is `6.1.0` on `51f0c9a13` and on the pre-#1229 master (`e20e8cce6`), so `superclaude --version` cannot show the build [V].
- The job now: enabled, `reuseSession: false`, `--model sonnet`, no `--run`, `workspaceId` = this Coordinator worktree [V]. Runs 169-178 all show "precheck: exit 0", which `check()` (`relay.py:206`) defines as "run the relay agent" [V log, I meaning].
## 5. Why it missed
1. The relay was written for a Run-bound terminal: `--run` defaults to "the Run bound to this terminal" (`relay.py:38-40`) [V]. The one launch path that is not a bound terminal, the automation, reuses the same argv without a Run (`net.py:21-25`) [V].
2. No test or gate executes `net.PRECHECK` or `net.PROMPT`: unit tests fake the sweep and sender, the paid suite adds `--run` (section 4) [V]. The automation's real code path first ran on a real host [I].
3. The paid suite met the unbound shell and answered with a test-only flag (`harness.py:377-378`) [V]. The finding stayed in a code comment and a pinned assertion, never a question about the production job [I].
4. The one gate about "a new session on an updated workspace" (G7) checks the code-graph block, not any shipped job, and is defined for tagged releases (`release-procedure.md:23,127`) [V]. The relay and the Run rule reached `master` in a promotion with "no tag" [V], so that gate was probably not the vehicle [I].
5. Three separate installs (package, `superclaude install`, Orca's stored job) are never compared: `doctor.py` has no core-document check [V]; `install_net` never updates a stale job (`net.py:87-88`) [V]; the version stayed `6.1.0` across the promotion [V].
6. State accumulates and cannot be reset: Orca keeps every Run; 22 of 92 carry the paid suite's objective and the ledger holds 14 Runs with empty worktree ids [V]. An unbound sweep can therefore return several Runs [I; the tie rule at `probes.py:1460-1492` was not run]. The verification step makes the multi-Run state that its own `--run` flag then hides [I].
## 6. Deficient characteristics
Never asked:
- N1. No stage asks what a fresh-session job holds when it starts (Run binding, `HOME`, installed documents); `sc-implement` and the workflow template have no such item (enrichment section 6) [V].
- N2. No gate runs a shipped job's argv unmodified; test-only flags enter the live gate unrecorded (`harness.py:526-562`) [V].
- N3. Nothing compares installed copies with source for core documents or the Orca job (`doctor.py`, `install_net`) [V].
- N4. No promotion without a tag has a gate touching the relay or the Run rule (PR #1229 body) [V].
- N5. The lifecycle matrix is written nowhere in `docs/developer-guide` (enrichment 3.4 grep) [V].

Asked and got wrong:
- A1. The paid suite asked "is the relay shell bound?", got no, and answered with a flag, not a case [V].
- A2. Issue 980's INV-002 asked whether the unbound agent may send, not where it sends (enrichment 5.3) [V].
- A3. Codex on #1090 asked about the old installed contract; the fix covered the paid harness only (`overlay.py`) [V].
- A4. Issue 1094 closed on "the rule reaches every coordinator once ... the Coder workspace installs that IronClaude version" with no check that it did; today's installed copy does carry it [V].
## 7. Refactor proposals
Ranked. None of these fixes 1263; they change the process around it.

1. **Free lifecycle-matrix test for every shipped recurring job.** Change: add `tests/lifecycle/test_launch_paths.py` and `docs/developer-guide/lifecycle-matrix.md` with rows: fresh session, restart, unbound, one Run, several Runs, several projects, installed copy older than source. The test takes the argv from `net.create_args` unchanged and runs its precheck and prompt command through the CLI with a fake `orca` on `PATH` (`run-current` prints "No Run is bound to this terminal."; `run-list` and the ledger give 0, 1 or 2 Runs) and an empty temp `HOME`. Pass per row: delivered, or the output names the missing Run and the remedy. Cost: about 150 lines. REPLAY TEST: `git checkout 49014b66e && uv run pytest tests/lifecycle/test_launch_paths.py -k "unbound"` fails, because `send()` returns only the generic failed row (`relay.py:238-241`). On `398f97689` a phrase check that the restart sentence (`WORKER-CONTRACT.md:103`) names a project lookup also fails. Risk: the fake drifts from real Orca; record real `run-current` and `run-list` output as fixtures.
2. **Parity rule for the live gate.** Change: replace the pin at `tests/paid/test_harness.py:283-286` with a test that diffs the harness job against `net.create_args` and allows only `--name`, `--workspace` and the isolated `HOME`; any other flag (today `--run`) needs a table row with a reason and an owner decision. Cost: about 40 lines. REPLAY TEST: `uv run pytest tests/paid/test_harness.py -k net_parity` on `49014b66e` fails, naming `--run`. Risk: C5 goes red until the product accepts an unbound job; mark it `known-gap` with an issue number instead of pinning it.
3. **Promotion gate G10 for installed state.** Change: a row in `release-procedure.md` that applies to promotions like #1229 as well as tags, and the same checks in `superclaude doctor`: (a) each `core/*.md` hash equals its `~/.claude/` copy (names from `install_core.py:36`); (b) the commit in `direct_url.json` equals the promoted head; (c) `net_status` compares the Orca job's precheck and prompt with `net.create_args` and reports a stale definition. Cost: moderate (`doctor.py`, `net.py`, the procedure). REPLAY TEST: with a temp `~/.claude` holding the 2026-12-03 contract (0 WC-19 hits), `uv run superclaude doctor` must exit non-zero; today it passes. A fake job list whose prompt differs from `net.PROMPT` must give a stale flag; `net_status` has no such key on `49014b66e`. Risk: false alarms on workspaces that lag on purpose; warn there, fail in the promotion gate.
4. **Scratch-Run hygiene for paid runs.** Change: the harness reuses one Run found by a fixed objective in `run-list` instead of `run-create` per suite (`harness.py:370`). Cost: small. REPLAY TEST: a free harness test with a fake `run-list` already holding that Run asserts no `run-create` is typed; it fails on `49014b66e`. Risk: a reused Run keeps old inbox messages; assert an empty inbox at start.
## 8. Open questions
- Whether Orca binds a Run to an automation's fresh terminal: not observed; I read no automation transcript, and `orca automations runs` shows only precheck codes. [U]
- What the failing workspace had installed before the 2026-12-09 22:07 package install: no record. [U]
- Whether any release check ran for #1229: the body says promotion only; I did not search `.dev/releases`. [M]
- Whether the tie rule (`probes.py:1460-1492`) keeps several Runs for this project today; `sweep run` not run. [U]
- Whether a Run binding survives an Orca restart or is per terminal; `run-current` help says only "Run bound to this coordinator". [U]
- Why each recent tick exited 0 (pending asks or unknown coverage); `asks.json` holds 9 asks, 3 with no Run id, status not decoded. [U]
- The seed claim "appeared only after the update and restart" is neither shown nor refuted; the only anchors are install time 2026-12-09 22:07 and the report date 2026-12-09. [U]
