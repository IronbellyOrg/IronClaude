5241f36646804f195591110996e4c59b01aa86e1
Review one task for spec compliance.

Task brief: (Task 8 of the plan; AC ids T8.AC1, T8.AC2, ... in order of the Acceptance criteria list)
## Task 8: Give every claim stage its chain per level with the tasklist locator and the continue request

Depends on: Task 1, Task 7

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` Wave 5. Step 2 (line 81) is rewritten so `--stage` selects a chain by level: at levels none and worktree every stage runs only its own command (research `/sc:research`, spec `/sc:design` or `/sc:brainstorm` then `/sc:design`, plan `/sc:workflow`, implement `/sc:implement` on the located tasklist, debug `/sc:troubleshoot`) and the run ends In review; at levels full and full submit the chains are research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The sentence "The stage command never runs `/sc:implement` or `/task`" is replaced by the rule that only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`. Step 4 (line 83): `Plan boundary: before step 1` for the implement stage at level worktree. Add the tasklist locator exactly as section 14 of the design note states it (the first-five-lines match of `# Summary: #<N> `, failed and FAIL packages ignored, zero or several end `blocked`, a package in `done/` not considered); in a Full chain the implement step runs the locator right after the plan step. In Wave 8 (line 118) add: when the launch step reports `already_launched` and the stage is implement, launch nothing and write `continue.md` (one line `continue: implement`) into the worktree copy of the issue folder that Wave 7 made (`<wt>/.dev/issues/<N>/`), never into the claim checkout. Update `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` (line 6 stage list), the stage rows of `src/superclaude/skills/sc-issue-protocol/refs/chains.md` and the `launch_status` documentation at `SKILL.md:131`. Update `tests/skills/test_issue_protocol.py`.

Acceptance criteria:
- `claim.md`, `next-steps.md` and `chains.md` give the same chain for each of the five stages at each of the four levels, matching the matrix of section 14.
- Tests build these locator cases and find exactly one package or `blocked`: a fresh Full run with no `result.md`; a Backlog-sourced Implement; a summary starting with a "Handled by" line; a failed package next to a good one; two good packages; a package only in `done/`.
- The `already_launched` rule names the file, the line and the worktree location; a test shows the claim checkout and the worktree are different directories and the file lands in the worktree; `tests/skills/test_issue_protocol.py` passes.

Global constraints:
## Constraints

- Every Project write stays with the coordinator under the issue's grant row. The launched agent only writes closed files under `.dev/issues/<N>/`; it never posts, labels or edits a Project field.
- Approval, assignment, trigger-label, approval-label and edit checks (`predicates.approval_of`, `predicates.is_intended_owner`, `predicates.unchanged_since`, `cycle._revalidate`) are not weakened. A person's comment or edit after the first approval still voids it (`edited_after_approval`); a re-run then needs a new approval and the design note says so.
- The ship gate `GOVERNED_LEVELS_ALLOWED` in `src/superclaude/cli/issue_watch/launch.py` is not changed. The file holds `True` (opened 2026-11-25); the summary's `False` is out of date. Implement obeys the same gate as the other Statuses.
- A missing or ambiguous tasklist stops the run with outcome `blocked`; no task selects a tasklist by name pattern, date or guess.
- Edit only under `src/superclaude/`, `plugins/superclaude/hooks/`, `tests/` and `docs/`. The `.claude/` copies are produced by `make sync-dev`.
- Automated checks use fake `gh` and Orca runners (the `World` helper of `tests/issue_pipeline/test_complete.py`, the `gh_world` fixture of `tests/issue_watch/test_cycle.py`, the harness of `tests/hooks/test_launch_level_guard.py`); no live issue or Project is touched.
- Coverage of the issue's acceptance criteria: Implement trigger and source Statuses (Tasks 2 to 6, 8), Full from Research, Spec, Plan and Implement (Tasks 8, 9, 11, 14), Full + Submit (Tasks 8, 9), Worktree to In review (Tasks 8, 10, 14), move out of In review (Tasks 6, 12, 14), in-session go-ahead (Tasks 9, 11, 12, 14). Findings: B1 to B3 in Tasks 3 and 6; B4 in Tasks 5, 6, 11; B5 and B6 in Tasks 8, 9, 14; B7 in Task 9; B8 and B9 in Task 8; B10 in Task 12; F-01 in Tasks 9 and 14; F-02 in Tasks 8, 9 and 14; F-03 in Task 12; F-04 in Task 6; F-05 in Tasks 9 and 14; F-06 in Task 13.
Start sha: 5241f36646804f195591110996e4c59b01aa86e1
Diff against the start snapshot:
diff --git a/src/superclaude/skills/sc-issue-protocol/SKILL.md b/src/superclaude/skills/sc-issue-protocol/SKILL.md
index efa00c585..48f775779 100644
--- a/src/superclaude/skills/sc-issue-protocol/SKILL.md
+++ b/src/superclaude/skills/sc-issue-protocol/SKILL.md
@@ -133,7 +133,7 @@ launch_warning: <W- code or null>
 enforcement_hook: installed | missing | null
 ```
 
-For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `launch_status` is `not_requested` for `--pipeline none` and when `worktree_status` is `failed`. `worktree_match_key` is `null` for a newly created worktree. `enforcement_hook` reports the IR-4 preflight of the launch: `installed` means it passed (also when the launch then failed), `missing` means it failed and the launch was refused (`launch_status` `failed`, `launch_warning` `W-ENFORCEMENT-ABSENT`, no agent started), and `null` means no preflight ran (no agent requested, `already_launched`, or a launch that failed before the preflight). `launch_warning` is the first launch code: a `launched` claim without an L2 pre-push layer carries `W-LAUNCH-NOT-CCSESSION` there when that also applies, else `W-L2-ABSENT`. The claim `status` stays `success` through any worktree or launch warning. `<D>/launch-result.json` holds the full launch JSON of a `launched` or `failed` launch (never of `already_launched`); the agent's printed text is not the machine record.
+For `--pipeline none` no worktree is created: `worktree_status` is `not_requested` and `worktree_path`, `worktree_branch`, `worktree_match_key` and `worktree_warning` are `null`. `launch_status` is `not_requested` for `--pipeline none` and when `worktree_status` is `failed`. `worktree_match_key` is `null` for a newly created worktree. `enforcement_hook` reports the IR-4 preflight of the launch: `installed` means it passed (also when the launch then failed), `missing` means it failed and the launch was refused (`launch_status` `failed`, `launch_warning` `W-ENFORCEMENT-ABSENT`, no agent started), and `null` means no preflight ran (no agent requested, `already_launched`, or a launch that failed before the preflight). `launch_warning` is the first launch code: a `launched` claim without an L2 pre-push layer carries `W-LAUNCH-NOT-CCSESSION` there when that also applies, else `W-L2-ABSENT`. The claim `status` stays `success` through any worktree or launch warning. `<D>/launch-result.json` holds the full launch JSON of a `launched` or `failed` launch (never of `already_launched`); the agent's printed text is not the machine record. For `launch_status: already_launched` with `--stage implement` the claim launches nothing and writes `continue: implement` to `<worktree>/.dev/issues/<N>/continue.md` (the worktree copy, never the claim checkout; `refs/claim.md` Wave 8).
 
 `pipeline_level` holds the level used in this run: the `--pipeline` value or, when it was omitted, the level the default rule of `refs/claim.md` (Wave 5) picked. An `already_launched` result keeps the level its running agent was launched with: read it from the `launch` entry of `.dev/issues/<N>/worktree.json` or, when that file has none (a re-claim from inside the worktree), from the mirror file the helper's detail names, because the helper's `already_launched` output carries no level (both hold `{level, submit, at}`).
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/chains.md b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
index c5bba89e7..1143e56a2 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/chains.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/chains.md
@@ -24,6 +24,20 @@ Notes:
 
 No brainstorm step carries a handoff flag: the design handoff only prints a suggestion (B11), so `/sc:workflow` and `/sc:design` run as their own steps.
 
+## Stage chains by level
+
+With `--stage <stage>` the claim does not use the rows above; `refs/claim.md` Wave 5 step 2 picks the chain from this table (the matrix of section 14.4 of `docs/designs/issue-watcher-status-pipelines.md`). At levels none and worktree every stage runs only its own command and the run ends In review; at levels full and full submit the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone.
+
+| Stage | none | worktree | full | full submit |
+|---|---|---|---|---|
+| research | research | research | research alone | research alone |
+| spec | spec | spec | spec, plan, implement | spec, plan, implement |
+| plan | plan | plan | plan, implement | plan, implement |
+| implement | implement | implement | implement alone | implement alone |
+| debug | debug | debug | debug alone | debug alone |
+
+Commands: research `/sc:research`; spec `/sc:design` (or `/sc:brainstorm` then `/sc:design`); plan `/sc:workflow`; implement `/sc:implement <tasklist path>` (path from the tasklist locator in `refs/claim.md` Wave 5); debug `/sc:troubleshoot`. Only the implement stage, and the chains that reach it at level full or full submit, run `/sc:implement`.
+
 ## Goal sent to `/sc:recommend` (claim Wave 5 step 1)
 
 Without `--stage`, invoke `Skill sc-recommend` with this goal, filled from `issue-summary.md`. With `--stage` this section is not used: the claim does not invoke `Skill sc-recommend` and `recommend.md` holds only the skip line (`refs/claim.md` Wave 5).
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 5da0dd7a8..2ea21ea30 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -78,12 +78,16 @@ Effort is always recorded in hours.
 Load `refs/chains.md`.
 
 1. Without `--stage`: invoke `Skill sc-recommend` with the goal format of `refs/chains.md`: issue URL, type, complexity, the summary path and the default chain row for that type and complexity as the suggested route. `/sc:recommend` picks the starting chain and depth (B4). Save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`. With `--stage <stage>`: do not invoke `Skill sc-recommend` (the watcher sends `--stage` only after the issue's Project Status says where to start, so a recommended chain would be thrown away); write `<D>/recommend.md` from `templates/recommend-record.md` as the title plus the single line `Skipped: --stage <stage> sets step 1 (the Project Status names the starting command).` with `<stage>` filled in, and no goal or output block.
-2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's command instead of the recommended chain, and the `Default row not used` line is not written: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. The stage command never runs `/sc:implement` or `/task`.
+2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's chain instead of the recommended chain, and the `Default row not used` line is not written. The stage commands are: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, `implement` runs `/sc:implement <tasklist path>` on the tasklist found by the tasklist locator below, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The level `<L>` (step 3) picks the chain: at levels `none` and `worktree` every stage runs only its own command and the run ends In review; at levels `full` and `full submit` the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (the same table is in `refs/chains.md`, section "Stage chains by level"). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`.
 3. Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
-4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1`. Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
+4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
 5. Render the launch prompt, for `--pipeline` `worktree` or `full` (not `none`): `uv run --no-project python "<skill base>/scripts/orca_worktree.py" prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"`, where `<L>` is the level from step 3. It is written before Wave 7 so the copy into the worktree carries it. The script keeps an existing `<D>/launch-prompt.md` (it prints `status: kept`) only while `<D>/worktree.json` has a `launch` entry whose worktree still exists, because that agent reads the file; when the worktree was removed and replaced, it renders a fresh prompt for the new launch.
 6. Do not run any of the steps of `next-steps.md` (B2): the launched agent runs them, at the level the user chose.
 
+### Tasklist locator (implement stage)
+
+The tasklist of issue `<N>` is the one package in the `to-do` folder of `.dev/tasks` (`.dev/tasks/to-do/<package>/`, holding `source.md`, `return-contract.yaml` and `<package>.md`) whose `source.md` has a line starting `# Summary: #<N> ` (with the space after the number) within its first five lines (the tier fallback summary may start with a "Handled by" line). Ignore a package whose `return-contract.yaml` says `status: failed` or `review_verdict: FAIL`. Exactly one package left: its tasklist is `.dev/tasks/to-do/<package>/<package>.md`. Zero or several: the run ends `blocked` and names the packages; nothing picks a tasklist by name pattern, date or guess. The locator needs no `result.md`, so it works from Backlog, Ready, a second Implement of an unfinished plan and right after the plan step of a Full chain: in a chain at level `full` or `full submit` the implement step runs the locator right after the plan step. A package that `/sc:implement` moved to `done/` is not considered, so a repeat Implement of a finished plan ends `blocked` and the owner plans again.
+
 ## Wave 6: post (orchestrator, directly, B1)
 
 1. Accuracy-check comment, body `<D>/accuracy-check.md` (it ends with `<!-- sc:issue:accuracy-check -->`). If Wave 2 remembered an earlier accuracy-check comment ID, edit it:
@@ -132,6 +136,8 @@ Read the one JSON object it prints: `status` (`launched`, `already_launched` or
 | `W-ENFORCEMENT-ABSENT` | the launch was refused and no agent was started; fix each condition the `detail` names (most are fixed by running `superclaude install`; a stale installed guard or registration needs `superclaude install --force`), then claim the issue again |
 | `W-L2-ABSENT` | the L2 pre-push hook is not in effect for this worktree, so the limits are enforced by the L1 guard only; the agent was started |
 
+When the launch step reports `already_launched` and the stage is `implement` (a re-armed claim), launch nothing and write the file `continue.md` with the one line `continue: implement` into the worktree copy of the issue folder that Wave 7 made, `<wt>/.dev/issues/<N>/continue.md` (`<wt>` is the `path` Wave 7 printed), never into the claim checkout folder `<D>`. The coordinator reads `continue.md` from the worktree only.
+
 `W-L2-ABSENT` is added to a `launched` result whenever the L2 line is not `owned`; its `detail` names the L2 state's reason. The design (IR-7) asks for a refusal there; that refusal is switched off (owner decision), so the claim only warns and the launch goes ahead. When `W-LAUNCH-NOT-CCSESSION` is also present it comes first: `warning` holds it and `detail` carries `also W-L2-ABSENT: ...`.
 
 Ship gate: open. OB-H1 item 1 (parent `session_id` in subagent payloads), OB-H1 item 5 (self-started turns wrapped), OB-H2, OB-H3 (runs W, F and FS) and OB-CTX ran and passed on 2026-11-25, and the watcher's constant `GOVERNED_LEVELS_ALLOWED` is `True`: one boolean for all levels, so a governed claim (`--pipeline worktree` or `full`) may be used on a real issue. Still NOT observed: OB-H1 items 2, 3, 4, 6, 7, 8 and 9; `/clear`, auto mode, persistent cwd and PID reuse; Task, Workflow, RemoteTrigger and MCP push-class tools; the L2 pre-push hook's own live refusal; a real merge conflict through `/sc:pr-submit`. LIM-1 (Monitor), LIM-2 (`setsid`) and LIM-3 (killed supervisor) stay open as documented limits. The guard can over-block (a finding, not a failure); run FS saw `SendMessage` refused inside `/sc:adversarial`, a quoted `.claude/` in a grep pattern refused as tamper, and a piped push of the feature branch refused as a push form. A prompt whose first line is `/sc:implement` or `/task` approves the Skill call, whoever sends it: the guard never reads who sent the turn. A commit or a push is never unlocked, so the risk is bounded. The evidence and the full list are in `sc-issue-launch-level-hook.md`, section 19.8.
diff --git a/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md b/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
index 0053dcd46..b31305cab 100644
--- a/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
+++ b/src/superclaude/skills/sc-issue-protocol/templates/next-steps.md
@@ -3,7 +3,7 @@
 # Next steps for #<N>
 
 Plan boundary: after step <K>
-<Only with --stage: the two lines "Stage: <research|spec|plan|debug>" and "Level: <none|worktree|full|full --submit>"; step 1 is then the stage's command (`refs/claim.md` Wave 5)>
+<Only with --stage: the two lines "Stage: <research|spec|plan|implement|debug>" and "Level: <none|worktree|full|full --submit>"; the steps are then the stage's chain for the level (`refs/claim.md` Wave 5): at levels none and worktree only the stage's own command; at levels full and full submit research alone; spec, plan, implement; plan, implement; implement alone; debug alone. The implement step is `/sc:implement <tasklist path>` with the path from the tasklist locator (`refs/claim.md` Wave 5)>
 
 Run these in order, after the `/model` line. `/sc:issue` itself does not run them: the agent it launches does (up to the plan boundary at level `worktree`, to the last step at level `full`), or you do after `--pipeline none`.
 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index 534cbd694..95dd04202 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -1187,6 +1187,210 @@ def test_the_skill_flag_text_lists_the_five_stages_with_implement():
     assert "--stage research|spec|plan|debug" not in skill
 
 
+# --- stage chains per level, tasklist locator, continue request (issue 891, Task 8) ------
+# The locator is prose in refs/claim.md. This file has no checked helper for any claim rule
+# (blocker_check_problems reads the text, it runs nothing), so `locate_tasklist` below is a
+# test-local copy of the rule as written; a test pins the rule's wording in claim.md so the
+# copy cannot drift from the text unnoticed.
+
+_STAGES = ("research", "spec", "plan", "implement", "debug")
+_LEVELS = ("none", "worktree", "full", "full submit")
+_FULL_CHAINS = {
+    "research": "research alone",
+    "spec": "spec, plan, implement",
+    "plan": "plan, implement",
+    "implement": "implement alone",
+    "debug": "debug alone",
+}
+_CHAIN_SENTENCE = (
+    "research alone; spec, plan, implement; plan, implement; implement alone; "
+    "debug alone"
+)
+
+
+def test_the_stage_chain_is_the_same_in_claim_next_steps_and_chains():
+    claim = _wave(_text(REFS / "claim.md"), 5)
+    chains = _text(REFS / "chains.md")
+    nxt = _text(TEMPLATES / "next-steps.md")
+    for text in (claim, chains, nxt):
+        assert _CHAIN_SENTENCE in text
+    assert "every stage runs only its own command" in claim
+    assert "every stage runs only its own command" in chains
+    assert "only the stage's own command" in nxt
+    assert "<research|spec|plan|implement|debug>" in nxt
+    rows = {
+        cells[0]: cells[1:]
+        for cells in (
+            [c.strip() for c in ln.strip("|").split("|")]
+            for ln in chains.splitlines()
+            if re.match(r"^\| (research|spec|plan|implement|debug) \|", ln)
+        )
+    }
+    assert set(rows) == set(_STAGES)
+    for stage, (none, worktree, full, submit) in rows.items():
+        assert none == worktree == stage
+        assert full == submit == _FULL_CHAINS[stage]
+
+
+def test_only_the_implement_stage_and_its_full_chains_run_sc_implement():
+    claim = _wave(_text(REFS / "claim.md"), 5)
+    assert "The stage command never runs `/sc:implement` or `/task`" not in claim
+    assert "Only the implement stage, and the chains that reach it at level" in claim
+    assert "`implement` runs `/sc:implement <tasklist path>`" in claim
+    assert "(so it does for the implement stage at level `worktree`)" in claim
+
+
+def locate_tasklist(root: Path, n: int) -> tuple[str, str | None]:
+    """The rule of `### Tasklist locator` in refs/claim.md: ("ok", path) or ("blocked", None)."""
+    found = []
+    for pkg in sorted((root / ".dev/tasks/to-do").glob("*/")):
+        source = pkg / "source.md"
+        if not source.is_file():
+            continue
+        first5 = source.read_text(encoding="utf-8").splitlines()[:5]
+        if not any(ln.startswith(f"# Summary: #{n} ") for ln in first5):
+            continue
+        contract = pkg / "return-contract.yaml"
+        lines = (
+            contract.read_text(encoding="utf-8").splitlines()
+            if contract.is_file()
+            else []
+        )
+        if "status: failed" in lines or "review_verdict: FAIL" in lines:
+            continue
+        found.append(f".dev/tasks/to-do/{pkg.name}/{pkg.name}.md")
+    return ("ok", found[0]) if len(found) == 1 else ("blocked", None)
+
+
+def _package(
+    root: Path,
+    name: str,
+    n: int,
+    *,
+    folder: str = "to-do",
+    handled_by: bool = False,
+    contract: str = "status: success\n",
+    result: bool = False,
+) -> None:
+    pkg = root / ".dev/tasks" / folder / name
+    pkg.mkdir(parents=True)
+    head = "Handled by: tier fallback\n" if handled_by else ""
+    (pkg / "source.md").write_text(
+        f"{head}# Summary: #{n} A title\n\nbody\n", encoding="utf-8"
+    )
+    (pkg / "return-contract.yaml").write_text(contract, encoding="utf-8")
+    (pkg / f"{name}.md").write_text("plan\n", encoding="utf-8")
+    if result:
+        (root / f".dev/issues/{n}").mkdir(parents=True, exist_ok=True)
+        (root / f".dev/issues/{n}/result.md").write_text(
+            "outcome: success\n", encoding="utf-8"
+        )
+
+
+def test_the_locator_rule_text_is_in_claim_md():
+    claim = _wave(_text(REFS / "claim.md"), 5)
+    for needle in (
+        "### Tasklist locator (implement stage)",
+        "a line starting `# Summary: #<N> `",
+        "within its first five lines",
+        'may start with a "Handled by" line',
+        "`status: failed` or `review_verdict: FAIL`",
+        "Zero or several: the run ends `blocked`",
+        "The locator needs no `result.md`",
+        "right after the plan step",
+        "A package that `/sc:implement` moved to `done/` is not considered",
+    ):
+        assert needle in claim, needle
+
+
+def test_locator_fresh_full_run_without_result_md_finds_the_package(tmp_path):
+    _package(tmp_path, "TASK-WF-a-1", 9)
+    assert not (tmp_path / ".dev/issues/9/result.md").exists()
+    assert locate_tasklist(tmp_path, 9) == (
+        "ok",
+        ".dev/tasks/to-do/TASK-WF-a-1/TASK-WF-a-1.md",
+    )
+
+
+def test_locator_backlog_sourced_implement_finds_the_package_with_a_result_md(tmp_path):
+    _package(tmp_path, "TASK-WF-a-1", 9, result=True)
+    _package(tmp_path, "TASK-WF-b-2", 90)  # issue 90 must not match issue 9
+    assert locate_tasklist(tmp_path, 9)[0] == "ok"
+
+
+def test_locator_accepts_a_summary_after_a_handled_by_line(tmp_path):
+    _package(tmp_path, "TASK-WF-a-1", 9, handled_by=True)
+    assert locate_tasklist(tmp_path, 9)[0] == "ok"
+
+
+def test_locator_ignores_a_failed_package_next_to_a_good_one(tmp_path):
+    _package(tmp_path, "TASK-WF-bad-1", 9, contract="status: failed\n")
+    _package(
+        tmp_path, "TASK-WF-bad-2", 9, contract="status: success\nreview_verdict: FAIL\n"
+    )
+    _package(tmp_path, "TASK-WF-good-3", 9)
+    assert locate_tasklist(tmp_path, 9) == (
+        "ok",
+        ".dev/tasks/to-do/TASK-WF-good-3/TASK-WF-good-3.md",
+    )
+
+
+def test_locator_blocks_on_two_good_packages(tmp_path):
+    _package(tmp_path, "TASK-WF-a-1", 9)
+    _package(tmp_path, "TASK-WF-b-2", 9)
+    assert locate_tasklist(tmp_path, 9) == ("blocked", None)
+
+
+def test_locator_blocks_when_the_package_is_only_in_done(tmp_path):
+    _package(tmp_path, "TASK-WF-a-1", 9, folder="done")
+    (tmp_path / ".dev/tasks/to-do").mkdir(parents=True)
+    assert locate_tasklist(tmp_path, 9) == ("blocked", None)
+
+
+def test_locator_blocks_when_the_summary_is_past_the_first_five_lines(tmp_path):
+    pkg = tmp_path / ".dev/tasks/to-do/TASK-WF-a-1"
+    pkg.mkdir(parents=True)
+    (pkg / "source.md").write_text(
+        "a\nb\nc\nd\ne\n# Summary: #9 late\n", encoding="utf-8"
+    )
+    assert locate_tasklist(tmp_path, 9) == ("blocked", None)
+
+
+def test_already_launched_writes_continue_md_into_the_worktree_not_the_claim_checkout(
+    tmp_path,
+):
+    wave8 = _wave(_text(REFS / "claim.md"), 8)
+    for needle in (
+        "reports `already_launched` and the stage is `implement`",
+        "launch nothing",
+        "`continue.md`",
+        "`continue: implement`",
+        "`<wt>/.dev/issues/<N>/continue.md`",
+        "never into the claim checkout folder `<D>`",
+    ):
+        assert needle in wave8, needle
+    # The rule on a real pair of folders: Wave 7 copied <D> into <wt>/.dev/issues/<N>/.
+    claim_checkout = tmp_path / "claim"
+    worktree = tmp_path / "wt"
+    d = claim_checkout / ".dev/issues/9"
+    wt_issue = worktree / ".dev/issues/9"
+    d.mkdir(parents=True)
+    wt_issue.mkdir(parents=True)
+    assert claim_checkout != worktree and d != wt_issue
+    (wt_issue / "continue.md").write_text("continue: implement\n", encoding="utf-8")
+    assert (wt_issue / "continue.md").read_text(
+        encoding="utf-8"
+    ) == "continue: implement\n"
+    assert not (d / "continue.md").exists()
+    assert d.resolve() not in wt_issue.resolve().parents
+
+
+def test_the_skill_documents_the_implement_already_launched_file():
+    skill = _text(SKILL)
+    assert "`launch_status: already_launched` with `--stage implement`" in skill
+    assert "`<worktree>/.dev/issues/<N>/continue.md`" in skill
+
+
 # --- the blocked-by check of the claim (issue 848) ------------------------------------
 # Static tests of the written contract in the skill text. They do not show that a live
 # model follows it.

Codegraph context: index_state: fresh, checked_at: 2026-11-29T14:09:04Z, worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-891, projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-891. Call codegraph only when index_state: fresh, never to widen scope. Q2b: dependents listed in the Q2b section below, if any.
Q2b (Grep floor): dependents outside the diff: templates/launch-prompt.md and scripts/orca_worktree.py (Task 9 owns them), docs and WORKER-CONTRACT (Task 14). Locator rule is prose; the test-local locate_tasklist is a model of it and the test asserts the rule wording is present in claim.md.
Delta diff from the previous reviewed tree (empty on the first review):
Earlier blocking findings of this start (empty on the first review):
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
