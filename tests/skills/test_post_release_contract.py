"""Contract of the /sc:post-release skill text: what a reader of SKILL.md and its refs is told.

Behaviour of the git logic is tested against real repositories in test_post_release_resolve.py
and test_post_release_manifest.py; this file pins the decisions the text hands to the run (issue
1386). It pins words a reader acts on, never a length.
"""

import os
import re
from pathlib import Path

import pytest

_REPO = Path(__file__).resolve().parents[2]
# POST_RELEASE_SKILL_DIR points the cases at another copy of the skill folder, for example the
# text of an earlier release read with `git show` into a temporary folder, to see a case fail.
_SKILL_DIR = Path(
    os.environ.get(
        "POST_RELEASE_SKILL_DIR",
        _REPO / "src" / "superclaude" / "skills" / "sc-post-release-protocol",
    )
)
_SKILL = _SKILL_DIR / "SKILL.md"
_ADDITIVE = _SKILL_DIR / "refs" / "additive-diff.md"


def _additive() -> str:
    return _ADDITIVE.read_text(encoding="utf-8")


def test_additive_ref_says_which_manifest_is_a_baseline():
    text = _additive()
    assert "## Which manifest is a baseline" in text
    # Complete status, or the old schema that wrote once at the end of its run.
    assert "whose `status` is `complete`" in text
    assert "no `status` key and `schema_version` 1" in text


def test_additive_ref_never_takes_an_incomplete_manifest_as_baseline():
    text = _additive()
    assert "An `incomplete` manifest" in text
    assert "is never a baseline" in text


def test_additive_ref_keeps_honest_red_results_usable_and_defines_partial():
    text = _additive()
    # A complete manifest with a red install, an unverified lineage or open gaps stays usable.
    assert "stays usable" in text
    assert "`partial` means the run finished" in text


def test_additive_ref_names_the_baseline_ordering_rules():
    text = _additive()
    assert "highest tag strictly below" in text
    assert "`v6.2.0-rc.1`" in text
    assert "`generated_at`" in text
    # A tie is broken by the later point in time, not by comparing the text (PR 1389 review).
    assert "as a point in time" in text


def test_additive_reconcile_step_sets_schema_two_and_reopens_a_and_b_gaps():
    text = _additive()
    assert "`schema_version` to 2" in text
    assert "`status`" in text and "`lineage`" in text
    assert "Re-open every gap of workstreams A and B" in text


def test_additive_ref_still_names_the_old_guide_keys_for_schema_one():
    # The one line the no-guides sweep allows to name D_user_e2e_guides; it now keys off schema 1.
    (line,) = [ln for ln in _additive().splitlines() if "D_user_e2e_guides" in ln]
    assert "`schema_version` 1" in line


# --- SKILL.md: the waves hand the git decisions to scripts/resolve.py (findings M1, M4, M8) ------


def _skill() -> str:
    return _SKILL.read_text(encoding="utf-8")


def _wave(number: int) -> str:
    """The text of `## Wave <number>:` up to the next level-two heading."""
    text = _skill()
    start = text.index(f"\n## Wave {number}:")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def _call(subcommand: str) -> str:
    return f'scripts/resolve.py" {subcommand}'


@pytest.mark.parametrize(
    "subcommand",
    ["tag <version>", "lineage <version>", "baseline <version>", "stub <version> --dir"]
    + ["finish <version> --dir", "anchor <version> --commit", "drift --manifest"],
)
def test_skill_names_every_helper_subcommand_with_its_call(subcommand):
    assert _call(subcommand) in _skill()
    assert "uv run --no-project python " in _skill()


def test_the_helper_is_called_in_the_wave_that_needs_it():
    assert _call("tag <version>") in _wave(0)
    assert _call("baseline <version> --output") in _wave(0)
    assert _call("lineage <version>") in _wave(1)
    assert _call("baseline <version>") in _wave(1) and "--default-branch" in _wave(1)
    # Stub-first: the stub is made when the RUN header is written, at the end of Wave 2.
    assert _call("stub <version> --dir") in _wave(2)
    # Finish is the last write of the run.
    assert _call("finish <version> --dir") in _wave(5)
    assert _call("finish <version> --dir") not in _wave(2)


@pytest.mark.parametrize(
    "word",
    [
        "TAG_OK",
        "TAG_ORIGIN_ONLY",
        "TAG_LOCAL_UNVERIFIED",
        "TAG_MISSING",
        "TAG_LOCAL_ONLY",
        "TAG_UNREACHABLE",
        "TAG_DIFFERS",
        "TAG_BAD_NAME",
    ],
)
def test_wave_zero_says_what_each_tag_word_causes(word):
    assert f"`{word}`" in _wave(0)


@pytest.mark.parametrize("word", ["PASSED", "FAILED", "UNVERIFIED"])
def test_wave_one_says_what_each_lineage_word_causes(word):
    assert f"`{word}`" in _wave(1)


def test_helper_rule_a_result_word_is_authoritative():
    text = _skill()
    assert "result word" in text and "is authoritative" in text
    assert "never re-derives by hand" in text
    assert "`<skill base>`" in text


def test_a_differing_tag_stops_before_any_scan_or_write_and_never_moves_the_tag():
    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_DIFFERS`" in ln]
    assert "before any scan or write" in row
    assert "`local_commit`" in row and "`origin_commit`" in row
    assert "never retarget, move or delete the tag" in row


def test_a_missing_tag_lists_similar_names_and_never_picks_one():
    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_MISSING`" in ln]
    assert "No tag `<version>` found locally or on origin" in row
    assert "`similar`" in row and "never pick one" in row


def test_wave_zero_keeps_the_stop_sentences_the_run_prints():
    text = _wave(0)
    for required in (
        "tag exists only locally",
        "tag not found locally and origin could not be reached",
        "then continue, anchored to the tag",
    ):
        assert required in text, required
    assert "`TAG_LOCAL_UNVERIFIED`" in text and "unverified" in text


def test_a_stop_before_the_audit_log_is_open_writes_nothing_and_is_stated_in_chat():
    text = _wave(0)
    assert "Before `audit.log` is open" in text
    assert "writes nothing" in text and "in chat only" in text


def test_a_missing_helper_stops_the_run_instead_of_deciding_by_hand():
    text = _wave(0)
    assert "`uv` is not installed" in text and "`scripts/resolve.py` is missing" in text


def test_wave_one_is_a_list_of_separate_steps_each_found_by_its_own_words():
    wave = _wave(1)
    steps = [
        # The lineage call fetches a tag that only origin has, so it comes before anything reads
        # the tag (PR 1389 review).
        "1. **Check the lineage.**",
        "2. **The tag must be local after the fetch.**",
        "3. **Anchor the scan to the tagged commit.**",
        "4. **Check the version metadata.**",
    ]
    positions = [wave.index(step) for step in steps]
    assert positions == sorted(positions)
    # Each step is its own line, so the old single paragraph cannot still be there.
    lines = wave.splitlines()
    assert all(any(ln.startswith(step) for ln in lines) for step in steps)
    assert (
        "git fetch origin '+refs/heads/<default-branch>:refs/remotes/origin/<default-branch>' --tags"
        not in _skill()
    )


def test_wave_one_anchors_to_the_tag_and_removes_a_temporary_checkout():
    wave = _wave(1)
    for required in (
        "git show <tag>:<path>",
        "git ls-tree <tag>",
        "git worktree remove",
    ):
        assert required in wave, required


def test_lineage_step_reads_the_default_branch_live_and_never_reports_unverified_as_passed():
    wave = _wave(1)
    assert "git ls-remote --symref origin HEAD" in wave
    assert "git symbolic-ref refs/remotes/origin/HEAD" in wave and "stale" in wave
    assert "never as passed" in wave or "never report" in wave
    for key in (
        "`default_branch=`",
        "`source=`",
        "`reason=`",
        "`contains=`",
        "`tag-not-local`",
    ):
        assert key in wave, key
    assert "may not yet have been merged back" in wave
    assert "no remote branch contains `<tag>`" in wave


def test_the_tag_must_be_local_after_the_fetch_or_the_run_stops():
    (line,) = [
        ln
        for ln in _wave(1).splitlines()
        if ln.startswith("2. **The tag must be local after the fetch.**")
    ]
    assert "STOP" in line


def test_the_baseline_tag_is_checked_like_the_release_tag_before_the_diff_uses_it():
    assert _call("lineage <prev_tag>") in _wave(1)
    (bullet,) = [ln for ln in _wave(1).splitlines() if "`tag_check=`" in ln]
    # Every tag word the helper can print for it is acted on, and only the published tag is used.
    for word in (
        "`TAG_OK`",
        "`TAG_ORIGIN_ONLY`",
        "`TAG_DIFFERS`",
        "`TAG_LOCAL_UNVERIFIED`",
    ):
        assert word in bullet, word
    # Same fetch rule as the release tag: one tag, never `--tags`; a tag that is not the published
    # one leaves the run ground-up, says so, and is never moved or deleted.
    assert "never with `--tags`" in bullet and "ground-up" in bullet
    assert "`local_commit`" in bullet and "`origin_commit`" in bullet
    assert "never moves" in bullet or "never move" in bullet
    # An unreachable origin means the local tag cannot be shown to be the published tag, so it is
    # not the diff base either (PR 1389 review).
    assert "cannot be shown to be the published tag" in bullet


def test_the_symlink_refusal_is_named_wherever_stub_and_finish_refusals_are_listed():
    skill = _skill()
    assert skill.count("`output-symlink`") >= 2
    assert "anywhere in its path" in skill
    (row,) = [ln for ln in skill.splitlines() if ln.startswith("| A `stub` is refused")]
    assert "`output-symlink`" in row


def test_a_quoted_value_on_the_result_line_is_one_value():
    assert "quoted like a shell word" in _skill()


def test_finish_names_the_tag_check_and_its_refusal_word():
    assert "manifest-other-tag" in _skill()


def test_waves_zero_and_one_name_no_branch():
    # The word "mainline" is allowed; a literal branch name is not.
    for number in (0, 1):
        assert re.search(r"\b(main|master|integration)\b", _wave(number)) is None, (
            number
        )


def test_mode_detection_calls_baseline_and_says_how_far_behind_the_checkout_is():
    wave = _wave(1)
    for required in ("`behind`", "`--also`", "`skipped_incomplete`", "genuine doubt"):
        assert required in wave, required
    assert ".dev/releases/**" in wave and "docs/testing/**" in wave
    # The second call can differ from the first by more than `behind`: an --also directory adds manifests.
    assert "Its answer replaces the one from Wave 0" in wave
    assert "only `behind` can differ" not in wave


# --- SKILL.md: files table, skill-wide sections, error table, boundaries (findings N1, N4, M5) ----

_COMMAND = _REPO / "src" / "superclaude" / "commands" / "post-release.md"


def _section(title: str) -> str:
    """The text of the level-two heading `## <title>` up to the next level-two heading."""
    text = _skill()
    start = text.index(f"\n## {title}")
    end = text.find("\n## ", start + 1)
    return text[start : end if end != -1 else len(text)]


def test_files_table_lists_every_file_of_the_skill_and_when_it_loads():
    table = _section("Files of this skill")
    shipped = sorted(
        p.relative_to(_SKILL_DIR).as_posix()
        for p in _SKILL_DIR.rglob("*")
        if p.is_file()
        and p.name != "SKILL.md"
        and "__pycache__" not in p.parts
        and p.suffix != ".pyc"
    )
    assert shipped, "the skill ships refs, templates and the script"
    for name in shipped:
        assert f"`{name}`" in table, name
    rows = {ln.split("`")[1]: ln for ln in table.splitlines() if ln.startswith("| `")}
    assert "Wave 0" in rows["refs/golden-rule-evidence.md"]
    assert "before the first scan" in rows["refs/fan-out-pattern.md"]
    assert "each workstream" in rows["refs/workstream-playbook.md"]
    assert "additive mode only" in rows["refs/additive-diff.md"]


@pytest.mark.parametrize(
    "title",
    [
        "Outputs",
        "audit.log lifecycle",
        "Machine-readable headers",
        "Return contract",
        "Error handling",
    ],
)
def test_skill_wide_parts_are_their_own_sections_after_the_waves(title):
    text = _skill()
    assert f"\n## {title}\n" in text
    assert text.index(f"\n## {title}\n") > text.index("\n## Wave 5:")
    assert f"### {title}" not in _wave(5)
    assert f"## {title}" not in _wave(5)


def test_wave_five_keeps_validation_report_manifest_and_finish():
    wave = _wave(5)
    for part in (
        "### Validate",
        "### Fill the report and the manifest",
        "### Finish the run",
    ):
        assert part in wave, part
    assert "Outputs & artifacts" not in _skill()
    assert "### Reference files" not in _skill()


def test_the_command_and_header_openers_still_match_the_install_checks():
    assert "Skill sc:post-release-protocol" in _COMMAND.read_text(encoding="utf-8")
    text = _skill()
    assert "<!-- SC:POST-RELEASE:RUN" in text
    assert "<!-- SC:POST-RELEASE:RESULT" in text
    assert "subsection under Wave 5" not in text


@pytest.mark.parametrize(
    "scenario",
    [
        "`uv` is not installed",
        "a partial match",
        "Tag exists only locally",
        "Origin could not be reached",
        "`TAG_DIFFERS`",
        "`reason=tag-not-local`",
        "offline fallback",
        "`audit.log` cannot be opened",
        "The output directory is unclear",
        "An interrupted run leaves a stub",
        "`finish` is refused",
        "Workstream C e2e cannot reach green",
        "Secret appears in an e2e transcript",
    ],
)
def test_error_table_has_a_row_for_each_path(scenario):
    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
    behavior, fallback = row.split("|")[2:4]
    assert behavior.strip() and fallback.strip()


def test_error_table_rows_all_have_the_three_columns():
    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("|")]
    assert rows and rows[0].startswith("| Scenario | Behavior | Fallback |")
    assert all(ln.count("|") == 4 for ln in rows)


def test_an_interrupted_run_leaves_a_stub_that_is_never_a_baseline():
    (row,) = [
        ln for ln in _section("Error handling").splitlines() if "interrupted run" in ln
    ]
    assert "`incomplete`" in row and "never a baseline" in row


def test_mcps_available_is_the_pipe_joined_names_in_the_tool_list_with_no_fixed_set():
    text = _skill()
    (field,) = [ln for ln in text.splitlines() if ln.startswith("- `mcps_available`")]
    assert (
        "pipe-joined names" in field
        and "tool list" in field
        and "no fixed set" in field
    )
    assert "{auggie, context7, tavily}" not in text
    assert "mcps_available: {{auggie|context7|tavily|none}}" not in text
    assert "mcps_available: {{server-name|server-name|none}}" in text


def test_boundaries_say_it_never_runs_as_a_worker_and_what_the_list_cannot_guard():
    text = _section("Boundaries")
    will_not = text[text.index("**Will Not:**") :]
    assert "Run as a worker" in will_not
    assert "never-as-worker list" in will_not and "no `--unattended`" in will_not
    assert "cannot guard a governed work agent's brief" in will_not
    assert "a command that another command calls" in will_not
    assert "a person's own session" in will_not


def test_pr_guardrail_names_the_target_repository_on_every_pull_request_command():
    (bullet,) = [
        ln
        for ln in _section("Guardrails").splitlines()
        if ln.startswith("- **PR target**")
    ]
    assert (
        "name the target repository explicitly on every pull request command" in bullet
    )
    assert "set from the `origin` remote" in bullet
    assert "in a fork the default can be the parent" in bullet
    assert "if the host repo names a PR command, use it" in bullet
    # No specific PR tool is named in a distributable skill.
    assert "gh " not in bullet and "hub " not in bullet


def test_installer_sentence_is_not_part_of_the_distributed_skill_text():
    text = _skill()
    assert "_has_corresponding_command" not in text
    assert "Skill directory MUST be named" not in text


# --- refs: scanners stay read-only and the controller saves what they return (findings M7, N3) ---

_REFS = _SKILL_DIR / "refs"


def _ref(name: str) -> str:
    return (_REFS / name).read_text(encoding="utf-8")


def test_scanners_are_bound_to_a_read_only_profile_from_the_installed_folder_only():
    text = _ref("fan-out-pattern.md")
    assert "exactly `Read, Grep, Glob`" in text and "`audit-scanner`" in text
    # Codex security review of PR 1389: a project copy is written by whoever can commit to the
    # target repository and its instruction body is not checked, so only the installed copy counts.
    assert "~/.claude/agents/<name>.md" in text
    assert "Never use a project copy" in text
    assert "read its definition before use" in text
    assert "do not substitute an unrestricted agent" in text
    assert "scanner profile unavailable, scanned inline" in text
    # PR 1404 review (Augment, Codex P1): Claude Code resolves a project agent of the same name
    # before the installed one, so naming the installed file does not bind the spawned scanner to
    # it. A project copy that exists is never spawned: the run scans inline and says why.
    assert "before the installed one" in text and "no file is opened" in text
    assert "do not spawn" in text
    assert "scanner profile shadowed by a project agent, scanned inline" in text
    # PR 1404 security review (Codex P1): Claude Code scans every `.claude/agents` folder from the
    # working folder up to the repository root, recursively, and names an agent only by the `name`
    # in its frontmatter, so a file of any name or depth can shadow the installed profile. The only
    # check that holds without parsing frontmatter is to fail closed on any entry at all.
    assert "any entry" in text and "any `.claude/agents` folder" in text
    assert "recursively" in text and "frontmatter" in text


def test_scanners_do_not_write_a_file_the_controller_saves_each_inventory():
    text = _ref("fan-out-pattern.md")
    assert "Have scanners write" not in text
    assert "returns its inventory in its reply" in text
    assert "controller" in text and "saves each returned inventory" in text
    assert "before any consolidation" in text


def test_golden_rule_ref_names_no_deleted_guide_or_sysop_surface():
    text = _ref("golden-rule-evidence.md").lower()
    assert "test guide" not in text and "sysop" not in text


def test_playbook_says_to_run_the_host_repos_own_install_script_first():
    text = _ref("workstream-playbook.md")
    (line,) = [
        ln
        for ln in text.splitlines()
        if "ships its own install or end-to-end script" in ln
    ]
    assert "run that script first" in line and "do not write a second one" in line
    assert "superclaude" not in line and "src/" not in line


# --- tag resolution, baseline, the deleted guide workstreams, the folder name (moved here) -------


def _line_starting(prefix: str) -> str:
    (line,) = [ln for ln in _skill().splitlines() if ln.startswith(prefix)]
    return line


def test_tag_resolution_is_exact_and_untagged_route_is_gone():
    # The tag is matched by exact name, locally and on origin; a missing tag stops the run.
    text = _skill()
    for required in (
        'scripts/resolve.py" tag <version>',
        "tag exists only locally",
        "origin could not be reached",
        "No tag `<version>` found locally or on origin",
        "The tag must be local after the fetch.",
    ):
        assert required in text, required
    assert "whose name contains it" not in text
    assert "pre-tag" not in text


def test_baseline_is_the_tag_of_a_prior_manifest():
    # The diff baseline is the highest tag below the version among manifests that name a tag.
    line = _line_starting("- **Detect previous release tag**")
    for required in ("name a `tag`", "version numbers", "ground-up"):
        assert required in line, required
    text = _skill()
    assert "newest first" not in text
    assert "under the repo's version scheme" not in text
    # The anchor route reads the changelog at the scanned ref: the tag, or the anchor commit.
    assert "git show <this_ref>:CHANGELOG.md" in _additive()


# Patterns that find a leftover of the deleted guide workstreams D and E. Case-sensitive on purpose
# (a case-blind "A.E" pattern matches the word "are"). The en dash and the arrow are written as
# escapes so this file stays ASCII.
_SWEEP_TIER_ONE = [
    re.compile(p)
    for p in (
        r"\bfive[ -]workstreams?\b",
        r"\bA[-\N{EN DASH}\N{RIGHTWARDS ARROW}]E\b",
        r"A/B/C/D/E",
        r"\b[DE]_(?:user|sysop)_e2e_guides\b",
        r"(?:user|sysop)-test-guide",
        r"[Ww]orkstreams? [DE]\b",
        r"\([DE]\)",
        r"\bwhile D\b",
        r"\brelease gate\b",
        r'"[DE]":\{',
    )
]
_SWEEP_TIER_TWO = [
    re.compile(p)
    for p in (
        r"[Tt]est guides?",
        r"[Ss]ysop[- ](?:guides?|surface|facing|only)",
        r"\bA/D\b",
        r"and/or E",
        r"\bupdate guide\b",
    )
]


def _sweep_files() -> list[Path]:
    # Text files only: a compiled __pycache__ file is not source and cannot be read as text.
    files = sorted(
        p for p in _SKILL_DIR.rglob("*") if p.is_file() and "__pycache__" not in p.parts
    )
    return files + [_COMMAND]


def test_guides_d_and_e_are_gone():
    # Workstreams D and E (the hand-run guides) are deleted from the skill and the command.
    templates = _SKILL_DIR / "templates"
    assert not (templates / "user-test-guide.md").exists()
    assert not (templates / "sysop-test-guide.md").exists()
    hits = []
    for patterns in (_SWEEP_TIER_ONE, _SWEEP_TIER_TWO):
        for path in _sweep_files():
            for number, line in enumerate(
                path.read_text(encoding="utf-8").splitlines(), 1
            ):
                if path == _ADDITIVE and "D_user_e2e_guides" in line:
                    continue  # the one named exception: Step 5 names the old keys on purpose
                hits += [
                    f"{path.name}:{number}: {p.pattern}"
                    for p in patterns
                    if p.search(line)
                ]
    assert not hits, hits


def test_skill_folder_is_named_with_the_protocol_suffix():
    """The skill folder must be `sc-post-release-protocol`, not the bare `sc-post-release`.

    The installer's `_has_corresponding_command` helper (in the superclaude package's skill
    installer) strips only the `sc-` prefix when it decides whether a skill is "served by a
    command". A bare `sc-post-release` would be taken as served by the command `post-release` and
    silently skipped during a standalone `superclaude install`. The `-protocol` suffix defeats that
    match, so the skill is installed on its own. This reason used to be a guardrail sentence in
    SKILL.md; it belongs here, with the check, because an installed skill needs no installer notes.
    """
    assert _SKILL_DIR.name == "sc-post-release-protocol"
    assert (_SKILL_DIR / "SKILL.md").is_file()
    assert not (_SKILL_DIR.parent / "sc-post-release").exists()


# --- gaps the comparison with the top skills found (.dev/issues/1386/skill-comparison.md) --------


def test_allowed_tools_lists_only_tools_the_skill_uses():
    # G1: the todo tool was listed and nothing in the skill uses it.
    (line,) = [ln for ln in _skill().splitlines() if ln.startswith("allowed-tools:")]
    assert "TodoWrite" not in line
    assert "TodoWrite" not in _skill()


@pytest.mark.parametrize("number", [0, 1, 2, 3, 4, 5])
def test_every_wave_has_entry_and_exit_criteria(number):
    # G6: each wave says what must be true to enter it and to leave it.
    wave = _wave(number)
    assert "**Entry criteria:**" in wave and "**Exit criteria:**" in wave


def test_wave_five_does_not_exit_until_finish_has_printed_done():
    # G2: the exit criteria name the one write that makes the run complete.
    (line,) = [
        ln for ln in _wave(5).splitlines() if ln.startswith("**Exit criteria:**")
    ]
    assert "`finish` printed `DONE`" in line


def test_result_header_carries_every_field_of_the_return_contract_table():
    # G6: the header and the table are two views of the same eight fields (plus duration_sec).
    text = _skill()
    block = text[text.index("<!-- SC:POST-RELEASE:RESULT") :]
    block = block[: block.index("-->")]
    header_keys = {ln.split(":")[0] for ln in block.splitlines()[1:] if ":" in ln}
    table = [
        ln for ln in _section("Return contract").splitlines() if ln.startswith("| `")
    ]
    table_keys = {ln.split("`")[1] for ln in table}
    assert table_keys and table_keys <= header_keys
    assert header_keys - table_keys == {"duration_sec"}


def test_file_table_names_every_wave_that_uses_the_playbook_and_the_golden_rule():
    # G3: the playbook is used from Wave 2 on, and the golden rule is read again in Wave 5.
    rows = {
        ln.split("`")[1]: ln
        for ln in _section("Files of this skill").splitlines()
        if ln.startswith("| `")
    }
    assert "Waves 2, 3 and 4" in rows["refs/workstream-playbook.md"]
    golden = rows["refs/golden-rule-evidence.md"]
    assert "Wave 0" in golden and "Wave 5" in golden


@pytest.mark.parametrize(
    "scenario",
    [
        "`TAG_BAD_NAME`",
        "`TAG_LOCAL_UNVERIFIED`",
        "A `stub` is refused",
    ],
)
def test_error_table_has_a_row_for_the_remaining_helper_words(scenario):
    # G4: every stop or go-on word of the helper has its row.
    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
    behavior, fallback = row.split("|")[2:4]
    assert behavior.strip() and fallback.strip()


def test_a_message_that_waits_for_the_person_ends_with_the_decision_needed_line():
    # G5: the one-line marker that release, brainstorm, implement and troubleshoot also use.
    guardrails = _section("Guardrails")
    assert "`DECISION NEEDED:`" in guardrails
    assert "ends with one line that starts exactly" in guardrails
    for waiting in ("output-directory question", "confirmation above"):
        assert waiting in guardrails


# --- the anchor route and the drift route (issue 1374) -------------------------------------------
# The tag route text above stays word for word where a case pins it; the cases below pin the text
# that is added beside it.


def test_the_front_matter_and_the_files_table_name_the_anchor_and_drift_forms():
    head = _skill().split("\n---\n", 1)[0]
    (hint,) = [ln for ln in head.splitlines() if ln.startswith("argument-hint:")]
    for word in ("--anchor <commit>", "--since <commit>", "--protect <paths>", "drift"):
        assert word in hint, word
    (description,) = [ln for ln in head.splitlines() if ln.startswith("description:")]
    assert "before the tag" in description and "as a repair" in description
    rows = {
        ln.split("`")[1]: ln
        for ln in _section("Files of this skill").splitlines()
        if ln.startswith("| `")
    }
    assert (
        "`anchor`" in rows["scripts/resolve.py"]
        and "drift" in rows["scripts/resolve.py"]
    )


def test_triggers_and_purpose_say_release_prep_starts_it_before_the_tag():
    text = _skill()
    triggers = _section("Triggers")
    assert (
        "`/sc:release-prep` runs `/sc:post-release" in triggers
        and "--anchor" in triggers
    )
    purpose = _section("Purpose & Identity")
    assert (
        "Release prep runs this protocol before the tag, anchored on a commit; "
        "after the tag it is the repair run." in purpose
    )
    assert "its tag or, before the tag exists, the `--anchor` commit" in purpose
    assert "The release step tags the version and merges" not in text


def test_wave_zero_picks_the_route_and_calls_anchor_instead_of_tag_on_the_anchor_route():
    wave = _wave(0)
    assert "**Which route.**" in wave
    assert "first word `drift` is the Drift route" in wave
    assert "`--anchor <commit>` is the anchor route" in wave
    assert _call("anchor <version> --commit <anchor>") in wave


@pytest.mark.parametrize(
    "word",
    ["ANCHOR_OK", "ANCHOR_BAD_REF", "ANCHOR_WRONG_VERSION", "ANCHOR_VERSION_UNKNOWN"],
)
def test_wave_zero_says_what_each_anchor_word_causes(word):
    (row,) = [ln for ln in _wave(0).splitlines() if ln.startswith(f"| `{word}`")]
    assert row.count("|") == 3 and row.split("|")[2].strip()


def test_a_missing_tag_no_longer_tells_the_reader_to_run_this_after_the_release_step():
    assert "run this after it" not in _skill()
    sentence = (
        "A tag run needs the tag. A release that is not tagged yet is started by release "
        "prep, which passes `--anchor`."
    )
    (row,) = [ln for ln in _wave(0).splitlines() if "`TAG_MISSING`" in ln]
    assert sentence in row
    (error_row,) = [
        ln for ln in _section("Error handling").splitlines() if "`TAG_MISSING`" in ln
    ]
    assert "a tag run needs the tag" in error_row and "`--anchor`" in error_row


def test_the_anchor_route_has_its_own_warn_that_ends_with_the_commit():
    (line,) = [
        ln
        for ln in _wave(0).splitlines()
        if "then continue, anchored to the commit" in ln
    ]
    assert line.rstrip().rstrip(".").endswith("then continue, anchored to the commit")
    assert "`lineage=failed`" in line and "`ANCHOR_VERSION_UNKNOWN`" in line
    # the tag route's own ending stays on its own single line (test_warn_line_still_ends_with_the_tag)
    assert _skill().count("then continue, anchored to the tag") == 1


def test_the_baseline_call_names_the_new_diff_base_and_the_stored_anchor_keys():
    line = _line_starting("- **Detect previous release tag**")
    assert "`<prev_base>..<this_ref>`" in line
    assert "`anchor_commit=`" in line and "`anchor_check=`" in line


def test_wave_one_reads_the_anchor_commit_with_git_show_and_never_checks_it_out():
    wave = _wave(1)
    assert "**Anchor route.**" in wave
    assert "`git show <anchor>:<path>`" in wave and "`git ls-tree <anchor>`" in wave
    assert "no checkout of any kind on this route" in wave
    assert "do not call `lineage`" in wave
    # the tag route's own step 3 stays word for word (a worker-contract row is keyed by its text)
    assert "3. **Anchor the scan to the tagged commit.**" in wave


def test_the_diff_base_rule_is_in_order_and_a_missing_anchor_object_means_ground_up():
    wave = _wave(1)
    assert "**The diff base.**" in wave
    paragraph = wave[wave.index("**The diff base.**") :]
    order = [
        paragraph.index(word)
        for word in (
            "`--since` when given",
            "`anchor_check=OBJECT_OK`",
            "else the baseline tag when",
        )
    ]
    assert order == sorted(order)
    assert (
        "`anchor_check=OBJECT_MISSING`" in wave and "never a diff from the tag" in wave
    )
    # the previous sync's own edits are left out by content, not by whole path (review finding)
    assert "left out by content, not by path" in wave


def test_the_additive_bullet_and_the_baseline_bullet_use_the_one_diff_base():
    wave = _wave(1)
    (bullet,) = [ln for ln in wave.splitlines() if ln.startswith("- **Additive")]
    assert "compute the delta from the diff base to this release's ref" in bullet
    assert "between that baseline tag and this one" not in bullet
    assert "neither `--since` nor a stored anchor" in bullet
    baseline = _line_starting("- **Detect previous release tag**")
    assert "`<prev_base>` is the diff base of Wave 1" in baseline
    assert "stored anchor, else" not in baseline


def test_the_stub_call_passes_the_anchor_and_the_run_header_records_it():
    wave = _wave(2)
    assert "`--anchor <anchor>`" in wave and "`--since <commit>`" in wave
    assert "carries that manifest's stored `anchor_commit`" in wave
    header = _section("Machine-readable headers")
    for key in ("anchor_kind:", "anchor_commit:", "since:"):
        assert key in header.split("<!-- SC:POST-RELEASE:RUN", 1)[1].split("-->", 1)[0]


def test_protected_paths_are_read_only_for_every_agent_and_a_needed_change_is_a_gap():
    wave = _wave(3)
    assert "**Protected paths.**" in wave and "`--protect`" in wave
    assert "read-only" in wave
    assert "gap entry (workstream, path, why, remedy), never an edit" in wave
    assert "make no worktree" in wave


def test_workstream_c_on_the_anchor_route_runs_no_install_and_hands_the_proof_over():
    wave = _wave(4)
    assert "### Workstream C on the anchor route" in wave
    assert "runs no install and no VM" in wave
    # the report names the rows; the manifest note is the one `stub` writes (resolve.py)
    assert (
        "install proof owned by release testing, rows U1 to U3 and A1 to A4, " in wave
    )
    for sentence in (
        "which run on the commit that holds these edits",
        "A1 to A4, on the commit that holds these edits",
    ):
        assert sentence in wave, sentence
    assert "`c_e2e_result` is `not-applicable`" in wave and "`ran: false`" in wave
    assert "never presented as a pass" in wave


def test_wave_five_lists_the_two_anchor_refusals_of_finish():
    wave = _wave(5)
    assert "`manifest-anchor-dropped`" in wave and "`manifest-anchor-invalid`" in wave
    assert "`Needs the tag:`" in wave


def test_the_drift_route_is_its_own_section_after_wave_five_and_before_outputs():
    text = _skill()
    start = text.index("\n## Drift route")
    assert text.index("\n## Wave 5:") < start < text.index("\n## Outputs")
    section = _section("Drift route")
    assert _call("drift --manifest <path> --head <ref>") in section
    for required in (
        "no wave, no agent, no write, no `audit.log` and no RUN or RESULT block",
        "a prompt for the owner, not a gate",
        "A `DRIFT_UNKNOWN` line is printed as it is",
    ):
        assert required in section, required
    assert "## Drift route" not in _wave(5)


@pytest.mark.parametrize(
    "scenario",
    [
        "`ANCHOR_BAD_REF`",
        "`ANCHOR_WRONG_VERSION`",
        "`ANCHOR_VERSION_UNKNOWN`",
        "`anchor_check=OBJECT_MISSING`",
        "A protected path needs a change",
        "`DRIFT_UNKNOWN`",
    ],
)
def test_error_table_has_a_row_for_each_anchor_and_drift_path(scenario):
    rows = [ln for ln in _section("Error handling").splitlines() if ln.startswith("| ")]
    (row,) = [ln for ln in rows if scenario in ln.split("|")[1]]
    behavior, fallback = row.split("|")[2:4]
    assert behavior.strip() and fallback.strip()


def test_the_finish_row_names_the_two_anchor_refusals():
    (row,) = [
        ln
        for ln in _section("Error handling").splitlines()
        if ln.split("|")[1:2] and "`finish` is refused" in ln.split("|")[1]
    ]
    assert "`manifest-anchor-dropped`" in row and "`manifest-anchor-invalid`" in row


def test_boundaries_and_guardrails_name_the_anchor_route():
    boundaries = _section("Boundaries")
    assert "or, before the tag, at the `--anchor` commit" in boundaries
    will_not = boundaries[boundaries.index("**Will Not:**") :]
    assert (
        "Print a command for a person to run it: its callers start it themselves."
        in will_not
    )
    assert (
        "Commit, push or open a pull request on the anchor route: the caller's own "
        "commit and pull request carry the edits." in will_not
    )
    guardrails = _section("Guardrails")
    assert (
        "on the anchor route the edits stay in the caller's working tree on the caller's branch"
        in guardrails
    )


def test_the_fan_out_ref_says_anchor_route_writers_make_no_worktree():
    text = _ref("fan-out-pattern.md")
    assert "On the anchor route" in text
    assert "edit the caller's working tree and make no worktree" in text


def test_the_additive_ref_has_the_diff_base_section_and_the_anchor_keys():
    text = _additive()
    assert "`<prev_base>..<this_ref>`" in text
    assert "## Diff base" in text
    assert "`git show <this_ref>:CHANGELOG.md`" in text
    for key in ("`anchor_kind`", "`anchor_commit`", "`since`"):
        assert key in text, key


def test_the_playbook_hands_the_install_proof_over_on_the_anchor_route():
    text = _ref("workstream-playbook.md")
    assert "the diff from the diff base to the scanned ref" in text
    assert "on the anchor route there is no run: see SKILL.md Wave 4" in text
    assert (
        "on the anchor route the change is handed to release testing's install rows, "
        "and the report says so" in text
    )


def test_the_previous_syncs_own_edits_are_left_out_by_content_not_by_whole_path():
    """A path the baseline wrote must still show a later real change (review finding on the PR)."""
    root = Path(__file__).resolve().parents[2]
    skill_dir = root / "src/superclaude/skills/sc-post-release-protocol"
    texts = {
        "SKILL.md": (skill_dir / "SKILL.md").read_text(encoding="utf-8"),
        "additive-diff.md": (skill_dir / "refs/additive-diff.md").read_text(
            encoding="utf-8"
        ),
    }
    for name, text in texts.items():
        flat = " ".join(text.split())
        assert "Subtract the baseline's own outputs" not in flat, name
        assert "are left out of the delta" not in flat, name
        assert (
            "only the changes made after the commit that added the baseline manifest"
            in flat
        ), name
        assert "not by path" in flat, name


def test_wave_0_checks_the_output_folder_and_audit_log_for_symlinks_before_opening_the_log():
    """The audit log is opened in append mode in Wave 0, so the check must come first."""
    root = Path(__file__).resolve().parents[2]
    skill = (
        root / "src/superclaude/skills/sc-post-release-protocol/SKILL.md"
    ).read_text(encoding="utf-8")
    flat = " ".join(skill.split())
    call = 'resolve.py" outdir <version> --dir <output-dir>'
    assert call in flat
    wave0 = flat[flat.index("## Wave 0") : flat.index("## Wave 1")]
    assert call in wave0
    assert (
        "Before `audit.log` is opened, run `uv run --no-project python "
        '"<skill base>/scripts/resolve.py" outdir <version> --dir <output-dir>`'
    ) in wave0
    assert "`REFUSED` with `reason=output-symlink`" in wave0
    # the call comes before the sentence that opens the log
    assert wave0.index(call) < wave0.index(
        "`<output-dir>/audit.log` opened in append mode"
    )


def test_a_writer_never_writes_through_a_symlink():
    """Security review finding on the pull request: the nested docs update edits the worktree."""
    root = Path(__file__).resolve().parents[2]
    skill_dir = root / "src/superclaude/skills/sc-post-release-protocol"
    rule = (
        "Before a writer edits or creates a file, it checks that neither the file nor any "
        "parent folder is a symlink (`test -L`, and `realpath` equal to the path); a path "
        "that fails is not written and its item is recorded as a gap"
    )
    for name in ("refs/fan-out-pattern.md", "SKILL.md"):
        flat = " ".join((skill_dir / name).read_text(encoding="utf-8").split())
        assert rule in flat, name
