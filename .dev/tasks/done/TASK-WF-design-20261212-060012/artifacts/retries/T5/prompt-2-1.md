7bf370f76e98290f405139900ff2a7a2ceeaf465
Review one task for spec compliance.

Task brief: ## Task 5: Add tests for check and the cross-cutting rules of the script

Depends on: Task 3, Task 4

In `tests/release_prep/test_check.py` and `tests/release_prep/test_script_rules.py` (new files, same loader and stub as Task 4), pin: one passing and one failing case per `check` leg (eight legs of Task 3) with the stub returning fake file text; `check --pr` runs every leg on the merge commit and prints the sha only on a pass; the `CHECK_FAILED` line after a merge carries the fix-PR `next:` text; the last line has the fixed shape for every word (one parametrised test over `PROPOSED`, `PREP_IN_PROGRESS`, `PREP_PR_OPEN`, `PREP_PR_MERGED`, `CHECKED_OK`, `PREP_MERGED`, `REFUSED`, `CHECK_FAILED` with the exit codes of Task 1); a Python 3.10 test (`ast.parse(source, feature_version=(3, 10))` succeeds and the source has no `tomllib` import); a no-branch-name test (the script text holds none of `integration` and `master` as a whole word (F2); the role words and `main` are allowed); a read-only test (the source holds no `git` verb outside fetch, show, ls-remote, ls-tree, cat-file, merge-base, rev-parse, log, status, diff, config, remote and no `gh` verb outside `pr list` and `pr view`, and every `gh` call carries `--repo`). Add one fixture test that feeds a prep tree to a copy of the three conditions of release-testing's `check` line 4 (version files agree, the newest changelog section is X, `[Unreleased]` is empty), written inline in the test; the real line-4 test joins when `promote.sh` exists.

Acceptance criteria (ids added by the orchestrator):
T5.AC1: `uv run pytest tests/release_prep -v` passes, about 25 tests in all across the three test files.
T5.AC2: Each leg test fails when the leg's rule is removed from the script (checked by the test asserting the leg name in the printed `CHECK` line for a bad input).
T5.AC3: The no-branch-name test and the read-only test fail if a literal `master` or `git push` is added to `scripts/release_prep.py`.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 7bf370f76e98290f405139900ff2a7a2ceeaf465
Diff against the start snapshot: === new untracked file: tests/release_prep/test_check.py (full contents) ===
     1	"""check: the eight legs, the merge-commit read and the PREP_MERGED line."""
     2	
     3	import pytest
     4	
     5	from tests.release_prep.conftest import DEV, SHA, rp
     6	
     7	GOOD = {
     8	    "pyproject.toml": 'version = "6.2.0"\n',
     9	    "src/superclaude/__init__.py": '__version__ = "6.2.0"\n',
    10	    "CHANGELOG.md": (
    11	        "# Changelog\n\n## [Unreleased]\n\n## [6.2.0] - 2026-12-12\n### New\n- kept entry\n"
    12	        "- [Release notes](docs/releases/v6.2.0.md)\n\n## [6.1.0] - 2026-11-01\n- old\n"
    13	    ),
    14	    "src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0", "v6.1.0",)\n',
    15	    "docs/releases/v6.2.0.md": "# 6.2.0\nGood notes\n",
    16	}
    17	BASE = "## [Unreleased]\n### New\n- kept entry\n\n## [6.1.0] - 2026-11-01\n- old\n"
    18	LEGS = (
    19	    "version_format",
    20	    "version_files",
    21	    "unreleased_empty",
    22	    "section_ok",
    23	    "entries_kept",
    24	    "tag_absent",
    25	    "source_tags",
    26	    "notes",
    27	)
    28	
    29	
    30	def prep(world, base=BASE, **over):
    31	    """A prepared tree: the working tree and the merge commit hold the same files."""
    32	    files = {**GOOD, **over}
    33	    files = {path: text for path, text in files.items() if text is not None}
    34	    world.working = dict(files)
    35	    world.at_ref[SHA] = dict(files)
    36	    world.at_ref[f"origin/{DEV}"] = {"CHANGELOG.md": base}
    37	    world.at_ref[f"{SHA}^1"] = {"CHANGELOG.md": base}
    38	    world.pr(7, "6.2.0", "MERGED")
    39	
    40	
    41	def _newer_tag(w):
    42	    w.tag_text += "d\trefs/tags/v6.3.0\n"
    43	
    44	
    45	def _tag_taken(w):
    46	    w.tag_text += "d\trefs/tags/v6.2.0\n"
    47	
    48	
    49	# leg -> (a mutation that makes it the first failing leg, files to override, base)
    50	BREAKS = {
    51	    "version_format": (_newer_tag, {}, BASE),
    52	    "version_files": (None, {"pyproject.toml": 'version = "6.1.0"\n'}, BASE),
    53	    "unreleased_empty": (
    54	        None,
    55	        {
    56	            "CHANGELOG.md": GOOD["CHANGELOG.md"].replace(
    57	                "[Unreleased]\n", "[Unreleased]\n- stray\n"
    58	            )
    59	        },
    60	        BASE,
    61	    ),
    62	    "section_ok": (
    63	        None,
    64	        {"CHANGELOG.md": "## [Unreleased]\n\n## [6.2.0] - x\n\n## [6.1.0]\n- old\n"},
    65	        BASE,
    66	    ),
    67	    "entries_kept": (
    68	        None,
    69	        {},
    70	        BASE.replace("- kept entry\n", "- kept entry\n- lost entry\n"),
    71	    ),
    72	    "tag_absent": (_tag_taken, {}, BASE),
    73	    "source_tags": (
    74	        None,
    75	        {"src/superclaude/cli/install_retired_data.py": 'SOURCE_TAGS = ("v5.0.0",)\n'},
    76	        BASE,
    77	    ),
    78	    "notes": (None, {"docs/releases/v6.2.0.md": "# X.Y.Z\nDate YYYY-MM-DD\n"}, BASE),
    79	}
    80	
    81	
    82	def _legs_in(out):
    83	    return {
    84	        line.split()[1]: line.split()[2]
    85	        for line in out.splitlines()
    86	        if line.startswith("CHECK ")
    87	    }
    88	
    89	
    90	def test_the_table_covers_all_eight_legs():
    91	    assert tuple(BREAKS) == LEGS and [name for name, _ in rp.LEGS] == list(LEGS)
    92	
    93	
    94	def test_a_prepared_tree_passes_every_leg(world, call):
    95	    prep(world)
    96	    code, last, out = call("check", "6.2.0")
    97	    assert code == 0 and last.startswith(
    98	        "RELEASE_PREP CHECKED_OK version=6.2.0 base=" + DEV
    99	    )
   100	    assert _legs_in(out) == {name: "pass" for name in LEGS}
   101	
   102	
   103	@pytest.mark.parametrize("leg", LEGS)
   104	def test_each_leg_can_be_the_first_failing_leg(leg, world, call):
   105	    mutate, over, base = BREAKS[leg]
   106	    prep(world, base=base, **over)
   107	    if mutate:
   108	        mutate(world)
   109	    code, last, out = call("check", "6.2.0")
   110	    assert code == 1
   111	    assert f"CHECK {leg} fail" in out
   112	    assert last.startswith("RELEASE_PREP CHECK_FAILED ") and f" leg={leg} " in last
   113	    earlier = LEGS[: LEGS.index(leg)]
   114	    assert all(_legs_in(out)[name] == "pass" for name in earlier)
   115	
   116	
   117	def test_a_missing_file_fails_its_leg_and_never_passes_silently(world, call):
   118	    prep(world, **{"docs/releases/v6.2.0.md": None})
   119	    assert (
   120	        "CHECK notes fail docs/releases/v6.2.0.md is missing"
   121	        in call("check", "6.2.0")[2]
   122	    )
   123	
   124	
   125	def test_a_failed_tag_listing_fails_the_tag_legs(world, call):
   126	    prep(world)
   127	    world.tag_text = None
   128	    out = call("check", "6.2.0")[2]
   129	    assert "CHECK version_format fail" in out and "CHECK tag_absent fail" in out
   130	
   131	
   132	def test_the_notes_leg_prints_the_matching_lines(world, call):
   133	    prep(world, **{"docs/releases/v6.2.0.md": "# 6.2.0\nDate YYYY-MM-DD here\nfine\n"})
   134	    assert (
   135	        "docs/releases/v6.2.0.md:2: Date YYYY-MM-DD here" in call("check", "6.2.0")[2]
   136	    )
   137	
   138	
   139	def test_pr_runs_every_leg_on_the_merge_commit_and_prints_the_sha_on_a_pass(
   140	    world, call, monkeypatch
   141	):
   142	    prep(world)
   143	    monkeypatch.setattr(
   144	        rp, "_read", lambda path: pytest.fail("the working tree was read")
   145	    )
   146	    code, last, out = call("check", "6.2.0", "--pr", "7")
   147	    assert code == 0
   148	    assert last == (
   149	        f"RELEASE_PREP PREP_MERGED version=6.2.0 base={DEV} pr=7 commit={SHA} "
   150	        f"next: /sc:release-testing --commit {SHA}"
   151	    )
   152	    assert _legs_in(out) == {name: "pass" for name in LEGS}
   153	    assert [
   154	        c
   155	        for c in world.calls
   156	        if c[:2] == ["git", "show"] and c[2].startswith(SHA + ":")
   157	    ]
   158	
   159	
   160	def test_pr_reads_the_merge_commit_not_the_working_tree(world, call):
   161	    prep(world)
   162	    world.working = {}  # a working tree that would fail every leg
   163	    code, last, _ = call("check", "6.2.0", "--pr", "7")
   164	    assert code == 0 and "PREP_MERGED" in last
   165	
   166	
   167	def test_a_failing_pr_run_carries_the_fix_pr_text_and_no_sha(world, call):
   168	    prep(world, **{"docs/releases/v6.2.0.md": "# X.Y.Z\n"})
   169	    code, last, out = call("check", "6.2.0", "--pr", "7")
   170	    assert code == 1 and " leg=notes " in last
   171	    assert "fix on a fresh branch from the development tip" in last
   172	    assert "/sc:pr-submit --monitor 3" in last and "--pr <the fix PR number>" in last
   173	    assert SHA not in out and "commit=" not in last
   174	
   175	
   176	def test_an_open_pr_is_refused_by_check(world, call):
   177	    prep(world)
   178	    world.prs[0]["state"] = "OPEN"
   179	    code, last, _ = call("check", "6.2.0", "--pr", "7")
   180	    assert code == 1 and "token=open_prep_pr" in last
   181	
   182	
   183	def test_a_pr_closed_without_a_merge_is_refused(world, call):
   184	    prep(world)
   185	    world.prs[0].update(state="CLOSED", mergeCommit=None)
   186	    code, last, _ = call("check", "6.2.0", "--pr", "7")
   187	    assert code == 1 and "REFUSED" in last
   188	
   189	
   190	def test_check_accepts_base_or_pr_but_not_both(world):
   191	    with pytest.raises(SystemExit) as stop:
   192	        rp.main(["check", "6.2.0", "--base", "x", "--pr", "7"])
   193	    assert stop.value.code == 2
   194	
   195	
   196	def test_the_prep_tree_meets_the_three_conditions_of_the_release_testing_line_4(world):
   197	    """A copy of the three conditions of release-testing's check line 4, written inline;
   198	    the real line-4 test joins when promote.sh exists."""
   199	
   200	    def line_4(files, version):
   201	        init = rp.re.search(
   202	            r'__version__\s*=\s*"([^"]+)"', files["src/superclaude/__init__.py"]
   203	        )
   204	        proj = rp._PYPROJECT_VERSION.search(files["pyproject.toml"])
   205	        top = rp._HEADING_VERSION.search(files["CHANGELOG.md"])
   206	        unreleased = [
   207	            x for x in rp._section(files["CHANGELOG.md"], "Unreleased") if x.strip()
   208	        ]
   209	        return (
   210	            init.group(1) == proj.group(1) == top.group(1) == version and not unreleased
   211	        )
   212	
   213	    assert line_4(GOOD, "6.2.0")
   214	    assert not line_4({**GOOD, "pyproject.toml": 'version = "6.1.0"\n'}, "6.2.0")
   215	    assert not line_4(
   216	        {
   217	            **GOOD,
   218	            "CHANGELOG.md": GOOD["CHANGELOG.md"].replace(
   219	                "[Unreleased]\n", "[Unreleased]\n- x\n"
   220	            ),
   221	        },
   222	        "6.2.0",
   223	    )
=== new untracked file: tests/release_prep/test_script_rules.py (full contents) ===
     1	"""Rules that hold for the whole script: last-line shape, Python 3.10, read-only, no branch names."""
     2	
     3	import ast
     4	import re
     5	
     6	import pytest
     7	
     8	from tests.release_prep.conftest import DEV, SCRIPT, rp
     9	from tests.release_prep.test_check import prep
    10	
    11	SOURCE = SCRIPT.read_text(encoding="utf-8")
    12	TREE = ast.parse(SOURCE, feature_version=(3, 10))
    13	WORDS = {
    14	    "PROPOSED": 0,
    15	    "PREP_IN_PROGRESS": 0,
    16	    "PREP_PR_OPEN": 0,
    17	    "PREP_PR_MERGED": 0,
    18	    "CHECKED_OK": 0,
    19	    "PREP_MERGED": 0,
    20	    "REFUSED": 1,
    21	    "CHECK_FAILED": 1,
    22	}
    23	SHAPE = re.compile(
    24	    r"^RELEASE_PREP (?P<word>[A-Z_]+)"
    25	    r"(?: version=[0-9]+\.[0-9]+\.[0-9]+)?(?: base=\S+)?(?: pr=[0-9]+)?(?: commit=[0-9a-f]{40})?"
    26	    r"(?: (?:token|leg)=[a-z_]+)? next: \S.*$"
    27	)
    28	
    29	
    30	def _proposed(w):
    31	    return ["propose", "6.2.0"]
    32	
    33	
    34	def _in_progress(w):
    35	    w.working["pyproject.toml"] = 'version = "6.2.0"\n'
    36	    return ["propose", "6.2.0"]
    37	
    38	
    39	def _pr_open(w):
    40	    w.pr(6, "6.2.0", "OPEN")
    41	    return ["propose", "6.2.0"]
    42	
    43	
    44	def _pr_merged(w):
    45	    w.pr(5, "6.2.0", "MERGED")
    46	    return ["propose", "6.2.0"]
    47	
    48	
    49	def _checked_ok(w):
    50	    prep(w)
    51	    return ["check", "6.2.0"]
    52	
    53	
    54	def _prep_merged(w):
    55	    prep(w)
    56	    return ["check", "6.2.0", "--pr", "7"]
    57	
    58	
    59	def _refused(w):
    60	    return ["propose", "v6.2.0"]
    61	
    62	
    63	def _check_failed(w):
    64	    prep(w, **{"pyproject.toml": 'version = "6.1.0"\n'})
    65	    return ["check", "6.2.0"]
    66	
    67	
    68	SCENARIOS = {
    69	    "PROPOSED": _proposed,
    70	    "PREP_IN_PROGRESS": _in_progress,
    71	    "PREP_PR_OPEN": _pr_open,
    72	    "PREP_PR_MERGED": _pr_merged,
    73	    "CHECKED_OK": _checked_ok,
    74	    "PREP_MERGED": _prep_merged,
    75	    "REFUSED": _refused,
    76	    "CHECK_FAILED": _check_failed,
    77	}
    78	
    79	
    80	def test_every_word_has_a_scenario():
    81	    assert set(SCENARIOS) == set(WORDS)
    82	
    83	
    84	@pytest.mark.parametrize("word", sorted(WORDS))
    85	def test_the_last_line_has_the_fixed_shape_and_the_exit_code_of_its_word(
    86	    word, world, call
    87	):
    88	    argv = SCENARIOS[word](world)
    89	    code, last, out = call(*argv)
    90	    found = SHAPE.match(last)
    91	    assert found, last
    92	    assert found.group("word") == word
    93	    assert code == WORDS[word]
    94	    assert (
    95	        out.strip().splitlines()[-1] == last
    96	    )  # nothing is printed after the result line
    97	
    98	
    99	def test_base_is_the_development_branch_read_at_run_time(world, call):
   100	    assert f" base={DEV} " in call("propose", "6.2.0")[1]
   101	
   102	
   103	def test_the_script_parses_as_python_3_10_and_imports_no_tomllib():
   104	    imported = {
   105	        alias.name.split(".")[0]
   106	        for node in ast.walk(TREE)
   107	        if isinstance(node, (ast.Import, ast.ImportFrom))
   108	        for alias in (
   109	            node.names
   110	            if isinstance(node, ast.Import)
   111	            else [ast.alias(node.module or "")]
   112	        )
   113	    }
   114	    assert "tomllib" not in imported and "tomli" not in imported
   115	    assert imported <= {"argparse", "json", "re", "subprocess", "sys", "__future__"}
   116	
   117	
   118	def test_the_script_types_no_concrete_branch_name():
   119	    # the role words (development, staging, release) and the function name main are allowed
   120	    for name in ("integration", "master"):
   121	        assert not re.search(rf"\b{name}\b", SOURCE), name
   122	
   123	
   124	def _lists_starting_with(first):
   125	    return [
   126	        node
   127	        for node in ast.walk(TREE)
   128	        if isinstance(node, ast.List)
   129	        and node.elts
   130	        and isinstance(node.elts[0], ast.Constant)
   131	        and node.elts[0].value == first
   132	    ]
   133	
   134	
   135	def test_the_source_holds_only_read_verbs():
   136	    reads = {
   137	        "fetch",
   138	        "show",
   139	        "ls-remote",
   140	        "ls-tree",
   141	        "cat-file",
   142	        "merge-base",
   143	        "rev-parse",
   144	        "log",
   145	        "status",
   146	        "diff",
   147	        "config",
   148	        "remote",
   149	    }
   150	    git = _lists_starting_with("git")
   151	    assert git
   152	    for node in git:
   153	        assert node.elts[1].value in reads, node.elts[1].value
   154	    for node in _lists_starting_with("gh"):
   155	        consts = [e.value for e in node.elts if isinstance(e, ast.Constant)]
   156	        assert consts[:2] == ["gh", "pr"] and "--repo" in consts
   157	    subs = {
   158	        call.args[0].value
   159	        for call in ast.walk(TREE)
   160	        if isinstance(call, ast.Call)
   161	        and getattr(call.func, "id", "") == "_gh_json"
   162	        and isinstance(call.args[0], ast.Constant)
   163	    }
   164	    assert subs == {"view", "list"}
   165	
   166	
   167	WRITE_VERB_TEXT = re.compile(
   168	    r"\bgit\s+(?:-C\s+\S+\s+)?(?:push|commit|add|merge|rebase|reset|checkout|clean|stash|tag|"
   169	    r"branch|rm|mv|apply|cherry-pick|restore|switch|pull|init|clone|update-ref|worktree)\b"
   170	    r"|\bgh\s+(?:api|issue|release|repo)\b"
   171	    r"|\bgh\s+pr\s+(?:create|merge|close|edit|comment|review|ready|reopen)\b"
   172	)
   173	
   174	
   175	def test_the_source_text_names_no_write_verb_not_even_in_a_comment_or_a_string():
   176	    assert not WRITE_VERB_TEXT.search(SOURCE), WRITE_VERB_TEXT.search(SOURCE)
   177	
   178	
   179	@pytest.mark.parametrize(
   180	    "line",
   181	    [
   182	        "# git push origin",
   183	        'PUSH = "git push origin"',
   184	        "# git -C x commit -m y",
   185	        "# gh pr merge 5",
   186	        "# gh api -X POST x",
   187	    ],
   188	)
   189	def test_the_text_scan_catches_a_write_verb_written_as_text(line):
   190	    assert WRITE_VERB_TEXT.search(SOURCE + "\n" + line)
   191	
   192	
   193	def test_git_and_gh_run_in_exactly_one_place():
   194	    runs = [
   195	        n
   196	        for n in ast.walk(TREE)
   197	        if isinstance(n, ast.Call)
   198	        and getattr(n.func, "attr", "") in ("run", "Popen", "check_output")
   199	    ]
   200	    assert len(runs) == 1
   201	    opens = [
   202	        n
   203	        for n in ast.walk(TREE)
   204	        if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "open"
   205	    ]
   206	    for node in opens:  # the one reader opens a file for reading only
   207	        assert len(node.args) == 1 and "mode" not in {k.arg for k in node.keywords}
   208	
   209	
   210	def test_the_runner_refuses_a_write_verb_and_a_gh_call_without_repo():
   211	    for argv in (
   212	        ["git", "push", "origin"],
   213	        ["git", "commit", "-m", "x"],
   214	        ["git", "config", "user.name", "x"],
   215	        ["git", "remote", "add", "x", "y"],
   216	        ["gh", "pr", "create", "--repo", "a/b"],
   217	        ["gh", "pr", "view", "5"],
   218	    ):
   219	        with pytest.raises(ValueError):
   220	            rp._run(
   221	                argv
   222	            )  # the real runner, no stub: it refuses before it runs anything
   223	
   224	
   225	def test_the_script_writes_no_file(world, call, tmp_path, monkeypatch):
   226	    monkeypatch.chdir(tmp_path)
   227	    prep(world)
   228	    call("check", "6.2.0")
   229	    call("propose", "6.2.0")
   230	    assert list(tmp_path.iterdir()) == []

Delta diff from the previous reviewed tree (empty on the first review): diff --git aa/tests/release_prep/test_script_rules.py b/b/tests/release_prep/test_script_rules.py
index c6d88bebf..239940153 100644
--- aa/b/tests/release_prep/test_script_rules.py
+++ b/b/tests/release_prep/test_script_rules.py
@@ -164,6 +164,32 @@ def test_the_source_holds_only_read_verbs():
     assert subs == {"view", "list"}
 
 
+WRITE_VERB_TEXT = re.compile(
+    r"\bgit\s+(?:-C\s+\S+\s+)?(?:push|commit|add|merge|rebase|reset|checkout|clean|stash|tag|"
+    r"branch|rm|mv|apply|cherry-pick|restore|switch|pull|init|clone|update-ref|worktree)\b"
+    r"|\bgh\s+(?:api|issue|release|repo)\b"
+    r"|\bgh\s+pr\s+(?:create|merge|close|edit|comment|review|ready|reopen)\b"
+)
+
+
+def test_the_source_text_names_no_write_verb_not_even_in_a_comment_or_a_string():
+    assert not WRITE_VERB_TEXT.search(SOURCE), WRITE_VERB_TEXT.search(SOURCE)
+
+
+@pytest.mark.parametrize(
+    "line",
+    [
+        "# git push origin",
+        'PUSH = "git push origin"',
+        "# git -C x commit -m y",
+        "# gh pr merge 5",
+        "# gh api -X POST x",
+    ],
+)
+def test_the_text_scan_catches_a_write_verb_written_as_text(line):
+    assert WRITE_VERB_TEXT.search(SOURCE + "\n" + line)
+
+
 def test_git_and_gh_run_in_exactly_one_place():
     runs = [
         n
Earlier blocking findings of this start (empty on the first review): F1.3 sev=blocking trigger=B1 ac=T5.AC3 at=tests/release_prep/test_script_rules.py:135-164 anchor="The no-branch-name test and the read-only test fail if a literal `master` or `git push` is added to `scripts/release_prep.py`" chk=y,n,n,n family=read-only-text-scan fix=add a text scan for write verbs first=start origin=new: the read-only check inspects lists only, so a git push written as a comment or string does not fail it.
Saved-probe re-check hit locations (may be empty): read-only-text-scan: the text scan test is test_the_source_text_names_no_write_verb_not_even_in_a_comment_or_a_string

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
