b7ca60e15149d146a8c38a03d0b159fb7575e956
Review one task for spec compliance.

Task brief: ## Task 8: Add tests/skills/test_release_prep_protocol.py

Depends on: Task 6

Create `tests/skills/test_release_prep_protocol.py` (new), modelled on `tests/skills/test_closeout_protocol.py`, reading the real `src/superclaude/skills/sc-release-prep-protocol/SKILL.md`. Pin: frontmatter `name` and `allowed-tools`; the sections `## Will Do`, `## Will Not Do` and `## Error handling`; at most 80 lines; the folder holds exactly one file; the stop codes in the Error handling table equal the stop codes used in the text; `test_check_runs_before_commit` (the line that runs `check` comes before the line that stages and commits, the one test that can fail for the real risk of a skipped check); the text names the sentence "Prep stops here"; the only backticked `/sc:` tokens in the Waves section are `/sc:pr-submit` and `/sc:release-prep`; it names no real branch name (`integration` or `master` as a whole word (F2); the role words and `main` are allowed) and no `src/superclaude/` path.

Acceptance criteria (ids added by the orchestrator):
T8.AC1: `uv run pytest tests/skills/test_release_prep_protocol.py -v` passes.
T8.AC2: Moving the stage line above the `check` line in SKILL.md makes `test_check_runs_before_commit` fail.
Global constraints: - Scope is the 16 files of design section 8 (6 new, 10 edited) and nothing else. The edits to the closed release-testing, release and post-release designs and to issues 1267 and 1269 are listed in design section 10 as "listed, not made"; this plan does not make them (Task 15 records them as follow-ups).
- UV only. Run Python as `uv run --no-project python scripts/release_prep.py <subcommand>` and tests as `uv run pytest <path>`. Never use bare `python`, `python -m` or `pip`. The script is Python 3.10 standard library only: `uv run --no-project python` is 3.10.20 and `import tomllib` fails there, so the version lines are read by pattern.
- `src/superclaude/` is the source of truth. Edit there, then run `make sync-dev` and `make verify-sync`. Never stage or commit anything under `.claude/` except `.claude/settings.json`. `.dev/tasks/` stays staged and is never gitignored. This plan commits and pushes nothing: the pull request is a separate step that uses `/sc:pr-submit --monitor 3` only.
- The command file and SKILL.md are installed into other projects, so they must never name a `src/superclaude/...` path. They name the skill's installed copy (the file `skills/sc-release-prep-protocol/SKILL.md` under the user's `.claude` folder in the home directory) and its project copy (the same relative file under the project's `.claude` folder).
- The script, the command and SKILL.md type no branch name (no `integration` or `master` as a whole word (F2); the role words `development`, `staging` and `release` and the function name `main` are allowed). The script reads the roles `development`, `staging` and `release` from `.github/branch-roles.conf` itself; the remote is the typed name `origin`.
- Size caps: the command file is at most 70 lines and SKILL.md at most 80 lines; the skill folder holds exactly one file (SKILL.md), with no `refs/`, `templates/` or `scripts/` folder inside it.
- Plain English in all new prose, no em dashes and no en dashes (use a hyphen for a numeric range). Lines in SKILL.md and the command that forbid a verb are written without the `git ` or `gh ` prefix ("never pushes", "never merges"), because the write-verb audit in `tests/skills/test_worker_contract.py` keys a row for every line that holds `git add`, `git commit`, `git push` or `gh pr`.
- Line numbers quoted in this plan were read on the development tip on 12 Dec 2026 and move when other pull requests land; locate each edit by the symbol or text named, not by the number alone, and re-read the file before editing it.
- The release page `docs/developer-guide/release-procedure.md` is not edited by this plan (its rewrite belongs to issue 1269). The skill runs the page's prep items in the page's order and owns only the gates and the two lines the page lacks (stage the five paths, commit).
Start sha: b7ca60e15149d146a8c38a03d0b159fb7575e956
Diff against the start snapshot: === new untracked file: tests/skills/test_release_prep_protocol.py (full contents) ===
     1	"""Pins for the sc-release-prep-protocol skill: its shape, its order and its call rules."""
     2	
     3	import re
     4	from pathlib import Path
     5	
     6	import pytest
     7	
     8	ROOT = Path(__file__).resolve().parents[2]
     9	FOLDER = ROOT / "src" / "superclaude" / "skills" / "sc-release-prep-protocol"
    10	SKILL = FOLDER / "SKILL.md"
    11	TEXT = SKILL.read_text(encoding="utf-8")
    12	FIVE_PATHS = (
    13	    "pyproject.toml",
    14	    "src/superclaude/__init__.py",
    15	    "CHANGELOG.md",
    16	    "docs/releases/vX.Y.Z.md",
    17	    "src/superclaude/cli/install_retired_data.py",
    18	)
    19	
    20	
    21	def section(name: str) -> str:
    22	    found = re.search(rf"^## {re.escape(name)}\n(.*?)(?=^## |\Z)", TEXT, re.S | re.M)
    23	    assert found, f"no section {name}"
    24	    return found.group(1)
    25	
    26	
    27	def frontmatter() -> dict:
    28	    head = TEXT.split("---\n", 2)[1]
    29	    return dict(
    30	        (key.strip(), val.strip().strip('"'))
    31	        for key, _, val in (
    32	            line.partition(":") for line in head.splitlines() if ":" in line
    33	        )
    34	    )
    35	
    36	
    37	def test_frontmatter_name_and_tools():
    38	    meta = frontmatter()
    39	    assert meta["name"] == "sc:release-prep-protocol"
    40	    assert meta["description"]
    41	    assert meta["allowed-tools"] == "Read, Write, Edit, Bash, Skill"
    42	
    43	
    44	def test_required_sections_exist():
    45	    for name in (
    46	        "Repository and GitHub call rules",
    47	        "Waves",
    48	        "Return contract",
    49	        "Error handling",
    50	        "Will Do",
    51	        "Will Not Do",
    52	    ):
    53	        assert section(name).strip()
    54	
    55	
    56	def test_skill_is_at_most_80_lines():
    57	    assert len(TEXT.splitlines()) <= 80
    58	
    59	
    60	def test_the_folder_holds_exactly_one_file():
    61	    assert sorted(p.name for p in FOLDER.rglob("*")) == ["SKILL.md"]
    62	
    63	
    64	def test_the_stop_codes_of_the_error_table_equal_those_in_the_text():
    65	    code = re.compile(r"E-[A-Z]+(?:-[A-Z]+)*")
    66	    in_table = set(code.findall(section("Error handling")))
    67	    elsewhere = set(code.findall(TEXT.replace(section("Error handling"), "")))
    68	    assert in_table == {"E-NO-SCRIPT", "E-NO-ORIGIN", "E-GH-AUTH", "E-CHECK"}
    69	    assert elsewhere == in_table  # the text uses every code of the table and no other
    70	
    71	
    72	def test_check_runs_before_commit():
    73	    lines = TEXT.splitlines()
    74	    check = next(i for i, ln in enumerate(lines) if "release_prep.py check" in ln)
    75	    stage = next(i for i, ln in enumerate(lines) if "`git add " in ln)
    76	    commit = next(i for i, ln in enumerate(lines) if "`git commit " in ln)
    77	    assert check < stage < commit
    78	
    79	
    80	def test_the_stage_line_names_the_five_paths_and_the_commit_line_the_fixed_title():
    81	    stage = next(ln for ln in TEXT.splitlines() if "`git add " in ln)
    82	    assert all(path in stage for path in FIVE_PATHS)
    83	    assert 'git commit -m "chore(release): prepare X.Y.Z"' in TEXT
    84	
    85	
    86	def test_the_text_names_the_stop_sentence():
    87	    assert "Prep stops here" in section("Waves")
    88	
    89	
    90	def test_the_only_slash_commands_in_the_waves_are_pr_submit_and_release_prep():
    91	    assert set(re.findall(r"`(/sc:[a-z-]+)", section("Waves"))) == {"/sc:pr-submit"}
    92	    assert set(re.findall(r"/sc:[a-z-]+", section("Waves"))) <= {
    93	        "/sc:pr-submit",
    94	        "/sc:release-prep",
    95	    }
    96	
    97	
    98	def test_no_real_branch_name_and_no_other_source_path():
    99	    # the role words (development, staging, release) and the function name main are allowed
   100	    for name in ("integration", "master"):
   101	        assert not re.search(rf"\b{name}\b", TEXT), name
   102	    # two of the five edited files start with the source prefix; no other path may
   103	    paths = set(re.findall(r"src/superclaude/[\w./-]*", TEXT))
   104	    assert paths == {
   105	        "src/superclaude/__init__.py",
   106	        "src/superclaude/cli/install_retired_data.py",
   107	    }
   108	
   109	
   110	def test_no_em_or_en_dash():
   111	    assert "—" not in TEXT and "–" not in TEXT
   112	
   113	
   114	def test_the_skill_never_pushes_merges_or_posts_by_itself():
   115	    will_not = section("Will Not Do")
   116	    assert "Push, merge, tag, approve or use `--admin`" in will_not
   117	    assert "Post to GitHub except through pr-submit" in will_not
   118	    assert not re.search(r"\bgit\s+(push|merge|tag)\b|\bgh\s+(pr|api)\b", TEXT)
   119	
   120	
   121	@pytest.mark.parametrize(
   122	    "word",
   123	    [
   124	        "REFUSED",
   125	        "PREP_PR_OPEN",
   126	        "PROPOSED",
   127	        "PREP_IN_PROGRESS",
   128	        "PREP_PR_MERGED",
   129	        "CHECK_FAILED",
   130	    ],
   131	)
   132	def test_the_waves_route_by_the_words_of_the_script(word):
   133	    assert word in section("Waves") + section("Error handling")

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
