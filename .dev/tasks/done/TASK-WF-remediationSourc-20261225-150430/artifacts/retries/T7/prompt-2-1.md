8c5eeb30f7dcc89e2998dd725ec932669a364da3
Review one task for spec compliance.

Task brief: 
## Task 7: Update the documents that state the version and write the pull request notes

Depends on: Task 5, Task 6

Covers: REQ-1853002, REQ-1853003, REQ-1853004, REQ-1853005, REQ-1853006, REQ-1853010

Documents. In each file below, the sentence or table row that states the launch guard version is updated to version 7 and says what version 7 adds (both guards see the program name `orca-ide`). Sentences about the pre-push hook version stay.

- `docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md` line 230. In the same file the two rows that record the defect (near lines 1696 and 2044), and the current-state statements near lines 84, 1494 (heading and statement), 1698, 2021 and 2033 (M5), are updated to say that `orca-ide` is now seen by both guards (issue 1853) and that `orca-dev` and `orca.cmd` are still not seen. Dated probe tables and results and the older row at line 208 are history and stay.
- `docs/developer-guide/branch-protection.md` line 133.
- `docs/developer-guide/release-pipeline.md` line 56.
- `docs/user-guide/freshness-hooks.md` line 62.

Then search `src`, `plugins`, `tests`, `scripts` and `docs` (outside `docs/testing/` and `docs/releases/`, which are dated records) for `launch-level-guard-version` and for sentences that state the guard version, and write every hit to `./artifacts/t7-version-hits.md` as changed, or left with the reason. Known hits that stay: `docs/designs/peer-coordinator-hook-feasibility-check.md` line 29 (a dated environment record) and `docs/designs/sc-issue-launch-level-hook.md` line 36 (a design record; listed as a follow-up if it reads as current). A further file may change only if a repository test or a sentence that states the current version requires it, and the file is then named in `./artifacts/t7-version-hits.md` with that test or sentence.

Pull request notes. Write `./artifacts/pr-notes.md` holding, as plain text for the pull request body: the notice that after the merge every machine must run `superclaude install --force` before its next supervised launch, because the claim-time check now refuses an installed launch guard at version 6; a pointer to the diagnosis report `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md` (quote removal, word scanning, the differing program-name tests, the intended behaviour); the record of who ordered the work, copied from the criteria block of `./source.md` (the heading line that introduces the owner's words, the owner's quoted sentence, and the coordinator's reading of "the cement flag", each labelled with whose words they are); the statement that the plan was reviewed before implementation and that the pull request is opened through `/sc:pr-submit --monitor 3` and never merged by the worker; the hardening verdict `blocked` with its reason and the follow-ups listed in the Constraints; and the statement that nothing under `.claude/` is staged.

Whole-repository checks, run after the document edits: `make sync-dev`, then `make verify-sync`, `make lint` and `make test`, each output saved under `./artifacts/` (`t7-verify-sync.log`, `t7-lint.log`, `t7-test.log`).

Acceptance criteria:
- The four documents state version 7 and what it adds; the two defect rows and the statements listed with them (M5) name `orca-ide` as seen and `orca-dev` and `orca.cmd` as still unseen; no sentence about the pre-push hook changed.
- `./artifacts/t7-version-hits.md` accounts for every hit of the search, and no file outside the Files list of `./source.md` changed without an entry there.
- `./artifacts/pr-notes.md` holds the reinstall notice with the exact command `superclaude install --force`, the owner's sentence copied character for character from `./source.md`, the coordinator's reading labelled as the coordinator's, the pointer to the diagnosis report, and the hardening verdict.
- `make verify-sync` and `make lint` pass and `make test` passes; a test that fails for a reason unrelated to this change is recorded in `./artifacts/t7-test.log` with evidence that it fails the same way on the base commit. No new lint or type error is introduced.
- `git status --short` shows no staged path under `.claude/` or `.dev/issues/`.

AC ids (the Acceptance criteria bullets above, in order):
T7.AC1 = The four documents state version 7 and what it adds; the two defect rows and the statements listed with them (M5) name `orca-ide` as seen and `orca-dev` and `orca.cmd` as still unseen; no sentence about the pre-push hook changed.
T7.AC2 = `./artifacts/t7-version-hits.md` accounts for every hit of the search, and no file outside the Files list of `./source.md` changed without an entry there.
T7.AC3 = `./artifacts/pr-notes.md` holds the reinstall notice with the exact command `superclaude install --force`, the owner's sentence copied character for character from `./source.md`, the coordinator's reading labelled as the coordinator's, the pointer to the diagnosis report, and the hardening verdict.
T7.AC4 = `make verify-sync` and `make lint` pass and `make test` passes; a test that fails for a reason unrelated to this change is recorded in `./artifacts/t7-test.log` with evidence that it fails the same way on the base commit. No new lint or type error is introduced.
T7.AC5 = `git status --short` shows no staged path under `.claude/` or `.dev/issues/`.

Paths: the repository root is /home/coder/workspaces/worktrees/IronClaude/issue-1853. `./artifacts/` in the task text means /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/ .

Global constraints: 
- Hard limit from the owner's order for this issue: the fix may not make any command allowed that either guard refuses today. A task that would do so stops and reports with the evidence; no guard is weakened or worked around.
- The command `orca-ide orchestration send --body "orca orchestration send"` is refused today and stays refused.
- Tests come first: Tasks 1 to 3 change only test files and must leave the new tests failing; Tasks 4 to 6 make them pass. A failing new test at the end of Tasks 1 to 3 is the expected result, not a defect.
- Only the files each task names may change. Evidence goes under `./artifacts/` of this package.
- Never stage anything under `.claude/` (generated by `make sync-dev`) and never anything under `.dev/issues/`. `.dev/tasks` is staged as usual.
- The refusal text of the worktree guard (`BLOCK_MESSAGE` in `tests/hooks/test_require_orca_worktree_agent.py`) stays byte-for-byte as it is.
- In `src/superclaude/hooks/scripts/launch-level-guard.sh` the new variable is named `LL_PN`. The name `LL_SI` is already used as a word index and must not be reused. The script keeps exactly one `sed` call and four `tr` calls.
- The pre-push hook stamp (`src/superclaude/hooks/scripts/launch-level-pre-push.sh` line 2, and the constant on the line after `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`) is a different stamp and stays at its present value. No search and replace of the text "version: 6": change each named place by hand.
- Existing test names stay as they are, including `test_the_guard_and_its_mirror_carry_stamp_six_and_agree`, because `tests/ci_support/trials/S-04.txt` lists test names.
- Not pinned either way, on purpose (allowed today, a known gap, no test asserts it): `orca-ide worktree create() orca status`, `orca status() orca-ide worktree create --name x`, `orca status () orca-ide worktree create --name x`, `orca-ide status() orca-ide worktree create --name x`, `orca worktree create() orca-ide status --agent`, `orca worktree create() orca-ide status --help`.
- Out of scope, recorded as follow-ups and not changed here: the names `orca-dev` and `orca.cmd` and any name in the environment variable `ORCA_CLI_COMMAND`; the empty `()` gap in the worktree guard; whether the worktree guard's refusal text should name `orca-ide`; a version line for the worktree guard; upper case, renamed copies, names built from a variable, calls through `bash -c`, `eval` or `xargs`.
- Python runs through `uv run` only.
- pipeline_hardening_verdict: blocked
- waiver_status: none
- Downstream stages must not re-green a blocked or advisory closure. The sibling sweep failed because two other documented names of the program stay unseen, so the result of this plan is rendered as success_with_hardening_blocker, never as a plain success.
- Reference material (read-only, never copied over a source file without review): the diagnosis report `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/REPORT.md`, the fixed reference copies of both scripts under `.dev/troubleshoot/untyped-both-guards-miss-the-program-20261225132243/scratch/` (their version line still reads 6), and the comparison scripts `probe3.py`, `probe4.py` and `probe6.py` in the same folder, which show the old-against-new comparison method.

Start sha: 8c5eeb30f7dcc89e2998dd725ec932669a364da3
Diff against the start snapshot: 
diff --git a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
index efb274d9f..3ee6692dd 100644
--- a/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
+++ b/docs/architecture/SUPERVISED-ORCHESTRATION-TECHNICAL-REFERENCE.md
@@ -81,7 +81,7 @@ task_type: static
 | **Source Location** | `src/superclaude/core/` (`WORKER-CONTRACT.md`, `CLAUDE.md`, `HOW-WE-WORK.md`); `src/superclaude/hooks/` (`hooks.json`, `scripts/require-orca-worktree-agent.sh`, `scripts/launch-level-guard.sh`, `scripts/launch-job-identity.sh`); `src/superclaude/cli/` (`install_hooks.py`, `install_user_setup.py`, `install_ccsession.py`, `install_core.py`, `doctor.py`, `issue_watch/launch.py`); `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py`; `src/superclaude/skills/ccsession-tag/`; `src/superclaude/commands/*.md` (25 `## Unattended mode` sections on 2026-11-12; 23 at `master` commit 51f0c9a1, Section 1.1); tests `tests/skills/test_worker_contract.py`, `tests/hooks/`, `tests/core/test_orca_session_launch_guidance.py`. External (not in this repository): Orca development source `IronOrca/src/main/runtime/...` |
 | **Last Verified Against Code** | 2026-11-12, at HEAD `5bdb01681` plus seven uncommitted modified files (see Section 1 "Key numbers"); moment-in-time git facts re-read at about 02:48 UTC on 2026-11-12 (Section 15.1). The source research ran on 2026-11-11 |
 | **Refreshed Against Code** | Partly, at `master` commit 51f0c9a1 (untagged; version metadata 6.1.0; 1005 commits after tag `v6.1.0`). Only the facts listed in Section 1.1 were re-checked. Every other count, line number and `file:line` citation in this document is the 2026-11-12 snapshot and is not re-verified: in particular every `WORKER-CONTRACT.md:<line>` citation (the contract grew from 327 to 531 lines and its sections moved) and most `orca_worktree.py:<line>` citations (the file grew from 1,473 to 2,292 lines) no longer point at the cited text. Find the text by its rule number or heading instead |
-| **Implementation Status** | Active Development. The contract text, three guard scripts, installer and launchers exist in the checkout; subordinate (sub-orchestrator) mode is deferred and not implemented; one DEFECT (the launch-level guard recognizes only the command word `orca`) is recorded with a draft remediation plan that is not a fix; the `/sc:implement` worker-contract producer is deferred to phase P4 |
+| **Implementation Status** | Active Development. The contract text, three guard scripts, installer and launchers exist in the checkout; subordinate (sub-orchestrator) mode is deferred and not implemented; one DEFECT (the launch-level guard recognized only the command word `orca`) is fixed in part: since issue 1853 both guards see `orca-ide`, while `orca-dev` and `orca.cmd` are still not seen; the `/sc:implement` worker-contract producer is deferred to phase P4 |
 | **Tier** | Heavyweight |
 | **Research Basis** | 14 research files (3,595 lines): 6 research reports, 6 gap-fill reports (G01 to G06) and 2 web-research reports; the gaps-and-questions register; 5 synthesis files. The evidence trail is Section 15.3 |
 | **Scope** | Document current mechanisms only. No live Orca evaluation and no product implementation. Installed or deployed behavior is never inferred from the development checkout. No model overrides. Subordinate or sub-orchestrator mode is deferred and never shipped. This reference does not resolve the future-role question and does not claim any installation rollout |
@@ -227,7 +227,7 @@ This subsection re-counts the rows of Section 1.1 at the tag `v6.4.0` (version m
 | Worker contract size and rule range | 531 lines, rules WC-2 to WC-21 (no WC-1) | 552 lines, rules WC-2 to WC-21 (no WC-1) | `wc -l src/superclaude/core/WORKER-CONTRACT.md`; `grep -o 'WC-[0-9]*'` |
 | Command files | 38 command files, 24 with `## Unattended mode` | 41 command files (42 `.md` files minus `README.md`), 25 with `## Unattended mode`: 13 from phase P1, 10 from P2, `spec-panel-stoprule` (issue 734) and `implement` (phase P4; the section points to `refs/unattended.md` of `sc-implement-protocol`). The 16 without it are `agent`, `closeout`, `coordinator`, `git`, `help`, `issue`, `pm`, `post-release`, `pr-submit`, `release`, `release-prep`, `release-testing`, `swarm-wizard`, `sweep`, `validate-tests` and `worktrees` | `grep -l '^## Unattended mode' src/superclaude/commands/*.md`; `P1_COMMANDS`, `P2_COMMANDS`, `P4_COMMANDS`, `POST_P2_COMMANDS` and the 25 keys of `UNATTENDED_EXPECT` in `tests/skills/test_worker_contract.py` |
 | Never-as-worker list | 11 entries; `implement`, `post-release` and `validate-tests` carry no section and are not on the list | 15 entries: `/sc:agent`, `/sc:closeout`, `/sc:coordinator`, `/sc:git`, `/sc:help`, `/sc:issue`, `/sc:pm`, `/sc:post-release`, `/sc:release`, `/sc:release-prep`, `/sc:release-testing`, `/sc:swarm-wizard`, `/sc:sweep`, `/sc:worktrees`, plus `/sc:pr-submit` while decision D3 keeps it off workers. One command file, `validate-tests`, carries no section and is not on the list (`implement` now carries the section; `post-release` is on the list). Item 9 of Section 5.7 and the "none of the three that remain" sentence in the later sections describe the older state | "Never-as-worker list" term in `WORKER-CONTRACT.md`; `NEVER_AS_WORKER` in `tests/skills/test_worker_contract.py` |
-| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 6` (adds `staging` to the protected branches); the claim script's preflight requires exactly that line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
+| Launch-level guard version | `# launch-level-guard-version: 5` | `# launch-level-guard-version: 7` (version 6 added `staging` to the protected branches; version 7 makes both guards see the program name `orca-ide`, issue 1853); the claim script's preflight requires exactly that line. The pre-push hook is at `# launch-level-pre-push-version: 6` | `src/superclaude/hooks/scripts/launch-level-guard.sh:10`; `src/superclaude/hooks/scripts/launch-level-pre-push.sh:2`; `GUARD_VERSION_LINE` in `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |
 | Script sizes | `launch-level-guard.sh` 977, `launch-job-identity.sh` 590, `require-orca-worktree-agent.sh` 358, `hooks.json` 203, `orca_worktree.py` 2,292, `install_hooks.py` 622, `issue_watch/launch.py` 602 | Same except `orca_worktree.py` 2,293 and `issue_watch/launch.py` 669 | `wc -l` of each file |
 | Plugin mirror | `workflow.md` and `recommend.md` carry the section | Four mirrored commands carry the section: `implement`, `recommend`, `spec-panel-stoprule` and `workflow`. `plugins/superclaude/core/` still holds no `WORKER-CONTRACT.md` and no `CLAUDE.md`. The mirror holds 15 hook scripts of the 20 in the package | `grep -rl '^## Unattended mode' plugins/superclaude/commands`; `ls plugins/superclaude/core` |
 
@@ -1491,9 +1491,9 @@ The retired automatic Task scheduler (`orchestration.run`, `orchestration.runSto
 | Orca dispatch preamble to `WORKER-CONTRACT.md` | Text against text | When the depth cap allows, the preamble adds a `SUB-DISPATCH` section telling a worker it may run `worker-start`; WC-13 forbids that for an IronClaude worker (`preamble.ts:142-146,219-256`, per `gap-P3-G01.md` S1; `WORKER-CONTRACT.md:62`, re-read) | The two texts instruct opposite things; the only machine barrier is the depth cap (see 9.3). Orca's federated own-Run variant (`buildOwnRunSubDispatchSection`) is Orca text, not IronClaude sub-orchestration, and was not traced at runtime |
 | L2 pre-push layer to identity helper | Inbound call | `launch-level-pre-push.sh` calls `launch-job-identity.sh identify "$$"` | **ORIGIN/MASTER only** (`launch-level-pre-push.sh`, 208 lines). Absent from CHECKOUT, where nothing at runtime calls `identify`, `prepare` or `run` except the hook rewrite (`research/03-guards.md` E.5). No research file read the L2 script |
 
-#### DEFECT (launch-level guard) and documented ceiling (worktree gate): the Orca CLI is recognized only under the command word `orca` (recorded; not fixed)
+#### DEFECT (launch-level guard) and documented ceiling (worktree gate): the Orca CLI is recognized only under the command words `orca` and `orca-ide` (`orca-ide` is seen by both guards since issue 1853; `orca-dev` and `orca.cmd` are still not seen)
 
-- **Statement.** `require-orca-worktree-agent.sh` accepts a command word only when its basename is exactly `orca` or the word starts with `$` (`:145`, re-read). `launch-level-guard.sh` classifies an Orca word as ESCAPE only in the exact-match arm `orca)` (`:458`, re-read). `orca-ide` (the installed command name on Linux and WSL), `orca-dev` (dev builds) and `orca.cmd` (Windows) match neither. [CODE-VERIFIED] CHECKOUT; 29 fixed-input probes (`gap-P3-G02.md` 2.2; cite its ids with the prefix `G2-`, because `research/03` uses `P01-P28` for its own series): bare `orca worktree create --name x` returned 2 from both (`G2-P01`); the same command under `orca-ide`, `orca-dev`, `/opt/Orca/bin/orca-ide` and `orca.cmd` (`G2-P02` to `G2-P05` and `G2-P08`), and under `orca-ide` behind `env X=1`, `sudo`, `command`, `time` and `bash -c "..."` (`G2-P11` to `G2-P15`), returned 0 from both. A bare `orca` behind a wrapper is still seen by the guard (`env orca worktree create --name x` returned 2 from the guard on 2026-11-12; `bash -c "orca worktree create --name x"` returned 2, `G2-P16`). In a session bound at levels `worktree` and `full-submit` the guard also returned 0 for `orca-ide terminal send`, `orca-ide agent launch` and `orca-ide orchestration worker-start` (`G2-P24`, `G2-P28`, `G2-P06`). Key rows were re-run in fix cycle 1 (`gap-P3-G02.md` 3.6) and eleven probes again on 2026-11-12 (Section 13.2.1).
+- **Statement.** Current state: since issue 1853 (launch guard version 7) `orca-ide`, bare or at the end of a path, is seen by both guards; `orca-dev` and `orca.cmd` are still not seen by either. The rest of this statement and the probe table below record the state before that change. Before it, `require-orca-worktree-agent.sh` accepted a command word only when its basename is exactly `orca` or the word starts with `$` (`:145`, re-read). `launch-level-guard.sh` classifies an Orca word as ESCAPE only in the exact-match arm `orca)` (`:458`, re-read). `orca-ide` (the installed command name on Linux and WSL), `orca-dev` (dev builds) and `orca.cmd` (Windows) match neither. [CODE-VERIFIED] CHECKOUT; 29 fixed-input probes (`gap-P3-G02.md` 2.2; cite its ids with the prefix `G2-`, because `research/03` uses `P01-P28` for its own series): bare `orca worktree create --name x` returned 2 from both (`G2-P01`); the same command under `orca-ide`, `orca-dev`, `/opt/Orca/bin/orca-ide` and `orca.cmd` (`G2-P02` to `G2-P05` and `G2-P08`), and under `orca-ide` behind `env X=1`, `sudo`, `command`, `time` and `bash -c "..."` (`G2-P11` to `G2-P15`), returned 0 from both. A bare `orca` behind a wrapper is still seen by the guard (`env orca worktree create --name x` returned 2 from the guard on 2026-11-12; `bash -c "orca worktree create --name x"` returned 2, `G2-P16`). In a session bound at levels `worktree` and `full-submit` the guard also returned 0 for `orca-ide terminal send`, `orca-ide agent launch` and `orca-ide orchestration worker-start` (`G2-P24`, `G2-P28`, `G2-P06`). Key rows were re-run in fix cycle 1 (`gap-P3-G02.md` 3.6) and eleven probes again on 2026-11-12 (Section 13.2.1).
 
   Probe results for the statement above (fixed-input probes of 2026-11-11 from `gap-P3-G02.md`; the key rows were re-run in its fix cycle 1 and independently in `qa/phase-3-verification-content.md`; eleven were re-run on 2026-11-12). Gate rc is the exit code of `require-orca-worktree-agent.sh`; guard rc is that of `launch-level-guard.sh` for a bound session at levels `worktree` and `full-submit`:
 
@@ -1693,9 +1693,9 @@ Watcher and worker-contract codes of other families (`E-LEGACY`, `E-HALT-QA`, `E
 
 | Scenario | Current Behavior | Notes |
 |---|---|---|
-| **DEFECT (launch-level guard) and documented ceiling (worktree gate):** Orca CLI invoked as `orca-ide`, `orca-dev` or `orca.cmd` | Neither the worktree gate nor the guard's ESCAPE class sees it (rc 0 in the probes of 8.2) | Recorded DEFECT for the guard, owner-confirmed 2026-11-11 (the gate stays a documented ceiling); remediation draft `.dev/tasks/to-do/TASK-FIX-launch-guard-orca-names-20261111-235205/`; **not fixed** |
+| **DEFECT (launch-level guard) and documented ceiling (worktree gate):** Orca CLI invoked as `orca-ide`, `orca-dev` or `orca.cmd` | Since issue 1853 `orca-ide` is seen by both guards; `orca-dev` and `orca.cmd` are still not seen by the worktree gate or the guard's ESCAPE class (rc 0 in the probes of 8.2, which predate issue 1853) | Recorded DEFECT for the guard, owner-confirmed 2026-11-11 (the gate stays a documented ceiling); remediation draft `.dev/tasks/to-do/TASK-FIX-launch-guard-orca-names-20261111-235205/`; **fixed for `orca-ide` (issue 1853); not fixed for `orca-dev` and `orca.cmd`** |
 | `$ORCA worktree create` versus `echo orca` | Gate blocks the `$`-led word (a guess, never expands the variable); guard does not treat `$ORCA` as Orca but blocks `echo orca` (any `orca` word with no allowed sub-command) and `bash -c "orca ..."`, `xargs orca ...`, which the gate allows | The two scripts disagree in both directions (`G2` probes P16, P18, P19, P22, P23 in `gap-P3-G02.md`) |
-| Compliant bare-name create inside a bound session | `orca worktree create ... --agent claude` is ESCAPE (blocked); the same under `orca-ide` passes | An inversion produced by the DEFECT (`G2-P26`, `G2-P27`) |
+| Compliant bare-name create inside a bound session | `orca worktree create ... --agent claude` is ESCAPE (blocked); since issue 1853 `orca-ide` is seen by both guards, so the same under `orca-ide` is ESCAPE too (it passed before); under `orca-dev` and `orca.cmd`, which are still not seen, it passes | An inversion produced by the DEFECT (`G2-P26`, `G2-P27`); closed for `orca-ide` by issue 1853 |
 | Forged or replayed leading launch marker | Publishes `degraded`; guard treats it as `W`; identity hook then blocks every Bash call | A forged marker can only bind at the strictest level; the proposed alignment (add `degraded` to `LEVELS`, `launch-job-identity.sh:74`) is not applied (owner question C12) |
 | Subagent calls inside a governed session | The guard never reads `agent_id` on PreToolUse; a subagent is governed only if its payload carries the parent's `session_id` | Subagent `session_id` is [UNVERIFIED]: the documentation is silent; tests use hand-written payloads; OB-H1 item 1 skipped (`gaps-and-questions.md` B) |
 | Hooks run inside subagents | The gate's header claims it (`:5-6`) | DOCUMENTED (hooks reference, subagents page, `web-02` finding 1), not observed |
@@ -2018,7 +2018,7 @@ Source of every row: the register `gaps-and-questions.md` (A3 remaining gaps, B
 | **L38** Liveness reasons come from a chat-session rewrite and a federation read, and the `peer_changed` throw site was not read [ORCA-CHECKOUT; CODE-VERIFIED for what was read] | Only `--on <environment>` workers and `--include-remote` reach four of the ten `unverifiable` reasons; `host_unavailable` also appears for a local chat-session worker. Not read: the code that throws `peer_changed` inside the peer call (only the catch at `federated-fleet-snapshot.ts:132-138` was read). Sentence: "Liveness reasons other than the terminal-worker set come from a chat-session rewrite (`host_unavailable`) and from the `--include-remote` federation read; their sources were read in the Orca checkout, not observed running." (`gap-P3-G01.md` R2) | none | none |
 | **L39** The worker-side `check` delivery selection was not read [ORCA-CHECKOUT; UNVERIFIED] | For the run mailbox path, an already-read reply `status` is not returned by a later `check --wait` (read in `check-run.ts` and `db/messages/role-mailbox-delivery.ts`). Not read: `check-worker.ts`, the worker-side check, so which messages a worker's own `check` delivers is not established (`gap-P3-G01.md` R5) | none | none |
 | **L40** Hosts other than the Linux research host were not examined [UNVERIFIED] | The names `orca` and `orca.cmd` on macOS and Windows are inferred from `orca-cli-command-name.ts:3-11` only. Sentence: "Hosts other than the Linux research host were not examined." (`gap-P3-G02.md` R3) | Read-only inspection of such a host | none |
-| **L41** Whether agents run the printed recovery commands through the Bash tool was not observed [UNVERIFIED] | Those commands carry `orca-ide` on Linux, so running them would bypass both scripts; this bears on how reachable the DEFECT is. Sentence: "The printed recovery and retry commands name `orca-ide` on Linux; whether agents run them through the Bash tool was not observed." (`gap-P3-G02.md` R4) | Observation of a live session or its transcript | none |
+| **L41** Whether agents run the printed recovery commands through the Bash tool was not observed [UNVERIFIED] | Those commands carry `orca-ide` on Linux. Before issue 1853 running them bypassed both scripts; since issue 1853 `orca-ide` is seen by both guards, so they are judged like their `orca` forms, while `orca-dev` and `orca.cmd` are still not seen; this bears on how reachable the DEFECT is. Sentence: "The printed recovery and retry commands name `orca-ide` on Linux; whether agents run them through the Bash tool was not observed." (`gap-P3-G02.md` R4) | Observation of a live session or its transcript | none |
 | **L42** Orca Web's "claude in the title" rule was not found, and the Agent Teams wrapper behavior was not traced [ORCA-CHECKOUT; UNVERIFIED] | The Agent Teams launch path was read in Orca's agent config: the `claude-agent-teams` entry runs `orca claude-teams`, is separate from the `claude` entry, so the Claude command override that carries `ccsession-orca` is not part of it (`IronOrca/src/shared/tui-agent-config.ts:35-56`); the wrapper's own behavior for team members was not traced. The Orca Web rule that a pane runs Claude when its title contains "claude" was not found (a search of `src/shared/agent-title-status.ts` for `claude` finds only the management-title and idle-glyph checks). ccsession's comments are the reference (`gap-P3-G05.md` R6) | none | none |
 
 ### 14.2 Technical Debt
@@ -2030,7 +2030,7 @@ Effort sizes are editorial estimates in this reference, labelled "est."; none is
 | **TD1 DEFECT (launch-level guard) and documented ceiling (worktree gate): only the name `orca` is recognised** | High | Registered DEFECT under rule C8 for the launch-level guard (the worktree gate stays a documented ceiling): the statement, the probes and the reasons are in Section 8.2. Owner authorization 2026-11-11 (question C6, "Record as DEFECT, create task"). Linked remediation plan: `.dev/tasks/to-do/TASK-FIX-launch-guard-orca-names-20261111-235205/TASK-FIX-launch-guard-orca-names-20261111-235205.md` (a documentation-only draft written by a documentation run; 51 lines, three tasks: guard arm, gate predicate, documented ceilings and design; staged, not committed; `git status --short` prints `A ` while the plan is unedited since staging and `AM` when a later edit is unstaged, and printed `A ` at about 02:48 UTC on 2026-11-12). The plan is a draft: not reviewed by `/sc:workflow`, not executed; this document does not call the defect fixed or deployed. Plan line references re-checked 2026-11-12 against the checkout (`launch-level-guard.sh:458,475-477`, `require-orca-worktree-agent.sh:145`): they match. | M (est.: three tasks and four test tables) |
 | TD2 Stale documentation (supersede, do not trust) | Medium | Developer guide `:985` and `:306` (P0 framing; the `UNATTENDED_COMMANDS` and test-name wording at `:385`, `:1091` and `:1138` was corrected on 2026-11-26 and is no longer stale), section 7.7 lags WC-6 and WC-12 to WC-15 (research/06 F3); `WORKER-CONTRACT.md` P0 wording at `:295` and `:303-307` (only `:295` and the "from P1" fragment of `:307` are pinned by tests, `test_worker_contract.py:360-367`) and `:14` clause (L18); `install_user_setup.py:36-38` comment ("download over the network"); `installation.md:497-504` (`$HOME/.claude/` claim), `:359-360`; `main.py:478-485` doctor docstring; `orca_worktree.py:1382` wording; `ccsession-tag/README.md:320-330` (the Time limit section omits that a malformed `CCSESSION_ASK_TIMEOUT` means no limit; the `--ask` exit-status list at `:397-399` states it); `claim.md:127,129` and `orca_worktree.py:800-805` ("L2 not built yet", true for HEAD only); design status line `:6,10`; the earlier report's pin rows `:2321,:2323` and ownership quotes `:774,:2186,:2272`. Each gap file lists its own stale entries (G01 7, G02 5, G03 6, G04 6, G05 4, G06 4). Further entries those files name: `docs/getting-started/installation.md:574-581` and the install table `:335-350` omit `~/.agents/skills` and where the Orca stubs land (`gap-P3-G03.md:258`); `.dev/issues/444/issue-summary.md:17` and `.dev/issues/444/analysis/analyze-orchestration.md:18` are untracked working notes that quote the old ownership wording as current (`research/01-roles-authority.md:214`); `src/superclaude/hooks/README.md` documents none of the three guards (`research/03-guards.md:365`); `docs/designs/issue-watcher-setup.md` section 10.2 (the reason `origin_mismatch`) is not stale: it says the origin is checked at the start and again just before a launch, and both checks exist in code (`cycle.py:716-722`, `:1074-1075`, re-read 2026-11-12), so the research note that only the second was verified (`research/04-launchers.md:168`) is superseded; one-line statements of the gate's reach without a name qualifier at `CLAUDE.md:312`, `src/superclaude/core/CLAUDE.md:60-61`, `src/superclaude/skills/ccsession-tag/README.md:244-245` and `src/superclaude/cli/install_hooks.py:86-87` (`gap-P3-G02.md:206`); and stale packaged copies under `.venv/lib/python3.11/site-packages/superclaude/_src/` (do not cite them; `research/04-launchers.md:167`, `research/02-lifecycle.md:327`). | S each, M together (est.) |
 | TD3 Unpinned clauses | Medium | WC-13's ban text and the `:69` person-opened sentence are pinned by no test (`research/06-distribution-evidence.md` U5); root `CLAUDE.md:312` is unpinned; the brief flag table `:309-327` except its three P2 rows (auggie-review, cli-eval, spec-panel) and the "From P2" bullet, which `_check_p2_brief` pins (`tests/skills/test_worker_contract.py:947-955,972`; the unpinned remainder was searched, not proven, `research/02-lifecycle.md` 11.4), the S0-S5, S7, S8 rows, deadline W, nudge strings and the resume-note fields are unpinned (`research/02-lifecycle.md` 6.2); no TIMING test exists for the gate (its 3 s timeout value is pinned, `tests/cli/test_install_hooks.py:827-846`); the `:39` hand-off sentence and `:35` field-name reason are unpinned (`gap-P3-G04.md` 6.1). | S (est.) |
-| TD4 Missing joint tests | Medium | No test runs `orca_worktree.py` and the real guard together (nonce hand-off covered by two suites); none joins `ccsession --auto-name` to `SHIM_TITLE`; none runs the guard or gate under `orca-ide`/`orca-dev`; no timing test for the gate; no test parses a produced worker contract. | M (est.) |
+| TD4 Missing joint tests | Medium | No test runs `orca_worktree.py` and the real guard together (nonce hand-off covered by two suites); none joins `ccsession --auto-name` to `SHIM_TITLE`; since issue 1853 tests run the guard and the gate under `orca-ide`, which both guards now see; none runs them under `orca-dev` or `orca.cmd`, which are still not seen; no timing test for the gate; no test parses a produced worker contract. | M (est.) |
 | TD5 `_find_orca` exception and `CLAUDE_CONFIG_DIR` disagreement | Medium | L32, L33; owner questions C3, C4. | S (est.) |
 | TD6 `degraded` record mismatch | Medium | L25; proposal in `.dev/tasks/to-do/TASK-WF-implementTheLaun-20261107-092804/artifacts/hook-order.md:50-69`; `LEVELS` at `launch-job-identity.sh:74` still has three words. | XS (est.) |
 | TD7 Stale second shim marker | Low | `SHIM_MARKERS[1]` (`orca_worktree.py:774`), pinned at `tests/skills/test_issue_orca_worktree.py:1237` and recorded at `docs/designs/sc-issue-claim-pipeline-flag.md:400`; owner question C17. | XS (est.) |
@@ -2041,7 +2041,7 @@ Effort sizes are editorial estimates in this reference, labelled "est."; none is
 
 | Candidate | Determination | Cited basis | Task |
 |---|---|---|---|
-| Launch-level guard ESCAPE class and approval-forgery guarantee recognise the Orca CLI only under `orca` | **DEFECT** (owner-confirmed 2026-11-11; partial wiring: effective for `orca`, not for `orca-ide`, `orca-dev`, `orca.cmd`) | `gap-P3-G02.md` 3.6; probes re-run 2026-11-12 (15.2 step 5); counter-considerations recorded there (design says full enforcement is not runtime-approved, #442 OPEN; live effect on approval forgery not observed) | linked plan (TD1) |
+| Launch-level guard ESCAPE class and approval-forgery guarantee recognise the Orca CLI only under `orca` and, since issue 1853, `orca-ide` | **DEFECT** (owner-confirmed 2026-11-11; partial wiring: effective for `orca` and, since issue 1853, for `orca-ide`, which both guards now see; not for `orca-dev`, `orca.cmd`, which are still not seen) | `gap-P3-G02.md` 3.6; probes re-run 2026-11-12 (15.2 step 5); counter-considerations recorded there (design says full enforcement is not runtime-approved, #442 OPEN; live effect on approval forgery not observed) | linked plan (TD1) |
 | Worktree gate recognises only `orca worktree create` | documented ceiling: every statement of its reach names the literal command | `gap-P3-G02.md` 3.5 | none |
 | `/sc:implement` has no worker-contract producer | not a DEFECT: future phase P4 with a cited scope decision | L29 | none |
 | Retired automatic Task scheduler | not a DEFECT: Orca's retired legacy code, fenced in three layers; nothing in IronClaude claims it runs | `gap-P3-G01.md` S7, R3 | none |
diff --git a/docs/developer-guide/branch-protection.md b/docs/developer-guide/branch-protection.md
index 3d6ee12ae..2e4900512 100644
--- a/docs/developer-guide/branch-protection.md
+++ b/docs/developer-guide/branch-protection.md
@@ -130,7 +130,7 @@ Preconditions: the slices that add the roles file, the staging ruleset file `.gi
 
 | Step | What | Who | Needs admin rights |
 |---|---|---|---|
-| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 6 and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
+| R0 | Confirm the preconditions: the development tip holds the roles file, the staging ruleset file, the workflow lists and the safety lists; `~/.claude/hooks/launch-level-guard.sh` line 10 reads version 7 (the version that makes both guards see the program name `orca-ide`, issue 1853) and `~/.claude/hooks/launch-level-pre-push.sh` reads version 6 | agent, read-only | no |
 | R1 | Create the staging branch from the development tip (commands below) and keep the printed sha | a person in their own shell (a launched agent session cannot do it); any account with push access | no |
 | R2 | Apply the staging ruleset and read it back (commands below) | the owner | yes (creating a ruleset) |
 | R3 | Enable anything else in the inventory: nothing. Every other setting is inherited, comes with the branch, or is a vendor setting that only the proof can show missing. If the proof shows a review bot silent, fix that vendor setting (it needs an owner of the app account), then close the first proof pull request without merging, cut a fresh head from the staging tip and open a new proof pull request: a frozen run cannot ask a bot to review again, and the same pull request is never run twice. A hand-posted `augment review` comment on the old pull request counts only if the owner records in the tracking issue that it does not prove review on open | the owner, only if needed | only the vendor settings, and those need the app owner |
diff --git a/docs/developer-guide/release-pipeline.md b/docs/developer-guide/release-pipeline.md
index 7874f7408..92aa4301a 100644
--- a/docs/developer-guide/release-pipeline.md
+++ b/docs/developer-guide/release-pipeline.md
@@ -53,7 +53,7 @@ Some places cannot read it, so they hold literal branch names. A test keeps each
 | One ruleset file per role value | `.github/rulesets/protect-<value>.json` | `tests/identity/test_github_files_and_floors.py:47-55` (the file must equal `render_branch(<value>)`) |
 | The issue watcher's approvers branch | `APPROVERS_BRANCH = "integration"` at `src/superclaude/cli/issue_watch/defaults.py:28` | `tests/identity/test_github_files_and_floors.py:86-90` (must equal the development value) |
 
-The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 6 (`launch-level-guard.sh:10`) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
+The hooks never read the file (comment at `tests/identity/test_github_files_and_floors.py:23`). A rename therefore needs a hook version bump: the launch-level guard is at version 7 (`launch-level-guard.sh:10`; version 7 makes both guards see the program name `orca-ide`, issue 1853) and the pre-push hook at version 6 (`launch-level-pre-push.sh:2`). The rename recipe is in [Branch Protection](branch-protection.md#rename-a-branch-role).
 
 ### The staging ruleset
 
diff --git a/docs/user-guide/freshness-hooks.md b/docs/user-guide/freshness-hooks.md
index 793b81029..31fc0b93d 100644
--- a/docs/user-guide/freshness-hooks.md
+++ b/docs/user-guide/freshness-hooks.md
@@ -59,7 +59,9 @@ set. Leave them in place when you remove freshness entries:
   session that `/sc:issue --claim` launched; every other session is ordinary and
   is never blocked. `launch-level-pre-push.sh` is copied too but is not
   registered here: the claim installs it as a git `pre-push` hook. Since 6.4.0
-  the guard (script version 6) and the pre-push hook (version 6) also refuse a
+  the guard (script version 6 then; now version 7, which makes the guard and the
+  worktree guard see the program name `orca-ide`, issue 1853) and the pre-push
+  hook (version 6) also refuse a
   governed session's push to `staging`, the release-candidate branch named in
   `.github/branch-roles.conf`; the protected branches are now `main`, `master`,
   `integration` and `staging`.

New untracked files of this task (not in the start snapshot; read them with your Read tool). All are in the folder /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/ :
t7-version-hits.md (35 lines), pr-notes.md (54 lines), t7-verify-sync.log (249 lines), t7-lint.log (201 lines), t7-test.log (81 lines), t7-repro-base.log (59 lines), t7-repro-changed.log (59 lines), t7-alone-base.log (21 lines), t7-alone-changed.log (21 lines), t7-speed-base.log (18 lines), t7-speed-changed.log (18 lines), t7-hooks-folder.log (98 lines), t7-watcher-plugin.py (39 lines), t7-watcher-skills.tsv (28 long lines), t7-watcher-skills.log (202 lines)
Paths this task changed (the whole touched set): the four documents in the diff below and those fifteen files.
Facts to check, not to take on trust: (1) t7-test.log is a short record written by the implementer, not raw output; `make test` did not exit 0 in either full run, and the record says so. The two raw logs (over 1000 lines each, kept out of git by an owner rule) are /home/coder/workspaces/worktrees/IronClaude/issue-1853/.dev/issues/1853/t7-make-test-run1.log and t7-make-test-run2.log in the same folder; you may read them. (2) The base-commit copy used for the three *-base.log files is the plain folder /tmp/refl1853/base (the tree with the 13 changed tracked files restored from commit 81a417daaff0919dfb62222eb0f9f1cbacde0e54, plus the unchanged tracked folder .dev/issues/1104 that the first test file reads); it may still exist for you to inspect. (3) t7-hooks-folder.log and t7-watcher-skills.log were made with `uv run pytest -p detect1853 -p no:cacheprovider -q --tb=line <folder> tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases`, the folder being tests/hooks and tests/skills; the quiet option prints no test names. (4) `make sync-dev` rewrote only git-ignored generated copies under the project's .claude/ folder; they are not tracked and not in the diff. (5) Nothing is staged: `git diff --cached --name-only` printed nothing before this review. (6) The owner's sentence in ./source.md of the package is the text to compare pr-notes.md against. (7) Since the first review only t7-test.log changed among the earlier files (the delta diff below shows it), and eight files were added: the two alone logs, the two speed logs, the hooks-folder log and the three watcher files.


Delta diff from the previous reviewed tree (empty on the first review): diff --git a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t7-test.log b/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t7-test.log
deleted file mode 100644
index 626a81b19..000000000
--- a/.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t7-test.log
+++ /dev/null
@@ -1,70 +0,0 @@
-Task 7: record of `make test` (which runs `uv run pytest`), 2026-12-25
-
-This file is a short record, not the raw output. The two raw logs are over 1000 lines
-and are kept outside git, in the worktree folder `.dev/issues/1853/`:
-
-  t7-make-test-run1.log  2078 lines  sha256 01d4c2db54ad1742430857f771192f2f7ed3af3afed407c115eabe3dfdfdfa41
-  t7-make-test-run2.log  2070 lines  sha256 51a68f256b469d62e41daf6e84eaca6b0153eaf19c72df1b3be3aa2e9b2b2351
-
-RESULT: `make test` does NOT exit 0. Nine tests fail in every full run. They fail the
-same way on the base commit 81a417daaff0919dfb62222eb0f9f1cbacde0e54 (evidence below),
-and none of them reads a file this change touched.
-
-Full run 1 (changed tree): 10 failed, 54035 passed, 93 skipped, 10 xfailed in 5185.43s, make exit 2
-Full run 2 (changed tree):  9 failed, 54036 passed, 93 skipped, 10 xfailed in 4554.10s, make exit 2
-
-The nine tests that fail in both full runs:
-  tests/unit/test_ccsession_tag.py::test_shim_curates_models_and_preserves_wire_aliases
-      AssertionError: assert ['claude-opus-5-6'] == ['claude-opus...1.0[1m]', ...]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[ordinary]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[show-all]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[member-models]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[restricted]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[compact-override]
-  tests/unit/test_ccsession_tiers.py::test_native_picker_uses_current_curated_rows[individual]
-      KeyError: 'modelPicker' (six times)
-  tests/unit/test_ccsession_tiers.py::test_colliding_tier_model_names_get_the_shims_suffixed_ids
-      AssertionError: assert 'foo-bar' == 'foo/bar'
-  tests/unit/test_ccsession_tiers.py::test_show_all_window_map_names_the_ids_the_picker_shows
-      AssertionError: assert ('claude-gw-foo-bar' in set())
-
-The tenth failure of run 1 only:
-  tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
-      AssertionError: T-SPD-5 backslash-lines-64KB: slowest run 3.792 s, limit 3.5 s
-  It is a time limit missed once while the machine was busy (load 16 to 19). It passed in
-  full run 2, in a run of all of tests/hooks made while three other test runs were going
-  (6506 passed, 8 skipped, 1 xfailed), and alone on both the base copy and the changed tree.
-
-Why the nine fail (order dependence that exists on the base commit):
-  Tests in tests/skills/test_issue_research_runner.py leave a copy of the model data module
-  (the entry `models` of sys.modules) that was loaded from a pytest temporary folder. The
-  nine tests start the model shim in the same process; the shim then imports that leftover
-  copy, finds no bundled model list beside it, and falls back to its built-in minimum
-  (one model, `claude-opus-5-6`). A watcher plugin run over the suite in four parts named
-  that test file as the first place the entry changes; the nine tests pass when that file
-  does not run before them.
-
-Evidence, same command in both trees (three test files, the first is the one that leaves
-the module behind):
-
-  uv run pytest -p no:cacheprovider -q --tb=line tests/skills/test_issue_research_runner.py tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py
-
-  base commit copy (the 13 changed tracked files restored from 81a417daa):
-      9 failed, 989 passed, 1 warning in 585.23s   -> ./artifacts/t7-repro-base.log (59 lines)
-  changed tree:
-      9 failed, 989 passed, 1 warning in 629.61s   -> ./artifacts/t7-repro-changed.log (59 lines)
-  The nine FAILED lines are the same nine names in both files, and the same nine as above.
-
-  Without the first file (tests/unit/test_ccsession_tag.py, tests/unit/test_ccsession_tiers.py
-  and the speed case): 893 passed on the base copy and 893 passed in the changed tree.
-
-  Whole suite collected, only two of the nine run (-k): 2 passed, 1 skipped, 54145 deselected,
-  so collecting the suite is not the cause.
-
-What this change touches: two guard scripts and their plugin copies, one claim script,
-four test files under tests/hooks and tests/skills (not test_issue_research_runner.py),
-and four documents. No file of the nine failing tests, of the model shim, or of
-tests/skills/test_issue_research_runner.py is changed.
-
-Not done here: the order dependence itself is not repaired (out of scope for issue 1853);
-it is listed as a follow-up in ./artifacts/pr-notes.md.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T7.AC4 at=.dev/tasks/to-do/TASK-WF-remediationSourc-20261225-150430/artifacts/t7-test.log:34 anchor="with evidence that it fails the same way on the base commit" chk=amiss:y,false:n,harm:n,constraint:n family=speed-test-evidence fix=Save the raw output of the speed case run alone on the base copy and on the changed tree, and of the all-of-tests/hooks run, under ./artifacts/ and name those files in t7-test.log; or drop the three claims and keep only what the raw logs show covers="a test that fails for a reason unrelated to this change is recorded in `./artifacts/t7-test.log` with evidence that it fails the same way on the base commit" first=A1 origin=new: The tenth failure of full run 1 is `tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]`, a time-limit test of the launch guard script this change edited. The record calls it unrelated on three claims with no saved output: "alone on both the base copy and the changed tree", "6506 passed" for all of tests/hooks, and "load 16 to 19". A search of the artifacts folder and `.dev/issues/1853/` found no log for any of them. What I could verify: it failed in run 1 (.dev/issues/1853/t7-make-test-run1.log:1897, slowest 3.792 s, mean 613.1 ms at :1900) and passed in run 2 (.dev/issues/1853/t7-make-test-run2.log:12).
Saved-probe re-check hit locations (may be empty): artifacts/t7-test.log:33:  tests/hooks/test_launch_level_guard_speed.py::test_speed_large_commands[backslash-lines-64KB]
artifacts/t7-test.log:39:    all four speed cases alone, changed tree: 4 passed, rc=0 -> ./artifacts/t7-speed-changed.log (18 lines)
artifacts/t7-test.log:40:    all four speed cases alone, base copy:    4 passed, rc=0 -> ./artifacts/t7-speed-base.log (18 lines)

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
