cfb06fddeebf668e3df9de3d8d0b4f0a21d68048
Review one task for spec compliance.

Task brief: ## Task 4: Pass the proposal rows and the per-row criteria without large arguments

Depends on: Task 1

In `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, change `cmd_propose` (line 370, the jq call at line 407) so the catalogue rows and the human-row list (`$rows`, `$humans`) reach `jq` through files and not through `--argjson rows` and `--argjson humans`; keep the existing `--slurpfile team` and `--arg key`, the `PROPOSE_JQ` logic (line 306), which gains only a rebinding of `$rows[0]` and `$humans[0]` at the start of the program because `--slurpfile` wraps each value in a one-element array (as `$team[0] as $t` at line 316 already does), and the failure path that sets `TEAM_STATE=invalid` with the reason `the team file could not be read for the proposal` (lines 408 to 410). `cmd_propose` has no `make_work`, so the two files come from `<(printf '%s' ...)` process substitution.

In `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, change `append_row` (line 367, jq call at line 375) so the combined acceptance criteria text `$crit` (the part of a row that grows with the number of steps in its step file) is read with `--rawfile` from a file or process substitution and not with `--arg crit`; leave the other short `--arg` values (id, check, steps, covers, paths, safety, complexity, priority, runner, tiers, tests, login, human) as they are. `append_row` is called only by `expand_rows` (line 387), which `build_rows` of `record.sh` and `cmd_rows` (line 849) of `file-tests.sh` call, so both are covered by one change.

Add tests to `tests/skills/test_release_testing_file_tests.py`: a proposal over a catalogue whose rows (or human-row list) are larger than 131,072 bytes prints the same `ASSIGN` lines as a small one would for the same rows, and a row whose step file holds enough Tier A and B entries to make the combined criteria larger than 131,072 bytes is still filed with its full criteria text. Keep the existing test that fakes a `jq` which exits 3 on `--slurpfile` (line 555) passing: it proves that a jq failure still marks the team invalid.

Acceptance criteria:
- `file-tests.sh` no longer contains `--argjson rows` or `--argjson humans`, and `common.sh` no longer contains `--arg crit`.
- The new tests in `tests/skills/test_release_testing_file_tests.py` fail on the scripts before this task and pass after it; when a value cannot reach 131,072 bytes through the real parsers, the test says so in a comment and pins the file-based transport by reading the script text.
- Every existing test in `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_protocol.py` (which lists `expand_rows` and `append_row`) passes unchanged.
- The `TEAM invalid` path and the `rows` filing output (`FILED`, `SET`, `ROWS filed=...` lines) are unchanged for the existing fixtures.

AC ids (in source order):
T4.AC1: `file-tests.sh` no longer contains `--argjson rows` or `--argjson humans`, and `common.sh` no longer contains `--arg crit`.
T4.AC2: The new tests in `tests/skills/test_release_testing_file_tests.py` fail on the scripts before this task and pass after it; when a value cannot reach 131,072 bytes through the real parsers, the test says so in a comment and pins the file-based transport by reading the script text.
T4.AC3: Every existing test in `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_protocol.py` (which lists `expand_rows` and `append_row`) passes unchanged.
T4.AC4: The `TEAM invalid` path and the `rows` filing output (`FILED`, `SET`, `ROWS filed=...` lines) are unchanged for the existing fixtures.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: cfb06fddeebf668e3df9de3d8d0b4f0a21d68048
Diff against the start snapshot: diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
index 8ecaa235b..4129fb816 100755
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh
@@ -313,7 +313,7 @@ def share: (.value.share | if type == "number" and . > 0 then . else 1 end);
 def okname: type == "string" and test("\\A[A-Za-z0-9][A-Za-z0-9-]*\\z");
 def withtag($kind; $v): if ($v | type) == "string" and ($v | test("\\A[A-Za-z0-9._-]+\\z"))
     then $kind + " " + $v else $kind end;
-$team[0] as $t
+$team[0] as $t | ($rows[0]) as $rows | ($humans[0]) as $humans
 | [ $t.people | to_entries[]
     | select(.value.status == "active"
              and (((.value.access? // {})[$key]?) == "write")
@@ -404,7 +404,10 @@ cmd_propose() {
         rows=$(catalogue_rows) || { printf '%s\n' "$rows"; exit 1; }
         humans=$(human_rows "$rows")
         key=$(jq -r --arg repo "$R" "$REPO_ENTRY_JQ"' | .[0].key' "$TEAM_PATH")
-        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --argjson rows "$rows" --argjson humans "$humans" --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
+        # The rows grow with the catalogue, more than one command-line argument can carry
+        # (131072 bytes on Linux), so jq reads them (and the human-row list) from files.
+        proposal=$(jq -r -n --slurpfile team "$TEAM_PATH" --slurpfile rows <(printf '%s' "$rows") \
+            --slurpfile humans <(printf '%s' "$humans") --arg key "$key" "$PROPOSE_JQ" 2>/dev/null) || {
             TEAM_STATE=invalid
             TEAM_WHY="the team file could not be read for the proposal"
         }

diff --git a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
index 5713d19f0..07a82c2eb 100644
--- a/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
+++ b/src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh
@@ -372,10 +372,12 @@ append_row() {
     fi
     crit=$(criteria_text <<<"$R_ENTRIES")
     [ -n "$crit" ] || crit="- [ ] The step file has no step of this tier for the row: say so in the RESULT note."
+    # The criteria text grows with the steps of the row, more than one command-line argument
+    # can carry (131072 bytes on Linux), so jq reads it from a file (no newline added).
     ROWS_JSON=$(jq -c --arg id "$R_ID" --arg check "$R_CHECK" --arg steps "$R_STEPS" \
         --arg covers "$R_COVERS" --arg paths "$R_PATHS" --arg safety "$R_SAFETY" \
         --arg cx "$R_CX" --arg prio "$R_PRIO" --arg runner "$R_RUNNER" --arg tiers "$R_TIERS" \
-        --arg tests "$R_TESTS" --arg crit "$crit" --arg login "$login" --arg human "$R_HUMAN" \
+        --arg tests "$R_TESTS" --rawfile crit <(printf '%s' "$crit") --arg login "$login" --arg human "$R_HUMAN" \
         '. + [{id: $id, check: $check, steps: $steps, covers: $covers, paths: $paths,
                safety: $safety, complexity: $cx, priority: $prio, runner: $runner, tiers: $tiers,
                tests: $tests, criteria: $crit, login: $login, human: $human}]' \

diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index 171e1d0bd..ac17e0f49 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -3147,3 +3147,128 @@ def test_rows_reuses_the_read_back_and_the_settings_call_of_open() -> None:
     assert text.count("--json issueType,labels,body") == 1
     assert text.count('uv run --no-project python "$PREPARE"') == 1
     assert text.count("$(gh issue create --repo") == 2
+
+
+# -- values larger than one command-line argument can carry ----------------------------------
+
+# Linux refuses one command-line argument above 131072 bytes, so a jq call that is given the
+# catalogue rows, the human-row list or the criteria text of a row as one --arg/--argjson stops
+# with "Argument list too long". These tests give each real parser a value above that size.
+ARG_LIMIT = 131072
+
+
+def write_catalogue(skill: Path, *, pad: int, rows: int = 6) -> int:
+    """A catalogue of ``rows`` cross-cutting rows whose names carry ``pad`` filler characters;
+    returns the size of the catalogue text in bytes."""
+    lines = [
+        "| id | name | covers | steps | paths | safety | complexity |\n",
+        "|---|---|---|---|---|---|---|\n",
+    ]
+    filler = f" {'z' * pad}" if pad else ""
+    for k in range(1, rows + 1):
+        lines.append(
+            f"| C{k} | Check {k}{filler} | | {STEP_DIR}/XC-cross-cutting.md | ** "
+            "| no | Simple |\n"
+        )
+    text = "".join(lines)
+    (skill / "templates" / "catalogue.md").write_text(text, encoding="utf-8")
+    return len(text.encode("utf-8"))
+
+
+def propose_with(repo: ScratchRepo, skill: Path) -> Result:
+    return repo.run(
+        skill / "scripts" / "file-tests.sh",
+        "propose",
+        "--commit",
+        repo.x,
+        *repo.roles.args(),
+    )
+
+
+def test_propose_prints_the_same_assign_lines_for_rows_larger_than_one_argument(
+    repo: ScratchRepo, skill: Path
+) -> None:
+    # a team file that cannot be read for the proposal lists the collaborators instead
+    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
+    write_team(
+        repo,
+        team(
+            [person("kim", role="approver"), person("lou")],
+            areas=[{"id": "checks", "owner": "lou", "title_words": ["check"]}],
+        ),
+    )
+    small_size = write_catalogue(skill, pad=0)
+    small = propose_with(repo, skill)
+    assert small.code == 0, (small.stdout, small.stderr)
+    assert assigns(small)["C6"] == ("lou-login", "area checks")
+    big_size = write_catalogue(skill, pad=40_000)
+    assert small_size < ARG_LIMIT < big_size
+    big = propose_with(repo, skill)
+    assert big.code == 0, (big.stdout[-600:], big.stderr[-600:])
+    assert any(line.startswith("TEAM ok ") for line in big.lines), big.lines
+    assert assigns(big) == assigns(small)
+
+
+def long_step_file(entries: int) -> str:
+    """A Tier A step file with ``entries`` steps, each as long as the criteria text allows
+    (200 characters of title and 300 of expected result)."""
+    steps = [
+        f"#### Step {k:03d} {'t' * 180}\n**Expected result:** {'e' * 290}\n"
+        for k in range(entries)
+    ]
+    return "covers: cmd:help\n\n### Tier A\n" + "\n".join(steps)
+
+
+def test_rows_files_a_row_whose_criteria_are_larger_than_one_argument(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    # A real parent accepts at most 65536 characters of body, so a row this long could not be
+    # filed on GitHub; the script itself puts no limit on it, and the limit of one argument
+    # would stop it first. 300 steps give about 150 KB of criteria text.
+    rows = [("G01", "Routing", "cmd:help", "G01-a.md", "src/a/**", "no", "Medium")]
+    x, _ = setup_rows(
+        repo,
+        skill,
+        rows=rows,
+        steps={"G01-a.md": long_step_file(300)},
+        table={"G01": "lou-login"},
+        ids=["G01"],
+    )
+    res = run_rows(repo, skill, x)
+    assert res.code == 0, (res.stdout[-600:], res.stderr[-600:])
+    assert res.lines[0] == "FILED G01 #101"
+    body = create_bodies(repo)["G01"]
+    checkboxes = [line for line in body.splitlines() if line.startswith("- [ ] Step ")]
+    assert len(checkboxes) == 300
+    assert "- [ ] Step 299 " in checkboxes[-1]
+    assert sum(len(c.encode("utf-8")) for c in checkboxes) > ARG_LIMIT
+
+
+def test_rows_a_jq_failure_reading_the_criteria_is_still_a_refusal(
+    repo: ScratchRepo, prep: FakePrepare, skill: Path
+) -> None:
+    x, _ = setup_rows(repo, skill)
+    wrapper = repo.bin_dir / "jq"
+    wrapper.write_text(
+        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --rawfile ] && exit 3; done\n'
+        f'exec "{JQ}" "$@"\n',
+        encoding="utf-8",
+    )
+    wrapper.chmod(0o755)
+    res = run_rows(repo, skill, x)
+    assert res.code == 1, (res.stdout, res.stderr)
+    assert res.line == "REFUSE gh_failed: jq failed while expanding the catalogue"
+    assert creates(repo) == []
+
+
+def test_the_human_row_list_cannot_reach_one_argument_so_its_transport_is_pinned() -> (
+    None
+):
+    # $humans holds only ids of rows whose step file is all [PERSON] steps, so no real
+    # catalogue makes it larger than one argument; the script text pins how it is passed.
+    text = FILE_TESTS.read_text(encoding="utf-8")
+    assert "--argjson rows" not in text and "--argjson humans" not in text
+    assert "--slurpfile rows" in text and "--slurpfile humans" in text
+    assert "--arg crit" not in (SKILL_DIR / "scripts" / "common.sh").read_text(
+        encoding="utf-8"
+    )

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
