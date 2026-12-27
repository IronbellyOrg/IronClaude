09f048194379909d54ed0e4f05fc84a623d8819d
Review one task for spec compliance.

Task brief: ## Task 2: Report an unwritable --out instead of crashing

In `src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py`, `write_out` (line 1479) is called by `main` (line 1527) after the GitHub writes and its `OSError` is not caught. In `main`, run `write_out` before the print loop, catch `OSError` and give `report.note` (it adds `note:`) a text saying the file was not written and why, so `prepare: <state>` stays last (M1); the exit code stays what `report.issue_read` gives, because exit 1 is documented as "nothing written". `refs/prepare.md` already tells the orchestrator to print `note:` lines; check its `--out` wording and the reader of `prepare.json` in `refs/claim.md` (line 62) and `refs/create.md` (line 145), and correct any sentence the change makes false. In `refs/create.md`, the sentences of step 6d and step 8 that keep and print the lines of the priority-only run also keep and print its `note:` lines (M5).

Covers: REQ-1777002

Acceptance criteria:
- With `--out` pointing at a path that cannot be written, the run prints the note among its result lines with `prepare: <state>` last (M1), raises nothing and exits 0; this test (in `tests/skills/test_issue_prepare.py`) fails without the fix.
- A stale `--out` file left by an earlier run is not presented as this run's result: the note names that the file was not written.
- A writable `--out` behaves as before.
- Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1527
- `uv run pytest tests/skills/test_issue_prepare.py -q` passes.


AC ids in order:
T2.AC1: With `--out` pointing at a path that cannot be written, the run prints the note among its result lines with `prepare: <state>` last (M1), raises nothing and exits 0; this test (in `tests/skills/test_issue_prepare.py`) fails without the fix.
T2.AC2: A stale `--out` file left by an earlier run is not presented as this run's result: the note names that the file was not written.
T2.AC3: A writable `--out` behaves as before.
T2.AC4: Start state: none, reads no runtime id at start: src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py:1527
T2.AC5: `uv run pytest tests/skills/test_issue_prepare.py -q` passes.
Global constraints: 

- This plan is Part 1 of 4 inside issue 1777, one pull request per part. The other parts are not implemented here and no follow-up issue is filed for them.
- Part 2, input checks: C-0797, C-0798, C-0799, C-0800, C-0801, C-0806, C-0813, C-0815.
- Part 3, per-script correctness: C-0802, C-0803, C-0804, C-0805, C-0807, C-0808, C-0809, C-0810, C-0812, C-0814, C-0816, C-0817, C-0818.
- Part 4, cross-script cleanup: C-0856, C-0857, C-0858, C-0859, C-0860.
- C-0811 is already fixed by PR 1835 (commit 19739c3ac8).
- Edit sources under `src/superclaude/`, never `.claude/`. Run Python through `uv run`. Do not run the whole test suite locally.
- Open pull request 2025 also edits `orca_worktree.py` near line 1019; keep the change there small.


Start sha: 09f048194379909d54ed0e4f05fc84a623d8819d
Diff against the start snapshot: 
(repository root /home/coder/workspaces/worktrees/IronClaude/issue-1777)
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/create.md b/src/superclaude/skills/sc-issue-protocol/refs/create.md
index 78954ed375..9c92a28a0c 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/create.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/create.md
@@ -144,10 +144,10 @@ Load `refs/labels.md`.
 6a. Dependencies, for each pair listed in `.dev/issues/<N>/dependencies-confirmed.txt` (Wave 4: only a pair the person chose to record is written, and with no such file nothing is written; a Blocked by or Blocks pair of `related-issues.md` that is not listed remembers `not set: dependency <blocked-by or blocks> #<M>: not confirmed` and stays named in the body). For a Blocked by pair write `.dev/issues/<N>/dependency-<M>.json` as `{"issue_id": <id of #M from .dev/issues/<N>/shortlist.json>}` and run `gh api -X POST repos/<R>/issues/<N>/dependencies/blocked_by --input .dev/issues/<N>/dependency-<M>.json`. For a Blocks pair read the new issue's id with `gh api repos/<R>/issues/<N> --jq .id`, write `.dev/issues/<N>/dependency-blocks-<M>.json` as `{"issue_id": <new id>}` and POST it to `repos/<R>/issues/<M>/dependencies/blocked_by` in the same way. Read each relationship back with the GET of the same path (`gh api repos/<R>/issues/<N>/dependencies/blocked_by`, or `repos/<R>/issues/<M>/dependencies/blocked_by` for a Blocks pair). A refusal, or a read-back without the pair, remembers `not set: dependency blocked-by #<M>: <write failed (<first line of the gh error>) | not applied after create | not supported>` (`not set: dependency blocks #<M>: ...` for the reverse direction; `not supported` when the endpoint answers 404 or 410). A refused write never stops the run, and the pair stays named in the body. Every recorded Blocks write is printed with a line `now blocks claiming #<M>`, because the claim blocker check stops a claim of #<M> while the new issue is open, so a wrong ruling can be removed.
 6b. Prepare, only when `--prepare` was typed and the issue exists (it never runs for the Duplicate stop or the comment-instead branch of step 0, because no issue exists there). Load `refs/prepare.md` and run its helper with `--membership-reads 3` (a new issue may need a few seconds to reach the Project), writing `.dev/issues/<N>/prepare.json`; keep its stdout lines for step 8. The call also carries `--priority <word>`, the level word that step 6d reads from the draft, written in lowercase (`urgent`, `high`, `medium` or `low`: the helper rejects any other spelling and exits 2); when step 6d finds no valid level word, the call leaves `--priority` out, so the setup work still runs. The trigger label is normally already on the issue from step 3, so the helper reports it as already present; only `--prepare` assigns the issue or sets Status or Pipeline. A helper exit of 1 or 2 is one warning line, `prepare unchecked: <reason>`, and never a STOP: the issue and its comments exist and cannot be undone.
 6c. Split files, only when `.dev/issues/<N>/` holds a `split-<owner>--<repo>.md` (Wave 4). After step 4 has renamed `<D>`, replace `pending` in the first line of each split file with the URL of the new issue. Each `Linked issue: <owner/repo> pending` line of the filed body stays as filed, because the body is not edited after creation.
-6d. Priority field, Project Priority field and agreement check (the issue exists; it never runs for the Duplicate stop or the comment-instead branch of step 0). Read the level word, the word before the colon on the first line under `## Priority` of `.dev/issues/<N>/issue-body.md`. When it is not Urgent, High, Medium or Low, remember `not set: field Priority: level unreadable in the draft`, do not guess and make no helper call. Otherwise write the word in lowercase (`urgent`, `high`, `medium` or `low`; the helper rejects any other spelling) and, without `--prepare`, run `uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out .dev/issues/<N>/priority.json --no-assign --no-label --priority <word> --membership-reads 3`; with `--prepare` the call of step 6b already carried `--priority <word>` and no second call runs. The helper sets the Priority issue field and the Project Priority field and prints one `priority check:` line that compares the issue field, the Project field, the issue's priority labels and the level of the body (`refs/labels.md`, `## Priority field`); it never writes or removes a label, never creates a field or option and never writes `Approved`. A helper exit of 1 or 2 is one warning line, `priority unchecked: <reason>`, and never a STOP: the issue exists. Keep its `not set` and `priority check` lines for step 8.
+6d. Priority field, Project Priority field and agreement check (the issue exists; it never runs for the Duplicate stop or the comment-instead branch of step 0). Read the level word, the word before the colon on the first line under `## Priority` of `.dev/issues/<N>/issue-body.md`. When it is not Urgent, High, Medium or Low, remember `not set: field Priority: level unreadable in the draft`, do not guess and make no helper call. Otherwise write the word in lowercase (`urgent`, `high`, `medium` or `low`; the helper rejects any other spelling) and, without `--prepare`, run `uv run --no-project python "<skill base>/scripts/issue_prepare.py" --repo <R> --issue <N> --out .dev/issues/<N>/priority.json --no-assign --no-label --priority <word> --membership-reads 3`; with `--prepare` the call of step 6b already carried `--priority <word>` and no second call runs. The helper sets the Priority issue field and the Project Priority field and prints one `priority check:` line that compares the issue field, the Project field, the issue's priority labels and the level of the body (`refs/labels.md`, `## Priority field`); it never writes or removes a label, never creates a field or option and never writes `Approved`. A helper exit of 1 or 2 is one warning line, `priority unchecked: <reason>`, and never a STOP: the issue exists. Keep its `not set`, `priority check` and `note:` lines for step 8.
 7. Standard or deep with all flags given and a disagreement in Wave 2: write `.dev/issues/<N>/create-review.md` from `templates/create-review-comment.md` (it ends with `<!-- sc:issue:create-review -->`) and post it with `gh issue comment <N> --repo <R> --body-file .dev/issues/<N>/create-review.md`. Failure -> STOP `E-POST-FAILED`.
    On that STOP the issue exists and step 6c has run: first print the `cross-repo handoff:` line of step 8 for each split file, with `<path>` the absolute path of the split file, and on a companion run write `.dev/issues/<N>/back-link.md` and print the `cross-repo back-link:` line of step 8, so the companion path and the back-link are reported before the STOP.
-8. Print the issue URL, the directory, every `not applied: label missing in repo` line and every `not set` line (formats in `refs/labels.md`), the `priority check` line and every `not set` line of step 6d after those `not set` lines, with `--prepare` the helper lines of step 6b after those `not set` lines and then the consent line (the `Prepare:` block of `refs/prepare.md`), one `kept without approval: <item>` line for every retained addition, and whether a contradiction question was asked and how it was answered, plus one `related: #<M> (<kind>)` line for every Overlap, Blocked by and Blocks ruling (never for Related), one `dependency recorded: #<A> blocked by #<B>` line for every recorded dependency, where #<A> is the blocked issue and #<B> the blocking one (`#<N> blocked by #<M>` for a Blocked by pair, `#<M> blocked by #<N>` for a Blocks pair, which also gets its `now blocks claiming #<M>` line), one `related check: <I> issues read, <F> flagged, <F> judged` line (the counts `fetch_candidates.py` and `build_shortlist.py` printed), then the precedent lines below. No ClickUp call (B6). No self-assignment, except with `--prepare` (step 6b). The return contract adds the two fields `prepare` and `prepare_not_set` after the create fields (`SKILL.md`). Do not stage or commit `.dev/issues/` (default D24).
+8. Print the issue URL, the directory, every `not applied: label missing in repo` line and every `not set` line (formats in `refs/labels.md`), the `priority check` line and every `not set` and `note:` line of step 6d after those `not set` lines, with `--prepare` the helper lines of step 6b after those `not set` lines and then the consent line (the `Prepare:` block of `refs/prepare.md`), one `kept without approval: <item>` line for every retained addition, and whether a contradiction question was asked and how it was answered, plus one `related: #<M> (<kind>)` line for every Overlap, Blocked by and Blocks ruling (never for Related), one `dependency recorded: #<A> blocked by #<B>` line for every recorded dependency, where #<A> is the blocked issue and #<B> the blocking one (`#<N> blocked by #<M>` for a Blocked by pair, `#<M> blocked by #<N>` for a Blocks pair, which also gets its `now blocks claiming #<M>` line), one `related check: <I> issues read, <F> flagged, <F> judged` line (the counts `fetch_candidates.py` and `build_shortlist.py` printed), then the precedent lines below. No ClickUp call (B6). No self-assignment, except with `--prepare` (step 6b). The return contract adds the two fields `prepare` and `prepare_not_set` after the create fields (`SKILL.md`). Do not stage or commit `.dev/issues/` (default D24).
    Split files: for each split file print `cross-repo handoff: <path>; run /sc:issue --create "@<path>" in a checkout whose origin is <owner/repo>`, with `<path>` the absolute path of the split file (the working folder's absolute path joined to its relative path), because the line is run in another checkout. On a companion run (the description's first non-blank line after the heading starts `Split from `) first write `.dev/issues/<N>/back-link.md` with one line naming the new issue URL, then print `cross-repo back-link: in a checkout whose origin is <first owner/repo>, run: gh issue comment <n> --repo <first owner/repo> --body-file '<file>'`, with `<file>` the absolute path of that file, shell-quoted inside the single quotes (a single quote inside the path is written as `'\''`), so that spaces, dollar signs, backticks and double quotes in the path are never expanded or split; this line is printed and never run (print, never run). A failed write prints the warning `cross-repo handoff unwritten: <reason>` and never stops the run. The skill never runs the back-link command and makes no GitHub call for another repository.
    Precedent lines, read from `precedent.md` of the draft directory (`.dev/issues/<N>/precedent.md` after step 4). When `render` appended its four lines, print `precedent: #<M> (PR #<P>), <named|kind|derived>, kept <a>, dropped <d>`, with `<a>` the number of kept files and tests together, `<d>` the number of dropped paths (the `missing` and `not_regular` paths plus the `unsafe` count) and ` (partial)` right after `kept <a>` when `files-truncated` is `yes`; then one `precedent dropped: <path> (<reason>)` line for each `missing` or `not_regular` path of the `dropped` value, and the one line `precedent dropped: unsafe <n>` when `<n>` paths failed the safe-path check (the file holds only that count, never the text of an unsafe path). In every other case print the one line `precedent: none` and no dropped line.
 
diff --git a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
index 3305a35ba5..ee25f47312 100644
--- a/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
+++ b/src/superclaude/skills/sc-issue-protocol/refs/prepare.md
@@ -47,7 +47,7 @@ not set: field <Complexity | Priority> <value>: <field not found in org | option
 not set: Project Priority <value>: <project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | field not found | option not found | write denied (<error>) | not applied after write | lookup failed | issue is closed>
 priority check: field <value|unset> | project <value|unset|n/a> | labels <none|value> | body <value>: <agree|mismatch (<places>)>
 not set: Iteration current: <no iteration covers today | more than one iteration covers today | field or option not found | project not resolved (<no_project|project_ambiguous|project_mismatch>) | issue is not in the Project | more than one live item | write denied (<error>) | not applied after write | lookup failed | issue is closed>
-note: Ready with no Pipeline never starts | watcher config: not found
+note: Ready with no Pipeline never starts | watcher config: not found | --out was not written (<reason>): <path>
 fix: gh auth refresh -s project
 ```
 
diff --git a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
index a9995b8e8f..b409271970 100644
--- a/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
+++ b/src/superclaude/skills/sc-issue-protocol/scripts/issue_prepare.py
@@ -1521,10 +1521,14 @@ def main(
         return 0
     report = Report()
     prepare(ctx, report)
+    if args.out:
+        # Before the print, so the note is listed and `prepare:` stays last.
+        try:
+            write_out(args.out, report, args.repo, args.issue)
+        except OSError as err:
+            report.note(f"--out was not written ({err.strerror or err}): {args.out}")
     for line in report.lines():
         print(line)
-    if args.out:
-        write_out(args.out, report, args.repo, args.issue)
     return 0 if report.issue_read else 1
 
 
diff --git a/tests/skills/test_issue_prepare.py b/tests/skills/test_issue_prepare.py
index f5d20e6c99..758d85ba05 100644
--- a/tests/skills/test_issue_prepare.py
+++ b/tests/skills/test_issue_prepare.py
@@ -1639,6 +1639,17 @@ def test_an_ignored_field_write_is_a_field_mismatch_and_the_run_is_partial(tmp_p
     assert lines[-1] == "prepare: partial"
 
 
+def test_an_unwritable_out_is_a_note_and_prepare_stays_last(tmp_path):
+    """The GitHub writes are made by then, so no traceback and no exit 1."""
+    (tmp_path / "file").write_text("x")
+    out = tmp_path / "file" / "prepare.json"
+    code, lines = run(World(), tmp_path, "--status", "research", "--out", str(out))
+    assert code == 0
+    (note,) = [line for line in lines if line.startswith("note: --out")]
+    assert note.startswith("note: --out was not written (") and str(out) in note
+    assert lines[-1] == "prepare: complete"
+
+
 def test_the_json_out_carries_the_priority_rows(tmp_path):
     world = World()
     out = tmp_path / "priority.json"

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
