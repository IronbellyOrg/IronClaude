3095cfc8e6c3e38b803ec9542bf026fe5587bd03
Review one task for spec compliance.

Task brief: (the task text below; its acceptance criteria are the bullets under 'Acceptance criteria:', numbered T4.AC1, T4.AC2 ... in order; the plan is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/TASK-WF-issue1471Release-20261219-152655.md and the spec it answers is .dev/tasks/to-do/TASK-WF-issue1471Release-20261219-152655/source.md)
## Task 4: Delete the tests of the removed assignment behaviour and keep one for the new

Depends on: Task 3

In `tests/skills/test_release_testing_file_tests.py` delete every test of `propose`, the team file, the assignee block (reader, writer, `ASSIGNEES confirmed`), `no_assignees` and `assignee_refused`, and drop `--assignees` and the assignee block from the setup of the tests that stay. Keep or add exactly one test that `open` and `rows` file the parent and the rows without an assignee table, with `--no-assign` on each settings call, and that the parent is still found by title, marker and author (a lookalike issue of another author is not taken). Fix `tests/skills/release_testing_fakes.py`, `tests/skills/test_release_testing_templates.py`, `tests/skills/test_release_testing_record.py` and `tests/skills/test_release_testing_build_template.py` only where they name `templates/assignees.md`, the `{{ASSIGNEES}}` slot or an assignee block, and delete a test of those files that only pinned that.

Acceptance criteria:
- `uv run pytest tests/skills/test_release_testing_file_tests.py tests/skills/test_release_testing_templates.py tests/skills/test_release_testing_record.py tests/skills/test_release_testing_build_template.py -q` passes.
- The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test.
- The line count of `tests/skills/test_release_testing_file_tests.py` is lower than before this task.

Global constraints:
## Constraints

- Build small (issue order of Clay, 18 Dec). Delete first. Reuse `common.sh`, `promote.sh`, `record.sh`, `sc-closeout-protocol/scripts/branch-landed.sh` and the issue settings helper's `--no-assign`; write no new wait script. The only new script is `scripts/preflight.sh`.
- One small test per behaviour the issue names, added to an existing test file; a section that is removed takes its tests with it. No test pins the wording of skill or command prose, no test per error code, no matrix of edge cases. `/sc:iteration-plan` and `/sc:iteration-clickup` are not models for anything here; the models are `sc-closeout-protocol`, `sc-workflow-protocol`, `sc-implement-protocol` and `sc-release-protocol`.
- Skill text says the steps and what to tell the person; it does not restate a script verb by verb, and it adds no new rule about how skills are designed.
- Every changed text is plain English with no em or en dashes. Every heading added under `[Unreleased]` in `CHANGELOG.md` starts with `Breaking:`, `New:`, `Changed:`, `Removed:` or `Fixed:`.
- Edit `src/superclaude/` only, never the gitignored `.claude/` copies. Not changed: `refs/helpers.md` (it names no removed rule), `docs/designs/sc-release-testing.md` and `docs/testing/v6.4.*` (history).
- All skill paths below are relative to `src/superclaude/skills/sc-release-testing-protocol/` and written `<skill>/...`.

Start sha: 3095cfc8e6c3e38b803ec9542bf026fe5587bd03
Diff against the start snapshot:
```diff
diff --git a/tests/skills/release_testing_fakes.py b/tests/skills/release_testing_fakes.py
index 28d7f2654..a3da887e6 100644
--- a/tests/skills/release_testing_fakes.py
+++ b/tests/skills/release_testing_fakes.py
@@ -323,7 +323,6 @@ sys.exit(0 if " CHECKED_OK " in line else 1)
 """
 
 PREPARE_COMPLETE = (
-    "prepared: assignee @kim-login\n"
     "prepared: field Complexity Complex\n"
     "prepared: field Priority High\n"
     "prepared: Status Backlog\n"
diff --git a/tests/skills/test_release_testing_file_tests.py b/tests/skills/test_release_testing_file_tests.py
index c9709dc74..9ee7628f2 100644
--- a/tests/skills/test_release_testing_file_tests.py
+++ b/tests/skills/test_release_testing_file_tests.py
@@ -1,15 +1,11 @@
 """Tests for ``scripts/file-tests.sh`` of the sc-release-testing-protocol skill.
 
-Task 10 covers ``propose`` (read-only), Task 11 ``open``; Task 12 appends the ``rows``
-tests at the end (the plan keeps one test file for the three subcommands) and reuses the
-helpers and the assignee-block text of the sections before it. The ``rows`` tests run a
-copy of the skill folder whose catalogue is a small fixture, over fixture step files that
-are committed in the scratch repository.
-
-Each test builds a real scratch git repository under random role names, a team file in the
-temporary home folder (the real ``~/.config`` is never read: ``HOME`` is the temporary
-folder), and runs the real script with a fake ``gh`` and a thin ``git`` first on ``PATH``.
-No network, no real push.
+The ``open`` tests come first and the ``rows`` tests follow (one test file for both
+subcommands). The ``rows`` tests run a copy of the skill folder whose catalogue is a small
+fixture, over fixture step files that are committed in the scratch repository.
+
+Each test builds a real scratch git repository under random role names and runs the real
+script with a fake ``gh`` and a thin ``git`` first on ``PATH``. No network, no real push.
 """
 
 from __future__ import annotations
@@ -17,7 +13,6 @@ from __future__ import annotations
 import json
 import re
 import shutil
-import subprocess
 from pathlib import Path
 
 import pytest
@@ -47,7 +42,6 @@ pytestmark = pytest.mark.skipif(
 
 ME = "relu"
 CANDIDATE_TITLE = "[RELEASE TEST] candidate 1234567"
-CANARY = "canary-team-file-secret-0007"
 
 
 @pytest.fixture()
@@ -59,66 +53,18 @@ def repo(tmp_path: Path) -> ScratchRepo:
 
 
 # ---------------------------------------------------------------------------
-# Fixtures: the team file, the parent body, the runner
+# Fixtures: the parent body, the runner
 # ---------------------------------------------------------------------------
 
 
-def person(pid: str, **kw: object) -> dict:
-    p: dict = {
-        "id": pid,
-        "name": pid.title(),
-        "login": f"{pid}-login",
-        "role": "member",
-        "status": "active",
-        "access": {"WEB": "write"},
-        "capabilities": [],
-    }
-    p.update(kw)
-    return p
-
-
-def team(people: list[dict], areas: list[dict] | None = None, **kw: object) -> dict:
-    t: dict = {
-        "schema": "iteration-plan/1",
-        "repositories": [{"key": "WEB", "repo": REPO_SLUG}],
-        "people": people,
-        "areas": areas or [],
-        "capability_tags": [],
-    }
-    t.update(kw)
-    return t
-
-
-def default_team_path(repo: ScratchRepo) -> Path:
-    return repo.home / ".config" / "superclaude" / "iteration-plan.json"
-
-
-def write_team(repo: ScratchRepo, data: object, path: Path | None = None) -> Path:
-    path = path or default_team_path(repo)
-    path.parent.mkdir(parents=True, exist_ok=True)
-    path.write_text(
-        data if isinstance(data, str) else json.dumps(data), encoding="utf-8"
-    )
-    return path
-
-
-def block(rows: dict[str, str], parent: str = "kim-login") -> str:
-    """The assignee block in the one text form the script documents (D4.6)."""
-    lines = [f"parent {parent}", *[f"{row} {who}" for row, who in rows.items()]]
-    return "\n".join(["<!-- sc:release-testing assignees confirmed", *lines, "-->"])
-
-
 def parent_issue(
     number: int = 41,
     *,
-    body_block: str | None = None,
     author: str = ME,
     title: str = CANDIDATE_TITLE,
     marker: bool = True,
 ) -> dict:
     body = "## Feature Summary\nA candidate.\n"
-    if body_block:
-        body += body_block + "\n"
     if marker:
         body += f"<!-- sc:release-testing candidate X={'a' * 40} -->\n"
     body += "<!-- sc:issue:create template=issue-feature-simple -->\n"
@@ -134,29 +80,6 @@ def list_issues(repo: ScratchRepo, *issues: dict) -> None:
     repo.gh.on(r"^issue list ", stdout=list(issues))
 
 
-def propose(
-    repo: ScratchRepo,
-    *extra: str,
-    commit: str | None = None,
-    drop: str | None = None,
-) -> Result:
-    args = ["propose", "--commit", commit or repo.x, *repo.roles.args(), *extra]
-    if drop is not None:
-        i = args.index(drop)
-        del args[i : i + 2]
-    return repo.run(FILE_TESTS, *args)
-
-
-def assigns(res: Result) -> dict[str, tuple[str, str]]:
-    """The ASSIGN lines as {row: (login or none, reason)}."""
-    out: dict[str, tuple[str, str]] = {}
-    for line in res.lines:
-        m = re.match(r"^ASSIGN (\S+) (\S+) (.*)$", line)
-        if m:
-            out[m.group(1)] = (m.group(2), m.group(3))
-    return out
-
-
 def catalogue_ids() -> list[str]:
     ids = []
     for line in CATALOGUE.read_text(encoding="utf-8").splitlines():
@@ -172,7 +95,7 @@ WRITE_FLAGS = {"-X", "--method", "-f", "-F", "--field", "--raw-field", "--input"
 def is_prep_checkout(call: list[str], tmp: Path) -> bool:
     """The private detached checkout of the candidate that `check` makes and removes again."""
     # the script makes it under its TMPDIR, which the harness sets to a folder of the test
-    folder = re.compile(re.escape(str(tmp)) + r"/promote-prep\.[A-Za-z0-9]{8}/checkout")
+    folder = re.compile(re.escape(str(tmp)) + r"/release-prep\.[A-Za-z0-9]{8}/checkout")
     if call[:3] == [
         "worktree",
         "add",
@@ -186,661 +109,16 @@ def is_prep_checkout(call: list[str], tmp: Path) -> bool:
     )
 
 
-def assert_read_only(repo: ScratchRepo) -> None:
-    """propose writes nothing: every gh call is a read, and no ref moved anywhere."""
-    for call in repo.gh.calls():
-        assert not WRITE_FLAGS & set(call), call
-        if call[0] == "api":
-            assert call[1] == "user" or call[1].startswith(f"repos/{REPO_SLUG}/"), call
-        else:
-            assert call[:2] == ["issue", "list"], call
-            assert call[call.index("--repo") + 1] == REPO_SLUG, call
-    git_verbs = {
-        c[0] for c in repo.git_calls() if c and not is_prep_checkout(c, repo.tmp)
-    }
-    assert not git_verbs & {"push", "commit", "tag", "branch", "worktree", "update-ref"}
-
-
-# ---------------------------------------------------------------------------
-# The team file rule (D4.6)
-# ---------------------------------------------------------------------------
-
-
-def test_area_owner_matched_by_whole_title_word(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou"), person("max")],
-            areas=[
-                {"id": "swarm-area", "owner": "lou", "title_words": ["SWARM"]},
-                # "hook" is only part of "hooks" and of "freshness-hooks": no whole word
-                {"id": "hook-area", "owner": "max", "title_words": ["hoo"]},
-            ],
-        ),
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    got = assigns(res)
-    assert got["G09"] == ("lou-login", "area swarm-area")
-    assert got["G15"][0] == "none"  # "hoo" is not a whole word of "hooks"
-    assert got["parent"] == ("kim-login", "approver")
-    assert_read_only(repo)
-
-
-def test_proposal_prints_the_team_line_the_check_line_and_every_row(
-    repo: ScratchRepo,
-) -> None:
-    path = write_team(repo, team([person("kim", role="approver")]))
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert res.lines[0].startswith(f"CHECK_OK commit={repo.x} version=6.2.0 ")
-    assert res.lines[1] == f"TEAM ok {path}"
-    ids = [line.split()[1] for line in res.lines if line.startswith("ASSIGN ")]
-    assert ids == ["parent", *catalogue_ids()]
-    assert len(catalogue_ids()) == 31
-    assert res.stderr == ""
-    assert_read_only(repo)
-
-
-def test_capability_fallback_when_no_area_matches(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver"),
-                person("pat", capabilities=["zz-research"]),
-            ],
-            # the area owner exists, but no title word of it appears in G13
-            areas=[{"id": "billing", "owner": "kim", "title_words": ["invoice"]}],
-        ),
-    )
-    got = assigns(propose(repo))
-    # The whole tag "zz-research" is in no row text; only its hyphen-separated part
-    # "research" is a whole word of G13's name, so this passes through the hyphen rule only.
-    assert got["G13"] == ("pat-login", "capability zz-research")
-    assert got["G09"][0] == "none"
-
-
-def test_area_owner_wins_over_a_capability(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver"),
-                person("lou"),
-                person("pat", capabilities=["swarm"]),
-            ],
-            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
-        ),
-    )
-    assert assigns(propose(repo))["G09"][0] == "lou-login"
-
-
-def test_spread_by_share_among_equal_candidates(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver"),
-                person("one", capabilities=["agents"], share=1),
-                person("two", capabilities=["agents"], share=2),
-            ]
-        ),
-    )
-    got = assigns(propose(repo))
-    picks = [
-        who for row, (who, why) in got.items() if why.startswith("capability agents")
-    ]
-    assert picks[:3] == ["one-login", "two-login", "two-login"]
-    ones, twos = picks.count("one-login"), picks.count("two-login")
-    assert ones >= 3 and abs(twos - 2 * ones) <= 2, (ones, twos)
-    assert set(picks) == {"one-login", "two-login"}
-
-
-def test_read_access_and_leaving_status_are_never_proposed(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver"),
-                person("lou", access={"WEB": "read"}),
-                # these tags match G13 only through the hyphen part "research", so a person
-                # who were not filtered out would be picked (and so would pat, the control)
-                person("max", status="leaving", capabilities=["zz-research"]),
-                person("ned", access={"OTHER": "write"}, capabilities=["zz-research"]),
-                person("pat", capabilities=["zz-research"]),
-            ],
-            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
-        ),
-    )
-    res = propose(repo)
-    got = assigns(res)
-    assert got["G09"][0] == "none"  # the area owner has read access only
-    # leaving, and write access to another key only: only pat is left to pick
-    assert got["G13"] == ("pat-login", "capability zz-research")
-    for login in ("lou-login", "max-login", "ned-login"):
-        assert login not in res.stdout
-    assert_read_only(repo)
-
-
-def test_no_match_prints_none_with_a_reason(repo: ScratchRepo) -> None:
-    write_team(repo, team([person("kim", role="approver")]))
-    got = assigns(propose(repo))
-    assert len(got) == 32
-    who, why = got["G09"]
-    assert who == "none" and "no area owner or capability matches" in why
-    assert {v[0] for k, v in got.items() if k != "parent"} == {"none"}
-
-
-def test_parent_is_proposed_to_the_approver_only_when_eligible(
-    repo: ScratchRepo,
-) -> None:
-    write_team(
-        repo,
-        team([person("kim", role="approver", access={"WEB": "read"}), person("lou")]),
-    )
-    who, why = assigns(propose(repo))["parent"]
-    assert who == "none" and "no active approver" in why
-
-
-def test_team_flag_with_a_control_character_is_a_usage_error(
-    repo: ScratchRepo,
-) -> None:
-    res = propose(repo, "--team", "/x/a\nTEAM ok forged")
-    assert res.code == 2 and res.stdout == ""
-
-
-def test_missing_file_lists_collaborators_with_push_and_proposes_nobody(
-    repo: ScratchRepo,
-) -> None:
-    repo.gh.on(
-        r"^api repos/acme/widgets/collaborators",
-        stdout=[
-            {"login": "pushy", "permissions": {"push": True, "pull": True}},
-            {"login": "reader", "permissions": {"push": False, "pull": True}},
-            {"login": "boss", "permissions": {"admin": True, "push": True}},
-        ],
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert f"TEAM missing {default_team_path(repo)}" in res.lines
-    assert [line for line in res.lines if line.startswith("COLLAB ")] == [
-        "COLLAB pushy",
-        "COLLAB boss",
-    ]
-    assert not assigns(res)
-    assert ["api", f"repos/{REPO_SLUG}/collaborators", "--paginate"] in repo.gh.calls()
-    assert_read_only(repo)
-
-
-def test_team_flag_names_the_file(repo: ScratchRepo, tmp_path: Path) -> None:
-    other = write_team(
-        repo, team([person("kim", role="approver")]), path=tmp_path / "t.json"
-    )
-    res = propose(repo, "--team", str(other))
-    assert f"TEAM ok {other}" in res.lines
-
-
-@pytest.mark.parametrize(
-    ("content", "reason"),
-    [
-        (f"not json {CANARY}", "not a JSON object"),
-        (json.dumps({"schema": "iteration-plan/9", "note": CANARY}), "schema is not"),
-        (
-            json.dumps({"schema": "iteration-plan/1", "people": [], "note": CANARY}),
-            "repositories is not a list",
-        ),
-        (
-            json.dumps(
-                team([person("kim")], repositories=[{"key": "X", "repo": "o/r"}])
-            ),
-            f"no repository entry for {REPO_SLUG}",
-        ),
-        (json.dumps(team([person("kim")], areas="swarm")), "areas is not a list"),
-    ],
-)
-def test_invalid_file_is_reported_without_echoing_its_text(
-    repo: ScratchRepo, content: str, reason: str
-) -> None:
-    repo.gh.on(
-        r"^api repos/acme/widgets/collaborators",
-        stdout=[{"login": "pushy", "permissions": {"push": True}}],
-    )
-    write_team(repo, content)
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
-    assert len(invalid) == 1 and reason in invalid[0], res.stdout
-    assert CANARY not in res.stdout + res.stderr
-    assert "COLLAB pushy" in res.lines
-    assert not assigns(res)
-
-
-COLLABORATORS = [{"login": "pushy", "permissions": {"push": True}}]
-
-
-def only_invalid_with_collaborators(repo: ScratchRepo, res: Result) -> str:
-    """The team file is reported invalid (never ok first), the collaborators follow."""
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert not any(line.startswith("TEAM ok") for line in res.lines), res.stdout
-    invalid = [line for line in res.lines if line.startswith("TEAM invalid ")]
-    assert len(invalid) == 1, res.stdout
-    assert "COLLAB pushy" in res.lines
-    assert not assigns(res)
-    assert "REFUSE" not in res.stdout
-    return invalid[0]
-
-
-@pytest.mark.parametrize(
-    ("data", "reason"),
-    [
-        (
-            team([person("kim"), person("lou", capabilities=[1])]),
-            "capabilities is not a list of text",
-        ),
-        (
-            team([person("kim")], areas=[1]),
-            "an area needs a text id and a list of title words",
-        ),
-        (
-            team([person("kim")], areas=[{"owner": "kim", "title_words": ["a"]}]),
-            "an area needs a text id and a list of title words",
-        ),
-        (
-            team(
-                [person("kim")], areas=[{"id": "a", "owner": "kim", "title_words": [1]}]
-            ),
-            "an area needs a text id and a list of title words",
-        ),
-        (
-            team([person("kim")], repositories=[{"repo": REPO_SLUG}]),
-            "the repository entry has no text key",
-        ),
-        (
-            team([person("kim")], repositories=[{"repo": REPO_SLUG, "key": 5}]),
-            "the repository entry has no text key",
-        ),
-        (
-            team([person("kim"), person("lou", share=0)]),
-            "share is not a positive number",
-        ),
-        (
-            team([person("kim"), person("lou", share="big")]),
-            "share is not a positive number",
-        ),
-        (
-            team([person("kim"), person("lou", login=7)]),
-            "a people entry needs a text id, login and status",
-        ),
-        (
-            team([person("kim"), person("lou", status=None)]),
-            "a people entry needs a text id, login and status",
-        ),
-    ],
-)
-def test_wrong_field_types_make_the_file_invalid_and_collaborators_follow(
-    repo: ScratchRepo, data: dict, reason: str
-) -> None:
-    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
-    write_team(repo, data)
-    res = propose(repo)
-    assert only_invalid_with_collaborators(repo, res) == f"TEAM invalid {reason}"
-
-
-def test_a_jq_failure_building_the_proposal_never_follows_team_ok(
-    repo: ScratchRepo,
-) -> None:
-    # A file that passes validation, and a jq that fails only the proposal program.
-    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
-    write_team(repo, team([person("kim", role="approver")]))
-    wrapper = repo.bin_dir / "jq"
-    wrapper.write_text(
-        '#!/bin/bash\nfor a in "$@"; do [ "$a" = --slurpfile ] && exit 3; done\n'
-        f'exec "{JQ}" "$@"\n',
-        encoding="utf-8",
-    )
-    wrapper.chmod(0o755)
-    res = propose(repo)
-    reason = only_invalid_with_collaborators(repo, res)
-    assert reason == "TEAM invalid the team file could not be read for the proposal"
-
-
-def _padded_team(size: int) -> str:
-    base = team([person("kim", role="approver")], pad="")
-    text = json.dumps(base)
-    pad = "x" * (size - len(text))
-    return json.dumps({**base, "pad": pad})
-
-
-def test_team_file_just_over_64_kb_is_invalid_and_exactly_64_kb_is_read(
-    repo: ScratchRepo,
-) -> None:
-    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
-    exact = _padded_team(65536)
-    assert len(exact.encode()) == 65536
-    write_team(repo, exact)
-    assert any(line.startswith("TEAM ok ") for line in propose(repo).lines)
-    over = _padded_team(65537)
-    assert len(over.encode()) == 65537
-    write_team(repo, over)
-    res = propose(repo)
-    assert (
-        only_invalid_with_collaborators(repo, res) == "TEAM invalid larger than 64 KB"
-    )
-
-
-def test_title_word_inside_a_longer_word_is_not_a_whole_word(
-    repo: ScratchRepo,
-) -> None:
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou")],
-            # "arm" is the end of "swarm" (G09's name): not a whole word
-            areas=[{"id": "arm-area", "owner": "lou", "title_words": ["arm"]}],
-        ),
-    )
-    got = assigns(propose(repo))
-    assert got["G09"][0] == "none"
-
-
-# ---------------------------------------------------------------------------
-# Text of the team file or of GitHub never forges an output line
-# ---------------------------------------------------------------------------
-
-KNOWN_LINE = re.compile(r"^(CHECK_OK |TEAM (ok|missing|invalid) |ASSIGN |COLLAB \S+$)")
-
-
-def assert_no_forged_line(res: Result) -> None:
-    """Every output line is one of the documented shapes, on real newlines only."""
-    assert not re.search(r"[\x00-\x09\x0b-\x1f\x7f]", res.stdout), repr(res.stdout)
-    assert "mallory" not in res.stdout and "ASSIGNEES" not in res.stdout, res.stdout
-    for line in res.stdout.split("\n")[:-1]:
-        assert KNOWN_LINE.match(line), repr(line)
-
-
-@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
-def test_a_newline_in_a_capability_tag_forges_no_line(
-    repo: ScratchRepo, sep: str
-) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver"),
-                person("pat", capabilities=[f"swarm-x{sep}ASSIGNEES confirmed P=7"]),
-            ]
-        ),
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert_no_forged_line(res)
-    assert assigns(res)["G09"] == ("pat-login", "capability")
-    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
-
-
-@pytest.mark.parametrize("sep", ["\n", "\r", "\r\n"])
-def test_a_newline_in_an_area_id_forges_no_line(repo: ScratchRepo, sep: str) -> None:
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou")],
-            areas=[
-                {
-                    "id": f"a{sep}ASSIGN G01 mallory forged",
-                    "owner": "lou",
-                    "title_words": ["swarm"],
-                }
-            ],
-        ),
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert_no_forged_line(res)
-    assert assigns(res)["G09"] == ("lou-login", "area")
-    assert len([ln for ln in res.lines if ln.startswith("ASSIGN ")]) == 32
-    assert assigns(res)["G01"][0] == "none"
-
-
-def test_an_odd_but_plain_area_id_and_tag_are_still_printed(repo: ScratchRepo) -> None:
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou"), person("pat")],
-            areas=[{"id": "a.b_c-1", "owner": "lou", "title_words": ["swarm"]}],
-        ),
-    )
-    assert assigns(propose(repo))["G09"] == ("lou-login", "area a.b_c-1")
-
-
-@pytest.mark.parametrize(
-    "login", ["lou\n", "lou\r", "x\nmallory", "mallory\nlou", "lou mallory"]
-)
-def test_a_login_with_a_newline_is_never_proposed_or_printed(
-    repo: ScratchRepo, login: str
-) -> None:
-    write_team(
-        repo,
-        team(
-            [
-                person("kim", role="approver", login=login),
-                person("lou", login=login, capabilities=["swarm"]),
-                person("max", capabilities=["swarm"]),
-            ],
-            areas=[{"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]}],
-        ),
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert_no_forged_line(res)
-    got = assigns(res)
-    assert got["parent"][0] == "none" and "no active approver" in got["parent"][1]
-    assert got["G09"] == ("max-login", "capability swarm")
-    assert not [ln for ln in res.lines if ln == "lou"], res.stdout
-
-
-def test_collaborator_logins_with_a_newline_are_skipped_not_split(
-    repo: ScratchRepo,
-) -> None:
-    push = {"push": True}
-    repo.gh.on(
-        r"^api repos/acme/widgets/collaborators",
-        stdout=[
-            {"login": "lou\n", "permissions": push},
-            {"login": "x\nmallory", "permissions": push},
-            {"login": "pushy", "permissions": push},
-            {"login": "mallory\r", "permissions": push},
-            {"login": 5, "permissions": push},
-        ],
-    )
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert_no_forged_line(res)
-    assert [ln for ln in res.lines if ln.startswith("COLLAB ")] == ["COLLAB pushy"]
-
-
-def test_a_running_login_with_a_newline_is_refused(repo: ScratchRepo) -> None:
-    repo.gh.on(r"^api user", stdout="relu\nmallory\n")
-    res = propose(repo)
-    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
-
-
-# ---------------------------------------------------------------------------
-# Human rows
-# ---------------------------------------------------------------------------
-
-
-def test_human_row_is_never_proposed(repo: ScratchRepo) -> None:
-    person_only = "### Tier C\n#### [PERSON] open the app\n#### [PERSON] paste it\n"
-    mixed = "### Tier C\n#### [PERSON] open the app\n#### Step 2\n"
-    x = repo.commit(
-        repo.roles.development,
-        {
-            "docs/testing/release/G09-swarm.md": person_only,
-            "docs/testing/release/G13-research.md": mixed,
-        },
-        "add step files",
-    )
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou"), person("pat")],
-            areas=[
-                {"id": "swarm-area", "owner": "lou", "title_words": ["swarm"]},
-                {"id": "res", "owner": "pat", "title_words": ["research"]},
-            ],
-        ),
-    )
-    res = propose(repo, commit=x)
-    assert res.code == 0, (res.stdout, res.stderr)
-    got = assigns(res)
-    assert got["G09"][0] == "none" and got["G09"][1].startswith("human row")
-    assert got["G13"][0] == "pat-login"  # one step needs no person: not human
-    assert "lou-login" not in res.stdout
-
-
 # ---------------------------------------------------------------------------
 # The lookup of the open candidate parent (D4.2)
 # ---------------------------------------------------------------------------
 
 
-def test_confirmed_block_prints_assignees_confirmed_and_runs_no_check(
-    repo: ScratchRepo,
-) -> None:
-    repo.push_branch(
-        repo.roles.staging, repo.x
-    )  # check would refuse already_on_staging
-    repo.fetch()
-    list_issues(repo, parent_issue(41, body_block=block({"G01": "lou-login"})))
-    before = (repo.local_refs(), repo.remote_refs())
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert res.stdout == "ASSIGNEES confirmed P=41\n"
-    assert res.stderr == ""
-    calls = repo.gh.calls()
-    assert not any("git/ref/heads" in " ".join(c) for c in calls)  # check not run
-    assert not any(c[0] == "fetch" for c in repo.git_calls())
-    assert calls[0] == ["api", "user", "-q", ".login"]
-    assert calls[1] == [
-        "issue",
-        "list",
-        "--repo",
-        REPO_SLUG,
-        "--state",
-        "open",
-        "--limit",
-        "500",
-        "--json",
-        "number,title,body,author",
-    ]
-    assert (repo.local_refs(), repo.remote_refs()) == before
-    assert_read_only(repo)
-
-
-def test_a_full_500_issue_list_refuses_instead_of_reporting_no_candidate(
-    repo: ScratchRepo,
-) -> None:
-    repo.push_branch(repo.roles.staging, repo.x)
-    # 500 strangers' issues fill the cap; a real parent could be the 501st and be cut off.
-    list_issues(repo, *[parent_issue(i, author="mallory") for i in range(1, 501)])
-    res = propose(repo)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE gh_failed: "), res.line
-    assert "500" in res.line
-    assert res.stderr == ""
-
-
-def test_same_staging_without_a_parent_is_a_check_refusal(repo: ScratchRepo) -> None:
-    repo.push_branch(repo.roles.staging, repo.x)
-    res = propose(repo)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE already_on_staging: ")
-    assert res.stderr == ""
-
-
-def test_stranger_lookalike_parent_is_ignored(repo: ScratchRepo) -> None:
-    repo.push_branch(repo.roles.staging, repo.x)
-    list_issues(
-        repo,
-        parent_issue(41, body_block=block({"G01": "mallory"}), author="mallory"),
-    )
-    res = propose(repo)
-    assert "ASSIGNEES" not in res.stdout
-    assert res.line.startswith("REFUSE already_on_staging: ")  # the check did run
-
-
-@pytest.mark.parametrize(
-    "lookalike",
-    [
-        {"title": "candidate 1234567"},
-        {"marker": False},
-    ],
-)
-def test_lookalike_without_the_title_or_marker_is_ignored(
-    repo: ScratchRepo, lookalike: dict
-) -> None:
-    write_team(repo, team([person("kim", role="approver")]))
-    list_issues(
-        repo, parent_issue(41, body_block=block({"G01": "lou-login"}), **lookalike)
-    )
-    res = propose(repo)
-    assert "ASSIGNEES" not in res.stdout
-    assert any(line.startswith("TEAM ok ") for line in res.lines)
-
-
-@pytest.mark.parametrize(
-    "bad_block",
-    [
-        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login",
-        "<!-- sc:release-testing assignees confirmed\nG01 lou-login\n-->",
-        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou login\n-->",
-        "<!-- sc:release-testing assignees\nparent kim-login\n-->",
-        "<!-- sc:release-testing assignees confirmed\nparent -\nG01 lou-login\n-->",
-        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nparent lou-login\n-->",
-        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\nG01 -\n-->",
-        # no closing line, and only text that fits the line shape after the block
-        "<!-- sc:release-testing assignees confirmed\nparent kim-login\nG01 lou-login\n\nG02 max\nG03 -",
-    ],
-)
-def test_block_that_is_not_confirmed_or_not_well_formed_does_not_count(
-    repo: ScratchRepo, bad_block: str
-) -> None:
-    write_team(repo, team([person("kim", role="approver")]))
-    list_issues(repo, parent_issue(41, body_block=bad_block))
-    res = propose(repo)
-    assert "ASSIGNEES" not in res.stdout
-    assert any(line.startswith("TEAM ok ") for line in res.lines)
-
-
-def test_open_parent_without_a_block_still_asks(repo: ScratchRepo) -> None:
-    write_team(repo, team([person("kim", role="approver")]))
-    list_issues(repo, parent_issue(41))
-    res = propose(repo)
-    assert res.code == 0
-    assert "ASSIGNEES" not in res.stdout
-    assert assigns(res)["parent"][0] == "kim-login"
-
-
-def test_two_open_candidate_parents_are_refused(repo: ScratchRepo) -> None:
-    list_issues(repo, parent_issue(41), parent_issue(42))
-    res = propose(repo)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE candidate_open: ")
-    assert "#41" in res.line and "#42" in res.line
-
-
-def test_gh_failures_are_refusals(repo: ScratchRepo) -> None:
-    repo.gh.fail(r"^api user", stderr="gh: bad credentials")
-    res = propose(repo)
-    assert res.code == 1 and res.line.startswith("REFUSE gh_failed: ")
-
-
-@pytest.mark.parametrize("sub", ["propose", "open", "rows"])
+@pytest.mark.parametrize("sub", ["open", "rows"])
 def test_an_origin_that_is_the_upstream_project_is_refused(
     repo: ScratchRepo, sub: str
 ) -> None:
     extra = {
-        "propose": ["--commit", repo.x],
         "open": ["--commit", repo.x],
         "rows": ["--parent", "41", "--commit", repo.x],
     }[sub]
@@ -861,29 +139,8 @@ def test_an_origin_that_is_the_upstream_project_is_refused(
 # ---------------------------------------------------------------------------
 
 
-def test_propose_writes_nothing(repo: ScratchRepo) -> None:
-    write_team(repo, team([person("kim", role="approver")]))
-    list_issues(repo, parent_issue(41))
-    before = (repo.local_refs(), repo.remote_refs())
-    res = propose(repo)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert repo.gh.calls(), "the fake gh recorded no call"
-    assert_read_only(repo)
-    assert (repo.local_refs(), repo.remote_refs()) == before
-
-
-@pytest.mark.parametrize(
-    "drop", ["--commit", "--development", "--staging", "--release"]
-)
-def test_a_missing_argument_is_a_usage_error(repo: ScratchRepo, drop: str) -> None:
-    res = propose(repo, drop=drop)
-    assert res.code == 2 and res.stdout == ""
-    assert f"missing {drop}" in res.stderr
-    assert repo.gh.calls() == []
-
-
 def test_usage_errors_for_the_dispatcher_and_unknown_flags(repo: ScratchRepo) -> None:
-    for args in ([], ["frobnicate"], ["propose", "--nope", "x"], ["propose", "--team"]):
+    for args in ([], ["frobnicate"], ["propose"], ["open", "--nope", "x"]):
         res = repo.run(FILE_TESTS, *args)
         assert res.code == 2 and res.stdout == "", args
         assert "usage: file-tests.sh" in res.stderr
@@ -902,128 +159,11 @@ def test_script_is_executable_and_has_no_forbidden_text() -> None:
 
 
 # ---------------------------------------------------------------------------
-# The assignee block: one writer, one reader (reused by open and rows)
-# ---------------------------------------------------------------------------
-
-
-def _bash(snippet: str, *args: str, stdin: str = "") -> subprocess.CompletedProcess:
-    return subprocess.run(
-        [str(BASH), "-c", f'source "{FILE_TESTS}"; {snippet}', "t", *args],
-        input=stdin,
-        text=True,
-        capture_output=True,
-        timeout=30,
-    )
-
-
-def test_block_round_trips_through_render_and_read(tmp_path: Path) -> None:
-    table = tmp_path / "table.txt"
-    table.write_text(
-        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n", encoding="utf-8"
-    )
-    shown = _bash('render_assignee_block "$1"', str(table))
-    assert shown.returncode == 0, shown.stderr
-    assert shown.stdout == block({"G01": "lou-login", "G09": "-", "C1": "max"}) + "\n"
-    body = f"## Heading\ntext\n{shown.stdout}more text\n"
-    back = _bash("read_assignee_block", stdin=body)
-    assert back.returncode == 0, back.stderr
-    assert back.stdout == table.read_text(encoding="utf-8")
-
-
-def test_render_refuses_a_table_without_a_parent_line(tmp_path: Path) -> None:
-    table = tmp_path / "table.txt"
-    table.write_text("G01 lou-login\n", encoding="utf-8")
-    assert _bash('render_assignee_block "$1"', str(table)).returncode == 1
-
-
-def test_read_accepts_crlf_bodies() -> None:
-    body = block({"G01": "lou-login"}).replace("\n", "\r\n") + "\r\n"
-    res = _bash("read_assignee_block", stdin=body)
-    assert res.returncode == 0 and res.stdout == "parent kim-login\nG01 lou-login\n"
-
-
-OPEN_LINE = "<!-- sc:release-testing assignees confirmed"
-
-
-@pytest.mark.parametrize(
-    "body",
-    [
-        f"{OPEN_LINE}\nparent -\nG01 lou-login\n-->\n",
-        f"{OPEN_LINE}\nparent kim-login\nparent lou-login\n-->\n",
-        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 lou-login\n-->\n",
-        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG01 -\n-->\n",
-        f"{OPEN_LINE}\nG01 lou-login\n-->\n",
-        # no closing line: the lines after the opening fit the line shape, nothing closes it
-        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\nG02 max\n",
-        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n\nmore text\nG02 max\n",
-        f"{OPEN_LINE}\nparent kim-login\nG01 lou-login\n--> \n",
-    ],
-)
-def test_read_refuses_a_block_that_is_not_confirmed_closed_and_unique(
-    body: str,
-) -> None:
-    res = _bash("read_assignee_block", stdin=body)
-    assert res.returncode == 1 and res.stdout == "", (body, res.stdout)
-
-
-@pytest.mark.parametrize(
-    "table",
-    [
-        "parent kim-login\nG01 lou-login\n-->\nG02 max\n",  # a closing line inside
-        "parent -\nG01 lou-login\n",
-        "parent kim-login\nparent lou-login\n",
-        "parent kim-login\nG01 lou-login\nG01 max\n",
-        "parent kim-login\nG01 lou login\n",  # a malformed row
-        "parent kim-login\nG01\n",
-        "parent kim-login\ng01 lou-login\n",
-        "parent kim-login\nG01 -lou\n",  # a login that fails the login rule
-        "parent kim-login\nG01 lou_login\n",
-        "parent kim-login\n\nG01 lou-login\n",  # an empty line
-        "G01 lou-login\n",
-        "",
-    ],
-)
-def test_render_refuses_a_table_that_does_not_read_back_identically(
-    tmp_path: Path, table: str
-) -> None:
-    path = tmp_path / "table.txt"
-    path.write_text(table, encoding="utf-8")
-    res = _bash('render_assignee_block "$1"', str(path))
-    assert res.returncode == 1 and res.stdout == "", (table, res.stdout)
-
-
-@pytest.mark.parametrize(
-    "table",
-    [
-        "parent kim-login\nG01 lou-login\nG09 -\nC1 max\n",
-        "parent kim-login\nG09 lou-login\nG09C -\nG10 -\n",
-        "parent kim-login\n",
-    ],
-)
-def test_render_then_read_gives_the_same_table(tmp_path: Path, table: str) -> None:
-    path = tmp_path / "table.txt"
-    path.write_text(table, encoding="utf-8")
-    shown = _bash('render_assignee_block "$1"', str(path))
-    assert shown.returncode == 0, shown.stderr
-    back = _bash("read_assignee_block", stdin=f"text\n{shown.stdout}text\n")
-    assert back.returncode == 0 and back.stdout == table
-    again = tmp_path / "again.txt"
-    again.write_text(back.stdout, encoding="utf-8")
-    assert _bash('render_assignee_block "$1"', str(again)).stdout == shown.stdout
-
-
-# ---------------------------------------------------------------------------
-# open (Task 11: D4.2, D4.5 parent column, D4.6 assignee block, D13 item 3a)
+# open (D4.2, D4.5 parent column, unassigned issues)
 # ---------------------------------------------------------------------------
 
 PARENT_TEMPLATE = SKILL_DIR / "templates" / "parent-body.md"
 NEW_P = 57
-TABLE = "parent kim-login\nG01 lou-login\nG09 -\n"
-COLLABORATORS_OF_REPO = [
-    {"login": "kim-login", "permissions": {"push": True}},
-    {"login": "lou-login", "permissions": {"push": True, "admin": False}},
-    {"login": "reader", "permissions": {"push": False, "pull": True}},
-]
 TRIGGER = "issue-watch:trigger"
 CLOSING = "<!-- sc:issue:create template=issue-feature-simple -->"
 
@@ -1036,14 +176,9 @@ def prep(repo: ScratchRepo) -> FakePrepare:
 
 
 def created_body(repo: ScratchRepo, x: str) -> str:
-    """The body the script must create: the template with its three slots filled."""
+    """The body the script must create: the template with its two slots filled."""
     text = PARENT_TEMPLATE.read_text(encoding="utf-8")
-    filled = block({"G01": "lou-login", "G09": "-"})
-    return (
-        text.replace("{{COMMIT}}", x)
-        .replace("{{STAGING}}", repo.roles.staging)
-        .replace("{{ASSIGNEES}}", filled)
-    )
+    return text.replace("{{COMMIT}}", x).replace("{{STAGING}}", repo.roles.staging)
 
 
 def view_json(
@@ -1076,7 +211,6 @@ def existing(
 
 def arm(repo: ScratchRepo, *, view: dict | None = None) -> None:
     """The answers of a repository where the parent can be created and read back."""
-    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS_OF_REPO)
     repo.gh.on(
         r"^api repos/acme/widgets/issue-types",
         stdout=[{"name": "Task"}, {"name": "Test"}],
@@ -1091,25 +225,16 @@ def arm(repo: ScratchRepo, *, view: dict | None = None) -> None:
     )
 
 
-def assignees_file(repo: ScratchRepo, text: str = TABLE) -> Path:
-    path = repo.root / "assignees.txt"
-    path.write_text(text, encoding="utf-8")
-    return path
-
-
 def run_open(
     repo: ScratchRepo,
     *extra: str,
     commit: str | bool | None = True,
-    table: str | None = TABLE,
 ) -> Result:
     args = ["open", *repo.roles.args()]
     if commit is True:
         commit = repo.x
     if commit:
         args += ["--commit", str(commit)]
-    if table is not None:
-        args += ["--assignees", str(assignees_file(repo, table))]
     return repo.run(FILE_TESTS, *args, *extra)
 
 
@@ -1170,13 +295,12 @@ def test_open_creates_the_parent_and_prints_state_new(
         f"[RELEASE TEST] candidate {repo.x[:7]}",
         "--body-file",
     ]
-    # the body: the template with the three slots filled, the candidate marker and the block
+    # the body: the template with its slots filled and the candidate marker
     (sent,) = repo.gh.bodies()
     assert sent["argv"] == create
     assert sent["body"] == created_body(repo, repo.x)
     assert "{{" not in sent["body"]
     assert f"<!-- sc:release-testing candidate X={repo.x} -->\n" in sent["body"]
-    assert block({"G01": "lou-login", "G09": "-"}) in sent["body"]
     assert f"promoted to {repo.roles.staging} for testing" in sent["body"]
     assert_open_writes_at_most_the_parent(repo, 1)
 
@@ -1194,8 +318,7 @@ def test_open_runs_the_settings_pass_with_the_call_line_of_d45(
         "--issue",
         str(NEW_P),
         "--no-label",
-        "--assignee",
-        "kim-login",
+        "--no-assign",
         "--priority",
         "high",
         "--complexity",
@@ -1238,16 +361,16 @@ def test_open_with_an_open_parent_of_the_same_x_runs_the_pass_again(
     arm(repo)
     list_issues(repo, existing(repo, 41, repo.x))
     repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
-    res = run_open(repo, commit=commit, table=None)
+    res = run_open(repo, commit=commit)
     assert res.code == 0, (res.stdout, res.stderr)
     assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
     (call,) = prep.calls()
     assert call[call.index("--issue") + 1] == "41"
-    assert call[call.index("--assignee") + 1] == "kim-login"  # from the parent's block
+    assert "--no-assign" in call and [a for a in call if a.startswith("--ass")] == []
     assert_open_writes_at_most_the_parent(repo, 0)
     flat = [" ".join(c) for c in repo.gh.calls()]
     assert not any("git/ref/heads" in c for c in flat)  # check not run
-    assert not any("collaborators" in c for c in flat)
+    assert not any("collaborators" in c for c in flat)  # no collaborator is looked up
 
 
 def test_open_finishes_a_parent_whose_first_settings_pass_failed(
@@ -1255,7 +378,7 @@ def test_open_finishes_a_parent_whose_first_settings_pass_failed(
 ) -> None:
     arm(repo)
     prep.reply(
-        "prepared: assignee @kim-login\n"
+        "prepared: Status Backlog\n"
         "not set: Iteration current: no iteration covers today\n"
         "prepare: partial\n"
     )
@@ -1267,7 +390,7 @@ def test_open_finishes_a_parent_whose_first_settings_pass_failed(
     ]
     # the parent exists now: a rerun finds it, runs the pass again, and still fails
     list_issues(repo, existing(repo, NEW_P, repo.x))
-    second = run_open(repo, table=None)
+    second = run_open(repo)
     assert second.code == 1
     assert second.lines == [
         "UNSET parent Iteration current: no iteration covers today",
@@ -1276,7 +399,7 @@ def test_open_finishes_a_parent_whose_first_settings_pass_failed(
     assert len(prep.calls()) == 2
     # and once the setting can be made, the third run is clean
     prep.reply(PREPARE_COMPLETE)
-    third = run_open(repo, table=None)
+    third = run_open(repo)
     assert third.code == 0 and third.stdout == f"PARENT {NEW_P} X={repo.x} state=open\n"
     assert len(prep.calls()) == 3
     assert_open_writes_at_most_the_parent(repo, 1)  # one create over the three runs
@@ -1302,7 +425,7 @@ def test_open_accepts_a_short_commit_that_starts_the_parents_x(
     arm(repo)
     list_issues(repo, existing(repo, 41, repo.x))
     repo.gh.on(r"^issue view 41 ", stdout=view_json(created_body(repo, repo.x)))
-    res = run_open(repo, commit=repo.x[:9].upper(), table=None)
+    res = run_open(repo, commit=repo.x[:9].upper())
     assert res.stdout == f"PARENT 41 X={repo.x} state=open\n"
 
 
@@ -1331,20 +454,20 @@ def test_open_ignores_a_parent_of_another_author(
     assert_open_writes_at_most_the_parent(repo, 1)
 
 
-def test_open_refuses_an_open_parent_without_the_assignee_block(
-    repo: ScratchRepo, prep: FakePrepare
+@pytest.mark.parametrize(
+    "lookalike", [{"title": "candidate 1234567"}, {"marker": False}]
+)
+def test_open_ignores_a_lookalike_without_the_title_or_the_marker(
+    repo: ScratchRepo, prep: FakePrepare, lookalike: dict
 ) -> None:
     arm(repo)
-    bare = created_body(repo, repo.x).replace(
-        block({"G01": "lou-login", "G09": "-"}), ""
-    )
-    list_issues(repo, existing(repo, 41, repo.x, body=bare))
-    res = run_open(repo, table=None)
-    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
-    assert prep.calls() == []
+    list_issues(repo, parent_issue(41, **lookalike))
+    res = run_open(repo)
+    assert res.code == 0, (res.stdout, res.stderr)
+    assert res.stdout == f"PARENT {NEW_P} X={repo.x} state=new\n"
 
 
-# -- the check, the assignee table ------------------------------------------------
+# -- the check ----------------------------------------------------------------------
 
 
 def test_open_stops_at_a_refusal_of_check_and_writes_nothing(
@@ -1360,76 +483,6 @@ def test_open_stops_at_a_refusal_of_check_and_writes_nothing(
     assert not any("collaborators" in " ".join(c) for c in repo.gh.calls())
 
 
-def test_open_without_assignees_is_no_assignees(
-    repo: ScratchRepo, prep: FakePrepare
-) -> None:
-    arm(repo)
-    res = run_open(repo, table=None)
-    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
-    assert prep.calls() == []
-    assert_open_writes_at_most_the_parent(repo, 0)
-
-
-@pytest.mark.parametrize(
-    "table",
-    [
-        "G01 lou-login\n",  # no parent line
-        "parent -\nG01 lou-login\n",
-        "parent kim-login\nG01 lou login\n",  # not a well-formed line
-        "parent kim-login\nG01 lou-login\nG01 -\n",  # a row twice
-        "parent kim-login\n-->\nG02 lou-login\n",  # a closing line inside
-        "",
-    ],
-)
-def test_open_with_a_table_that_is_not_well_formed_is_no_assignees(
-    repo: ScratchRepo, prep: FakePrepare, table: str
-) -> None:
-    arm(repo)
-    res = run_open(repo, table=table)
-    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: "), res.stdout
-    assert_open_writes_at_most_the_parent(repo, 0)
-
-
-def test_open_with_a_missing_assignees_file_is_no_assignees(
-    repo: ScratchRepo, prep: FakePrepare
-) -> None:
-    arm(repo)
-    res = run_open(repo, "--assignees", str(repo.root / "nope.txt"), table=None)
-    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
-    assert_open_writes_at_most_the_parent(repo, 0)
-
-
-@pytest.mark.parametrize(
-    ("table", "named"),
-    [
-        ("parent kim-login\nG01 mallory\n", ["mallory"]),
-        ("parent kim-login\nG01 reader\n", ["reader"]),  # listed, but no push
-        ("parent mallory\nG01 lou-login\n", ["mallory"]),
-        ("parent kim-login\nG01 mallory\nG02 reader\nG03 -\n", ["mallory", "reader"]),
-    ],
-)
-def test_open_refuses_a_login_that_is_not_a_collaborator_with_push(
-    repo: ScratchRepo, prep: FakePrepare, table: str, named: list[str]
-) -> None:
-    arm(repo)
-    res = run_open(repo, table=table)
-    assert res.code == 1, (res.stdout, res.stderr)
-    assert res.line.startswith("REFUSE assignee_refused: ")
-    for login in named:
-        assert login in res.line
-    assert "lou-login" not in res.line and "kim-login" not in res.line
-    assert prep.calls() == []
-    assert_open_writes_at_most_the_parent(repo, 0)
-
-
-def test_open_compares_logins_without_regard_to_case(
-    repo: ScratchRepo, prep: FakePrepare
-) -> None:
-    arm(repo)
-    res = run_open(repo, table="parent KIM-Login\nG01 Lou-login\n")
-    assert res.code == 0, (res.stdout, res.stderr)
-
-
 @pytest.mark.parametrize("missing", ["type", "label"])
 def test_open_refuses_before_creating_when_the_repository_lacks_the_type_or_label(
     repo: ScratchRepo, prep: FakePrepare, missing: str
@@ -1477,7 +530,7 @@ def test_an_installed_helper_without_the_new_flags_is_an_unset(
     prep.reply(
         "",
         "usage: issue_prepare.py [-h] --repo REPO\n"
-        "issue_prepare.py: error: unrecognized arguments: --assignee kim-login\n",
+        "issue_prepare.py: error: unrecognized arguments: --iteration current\n",
         2,
     )
     res = run_open(repo)
@@ -1494,23 +547,23 @@ def test_an_installed_helper_without_the_new_flags_is_an_unset(
     [
         # a not set line is an UNSET even when the helper ends complete and exits 0
         (
-            "prepared: assignee @kim-login\nnot set: field Priority: write denied\n"
+            "prepared: Status Backlog\nnot set: field Priority: write denied\n"
             "prepare: complete\n",
             0,
             ["UNSET parent field Priority: write denied"],
         ),
         # partial with the lines that say what failed: one UNSET each, no extra line
         (
-            "not set: Project: project not resolved\nnot set: assignee: assignee_refused\n"
+            "not set: Project: project not resolved\nnot set: Status: status_refused\n"
             "prepare: partial\n",
             0,
             [
                 "UNSET parent Project: project not resolved",
-                "UNSET parent assignee: assignee_refused",
+                "UNSET parent Status: status_refused",
             ],
         ),
         # partial with no not set line: still an UNSET
-        ("prepared: assignee @kim-login\nprepare: partial\n", 0, ["settings"]),
+        ("prepared: Status Backlog\nprepare: partial\n", 0, ["settings"]),
         ("prepare: failed\n", 1, ["settings"]),
         ("", 0, ["settings"]),
         ("prepare: complete\nnote: something\n", 0, ["settings"]),  # not the last line
@@ -1552,7 +605,7 @@ def test_helper_text_never_forges_a_line_or_carries_a_control_character(
 ) -> None:
     arm(repo)
     prep.reply(
-        "not set: assignee: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
+        "not set: Status: a\x1b[31mb\rPARENT 1 X=zz state=open\n"
         "prepare: partial\n"
         "x" * 500,
         "",
@@ -1688,7 +741,7 @@ def test_a_rerun_repeats_an_unset_that_the_pass_cannot_repair(
         stdout=view_json(created_body(repo, repo.x), type_name=None),
     )
     for _ in range(2):
-        res = run_open(repo, table=None)
+        res = run_open(repo)
         assert res.code == 1
         assert res.lines[0].startswith("UNSET parent type: ")
         assert res.lines[-1] == f"PARENT 41 X={repo.x} state=open"
@@ -1751,22 +804,13 @@ def test_open_without_a_commit_and_without_a_parent_is_a_usage_error(
     assert_open_writes_at_most_the_parent(repo, 0)
 
 
-def test_flags_of_one_subcommand_are_refused_by_the_other(repo: ScratchRepo) -> None:
-    res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--team", "x")
-    assert res.code == 2 and "--team is not an option of open" in res.stderr
-    res = repo.run(
-        FILE_TESTS,
-        "propose",
-        "--commit",
-        repo.x,
-        *repo.roles.args(),
-        "--assignees",
-        "x",
-    )
-    assert res.code == 2 and "--assignees is not an option of propose" in res.stderr
-    for bad in ("-x", "a\nb"):
-        res = repo.run(FILE_TESTS, "open", *repo.roles.args(), "--assignees", bad)
-        assert res.code == 2 and res.stdout == ""
+def test_the_assignment_flags_and_propose_are_gone(repo: ScratchRepo) -> None:
+    for flag in ("--team", "--assignees"):
+        for sub in ("open", "rows"):
+            res = repo.run(FILE_TESTS, sub, *repo.roles.args(), flag, "x")
+            assert res.code == 2 and res.stdout == "", (sub, flag)
+    res = repo.run(FILE_TESTS, "propose", "--commit", repo.x, *repo.roles.args())
+    assert res.code == 2 and "unknown subcommand: propose" in res.stderr
 
 
 def test_the_script_names_the_trigger_label_once_and_runs_the_helper_through_uv() -> (
@@ -1776,32 +820,11 @@ def test_the_script_names_the_trigger_label_once_and_runs_the_helper_through_uv(
     assert text.count(TRIGGER) == 1
     assert "uv run --no-project python" in text
     assert text.count("RELEASE_TESTING_PREPARE_SCRIPT") >= 2  # documented, then read
-    # nothing untrusted reaches a sed or awk program: the one awk program of the block
-    # reader takes constants, and no sed program is used at all
+    # nothing untrusted reaches a sed program: none is used at all
     assert not re.search(r"\bsed\b", text.split("set -u -o pipefail")[1])
     assert "~/.claude/skills/sc-issue-protocol/scripts/" in text
 
 
-def test_read_consumes_all_of_its_input_so_a_long_body_never_breaks_the_pipe() -> None:
-    # An awk that exited at the closing line would let the writer of a long body die of
-    # SIGPIPE, which pipefail turns into "no block" (seen as a rare failure of open).
-    body = block({"G01": "lou-login"}) + "\n" + "filler line\n" * 40000
-    res = _bash("read_assignee_block", stdin=body)
-    assert res.returncode == 0, res.stderr
-    assert res.stdout == "parent kim-login\nG01 lou-login\n"
-    # the same for a second block after the first: only the first one counts
-    twice = block({"G01": "lou-login"}) + "\n" + block({"G01": "max"}) + "\n"
-    assert _bash("read_assignee_block", stdin=twice).stdout == res.stdout
-
-
-def test_parent_login_reads_the_whole_table() -> None:
-    res = _bash(
-        "parent_login", stdin="G01 lou-login\nparent kim-login\n" + "G02 -\n" * 30000
-    )
-    assert res.returncode == 0 and res.stdout == "kim-login\n"
-    assert _bash("parent_login", stdin="G01 lou-login\n").returncode == 1
-
-
 # ---------------------------------------------------------------------------
 # rows (Task 12: D4.3, D4.4, D4.5, D4.6, D13 items 3 and 3a)
 # ---------------------------------------------------------------------------
@@ -1862,7 +885,6 @@ DEFAULT_STEPS = {
     "XC-cross-cutting.md": XC_STEPS,
 }
 DEFAULT_IDS = ["G01", "G01C", "G02", "C1", "U1"]
-ROW_TABLE = {"G01": "lou-login", "G02": "-", "C1": "kim-login", "U1": "max-login"}
 STEP_DIR = "docs/testing/release"
 
 
@@ -1902,15 +924,11 @@ def make_world(
 
 def rows_parent(
     x: str,
-    table: dict[str, str] | None = None,
     *,
     author: str = ME,
     number: int = PARENT_N,
-    no_block: bool = False,
 ) -> dict:
     body = "## Feature Summary\nA candidate.\n"
-    if not no_block:
-        body += block(ROW_TABLE if table is None else table) + "\n"
     body += f"<!-- sc:release-testing candidate X={x} -->\n{CLOSING}\n"
     return {
         "number": number,
@@ -2003,13 +1021,12 @@ def setup_rows(
     *,
     rows: list[tuple] | None = None,
     steps: dict[str, str] | None = None,
-    table: dict[str, str] | None = None,
     ids: list[str] | None = None,
     parent: dict | None = None,
     **arm_kw: object,
 ) -> tuple[str, dict[str, int]]:
     x = make_world(repo, skill, rows, steps)
-    list_issues(repo, parent or rows_parent(x, table))
+    list_issues(repo, parent or rows_parent(x))
     return x, arm_rows(repo, ids, **arm_kw)  # type: ignore[arg-type]
 
 
@@ -2191,11 +1208,11 @@ def test_rows_runs_the_helper_after_all_rows_are_created(
         ]
 
     want = {
-        "G01": vec(101, ["--assignee", "lou-login"], "high", "medium"),
-        "G01C": vec(102, ["--assignee", "lou-login"], "high", "complex"),
+        "G01": vec(101, ["--no-assign"], "high", "medium"),
+        "G01C": vec(102, ["--no-assign"], "high", "complex"),
         "G02": vec(103, ["--no-assign"], "high", "simple"),
-        "C1": vec(104, ["--assignee", "kim-login"], "urgent", "simple"),
-        "U1": vec(105, ["--assignee", "max-login"], "high", "medium"),
+        "C1": vec(104, ["--no-assign"], "urgent", "simple"),
+        "U1": vec(105, ["--no-assign"], "high", "medium"),
     }
     for rid, args in want.items():
         got = calls[str(nums[rid])]
@@ -2203,21 +1220,6 @@ def test_rows_runs_the_helper_after_all_rows_are_created(
         assert got[-2] == "--out" and got[-1].endswith(f"prepare-{nums[rid]}.json")
 
 
-def test_rows_group_tier_c_row_takes_its_own_line_else_the_groups(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    table = {**ROW_TABLE, "G01C": "kim-login"}
-    x, nums = setup_rows(repo, skill, table=table)
-    assert run_rows(repo, skill, x).code == 0
-    calls = helper_args(prep)
-    assert calls[str(nums["G01C"])][
-        calls[str(nums["G01C"])].index("--assignee") + 1
-    ] == ("kim-login")
-    assert calls[str(nums["G01"])][calls[str(nums["G01"])].index("--assignee") + 1] == (
-        "lou-login"
-    )
-
-
 # -- the expansion on fixtures ---------------------------------------------------------
 
 
@@ -2391,7 +1393,7 @@ issue = args[args.index("--issue") + 1]
 with open(os.environ["SEL_CALLS"], "a", encoding="utf-8") as fh:
     fh.write(issue + "\n")
 out, code, err = json.loads(os.environ["SEL_BAD"]).get(
-    issue, ["prepared: assignee @x\nprepare: complete\n", 0, ""]
+    issue, ["prepared: Status Backlog\nprepare: complete\n", 0, ""]
 )
 sys.stdout.write(out)
 sys.stderr.write(err)
@@ -2420,7 +1422,7 @@ def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -
     [
         (
             (
-                "prepared: assignee @x\n"
+                "prepared: Status Backlog\n"
                 "not set: Iteration current: no iteration covers today\n"
                 "prepare: partial\n",
                 0,
@@ -2430,7 +1432,7 @@ def selective_prepare(repo: ScratchRepo, bad: dict[int, tuple[str, int, str]]) -
         ),
         (("prepare: partial\n", 0, ""), "UNSET G02 #103 settings: "),
         (
-            ("", 2, "unrecognized arguments: --assignee x\n"),
+            ("", 2, "unrecognized arguments: --iteration x\n"),
             "UNSET G02 #103 settings: ",
         ),
     ],
@@ -2531,45 +1533,7 @@ def test_rows_a_failed_view_is_an_unset_for_type_label_and_body(
     assert len(row_lines(res, "SET")) == 4
 
 
-# -- no_assignees, human rows, safety ---------------------------------------------------------
-
-
-def test_rows_without_an_assignee_block_refuses_before_any_create(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    x = make_world(repo, skill)
-    list_issues(repo, rows_parent(x, no_block=True))
-    arm_rows(repo)
-    res = run_rows(repo, skill, x)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE no_assignees: ")
-    assert creates(repo) == [] and prep.calls() == []
-    assert_rows_writes_only_the_creates(repo, 0)
-
-
-def test_rows_with_a_block_that_is_not_confirmed_is_no_assignees(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    x = make_world(repo, skill)
-    parent = rows_parent(x)
-    parent["body"] = parent["body"].replace(" confirmed", "")
-    list_issues(repo, parent)
-    arm_rows(repo)
-    res = run_rows(repo, skill, x)
-    assert res.code == 1 and res.line.startswith("REFUSE no_assignees: ")
-    assert creates(repo) == []
-
-
-def test_rows_a_row_with_no_line_in_the_block_refuses_naming_it(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    table = {k: v for k, v in ROW_TABLE.items() if k not in ("C1", "G02")}
-    x, _ = setup_rows(repo, skill, table=table)
-    res = run_rows(repo, skill, x)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE no_assignees: ")
-    assert " G02 C1;" in res.line or " G02 C1" in res.line
-    assert creates(repo) == [] and prep.calls() == []
+# -- human rows, safety ---------------------------------------------------------
 
 
 HUMAN_STEPS = """covers: cmd:person
@@ -2587,50 +1551,6 @@ HUMAN_ROWS = [
 ]
 
 
-@pytest.mark.parametrize("table", [{"G03": "-"}, {}])
-def test_rows_a_human_row_is_left_unassigned(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path, table: dict[str, str]
-) -> None:
-    x, nums = setup_rows(
-        repo,
-        skill,
-        rows=HUMAN_ROWS,
-        steps={"G03-p.md": HUMAN_STEPS},
-        table=table,
-        ids=["G03", "G03C"],
-    )
-    res = run_rows(repo, skill, x)
-    assert res.code == 0, (res.stdout, res.stderr)
-    assert [line.split()[1] for line in row_lines(res, "FILED")] == ["G03", "G03C"]
-    for n in nums.values():
-        args = helper_args(prep)[str(n)]
-        assert "--no-assign" in args and "--assignee" not in args
-        assert args[args.index("--complexity") + 1] == "complex"
-    titles = [c[c.index("--title") + 1] for c in creates(repo)]
-    assert titles == [
-        "[TEST G03] Person check (human) (candidate #41)",
-        "[TEST G03C] Person check (Tier C, live session) (human) (candidate #41)",
-    ]
-    for text in create_bodies(repo).values():
-        assert text.startswith("Runner: human\n")
-
-
-def test_rows_a_person_named_for_a_human_row_is_used(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    x, nums = setup_rows(
-        repo,
-        skill,
-        rows=HUMAN_ROWS,
-        steps={"G03-p.md": HUMAN_STEPS},
-        table={"G03": "lou-login"},
-        ids=["G03", "G03C"],
-    )
-    assert run_rows(repo, skill, x).code == 0
-    args = helper_args(prep)[str(nums["G03"])]
-    assert args[args.index("--assignee") + 1] == "lou-login"
-
-
 def test_rows_a_group_with_one_agent_step_is_not_human(
     repo: ScratchRepo, prep: FakePrepare, skill: Path
 ) -> None:
@@ -2640,7 +1560,6 @@ def test_rows_a_group_with_one_agent_step_is_not_human(
         skill,
         rows=HUMAN_ROWS,
         steps=steps,
-        table={"G03": "lou-login"},
         ids=["G03", "G03C"],
     )
     assert run_rows(repo, skill, x).code == 0
@@ -2811,8 +1730,7 @@ def test_rows_more_than_100_rows_refuses_before_any_create(
             f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
         )
     }
-    table = {i: "-" for i in ids}
-    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
+    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, ids=ids)
     res = run_rows(repo, skill, x)
     assert res.code == 1
     assert res.line.startswith(
@@ -2821,28 +1739,6 @@ def test_rows_more_than_100_rows_refuses_before_any_create(
     assert creates(repo) == []
 
 
-def test_rows_one_hundred_rows_pass_the_cap(
-    repo: ScratchRepo, prep: FakePrepare, skill: Path
-) -> None:
-    ids = [f"C{k}" for k in range(1, 101)]
-    rows = [
-        (i, f"Check {i}", "", "XC-cross-cutting.md", "**", "no", "Simple") for i in ids
-    ]
-    steps = {
-        "XC-cross-cutting.md": "".join(
-            f"#### row: {i}\n**Expected result:** ok\n\n" for i in ids
-        )
-    }
-    # the 100th row has no line in the block: the run gets past the cap and stops there,
-    # which keeps the test fast (nothing is created)
-    table = {i: "-" for i in ids[:-1]}
-    x, _ = setup_rows(repo, skill, rows=rows, steps=steps, table=table, ids=ids)
-    res = run_rows(repo, skill, x)
-    assert res.code == 1
-    assert res.line.startswith("REFUSE no_assignees: ") and " C100;" in res.line
-    assert creates(repo) == []
-
-
 # -- failures of gh ------------------------------------------------------------------------------------
 
 
@@ -3034,7 +1930,7 @@ def test_rows_helper_and_gh_text_never_forge_a_line(
         repo,
         {
             nums["G01"]: (
-                "not set: assignee: a\x1b[31mb\rFILED G09 #1\n"
+                "not set: Status: a\x1b[31mb\rFILED G09 #1\n"
                 "ROWS filed=0 exists=0 orphan=0 unset=0\n" + "x" * 500,
                 0,
                 "",
@@ -3078,13 +1974,8 @@ def test_rows_usage_errors(repo: ScratchRepo, prep: FakePrepare, skill: Path) ->
     for drop in ("--commit", "--development", "--staging", "--release"):
         res = run_rows(repo, skill, x, drop=drop)
         assert res.code == 2 and f"missing {drop}" in res.stderr, drop
-    res = run_rows(repo, skill, x, "--team", "f")
-    assert res.code == 2 and "--team is not an option of rows" in res.stderr
-    res = run_rows(repo, skill, x, "--assignees", "f")
-    assert res.code == 2 and "--assignees is not an option of rows" in res.stderr
-    for sub in ("open", "propose"):
-        res = repo.run(FILE_TESTS, sub, "--parent", "41", *repo.roles.args())
-        assert res.code == 2 and f"--parent is not an option of {sub}" in res.stderr
+    res = repo.run(FILE_TESTS, "open", "--parent", "41", *repo.roles.args())
+    assert res.code == 2 and "--parent is not an option of open" in res.stderr
     assert repo.gh.calls() == []
 
 
@@ -3122,40 +2013,6 @@ def write_catalogue(skill: Path, *, pad: int, rows: int = 6) -> int:
     return len(text.encode("utf-8"))
 
 
-def propose_with(repo: ScratchRepo, skill: Path) -> Result:
-    return repo.run(
-        skill / "scripts" / "file-tests.sh",
-        "propose",
-        "--commit",
-        repo.x,
-        *repo.roles.args(),
-    )
-
-
-def test_propose_prints_the_same_assign_lines_for_rows_larger_than_one_argument(
-    repo: ScratchRepo, skill: Path
-) -> None:
-    # collaborators are stubbed only in case the proposal falls back to listing them
-    repo.gh.on(r"^api repos/acme/widgets/collaborators", stdout=COLLABORATORS)
-    write_team(
-        repo,
-        team(
-            [person("kim", role="approver"), person("lou")],
-            areas=[{"id": "checks", "owner": "lou", "title_words": ["check"]}],
-        ),
-    )
-    small_size = write_catalogue(skill, pad=0)
-    small = propose_with(repo, skill)
-    assert small.code == 0, (small.stdout, small.stderr)
-    assert assigns(small)["C6"] == ("lou-login", "area checks")
-    big_size = write_catalogue(skill, pad=40_000)
-    assert small_size < ARG_LIMIT < big_size
-    big = propose_with(repo, skill)
-    assert big.code == 0, (big.stdout[-600:], big.stderr[-600:])
-    assert any(line.startswith("TEAM ok ") for line in big.lines), big.lines
-    assert assigns(big) == assigns(small)
-
-
 def long_step_file(entries: int) -> str:
     """A Tier A step file with ``entries`` steps, each as long as the criteria text allows
     (200 characters of title and 300 of expected result)."""
@@ -3178,7 +2035,6 @@ def test_rows_files_a_row_whose_criteria_are_larger_than_one_argument(
         skill,
         rows=rows,
         steps={"G01-a.md": long_step_file(300)},
-        table={"G01": "lou-login"},
         ids=["G01"],
     )
     res = run_rows(repo, skill, x)
@@ -3206,16 +2062,3 @@ def test_rows_a_jq_failure_reading_the_criteria_is_still_a_refusal(
     assert res.code == 1, (res.stdout, res.stderr)
     assert res.line == "REFUSE gh_failed: jq failed while expanding the catalogue"
     assert creates(repo) == []
-
-
-def test_the_human_row_list_cannot_reach_one_argument_so_its_transport_is_pinned() -> (
-    None
-):
-    # $humans holds only ids of rows whose step file is all [PERSON] steps, so no real
-    # catalogue makes it larger than one argument; the script text pins how it is passed.
-    text = FILE_TESTS.read_text(encoding="utf-8")
-    assert "--argjson rows" not in text and "--argjson humans" not in text
-    assert "--slurpfile rows" in text and "--slurpfile humans" in text
-    assert "--arg crit" not in (SKILL_DIR / "scripts" / "common.sh").read_text(
-        encoding="utf-8"
-    )
diff --git a/tests/skills/test_release_testing_record.py b/tests/skills/test_release_testing_record.py
index 79d758196..8e0d80108 100644
--- a/tests/skills/test_release_testing_record.py
+++ b/tests/skills/test_release_testing_record.py
@@ -3836,12 +3836,6 @@ def test_no_growing_value_is_given_to_jq_as_an_argument() -> None:
             '--arg crit "$crit"',
             '"$crit"',
         ),
-        (
-            "file-tests.sh",
-            "--slurpfile humans <(printf '%s' \"$humans\")",
-            '--argjson humans "$humans"',
-            '"$humans"',
-        ),
     ],
 )
 def test_putting_a_growing_argument_back_is_caught(
diff --git a/tests/skills/test_release_testing_templates.py b/tests/skills/test_release_testing_templates.py
index d890af3c0..6fbd21ae2 100644
--- a/tests/skills/test_release_testing_templates.py
+++ b/tests/skills/test_release_testing_templates.py
@@ -190,7 +190,7 @@ def test_key_check_fails_when_next_is_removed_or_not_last(damage, tmp_path):
 
 
 # ---------------------------------------------------------------------------
-# The stubs of the files the session writes: evidence, assignees, waiver
+# The stubs of the files the session writes: evidence, waiver
 # ---------------------------------------------------------------------------
 
 from tests.skills.release_testing_fakes import BASH, GIT, JQ  # noqa: E402
@@ -202,7 +202,7 @@ from tests.skills.test_release_testing_record import (  # noqa: E402,F401
 )
 
 RECORD_SH = TEMPLATES.parent / "scripts" / "record.sh"
-STUBS = ("evidence.md", "assignees.md", "waiver.md")
+STUBS = ("evidence.md", "waiver.md")
 SLOT = re.compile(r"\{\{(\w+)\}\}")
 # Waiver first line, as the jq capture of record.sh (read_waivers) reads it.
 WAIVE_LINE = re.compile(
@@ -299,14 +299,7 @@ def test_record_result_refuses_the_evidence_stub_with_its_slots_unfilled(repo):
     assert res.code == 1 and res.line.startswith("REFUSE bad_form: "), res.stdout
 
 
-def test_the_assignees_and_waiver_stubs_fill_to_the_lines_the_scripts_read():
-    lines = fill(
-        stub_block("assignees.md"),
-        {"LOGIN": "relu", "ROW_ID": "G01", "LOGIN_OR_DASH": "-"},
-    )
-    assert re.fullmatch(r"parent [^ -]\S*", lines[0]) and re.fullmatch(
-        r"[A-Z][0-9A-Za-z]* \S+", lines[1]
-    )
+def test_the_waiver_stub_fills_to_the_line_the_scripts_read():
     values = {
         "ROW_IDS": "G03,G05",
         "HEAD": H1,
```

Delta diff from the previous reviewed tree (empty on the first review): the fix only reworded the stray uses of the word and one comment; the full diff above already holds them
Earlier blocking findings of this start (empty on the first review):
F1.1 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_file_tests.py:381 anchor="The word `assignee` appears in those files only in the `--no-assign` flag and in the one new test." chk=y,n,n,n family=assignee-word-left fix=reword the stray uses first=start origin=new: the word is still present in about 14 places
F1.2 sev=blocking trigger=B1 ac=T4.AC2 at=tests/skills/test_release_testing_templates.py:193 anchor="# The stubs of the files the session writes: evidence, assignees, waiver" chk=y,n,n,n family=assignee-word-left fix=change the comment first=start origin=new: stale comment
Saved-probe re-check hit locations (may be empty): the probe 'grep -n -i -e assignee' over the three test files and the fakes now hits only tests/skills/test_release_testing_file_tests.py:808 (the one new test)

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
