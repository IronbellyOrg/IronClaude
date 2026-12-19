ac7c66fd9bd1553a439907bb6a5cad299584d912
Review one task for spec compliance.

Task brief: ## Task 3: Pass rows, carry decisions and waivers to the final jq through files, with tests that enlarge each

Depends on: Task 2

In `record.sh`, change `compute_build` (line 789, the jq call at line 812) so `ROWSR` (the rows with their parsed results), `CARRY_JSON` and `WAIVERS` reach `jq` through files under `$WORK` and not through `--argjson rows`, `--argjson carry` and `--argjson w`. Keep `"$FINAL_JQ"` as the only jq program argument at its call, because `tests/skills/test_release_testing_record.py:3041` counts that exact string once in `record.sh`. Put the three rebinding lines `($rows[0]) as $rows | ($carry[0]) as $carry | ($w[0]) as $w |` in the `FINAL_JQ` variable itself (for example at the top of its heredoc at line 502, ending with `|` because the heredoc starts with `def lastw`), so its variable names and logic do not move and the count stays 1. Look at the other `jq` calls of `cmd_build` (line 821, `--arg warns`, `--arg cap`) and decide each on its size: `WARNS` grows with the number of warning lines, so read it from a file as well if it can reach the limit, and leave `CAP_SENTENCE` (a fixed sentence) alone.

First write the tests, then show them failing, then make the change. Add to `tests/skills/test_release_testing_record.py`: a test that makes the parsed results of one row larger than 131,072 bytes together (for example one result comment with several thousand `FINDING Note` lines, each valid under `parse_result` at line 484 of `record.sh`) and a test that posts several thousand valid `WAIVE` comments on the parent so `WAIVERS` is larger than 131,072 bytes. Both assert that `run_build` no longer stops with `REFUSE gh_failed: jq failed while computing the statuses` and that the report is complete. Record the failing run on the unfixed script in `./artifacts/task3-fail-before.txt`.

Acceptance criteria:
- `record.sh` no longer contains `--argjson rows`, `--argjson carry` or `--argjson w`; the three values are read from files.
- The two new tests fail on the script as it was before this task (output in `./artifacts/task3-fail-before.txt`) and pass after it; if `parse_result` or the waiver parser truncates a value so that the data cannot reach 131,072 bytes, the task says so in `./artifacts/task3-fail-before.txt` and keeps a test that pins the file-based transport by reading `record.sh`.
- `cmd_build` and `cmd_post` print the same report and record as before for the existing fixtures (all existing build and post tests pass without edits).
- The refusal `REFUSE gh_failed: jq failed while computing the statuses` is still printed when the final jq fails: a new test uses a `jq` wrapper in `repo.bin_dir` that fails only the final computation call (the one that receives the rows, carry and waiver files, not the earlier `--slurpfile` calls) and asserts that line and exit code 1.

AC ids (in source order):
T3.AC1: `record.sh` no longer contains `--argjson rows`, `--argjson carry` or `--argjson w`; the three values are read from files.
T3.AC2: The two new tests fail on the script as it was before this task (output in `./artifacts/task3-fail-before.txt`) and pass after it; if `parse_result` or the waiver parser truncates a value so that the data cannot reach 131,072 bytes, the task says so in `./artifacts/task3-fail-before.txt` and keeps a test that pins the file-based transport by reading `record.sh`.
T3.AC3: `cmd_build` and `cmd_post` print the same report and record as before for the existing fixtures (all existing build and post tests pass without edits).
T3.AC4: The refusal `REFUSE gh_failed: jq failed while computing the statuses` is still printed when the final jq fails: a new test uses a `jq` wrapper in `repo.bin_dir` that fails only the final computation call (the one that receives the rows, carry and waiver files, not the earlier `--slurpfile` calls) and asserts that line and exit code 1.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: ac7c66fd9bd1553a439907bb6a5cad299584d912
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
index 07219b016..0194a350c 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh
@@ -498,9 +498,12 @@ JQEOF
 
 # The statuses, the coverage, the findings and the verdict (D6.4 to D6.7). Inputs: $H (the live
 # head), $rows (id, group, safety, paths, issue, results), $carry ({id: true when older evidence
-# still holds}) and $w (the valid waivers for $H). Prints one JSON object.
+# still holds}) and $w (the valid waivers for $H). Prints one JSON object. The three are given
+# with --slurpfile (they can be larger than one command-line argument), so each arrives as a
+# one-element array, which the first line unwraps.
 read -r -d '' FINAL_JQ <<'JQEOF' || true
-def lastw($id): [ $w | to_entries[] | select(.value.ids | any(. == $id)) | .key ] | .[-1];
+($rows[0]) as $rows | ($carry[0]) as $carry | ($w[0]) as $w
+| def lastw($id): [ $w | to_entries[] | select(.value.ids | any(. == $id)) | .key ] | .[-1];
 ([ $w[].ids[] ] | unique) as $named
 | ($rows | map(
       . as $r
@@ -812,8 +815,14 @@ compute_build() {
     read_results
     read_waivers
     compute_carry
-    F=$(jq -n -c --arg H "$HEAD_SHA" --argjson rows "$ROWSR" --argjson carry "$CARRY_JSON" --argjson w "$WAIVERS" \
-        "$FINAL_JQ") || refuse gh_failed "jq failed while computing the statuses"
+    # The rows with their results, the carry decisions and the waivers grow with the catalogue
+    # and the comments, more than one command-line argument can carry (131072 bytes on Linux),
+    # so jq reads them from files.
+    printf '%s' "$ROWSR" >"$WORK/rows.json"
+    printf '%s' "$CARRY_JSON" >"$WORK/carry.json"
+    printf '%s' "$WAIVERS" >"$WORK/waivers.json"
+    F=$(jq -n -c --arg H "$HEAD_SHA" --slurpfile rows "$WORK/rows.json" --slurpfile carry "$WORK/carry.json" \
+        --slurpfile w "$WORK/waivers.json" "$FINAL_JQ") || refuse gh_failed "jq failed while computing the statuses"
 }
 
 cmd_build() {

diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index ff0a3b53d..e2df188a4 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3113,6 +3113,88 @@ def test_a_jq_failure_matching_the_rows_to_their_issues_is_still_refused(
     assert comment_calls(repo) == []
 
 
+# -- parsed results, carry decisions and waivers larger than one argument can carry -------
+
+
+def noisy_results(head: str, findings_per_row: int = 80) -> dict[str, list[dict]]:
+    """One PASS result per fixture row, each with many long Note findings: one comment stays
+    below the 65536 characters GitHub allows, the parsed results of all rows together are
+    above one argument."""
+    notes = [
+        f"FINDING Note - {'r' * 190}: {'t' * 190}" for _ in range(findings_per_row)
+    ]
+    return {row: [rcomment(row, head, "PASS", *notes)] for row in ROW_NUMS}
+
+
+def many_waivers(head: str, count: int = 400) -> list[dict]:
+    """``count`` waivers of U1 (a row that passes, so they change no status) and, last, the
+    one waiver of G01C that the build has to find among them."""
+    words, reason = f'"{"w" * 190}"', "r" * 190
+    decoys = [waive("U1", head, words, reason) for _ in range(count - 1)]
+    return decoys + [waive("G01C", head, '"the last of many"', "the host is down")]
+
+
+def test_the_noisy_results_and_the_many_waivers_are_each_below_and_together_above_one_argument(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    bodies = [c["body"] for cs in noisy_results(head).values() for c in cs]
+    assert max(len(b.encode("utf-8")) for b in bodies) < 65536
+    assert sum(len(b.encode("utf-8")) for b in bodies) > ARG_LIMIT
+    waivers = [c["body"] for c in many_waivers(head)]
+    assert max(len(b.encode("utf-8")) for b in waivers) < ARG_LIMIT
+    assert sum(len(b.encode("utf-8")) for b in waivers) > ARG_LIMIT
+
+
+def test_build_accepts_parsed_results_larger_than_one_argument_can_carry(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    arm_build(repo, world, head, noisy_results(head))
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
+    assert "jq failed while computing the statuses" not in res.stdout
+    assert statuses(res) == {row: "PASS" for row in ROW_NUMS}
+    assert "FINDINGS blocking_open=0 medium=0 note=480" in res.lines
+    assert "VERDICT PASS" in res.lines
+    _, pairs = record_of(res)
+    assert list(pairs) == template_keys() and pairs["verdict"] == "PASS"
+
+
+def test_build_accepts_waivers_larger_than_one_argument_can_carry(
+    repo: ScratchRepo, world: World
+) -> None:
+    head = repo.base
+    results = all_pass(head)
+    del results["G01C"]
+    arm_build(repo, world, head, results, on_parent=many_waivers(head))
+    res = run_build(repo, world)
+    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
+    assert "jq failed while computing the statuses" not in res.stdout
+    assert statuses(res)["G01C"] == "WAIVED"
+    assert any(
+        line.startswith("WAIVER rows=G01C ") and 'words="the last of many"' in line
+        for line in res.lines
+    ), res.lines
+    assert "VERDICT PASS" in res.lines
+    _, pairs = record_of(res)
+    assert json.loads(pairs["waivers"])[0]["rows"] == ["G01C"]
+
+
+def test_a_jq_failure_computing_the_statuses_is_still_refused(
+    repo: ScratchRepo, world: World
+) -> None:
+    # The computation is the one jq call that is given the rows (--slurpfile rows); the earlier
+    # calls bind subs and res, so only this one fails.
+    head = repo.base
+    arm_build(repo, world, head, all_pass(head))
+    jq_fails_on_slurpfile(repo, "rows")
+    res = run_build(repo, world)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.lines == ["REFUSE gh_failed: jq failed while computing the statuses"]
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
