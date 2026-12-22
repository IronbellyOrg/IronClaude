f60c09dd23fd81a3f49768d017c73d1c6f5bd448
Review one task for spec compliance.

Task brief: ## Task 2: Define the repository root and the preflight text in refs/claim.md, with text pins

Covers: REQ-1453003

Depends on: Task 1

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` (find each place by its quoted text; the line numbers are those of the integration branch). In the definitions line (line 3) add that `<repository root>` is the absolute output of `git rev-parse --show-toplevel` run in the claim session's own working folder, that Wave 0 step 5 says it is `computed once` and every later step reuses that value, and that it is never taken from issue text, `scout.md` or another checkout. In Wave 0 step 5 (line 21, "Create `<D>`") add one clause that computes and keeps it there; add no new step number. In Wave 4 step 4b change `--root <repository root>` to `--root "<repository root>"` (double quotes) at the four command sites: the preflight (line 72), the filter (line 80), `classify` (line 84) and `apply` (line 85). In the preflight skip-cause list (lines 73 to 76) add cause K as a skip cause with the rule "the working folder is not the checkout root", and add the no-`cd` sentence (Constraints). In step d (line 82) append the hint (Constraints) after `estimate job: guard hook did not run`, keeping that text intact. Use no write verb of the registry in the new prose (Constraints) and run `uv run pytest tests/skills/test_worker_contract.py -v` after the edit.

In `tests/skills/test_issue_estimate_claim_wiring.py`: update the existing text pin at about line 78 from `estimate_lookup.py" preflight --root <repository root> --jq` to the quoted spelling `estimate_lookup.py" preflight --root "<repository root>" --jq`, changing nothing else that is pinned. Add text pins (fail before) for the definition (`git rev-parse --show-toplevel`, `computed once`), the no-`cd` sentence, cause K in the cause list, and the hint with the intact `estimate job: guard hook did not run` substring. Add a test (fails before) that each of the four command sites holds `--root "<repository root>"` and that, after substituting a root path that contains a space and splitting only the command code span (not the whole prose line) as a shell does with `shlex.split`, the token after `--root` equals the whole path.

Acceptance criteria:
- T2.AC1: `uv run pytest tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes, including the hash pins of claim Wave 5 steps 1, 2, 4 and 5 and the existing Wave 4 text pins.
- T2.AC2: `refs/claim.md` defines `<repository root>` once, says it is `computed once` at Wave 0 step 5, passes it quoted at all four sites, lists cause K as a preflight skip cause, forbids a `cd` from session start to the spawn, and names the possible causes of a missing `guard.log` in step d.
- T2.AC3: The new text pins and the quoted-root test fail on the unedited `refs/claim.md` and pass after the edit; evidence `./artifacts/t2-fails-before.log` and `./artifacts/t2-pass.log` hold only summary and failure lines.
- T2.AC4: The claim rubric table, the effort rules and the Wave 5 steps are unchanged; `git diff` shows no edit to the "Effort and complexity rubric" section; `./artifacts/line-count.md` has a line for this task.
- T2.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:72
Global constraints: ## Constraints

- Scope (owner, 2026-12-22, quoted): "1453 - limit it to the two parts you recommended". The two parts are the estimate checkout agreement and the cross-repository split. The sizing rubric, the complexity classifier and any rule that makes mechanical replacements Simple are out of scope (they overlap issue 1545) and are recorded, not built.
- Only these files change: `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, `src/superclaude/skills/sc-issue-protocol/refs/create.md`, `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py`, `tests/skills/test_issue_estimate_preflight.py`, `tests/skills/test_issue_estimate_claim_wiring.py` and `tests/skills/test_issue_protocol.py`, plus evidence files under `./artifacts/` in this package (the `t<N>-*.log` files, `line-count.md`, `out-of-scope.md` and `manual-runs.md`). These are not edited: `src/superclaude/skills/sc-issue-protocol/scripts/estimate_filter.py`, `src/superclaude/hooks/scripts/estimate-agent-guard.sh`, `tests/hooks/test_estimate_agent_guard.py`, `tests/estimate/test_classify_paths.py`, `tests/skills/test_worker_contract.py`, `src/superclaude/skills/sc-issue-protocol/SKILL.md`, everything under `src/superclaude/skills/sc-issue-protocol/templates/`, `src/superclaude/agents/issue-worker-t1.md`, `src/superclaude/agents/issue-worker-t2.md` and `src/superclaude/agents/issue-worker-t3.md`. Baseline: HEAD of the working branch at the start of implementation (its merge-base with `origin/integration`; `origin/integration` itself is not the baseline because HEAD is behind it), its commit id recorded in `./artifacts/line-count.md` before Task 1; every "integration branch" below, in a byte-identical, no-change, line-number or fails-before check, means this baseline. The guard script stays byte-identical to the baseline. The line budget counts only the `git diff --stat` of the six named files; the touch check counts the six named files and the `./artifacts/` evidence; neither counts this package's own `source.md` and plan file.
- Edit `src/superclaude/` only. The `.claude/` development copies come from `make sync-dev`, are never edited by hand and are never staged: stage only `src/`, `tests/` and `.dev/tasks`. Installed primitives must not tell an agent to read a path under `src/superclaude/`.
- The skill touches only the origin repository: no `gh` command and no `repos/` path naming another repository in any new text, except the printed, never-run back-link line; no issue-body edit after creation; no native cross-repository dependency; no `gh repo view` call.
- Write-verb registry: `tests/skills/test_worker_contract.py` keys a registry on whole lines of `refs/claim.md` and `refs/create.md` that hold a write verb (`gh api`, `gh pr`, `git add`, `git commit`, `git push`, `git merge`, `git stash`, `git worktree add`, `git worktree remove`; the regex is at `:3245-3248` and the check at `:3302-3309`). `refs/create.md` line 115 (the step 0 stop-branch line, key at `:4723-4726`) stays byte-identical: every addition near it goes on its own new separate line (a new line, never added to line 115 or to any other existing line). New or edited prose in both reference files contains none of those verbs. After every edit of `refs/claim.md` or `refs/create.md`, run `uv run pytest tests/skills/test_worker_contract.py -v`; it must pass without an edit to that file.
- Fixed strings (exact; tests pin them). Cause K is `not run, the claim's working folder is not the checkout root given as --root`. The repository root definition contains `git rev-parse --show-toplevel` and `computed once`. The no-`cd` sentence is `Run the preflight, steps a to e and the spawn from the claim session's own working folder, with no cd from session start to the spawn.` The step d hint is `(possible causes: estimator started outside the root, hook disabled, or workspace not trusted)` appended after `estimate job: guard hook did not run`, which stays intact. The claim spawn sentence is `For each repository other than <R> that the issue asks to change (not one it only cites), add under the summary title one line: Cross-repository: <owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>`. The create spawn sentence is `Draft only <R>'s work; list each other repository's work under New material as Moved to <owner/repo>: <text>`.
- Fixed strings, continued. Body lines in `## Fix approach`: `Merge order: <a/x> -> <b/y> [-> <c/z>]` or `Merge order: any (no dependency): <reason>`, exactly one per body, and `Linked issue: <owner/repo> <URL or pending>`, one per companion. Split file name `split-<owner>--<repo>.md` (owner and repo each match `[A-Za-z0-9._-]+`, are not `.` or `..`, and the pair is not the origin repository `<R>`; a name that fails any of these is refused with a warning and the run continues); its first line is `Split from <first issue URL>` (or `Split from pending` until create step 6c fills it). Printed lines: `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`; `cross-repo back-link: in a checkout whose origin is <first owner/repo>, run: gh issue comment <n> --repo <first owner/repo> --body-file <file>` (printed, never run; `<file>` is the absolute path of `.dev/issues/<N>/back-link.md`, written by create step 8 on a companion run with one line naming the new issue URL); `cross-repo handoff unwritten: <reason>` (a warning, never a STOP); `cross-repo handoff: <path> (no issue created)` (on a stop branch). In every printed line `<path>` is the absolute path of the split file (the working folder's absolute path joined to its relative path), because the line is run in another checkout where a relative path does not exist; the plan's absolute paths govern over the spec's relative ones. A claim-mode split file carries no `Merge order:` line (spec DD-5): the companion's own create run infers the order and records an `Assumption:` line.
- Test labels: a test written to fail on the integration branch before the change and pass after is labelled "fails before"; a regression test is labelled "passes before and after". For each "fails before" test, produce one run before the code or text change it pins and one run after, and keep only the summary and failure lines of each run as evidence under `./artifacts/` (never a whole verbose log). Where an earlier task has already made the change, the task states how its before-run is produced.
- Line budget: the whole change stays under 200 changed lines, helper changes counted, and a running total is recorded in `./artifacts/line-count.md` (one line per finished task, from `git diff --stat` of the six named files) after each of Tasks 1 to 6. If it would pass 200, drop in this order: the negative pins, then the shell-split check of the quoted root, then trim the two-checkout hook test to its three essential asserts. Never drop the refusal test, the precedence test, the wrong-root test or the text pins on the split. Trimming the chain test waives the Task 3 acceptance clauses that need the removed part (the `guard.log` and unchanged-pointer asserts), and the waiver is recorded in `./artifacts/line-count.md`. If the count stays over 200 after all three drops, record the count and the reason in `./artifacts/line-count.md` and continue; do not stop.
- Run Python through `uv run` only (never `python -m`, bare `pip` or `python script.py`). After the last edit to `src/superclaude/`, `make sync-dev` and `make verify-sync` must exit 0.
- Existing pins stay valid: 7 files in `src/superclaude/skills/sc-issue-protocol/refs/`, the `SKILL.md` origin-only line, the hash pins of claim Wave 5 steps 1, 2, 4 and 5, the step-number tests of create Wave 5 (a new step takes the letter suffix 6c), and every existing preflight and wiring assertion except the one preflight text pin that Task 2 updates.
Start sha: f60c09dd23fd81a3f49768d017c73d1c6f5bd448
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 5f5532210..313597728 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -1,6 +1,6 @@
 # Claim mode (`/sc:issue --claim <number|url>`)
 
-Loaded at the start of claim mode. `<R>` is the origin repo (`owner/repo`), `<N>` the issue number, `<D>` = `.dev/issues/<N>/`, `<skill base>` the directory that holds this skill's `SKILL.md`.
+Loaded at the start of claim mode. `<R>` is the origin repo (`owner/repo`), `<N>` the issue number, `<D>` = `.dev/issues/<N>/`, `<skill base>` the directory that holds this skill's `SKILL.md`, `<repository root>` the absolute output of `git rev-parse --show-toplevel` run in the claim session's own working folder, computed once (Wave 0 step 5) and reused by every later step; it is never taken from issue text, `scout.md` or another checkout.
 
 Spawn workers with `subagent_type: issue-worker-t<N>` and never pass the `model` parameter.
 
@@ -18,7 +18,7 @@ Every GitHub CLI call on issues, pull requests or labels passes `--repo <R>`; ev
 2. `gh auth status` must succeed; else STOP `E-GH-AUTH`.
 3. Orca check: `uv run --no-project python "<skill base>/scripts/orca_worktree.py" preflight`. It prints `{"ok": true}` or `{"ok": false, "detail": "..."}`. `ok: false` is STOP `E-ORCA-REQUIRED`: print "/sc:issue --claim needs Orca running; start Orca and re-run" and then the script's `detail`. This is the only Orca call before Wave 7. It also runs for `--pipeline none`, which makes no later Orca call: Orca stays a dependency of every claim (design rule P1), so a claim never posts anything while Orca is down.
 4. Resolve the default branch `<B>` with `gh repo view <R> --json defaultBranchRef -q .defaultBranchRef.name` (the repo is named explicitly).
-5. Create `<D>`.
+5. Create `<D>`, and compute `<repository root>` here (computed once, see the definitions above).
 
 No GitHub or ClickUp write happens before Wave 3, and none happens before the Orca check passes.
 
@@ -69,20 +69,21 @@ Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `c
 
 **Step 4b: estimate job.** It runs only after both returned files exist (after the missing-file retry below when that was needed), never stops the claim, and adds the marked estimate block to `<D>/issue-summary.md`. In phase 3, adoption (`refs/estimate.md`, Phases), `apply` also rewrites the `Effort estimate:` line to the class p50 that `estimate_lookup.py apply` looks up when the class is not thin (the exact class, else the coarser key, reaches the floor), else to the breakdown `Total:` (the phase 3 column of the table of summary lines in `refs/estimate.md`), and the `Complexity:` line from the estimate; when `apply` sets `Complexity:` to `complex` it also raises the `spec-route:` line to `brainstorm` (`refs/estimate.md`, Summary lines) and never lowers it, and a line the estimate cannot set keeps the worker's rubric value. Its run folder is `<D>/estimate/<run-id>/`, where `<run-id>` is a UTC timestamp `YYYYMMDDTHHMMSSZ`, a `-` and 6 hex characters, new for every claim run. Nothing deletes another run's files, a re-claim makes a new run folder, `apply` replaces only the marked block, and only `<D>/estimate/<run-id>/output.md` of the run id this step made is read or published.
 
-Preflight (before a): the estimator reads and writes files while it reads an issue text written by other people, so it runs only where its guard hook is sure to run. A frontmatter hook does not run for a plugin agent, and runs for a project agent only after the workspace trust step; a user-level agent (`~/.claude/agents/`) runs its hook without that step, and Claude Code prefers a project copy over a user-level one. Run `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" preflight --root <repository root> --jq "<output of command -v jq, empty when jq is not installed>"`; it prints `{"run": bool, "copy": "user"|"project"|"", "cause": ...}` and writes nothing. The rule it applies:
+Preflight (before a): the estimator reads and writes files while it reads an issue text written by other people, so it runs only where its guard hook is sure to run. A frontmatter hook does not run for a plugin agent, and runs for a project agent only after the workspace trust step; a user-level agent (`~/.claude/agents/`) runs its hook without that step, and Claude Code prefers a project copy over a user-level one. Run `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" preflight --root "<repository root>" --jq "<output of command -v jq, empty when jq is not installed>"`; it prints `{"run": bool, "copy": "user"|"project"|"", "cause": ...}` and writes nothing. Run the preflight, steps a to e and the spawn from the claim session's own working folder, with no cd from session start to the spawn. The rule it applies:
    - run with `copy` `user` when `~/.claude/agents/issue-estimator.md` is a file and the checkout has no project copy (`<repository root>/.claude/agents/issue-estimator.md`);
    - run with `copy` `project` when the project copy is byte-identical to the user-level file, or, as an in-checkout fallback that exists only in a checkout of this project, byte-identical to the shipped source copy of the agent (the mirror `make sync-dev` writes in a trusted checkout);
    - in both cases the copy that would be used must declare the guard: its front matter lists no tool but Read, Grep, Glob and Write, and holds exactly one hook, a `PreToolUse` hook whose matcher is `Read|Grep|Glob|Write` and whose whole command is `~/.claude/hooks/estimate-agent-guard.sh` (a project path, a shell chain, another event or a second hook is refused), and has no key beyond name, description, category, tools, model and hooks (no `permissionMode`, `mcpServers` or `skills`). A replaced or incomplete file with the same name is not enough, and neither is a project copy and a source copy that were committed together with the same bytes: the declaration is judged, and the guard script it names is the one installed outside the repository;
-   - otherwise do not run a to c and take failure rule f with the printed cause, which `apply` records as the basis `estimate job: <cause>`: `not run, the estimator is not installed as a user-level agent` (only a plugin copy, or none), `not run, a project copy of the estimator differs from the user-level file and from the shipped source and would be used`, `not run, the estimator copy does not declare the guard hook with the four tools Read, Grep, Glob and Write only`, or `guard hook not installed` (the guard script `~/.claude/hooks/estimate-agent-guard.sh` is not an executable file, or `jq` is not on the PATH: the guard refuses every call without jq).
+   - the working folder must be the checkout root: the estimate run pointer and the guard log are found from the session's working folder, so a folder that is not `<repository root>` (compared after resolving both; an empty or relative root counts as not equal) is a skip;
+   - otherwise do not run a to c and take failure rule f with the printed cause, which `apply` records as the basis `estimate job: <cause>`: `not run, the claim's working folder is not the checkout root given as --root` (the working folder is not the checkout root), `not run, the estimator is not installed as a user-level agent` (only a plugin copy, or none), `not run, a project copy of the estimator differs from the user-level file and from the shipped source and would be used`, `not run, the estimator copy does not declare the guard hook with the four tools Read, Grep, Glob and Write only`, or `guard hook not installed` (the guard script `~/.claude/hooks/estimate-agent-guard.sh` is not an executable file, or `jq` is not on the PATH: the guard refuses every call without jq).
    When it runs, pass `--agent-copy <copy>` to `apply` in step d: the estimate block then ends its basis line with `; agent copy: user-level` or `; agent copy: project, identical to a vetted copy`, and `result.json` records `agent_copy`. The preflight cannot see a hook that exists but is switched off by the user's settings, or a project copy whose hook the workspace trust step did not enable; step d handles those cases after the spawn.
 
 a. Save the issue once more, read only (the Wave 1 fetch is not saved anywhere): `gh issue view <N> --repo <R> --json title,body,comments,labels > "<D>/issue.json"`.
-b. Filter: `uv run --no-project python "<skill base>/scripts/estimate_filter.py" --issue "<D>/issue.json" --scout "<D>/scout.md" --run <run-id> --claim-folder "<D>" --root <repository root>`. It writes `<D>/estimate/<run-id>/input.md` and the pointer file `<repository root>/.dev/estimate-active-run.json`, and prints one JSON line (`"status": "failed"` carries the cause).
+b. Filter: `uv run --no-project python "<skill base>/scripts/estimate_filter.py" --issue "<D>/issue.json" --scout "<D>/scout.md" --run <run-id> --claim-folder "<D>" --root "<repository root>"`. It writes `<D>/estimate/<run-id>/input.md` and the pointer file `<repository root>/.dev/estimate-active-run.json`, and prints one JSON line (`"status": "failed"` carries the cause).
 c. Spawn `issue-estimator` with `subagent_type: issue-estimator` and never pass the `model` parameter (no T1-to-T2 fallback, `refs/tiers.md`). The prompt carries these items and nothing else: the job `estimate`, `<R>`, `<N>`, `<run-id>`, the absolute path of `<D>/estimate/<run-id>/input.md` and the absolute path of the definitions file `<skill base>/refs/estimate.md`. The agent writes `<D>/estimate/<run-id>/output.md`.
-d. Guard check, then lookup. First look for `<D>/estimate/<run-id>/guard.log` (the guard hook appends a line to it on every decision, so no file means the hook did not run and the agent was not restricted). When it does not exist, do not read `output.md` at all: take failure rule f with cause `estimate job: guard hook did not run` and pass `--isolation instruction-only` to `apply`. Otherwise run the lookup, each stdout saved in the run folder:
+d. Guard check, then lookup. First look for `<D>/estimate/<run-id>/guard.log` (the guard hook appends a line to it on every decision, so no file means the hook did not run and the agent was not restricted). When it does not exist, do not read `output.md` at all: take failure rule f with cause `estimate job: guard hook did not run` (possible causes: estimator started outside the root, hook disabled, or workspace not trusted) and pass `--isolation instruction-only` to `apply`. Otherwise run the lookup, each stdout saved in the run folder:
    `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" validate-breakdown --in "<D>/estimate/<run-id>/output.md" > "<D>/estimate/<run-id>/validated.json"`
-   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" classify --in "<D>/estimate/<run-id>/output.md" --repo <R> --root <repository root> --issue "<D>/issue.json" > "<D>/estimate/<run-id>/classified.json"` (the script reads the label names from that file, and only for the security and data-migration flag; label names are written by other people and never go on a command line)
-   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" apply --summary "<D>/issue-summary.md" --run <run-id> --validated "<D>/estimate/<run-id>/validated.json" --classified "<D>/estimate/<run-id>/classified.json" --table "<skill base>/data/estimate-table.json" --constants "<skill base>/refs/estimate.md" --repo <R> --root <repository root> --out "<D>/estimate/<run-id>" --agent-run-id <the agent id the spawn returned, or empty> --modes <names of the session modes injected into the agent, or empty> --agent-copy <the copy the preflight printed> [--isolation instruction-only]`
+   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" classify --in "<D>/estimate/<run-id>/output.md" --repo <R> --root "<repository root>" --issue "<D>/issue.json" > "<D>/estimate/<run-id>/classified.json"` (the script reads the label names from that file, and only for the security and data-migration flag; label names are written by other people and never go on a command line)
+   `uv run --no-project python "<skill base>/scripts/estimate_lookup.py" apply --summary "<D>/issue-summary.md" --run <run-id> --validated "<D>/estimate/<run-id>/validated.json" --classified "<D>/estimate/<run-id>/classified.json" --table "<skill base>/data/estimate-table.json" --constants "<skill base>/refs/estimate.md" --repo <R> --root "<repository root>" --out "<D>/estimate/<run-id>" --agent-run-id <the agent id the spawn returned, or empty> --modes <names of the session modes injected into the agent, or empty> --agent-copy <the copy the preflight printed> [--isolation instruction-only]`
    `--isolation instruction-only` is passed only on the guard-check path above (no `guard.log`); otherwise leave the flag out. On a preflight skip no agent ran, so `--agent-copy` is left out. `apply` writes the block and `<D>/estimate/<run-id>/result.json`.
 e. At the end, whatever happened, delete the pointer file `<repository root>/.dev/estimate-active-run.json` when it still names this `<run-id>` (a later run in the same checkout owns it otherwise).
 f. Failure rule (FR-25, FR-26): when the filter fails, the spawn fails or returns no path, `output.md` is missing, or a script exits non-zero or prints no JSON, write `<D>/estimate/<run-id>/validated.json` as `{"valid": false, "pieces": [], "total": null, "cause": "<failure cause>"}` (create the run folder first when the filter never did) and run `apply` of step d with it (`classified.json` may be absent). `apply` then records the basis `estimate job:` with that cause, writes no breakdown and leaves `Complexity:`, `Effort estimate:` and `spec-route:` alone. An invalid breakdown takes the same path through `validate-breakdown`. The claim goes on to Wave 5.
diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index 594056cef..81b25b5a0 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -14,6 +14,7 @@ import difflib
 import hashlib
 import json
 import re
+import shlex
 import subprocess
 import sys
 from pathlib import Path
@@ -75,7 +76,7 @@ def test_wave4_names_the_estimate_job_and_what_it_runs():
         "--isolation instruction-only",
         "guard.log",
         "Preflight (before a)",
-        'estimate_lookup.py" preflight --root <repository root> --jq',
+        'estimate_lookup.py" preflight --root "<repository root>" --jq',
         "`guard hook not installed`",
         "~/.claude/agents/issue-estimator.md",
         "<repository root>/.claude/agents/issue-estimator.md",
@@ -158,6 +159,35 @@ def test_step_4b_never_puts_label_names_on_a_command_line():
     assert "[--labels" not in CLAIM_MD.read_text(encoding="utf-8")
 
 
+def test_the_claim_defines_the_repository_root_and_the_checkout_text():
+    claim = CLAIM_MD.read_text(encoding="utf-8")
+    definitions = claim.split("## Wave 0")[0]
+    assert "git rev-parse --show-toplevel" in definitions
+    assert "computed once" in definitions and "computed once" in _wave(claim, 0)
+    wave4 = _wave(claim, 4)
+    for needle in (
+        "not run, the claim's working folder is not the checkout root given as --root",
+        "Run the preflight, steps a to e and the spawn from the claim session's own"
+        " working folder, with no cd from session start to the spawn.",
+        "estimate job: guard hook did not run` (possible causes: estimator started"
+        " outside the root, hook disabled, or workspace not trusted)",
+    ):
+        assert needle in wave4, needle
+
+
+def test_the_four_command_sites_pass_the_root_quoted_and_survive_a_space():
+    wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
+    spans = [
+        m.group(1)
+        for ln in wave4.splitlines()
+        if "--root" in ln and (m := re.search(r"`(uv run [^`]*)`", ln))
+    ]
+    assert len(spans) == 4  # preflight, filter, classify, apply
+    for span in spans:
+        tokens = shlex.split(span.replace('"<repository root>"', '"/a b/repo"'))
+        assert tokens[tokens.index("--root") + 1] == "/a b/repo", span
+
+
 def test_claim_mode_item_5_of_skill_md_names_step_4b():
     items = [
         ln

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: the tests that read refs/claim.md as text are tests/skills/test_issue_protocol.py (hash pins of Wave 5 steps 1, 2, 4, 5), tests/skills/test_worker_contract.py (the write-verb registry keyed on whole lines of refs/claim.md) and tests/skills/test_issue_estimate_claim_wiring.py (touched); the first two were run after the edit with the third (1983 passed, artifacts/t2-pass.log). The guard script src/superclaude/hooks/scripts/estimate-agent-guard.sh and estimate_filter.py are not touched by this task.
Delta diff from the previous reviewed tree (empty on the first review): git diff of the touched product files since the previous reviewed tree r1-1: empty. The fix only appended line 4 of ./artifacts/line-count.md (an untracked evidence file): Task 2 done:  4 files changed, 106 insertions(+), 12 deletions(-)
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B1 ac=T2.AC4 at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md:3 anchor="./artifacts/line-count.md has a line for this task" chk=amiss=y,false=n,harm=n,constraint=y family=line-count-evidence fix=append a Task 2 done line with the git diff --stat total of the six named files first=A1 origin=new: the file ends at the Task 1 line, so the Task 2 line the AC and the line-budget constraint require is absent.
Saved-probe re-check hit locations (may be empty): .dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md:3:Task 1 done:  2 files changed, 66 insertions(+), 3 deletions(-)
.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md:4:Task 2 done:  4 files changed, 106 insertions(+), 12 deletions(-)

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
