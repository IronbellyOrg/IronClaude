## Purpose and decision boundary

This backend variant recommends preserving bounded stage chains, keeping Implement as the build step, adding a structural stage-claim check, and defining Full as execution without publication. These are proposals, not owner answers. Only the owner answers questions (a)–(d); the ship gate and its prerequisites remain outside this issue’s scope. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/.dev/brainstorms/20261202-issue-772-stage-flow/seed-brief.md:28-43.

## Verified baseline and stale claims

The premise that stage chains and Implement are missing is **changed**: the current contract specifies Research alone; Spec → Plan → Implement; Plan → Implement; Implement alone; Debug alone at Full levels. None and Worktree run only their stage, subject to Implement’s special handling. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/docs/designs/issue-watcher-status-pipelines.md:164-170.

The blanket relaunch wording is **still present**, including in the worker contract—not gone as the seed says. It appears in the worker brief, design, and contract. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/templates/worker-brief.txt:27; /home/coder/workspaces/worktrees/IronClaude/issue-772/docs/designs/issue-watcher-status-pipelines.md:66-80; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:331.

Full’s local-commit description remains inconsistent: the design promises one report commit, while the rendered-prompt template forbids all commits without Submit. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/docs/designs/issue-watcher-status-pipelines.md:19-23; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35-49.

## Watcher store contract

`pending` records a consumed launch slot before launch; success becomes `launched`, uncertain effects become `unknown`, and a spawn error becomes `abandoned`. A later cycle sweeps orphaned pending entries and expired launched entries to abandoned. A matching own claim marker can establish `claimed`; that means claim observed, not work completed. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/record.py:573-721; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1329-1369.

Unknown and abandoned entries do not authorize automatic duplicate launches. Operator reset accepts only those two states; claimed is not resettable. Re-arm is separate: it removes a claimed entry, preserves its consumed time in the rolling-day log, and records a new marker floor. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/record.py:741-776.

For an already claimed issue, use this per-Status wording:

| Person moves Status to | Watcher effect | Coordinator continuation |
|---|---|---|
| Research | Remains claimed; no relaunch. | From recorded In review, eligible idle agent receives Research instruction. |
| Spec | Remains claimed; no relaunch. | Same, using the Spec route. |
| Plan | Remains claimed; no relaunch. | Same, using workflow. |
| Debug | Remains claimed; no relaunch. | Same, using troubleshoot. |
| Implement | Conditional re-arm, not guaranteed execution. | Sends implementation only through the continuation request. |
| In review | Remains claimed; no relaunch. | Review resting point, not a stage trigger. |

The watcher reads a claimed issue’s Project item and skips every non-Implement Status. Coordinator continuation is a distinct path, requiring live eligibility and an idle empty prompt; it is not a fresh watcher launch. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1091-1116; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:361-365.

Implement requires a recorded source of Backlog, Ready or In review, a non-None level, no newer coordinator advance marker, and a newest configured-Project event showing an allow-listed human mover. Missing evidence fails closed. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/predicates.py:337-399; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1016-1062.

## (a) Stage movement and re-arm policy

**Options.** Display-only movement would remove existing chained execution. Keeping bounded chains and Implement-only re-arm preserves current behavior. Re-arming all actionable Statuses would enable fresh claims but broaden duplicate-start and accounting risks. Existing chain behavior and the sole re-arm boundary are documented at /home/coder/workspaces/worktrees/IronClaude/issue-772/docs/designs/issue-watcher-status-pipelines.md:147-185.

**Recommended answer:** keep bounded chains and Implement-only watcher re-arm; Research and Debug remain terminal chains. Movement reflects authorized execution or requests an existing-agent continuation; it is not universal launch permission.

**Consequences.** A dead agent is not resurrected by moving to Research, Spec, Plan or Debug. Broader re-arms would require resolving two existing identity limits: adoption is keyed by issue and stage, while result comments suppress repeats of the same approval and stage. Merely deleting claimed entries cannot solve either. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:341-354; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:366.

1. **A1 — Preserve state safety.** Retain marker floors, consumed-slot accounting, and issue-local rollback before pending; rollback must not erase global rate-limit state. Implementation boundary: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:995-1088. Extend /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_watch/test_cycle.py:5526-5654 to cover all six table destinations, repeated cycles, day-cap refusal, and coordinator-marker refusal; require zero duplicate launches.
2. **A2 — Replace the blanket relaunch sentence** in the three sources cited above with the table’s distinction between watcher re-arm and coordinator continuation. Update both wording pins together: /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_pipeline/test_brief.py:313-320 and /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_worker_contract.py:3975-3992. Tests shall reject claims that every allowed Status re-arms.

## (b) Build step

**Options.** Use existing Implement; introduce another Build stage; or enable Implement at None. Another stage duplicates the current execution boundary; enabling None changes its worker contract. Current None explicitly starts no Implement worker, while Worktree requests coordinator continuation and Full runs implementation. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:331; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:63-67.

**Recommended answer:** Implement already supplies the build step; add neither another Status nor None execution.

**Consequences.** Implementation needs exactly one eligible existing tasklist. Missing, ambiguous, failed or completed-only packages do not become guessed inputs. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:109-111.

3. **B1 — Pin existing behavior**, not a new build API. Preserve None refusal in /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:1016-1025 and the two Implement blocks cited above. Extend /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_orca_worktree.py:1306-1321 with zero/one/multiple tasklist contract cases; keep /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/issue_pipeline/test_brief.py:307-310 asserting no None Implement brief.

## (c) Stage-claim validation and worker contract

**Options.** Text tests alone are smallest but do not inspect generated claims. A shared check in the existing script can inspect the actual handoff before execution. A separate validator script would add another interface without a demonstrated need. Currently prompt rendering selects blocks and reads the template, not the generated next-step commands. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py:906-960.

**Recommended answer:** add one structural checker to that existing script and call it from claim Wave 5 for every stage claim, including None, before posting or handoff. Governed prompt rendering and coordinator adoption shall reuse it. These are proposed integration points, not existing enforcement.

**Consequences.** The check can enforce unique Stage/Level headers, executable command order, stage/level boundaries and the narrow criteria-append exception. It cannot prove issue understanding, artifact quality, actual Skill invocation, or approval legitimacy. Worker Skill invocation remains a session duty. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md:5-12; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:14-16; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:63.

4. **C1 — Validate the declared chain**, allowing Spec design or brainstorm → design, followed at Full by workflow → implement; permit the existing criteria append only in its documented form. Reject duplicate/missing headers, mismatched stage/level, extra executable commands and malformed boundaries without executing file text. Define this in /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/claim.md:98-107 and its template cited above. Add filled-template positive and negative cases to /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_orca_worktree.py:1283-1339.
5. **C2 — Fail closed before execution.** A rejected stage file shall produce a fixed failure reason, no prompt replacement and no dependent start. None gets a standalone check call; governed paths check before both rendering and accepting a kept prompt. Pin those instructions in /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_protocol.py:1-13 and test script outcomes in the rendering suite above. Live stage-claim output remains **UNVERIFIED**; fixture tests must not be described as a live claim observation.

## (d) One meaning of Full

**Options.** Full could mean stage-only plus a local commit, a complete selected chain without commits, or complete execution including publication. The first conflicts with existing chains; the third erases Submit’s distinction. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/refs/chains.md:29-41; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/commands/issue.md:43-45.

**Recommended answer and canonical wording:** “Full runs the selected next-step chain through its last step, without a separate launch-level plan-boundary wait; it stages nothing, makes no commit, pushes nothing and opens no pull request. It does not waive command-owned safety stops.” Research can end with a report and Debug with a remediation package; Full does not promise implementation for every stage. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:35-36,51-73.

6. **D1 — Align Full’s description** in the command, design, launch template, claim reference and chains reference cited above. Manual claims without a stage retain recommended routes; watcher claims supply explicit stage and level, rather than sharing the manual default. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/launch.py:121-142. Pin wording and chain matrices in both skill test suites named under C1–C2.
7. **D2 — Remove Worktree Plan’s contradictory generic wait.** The Plan-specific rendered prompt shall clearly stop with its result, without requesting implementation approval. Preserve Implement’s separate continuation path. Extend /home/coder/workspaces/worktrees/IronClaude/issue-772/tests/skills/test_issue_orca_worktree.py:1294-1321 against /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md:28-33. Preserve Submit authorization restrictions; coordinator Full Submit remains refused pending A5 at /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:338.

## Operations and acceptance limits

The watcher caps candidates at ten and consumed launches at fifty per rolling day; those are launch controls, not spending limits for commands inside a chain. Source: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_watch/cycle.py:33-46,943-952. Actual chain cost and duration are **UNVERIFIED**. No new budget service or retry loop is proposed.

Coordinator duties remain: verify current eligibility, admit results, reconcile uncertain starts rather than launch again, and retain approval boundaries. Successful completion moves all five stages to In review; failed, blocked and partial results do not. Completion’s Status read/write is not atomic, so documentation shall not promise transactional protection against a concurrent person move. Sources: /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/core/WORKER-CONTRACT.md:330-354; /home/coder/workspaces/worktrees/IronClaude/issue-772/src/superclaude/cli/issue_pipeline/complete.py:22-28,59-65.

Acceptance requires the proposed tests plus the preserved no-duplicate-launch cases, not merely matching prose. No tests or live claims were run for this specification; no ship-gate change is authorized.
