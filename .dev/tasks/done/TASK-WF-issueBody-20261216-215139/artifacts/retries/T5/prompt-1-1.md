e983a19a730c357185c59a0afe5513e69948d79b
Review one task for spec compliance.

Task brief: ## Task 5: Record the argument audit and pin it with a static test

Depends on: Task 2, Task 3, Task 4

Write `./artifacts/argv-audit.md`: a table of every `jq` call in the four scripts `common.sh`, `file-tests.sh`, `promote.sh` and `record.sh` that passes a value with `--arg` or `--argjson`, with the size class of that value (fixed or short, one row, or grows with the catalogue, the comments or the issues) and the decision (kept or moved to a file). The audit starts from `grep -n -- '--arg\|--argjson' ` over `src/superclaude/skills/sc-release-testing-protocol/scripts/` and also covers any `gh` call that receives a body as an argument (the scripts use `--body-file`, so none is expected). Any value found that grows and is still an argument is fixed in this task, in the file that holds it.

Add a static test to `tests/skills/test_release_testing_record.py`, modelled on the one in `tests/pr_submit/test_static_grep.py` (lines 335 to 338 and 384): it reads the four script files and fails when `--argjson` or `--arg` carries one of the growing variables (`SUBS`, `ROWSR`, `ROWSX`, `CARRY_JSON`, `WAIVERS`, `ROWS_JSON`, `rows`, `humans`, `crit`, `COMMENTS`, `CAND`).

Acceptance criteria:
- `./artifacts/argv-audit.md` lists every `--arg` and `--argjson` use of the four scripts with a decision, and no row says "grows" next to "kept".
- The static test fails when `--argjson subs "$SUBS"` is put back into `record.sh` (show it once by a temporary copy of the script text in the test, not by editing the real script) and passes on the repaired scripts.
- `uv run pytest tests/skills/test_release_testing_record.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_protocol.py -q` passes.

AC ids (in source order):
T5.AC1: `./artifacts/argv-audit.md` lists every `--arg` and `--argjson` use of the four scripts with a decision, and no row says "grows" next to "kept".
T5.AC2: The static test fails when `--argjson subs "$SUBS"` is put back into `record.sh` (show it once by a temporary copy of the script text in the test, not by editing the real script) and passes on the repaired scripts.
T5.AC3: `uv run pytest tests/skills/test_release_testing_record.py tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_protocol.py -q` passes.
Global constraints: ## Constraints

- Allowed files: `src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh`, `src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh`, `docs/testing/release/rehearsal.md`, `tests/skills/test_release_testing_record.py`, `tests/skills/test_release_testing_file_tests.py` and `tests/skills/test_release_testing_step_files.py`. No size limit is placed on the diff. A change that needs another file stops and asks first.
- Keep every refusal token and message of the scripts exactly as it is, including `REFUSE gh_failed: jq failed while matching the rows to their issues`, and keep every JSON shape the scripts build.
- Do not truncate data, shrink the catalogue or raise the argument limit as a substitute for moving the data off the command line.
- New tests read only tracked repository files, use temporary fixtures and the fake `gh` of `tests/skills/release_testing_fakes.py`, and need no live GitHub or Orca call. Delete nothing with `rm`.
- The runbook edits are instructions for a person. Nothing in this plan runs a GitHub or Orca write.
- The runbook keeps its writing rules: no em dash or en dash, times in US Central, no upstream repository name, every `gh` command names its repository, every shell variable is set in the block that uses it.
Start sha: e983a19a730c357185c59a0afe5513e69948d79b
Diff against the start snapshot: diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index e2df188a4..bc0b5930b 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3789,3 +3789,73 @@ def test_the_handoff_block_in_run_md_names_the_command_the_line_and_the_exit_cod
     assert "none|head_moved|not_go|unreadable" in text
     assert re.search(r"Exit 0:\s+RECORD ok commit=", text)
     assert re.search(r"Exit 1:\s+RECORD refuse why=", text)
+
+
+# -- no growing value is given to jq as one command-line argument -------------------------
+
+GROWING = "SUBS|ROWSR|ROWSX|CARRY_JSON|WAIVERS|ROWS_JSON|rows|humans|crit|COMMENTS|CAND"
+ARG_OPTION = re.compile(r'--arg(?:json)?\s+\w+\s+("(?:[^"\\]|\\.)*"|\S+)')
+GROWING_VAR = re.compile(rf"\$(?:\{{)?(?:{GROWING})\b")
+SCRIPT_FILES = ("common.sh", "file-tests.sh", "promote.sh", "record.sh")
+
+
+def growing_arguments(text: str) -> list[str]:
+    """The values of ``--arg`` and ``--argjson`` in a script text that name a variable which
+    grows with the catalogue, the comments or the issues (one value is limited to 131072
+    bytes on Linux; such a value goes to jq through a file or standard input)."""
+    return [
+        m[1] for m in ARG_OPTION.finditer(text) if GROWING_VAR.search(m[1]) is not None
+    ]
+
+
+def test_no_growing_value_is_given_to_jq_as_an_argument() -> None:
+    for name in SCRIPT_FILES:
+        text = (SCRIPTS_DIR / name).read_text(encoding="utf-8")
+        assert growing_arguments(text) == [], name
+
+
+@pytest.mark.parametrize(
+    ("name", "old", "new", "found"),
+    [
+        (
+            "record.sh",
+            '--slurpfile subs "$WORK/subs.json"',
+            '--argjson subs "$SUBS"',
+            '"$SUBS"',
+        ),
+        (
+            "record.sh",
+            '--slurpfile rows "$WORK/rows.json"',
+            '--argjson rows "$ROWSR"',
+            '"$ROWSR"',
+        ),
+        (
+            "common.sh",
+            "--rawfile crit <(printf '%s' \"$crit\")",
+            '--arg crit "$crit"',
+            '"$crit"',
+        ),
+        (
+            "file-tests.sh",
+            "--slurpfile humans <(printf '%s' \"$humans\")",
+            '--argjson humans "$humans"',
+            '"$humans"',
+        ),
+    ],
+)
+def test_putting_a_growing_argument_back_is_caught(
+    name: str, old: str, new: str, found: str
+) -> None:
+    # The check run on a copy of the script text with the old defect put back (the real
+    # script is never edited).
+    text = (SCRIPTS_DIR / name).read_text(encoding="utf-8")
+    assert old in text, (name, old)
+    assert growing_arguments(text.replace(old, new)) == [found]
+
+
+def test_short_values_and_files_are_not_growing_arguments() -> None:
+    text = (
+        'jq --arg id "$id" --argjson n "$num" --arg me "$ME" --slurpfile s "$F" x\n'
+        'jq --rawfile crit <(printf "%s" "$crit") --arg cap "$CAP_SENTENCE" x\n'
+    )
+    assert growing_arguments(text) == []

diff --git a/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/argv-audit.md b/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/argv-audit.md
new file mode 100644
index 000000000..95789920b
--- /dev/null
+++ b/.dev/tasks/to-do/TASK-WF-issueBody-20261216-215139/artifacts/argv-audit.md
@@ -0,0 +1,70 @@
+# Argument audit: values given to jq on the command line (Task 5)
+
+Linux refuses one command-line argument above 131,072 bytes ("Argument list too long"). This
+audit lists every `--arg` and `--argjson` use in the four scripts of
+`src/superclaude/skills/sc-release-testing-protocol/scripts/` (`common.sh`, `file-tests.sh`,
+`promote.sh`, `record.sh`), the size class of the value, and what was decided. It starts from
+`grep -n -- '--arg\|--argjson'` over that folder. Line numbers are those of the tree after
+Tasks 2 to 4.
+
+Size classes: **fixed** (a constant sentence), **short** (one login, id, sha, number, name or
+flag value: tens of bytes), **bounded** (a list with a hard upper size), **grows** (grows with the
+catalogue, the comments, the issues or the steps).
+
+| Script:line | Option and value | Size class | Decision |
+|---|---|---|---|
+| common.sh:245 | `--arg me "$ME"` | short (login) | kept |
+| common.sh:259 | `--arg me "$ME"` | short (login) | kept |
+| common.sh:269 | `--arg m "<!-- sc:release-testing row=$1 parent=$P -->"` | short (marker line) | kept |
+| common.sh:377 | `--arg id "$R_ID"` | short (row id) | kept |
+| common.sh:377 | `--arg check "$R_CHECK"` | short (one check name) | kept |
+| common.sh:377 | `--arg steps "$R_STEPS"` | short (a step file path) | kept |
+| common.sh:378 | `--arg covers "$R_COVERS"` | short (one catalogue cell) | kept |
+| common.sh:378 | `--arg paths "$R_PATHS"` | short (one catalogue cell) | kept |
+| common.sh:378 | `--arg safety "$R_SAFETY"` | short (yes or no) | kept |
+| common.sh:379 | `--arg cx`, `--arg prio`, `--arg runner`, `--arg tiers` | short (one word each) | kept |
+| common.sh:380 | `--arg tests "$R_TESTS"` | short (one list of test names) | kept |
+| common.sh:380 | `--rawfile crit <(printf '%s' "$crit")` | grows (the criteria text, one checkbox per step) | **moved to a file** (Task 4); was `--arg crit "$crit"` |
+| common.sh:380 | `--arg login "$login"`, `--arg human "$R_HUMAN"` | short (login, 0 or 1) | kept |
+| common.sh:401 | `--arg id "$id"` (the humans list goes in by stdin, `<<<"$humans"`) | short (row id) | kept |
+| file-tests.sh:280 | `--arg repo "$R"` | short (owner/name) | kept |
+| file-tests.sh:406 | `--arg repo "$R"` | short (owner/name) | kept |
+| file-tests.sh:409-410 | `--slurpfile rows <(printf '%s' "$rows")`, `--slurpfile humans <(printf '%s' "$humans")` | grows (the catalogue rows) and bounded (human ids) | **moved to files** (Task 4); were `--argjson rows`, `--argjson humans` |
+| file-tests.sh:410 | `--arg key "$key"` | short (a repository key) | kept |
+| file-tests.sh:613 | `--arg t "$want"` | short (an issue type name) | kept |
+| file-tests.sh:618 | `--arg l "$PARENT_LABEL"` | short (a label name) | kept |
+| file-tests.sh:738 | `--arg f "$1"` | short (a field name) | kept |
+| file-tests.sh:757 | `--arg me "$ME"` | short (login) | kept |
+| file-tests.sh:833 | `--argjson p "$P"` | short (an issue number) | kept |
+| file-tests.sh:866, 872, 894, 902 | `--argjson i "$i"` | short (an index) | kept |
+| file-tests.sh:893 | `--argjson n "$num"` | short (an issue number) | kept |
+| promote.sh:266 | `--argjson n "$PR"` | short (a PR number) | kept |
+| promote.sh:267 | `--argjson n "$PR"` | short (a PR number) | kept |
+| record.sh:277 | `--arg id "$ROW_ARG"` | short (row id) | kept |
+| record.sh:386 | `--arg me "$PARENT_AUTHOR"` | short (login) | kept |
+| record.sh:414 | `--arg id "$id"` | short (row id) | kept |
+| record.sh:421 | `--arg p "$P"` | short (an issue number) | kept |
+| record.sh:646 | `--arg h "$HEAD_SHA"` | short (40 hex) | kept |
+| record.sh:662 | `--slurpfile subs "$WORK/subs.json"`, `--arg p "$P"` | grows (all row issue bodies, 156,408 bytes in the first rehearsal), short | **moved to a file** (Task 2); was `--argjson subs "$SUBS"` |
+| record.sh:685 | `--arg id "$id"` | short (row id) | kept |
+| record.sh:743 | `--arg h "$HEAD_SHA"` | short (40 hex) | kept |
+| record.sh:824-825 | `--arg H "$HEAD_SHA"`, `--slurpfile rows`, `--slurpfile carry`, `--slurpfile w` | short, and three that grow (rows with parsed results, carry decisions, waivers) | **moved to files** (Task 3); were `--argjson rows`, `--argjson carry`, `--argjson w` |
+| record.sh:833 | `--arg P`, `--arg H`, `--arg V` | short (issue number, sha, version) | kept |
+| record.sh:833 | `--arg cap "$CAP_SENTENCE"` | fixed (one sentence) | kept |
+| record.sh:833 | `--arg warns "$WARNS"` | bounded: at most one WARN line of up to 500 short hashes (about 4 KB) plus one fixed line, from `git log -n 500` in `read_fixes` | kept (cannot reach 131,072 bytes) |
+| record.sh:857 | `--arg m "<!-- sc:release-testing record commit=$HEAD_SHA decision=$DECISION -->"` | short (marker line) | kept |
+
+## Other ways a large value could become an argument
+
+- `gh` calls: the scripts send every body with `--body-file` (`gh_comment` in `record.sh`,
+  `gh issue create --body-file` in `file-tests.sh`), never `--body "<text>"`. The one `--body`
+  in `promote.sh` (line 551) is inside a `printf` that prints a short command for the person
+  to run, not a `gh` call of the script.
+- The growing variables (`SUBS`, `ROWS_JSON`, `ROWSX`, `ROWSR`, `COMMENTS`, `CAND`, `CANDP`,
+  `NEWEST`, `EXISTING`, `FIXES`, `STEP_TEXT`, `F`) are only ever given to jq as standard input
+  (`<<<"$VAR"`), written to a file with `printf '%s'` (a shell builtin, no argument limit), or
+  tested with `[ -n "$VAR" ]` (also a builtin). A search for `"$VAR"` outside `<<<` finds only
+  those uses. `render_record "$F" ...` is a shell function call, not a program start.
+- Result: no value that grows is still an argument, so no row above says "grows" next to "kept".
+  The static test `test_no_growing_value_is_given_to_jq_as_an_argument` in
+  `tests/skills/test_release_testing_record.py` keeps it that way.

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
