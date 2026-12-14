631c8ac04cc4939152d5db381b5beabc7c2df88d
Review one task for spec compliance.

Task brief: ## Task 4: Add stub-based tests for the foundation and propose

Depends on: Task 2

Create `tests/release_prep/` (new folder) with `test_propose.py` (and a small `conftest.py` or helper if needed). Load the script the way `tests/merged_pr_log/test_merged_pr_log.py` does (an `importlib` spec from the file path, lines 23 to 30 of that file) and replace the script's single git and gh call function with a stub that answers from a table of fake outputs, so no real git or gh runs. Pin: one test per refusal token of `propose` (fourteen tokens listed in Task 2); the tag-sort case (`v6.10.0` above `v6.9.0` with `v3.9` and `archive/...` tags listed); the order of reads (a merged PR is found before `not_from_development` is tested, and `release_pending` reads the development branch's changelog through `git show`, not the working tree); the `role_branch` case (refused on the development branch, but a read-only rerun after a merged PR works); the `dirty` case (an untracked `.dev/` folder is not dirty); `PREP_IN_PROGRESS` after a first edit (the tree holds version X, no PR); a failed tag listing is a stop (`tag_list_failed`); `propose` with no version prints facts and candidates and picks none.

Acceptance criteria (ids added by the orchestrator):
T4.AC1: `uv run pytest tests/release_prep/test_propose.py -v` passes with about 17 tests or more, and each of the fourteen refusal tokens has its own named test.
T4.AC2: Deleting the order of reads (testing `not_from_development` before the PR read) makes the order test fail, shown by the test body asserting the stub's call order.
T4.AC3: The tests run no real `git` or `gh` and write no file outside pytest's temporary folder.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: 631c8ac04cc4939152d5db381b5beabc7c2df88d
Diff against the start snapshot: === new untracked file: tests/release_prep/__init__.py (full contents) ===
=== new untracked file: tests/release_prep/conftest.py (full contents) ===
     1	"""Shared stubs for the tests of scripts/release_prep.py.
     2	
     3	The script runs git and gh only through ``_run``; these tests replace ``_run`` (and the
     4	working-tree reader ``_read``) with a fake world, so no real git or gh runs and no file
     5	is written outside pytest's temporary folder.
     6	"""
     7	
     8	import importlib.util
     9	import json
    10	import sys
    11	from pathlib import Path
    12	
    13	import pytest
    14	
    15	ROOT = Path(__file__).resolve().parents[2]
    16	SCRIPT = ROOT / "scripts" / "release_prep.py"
    17	
    18	_spec = importlib.util.spec_from_file_location("release_prep", SCRIPT)
    19	rp = importlib.util.module_from_spec(_spec)
    20	sys.modules["release_prep"] = rp
    21	_spec.loader.exec_module(rp)
    22	
    23	DEV, STG, REL = "dev-branch", "stg-branch", "rel-branch"
    24	SHA = "a" * 40
    25	
    26	CHANGELOG_PREP_OPEN = "# Changelog\n\n## [Unreleased]\n\n### New\n- an entry\n\n## [6.1.0] - 2026-11-01\n- old\n"
    27	
    28	
    29	class World:
    30	    """A fake checkout, origin and GitHub. Every field is a plain dict or value."""
    31	
    32	    def __init__(self):
    33	        self.calls: list[list[str]] = []
    34	        self.roles = {"development": DEV, "staging": STG, "release": REL}
    35	        self.origin = "https://github.com/IronbellyOrg/IronClaude"
    36	        self.tag_text: str | None = (
    37	            "a\trefs/tags/v6.1.0\nb\trefs/tags/v6.0.0\nc\trefs/tags/v3.9\n"
    38	        )
    39	        self.prs: list[dict] = []
    40	        self.gh_fails = False
    41	        self.head = "work-branch"
    42	        self.merged_back = True
    43	        self.has_dev_tip = True
    44	        self.status = ""
    45	        self.working = {
    46	            "pyproject.toml": 'version = "6.1.0"\n',
    47	            "CHANGELOG.md": CHANGELOG_PREP_OPEN,
    48	        }
    49	        self.at_ref = {
    50	            f"origin/{DEV}": {"CHANGELOG.md": CHANGELOG_PREP_OPEN},
    51	            "HEAD": {
    52	                "pyproject.toml": 'version = "6.1.0"\n',
    53	                "CHANGELOG.md": CHANGELOG_PREP_OPEN,
    54	            },
    55	        }
    56	
    57	    def run(self, argv):
    58	        self.calls.append(list(argv))
    59	        verb = argv[1]
    60	        if argv[0] == "gh":
    61	            if self.gh_fails:
    62	                return 1, ""
    63	            if argv[2] == "view":
    64	                number = int(argv[argv.index("--repo") + 2])
    65	                row = next((p for p in self.prs if p["number"] == number), None)
    66	                return (0, json.dumps(row)) if row else (1, "")
    67	            state = argv[argv.index("--state") + 1] if "--state" in argv else "all"
    68	            rows = [
    69	                p for p in self.prs if state == "all" or p["state"].lower() == state
    70	            ]
    71	            return 0, json.dumps(rows)
    72	        if verb == "config":
    73	            return (
    74	                (0, self.roles[argv[-1].split(".")[-1]] + "\n")
    75	                if self.roles
    76	                else (1, "")
    77	            )
    78	        if verb == "remote":
    79	            return 0, self.origin + "\n"
    80	        if verb == "ls-remote":
    81	            return (0, self.tag_text) if self.tag_text is not None else (1, "")
    82	        if verb == "rev-parse":
    83	            return 0, self.head + "\n"
    84	        if verb == "merge-base":
    85	            return (
    86	                (0, "")
    87	                if (self.has_dev_tip if argv[-1] == "HEAD" else self.merged_back)
    88	                else (1, "")
    89	            )
    90	        if verb == "show":
    91	            ref, _, path = argv[2].partition(":")
    92	            files = self.at_ref.get(ref, {})
    93	            return (0, files[path]) if path in files else (1, "")
    94	        if verb == "status":
    95	            return 0, self.status
    96	        return 0, ""
    97	
    98	    def pr(self, number, version, state):
    99	        row = {
   100	            "number": number,
   101	            "title": f"chore(release): prepare {version}",
   102	            "state": state,
   103	            "mergeCommit": {"oid": SHA} if state == "MERGED" else None,
   104	        }
   105	        self.prs.append(row)
   106	        return row
   107	
   108	
   109	@pytest.fixture
   110	def world(monkeypatch):
   111	    w = World()
   112	    monkeypatch.setattr(rp, "_run", w.run)
   113	    monkeypatch.setattr(rp, "_read", lambda path: w.working.get(path))
   114	    return w
   115	
   116	
   117	@pytest.fixture
   118	def call(world, capsys):
   119	    """Run main(argv); return (exit code, last output line, all output)."""
   120	
   121	    def go(*argv):
   122	        code = rp.main(list(argv))
   123	        out = capsys.readouterr().out
   124	        return code, out.strip().splitlines()[-1], out
   125	
   126	    return go
=== new untracked file: tests/release_prep/test_propose.py (full contents) ===
     1	"""propose: the fourteen refusal tokens, the order of reads and the resume words."""
     2	
     3	import pytest
     4	
     5	from tests.release_prep.conftest import DEV, REL, rp
     6	
     7	REFUSAL_TOKENS = (
     8	    "no_role",
     9	    "origin",
    10	    "bad_version",
    11	    "not_above",
    12	    "tag_exists",
    13	    "tag_list_failed",
    14	    "open_prep_pr",
    15	    "gh_failed",
    16	    "role_branch",
    17	    "not_merged_back",
    18	    "release_pending",
    19	    "dirty",
    20	    "not_from_development",
    21	    "no_entries",
    22	)
    23	
    24	
    25	def _no_role(w):
    26	    w.roles = None
    27	
    28	
    29	def _origin(w):
    30	    w.origin = "https://github.com/SuperClaude-Org/SuperClaude_Framework"
    31	
    32	
    33	def _tag_list_failed(w):
    34	    w.tag_text = None
    35	
    36	
    37	def _open_other(w):
    38	    w.pr(9, "6.3.0", "OPEN")
    39	
    40	
    41	def _gh_failed(w):
    42	    w.gh_fails = True
    43	
    44	
    45	def _role_branch(w):
    46	    w.head = DEV
    47	
    48	
    49	def _not_merged_back(w):
    50	    w.merged_back = False
    51	
    52	
    53	def _release_pending(w):
    54	    w.at_ref[f"origin/{DEV}"]["CHANGELOG.md"] = (
    55	        "## [Unreleased]\n\n## [6.1.1] - x\n- a\n## [6.1.0]\n"
    56	    )
    57	
    58	
    59	def _dirty(w):
    60	    w.status = " M README.md\n"
    61	
    62	
    63	def _not_from_dev(w):
    64	    w.has_dev_tip = False
    65	
    66	
    67	def _no_entries(w):
    68	    w.working["CHANGELOG.md"] = "## [Unreleased]\n\n## [6.1.0] - x\n- old\n"
    69	
    70	
    71	CASES = {
    72	    "no_role": ("6.2.0", _no_role),
    73	    "origin": ("6.2.0", _origin),
    74	    "bad_version": ("v6.2.0", lambda w: None),
    75	    "not_above": ("6.0.5", lambda w: None),
    76	    "tag_exists": ("6.1.0", lambda w: None),
    77	    "tag_list_failed": ("6.2.0", _tag_list_failed),
    78	    "open_prep_pr": ("6.2.0", _open_other),
    79	    "gh_failed": ("6.2.0", _gh_failed),
    80	    "role_branch": ("6.2.0", _role_branch),
    81	    "not_merged_back": ("6.2.0", _not_merged_back),
    82	    "release_pending": ("6.2.0", _release_pending),
    83	    "dirty": ("6.2.0", _dirty),
    84	    "not_from_development": ("6.2.0", _not_from_dev),
    85	    "no_entries": ("6.2.0", _no_entries),
    86	}
    87	
    88	
    89	def test_the_table_covers_all_fourteen_tokens():
    90	    assert tuple(CASES) == REFUSAL_TOKENS
    91	
    92	
    93	@pytest.mark.parametrize("token", REFUSAL_TOKENS)
    94	def test_refusal_token(token, world, call):
    95	    version, mutate = CASES[token]
    96	    mutate(world)
    97	    code, last, _ = call("propose", version)
    98	    assert code == 1
    99	    assert last.startswith("RELEASE_PREP REFUSED ")
   100	    assert f" token={token} " in last
   101	    assert " next: " in last and last.split(" next: ", 1)[1].strip()
   102	
   103	
   104	def test_clean_tree_proposes_the_version(world, call):
   105	    code, last, _ = call("propose", "6.2.0")
   106	    assert code == 0
   107	    assert last.startswith("RELEASE_PREP PROPOSED version=6.2.0 base=" + DEV)
   108	
   109	
   110	def test_release_tags_sort_by_number_and_ignore_other_names():
   111	    lines = "\n".join(
   112	        f"x\trefs/tags/{name}"
   113	        for name in (
   114	            "v6.9.0",
   115	            "v6.10.0",
   116	            "v3.9",
   117	            "archive/pr-682-issue-pipeline-removal",
   118	            "v6.1.0",
   119	            "v6.1.0^{}",
   120	        )
   121	    )
   122	    rp_run = rp._run
   123	    rp._run = lambda argv: (0, lines)
   124	    try:
   125	        assert rp._tags() == [(6, 1, 0), (6, 9, 0), (6, 10, 0)]
   126	    finally:
   127	        rp._run = rp_run
   128	
   129	
   130	def test_merged_pr_is_found_before_the_tree_is_tested(world, call):
   131	    world.pr(5, "6.2.0", "MERGED")
   132	    world.has_dev_tip = False  # after the merge the prep branch is behind development
   133	    code, last, _ = call("propose", "6.2.0")
   134	    assert code == 0
   135	    assert last.startswith(
   136	        "RELEASE_PREP PREP_PR_MERGED version=6.2.0 base=" + DEV + " pr=5"
   137	    )
   138	    names = [c[1] for c in world.calls]
   139	    assert (
   140	        "status" not in names and "merge-base" not in names
   141	    )  # the tree was never tested
   142	
   143	
   144	def test_open_pr_stops_with_the_merge_instruction(world, call):
   145	    world.pr(6, "6.2.0", "OPEN")
   146	    code, last, _ = call("propose", "6.2.0")
   147	    assert code == 0
   148	    assert "PREP_PR_OPEN" in last and "pr=6" in last
   149	    assert "merge PR 6 in GitHub (the Merge commit button)" in last
   150	
   151	
   152	def test_two_merged_prs_need_a_pinned_number(world, call):
   153	    world.pr(5, "6.2.0", "MERGED")
   154	    world.pr(8, "6.2.0", "MERGED")
   155	    code, last, _ = call("propose", "6.2.0")
   156	    assert code == 1 and "token=open_prep_pr" in last and "--pr" in last
   157	
   158	
   159	def test_a_pinned_pr_number_is_read_with_pr_view(world, call):
   160	    world.pr(5, "6.2.0", "MERGED")
   161	    code, last, _ = call("propose", "6.2.0", "--pr", "5")
   162	    assert code == 0 and "PREP_PR_MERGED" in last
   163	    assert any(c[:3] == ["gh", "pr", "view"] for c in world.calls)
   164	
   165	
   166	def test_role_branch_is_refused_but_a_merged_rerun_works_from_it(world, call):
   167	    world.head = DEV
   168	    code, last, _ = call("propose", "6.2.0")
   169	    assert code == 1 and "token=role_branch" in last
   170	    world.pr(5, "6.2.0", "MERGED")
   171	    code, last, _ = call("propose", "6.2.0")
   172	    assert code == 0 and "PREP_PR_MERGED" in last
   173	
   174	
   175	def test_a_staging_or_release_branch_is_also_a_role_branch(world, call):
   176	    world.head = REL
   177	    code, last, _ = call("propose", "6.2.0")
   178	    assert code == 1 and "token=role_branch" in last
   179	
   180	
   181	def test_untracked_work_files_are_not_dirty(world, call):
   182	    world.status = "?? .dev/designs/x/\n?? .dev/issues/1321/\n"
   183	    code, last, _ = call("propose", "6.2.0")
   184	    assert code == 0 and "PROPOSED" in last
   185	
   186	
   187	def test_an_untracked_file_outside_dev_is_dirty(world, call):
   188	    world.status = "?? scripts/x.py\n"
   189	    assert call("propose", "6.2.0")[1].count("token=dirty") == 1
   190	
   191	
   192	def test_a_staged_task_file_is_a_tracked_change_and_dirty(world, call):
   193	    world.status = "A  .dev/tasks/x/y.md\n"
   194	    assert "token=dirty" in call("propose", "6.2.0")[1]
   195	
   196	
   197	def test_prep_paths_and_a_notes_file_are_not_dirty(world, call):
   198	    world.status = " M pyproject.toml\n M CHANGELOG.md\n?? docs/releases/v6.2.0.md\n"
   199	    assert "PROPOSED" in call("propose", "6.2.0")[1]
   200	
   201	
   202	def test_release_pending_reads_the_development_branch_not_the_working_tree(world, call):
   203	    # a prep in progress puts [6.2.0] in the working tree; that is not a pending release
   204	    world.working["CHANGELOG.md"] = (
   205	        "## [Unreleased]\n\n## [6.2.0] - x\n- a\n## [6.1.0]\n"
   206	    )
   207	    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
   208	    code, last, _ = call("propose", "6.2.0")
   209	    assert code == 0 and "token=release_pending" not in last
   210	
   211	
   212	def test_prep_in_progress_after_a_first_edit(world, call):
   213	    world.working["pyproject.toml"] = 'version = "6.2.0"\n'
   214	    code, last, _ = call("propose", "6.2.0")
   215	    assert code == 0
   216	    assert last.startswith("RELEASE_PREP PREP_IN_PROGRESS version=6.2.0 base=" + DEV)
   217	
   218	
   219	def test_a_failed_tag_listing_is_a_stop_not_an_empty_list(world, call):
   220	    world.tag_text = ""
   221	    assert "token=tag_list_failed" in call("propose", "6.2.0")[1]
   222	
   223	
   224	def test_no_version_prints_facts_and_picks_none(world, call):
   225	    world.working["CHANGELOG.md"] = (
   226	        "## [Unreleased]\n### New: a\n- x\n### Breaking: b\n- y\n## [6.1.0] - x\n### Breaking: old\n"
   227	    )
   228	    code, last, out = call("propose")
   229	    assert code == 0
   230	    assert "current version: 6.1.0" in out and "newest release tag: v6.1.0" in out
   231	    assert (
   232	        "1 Breaking, 1 New, 2 in all" in out
   233	    )  # the Breaking heading of 6.1.0 is not counted
   234	    assert "candidates: 6.1.1 (patch), 6.2.0 (minor), 7.0.0 (major)" in out
   235	    assert last.startswith("RELEASE_PREP PROPOSED base=" + DEV)
   236	    assert last.endswith("run /sc:release-prep X.Y.Z")
   237	
   238	
   239	def test_pr_flag_without_a_version_is_a_usage_error(world):
   240	    assert rp.main(["propose", "--pr", "5"]) == 2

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
