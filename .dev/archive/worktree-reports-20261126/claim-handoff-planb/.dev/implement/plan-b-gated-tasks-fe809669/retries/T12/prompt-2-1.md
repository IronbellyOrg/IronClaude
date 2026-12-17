3759dffe10745a13b4159eaf774d30d3e3b84c5f
Review one task for spec compliance.

Task brief: ## Task 12: Document the coordinator handoff in the claim command and protocol

Depends on: Task 11

Edit `src/superclaude/commands/issue.md` (the `--pipeline none` row and Outputs text, lines 16 and 43-44), `src/superclaude/skills/sc-issue-protocol/SKILL.md` (Wave 6 ending for `none`, Wave 7) and `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (final output for `none`), with `tests/skills/test_issue_protocol.py`, `tests/skills/test_issue_orca_worktree.py` and `tests/commands/test_issue_command.py` (which pins the `--pipeline` row at :112-113, the claim row's `launch-prompt.md` and `worktree.json` text at :172 and the `--pipeline none` example at :174). No claim code changes under B1b. The text says: a claim at `--pipeline none` leaves its files in the checkout that ran it; when a coordinator owns the issue it runs `orca_worktree.py worktree --repo <R> --number <N> --base origin/<B> --source <that folder>` and starts the worker in the printed path; the script creates the worktree with no agent (`orca_worktree.py:681-697` passes no `--agent`, so it is not seen by the require-orca-worktree-agent hook) and closes the plain first tab, so the coordinator must run `worker-start` straight after it, which supplies the agent the project rule asks for; the text says this openly (the owner accepted it as Q41, answer A); its reuse lookup (marker, record, basename, branch) prevents a second `issue-<N>`.

Why B1b needs a worktree with no agent: the script must create the worktree and copy `.dev/issues/<N>/` into it before any agent starts, and a create that carries an agent would start that agent before the copy (the script's own docstring gives this reason, `orca_worktree.py:30-31`). The coordinator's `worker-start --worktree path:<that worktree>` then supplies the agent moments later, so the project rule that every worktree gets an agent is met by the coordinator, not by the script. Risk and mitigation: if the coordinator is down, or crashes between the script and `worker-start`, the worktree sits empty, with no agent and no terminal (the script closed the plain first tab), and nothing runs in it. Nothing starts while the coordinator is down (Decision 5), and the adoption row of Task 3 is still `reserved`, so on its next wake the coordinator finds the row, reuses the worktree through the script's reuse lookup instead of creating a second one, and then runs `worker-start`. A person sees the empty worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.

Also check and, where a sentence becomes false, revise `docs/designs/sc-issue-claim-pipeline-flag.md`, `docs/designs/sc-issue-command.md` and `docs/designs/sc-issue-launch-level-hook.md`, which describe the `--pipeline` levels and the guard. The text keeps `--pipeline worktree` and `full` unchanged for a person who claims without a coordinator.

Start condition: waits on Task 11.

Acceptance criteria:
- T12.AC1: The three files describe the handoff in the same words, say that the script creates the worktree without an agent, why (the copy must come first), that `worker-start` follows at once, and what an empty worktree means when the coordinator is down and how the coordinator recovers it, and the three design documents named above have no sentence that contradicts the new handoff. The existing 27 flag and level checks in tests/skills/test_issue_protocol.py still pass with a new check for the handoff paragraph.
- T12.AC2: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_orca_worktree.py tests/commands/test_issue_command.py tests/hooks/test_require_orca_worktree_agent.py -v` passes, and `make sync-dev` followed by `make verify-sync` passes with no staged `.claude/` path.
Global constraints: 
- Plan only. This is Plan B of two; Plan A (package `TASK-WF-planDecision6BFo-20261114-174909`) holds Tasks 16, 1, 2, 8, 3 to 7 and 19. The owner decisions are answered in Plan A Task 19; what stays open are facts the first live test must measure (Plan A Task 8). Task numbers are stable across both plans, so they are not contiguous here.
- File order is the gate. `/sc:implement` runs items in file order and ignores `Depends on` and `Start condition` text, so Task 20 (the owner-run gate: the first live test run and recorded in docs/designs/issue-pipeline-fu1.md) comes first and no later item runs before the owner has recorded it. This file has no managed-plan front matter on purpose, so `/sc:implement` cannot run it as a managed plan; run it only on the owner's separate go (it is already in its own package, so Plan A's archive does not touch it). A `Depends on` line names only a task earlier in this file or a task of Plan A. No push, PR, GitHub write or Orca write verb is authorized by this plan.
- Rebase first. This plan was written on base 0406ef5b0. origin/master is now d4d1662a8 and already holds PR #539 (sweep) and PR #548 (the D2 "claim-only" superseded note in docs/designs/issue-watcher.md). Every task below starts from a worktree based on current origin/master.
- Evidence for every factual claim is in ./artifacts/validation.md (read-only measurements, file and line citations, and what is UNVERIFIED). Real code locations are in ./artifacts/codegraph-grounding.md.
- Chosen claim-side change: B1b, the watcher claims with `--pipeline none` and the coordinator runs the existing `orca_worktree.py worktree` step, then `worker-start --worktree path:<that worktree>`. The owner confirmed it on 2026-11-14 and again on 2026-11-15 (Q35 = B1b; the first reply wrote "Q53 b1b" next to "2. Approved", read as Q35). B2, a new claim level, is not built.
- Owner answers: see Plan A Task 19.
- Owner decision Q34 (2026-11-14): the plan-writing worker runs without the launch-level guard (G1) for ONE test issue only. The written acceptance must cover the loss of the guard itself (no block on commit, push, merge, GitHub writes or /sc:implement), the owner writes that issue's text, and it is not stretched from the Decision 1 acceptance of permission checks off. Before any other issue runs through this flow, the guard is changed (G2, Tasks 13 to 15 of this file).
- Accepted earlier and carried here: only the coordinator tells the worker to proceed; one person-opened coordinator owns all watcher-claimed issues on this host with a lock per issue; nothing starts while the coordinator is down; one grant row per pipeline issue; one GitHub login on this host means an agent could apply the approval label or post the approval comment (Decision 4, accepted).
- New code goes in a new package `src/superclaude/cli/issue_pipeline/` and tests in `tests/issue_pipeline/`. The tests in tests/issue_watch/test_module_boundaries.py pin what each issue_watch module may import, and tests/issue_watch/test_no_text.py forbids a gh call that asks for comment text, so issue_pipeline imports from issue_watch and never the reverse.
- Never edit `.claude/` mirrors; edit `src/superclaude/` and run `make sync-dev`. Always stage `.dev/tasks` and the `src/` changes, never `.claude/`; commit only when the owner asks.
- The merged requirements file in the brainstorm folder is not edited by any task; Plan A Task 19 writes the change list for it inside this package.
- Every command is run with `uv run`.
Start sha: 3759dffe10745a13b4159eaf774d30d3e3b84c5f
Diff against the start snapshot (git diff 3759dffe10745a13b4159eaf774d30d3e3b84c5f ec31d812156c414ef8e794c835ce55cced1f7a7e, .dev/implement excluded; new files are shown whole). Codegraph context: index_state: fresh, checked_at: 2026-11-17T05:53:42Z, worktree_root and projectPath: /home/coder/workspaces/worktrees/IronClaude/claim-handoff-planb; call codegraph only when index_state: fresh, never to widen scope. Q2b: as in the first review.
diff --git a/docs/designs/sc-issue-claim-pipeline-flag.md b/docs/designs/sc-issue-claim-pipeline-flag.md
index abe1f2daf..194fb3579 100644
--- a/docs/designs/sc-issue-claim-pipeline-flag.md
+++ b/docs/designs/sc-issue-claim-pipeline-flag.md
@@ -21,7 +21,7 @@ Today `/sc:issue --claim` assigns the issue, checks its accuracy, writes `next-s
 | `worktree` (default) | `--pipeline worktree` or nothing | An Orca worktree `issue-<N>` is created (or reused) and a Claude Code agent is launched in it. It runs `next-steps.md` up to the plan boundary. | An approved plan: it prints the plan path and "Waiting for approval" until a human approves |
 | `full` | `--pipeline full` | Same, but the agent runs every step including `/sc:implement` or `/task`. | Finished implementation, unstaged, uncommitted, unpushed |
 | `full` + `--submit` | `--pipeline full --submit` | Same, then the agent commits, pushes a feature branch to `origin` and runs `/sc:pr-submit --monitor 3`. | A pushed branch with an open PR on the fork |
-| `none` | `--pipeline none` | The claim ends after the comments (amended 2026-11-08): no worktree is created, no agent is launched. | Nothing runs; the user runs `next-steps.md` from the main checkout's `.dev/issues/<N>/` |
+| `none` | `--pipeline none` | The claim ends after the comments (amended 2026-11-08): no worktree is created, no agent is launched. | The claim itself runs nothing. Without a coordinator, the user runs `next-steps.md` from the main checkout's `.dev/issues/<N>/`. With a coordinator that owns the issue (amended 2026-11-17), the coordinator creates the worktree with `orca_worktree.py worktree` and starts a worker in it with `worker-start`; see the "Coordinator handoff for `--pipeline none`" paragraph of `src/superclaude/commands/issue.md` |
 
 No level merges anything. Humans only review and merge; nobody opens a PR by hand, because with `--submit` the agent's `/sc:pr-submit` opens it.
 
diff --git a/docs/designs/sc-issue-command.md b/docs/designs/sc-issue-command.md
index d0343d524..6a45d5395 100644
--- a/docs/designs/sc-issue-command.md
+++ b/docs/designs/sc-issue-command.md
@@ -41,7 +41,7 @@ Every row is binding. "Owner" is the issue author's comments of 2026-10-30; "Com
 | B14 | Brainstorm and implement work after a claim runs on T1 or T2 by complexity. | Owner, 2026-10-30 14:15 |
 | B15 | Order of work for this feature: `/sc:design`, then `/sc:workflow`, then `/sc:implement` (the issue body's "before invoking Brainstorm" is superseded). | Coordinator brief carrying the owner instruction |
 | B16 | After `next-steps.md` is written and both comments are posted, the claim creates (or reuses) an Orca worktree `issue-<N>` and copies `.dev/issues/<N>/` into it. Orca is required (`E-ORCA-REQUIRED`); every later failure is a warning and the claim stays a success. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
-| B17 | Launch levels through `--pipeline`: `worktree` (default, plans and waits for approval), `full` (also implements, no commit or push), `none` (no worktree and no agent; amended 2026-11-08, it was "worktree only, no agent" before every worktree needed an agent). The agent starts behind the ccsession shim through `orca agent launch --surface terminal`. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
+| B17 | Launch levels through `--pipeline`: `worktree` (default, plans and waits for approval), `full` (also implements, no commit or push), `none` (no worktree and no agent; amended 2026-11-08, it was "worktree only, no agent" before every worktree needed an agent; amended 2026-11-17, the claim still makes no worktree and no agent, and a coordinator that owns the issue may then create the worktree and start a worker, see "Coordinator handoff for `--pipeline none`" in `src/superclaude/commands/issue.md`). For `worktree` and `full` the agent starts behind the ccsession shim through `orca agent launch --surface terminal`. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
 | B18 | `--submit` (with `--pipeline full` only) turns on the commit, the push of a feature branch and `/sc:pr-submit --monitor 3`. Nothing merges at any level; humans only review and merge. | Owner, 2026-11-05; `docs/designs/sc-issue-claim-pipeline-flag.md` |
 
 ## 3. Corrections to the issue text
diff --git a/docs/designs/sc-issue-launch-level-hook.md b/docs/designs/sc-issue-launch-level-hook.md
index f79f80daa..5027f3e9b 100644
--- a/docs/designs/sc-issue-launch-level-hook.md
+++ b/docs/designs/sc-issue-launch-level-hook.md
@@ -20,7 +20,7 @@ This updated design is authoritative for **new planning**. `merged-requirements.
 
 ## 1. Purpose and scope
 
-One script, `launch-level-guard.sh`, enforces the level that `/sc:issue --claim --pipeline <level>` gives a launched agent. Only sessions the claim script launched are governed; every other session is ordinary and never blocked.
+One script, `launch-level-guard.sh`, enforces the level that `/sc:issue --claim --pipeline <level>` gives a launched agent. Only sessions the claim script launched are governed; every other session is ordinary and never blocked. A worker that a coordinator starts after a `--pipeline none` claim (the coordinator handoff, amended 2026-11-17) is not launched by the claim script, so this guard does not govern it.
 
 | Level | Short | Allowed |
 |---|---|---|
diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 60219e739..b2be54a23 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -79,6 +79,8 @@ Every file starts from a template of the skill and stays under `.dev/issues/`:
 
 After a claim, the launched agent works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.
 
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+
 ## Boundaries
 
 **Will:**
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index e635a128f..a14a5e89b 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -135,6 +135,8 @@ enforcement_hook: installed | missing | null
 
 For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `launch_status` is `not_requested` for `--pipeline none` and when `worktree_status` is `failed`. `worktree_match_key` is `null` for a newly created worktree. `enforcement_hook` reports the IR-4 preflight of the launch: `installed` means it passed (also when the launch then failed), `missing` means it failed and the launch was refused (`launch_status` `failed`, `launch_warning` `W-ENFORCEMENT-ABSENT`, no agent started), and `null` means no preflight ran (no agent requested, `already_launched`, or a launch that failed before the preflight). `launch_warning` is the first launch code: a `launched` claim without an L2 pre-push layer carries `W-LAUNCH-NOT-CCSESSION` there when that also applies, else `W-L2-ABSENT`. The claim `status` stays `success` through any worktree or launch warning.
 
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+
 Create mode adds these three fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
 
 ```yaml
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index c45cac880..553afdb6a 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -92,6 +92,8 @@ Load `refs/chains.md`.
 3. A post or edit that fails -> STOP `E-POST-FAILED`; the files stay in `<D>`, and a re-run edits rather than duplicates because of the markers.
 4. After both comments are posted, run Wave 7, then Wave 8, unless `--pipeline` is `none`: then the claim ends here, with no Wave 7 and no Wave 8 (no worktree is created, no agent is launched, no `<D>/worktree.json` is written). A STOP anywhere in Waves 0 to 6, including `E-POST-FAILED`, means no Orca call after the Wave 0 check. Do not stage or commit `.dev/issues/` (default D24).
 
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+
 ## Wave 7: worktree (orchestrator, no worker)
 
 Does not run for `--pipeline none` (the claim ends after the comments). For `worktree` and `full` it runs after both comments are posted:
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index b3d5458c4..f8e89060f 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -856,3 +856,44 @@ def test_command_and_skill_agree_on_the_new_create_boundaries():
     assert "issue types, issue fields" in command
     assert "an issue type, an issue field" in skill
     assert "fixed set" not in command
+
+
+HANDOFF_START = "Coordinator handoff for `--pipeline none`:"
+
+
+def _handoff_paragraph(path: Path) -> str:
+    paragraphs = [p for p in _text(path).split("\n\n") if p.startswith(HANDOFF_START)]
+    assert len(paragraphs) == 1, f"{path.name}: expected one handoff paragraph"
+    return paragraphs[0]
+
+
+HANDOFF_FILES = [COMMANDS / "issue.md", SKILL, REFS / "claim.md"]
+
+
+def test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files():
+    paragraphs = {_handoff_paragraph(path) for path in HANDOFF_FILES}
+    assert len(paragraphs) == 1
+
+
+@pytest.mark.parametrize(
+    "needle",
+    [
+        "the claim leaves its files in the checkout that ran it",
+        "it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments)",
+        "worker-start --worktree path:<the printed path>",
+        "The script creates the worktree with no agent",
+        "it must copy `.dev/issues/<N>/` into the worktree before any agent starts",
+        "the coordinator must run `worker-start` straight after it",
+        "the worktree stays empty, with no agent and no terminal",
+        "adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself",
+        "a worker in that worktree settles the row as `started` with its Dispatch id",
+        "reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch)",
+        "orca worktree ps",
+    ],
+)
+def test_the_coordinator_handoff_paragraph_states(needle):
+    assert needle in _handoff_paragraph(COMMANDS / "issue.md")
+
+
+def test_the_claim_still_writes_no_worktree_record_for_pipeline_none():
+    assert "no `<D>/worktree.json` is written" in _text(REFS / "claim.md")
Delta diff from the previous reviewed tree (empty on the first review): 
diff --git a/src/superclaude/commands/issue.md b/src/superclaude/commands/issue.md
index 65d581bf0..b2be54a23 100644
--- a/src/superclaude/commands/issue.md
+++ b/src/superclaude/commands/issue.md
@@ -79,7 +79,7 @@ Every file starts from a template of the skill and stays under `.dev/issues/`:
 
 After a claim, the launched agent works from `.dev/issues/<N>/launch-prompt.md` and `next-steps.md` in the worktree, in order, after the `/model` line `next-steps.md` starts with. With `--pipeline none` no worktree is created and no agent is launched: open `.dev/issues/<N>/next-steps.md` in this checkout and run its commands in your own session.
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it; on its next wake the coordinator finds its adoption row still `reserved`, reuses the worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`, and then runs `worker-start`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
 ## Boundaries
 
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index 4d0477704..a14a5e89b 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -135,7 +135,7 @@ enforcement_hook: installed | missing | null
 
 For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `launch_status` is `not_requested` for `--pipeline none` and when `worktree_status` is `failed`. `worktree_match_key` is `null` for a newly created worktree. `enforcement_hook` reports the IR-4 preflight of the launch: `installed` means it passed (also when the launch then failed), `missing` means it failed and the launch was refused (`launch_status` `failed`, `launch_warning` `W-ENFORCEMENT-ABSENT`, no agent started), and `null` means no preflight ran (no agent requested, `already_launched`, or a launch that failed before the preflight). `launch_warning` is the first launch code: a `launched` claim without an L2 pre-push layer carries `W-LAUNCH-NOT-CCSESSION` there when that also applies, else `W-L2-ABSENT`. The claim `status` stays `success` through any worktree or launch warning.
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it; on its next wake the coordinator finds its adoption row still `reserved`, reuses the worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`, and then runs `worker-start`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
 Create mode adds these three fields after the claim block (claim mode prints none of them; on a STOP the fields that do not apply are `null`):
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 461527360..553afdb6a 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -92,7 +92,7 @@ Load `refs/chains.md`.
 3. A post or edit that fails -> STOP `E-POST-FAILED`; the files stay in `<D>`, and a re-run edits rather than duplicates because of the markers.
 4. After both comments are posted, run Wave 7, then Wave 8, unless `--pipeline` is `none`: then the claim ends here, with no Wave 7 and no Wave 8 (no worktree is created, no agent is launched, no `<D>/worktree.json` is written). A STOP anywhere in Waves 0 to 6, including `E-POST-FAILED`, means no Orca call after the Wave 0 check. Do not stage or commit `.dev/issues/` (default D24).
 
-Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it; on its next wake the coordinator finds its adoption row still `reserved`, reuses the worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`, and then runs `worker-start`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
+Coordinator handoff for `--pipeline none`: the claim leaves its files in the checkout that ran it. When a coordinator owns the issue, it runs the `worktree` step of `orca_worktree.py` (the repository, the issue number, the base branch and that folder as its arguments) and then `worker-start --worktree path:<the printed path>`. The script creates the worktree with no agent, because it must copy `.dev/issues/<N>/` into the worktree before any agent starts (a create that carries an agent would start that agent before the copy), and it closes the plain first tab Orca opens, so the coordinator must run `worker-start` straight after it, which supplies the agent. If the coordinator is down or stops between the script and `worker-start`, the worktree stays empty, with no agent and no terminal, and nothing runs in it. On its next wake the coordinator finds its adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself. It reads `worker-list`; a worker in that worktree settles the row as `started` with its Dispatch id, and with no worker the row stays for a person to settle. A later worktree step for the same issue reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch) instead of creating a second `issue-<N>`. A person sees such a worktree in `orca worktree ps` with an empty `agents` list and can start the coordinator or remove the worktree with `orca worktree rm`.
 
 ## Wave 7: worktree (orchestrator, no worker)
 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e81222eec..f8e89060f 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -885,8 +885,9 @@ def test_the_coordinator_handoff_is_the_same_paragraph_in_all_three_files():
         "it must copy `.dev/issues/<N>/` into the worktree before any agent starts",
         "the coordinator must run `worker-start` straight after it",
         "the worktree stays empty, with no agent and no terminal",
-        "adoption row still `reserved`",
-        "reuses the worktree through the script's reuse lookup (marker, record, basename, branch)",
+        "adoption row still `reserved`: a start may or may not have happened, so it never starts again by itself",
+        "a worker in that worktree settles the row as `started` with its Dispatch id",
+        "reuses the existing worktree through the script's reuse lookup (marker, record, basename, branch)",
         "orca worktree ps",
     ],
 )
Earlier blocking findings of this start (empty on the first review): 
F1.1 ac=T12.AC1 at=src/superclaude/commands/issue.md:82 anchor=src/superclaude/cli/issue_pipeline/approval_record.py:240-242 chk=n,y,n,n family=handoff-recovery fix=reword the recovery sentence: a reserved row is never started again, but the text said the coordinator reuses the worktree and then runs worker-start
Saved-probe re-check hit locations (may be empty): 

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
