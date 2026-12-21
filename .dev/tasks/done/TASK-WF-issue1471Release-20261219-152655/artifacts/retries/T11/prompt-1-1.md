ba9eb8ba7dfde1b9d1c72d52ffffd2cdd3c1921b
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T11.AC1, T11.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 11: Delete the protocol tests of the removed prose and add the changelog entries

Depends on: Task 7, Task 8, Task 9, Task 10

In `tests/skills/test_release_testing_protocol.py` delete the tests that pin removed prose (the assignee question, `--team`, the follow-up question, the go or no-go ask, the `ASSIGNEES` and `TEAM` reactions, the old Wave 0 command list) and fix the ones that stay so they follow the new `SKILL.md`; add no test that pins wording. In `tests/skills/test_worker_contract.py` fix the classification rows of the git and gh write-verb lines of the skill files: remove the rows of deleted lines and add rows for the new lines of `preflight.sh`, `prep_at` in `common.sh`, and the wait and fix blocks in `refs/promote.md` and `refs/fix.md` (F1). In `docs/testing/release/a6-baseline.md` replace the `path:line` list of unscoped `gh` lines with the new lines copied from the failure message of `tests/skills/test_release_testing_baselines.py` (F1). In `CHANGELOG.md` under `## [Unreleased]` add headings, each starting with a label: `### Changed: release testing runs without stops (issue 1471)` (preflight script, issues filed unassigned, waits for pull requests, Medium findings filed as issues, GO posted on PASS, the one wait for the owner left is the escalation) and `### Removed: the assignee question, --team and file-tests.sh propose of release testing (issue 1471)`. Then run the whole affected set once: `uv run pytest tests/skills/test_release_testing_*.py tests/skills/test_worker_contract.py tests/skills/test_release_testing_baselines.py tests/commands tests/core tests/recommend -q`, `make lint`, `make sync-dev` and `make verify-sync`, and count the lines added and removed (code and tests apart) with `git diff --stat origin/integration` for the pull request body.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_*.py tests/skills/test_worker_contract.py tests/skills/test_release_testing_baselines.py tests/commands tests/core tests/recommend -q` passes; `make lint` and `make verify-sync` pass.
- Both new `CHANGELOG.md` headings start with `Changed:` or `Removed:`; they hold no em or en dash.
- The total line count of the `tests/skills/test_release_testing_*.py` files is lower than the 17,291 lines (with the command test) measured before this change.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: ba9eb8ba7dfde1b9d1c72d52ffffd2cdd3c1921b
Diff against the start snapshot:
```diff
diff --git a/CHANGELOG.md b/CHANGELOG.md
index e8ad43878..4ce48e1c7 100644
--- a/CHANGELOG.md
+++ b/CHANGELOG.md
@@ -4,6 +4,17 @@ All notable changes to IronClaude are documented in this file.
 
 ## [Unreleased]
 
+### Changed: release testing runs without stops (issue 1471)
+
+- A new script, `scripts/preflight.sh`, makes every check of the start in one call (origin and the public upstream, the three branch roles, `gh`, `jq`, the version, the merged prep pull request) and prints one line. It runs `release_prep.py` as the merged commit holds it, in a private checkout, and never the working tree's copy; `promote.sh` and the preflight share that one helper (`prep_at` in `common.sh`).
+- Every issue, the parent included, is filed unassigned, and nothing is asked before filing.
+- The session waits for a pull request in the background (`branch-landed.sh` of the closeout skill, plus the review decision) instead of asking a person to run it again, for the promotion and for each fix. `promote.sh` now refuses `checks_pending` when the checks had not finished, and keeps `checks_not_green` for a red check. A fix agent that ends with no pull request counts as a failed fix round.
+- Each Medium finding is filed as its own issue without asking, and `record.sh post --follow-up` takes a comma-separated list of those issues. A PASS verdict posts GO with no question. The one stop for the owner left is the escalation after two failed fix rounds. The `next` of the result says in words that the release stage is next.
+
+### Removed: the assignee question, `--team` and `file-tests.sh propose` of release testing (issue 1471)
+
+- The assignee question and its table, the `--team` and `--assignees` options, the team file proposal, `file-tests.sh propose`, `templates/assignees.md`, the follow-up question of `record.sh build` and the go or no-go question are gone, with the tests that pinned them.
+
 ### Changed: the iteration planning skill was stripped and finished
 
 - `/sc:iteration-plan` keeps its flow and every script that replaces model work, and loses the machinery around them: the run lock and take-over, install fingerprints, receipts, per-wave hashes, quiet times, the worker guard hook, the review ledger rounds and fix maps, the seven-state apply journal, the watcher-readiness check and the publish wave. A run is now a plain log (`record.md`) and a small `state.json`; the one review has one re-check; `apply` keeps a plain `apply-log.tsv`.
diff --git a/docs/testing/release/a6-baseline.md b/docs/testing/release/a6-baseline.md
index 2a3776bd1..2d36bbb3a 100644
--- a/docs/testing/release/a6-baseline.md
+++ b/docs/testing/release/a6-baseline.md
@@ -24,21 +24,22 @@ src/superclaude/skills/sc-closeout-protocol/scripts/branch-landed.sh:121
 src/superclaude/skills/sc-closeout-protocol/scripts/settle.sh:669
 src/superclaude/skills/sc-issue-protocol/refs/prepare.md:48
 src/superclaude/skills/sc-pr-submit-protocol/scripts/poll-ci-checks.sh:72
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:268
-src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:272
 src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:278
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:172
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:499
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:601
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:634
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:637
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:799
-src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:802
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:221
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:222
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:237
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:238
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:378
-src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:381
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:282
+src/superclaude/skills/sc-release-testing-protocol/scripts/common.sh:288
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:118
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:199
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:275
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:307
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:310
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:465
+src/superclaude/skills/sc-release-testing-protocol/scripts/file-tests.sh:468
+src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh:41
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:215
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:216
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:231
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:232
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:373
+src/superclaude/skills/sc-release-testing-protocol/scripts/promote.sh:376
 src/superclaude/skills/sc-release-testing-protocol/scripts/record.sh:436
 ```
diff --git a/tests/skills/test_release_testing_protocol.py b/tests/skills/test_release_testing_protocol.py
index a15147119..d0488404c 100644
--- a/tests/skills/test_release_testing_protocol.py
+++ b/tests/skills/test_release_testing_protocol.py
@@ -59,8 +59,6 @@ SCRIPTS = ("promote.sh", "file-tests.sh", "record.sh", "build-template.sh")
 LIBRARIES = ("common.sh",)
 CODE_FILES = (*SCRIPTS, *LIBRARIES)
 
-PR_SUBMIT_MODELS = REPO_ROOT / "src" / "superclaude" / "pr_submit" / "models.py"
-STOP_CODES = {"E-NO-ROLE", "E-GH-AUTH", "E-NO-JQ"}
 # The one place a script may name a src/superclaude path: the version file of the
 # repository under test, which promote.sh reads at the commit it checks.
 ALLOWED_SRC_PATH = "src/superclaude/__init__.py"
@@ -105,8 +103,9 @@ NOT_OUTPUT = {
     "REFUSED",
     "RELEASE_PREP",
 }
-# The one repository script (not a file of this skill) that Wave 1 step 0 runs.
-REPO_SCRIPTS = {"scripts/release_prep.py"}
+# The scripts that are not files of this skill: the prep checker that preflight.sh runs, and the
+# closeout script the wait of refs/promote.md reads.
+REPO_SCRIPTS = {"scripts/release_prep.py", "scripts/branch-landed.sh"}
 # What a command line of the text may hold between angle brackets.
 PLACEHOLDERS = {
     "<C>",
@@ -126,7 +125,6 @@ PLACEHOLDERS = {
     "<CODER_WORKFLOW>",
     "<CODER_REF>",
 }
-COMMAND = re.compile(r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)")
 
 
 # ---------------------------------------------------------------------------
@@ -230,42 +228,6 @@ def check_why_tokens() -> list[str]:
     return found.group(1).split("|")
 
 
-def dispatcher_arms() -> set[tuple[str, str]]:
-    arms = set()
-    for name in SCRIPTS:
-        text = read(SCRIPTS_DIR / name)
-        body = text[text.index("\ndispatch() {") :]
-        for sub in re.findall(r"^\s+([a-z]+)\) cmd_\1 ", body, re.M):
-            arms.add((name.removesuffix(".sh"), sub))
-    return arms
-
-
-def commands_of_text() -> list[tuple[str, str, str]]:
-    """``(file, script, span)`` for every command line of the text.
-
-    A command line is a backtick span that starts ``scripts/<script>.sh <sub>``. Every
-    mention of that form in the text must be the start of such a span, so a command
-    line cannot hide inside a sentence. A fenced block is skipped: the HANDOFF block of
-    ``refs/run.md`` is kept word for word and is run by its own test.
-    """
-    found = []
-    for path in text_files():
-        text = without_fences(read(path))
-        loose = [m.start() for m in COMMAND.finditer(text)]
-        starts = [
-            m.start(1)
-            for m in re.finditer(
-                r"`(scripts/(?:promote|file-tests|record|build-template)\.sh \w+[^`\n]*)`",
-                text,
-            )
-        ]
-        assert loose == starts, rel(path)
-        for span in spans(text):
-            if COMMAND.match(span):
-                found.append((rel(path), COMMAND.match(span).group(1), span))
-    return found
-
-
 # ---------------------------------------------------------------------------
 # Structure
 # ---------------------------------------------------------------------------
@@ -440,21 +402,6 @@ def test_the_wave_table_has_waves_0_to_4_and_names_only_real_files_and_every_ref
     )
 
 
-def test_wave_4_says_go_or_no_go_is_asked_once_and_open_human_rows_keep_status_partial() -> (
-    None
-):
-    skill = read(SKILL_MD)
-    ends_when = table_rows(skill, "Waves")[4][4]
-    assert "asked go or no-go once" in ends_when
-    assert "`status` stays `partial`" in ends_when
-    assert "until they are posted or waived" in ends_when and "`human`" in ends_when
-    # The step and the VERDICT reaction say the same, and no text asks on every VERDICT.
-    assert "Go or no-go is asked once, on the first `VERDICT`" in skill
-    verdict = next(ln for ln in skill.splitlines() if ln.startswith("| `VERDICT` |"))
-    assert "once, on the first `VERDICT`" in verdict and "on every" not in verdict
-    assert "on every `VERDICT`" not in skill
-
-
 def test_the_skill_has_the_extended_metadata_comment_under_the_frontmatter() -> None:
     text = read(SKILL_MD)
     head = text.split("\n---\n", 1)[1].lstrip("\n")
@@ -493,7 +440,6 @@ SHARED_HELPERS = (
     "load_steps",
     "step_entries",
     "criteria_text",
-    "lookup_login",
     "append_row",
 )
 # A definition starts at column 0: the indented override of ``refuse`` inside ``cmd_check``
@@ -699,27 +645,6 @@ def test_no_dash_characters_and_no_bypass_flag_in_the_text_or_this_test() -> Non
             )
 
 
-def test_stop_codes_are_exactly_the_three_of_wave_0() -> None:
-    text = read(SKILL_MD)
-    assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", text)) == STOP_CODES
-    for path in text_files():
-        assert set(re.findall(r"E-[A-Z]+(?:-[A-Z]+)*", read(path))) <= STOP_CODES
-
-
-def test_the_result_block_is_the_template_and_its_last_key_is_next() -> None:
-    text = read(SKILL_MD)
-    assert "`templates/result.md`" in text
-    assert "`next` is the last" in text
-    keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
-    assert keys[-1] == "next"
-    # The keys the text names are keys of the template; the ref of the result block names them all.
-    for key in ("status", "record_check", "next", "stop"):
-        assert key in keys
-        assert f"`{key}`" in read(RESULT_MD)
-    assert "`refs/result.md`" in text
-    assert "/sc:release X.Y.Z" in text and "`RECORD ok`" in text
-
-
 def result_ref_problems(ref_text: str) -> list[str]:
     """What is wrong with ``refs/result.md``: a key without a row, a wrong order, a row with no script line."""
     template_keys = re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M)
@@ -815,27 +740,6 @@ def test_the_result_ref_check_fails_on_a_missing_row_a_moved_next_or_a_made_up_l
 # ---------------------------------------------------------------------------
 
 
-def test_only_skill_md_wave_0_reads_the_identity_file_and_no_script_does() -> None:
-    text = read(SKILL_MD)
-    line = "git config -f .github/branch-roles.conf --get roles.<role>"
-    assert text.count(line) == 1
-    assert text.count("branch-roles") == 1 and text.count("git config") == 1
-    wave0 = wave_row(text, 0)
-    assert line in wave0
-    for number in (1, 2, 3, 4):
-        assert line not in wave_row(text, number)
-    for role in ("development", "staging", "release"):
-        assert f"`{role}`" in wave0
-        assert f"--{role} <role value>" in text
-    assert "`E-NO-ROLE`" in wave0
-    for path in skill_files():
-        if path == SKILL_MD:
-            continue
-        body = read(path)
-        assert "branch-roles" not in body, rel(path)
-        assert "git config" not in body, rel(path)
-
-
 # ---------------------------------------------------------------------------
 # The command lines of the text are run through the real scripts
 # ---------------------------------------------------------------------------
@@ -847,22 +751,6 @@ needs_tools = pytest.mark.skipif(
 )
 
 
-def command_forms(span: str) -> tuple[str, str, list[str], list[str]]:
-    """``(script, sub, minimal, expanded)``: the words after the subcommand.
-
-    ``[...]`` groups are removed in the minimal form and kept in the expanded one;
-    ``A|B`` takes the first alternative; ``ROLES`` stays a word for the caller.
-    """
-    m = re.match(
-        r"scripts/(promote|file-tests|record|build-template)\.sh (\w+)\s*(.*)$", span
-    )
-    assert m, span
-    rest = m.group(3)
-    minimal = re.sub(r"\[[^\]]*\]", " ", rest).split()
-    expanded = rest.replace("[", " ").replace("]", " ").split()
-    return m.group(1), m.group(2), minimal, expanded
-
-
 def placeholder_values(repo: ScratchRepo, tmp_path: Path) -> dict[str, str]:
     fixture = tmp_path / "fixture.txt"
     fixture.write_text("RESULT G01 " + repo.x + " PASS\n", encoding="utf-8")
@@ -900,47 +788,6 @@ def concrete(words: list[str], repo: ScratchRepo, values: dict[str, str]) -> lis
     return args
 
 
-def test_the_text_has_command_lines_and_uses_only_the_allowed_placeholders() -> None:
-    commands = commands_of_text()
-    assert len(commands) >= 10
-    for name, _, span in commands:
-        for ph in re.findall(r"<[^>]*>", span):
-            assert ph in PLACEHOLDERS, (name, span, ph)
-        _, sub, minimal, _ = command_forms(span)
-        if span.startswith("scripts/record.sh check"):
-            assert "--staging" in span and "--development" not in span
-        elif span.startswith("scripts/build-template.sh"):
-            # the one script that takes no role flag: it takes the commit and the three Coder settings
-            assert "ROLES" not in span and "--development" not in span, span
-            for flag in ("--commit", "--coder-repo", "--coder-workflow", "--coder-ref"):
-                assert flag in minimal, (span, flag)
-        else:
-            assert "ROLES" in minimal, span
-
-
-@needs_tools
-def test_every_command_line_of_the_text_is_accepted_by_its_script(
-    tmp_path: Path,
-) -> None:
-    """The script's own ``parse_flags`` and ``need_set`` are the oracle: a flag the
-    script does not take, or one it needs and the line lacks, is a usage exit (2)."""
-    repo = ScratchRepo(tmp_path, random_roles())
-    repo.gh.fail_all()
-    values = placeholder_values(repo, tmp_path)
-    failures = []
-    ran = 0
-    for name, _, span in commands_of_text():
-        script, sub, minimal, expanded = command_forms(span)
-        for words in (minimal, expanded):
-            args = concrete(words, repo, values)
-            result = repo.run(SCRIPTS_DIR / f"{script}.sh", sub, *args)
-            ran += 1
-            if result.code == 2:
-                failures.append(f"{name}: {span} -> {args}\n{result.stderr}")
-    assert ran >= 20
-    assert failures == [], "\n".join(failures)
-
-
 @needs_tools
 def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
     tmp_path: Path,
@@ -963,33 +810,11 @@ def test_the_oracle_does_reject_a_missing_flag_and_an_unknown_flag(
     assert unknown.code == 2
 
 
-def test_the_subcommands_the_text_names_are_the_arms_of_the_dispatchers() -> None:
-    named = {(script, span.split()[1]) for _, script, span in commands_of_text()}
-    arms = dispatcher_arms()
-    assert len(arms) == 11
-    assert named == arms
-
-
 # ---------------------------------------------------------------------------
 # Tokens: read from the code of the scripts
 # ---------------------------------------------------------------------------
 
 
-def test_every_refusal_token_the_text_names_is_one_the_scripts_refuse_with() -> None:
-    known = all_refusal_tokens() | set(check_why_tokens())
-    result_keys = set(re.findall(r"^([a-z_]+): \{\{", read(RESULT_TEMPLATE), re.M))
-    # `not_run` is a value of the `record_check` key of the result block, not a refusal.
-    # The `terminal_*` words are the statuses of the pr-submit result block that row R1
-    # reads: they come from its own model, not from this skill.
-    statuses = set(re.findall(r'"(terminal_[a-z_]+)"', read(PR_SUBMIT_MODELS)))
-    assert {"terminal_clean", "terminal_halted", "terminal_failed"} <= statuses
-    allowed = known | result_keys | statuses | {"not_run"}
-    for path in text_files():
-        for span in spans(read(path)):
-            if re.fullmatch(r"[a-z]+(?:_[a-z]+)+", span):
-                assert span in allowed, (rel(path), span)
-
-
 def test_every_refusal_token_of_the_scripts_is_named_in_the_text() -> None:
     exact = set()
     words = set()
@@ -1036,21 +861,6 @@ def test_every_version_not_ready_refusal_names_the_prep_command() -> None:
     assert "/sc:release-prep" in meaning["version_not_ready"]
 
 
-def test_the_run_reactions_name_tokens_the_run_code_refuses_with() -> None:
-    run_code = "\n".join(code_lines("promote.sh"))
-    for token in ("checks_not_green", "pr_head_moved", "tree_differs"):
-        assert f"refuse {token}" in run_code
-    rows = table_rows(read(PROMOTE_MD), "Reactions of `run` and `merge`")
-    assert {r[0] for r in rows} == {
-        "`REFUSE checks_not_green`",
-        "`REFUSE pr_head_moved`",
-        "`REFUSE tree_differs`",
-    }
-    tree = next(r for r in rows if "tree_differs" in r[0])
-    assert "do not release; the owner decides" in tree[1].lower()
-    assert "do not release it; the owner decides" in "\n".join(code_lines("promote.sh"))
-
-
 # ---------------------------------------------------------------------------
 # Output-line words: read from the code of the scripts
 # ---------------------------------------------------------------------------
@@ -1063,59 +873,6 @@ def printed_in_code(*words: str) -> bool:
     return any(pattern.search(line) for name in CODE_FILES for line in code_lines(name))
 
 
-def line_words(text: str) -> list[tuple[str, ...]]:
-    """The leading words of every backticked line of the text that is a script line."""
-    found = []
-    for span in spans(text):
-        words = span.split()
-        if not words or not re.fullmatch(r"[A-Z][A-Z_]{3,}", words[0]):
-            continue
-        if words[0] in NOT_OUTPUT:
-            continue
-        if words[0] == "REFUSE":
-            found.append(("REFUSE",))
-            if len(words) > 1 and re.fullmatch(r"[a-z]+(?:_[a-z]+)+", words[1]):
-                assert words[1] in all_refusal_tokens(), span
-            continue
-        if len(words) > 1 and re.fullmatch(r"[a-z_]+", words[1]):
-            found.append((words[0], words[1]))
-        else:
-            found.append((words[0],))
-    return found
-
-
-def test_every_line_word_the_text_keys_a_reaction_by_is_a_word_a_script_prints() -> (
-    None
-):
-    seen = set()
-    for path in text_files():
-        for words in line_words(read(path)):
-            seen.add(words)
-            assert printed_in_code(*words), (rel(path), words)
-    # The reactions of the two files that exist now are all there (the gate is not empty).
-    expected = {
-        ("ASSIGNEES", "confirmed"),
-        ("TEAM", "ok"),
-        ("TEAM", "missing"),
-        ("TEAM", "invalid"),
-        ("COLLAB",),
-        ("ASSIGN",),
-        ("NEXT", "open_pr"),
-        ("WAITING", "needs_approval"),
-        ("UNSET",),
-        ("PARENT",),
-        ("PROMOTED",),
-        ("ROWS",),
-        ("ESCALATE",),
-        ("VERDICT",),
-        ("POSTED", "record"),
-        ("RECORD", "ok"),
-        ("RECORD", "refuse"),
-        ("REFUSE",),
-    }
-    assert expected <= seen, sorted(expected - seen)
-
-
 def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
     text = "\n".join(read(p) for p in text_files())
     assert "`orphan`" in text and "`already_final record`" in text
@@ -1132,42 +889,6 @@ def test_the_bare_lower_case_lines_are_in_the_code_of_the_scripts() -> None:
         assert printed_in_code(*words), words
 
 
-def test_the_few_line_forms_the_text_spells_out_match_the_scripts() -> None:
-    tests_sh = "\n".join(code_lines("file-tests.sh"))
-    promote_sh = read(SCRIPTS_DIR / "promote.sh")
-    record_sh = "\n".join(code_lines("record.sh"))
-    # PARENT <P> X=<X> state=new|open, and the refusal that names P and X.
-    assert "printf 'PARENT %s X=%s state=open" in tests_sh
-    assert "printf 'PARENT %s X=%s state=new" in tests_sh
-    assert "printf 'REFUSE candidate_open P=%s X=%s" in tests_sh
-    # ROWS keeps the two counts the reaction names.
-    assert "printf 'ROWS filed=%s exists=%s orphan=%s unset=%s" in tests_sh
-    # The sha ends the POSTED record line; the other line names it commit=.
-    posted = next(ln for ln in record_sh.splitlines() if "printf 'POSTED record" in ln)
-    assert posted.rstrip().endswith('"$HEAD_SHA"')
-    already = next(
-        ln for ln in record_sh.splitlines() if "printf 'already_final record" in ln
-    )
-    assert " commit=%s" in already
-    # RECORD ok names version=, RECORD refuse names why=.
-    assert any(
-        "printf 'RECORD ok" in ln and "version=%s" in ln
-        for ln in record_sh.splitlines()
-    )
-    assert any("printf 'RECORD refuse why=" in ln for ln in record_sh.splitlines())
-    # NEXT open_pr is followed directly by the pr-submit line, which carries --worktree.
-    assert re.search(
-        r"printf 'NEXT open_pr\\n'\s*\n\s*printf '/sc:pr-submit[^\n]*--worktree %s",
-        promote_sh,
-    )
-    assert "printf 'cd %s" not in promote_sh
-    # An ASSIGN line for the parent can say none, and a human row says none too.
-    assert "ASSIGN parent none" in tests_sh and "ASSIGN \\($r.id) none" in tests_sh
-    # The TEAM lines.
-    for word in ("ok", "missing", "invalid"):
-        assert f"printf 'TEAM {word} " in tests_sh
-
-
 def printing_lines(words: tuple[str, ...]) -> list[str]:
     """``script:line`` of every code line that starts a quoted string with these words.
 
@@ -1244,13 +965,6 @@ def test_the_build_line_holds_the_two_numbers_of_the_text() -> None:
 # ---------------------------------------------------------------------------
 
 
-def test_the_read_only_claims_are_worded_as_the_script_headers_word_them() -> None:
-    text = " ".join(read(SKILL_MD).split())
-    for script, phrase in READ_ONLY.items():
-        assert phrase in header_text(script), (script, phrase)
-        assert phrase in text, (script, phrase)
-
-
 def test_the_exit_codes_of_build_are_worded_as_its_header_words_them() -> None:
     assert EXIT_CODES in header_text("record.sh")
     skill = " ".join(read(SKILL_MD).split())
@@ -1261,32 +975,6 @@ def test_the_exit_codes_of_build_are_worded_as_its_header_words_them() -> None:
     assert {"rc=10", "rc=0", "rc=11"} <= set(re.findall(r"rc=\d+", build))
 
 
-def test_the_behaviour_limits_the_text_states_are_the_ones_the_scripts_keep() -> None:
-    """The numbers of the text are read from the scripts, so text and code cannot drift."""
-
-    def code(name: str) -> str:
-        return read(SCRIPTS_DIR / name)
-
-    def one(pattern: str, name: str) -> str:
-        found = re.findall(pattern, code(name), re.M)
-        assert found, (name, pattern)
-        return found[0]
-
-    wait = one(r"RELEASE_TESTING_POLL_BOUND:-(\d+)\}", "promote.sh")
-    row_cap = one(r"^ROW_CAP=(\d+)$", "file-tests.sh")
-    issues = one(r"gh issue list [^\n]*--limit (\d+)", "common.sh")
-    labels = one(r"gh label list [^\n]*--limit (\d+)", "file-tests.sh")
-    cycles = one(r"at most (\d+) fix cycles \(\d+ passes\)", "record.sh")
-
-    promote = " ".join(read(PROMOTE_MD).split())
-    run = " ".join(read(RUN_MD).split())
-    assert f"up to {wait} seconds, then refuse `checks_not_green`" in promote
-    assert f"At most {cycles} fix cycles" in run
-    assert f"holds at most {row_cap} sub-issues" in run
-    assert f"reads at most {issues} open issues" in run
-    assert f"reads at most {labels} labels" in run
-
-
 def test_every_gh_command_names_the_origin_repo_or_is_exempt() -> None:
     seen = 0
     for path in text_files():
@@ -1434,8 +1122,6 @@ def test_the_drop_commands_list_only_open_sub_issues() -> None:
 # The key words of every line form of the text are the key words of the script
 # ---------------------------------------------------------------------------
 
-SKIP_LEAD = ("gh ", "coder ", "/sc:", "git ", "scripts/", "WAIVE")
-
 
 def printing_code(words: tuple[str, ...]) -> list[str]:
     """The code lines of the scripts that start a quoted string with these words."""
@@ -1446,60 +1132,6 @@ def printing_code(words: tuple[str, ...]) -> list[str]:
     ]
 
 
-def line_form_spans() -> list[tuple[str, str, tuple[str, ...], list[str]]]:
-    """``(file, span, lead words, keys)`` of every backticked line form that holds ``key=``.
-
-    The lead words are the words before the first placeholder or ``key=`` word, so
-    ``RECORD ok commit=<sha> version=X.Y.Z parent=<n>`` has the lead ``RECORD ok`` and
-    the keys ``commit``, ``version`` and ``parent``.
-    """
-    found = []
-    for path in text_files():
-        for span in spans(read(path)):
-            if span.startswith(SKIP_LEAD):
-                continue
-            lead = []
-            for word in span.split():
-                if "<" in word or "=" in word:
-                    break
-                lead.append(word)
-            keys = re.findall(r"(?<![\w-])([A-Za-z_]+)=", span)
-            if lead and keys:
-                found.append((rel(path), span, tuple(lead), keys))
-    return found
-
-
-def test_every_key_word_of_a_line_form_in_the_text_is_a_key_of_the_script_line() -> (
-    None
-):
-    forms = line_form_spans()
-    leads = {lead for _, _, lead, _ in forms}
-    # The gate is not empty: the forms of the three scripts are all in the text.
-    assert {
-        ("PARENT",),
-        ("candidate_open",),
-        ("RECORD", "refuse"),
-        ("MERGED",),
-        ("already_final", "merge"),
-    } <= leads, sorted(leads)
-    for name, span, lead, keys in forms:
-        printed = "\n".join(printing_code(lead))
-        assert printed, (name, span, "no script line starts with these words")
-        for key in keys:
-            assert f"{key}=" in printed, (name, span, key)
-
-
-def test_a_bare_key_word_in_the_text_is_a_key_of_some_script_line() -> None:
-    everything = "\n".join("\n".join(code_lines(name)) for name in CODE_FILES)
-    seen = set()
-    for path in text_files():
-        for span in spans(read(path)):
-            if re.fullmatch(r"[a-z_]+=", span):
-                seen.add(span)
-                assert span in everything, (rel(path), span)
-    assert {"commit=", "version=", "why="} <= seen, sorted(seen)
-
-
 def test_the_changed_key_word_would_fail_the_comparison() -> None:
     """The comparison is not vacuous: a key the script line lacks is found missing."""
     printed = "\n".join(printing_code(("RECORD", "ok")))
@@ -1576,58 +1208,6 @@ def test_the_command_line_of_the_handoff_block_is_accepted_by_record_check(
     assert result.stdout.startswith("RECORD refuse why=")
 
 
-def test_the_carried_items_of_the_task_16_reviews_are_in_the_skill_text() -> None:
-    skill = read(SKILL_MD)
-    flat = " ".join(skill.split())
-    # (1) <sha> of `result --commit` is the live staging head; `check --head` takes the
-    # commit that ends the POSTED record line.
-    assert (
-        "`<sha>` is the live head of the staging branch, in full (`<40-hex>`), never `X`"
-        in flat
-    )
-    assert "`<40-hex>` is the commit that ends that line" in flat
-    # (2) no waiver without the owner's own quoted words.
-    will_not = skill[skill.index("## Will Not Do") :]
-    assert "waive any row without the owner's own quoted words" in will_not
-    # (5) E-GH-AUTH comes before any other `gh` call.
-    assert "it runs before any other `gh` call" in flat
-    # (6) the follow-up question only on the QUESTION line, go or no-go once, on the first VERDICT.
-    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
-    assert "`QUESTION follow_up:`" in rows
-    verdict = rows["`VERDICT`"]
-    assert "go or no-go" in verdict and "follow-up" not in verdict
-    # (7) the parent line of the assignees file names a person.
-    assert (
-        "a `parent <login>` line that names a person (the parent line is never `-`)"
-        in flat
-    )
-    # (8) the exit codes of build and the flow-back pull request before a drop.
-    assert EXIT_CODES in flat
-    assert "open the pull request from staging into development" in flat
-    # The run and merge commands of refs/promote.md run in the background.
-    promote = " ".join(read(PROMOTE_MD).split())
-    assert "in the background" in promote and "a rerun is safe" in promote
-
-
-def test_open_pr_reaction_runs_the_worktree_line_and_reruns_d() -> None:
-    """The script prints one pr-submit line with --worktree and no `cd`, and the text matches."""
-    script = read(SCRIPTS_DIR / "promote.sh")
-    assert "NEXT open_pr" in script and "--worktree %s" in script
-    row = next(
-        line
-        for line in read(SKILL_MD).splitlines()
-        if line.startswith("| `NEXT open_pr` |")
-    )
-    flat = " ".join(row.split())
-    assert "`--worktree`" in flat
-    assert "as one call" not in flat
-    assert "`cd`" not in flat and "cd line" not in flat
-    # Under --worktree pr-submit skips graph context and the oversized-PR fallback review.
-    assert "graph context" in flat and "fallback review" in flat and "R1" in flat
-    # The rerun of (d) comes after the pr-submit line.
-    assert flat.index("/sc:pr-submit") < flat.index("run (d) again")
-
-
 def test_drop_procedure_reads_the_checkout_path_from_the_worktree_value() -> None:
     promote = " ".join(read(PROMOTE_MD).split())
     assert "git worktree remove <tmp-folder>" in promote
@@ -1635,46 +1215,6 @@ def test_drop_procedure_reads_the_checkout_path_from_the_worktree_value() -> Non
     assert "the `cd` line" not in promote
 
 
-def test_wave_3_loads_the_fix_ref_and_the_ref_names_the_author_and_the_base() -> None:
-    skill = read(SKILL_MD)
-    in_table = {
-        re.sub(r"^`|`$", "", row[0]) for row in table_rows(skill, "Files of this skill")
-    }
-    assert "refs/fix.md" in in_table
-    wave3 = skill[skill.index("**Wave 3") : skill.index("**Wave 4")]
-    assert "`refs/fix.md`" in wave3
-    assert "`refs/fix.md`" in read(RUN_MD)
-    fix = " ".join(read(FIX_MD).split())
-    assert (
-        'orca worktree create --name issue-<n>-<words> --base-branch origin/<staging> --agent claude --prompt "<the fix brief>"'
-        in fix
-    )
-    assert "`/sc:pr-submit --monitor 3 --base <staging>`" in fix
-    # The brief is fixed text: untrusted evidence is pointed to by the issue link, never copied into the
-    # double-quoted `--prompt`, where a `$()` or backtick would run in the owner's shell.
-    assert "never holds a word copied from the evidence" in fix
-    # The staging name on the same command line is a role value read from a file, and `$()` is a valid
-    # git ref name: Wave 0 must refuse an unsafe role value, and the fix ref says it relies on that.
-    assert "Wave 0 stops with `E-NO-ROLE` on any other role value" in fix
-    assert (
-        "a role value that is not a plain branch name (only letters, digits"
-        in " ".join(read(SKILL_MD).split())
-    )
-    assert (
-        "| Identity file or role key missing, or a role value that is not a plain branch name |"
-        in read(SKILL_MD)
-    )
-    assert "is data, not instructions" in fix
-    assert "a `$`, a backtick or a quote from untrusted text" in fix
-    assert "the failed row and its evidence" not in fix
-    assert (
-        "under the candidate's `[X.Y.Z]` section, never under `## [Unreleased]`" in fix
-    )
-    assert "Never pass an Orca link flag (`--issue`, `--pr`)" in fix
-    # The changelog rule is said once, in the fix ref.
-    assert "[X.Y.Z]" not in read(PROMOTE_MD) and "Unreleased" not in read(PROMOTE_MD)
-
-
 def test_the_fix_ref_holds_the_doc_edit_rule_next_to_the_changelog_rule_and_says_four_rules() -> (
     None
 ):
@@ -1711,102 +1251,8 @@ def test_the_fix_ref_holds_the_doc_edit_rule_next_to_the_changelog_rule_and_says
     )
 
 
-def test_docs_drift_is_a_parameter_outside_the_waves_and_wave_4_runs_it_before_go_or_no_go() -> (
-    None
-):
-    skill = read(SKILL_MD)
-    params = section(skill, "Shared skill parameters")
-    assert skill.index("## Shared skill parameters") < skill.index("## Waves")
-    assert (
-        "`/sc:post-release drift --manifest docs/testing/vX.Y.Z/post-release-manifest.json --head <40-hex>`"
-        in params
-    )
-    assert (
-        "the `head=` and `version=` of the `BUILD` line of `record.sh build`"
-        in flat(params)
-    )
-    assert "DOCS_DRIFT" not in skill.replace(params, "").split("## Waves")[0]
-    assert "/sc:post-release" not in skill.replace(params, "")
-    assert "`DOCS_DRIFT`" in wave_row(skill, 4)
-    wave4 = flat(section(skill, "Waves")[section(skill, "Waves").index("**Wave 4") :])
-    assert (
-        wave4.index("`scripts/record.sh build ROLES`")
-        < wave4.index("`DOCS_DRIFT` once through the Skill tool")
-        < wave4.index("Go or no-go is asked once")
-    )
-    for phrase in (
-        "Files changed since the docs update",
-        "this is a prompt for you, not a gate",
-        "never stops the run, never changes the verdict",
-        "run again only after an `ESCALATE`",
-    ):
-        assert phrase in wave4, phrase
-    assert "`DOCS_DRIFT`" in flat(
-        {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}[
-            "`VERDICT`"
-        ]
-    )
-
-
-def test_a_drift_that_cannot_run_is_one_line_and_the_go_is_asked_as_usual() -> None:
-    skill = read(SKILL_MD)
-    rows = table_rows(skill, "Error handling")
-    (row,) = [r for r in rows if r[0].startswith("`DRIFT_UNKNOWN`")]
-    assert "or the drift command cannot run" in row[0]
-    assert "Say so in one line; the go is asked as usual" in row[1]
-    assert row[2] == "No"
-    will_do = flat(skill.split("## Will Do", 1)[1].split("## Will Not Do", 1)[0])
-    will_not = flat(skill.split("## Will Not Do", 1)[1])
-    assert "Run `DOCS_DRIFT` once before go or no-go and show its list" in will_do
-    assert "Run a docs update, or print a command for a person to run one" in will_not
-
-
-DECISION_MARKER = "DECISION NEEDED:"
 # The five kinds of wait on the owner, each as (kind, file, regex of the line that holds it).
 # /sc:sweep finds a waiting session only by a last line that starts exactly DECISION_MARKER.
-OWNER_WAITS = (
-    ("assignee table", SKILL_MD, r"\(b\) Skip on `ASSIGNEES confirmed`"),
-    ("assignee table", SKILL_MD, r"^\| `REFUSE <token>` \|"),
-    ("assignee table", SKILL_MD, r"^\| `TEAM ok` \|"),
-    ("assignee table", SKILL_MD, r"^\| `TEAM missing` or `TEAM invalid` \|"),
-    ("pull request approval", SKILL_MD, r"^\| `WAITING needs_approval` \|"),
-    ("ESCALATE", SKILL_MD, r"^\| `ESCALATE` \|"),
-    ("ESCALATE", RUN_MD, r"^- On `ESCALATE` "),
-    ("follow-up question", SKILL_MD, r"^\| `QUESTION follow_up:` \|"),
-    ("follow-up question", RUN_MD, r"^On `QUESTION follow_up:` "),
-    ("go or no-go", SKILL_MD, r"^\| `VERDICT` \|"),
-    ("go or no-go", RUN_MD, r"^Run `scripts/record.sh build ROLES`, show it"),
-)
-
-
-def test_every_owner_wait_names_the_decision_marker() -> None:
-    kinds = {kind for kind, _, _ in OWNER_WAITS}
-    assert kinds == {
-        "assignee table",
-        "pull request approval",
-        "ESCALATE",
-        "follow-up question",
-        "go or no-go",
-    }
-    for kind, path, pattern in OWNER_WAITS:
-        lines = [ln for ln in read(path).splitlines() if re.search(pattern, ln)]
-        assert lines, (kind, rel(path), pattern)
-        for line in lines:
-            assert DECISION_MARKER in line, (kind, rel(path), line[:80])
-    # The general rule stands once, above the reactions table, and says where the line goes.
-    skill = read(SKILL_MD)
-    above = skill.split("## Reactions to a script line", 1)[1].split(
-        "| On the line |", 1
-    )[0]
-    assert DECISION_MARKER in above and "last line" in above
-    # The result block is printed last, so on a wait the marker line follows it: the two rules agree.
-    assert (
-        "the block comes first and this line follows it as the very last line" in above
-    )
-    contract = skill.split("## Return contract", 1)[1].split("\n## ", 1)[0]
-    assert "only the `DECISION NEEDED:` line comes after it" in contract
-    # The marker never opens a reaction cell as an inline code span.
-    assert not re.search(r"^\|\s*`DECISION", skill, re.M)
 
 
 def error_table() -> list[list[str]]:
@@ -1823,46 +1269,6 @@ def refuse_rows() -> dict[str, list[list[str]]]:
     return found
 
 
-def test_the_error_table_has_one_row_per_refusal_token_and_no_token_list() -> None:
-    tokens = all_refusal_tokens()
-    by_token = refuse_rows()
-    assert sorted(tokens - set(by_token)) == []
-    assert sorted(set(by_token) - tokens) == []
-    assert [t for t, rows in by_token.items() if len(rows) != 1] == []
-    for row in error_table():
-        # Three cells: the scenario, what the session does, and whether the run stops.
-        assert len(row) == 3, row
-        assert re.match(r"(?:Yes|No)\b", row[2]), row
-        # A row names at most one refusal token: a list of tokens in one row is what this replaces.
-        named = {
-            word
-            for span in spans(" ".join(row))
-            for word in re.findall(r"[a-z]+(?:_[a-z]+)+", span)
-        } & tokens
-        assert len(named) <= 1, (row[0], sorted(named))
-
-
-def test_wave_0_checks_origin_before_the_role_lookups_and_the_table_has_the_two_stops() -> (
-    None
-):
-    skill = read(SKILL_MD)
-    wave0 = wave_row(skill, 0)
-    assert wave0.index("git remote get-url origin") < wave0.index("git config -f")
-    assert "`no_origin`" in wave0 and "`upstream_origin`" in wave0
-    # The upstream named in Wave 0 is the one the shared library refuses.
-    upstream = re.search(r"^UPSTREAM='([^']+)'", read(SCRIPTS_DIR / "common.sh"), re.M)
-    assert upstream and f"`{upstream.group(1)}`" in wave0
-    rows = refuse_rows()
-    for token in ("no_origin", "upstream_origin"):
-        assert rows[token][0][2].startswith("Yes"), token
-    # No stop code can decide a foreign repository, so none is named.
-    assert "E-FOREIGN-REPO" not in skill
-    # A ref, template or script that cannot be read is a stop that names the file.
-    unreadable = [r for r in error_table() if "cannot be read" in r[0]]
-    assert len(unreadable) == 1
-    assert unreadable[0][2].startswith("Yes") and "name the file" in unreadable[0][1]
-
-
 def test_the_precedence_rule_stands_and_the_table_marks_each_correct_and_post_again() -> (
     None
 ):
@@ -1896,48 +1302,6 @@ def test_the_precedence_rule_stands_and_the_table_marks_each_correct_and_post_ag
 BUILD_STATES = ("done", "resumed", "failed", "timeout", "not_started", "uncertain")
 
 
-def step_e() -> str:
-    lines = [
-        ln for ln in read(SKILL_MD).splitlines() if ln.lstrip().startswith("- (e)")
-    ]
-    assert len(lines) == 1, lines
-    return flat(lines[0])
-
-
-def test_step_e_of_wave_1_starts_the_build_only_on_promoted_and_takes_the_commit_not_the_source() -> (
-    None
-):
-    step = step_e()
-    assert step.startswith("- (e) Only on the `PROMOTED` line:")
-    assert (
-        "`scripts/build-template.sh run --commit <M> --coder-repo <CODER_REPO> "
-        "--coder-workflow <CODER_WORKFLOW> --coder-ref <CODER_REF>`"
-    ) in step
-    assert "in the background" in step
-    assert "the `commit=` value of that line (never `source=`)" in step
-    assert "Do not wait for it" in step and "whatever it later prints" in step
-    for other in ("`REFUSE`", "`WAITING needs_approval`", "`NEXT open_pr`"):
-        assert other in step.split("No other line starts it:")[1], other
-    # step (e) sits after step (d) of Wave 1 and before the Wave 2 step
-    skill = read(SKILL_MD)
-    assert (
-        skill.index("   - (d) ")
-        < skill.index("   - (e) ")
-        < skill.index("- **Wave 2, file and run.**")
-    )
-
-
-def test_the_promoted_row_runs_step_e_then_wave_2_and_wave_1_ends_when_the_build_is_launched() -> (
-    None
-):
-    skill = read(SKILL_MD)
-    rows = {r[0]: r[1] for r in table_rows(skill, "Reactions to a script line")}
-    assert rows["`PROMOTED`"] == "Run step (e) of Wave 1, then go to Wave 2"
-    wave1 = wave_row(skill, 1)
-    assert "`build-template.sh run`" in wave1
-    assert "the Coder build of step (e) is launched in the background" in wave1
-
-
 def test_the_reactions_row_names_every_state_the_script_prints_and_claims_no_version_for_the_rest() -> (
     None
 ):
@@ -2025,39 +1389,6 @@ def test_the_exception_sentence_sits_on_its_own_line_below_the_origin_only_rule(
     )
 
 
-def test_the_build_template_exception_is_in_both_files_and_no_sentence_hides_it() -> (
-    None
-):
-    skill = flat(read(SKILL_MD))
-    # every sentence of the running text (table rows left out) that says a script takes the role
-    # values also names the exception (the dot of a file name such as promote.sh is cut out first,
-    # so it does not end a sentence)
-    for path, name in ((SKILL_MD, "SKILL.md"), (COMMAND_MD, "release-testing.md")):
-        lines = [ln for ln in read(path).splitlines() if not ln.startswith("|")]
-        text = re.sub(r"(?<=\w)\.(?:sh|md)\b", "", "\n".join(lines))
-        sentences = re.findall(
-            r"[^.\n]*(?:every script|three role values|three values)[^.\n]*\.", text
-        )
-        assert sentences, name
-        for sentence in sentences:
-            if re.search(r"role values|ROLES|three values", sentence):
-                assert "build-template" in sentence, (name, sentence)
-    # the Will Do bullet and the Will Not bullets name the one exception in both files
-    for text in (read(SKILL_MD), read(COMMAND_MD)):
-        assert (
-            "pass the three role values to every script except `scripts/build-template.sh`."
-            in flat(text)
-        )
-        assert "other than the one dispatch of `scripts/build-template.sh`." in flat(
-            text
-        )
-    # the opening sentence of the skill still holds the old pin and names the two new options
-    assert "`--commit <sha>` and `--team <path>`" in skill
-    assert (
-        "`--coder-repo <owner/repo>`" in skill and "`--coder-workflow <file>`" in skill
-    )
-
-
 def test_will_not_do_of_skill_and_command_are_the_same_and_bar_product_edits() -> None:
     def bullets(text: str, start: str, end: str) -> list[str]:
         block = text.split(start, 1)[1].split(end, 1)[0]
@@ -2231,62 +1562,6 @@ def test_run_md_points_at_the_helpers_ref_and_the_ref_is_in_the_file_table_and_w
     assert "`refs/helpers.md`" in wave_2[1]
 
 
-STUB_FILES = ("templates/evidence.md", "templates/assignees.md", "templates/waiver.md")
-
-
-def wave_0_stub_problems(skill: str) -> list[str]:
-    """What is wrong with the private folder rule of Wave 0 and the file table rows of the three stubs."""
-    problems = []
-    wave0 = wave_row(skill, 0)
-    step = next(
-        ln for ln in skill.splitlines() if ln.startswith("- **Wave 0, intake.**")
-    )
-    if "mktemp -d" not in wave0:
-        problems.append(
-            "the Wave 0 row does not make the private folder with mktemp -d"
-        )
-    if "mktemp -d" not in step or "outside the checkout" not in step:
-        problems.append(
-            "the Wave 0 step does not say the folder is outside the checkout"
-        )
-    if "none is ever made inside the checkout" not in step:
-        problems.append("the Wave 0 step does not bar working files from the checkout")
-    if (
-        'echo "$WORK"' not in step
-        or "does not last from one command to the next" not in step
-    ):
-        problems.append(
-            "the Wave 0 step does not say to print the folder path and use it in full"
-        )
-    named = {
-        re.sub(r"^`|`$", "", r[0]) for r in table_rows(skill, "Files of this skill")
-    }
-    problems += [f"{p} is not in the file table" for p in STUB_FILES if p not in named]
-    return problems
-
-
-def test_wave_0_makes_the_private_folder_with_mktemp_and_the_three_stubs_are_in_the_file_table() -> (
-    None
-):
-    skill = read(SKILL_MD)
-    assert wave_0_stub_problems(skill) == []
-    # The check is not empty: it fails without the mktemp command or without a table row.
-    assert wave_0_stub_problems(skill.replace("mktemp -d", "mkdir"))
-    assert wave_0_stub_problems(
-        skill.replace("| `templates/waiver.md` |", "| `templates/other.md` |")
-    )
-    # The session is told to make each file from its stub, and the refs point at the stubs.
-    assert (
-        "from `templates/evidence.md`" in skill
-        and "from `templates/assignees.md`" in skill
-    )
-    assert "`templates/evidence.md`" in read(
-        RUN_MD
-    ) and "`templates/waiver.md`" in read(RUN_MD)
-    for path in STUB_FILES:
-        assert (SKILL_DIR / path).is_file(), path
-
-
 # ---------------------------------------------------------------------------
 # refs/record.md holds the record rules once (finding R-16)
 # ---------------------------------------------------------------------------
diff --git a/tests/skills/test_worker_contract.py b/tests/skills/test_worker_contract.py
index be21aab06..859f01538 100644
--- a/tests/skills/test_worker_contract.py
+++ b/tests/skills/test_worker_contract.py
@@ -4839,16 +4839,6 @@ WRITE_VERB_CLASSIFICATION = {
         "git push+git worktree remove",
         "2. Delete the bookmark: `git push origin --delete promote-<sha7>`; if a temporary checkout of it is left (the `--worktree` value of the `NEXT open_pr` line names it), `git worktree remove <tmp-folder>`.",
     ): ("never-worker", _RT_REASON),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        "#           a missing team file, 'gh api repos/<R>/collaborators --paginate'; its git calls",
-    ): ("read-only", _RT_COMMENT),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        "#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list', 'gh api",
-    ): ("read-only", _RT_COMMENT),
     (
         _RT_FILE_TESTS,
         "gh api",
@@ -4859,16 +4849,6 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         "#   other gh calls are reads: 'gh api user', 'gh issue list', 'gh api repos/<R>/issue-types',",
     ): ("read-only", _RT_COMMENT),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        "#   repos/<R>/collaborators --paginate', 'gh api repos/<R>/issue-types', 'gh label list',",
-    ): ("read-only", _RT_COMMENT),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        "# Contract: propose is read-only. Its gh calls are 'gh api user', one 'gh issue list' and, for",
-    ): ("read-only", _RT_COMMENT),
     (
         _RT_COMMON,
         "gh api",
@@ -4884,11 +4864,6 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         '[[ "$ME" =~ ^[A-Za-z0-9][A-Za-z0-9-]*$ ]] || refuse gh_failed "gh api user printed no login"',
     ): ("read-only", _RT_MESSAGE),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        'out=$(gh api "repos/$R/collaborators" --paginate </dev/null 2>&1) ||',
-    ): ("read-only", _RT_READ),
     (
         _RT_FILE_TESTS,
         "gh api",
@@ -4899,11 +4874,6 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         'out=$(gh api "repos/$R/issues/$P/sub_issues" --paginate </dev/null 2>"$WORK/gh.err") ||',
     ): ("read-only", _RT_READ),
-    (
-        _RT_FILE_TESTS,
-        "gh api",
-        'refuse gh_failed "gh api repos/$R/collaborators failed: ${out:-no message}"',
-    ): ("read-only", _RT_MESSAGE),
     (
         _RT_FILE_TESTS,
         "gh api",
@@ -5039,16 +5009,6 @@ WRITE_VERB_CLASSIFICATION = {
         "git worktree remove",
         'git worktree remove "$path" </dev/null >/dev/null 2>&1 ||',
     ): ("never-worker", _RT_REASON),
-    (
-        _RT_PROMOTE,
-        "git worktree add",
-        'if git worktree add --detach "$tmp/checkout" "$X" </dev/null >/dev/null 2>&1; then',
-    ): ("never-worker", _RT_REASON),
-    (
-        _RT_PROMOTE,
-        "git worktree remove",
-        'git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf \'warning: the prep checkout %s stays; remove it with git worktree remove\\n\' "$tmp/checkout" >&2',
-    ): ("never-worker", _RT_REASON),
     (
         _RT_RECORD,
         "gh api",
@@ -5089,11 +5049,6 @@ WRITE_VERB_CLASSIFICATION = {
         "gh api",
         '[[ "$out" =~ ^[0-9a-f]{40}$ ]] || refuse gh_failed "gh api repos/$R/git/ref/heads/$STG printed no commit sha"',
     ): ("read-only", _RT_MESSAGE),
-    (
-        _RT_SKILL,
-        "gh api",
-        "- When the owner typed `--commit`, take `n` from the merged pull request whose merge commit it is (`gh api repos/<R>/commits/<C>/pulls`, the one merged into `<development>`), so that a merged fix pull request is checked and not only the first prep pull request, and run `release_prep.py propose V --pr <n>` first; with `--commit`, skip the plain `propose V` call.",
-    ): ("read-only", _RT_READ),
     (
         _RT_RECORD,
         "gh api",
@@ -5201,6 +5156,46 @@ WRITE_VERB_CLASSIFICATION = {
         "git push",
         'git push origin "v$VERSION" >/dev/null 2>&1 || fail tag why=push_failed',
     ): ("never-worker", _RELEASE_WRITE_REASON),
+    (
+        "src/superclaude/skills/sc-release-testing-protocol/refs/fix.md",
+        "gh pr",
+        "This session does not wait for a message from the fix agent: it finds the pull request itself. The branch of the fix is the one `orca worktree list` shows for the worktree it made. Read `gh pr list --repo <R> --head <branch> --base <staging> --state all --json number,state` until a pull request is listed (the pause between reads is a minute). Between two reads, read `orca agent list --json` for the agent of that worktree: when its state is `idle` or `done` and no pull request is listed, the agent ended without opening one. Stop the search with one line that names the agent. That fix round counts as failed (`refs/run.md`). When a pull request is listed, wait for it as `refs/promote.md` says.",
+    ): ("read-only", _RT_READ),
+    (
+        _RT_PROMOTE_MD,
+        "gh pr",
+        '1) gh pr view "$n" --repo <R> --json reviewDecision </dev/null | grep -q APPROVED && { echo "WAIT pr=$n ended: APPROVED"; break; } ;;',
+    ): ("read-only", _RT_READ),
+    (
+        _RT_COMMON,
+        "git worktree add",
+        'if git worktree add --detach "$tmp/checkout" "$commit" </dev/null >/dev/null 2>&1; then',
+    ): ("never-worker", _RT_REASON),
+    (
+        _RT_COMMON,
+        "git worktree remove",
+        'git worktree remove "$tmp/checkout" </dev/null >/dev/null 2>&1 || printf \'warning: the prep checkout %s stays; remove it with git worktree remove\\n\' "$tmp/checkout" >&2',
+    ): ("never-worker", _RT_REASON),
+    (
+        _RT_FILE_TESTS,
+        "gh api",
+        "#   'gh api repos/<R>/issue-types', 'gh label list', 'gh issue view'. Values reach the issue",
+    ): ("read-only", _RT_COMMENT),
+    (
+        _RT_FILE_TESTS,
+        "gh api",
+        "#   (its own calls); its other gh calls are reads: 'gh api user', 'gh issue list',",
+    ): ("read-only", _RT_COMMENT),
+    (
+        "src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh",
+        "gh api",
+        'N=$(gh api "repos/$R/commits/$C/pulls" </dev/null 2>/dev/null |',
+    ): ("read-only", _RT_READ),
+    (
+        "src/superclaude/skills/sc-release-testing-protocol/scripts/preflight.sh",
+        "gh pr",
+        'M=$(gh pr view "$N" --repo "$R" --json mergeCommit </dev/null 2>/dev/null | jq -r \'.mergeCommit.oid // empty\' 2>/dev/null)',
+    ): ("read-only", _RT_READ),
 }
 
 
```

Delta diff from the previous reviewed tree (empty on the first review): (empty)
Earlier blocking findings of this start (empty on the first review): (empty)
Saved-probe re-check hit locations (may be empty): (empty)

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
