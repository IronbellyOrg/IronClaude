12385b22d9edf1817a148c7da96f3248c007964c
Review one task for spec compliance.

Task brief: ## Task 5: Add the create-mode split subsection and clauses to refs/create.md, with pins

Covers: REQ-1453001

Depends on: Task 4

Edit `src/superclaude/skills/sc-issue-protocol/refs/create.md`. Add a Wave 4 subsection headed "Cross-repository requests (orchestrator)" before "### Required plan sections" (about line 84) stating: the orchestrator reads the description as the person gave it, taken from the frozen text in `<D>/description.md` written at Wave 0 step 4 (its first non-blank line after the heading, not the `@file` again and not line 1, which is the template heading; line 2 of the template is blank, so this wording governs over the spec's "first non-heading line"), before the body worker is spawned; a description whose first non-blank line after the heading starts `Split from ` is a companion run that never splits again; otherwise a repository other than `<R>` counts only when the request needs changed work in it (a repository that is only cited is not split, a repository the project's own instructions forbid interacting with is never a target, the text names no project and no call decides it); the body worker's spawn prompt, at quick, standard and deep depth and in the T2 retry, carries the create spawn sentence (Constraints); after the worker returns the orchestrator appends to `## Fix approach` of `<D>/issue-body.md` exactly one `Merge order:` line (provider first, also written as an `Assumption:` line when inferred; `any (no dependency): <reason>` when none; a stated order the code contradicts goes to the existing contradiction question) and one `Linked issue:` line per companion (on a companion run the line names the first repository with the URL from the `Split from` line, and a `Merge order:` line in the description is copied, not inferred); at the end of Wave 4, before Wave 5 step 0, the orchestrator writes one `<D>/split-<owner>--<repo>.md` per companion from `templates/description.md` (first line `Split from pending`, the heading line of the template, the companion's work, then the identical `Merge order:` line; name rule and character check from Constraints). Also add the create spawn sentence reference to the Wave 4 paragraph about the worker (about line 80) and, in the contradiction rule (about line 109), the sentence "work moved by the cross-repository split is New material, not a dropped requirement", so moved work never triggers the contradiction question. The new prose contains no write verb of the registry (Constraints); run `uv run pytest tests/skills/test_worker_contract.py -v` after the edit.

In `tests/skills/test_issue_protocol.py` add text pins (fail before) on the create side: the subsection heading; the companion trigger `Split from ` read from the frozen `<D>/description.md`; the reference-only and forbidden-target exclusions; the create spawn sentence including the retry and all three depths; the `Merge order:` and `Linked issue:` forms in `## Fix approach`; writing the split files before the stop branches; the file name and its character check; and the moved-work clause at the contradiction rule. Add a negative pin on the new subsection only: it holds no completion claim and no `gh repo view` command (a match on the command, not on the words, so the sentence that no call decides the companion stays allowed).

Acceptance criteria:
- T5.AC1: In create mode a two-repository request yields a body for the origin repository that describes only its own work, one `Merge order:` line and one `Linked issue:` line per other repository in `## Fix approach` (the merge order stated, the link `pending` until the companion exists), and one split file per other repository.
- T5.AC2: A repository that is only cited gets no split file, and the subsection names no project and adds no GitHub call.
- T5.AC3: `uv run pytest tests/skills/test_issue_protocol.py tests/skills/test_worker_contract.py -v` passes with every existing pin (7 files in `refs/`, the step-number tests, the consent and overlap-count tests).
- T5.AC4: The new pins fail on the unedited `refs/create.md` and pass after; evidence `./artifacts/t5-fails-before.log` and `./artifacts/t5-pass.log` hold only summary and failure lines; `./artifacts/line-count.md` has a line for this task.
- T5.AC5: Start state: none, launch path unchanged: src/superclaude/skills/sc-issue-protocol/refs/create.md:80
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
Start sha: 12385b22d9edf1817a148c7da96f3248c007964c
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index e7245332b..687571ace 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -77,10 +77,18 @@ Mode selects feature or bug; depth selects simple or complex:
 | standard | `issue-worker-t2` | `/sc:analyze` (no `--depth`) |
 | deep | `issue-worker-t1` | `/sc:analyze --depth deep` |
 
-At deep depth the `issue-worker-t1` spawn falls back to `issue-worker-t2` as described in Wave 2. The worker fills the chosen template into `<D>/issue-body.md`, keeping every heading and writing "Not known yet" where the description and the codebase pass give nothing (no invented facts), except in the three required plan sections defined in the next subsection. The worker also receives `<D>/related-issues.md` and builds the body's related-issues section from it: an Overlap is stated as "Overlaps #<M>: <the part of the new issue that #<M> already covers>" (written from the quote of the new description in its ruling alone: the merged file holds no text of the existing issue, so the line never repeats its wording) when the issue will be posted, and each Blocked by and Blocks pair is named in words (the pair is recorded through GitHub in Wave 5 step 6a); a Related, Duplicate or None ruling adds nothing to the body. It lists, in `<D>/draft-notes.md` (from `templates/draft-notes.md`), under New material every addition beyond the description (assumptions included), which is kept without any question, and under Contradictions only a supported contradiction of the user's own words. A contradiction is one of exactly four categories: reversed choice (the draft reverses a choice the user stated), dropped requirement (the draft omits a requirement the user stated), changed flag (the drafted issue would not honor `--mode`, `--type` or `--depth` as given) and user-stated fact contradicted by verified code (the worker read the code and the user's stated fact is false). Each contradiction line carries its category, the user's own words in quotes (or the flag as passed) and the conflicting evidence (draft text, or a `path:line` the worker read); a line missing any of the three is recorded as New material instead. An addition that is the only evidence of a contradiction is listed under Contradictions.
+At deep depth the `issue-worker-t1` spawn falls back to `issue-worker-t2` as described in Wave 2. The worker fills the chosen template into `<D>/issue-body.md`, keeping every heading and writing "Not known yet" where the description and the codebase pass give nothing (no invented facts), except in the three required plan sections defined in the next subsection. The worker also receives `<D>/related-issues.md` and builds the body's related-issues section from it: an Overlap is stated as "Overlaps #<M>: <the part of the new issue that #<M> already covers>" (written from the quote of the new description in its ruling alone: the merged file holds no text of the existing issue, so the line never repeats its wording) when the issue will be posted, and each Blocked by and Blocks pair is named in words (the pair is recorded through GitHub in Wave 5 step 6a); a Related, Duplicate or None ruling adds nothing to the body. It lists, in `<D>/draft-notes.md` (from `templates/draft-notes.md`), under New material every addition beyond the description (assumptions included), which is kept without any question, and under Contradictions only a supported contradiction of the user's own words. A contradiction is one of exactly four categories: reversed choice (the draft reverses a choice the user stated), dropped requirement (the draft omits a requirement the user stated), changed flag (the drafted issue would not honor `--mode`, `--type` or `--depth` as given) and user-stated fact contradicted by verified code (the worker read the code and the user's stated fact is false). Each contradiction line carries its category, the user's own words in quotes (or the flag as passed) and the conflicting evidence (draft text, or a `path:line` the worker read); a line missing any of the three is recorded as New material instead. An addition that is the only evidence of a contradiction is listed under Contradictions. Its spawn prompt also carries the create spawn sentence of the subsection "Cross-repository requests (orchestrator)" below.
 
 Secrets rule: the drafting worker never copies anything that looks like a secret (a key, token, password, credential, or a connection string with a password) or any text from `~/.env`, environment variables or credential files into the issue body or the notes. If the draft would contain such material, the worker leaves the value out and lists that under Contradictions (naming the place, never the value), so the contradiction question is asked.
 
+### Cross-repository requests (orchestrator)
+
+The orchestrator reads the description as the person gave it, from the frozen text in `<D>/description.md` written at Wave 0 step 4 (its first non-blank line after the heading, not the `@file` again and not line 1, which is the template heading; line 2 of the template is blank), before it spawns the body worker. A description whose first non-blank line after the heading starts `Split from ` is a companion run and never splits again. Otherwise a repository other than `<R>` counts only when the request needs changed work in it: a repository that is only cited is not split, and a repository that the project's own instructions forbid interacting with is never a target (this text names no project and no call decides it). The body worker's spawn prompt, at quick, standard and deep depth and in the T2 retry, carries the sentence `Draft only <R>'s work; list each other repository's work under New material as Moved to <owner/repo>: <text>`.
+
+After the worker returns, the orchestrator appends to `## Fix approach` of `<D>/issue-body.md` exactly one `Merge order: <a/x> -> <b/y> [-> <c/z>]` line (provider first; also written as an `Assumption:` line in `draft-notes.md` when it was inferred; a stated order that the code contradicts goes to the existing contradiction question) or `Merge order: any (no dependency): <reason>` when there is none, and one `Linked issue: <owner/repo> <URL or pending>` line per companion (`pending` until the companion exists; on a companion run the line names the first repository with the URL from the `Split from` line, and a `Merge order:` line of the description is copied, not inferred).
+
+At the end of Wave 4, before Wave 5 step 0, the orchestrator writes one `<D>/split-<owner>--<repo>.md` per companion from `templates/description.md` (`<owner>` and `<repo>` each match `[A-Za-z0-9._-]+` and are not `.` or `..`, and the pair is not `<R>`; a name that fails a check is refused with the warning `cross-repo handoff unwritten: <reason>` and the run continues). Its first line is `Split from pending`, then the template's heading line, the companion's work and the identical `Merge order:` line; a repeat of the run overwrites the file in place. The subsection makes no GitHub call for another repository.
+
 ### Required plan sections (Priority, Fix approach, Test plan)
 
 The three sections `## Priority`, `## Fix approach` and `## Test plan` are the last three headings of every issue-body template, in that order, so an issue arrives with a proposed approach, written by the drafting agent; it is not an approved plan, and a medium or complex feature claim still runs brainstorm and design first (`refs/claim.md` Wave 5).
@@ -106,7 +114,7 @@ Choose the highest level whose trigger the issue meets.
 
 ### Contradiction prompt rule (default D14)
 
-Ask only when `draft-notes.md` lists a supported contradiction of the user's own description, instruction or flag: reversed choice, dropped requirement, changed flag, or a user-stated fact contradicted by verified code (each with the user's own words and the conflicting evidence), or when `<D>/related-issues.md` holds a Duplicate, an Overlap, a Blocked by or a Blocks ruling. Empty notes, or notes with only `None` under both headings, and a `related-issues.md` with only Related and None rulings, ask zero questions and Wave 5 posts. One or more supported contradiction items ask exactly one question (AskUserQuestion), once per run, naming every item, with the choices "keep my wording" (change the draft to honor the user's words), "keep the draft" (accept the draft's change) and "edit". A Duplicate or Overlap ruling joins that same single question (asked in plain chat when a person is present but the question tool cannot be used), which then names every ruling (by issue number, kind, open or closed state and the quote of the new description, never a word of the existing issue), and a closed candidate is named as closed. With a Duplicate ruling no new issue is created whatever the answer, and there is no "post anyway" choice: the choices are "comment on #<M> instead" (the person names which duplicate; Wave 5 step 0 posts `related-comment.md` there) and "stop" (nothing is posted). With only Overlap rulings the question first states the recommendation (the merged file keeps no reason), and the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead" (the person names which overlap). A comment goes to exactly one existing issue per run. With no person to ask (an unattended run with nobody to answer), a Duplicate stops with nothing posted (Wave 5 step 0, stop branch) and an Overlap follows its recommendation; when that recommendation is "comment on #<M> instead" and only one Overlap recommends a comment, the comment goes to that issue; when more than one does, the issue is posted with every overlap stated. The unit that counts is the distinct existing issue: several replies that name the same `#<M>` are one recommendation, a trailing `(recommended by <N> replies)` on a `comment on #<M> instead` line only records that <N> replies named that issue and is never a count of Overlaps, and recommendations for two different issues are two. A Blocked by or Blocks ruling joins the same single question, which names each pair and what recording it does (a recorded Blocked by pair stops any claim of the new issue while #<M> is open; a recorded Blocks pair stops any claim of #<M> while the new issue is open) and asks, for each pair, "record the dependency" or "name it in the body only". A judge reads text that other people wrote, so no dependency is recorded without that answer: with no person to ask, every Blocked by and Blocks pair is named in the body only. Wave 4 writes the pairs the person chose to record to `<D>/dependencies-confirmed.txt`, one `#<M> blocked-by` or `#<M> blocks` per line; the file does not exist when there is none. Apply the answer to `<D>/issue-body.md` before Wave 5; it changes only the contradicted items and, for an Overlap that is posted, adds the "Overlaps #<M>" statement. Related and every New material item ask nothing. Every New material item, assumptions included, stays in the body and in `draft-notes.md` whatever the answer, and is listed in the final output. A worker's disagreement with a supplied flag is not a contradiction when the issue is filed with the user's flag (Wave 2, line "The issue is filed with the user's flags when the user gave them"); it stays the pushback comment of Wave 5 step 7. The full body is never shown for approval (B1).
+Ask only when `draft-notes.md` lists a supported contradiction of the user's own description, instruction or flag: reversed choice, dropped requirement, changed flag, or a user-stated fact contradicted by verified code (each with the user's own words and the conflicting evidence), or when `<D>/related-issues.md` holds a Duplicate, an Overlap, a Blocked by or a Blocks ruling. Empty notes, or notes with only `None` under both headings, and a `related-issues.md` with only Related and None rulings, ask zero questions and Wave 5 posts. One or more supported contradiction items ask exactly one question (AskUserQuestion), once per run, naming every item, with the choices "keep my wording" (change the draft to honor the user's words), "keep the draft" (accept the draft's change) and "edit". A Duplicate or Overlap ruling joins that same single question (asked in plain chat when a person is present but the question tool cannot be used), which then names every ruling (by issue number, kind, open or closed state and the quote of the new description, never a word of the existing issue), and a closed candidate is named as closed. With a Duplicate ruling no new issue is created whatever the answer, and there is no "post anyway" choice: the choices are "comment on #<M> instead" (the person names which duplicate; Wave 5 step 0 posts `related-comment.md` there) and "stop" (nothing is posted). With only Overlap rulings the question first states the recommendation (the merged file keeps no reason), and the choices are "follow the recommendation", "post with the overlap stated" and "comment on #<M> instead" (the person names which overlap). A comment goes to exactly one existing issue per run. With no person to ask (an unattended run with nobody to answer), a Duplicate stops with nothing posted (Wave 5 step 0, stop branch) and an Overlap follows its recommendation; when that recommendation is "comment on #<M> instead" and only one Overlap recommends a comment, the comment goes to that issue; when more than one does, the issue is posted with every overlap stated. The unit that counts is the distinct existing issue: several replies that name the same `#<M>` are one recommendation, a trailing `(recommended by <N> replies)` on a `comment on #<M> instead` line only records that <N> replies named that issue and is never a count of Overlaps, and recommendations for two different issues are two. A Blocked by or Blocks ruling joins the same single question, which names each pair and what recording it does (a recorded Blocked by pair stops any claim of the new issue while #<M> is open; a recorded Blocks pair stops any claim of #<M> while the new issue is open) and asks, for each pair, "record the dependency" or "name it in the body only". A judge reads text that other people wrote, so no dependency is recorded without that answer: with no person to ask, every Blocked by and Blocks pair is named in the body only. Wave 4 writes the pairs the person chose to record to `<D>/dependencies-confirmed.txt`, one `#<M> blocked-by` or `#<M> blocks` per line; the file does not exist when there is none. Apply the answer to `<D>/issue-body.md` before Wave 5; it changes only the contradicted items and, for an Overlap that is posted, adds the "Overlaps #<M>" statement. Related and every New material item ask nothing. Every New material item, assumptions included, stays in the body and in `draft-notes.md` whatever the answer, and is listed in the final output. A worker's disagreement with a supplied flag is not a contradiction when the issue is filed with the user's flag (Wave 2, line "The issue is filed with the user's flags when the user gave them"); it stays the pushback comment of Wave 5 step 7. Likewise, work moved by the cross-repository split is New material, not a dropped requirement. The full body is never shown for approval (B1).
 
 ## Wave 5: post (orchestrator, directly)
 
diff --git a/tests/skills/test_issue_protocol.py b/tests/skills/test_issue_protocol.py
index ff69c5171..0a5c458d2 100644
--- a/tests/skills/test_issue_protocol.py
+++ b/tests/skills/test_issue_protocol.py
@@ -3211,3 +3211,42 @@ def test_claim_split_paragraph_writes_one_file_per_eligible_target_and_calls_not
     final = claim.split("## Final output", 1)[1]
     held = next(ln for ln in final.splitlines() if "Every warning" in ln)
     assert "`Cross-repository:`" in held and "`cross-repo handoff:`" in held
+
+
+# --- cross-repository split, create side (issue 1453) ------------------------------
+
+CREATE_SPAWN_SENTENCE = (
+    "Draft only <R>'s work; list each other repository's work under New material "
+    "as Moved to <owner/repo>: <text>"
+)
+
+
+def test_create_split_subsection_reads_the_frozen_description_and_names_the_forms():
+    create = _text(REFS / "create.md")
+    heading = "### Cross-repository requests (orchestrator)"
+    start = create.index(heading)
+    assert start < create.index("### Required plan sections")
+    sub = create[start : create.index("\n### ", start + 5)]
+    for needle in (
+        "frozen text in `<D>/description.md`",
+        "starts `Split from `",
+        "is only cited is not split",
+        "forbid interacting with",
+        "at quick, standard and deep depth and in the T2 retry",
+        CREATE_SPAWN_SENTENCE,
+        "`Merge order: <a/x> -> <b/y> [-> <c/z>]`",
+        "`Merge order: any (no dependency): <reason>`",
+        "`Linked issue: <owner/repo> <URL or pending>`",
+        "`<D>/split-<owner>--<repo>.md`",
+        "[A-Za-z0-9._-]+",
+        "before Wave 5 step 0",
+        "no GitHub call for another repository",
+    ):
+        assert needle in sub, needle
+    assert (
+        'create spawn sentence of the subsection "Cross-repository requests' in create
+    )
+    assert (
+        "work moved by the cross-repository split is New material, not a dropped"
+        " requirement" in create
+    )

Codegraph context
index_state: fresh
checked_at: 2026-12-22T08:39:53Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-1453
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-1453
Standing line: call codegraph only when index_state: fresh, never to widen scope.
Q2b dependents not in the diff: the tests that read refs/create.md as text are tests/skills/test_worker_contract.py (the write-verb registry keyed on whole lines of refs/create.md; line 115 of the baseline, the step 0 stop-branch line, is byte-identical, and the file was run after the edit: 1966 passed over test_issue_protocol.py and test_worker_contract.py, artifacts/t5-pass.log) and tests/skills/test_issue_protocol.py (touched). SKILL.md, the worker agent files, the templates and next-steps.md are not in the diff. The Wave 5 steps of create.md are not touched by this task (Task 6 edits them).
Delta diff from the previous reviewed tree (empty on the first review): diff --git a/tests/skills/test_issue_estimate_claim_wiring.py b/tests/skills/test_issue_estimate_claim_wiring.py
index 0c7b5074b..f621f97e8 100644
--- a/tests/skills/test_issue_estimate_claim_wiring.py
+++ b/tests/skills/test_issue_estimate_claim_wiring.py
@@ -14,7 +14,6 @@ import difflib
 import hashlib
 import json
 import re
-import shlex
 import shutil
 import subprocess
 import sys
@@ -180,17 +179,11 @@ def test_the_claim_defines_the_repository_root_and_the_checkout_text():
         assert needle in wave4, needle
 
 
-def test_the_four_command_sites_pass_the_root_quoted_and_survive_a_space():
+def test_the_four_command_sites_pass_the_root_quoted():
     wave4 = _wave(CLAIM_MD.read_text(encoding="utf-8"), 4)
-    spans = [
-        m.group(1)
-        for ln in wave4.splitlines()
-        if "--root" in ln and (m := re.search(r"`(uv run [^`]*)`", ln))
-    ]
-    assert len(spans) == 4  # preflight, filter, classify, apply
-    for span in spans:
-        tokens = shlex.split(span.replace('"<repository root>"', '"/a b/repo"'))
-        assert tokens[tokens.index("--root") + 1] == "/a b/repo", span
+    sites = [ln for ln in wave4.splitlines() if "--root" in ln and "uv run" in ln]
+    assert len(sites) == 4  # preflight, filter, classify, apply
+    assert all('--root "<repository root>"' in ln for ln in sites)
 
 
 def test_claim_mode_item_5_of_skill_md_names_step_4b():
@@ -708,7 +701,7 @@ def _guard(cwd, tool, path):
     )
 
 
-def test_a_claim_started_in_another_checkout_still_gets_its_own_guard_log(tmp_path):
+def test_a_claim_started_in_another_checkout_is_judged_by_its_own_pointer(tmp_path):
     """passes before and after: checkout A keeps a stale run pointer, B is the session."""
     for tool in ("jq", "find", "timeout", "realpath"):
         if shutil.which(tool) is None:
@@ -717,15 +710,11 @@ def test_a_claim_started_in_another_checkout_still_gets_its_own_guard_log(tmp_pa
         pytest.skip("the estimate guard needs GNU realpath -m")
     a, b = _claim(tmp_path / "a"), _claim(tmp_path / "b")
     _step_b(a)
-    stale = (a.root / ".dev/estimate-active-run.json").read_bytes()
     assert _preflight(b, b.root, _fake_home(tmp_path))["run"] is True
     _step_b(b, cwd=b.root)
     assert _guard(b.root, "Read", b.run / "input.md").returncode == 0
     assert _guard(b.root, "Write", b.run / "output.md").returncode == 0
     assert _guard(b.root, "Write", a.run / "output.md").returncode == 2
-    log = (b.run / "guard.log").read_text(encoding="utf-8")
-    assert sum(" allow " in line for line in log.splitlines()) == 2
-    assert (a.root / ".dev/estimate-active-run.json").read_bytes() == stale
 
 
 def test_a_session_given_the_root_of_another_checkout_takes_the_basis_path(tmp_path):
line-count.md (untracked evidence file), lines 9 and 10 appended since r1-1:
Task 5 review r1-1 flagged the budget record. Drops 2 and 3 are now done: the shell-split check of the quoted root is removed (test_the_four_command_sites_pass_the_root_quoted keeps the quoted-site check) and the two-checkout test is trimmed to its three essential asserts. Waiver recorded: the Task 2 clause of the shell split of the quoted root and the Task 3 clauses for guard.log and the unchanged stale pointer are waived, as Constraints allow.
After the three drops the count is 263 insertions and 18 deletions (281 changed lines) before Task 6. Reason it stays over 200: the text pins and the wrong-root, refusal and precedence tests that Constraints say are never dropped, plus the seven refusal cases, need about 150 changed lines on their own. The count and this reason are recorded as Constraints require, and the work continues.
Earlier blocking findings of this start (empty on the first review): F1.1 sev=blocking trigger=B4 ac=scope at=.dev/tasks/to-do/TASK-WF-designSpec-20261222-083206/artifacts/line-count.md:7-8 anchor="If the count stays over 200 after all three drops, record the count and the reason in `./artifacts/line-count.md` and continue" chk=amiss=n,false=n,harm=n,constraint=y family=line-budget fix=apply the second and third drops, or record the final count and the reason in line-count.md first=A1 origin=new: only drop 1 was applied; the shell-split check and the guard.log asserts of the chain test still exist, and no reason for staying over 200 is recorded.
Saved-probe re-check hit locations (may be empty): 81:        "guard.log",
220:    for stale in ("no step derives it", "stays as the accuracy worker wrote it"):
221:        assert stale not in estimate, stale
619:def test_isolation_instruction_only_is_recorded_when_there_is_no_guard_log(tmp_path):
623:    assert not (c.run / "guard.log").exists()
705:    """passes before and after: checkout A keeps a stale run pointer, B is the session."""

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
