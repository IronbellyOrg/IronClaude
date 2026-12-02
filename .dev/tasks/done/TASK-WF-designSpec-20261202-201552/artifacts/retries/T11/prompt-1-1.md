ec867e322db66509824c793eba59a8a9f909cf8d
Review one task for spec compliance.

Task brief: ## Task 11: Add steps 2a and 4a, the guarantee, the claim-comment line and the refused branch to `refs/claim.md`

Depends on: Task 1, Task 6

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` by adding lines only (requirements FR-08, FR-09, FR-10, FR-12, FR-15, FR-27, SK-02, `./source.md` sections 4.4, 6 and 7); no existing line changes.

- Add a new line `2a.` between Wave 5 step 2 (the line starting `2. Write \`<D>/next-steps.md\``) and step 3 (the line starting `3. Launch level rule:`): the route floor. It runs only without `--stage` (a `--stage` claim skips it). Run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md`. Exit 0: add the line `Route floor: held` (or `Route floor: not applicable` when the result says so) to `<D>/next-steps.md` and continue. Exit 1: rewrite `<D>/next-steps.md` once from the default row of `refs/chains.md` for the type and complexity read from the summary (the Feature complex row when either cannot be read), drop any `Default row not used` line, add the line `Route floor: applied, /sc:recommend started at <command>`, run the check again; a second exit 1, or exit 2, or a missing command is STOP `E-ROUTE-FLOOR` before Wave 6, naming the reason.
- Add a new line `4a.` between Wave 5 step 4 (the line starting `4. Set the plan boundary.`) and step 5 (the line starting `5. Render the launch prompt`): without `--stage`, run `superclaude issue-pipeline route-floor check --json` again on the final `<D>/next-steps.md` (after step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and result line for Wave 6; a non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
- Add, right after 2a, a short paragraph that states the guarantee with the wording of section 7 of `./source.md` (the check refuses unless brainstorm and design come first; how far an agent runs stays set by `--pipeline`; not covered: `--pipeline none`, a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, an agent that does not follow `next-steps.md` in order). It also says that a malformed or shell step is refused for any claim without `--stage`, bug and simple claims included. It never says the check stops implementation.
- Add a paragraph in Wave 6 after step 2 saying that with `--pipeline none` and without `--stage` the claim comment carries the route floor result and the first 16 hex characters of the `next_steps_sha256` of the final file (from step 4a), and says only the model-run check ran.
- Add a bullet `- \`refused\`:` in the final-output item 3 list (after the `blocked` bullet): the line `handoff not written: route floor refused (<code>)`, where `<code>` is the word printed after `refused:` by `handoff-create`, no agent may start, and no manual-launch instruction.

Acceptance criteria:
- `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/claim.md | grep -cE '^-[^-]'` prints `0` (added lines only), and the stage pin test of Task 1 passes.
- `tests/skills/test_issue_protocol.py::test_stage_claim_skips_recommend_and_plain_claim_keeps_it` and the default-level tests (`test_default_level_is_full_and_only_worktree_waits_for_a_person`, `test_default_level_rule_is_bug_full_complex_feature_worktree`) still pass.
- The text names `route-floor check` and `E-ROUTE-FLOOR` between the Wave 5 lines `2.` and `3.`, and `route-floor check --json` between the lines `4.` and `5.`.

AC ids (source order):
T11.AC1: `git diff -U0 -- src/superclaude/skills/sc-issue-protocol/refs/claim.md | grep -cE '^-[^-]'` prints `0` (added lines only), and the stage pin test of Task 1 passes.
T11.AC2: `tests/skills/test_issue_protocol.py::test_stage_claim_skips_recommend_and_plain_claim_keeps_it` and the default-level tests (`test_default_level_is_full_and_only_worktree_waits_for_a_person`, `test_default_level_rule_is_bug_full_complex_feature_worktree`) still pass.
T11.AC3: The text names `route-floor check` and `E-ROUTE-FLOOR` between the Wave 5 lines `2.` and `3.`, and `route-floor check --json` between the lines `4.` and `5.`.
Global constraints: - Companion text: the design in `./source.md` names requirement ids (FR, SK, TR). Their full text is in `.dev/brainstorms/20261202-154852-issue-claim-brainstorm-design-floor/merged-requirements.md` (same folder as the design); the owner's decisions are in `.dev/issues/1083/owner-decisions-1.md`. Read the sections a task names; do not widen the scope.
- Card moving stays untouched (owner decision 1): no existing line of `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/chains.md` or `src/superclaude/skills/sc-issue-protocol/templates/next-steps.md` changes, no edit to the stage chains or the stage blocks, and `src/superclaude/skills/sc-issue-protocol/templates/launch-prompt.md` is not changed at all. Edits to those three files are added lines only. A claim with `--stage` is never checked.
- The check is a pure function of files: it makes no GitHub call and no network call. There is no comment waiver; the owner skips the floor with a `--stage` claim.
- Do not edit `src/superclaude/core/HOW-WE-WORK.md` or its copies, `src/superclaude/skills/sc-recommend/`, `src/superclaude/cli/issue_pipeline/reads.py`, `render_prompt` or `cmd_prompt` in `orca_worktree.py`, the launch-level guard, or any worker agent file.
- Edit sources under `src/superclaude/` and the mirrored plugin copies only where a task says so; never stage or commit anything under `.claude/`. Run `make sync-dev` after skill text changes.
- Use `uv run` for every Python command (`uv run pytest`). Fixtures in new tests are hand-written strings or temporary files, never the untracked issue 963 files.
- Every task's acceptance check must be met at its own task, in the order of the `Depends on:` lines: a test that an earlier task would turn red is repaired in that earlier task.
- Do not file the follow-up issue for `sc-recommend/SKILL.md:60` (the coordinator files it) and do not commit, push or open a pull request. Three user docs repeat wording this fix changes (`docs/user-guide/orchestrator-mode.md:95`, `docs/user-guide/commands.md:398`, `docs/designs/sc-issue-command.md:289`); Task 19 edits only the one sentence of each that repeats it.
Start sha: ec867e322db66509824c793eba59a8a9f909cf8d
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index d1beb1c20..1850f9443 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -101,8 +101,12 @@ Load `refs/chains.md`.
 
 1. Without `--stage`: invoke `Skill sc-recommend` with the goal format of `refs/chains.md`: issue URL, type, complexity, the summary path and the default chain row for that type and complexity as the suggested route. `/sc:recommend` picks the starting chain and depth (B4). Save its output verbatim to `<D>/recommend.md` from `templates/recommend-record.md`. With `--stage <stage>`: do not invoke `Skill sc-recommend` (the watcher sends `--stage` only after the issue's Project Status says where to start, so a recommended chain would be thrown away); write `<D>/recommend.md` from `templates/recommend-record.md` as the title plus the single line `Skipped: --stage <stage> sets step 1 (the Project Status names the starting command).` with `<stage>` filled in, and no goal or output block.
 2. Write `<D>/next-steps.md` from `templates/next-steps.md`: the `/model` tier line first (simple -> `claude-gw-tier2`, medium and complex -> `claude-gw-tier1b`, with the note to use `claude-gw-tier2` when `claude-gw-tier1b` is not in the user's `/model` list, default D6), then the commands in order with their flags and the inputs each needs (`@.dev/issues/<N>/issue-summary.md`), the effort estimate, and, when `/sc:recommend` chose differently from the default row (never for a `--stage` claim), one line naming the default row and why it was not used (default D23). When `/sc:recommend` asks a question or finds no route, record that in `recommend.md` and use the default row, saying so (a `--stage` claim never calls it). With `--stage <stage>` (the watcher's per-Status prompt, `docs/designs/issue-watcher-status-pipelines.md`), step 1 is the stage's chain instead of the recommended chain, and the `Default row not used` line is not written. The stage commands are: `research` runs `/sc:research`, `spec` runs `/sc:design` (or `/sc:brainstorm` then `/sc:design`, by the `spec-route:` line the summary carries: `design` when the issue is well defined, else `brainstorm`, with the reason), `plan` runs `/sc:workflow` and stops at the tasklist package, `implement` runs `/sc:implement <tasklist path>` on the tasklist found by the tasklist locator below, and `debug` runs `/sc:troubleshoot` with `--fix` only at `--pipeline full` (at `worktree` without it). The level `<L>` (step 3) picks the chain: at levels `none` and `worktree` every stage runs only its own command and the run ends In review; at levels `full` and `full submit` the chains are: research alone; spec, plan, implement; plan, implement; implement alone; debug alone (the same table is in `refs/chains.md`, section "Stage chains by level"). The file also carries the lines `Stage: <stage>` and `Level: <level>` so a coordinator can read them. Only the implement stage, and the chains that reach it at level `full` or `full submit`, run `/sc:implement`; no other chain runs `/sc:implement` or `/task`. Whichever route was chosen (the `/sc:recommend` pick, the default row or a `--stage` chain), every `/sc:design` step of the final chain gets `--output <design file>` and is followed by one step that runs the `append` of `refs/chains.md` (criteria carry rule) on that file, and the planning step after it reads `<design file>`; the design file is the path the step already names, else `<brainstorm dir>/design-spec.md`, or `.dev/issues/<N>/design-spec.md` when the chain has no brainstorm step.
+2a. Route floor (without `--stage` only; a `--stage` claim skips this step and nothing in it changes for that claim). Run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` and read its JSON. Exit 0: add the line `Route floor: held` (or `Route floor: not applicable` when the `floor` key says `not-applicable`) under the title of `<D>/next-steps.md` and continue. Exit 1: rewrite `<D>/next-steps.md` once from the default row of `refs/chains.md` for the type and complexity read from the summary (the Feature complex row when either cannot be read), drop any `Default row not used` line, add the line `Route floor: applied, /sc:recommend started at <command>` (`<command>` is the first command `/sc:recommend` had chosen), and run the check again. A second exit 1, an exit 2 or a missing `superclaude` command is STOP `E-ROUTE-FLOOR` before Wave 6, naming the reason; nothing is posted and the assignment stays.
+
+   What the check guarantees: for a feature whose `issue-summary.md` says medium or complex, or cannot be read, claimed without `--stage`, `handoff-create` and `launch` refuse unless the steps of `next-steps.md` put `/sc:brainstorm` and then `/sc:design` before the first `/sc:workflow`, `/sc:implement`, `/task` or `/sc:task` step. A malformed or shell step is refused for any claim without `--stage`, bug and simple claims included. How far an agent runs after that stays as it is today: the `--pipeline` level sets it. Not covered: `--pipeline none` (only this model-run check), a typed `--stage`, an agent started outside `launch`, a misjudged type or complexity, and an agent that does not follow `next-steps.md` in order.
 3. Launch level rule: Resolve the level `<L>`. When `--pipeline` was given, `<L>` is its value (an explicit value always wins) and no rule runs. When it was omitted, read `Type`, `Complexity` and `Effort estimate` from `<D>/issue-summary.md`. If any of the three cannot be read (a missing line, a value that is not one of the allowed words, or hours that are not a number), `<L>` is `worktree` and no other check runs; this check comes first, so a bug whose hours cannot be read also gets `worktree`. Otherwise `<L>` is `full` for a bug (every bug, including a complex one), `full` for a feature whose complexity is `simple` or `medium` and whose effort is 16 hours or less, and `worktree` for a feature whose complexity is `complex` or whose effort is over 16 hours. Hold one line and print nothing yet; the Final output prints it once, with the launch result: `Level: <L> (explicit)` for a given flag, or `Level: <L> (default: <reason>)` with the reason one of `bug`, `simple or medium feature of 16 hours or less`, `complex feature`, `feature over 16 hours` or `could not read type, complexity or hours`. `--pipeline none` prints no level line. The `--submit` check of the command has already run: `--submit` needs an explicit `--pipeline full`.
 4. Set the plan boundary. `next-steps.md` carries the line `Plan boundary: after step <K>` under its title. `<K>` is the number of the last step before the first step whose command is `/sc:implement` or `/task` (default D7); when the first step is itself the implementation step the line reads `Plan boundary: before step 1` (so it does for the implement stage at level `worktree`). Level `worktree` stops there until a human approves; `--pipeline full` ignores the line.
+4a. Without `--stage`, run `superclaude issue-pipeline route-floor check --json --summary <D>/issue-summary.md --next-steps <D>/next-steps.md` again on the final `<D>/next-steps.md` (step 4 has set the `Plan boundary` line and the `Route floor:` line is in place) and keep its `next_steps_sha256` and its result line for Wave 6. A non-zero exit of this run is STOP `E-ROUTE-FLOOR` before Wave 6.
 5. Render the launch prompt, for `--pipeline` `worktree` or `full` (not `none`): `uv run --no-project python "<skill base>/scripts/orca_worktree.py" prompt --template "<skill base>/templates/launch-prompt.md" --level <L> [--submit] [--stage <stage>] --number <N> --repo <R> --source "<D>" --out "<D>/launch-prompt.md"`, where `<L>` is the level from step 3. It is written before Wave 7 so the copy into the worktree carries it. The script keeps an existing `<D>/launch-prompt.md` (it prints `status: kept`) only while `<D>/worktree.json` has a `launch` entry whose worktree still exists, because that agent reads the file; when the worktree was removed and replaced, it renders a fresh prompt for the new launch.
 6. Do not run any of the steps of `next-steps.md` (B2): the launched agent runs them, at the level the user chose.
 
@@ -117,6 +121,8 @@ The tasklist of issue `<N>` is the one package in the `to-do` folder of `.dev/ta
    otherwise post a new one:
    `gh issue comment <N> --repo <R> --body-file <D>/accuracy-check.md`
 2. Claim comment: write `<D>/claim-comment.md` from `templates/claim-comment.md`: who claimed it, the ClickUp result from `clickup.json`, the summary overview, effort estimate, complexity, accuracy verdict, the first next step, and repo-relative links to `<D>/issue-summary.md`, `<D>/next-steps.md` and `<D>/analysis/` with the one-line note that they open on GitHub only after someone commits and pushes the files (default D9). It ends with `<!-- sc:issue:claim -->`. Edit the earlier claim comment with `gh api -X PATCH repos/<R>/issues/comments/<id> -F body=@<D>/claim-comment.md`, or post it with `gh issue comment <N> --repo <R> --body-file <D>/claim-comment.md`.
+
+   With `--pipeline none` and without `--stage`, the claim comment also carries the route floor result and the first 16 hex characters of the `next_steps_sha256` of the final file (from step 4a of Wave 5), and says that only this model-run check ran (the claim starts no agent, so nothing mechanical checks the file later).
 3. A post or edit that fails -> STOP `E-POST-FAILED`; the files stay in `<D>`, and a re-run edits rather than duplicates because of the markers.
 4. After both comments are posted, run Wave 7, then Wave 8, unless `--pipeline` is `none`: then the claim ends here, with no Wave 7 and no Wave 8 (no worktree is created, no agent is launched, no `<D>/worktree.json` is written). A STOP anywhere in Waves 0 to 6, including `E-POST-FAILED`, means no Orca call after the Wave 0 check. Do not stage or commit `.dev/issues/` (default D24).
 
@@ -183,6 +189,7 @@ Print, in this order:
    - `written`: "Handoff written for <wt> (level <L>[, submit]); the coordinator starts the agent." Add, for a claim the issue watcher did not make (no watcher `claimed` entry exists, so the coordinator never adopts it): "No coordinator will start this agent; run the `launch` subcommand of `orca_worktree.py` by hand (`launch --number <N> --source <D> --level <L>`, only for level `worktree` or `full`; never pass `--submit` by hand, because the submit level stays refused until the owner approves contract amendment A5). The handoff written above stays open, because the manual launch does not settle it and a ready handoff cannot be settled by hand, so a later claim of this issue is blocked with `handoff-open` until the owner decides what to do with it." Print the `Level:` line of Wave 5 with this result. For `worktree`: "The agent stops at the plan boundary and waits for a person to approve the plan." For `full`: "It runs every step and stops after implementation." For `full` with `--submit`: "The coordinator refuses this level until the owner approves contract amendment A5; once approved it commits, pushes <branch> and opens the PR through /sc:pr-submit; it never merges."
    - `already`: "handoff already written" plus its `state`. In place of the Wave 5 `Level:` line print `Level: <stored level> (stored)`, read from `superclaude issue-pipeline handoff-show <D> --issue <N>`; the stored level wins over the level picked in Wave 5.
    - `blocked`: "handoff not written: an earlier handoff of this issue is still open" plus its `reason`; print the stored `Level:` line as for `already`.
+   - `refused`: "handoff not written: route floor refused (<code>)", where `<code>` is the word printed after `refused:` by `handoff-create`. No agent may start, and the output carries no instruction to launch one by hand.
    - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
    - `--pipeline none`: "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
 4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too. When the Wave 4 acceptance criteria handoff failed, also print the held `criteria handoff unchecked: <reason>` line, for `--pipeline none` too.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t11.py b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t11.py
new file mode 100644
index 000000000..33fcbd4f5
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261202-201552/artifacts/checks/route_floor_t11.py
@@ -0,0 +1,75 @@
+"""Task 11 acceptance check: steps 2a and 4a, the guarantee, the Wave 6 paragraph, `refused`.
+
+Run from the repo root: uv run python .dev/tasks/to-do/<pkg>/artifacts/checks/route_floor_t11.py
+"""
+
+import re
+import subprocess
+from pathlib import Path
+
+CLAIM = Path("src/superclaude/skills/sc-issue-protocol/refs/claim.md")
+text = CLAIM.read_text(encoding="utf-8")
+lines = text.split("\n")
+
+
+def index(prefix: str, start: int = 0) -> int:
+    for i in range(start, len(lines)):
+        if lines[i].startswith(prefix):
+            return i
+    raise AssertionError(f"no line starts with {prefix!r}")
+
+
+# added lines only
+diff = subprocess.run(
+    ["git", "diff", "-U0", "--", str(CLAIM)], capture_output=True, text=True, check=True
+).stdout
+removed = [ln for ln in diff.split("\n") if re.match(r"^-[^-]", ln)]
+assert removed == [], removed
+assert diff, "claim.md has no diff"
+print("added lines only OK")
+
+# 2a sits between Wave 5 steps 2 and 3, with the verb and the STOP code
+wave5 = index("## Wave 5")
+s2 = index("2. Write `<D>/next-steps.md`", wave5)
+s2a = index("2a. ", wave5)
+s3 = index("3. Launch level rule:", wave5)
+assert s2 < s2a < s3
+block = "\n".join(lines[s2a:s3])
+for needle in ("route-floor check", "E-ROUTE-FLOOR", "--stage", "Route floor: held",
+               "Route floor: applied, /sc:recommend started at <command>",
+               "Default row not used", "before Wave 6"):
+    assert needle in block, needle
+# the guarantee paragraph follows 2a and names what is not covered
+for needle in ("`--pipeline none`", "a typed `--stage`", "an agent started outside `launch`",
+               "a misjudged type or complexity", "does not follow `next-steps.md` in order",
+               "malformed or shell step", "bug and simple claims included"):
+    assert needle in block, needle
+assert "stops implementation" not in block
+print("step 2a and the guarantee OK")
+
+# 4a sits between steps 4 and 5
+s4 = index("4. Set the plan boundary.", wave5)
+s4a = index("4a. ", wave5)
+s5 = index("5. Render the launch prompt", wave5)
+assert s4 < s4a < s5
+assert "route-floor check --json" in lines[s4a] and "next_steps_sha256" in lines[s4a]
+assert "E-ROUTE-FLOOR" in lines[s4a]
+print("step 4a OK")
+
+# the Wave 6 paragraph is between steps 2 and 3 of Wave 6
+wave6 = index("## Wave 6")
+w2 = index("2. Claim comment:", wave6)
+w3 = index("3. A post or edit that fails", wave6)
+para = "\n".join(lines[w2 + 1 : w3])
+assert "--pipeline none" in para and "16 hex" in para and "step 4a" in para
+assert "only this model-run check ran" in para
+print("Wave 6 paragraph OK")
+
+# the refused bullet follows the blocked bullet
+b = index("   - `blocked`:")
+r = index("   - `refused`:")
+assert r == b + 1
+assert "handoff not written: route floor refused (<code>)" in lines[r]
+assert "no agent may start" in lines[r].lower() or "No agent may start" in lines[r]
+print("refused bullet OK")
+print("ALL TASK 11 CHECKS PASSED")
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
