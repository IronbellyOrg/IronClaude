6698ef202206b0c88bcdf26e921c7d62169c7d1c
Review one task for spec compliance.

Task brief: ## Task 7: Record the out-of-scope criteria, the limits and the manual runs

Covers: REQ-1453002

Depends on: Task 6

Write `./artifacts/out-of-scope.md` in this package. It quotes the owner's scope instruction ("1453 - limit it to the two parts you recommended", 2026-12-22) and states, in the plan author's own words, that mechanical ID, version and configuration replacements being Simple regardless of file or repository count is not built, that the "sized Simple" clause of the cross-repository criterion and the "covering the rubric" clause of the estimate criterion are not built, that all three overlap the central complexity work of issue 1545, and that the sizing rubric table in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, the complexity classifier and `tests/estimate/test_classify_paths.py` are unchanged. The file also lists the limits the change leaves: the estimator still sizes the full body of an already-combined issue (`apply` replaces the `Effort estimate:` line and the criteria handoff re-reads the original body), the start folder of the spawned estimator is unverified, no test proves that a worker follows a spawn sentence, and in claim mode no artifact states the merge order (a claim-mode split file has no `Merge order:` line, spec DD-5; the companion's own create run infers it).

Write `./artifacts/manual-runs.md` in this package. It records the two pieces of manual evidence the design names, as evidence and not as a pass condition (spec question Q2, default): a claim run started from a checkout other than the one holding an old active-run pointer (acceptance AC-4), and a transcript review of a two-repository claim and create (AC-5). Each entry states its status (`not run in this change`, because a live run writes to GitHub and is the coordinator's), the command to run, and what to look for (a `guard.log` in the new run folder; a split file and the printed `cross-repo handoff:` line), so the runs can be recorded later without further design.

Acceptance criteria:
- T7.AC1: `./artifacts/out-of-scope.md` exists and names each out-of-scope item: mechanical replacements Simple regardless of file or repository count, the "sized Simple" clause, the "covering the rubric" clause, the rubric table, the classifier and its test file.
- T7.AC2: `git diff` against the integration branch shows no change to the "Effort and complexity rubric" section of `refs/claim.md`, to `tests/estimate/test_classify_paths.py`, or to any file under `src/superclaude/skills/sc-issue-protocol/templates/`; the four limits above are listed in the out-of-scope file.
- T7.AC3: `./artifacts/manual-runs.md` exists and holds one entry each for AC-4 and AC-5 with status, command and what to look for, and says they are evidence only.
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
Start sha: 6698ef202206b0c88bcdf26e921c7d62169c7d1c
Diff against the start snapshot: git diff of the product files against the start snapshot: empty (this task writes only package evidence files). New untracked files of the touched set:
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/out-of-scope.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/out-of-scope.md
new file mode 100644
index 000000000..b1c2cb071
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/out-of-scope.md
@@ -0,0 +1,20 @@
+# Issue 1453: out of scope and limits
+
+## Scope instruction
+
+The owner's instruction of 2026-12-22, quoted: "1453 - limit it to the two parts you recommended". The two parts are the cross-repository split and the estimate checkout agreement. Everything below is recorded and not built.
+
+## Not built
+
+- Mechanical ID, version and configuration replacements being Simple regardless of the number of files or repositories (REQ-1453002). Not built.
+- The "sized Simple" clause of the cross-repository criterion (REQ-1453001). The split is built; its sizing clause is not.
+- The "covering the rubric" clause of the estimate criterion (REQ-1453003). The checkout agreement is built; the clause that asks the estimate to cover the rubric is not.
+- All three items overlap the central complexity work of issue 1545 and wait for it.
+- Unchanged by this change: the sizing rubric table ("Effort and complexity rubric") in `src/superclaude/skills/sc-issue-protocol/refs/claim.md`, the complexity classifier, and `tests/estimate/test_classify_paths.py`.
+
+## Limits this change leaves
+
+1. The estimator still sizes the full body of an already-combined issue: `apply` replaces the `Effort estimate:` line and the acceptance criteria handoff re-reads the original body, so a combined issue is not re-sized by the split.
+2. The start folder of the spawned estimator is unverified: the preflight now refuses a claim whose working folder is not the checkout root, but no test shows in which folder the host starts the estimator agent.
+3. No test proves that a worker follows a spawn sentence: the text pins prove the sentence exists in `refs/claim.md` and `refs/create.md`, and only the manual runs of `./manual-runs.md` can show obedience. A worker that ignores the claim spawn sentence produces no `Cross-repository:` line and so no split file.
+4. In claim mode no artifact states the merge order: a claim-mode split file has no `Merge order:` line (spec DD-5). The companion's own create run infers the order and records an `Assumption:` line.
diff --git a/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/manual-runs.md b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/manual-runs.md
new file mode 100644
index 000000000..6b9e0fb3c
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/manual-runs.md
@@ -0,0 +1,25 @@
+# Issue 1453: manual runs (evidence only, not a pass condition)
+
+These are the two pieces of manual evidence the design names (spec question Q2, default: evidence, not a pass condition of this plan). A live run writes to GitHub and is the coordinator's, so both are recorded here as planned, with what to run and what to look for, so they can be filled in later without further design.
+
+## AC-4: three manual runs
+
+Status: not run in this change.
+
+1. Claim from a second checkout.
+   - Command: start a claim session (`/sc:issue --claim <number>`) in a checkout other than the one that holds an old `.dev/estimate-active-run.json`, in the checkout's own root folder.
+   - Look for: the summary basis line has no `estimate job:` cause, and the new run folder `.dev/issues/<N>/estimate/<run-id>/` holds `output.md` and `guard.log`. The record names the root used.
+2. Two-repository create, then the companion's own create run.
+   - Command: `/sc:issue --create "<a request that needs changed work in two repositories>"`, then in a checkout whose origin is the second repository, the printed `cross-repo handoff:` line.
+   - Look for: each body holds only its repository's work, both carry the `Merge order:` and `Linked issue:` lines, a `split-<owner>--<repo>.md` file exists, and the `cross-repo back-link:` line is printed and not run.
+3. Claim of an already-combined issue.
+   - Command: `/sc:issue --claim <number>` of an issue that already holds work for two repositories.
+   - Look for: the normal verdict, one split file, and the limit "the estimator still sizes the full body" of `./out-of-scope.md`.
+
+## AC-5: transcript review
+
+Status: not run in this change.
+
+- Command: read the transcripts of the claim and create runs above, and of one run for each case below.
+- Look for: denied access, a missing return, a conflicting order, three repositories, a reference-only request, a stopped creation (`cross-repo handoff: <path> (no issue created)` printed) and a failed split write (`cross-repo handoff unwritten: <reason>` printed, run goes on).
+- This review is not an automated pass condition of this plan.

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: this task writes only the two evidence files above under the package's ./artifacts/; no product symbol changed, so there is no dependent to reach. Facts for the "no change" acceptance criterion, read from git against the baseline HEAD 75529f1ef294fb64da00859bfd715db8fe5691b4: `git diff --stat -- tests/estimate src/superclaude/skills/sc-issue-protocol/templates src/superclaude/agents` is empty; `git diff -U0 HEAD -- src/superclaude/skills/sc-issue-protocol/refs/claim.md` has hunks at lines 3, 21, 62, 72, 76, 81, 83, 85, 93-95 and 210-213 of the new file, and the heading "### Effort and complexity rubric (default D5)" is at line 97, so no hunk is inside the rubric section. The claim the reviewer may check for the four limits: the same facts are in the plan Task 7 body.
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
