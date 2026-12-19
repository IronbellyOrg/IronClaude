---
topic: "Enable Worktree and Full launch levels in the issue watcher without the blanket GOVERNED_LEVELS_ALLOWED gate"
adversarial_status: success
convergence: 0.80
base_variant: "sonnet:analyzer (tiebreaker); content follows the scoring matrix"
depth: quick
created: 2026-11-24
---

# Opening Worktree and Full in the issue watcher: recommendation

Read-only analysis. Nothing in the source was changed. Claims marked UNVERIFIED were not checked by reading the file or by a run.

## 1. Recommendation (one option)

Replace the one boolean with a per-level code constant, open Worktree and Full only, and keep the rest of the guard stack unchanged. Do not add a watcher-side runtime check.

1. `launch.py`: replace `GOVERNED_LEVELS_ALLOWED = False` (line 48) with `OPEN_LEVELS: frozenset[str] = frozenset()`. The members are Pipeline names: `"Worktree"`, `"Full"`. `"Full Submit"` is never a member. Renaming the symbol makes every old reference fail loudly. It stays a code constant, so there is no config key and no environment variable, as the docstring and the design require.
2. `cycle.py`, the gate at lines 1031 to 1036: gated when the examined pipeline is not None and not in `OPEN_LEVELS`. Add the same check once more right after `item = self._revalidate(c)` (line 1143), on the re-read `item.pipeline_name`, raising `_Skip("level_gated")` before `build_claim_prompt` and before anything is written. `_revalidate` already forces the re-read Status and Pipeline to equal the examined ones (lines 1100 to 1104), so this is a cheap backstop, not a new path. Reuse the `level_gated` reason: no new reason, no `audit.py` change.
3. Self-approval stays closed: treat a governed level as gated when the approval was given by the account the watcher launches with (`approval.approver_id` against `self.account_id`, both visible in `_launch` at lines 1174 to 1176). Today this is only a warning (`approver_is_launch_account`, design 19.7), and a test makes it the default in the fixtures (`test_cycle.py:2875`). UNVERIFIED: that the two ids are comparable as they stand; check in the implementation.
4. Open the levels in two small commits in one pull request, each with the observation records of its own level (section 3): first `{"Worktree"}`, then `{"Worktree", "Full"}`. If the Full observations are not ready, ship only the first commit.
5. Fix the docs (section 6).

Why one constant per level and not the alternatives:

- Flip the boolean: also opens Full Submit, and the coupling test then needs every observation at once.
- Config key or environment variable: forbidden; `~/.config/superclaude` is not tamper-protected, and a governed agent's own session could be steered to write there.
- A runtime "guard is ready" check in the watcher, or a recorded "observations passed" file: it can only close a level, never prove it open. Same-user files (`~/.claude/state`, `~/.config/superclaude`, the hook, `settings.json`) can be forged by the same user the agent runs as, so the check would prove only that a file says so. A code-pinned hash of the guard breaks on every legitimate guard upgrade. `launch.py` imports only stdlib, `runner` and `_ORCA_CLIS` (its docstring, design 5.3), so reusing the claim's IR-4 code means breaking that rule or duplicating it. The claim already runs the IR-4 preflight (`orca_worktree.py`, `enforcement_preflight`, around lines 993 to 1010 and 1781 to 1800) before any pending record or agent, and refuses with `W-ENFORCEMENT-ABSENT`. What the watcher records when the claim session refuses is UNVERIFIED (A-001); the negative run in section 3 settles it, and only then is a watcher preflight worth reconsidering.

## 2. What must hold before opening (evidence, per level)

Every observation in `tests/hooks/test_launch_level_observations.py` is a `pytest.skip` today (verified, lines 79 to 110): OB-H1 items 1 to 9, OB-H2, OB-H3, OB-CTX. The coupling test treats OB-H1 item 1, OB-H1 item 5, OB-H2 and OB-H3 as the gate items (line 82). Design section 7 (line 202) asks for item 1 only before `full` or `--submit`, and item 5 before any level. `claim.md:136` and `issue-watcher-status-pipelines.md:104` take the stricter reading, item 1, OB-H2 and OB-H3 before any governed claim. Use the stricter one for both levels: if a subagent payload does not carry the parent session id, a subagent is an ordinary caller, because identity loss fails open (design section 3), and it could do what the guard blocks.

Run once on a disposable test issue, as the owner, with the results committed as records.

| Level | Required |
|---|---|
| Worktree | OB-H1 items 1 and 5; OB-H2 (the registrations a launched agent really sees, bind before the first tool call); OB-H3 Worktree leg (agent stops at the plan boundary, a person unlocks by typing the implement prompt); negative run: remove or disable the guard on the test host and confirm the claim refuses and nothing launches, and write down what `dispatch.json` shows afterwards (A-001) |
| Full | all of the above, plus OB-H3 Full leg (agent runs to the last step, commit, push, PR, issue write and escape are refused, git commands logged per U10, tree left uncommitted) and the L2 pre-push observation of design 19.5 on a disposable local bare remote |
| Full Submit | nothing run, stays closed |

OB-H1 items 2, 3, 4, 6 to 9 and OB-CTX are not in the coupling test's gate list; run the log-only probe once anyway, since it is one session and it records them all.

How the records tie to the gate (a design choice, UNVERIFIED that the maintainers intended it): split `OB-H3` into `OB-H3 worktree`, `OB-H3 full`, `OB-H3 L2`, `OB-H3 full-submit`; replace each opened item's skipped test by a test that reads a committed record file (for example under `tests/hooks/fixtures/launch_level/observations/`) with the date, the host, the log lines and `result: pass`. A record is reviewed text, not proof, but it makes the commit that opens a level the commit that carries its evidence.

## 3. How the launched agent is confined

Verified first-hand in `~/.claude/hooks/launch-level-guard.sh` (version 2), `launch-level-pre-push.sh` and `templates/launch-prompt.md`:

| What | Mechanism | Holds at |
|---|---|---|
| Commit, push, PR, `/sc:pr-submit`, unreadable skill name | guard grid (COMMIT, PUSH, SUBMIT, SKILL) | blocked at W, WA, F; allowed only at FS |
| Push to main or master; non-canonical push forms; merge; `gh api` writes; MCP writes | grid classes PROTECTED, PUSHFORM, MERGE, GHWRITE, MCP | blocked at every level, FS included |
| `gh issue`, `gh label`, `gh project` writes | class ISSUE | blocked at every level |
| Starting or messaging another agent (`orca`, `claude -p`, `ccsession`, `tmux`, `SendMessage`, `/sc:issue`) | class ESCAPE | blocked at every level; this is what stops a self-typed `/sc:implement` approval |
| Touching the guard store, `settings.json`, hooks, `.git/config`, `.config/superclaude`; `issue-pipeline complete`, `release-worker`, `adopt-*`, `record-*` | class TAMPER (text match; the verbs are best effort, the grant row is the control) | blocked at every level |
| Scheduling a later turn (cron, wake-up) | class TURN | blocked only at W (before approval); allowed at WA, F, FS |
| Pushing to main or master even when the text layer misses | L2 pre-push hook, only if installed and owned | refuses governed or unknown actors for those two refs only |
| Only the three-line `.dev/issues/<N>/result.md` as the report channel; no `/sc:implement` or `/task` before approval; no commit, nothing staged at Full; `git status --short` at the end | prompt text of `launch-prompt.md` (the claim assembles it by code, but the agent follows it by instruction) | not enforced by the hook |
| Local file writes | none: Edit, Write and NotebookEdit get only the tamper-path check (design O-8, default "no") | unconfined |

Consequences to tell the owner plainly:

- "Writes only `.dev/issues/<N>/result.md`" is the rule for what the coordinator reads (`WORKER-CONTRACT.md:302`, `launch-prompt.md` last block), not a write confinement. The stage commands write reports and tasklists, and a Full agent can edit source in its own worktree. Nothing leaves the machine without a commit and a push, both blocked. Gating local writes (O-8 alternative, `.dev/` only) would mean a guard change, a version bump to 3 and a reinstall on every host; not recommended in this change.
- The outward channel (GitHub, other sessions, the main branch) is confined by a same-user text guard, not a sandbox (design section 1, R1, R10, LIM-1 to LIM-20). A script the agent writes and runs can call the API with the shared `gh` login; the complete control is a token without issues and projects write for launched agents (`issue-watcher-status-pipelines.md` section 11, "a Coder row, Task 27"). UNVERIFIED whether that row is done. Confirm it before opening, or accept the residual in writing.
- Typed go: nothing at Worktree or Full can push or merge. At Worktree an unattended run stops at "Waiting for approval", and only a person typing `/sc:implement` or `/task` in that session releases it. Any push or PR remains the owner's typed go in chat. The coordinator, not the agent, posts to the issue (`complete`, WORKER-CONTRACT line 302).
- IR-7 (L2 absent) stays a warning (`IR7_REFUSE = False`, `orca_worktree.py:859`). Do not change it in this commit; it needs its own owner approval after the #442 observations. Until then a missing L2 hook means the text layer alone stands between a Full agent and a push to main.

## 4. Tests that prove it

- `tests/issue_watch/test_cycle.py` (lines 2792 to 2827, 2861 to 2872): parametrize over the open set. With the empty set, Worktree, Full and Full Submit end `level_gated`, no Orca call, no store write, no `prompts` file (as today). With `{"Worktree"}`: Worktree launches with `--pipeline worktree --stage <s>`, Full and Full Submit stay gated. With `{"Worktree","Full"}`: both launch, Full Submit stays gated. Dry run reports `would_launch` only for open levels. A case where the re-read pipeline differs from the examined one fails `revalidation_failed` (existing, line 2861) and a case with an open set that no longer holds the re-read level ends `level_gated` after the re-read. Replace the monkeypatch at line 2865 with the set. Add: an approval given by the launch account at an open level ends `level_gated`.
- `tests/hooks/test_launch_level_observations.py` (lines 79 to 110): replace `_gate_may_be_open(gate: bool, pending)` by a per-level map. Each level in `OPEN_LEVELS` must have none of its own gate items pending. Unconditional: `"Full Submit" not in launch.OPEN_LEVELS` and `launch.OPEN_LEVELS <= {"Worktree", "Full"}`. Keep the rule's own unit test.
- `tests/issue_watch/test_first_run.py` (lines 305, 326 to 329): `ship_gate` line names the open levels, for example `ship_gate: open for Worktree, Full (Full Submit closed)`; closed when empty.
- `tests/issue_watch/test_launch.py` (not read, UNVERIFIED): confirm `PROMPT_PATTERN` and `build_claim_prompt` tests still pass unchanged; the change does not touch them.
- Guard side: none new; `tests/hooks/test_launch_level_guard*.py` already pin the grid. Do not edit the guard.

## 5. Exact files a later change touches

Code:
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/launch.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/cycle.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/cli/issue_watch/first_run.py`

Tests:
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_cycle.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/issue_watch/test_first_run.py`
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/hooks/test_launch_level_observations.py`
- new record files under `/home/coder/workspaces/worktrees/IronClaude/Coordinator/tests/hooks/fixtures/launch_level/observations/` (a design choice)

Docs and installed primitive text (edit in `src/`, then `make sync-dev`):
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher.md` (line 972, the ship gate paragraph)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-status-pipelines.md` (line 11, line 19, line 104)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/issue-watcher-setup.md` (lines 183 and 709)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/docs/designs/sc-issue-launch-level-hook.md` (section 19.8 "Pending", and the status line)
- `/home/coder/workspaces/worktrees/IronClaude/Coordinator/src/superclaude/skills/sc-issue-protocol/refs/claim.md` (line 136, the ship gate sentence)

Not touched: `launch-level-guard.sh`, `launch-level-pre-push.sh`, `launch-job-identity.sh`, `orca_worktree.py`, `templates/launch-prompt.md`, `audit.py` (`level_gated` already maps to ("skip", 0) at line 84), `IR7_REFUSE`.

## 6. Doc drift to fix first

`issue-watcher-status-pipelines.md` line 19 says Full is "worktree plus one local commit of the report on the issue branch". The guard denies COMMIT at F (`launch-level-guard.sh`, `COMMIT:F` in the grid) and `launch-prompt.md` says "Make no commit, push no branch". The shipped behaviour is no commit at Full, so fix the table (also the Debug and Research rows that repeat it). UNVERIFIED which the owner meant; if the owner wants a local commit at Full, that is a guard change and a version bump, not part of this recommendation.

## 7. Risks and UNVERIFIED

- No governed session has ever run; every OB item is skipped. Whether the registrations in `~/.claude/settings.json` (lines 84, 218, 228) are the ones a launched agent uses is OB-H2.
- Identity loss fails open (missing session id, `jq` absent). OB-H1 item 1 is the control.
- Residual: scripts and indirect commands (R1, R10) and a shared `gh` login with write scope. Token scoping is the real control, status UNVERIFIED.
- After the claim's IR-4 refusal the watcher's record of the issue is UNVERIFIED (A-001). Run the negative case before opening.
- `approval.approver_id` and `self.account_id` comparability (element 3) is UNVERIFIED.
- The test of per-level observations as committed record files is a choice, not an existing convention.
- Owner decision of 2026-11-19 (every push and merge needs a person's typed go in chat) is not weakened: neither level can push or merge, and the opening commit is itself a reviewed change.
