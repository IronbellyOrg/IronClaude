4abbee27f2e7e98624eb74337cbc8579b6907e37
Review one task for spec compliance.

Task brief: ## Task 2: Pass the sub-issue records to jq through a file in build_rows

Depends on: Task 1

In `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, change `build_rows` (line 654) so the `SUBS` collection reaches `jq` through a file read (`--slurpfile` of a file under `$WORK`, written with `printf '%s'` so no new argument carries it) and not through `--argjson subs "$SUBS"` at line 656. Inside the jq program `$subs` becomes `$subs[0]`; the program text, the output shape of `ROWSX` and the refusal at line 670 stay the same. `build_rows` is called only by `compute_build` (line 808), which `cmd_build` (line 820) and `cmd_post` (line 870) call, so one fix covers build and post.

Acceptance criteria:
- `record.sh` no longer contains `--argjson subs`; the sub-issue data is read from a file.
- The two tests of Task 1 pass, and the refusal line `REFUSE gh_failed: jq failed while matching the rows to their issues` is still reachable: a new test puts a `jq` wrapper in `repo.bin_dir` (first on PATH) that fails only the call that binds `subs`, and asserts that line and exit code 1. A non-JSON sub-issue list cannot prove it, because `read_subs` refuses that first with `the sub-issue list of #P is not JSON`.
- Every existing build and post test in `tests/skills/test_release_testing_record.py` still passes, including the test that pins `text.count("compute_build\n") == 2` (no new bare `compute_build` line is added).

AC ids (in source order):
T2.AC1: `record.sh` no longer contains `--argjson subs`; the sub-issue data is read from a file.
T2.AC2: The two tests of Task 1 pass, and the refusal line `REFUSE gh_failed: jq failed while matching the rows to their issues` is still reachable: a new test puts a `jq` wrapper in `repo.bin_dir` (first on PATH) that fails only the call that binds `subs`, and asserts that line and exit code 1. A non-JSON sub-issue list cannot prove it, because `read_subs` refuses that first with `the sub-issue list of #P is not JSON`.
T2.AC3: Every existing build and post test in `tests/skills/test_release_testing_record.py` still passes, including the test that pins `text.count("compute_build\n") == 2` (no new bare `compute_build` line is added).
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: 4abbee27f2e7e98624eb74337cbc8579b6907e37
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 78476a3ea..07219b016 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -653,8 +653,11 @@ read_waivers() {
 # the number of the issue found by the row marker (null: never filed), then the owner extras.
 build_rows() {
     expand_rows
-    ROWSX=$(jq -c --argjson subs "$SUBS" --arg p "$P" '
-        ($subs | map(. as $s | ($s.body | split("\n") | map(rtrimstr("\r"))) as $ls
+    # SUBS grows with the catalogue (about 150 KB for 47 rows), more than one command-line
+    # argument can carry (131072 bytes on Linux), so jq reads it from a file.
+    printf '%s' "$SUBS" >"$WORK/subs.json"
+    ROWSX=$(jq -c --slurpfile subs "$WORK/subs.json" --arg p "$P" '
+        ($subs[0] | map(. as $s | ($s.body | split("\n") | map(rtrimstr("\r"))) as $ls
             | $ls[] | capture("^<!-- sc:release-testing row=(?<id>[A-Z][0-9A-Za-z]*) parent=(?<pp>[0-9]+) -->$")?
             | select(.pp == $p)
             | {id, number: $s.number,

diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 053358a9b..ff0a3b53d 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3083,6 +3083,36 @@ def test_post_accepts_row_bodies_larger_than_one_argument_can_carry(
     assert calls[0][:5] == ["issue", "comment", str(PARENT_N), "--repo", REPO_SLUG]
 
 
+def jq_fails_on_slurpfile(repo: ScratchRepo, name: str) -> None:
+    """A jq wrapper in the harness bin folder (first on PATH) that fails only the call that
+    binds ``--slurpfile <name>``; every other jq call runs the real jq."""
+    wrapper = repo.bin_dir / "jq"
+    wrapper.write_text(
+        '#!/bin/bash\nprev=""\nfor a in "$@"; do\n'
+        f'  [ "$prev" = --slurpfile ] && [ "$a" = {name} ] && exit 3\n'
+        "  prev=$a\ndone\n"
+        f'exec "{JQ}" "$@"\n',
+        encoding="utf-8",
+    )
+    wrapper.chmod(0o755)
+
+
+def test_a_jq_failure_matching_the_rows_to_their_issues_is_still_refused(
+    repo: ScratchRepo, world: World
+) -> None:
+    # A non-JSON sub-issue list cannot reach this line: read_subs refuses it first with
+    # "the sub-issue list of #P is not JSON". Only a failing jq call gets here.
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    jq_fails_on_slurpfile(repo, "subs")
+    res = run_build(repo, world)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.lines == [
+        "REFUSE gh_failed: jq failed while matching the rows to their issues"
+    ]
+    assert comment_calls(repo) == []
+
+
 def test_post_runs_the_same_computation_as_build(
     repo: ScratchRepo, world: World
 ) -> None:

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
