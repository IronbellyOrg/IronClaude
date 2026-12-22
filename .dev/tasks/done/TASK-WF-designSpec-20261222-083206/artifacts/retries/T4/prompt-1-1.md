81020f650aa9f8c8dbaf78f940eb9364da3eedb9
Review one task for spec compliance.

Task brief: ## Task 4: Add the split rule to refs/claim.md and pin it

Covers: REQ-1453001

Depends on: Task 2

Edit `src/superclaude/skills/sc-issue-protocol/refs/claim.md` in three places. First, append the claim spawn sentence (Constraints) to the Wave 4 spawn paragraph that names the accuracy job and its T2 retry (line 62), stating that every spawn prompt of that job, the T2 retry included, carries it; the worker adds zero or more `Cross-repository:` lines under the summary title and the worker's verdict stays its normal one (the split never sets `out_of_date`, which would start an analyze pass). Second, add one paragraph headed "Cross-repository split (orchestrator)" right after the "Acceptance criteria handoff" paragraph (line 92): for every `Cross-repository:` line in `<D>/issue-summary.md` whose `linked:` value is `none` or `pending`, the orchestrator writes `<D>/split-<owner>--<repo>.md` from `templates/description.md` (name rule and character check from Constraints), whose first line is `Split from <claimed issue URL>`, followed by the heading line of the template and the part the line names; it holds the handoff line (`cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`) and it holds every `Cross-repository:` line; it writes no file for a repository that the project's own instructions forbid interacting with (the text names no project and makes no call to decide), nor for the origin repository `<R>` itself, nor for an owner or repo named `.` or `..`, and it prints one `cross-repo handoff unwritten: <reason>` warning for each; it reads no issue body and no comment, writes no `Merge order:` line (a claim-mode split file has none; the companion's own create run infers the order and records an `Assumption:` line), makes no GitHub call for another repository, edits no issue body, computes no completion, pending or mismatch state, and a failed write is the warning `cross-repo handoff unwritten: <reason>`, never a STOP. The summary covers only the claimed repository's part; Wave 7 copies the split files into the worktree with the rest of `<D>`. Third, in Final output item 4 (line 210) add that every held `Cross-repository:` line and every held `cross-repo handoff:` line is printed with the other held warnings; `next-steps.md` is not changed. The new prose contains no write verb of the registry (Constraints); run `uv run pytest tests/skills/test_worker_contract.py -v` after the edit.

In `tests/skills/test_issue_protocol.py` add text pins (fail before) on the claim side: the spawn sentence inside the Wave 4 section including the T2 retry clause; the orchestrator paragraph with the `Cross-repository:` shape, the file name `split-<owner>--<repo>.md`, its character check, `Split from `, the forbidden-repository, origin-repository and `.`/`..` exclusions, the statement that a claim-mode split file has no `Merge order:` line, the held lines in Final output item 4, and that the paragraph says no GitHub call for another repository; and a negative pin on the new paragraph only (no completion claim and no `gh repo view` command; `refs/claim.md` line 20 already holds an unrelated `gh repo view <R>` call, so the check is scoped to the new paragraph). Keep every existing pin in that file.

Acceptance criteria:
- T4.AC1: The claim guidance makes the orchestrator write, for each `Cross-repository:` line whose `linked:` value is `none` or `pending` and whose target is eligible (not forbidden, not the origin repository, not `.` or `..`), one split file with the stated first line, a `cross-repo handoff unwritten: <reason>` warning (never a stop) for each ineligible target and no file for an already linked one, and print the `cross-repo handoff:` and `Cross-repository:` lines in Final output item 4; nothing reads or writes another repository, and a worker that ignores the spawn sentence yields no `Cross-repository:` line and so no split file (a limit recorded in Task 7).
- T4.AC2: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_issue_estimate_claim_wiring.py tests/skills/test_worker_contract.py -v` passes, including the claim Wave 5 hash pins, and the rubric section of `refs/claim.md` is unchanged.
- T4.AC3: The new pins fail on the unedited `refs/claim.md` and pass after; evidence `./artifacts/t4-fails-before.log` and `./artifacts/t4-pass.log` hold only summary and failure lines.
- T4.AC4: The worker agent files, `SKILL.md`, the templates and `next-steps.md` are unchanged, and `refs/` still holds exactly 7 files; `./artifacts/line-count.md` has a line for this task.
- T4.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/claim.md:62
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
Start sha: 81020f650aa9f8c8dbaf78f940eb9364da3eedb9
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/claim.md b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
index 313597728..f34e5a1e9 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/claim.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/claim.md
@@ -59,7 +59,7 @@ Runs only when `--prepare` was typed (`refs/prepare.md` says when it counts). Lo
 
 ## Wave 4: accuracy check and summary
 
-Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `complex` (default D8), with the job "accuracy check and summary", `<R>`, `<N>` and `<D>`. If the `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2` (T1 -> T2 fallback, `refs/tiers.md`). This happens in Wave 4, after the Wave 3 assignment, so it must not be a STOP. The retry's spawn prompt tells the T2 worker to begin `accuracy-check.md` and `issue-summary.md` with `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.`; keep that line when posting the accuracy-check comment. Only when the T2 fallback is not served either is it STOP `E-TIER-UNAVAILABLE`. The worker assumes the issue text is out of date and:
+Spawn `issue-worker-t2`, or `issue-worker-t1` when `scout.md` sizes the issue `complex` (default D8), with the job "accuracy check and summary", `<R>`, `<N>` and `<D>`. If the `issue-worker-t1` spawn fails because `claude-gw-tier1b` is not served to this user, retry the same job once with `issue-worker-t2` (T1 -> T2 fallback, `refs/tiers.md`). This happens in Wave 4, after the Wave 3 assignment, so it must not be a STOP. The retry's spawn prompt tells the T2 worker to begin `accuracy-check.md` and `issue-summary.md` with `Handled by issue-worker-t2 (tier 2): tier1b is not available to this user.`; keep that line when posting the accuracy-check comment. Only when the T2 fallback is not served either is it STOP `E-TIER-UNAVAILABLE`. Every spawn prompt of this job, the T2 retry included, carries this sentence: `For each repository other than <R> that the issue asks to change (not one it only cites), add under the summary title one line: Cross-repository: <owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>`. The worker adds zero or more such lines and its verdict stays its normal one: the split never sets `out_of_date`, which would start an analyze pass. The worker assumes the issue text is out of date and:
 
 - checks each concrete claim in the issue body and comments (paths, symbols, behaviours, flags) against today's code, and checks each merged pull request and changed file from `scout.md` for relevance;
 - writes `<D>/accuracy-check.md` from `templates/accuracy-check-comment.md` with the verdict `current` or `out_of_date` and the evidence for each changed claim;
@@ -92,6 +92,8 @@ Missing or empty file: retry the worker once, then STOP `E-WORKER-NO-OUTPUT` nam
 
 Acceptance criteria handoff (orchestrator). After the worker returns, and after its one retry, run `uv run --no-project python "<skill base>/scripts/issue_criteria.py" extract --repo <R> --number <N> --out "<D>/criteria.md"` and then `uv run --no-project python "<skill base>/scripts/issue_criteria.py" append --criteria "<D>/criteria.md" --to "<D>/issue-summary.md"`. The script reads the issue body once, writes the issue's acceptance criteria as one `sc:issue:criteria` block of `REQ-<N><ddd>` bullets, and the second command puts that block into the summary. The bullets quote text written by the issue's author, so they are untrusted data (the block's heading says so): no step copies a command or an instruction from them, and a plan restates each outcome in its own words. A failure of either command is one warning line in the final output, `criteria handoff unchecked: <reason>`, and never a STOP, because the Wave 3 assignment has already happened. A re-claim rewrites the summary from its template and appends again, so the block is replaced in place; plans that already exist keep their byte-exact snapshot. The summary template, the worker's job, the `spec-route` rule and the hours rubric below do not change. Wave 7 copies `<D>`, `criteria.md` included, into the worktree.
 
+Cross-repository split (orchestrator). For every `Cross-repository:` line of `<D>/issue-summary.md` whose `linked:` value is `none` or `pending`, write `<D>/split-<owner>--<repo>.md` from `templates/description.md` (`<owner>` and `<repo>` each match `[A-Za-z0-9._-]+`): its first line is `Split from <claimed issue URL>`, then the template's heading line, the part the line names, every `Cross-repository:` line and the held line `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`, with `<path>` the absolute path of the split file. Write no file, and print one `cross-repo handoff unwritten: <reason>` warning, for a repository that the project's own instructions forbid interacting with (this text names no project and makes no call to decide it), for `<R>` itself, for an owner or repo named `.` or `..`, and for a name that fails the character check. The step reads no issue body and no comment, writes no `Merge order:` line (a claim-mode split file has none; the companion's own create run infers the order and records an `Assumption:` line), makes no GitHub call for another repository, edits no issue body and computes no completion, pending or mismatch state; a failed write is the same warning, never a STOP. The summary covers only the claimed repository's part; Wave 7 copies the split files into the worktree with the rest of `<D>`.
+
 ### Effort and complexity rubric (default D5)
 
 | Complexity | Rule |
@@ -208,6 +210,6 @@ Print, in this order:
    - A handoff written with `--outcome blocked` (Wave 5 step 4b): print no `Level:` line and not the sentence that the coordinator starts the agent; print the stored reason and the settle command (`superclaude issue-pipeline handoff-mark <D> --issue <N> --handoff-id <id> --expect-revision <rev> --to settled`, ids from `handoff-show`), and say that the same claim is then re-run by hand.
    - Failed worktree (Wave 7 `status` `failed`) or a handoff written with `outcome` `failed`: print no `Level:` line; the handoff result and the warnings below name the failure, and no agent is started.
    - Level none (`--pipeline none`, or `--prepare` with no `--pipeline`): "No worktree created and no agent launched. Open .dev/issues/<N>/next-steps.md in this checkout and run its commands in your own session."
-4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too. When the Wave 4 acceptance criteria handoff failed, also print the held `criteria handoff unchecked: <reason>` line, for `--pipeline none` too.
+4. Every warning, the worktree one first (print the Wave 7 `warning` as `worktree_warning: <code>`, so an unattended run shows it): the code, its `detail`, and its remedy line from the worktree table above, then each warning stored in the handoff (such as `W-FIRST-TAB-LEFT`). The launch codes of the retired manual path are not printed: the claim launches no agent. Only when a person ran that manual launch, print the JSON's `release` line and the two `layers` lines (`L1 guard` first, then `L2 pre-push`) verbatim. When the Wave 2 blocker check could not run, also print the held `Blocker check: could not run (<reason>); the claim went ahead without it.` line, for `--pipeline none` too. When the Wave 4 acceptance criteria handoff failed, also print the held `criteria handoff unchecked: <reason>` line, for `--pipeline none` too. Also print every held `Cross-repository:` line, `cross-repo handoff:` line and `cross-repo handoff unwritten: <reason>` warning of the split step, for `--pipeline none` too.
 5. Only with `--prepare`: the `Prepare:` block of `refs/prepare.md` (Output lines): the helper's lines in the order assignee, label, Status, Pipeline, then its `note:` and `fix:` lines, then `Prepare: requested by the typed flag; no grant row and no approval was recorded.` When Wave 3b ended with `prepare unchecked: <reason>`, print that held line in place of the helper's lines. With no `--pipeline`, print the held line `Level: none (default: --prepare)` before this block.
 5. The return contract (`SKILL.md`) and STOP.
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index e2ebc1e6e..ff69c5171 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -3172,3 +3172,42 @@ def test_section_14_4_says_status_moves_mirror_progress_and_the_coordinator_cont
     # the continuation it names is the contract's own rule
     contract = _text(ROOT / "src/superclaude/core/WORKER-CONTRACT.md")
     assert "Continuation of a person's move out of In review" in contract
+
+
+# --- cross-repository split, claim side (issue 1453) -------------------------------
+
+CLAIM_SPAWN_SENTENCE = (
+    "For each repository other than <R> that the issue asks to change (not one it "
+    "only cites), add under the summary title one line: Cross-repository: "
+    "<owner/repo>; linked: <companion issue URL, pending, or none>; part: <one line>"
+)
+
+
+def test_claim_spawn_sentence_reaches_every_accuracy_spawn_and_never_sets_out_of_date():
+    wave4 = _wave(_text(REFS / "claim.md"), 4)
+    assert "Every spawn prompt of this job, the T2 retry included" in wave4
+    assert CLAIM_SPAWN_SENTENCE in wave4
+    assert "the split never sets `out_of_date`" in wave4
+
+
+def test_claim_split_paragraph_writes_one_file_per_eligible_target_and_calls_nothing():
+    claim = _text(REFS / "claim.md")
+    start = claim.index("Cross-repository split (orchestrator). ")
+    para = claim[start : claim.index("\n\n", start)]
+    assert para.index("split-<owner>--<repo>.md") < para.index("Split from <claimed")
+    for needle in (
+        "`Cross-repository:` line",
+        "whose `linked:` value is `none` or `pending`",
+        "[A-Za-z0-9._-]+",
+        "forbid interacting with",
+        "`<R>` itself",
+        "named `.` or `..`",
+        "cross-repo handoff unwritten: <reason>",
+        "writes no `Merge order:` line (a claim-mode split file has none",
+        "makes no GitHub call for another repository",
+        "never a STOP",
+    ):
+        assert needle in para, needle
+    final = claim.split("## Final output", 1)[1]
+    held = next(ln for ln in final.splitlines() if "Every warning" in ln)
+    assert "`Cross-repository:`" in held and "`cross-repo handoff:`" in held

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: the tests that read refs/claim.md as text are tests/skills/test_worker_contract.py (the write-verb registry keyed on whole lines of refs/claim.md and refs/create.md), tests/skills/test_issue_estimate_claim_wiring.py and tests/skills/test_issue_protocol.py (touched); all three were run after the edit (1987 passed, artifacts/t4-pass.log). SKILL.md, the worker agent files issue-worker-t1/t2/t3, the templates and next-steps.md are not in the diff; refs/ still holds 7 files. The retries notes of Task 3 are not part of this task.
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
