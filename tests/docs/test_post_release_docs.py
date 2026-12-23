"""The changelog entry and the user guide section of /sc:post-release (issue 1386, findings B1, N3).

POST_RELEASE_DOCS_ROOT points the cases at another copy of the docs, for example the files of an
earlier release read with `git show` into a temporary folder, to see a case fail.
"""

import os
import re
from pathlib import Path

import yaml

ROOT = Path(
    os.environ.get("POST_RELEASE_DOCS_ROOT", Path(__file__).resolve().parents[2])
)
DASHES = ("\N{EM DASH}", "\N{EN DASH}")


def _changelog() -> str:
    return (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")


def _entry() -> str:
    # Found by its heading: the entry sits under [Unreleased] until a release cut moves it
    # under its version heading, and the test must pass on both sides of the cut.
    text = _changelog()
    start = text.index("### Changed: /sc:post-release reads its git answers")
    return text[start : text.index("\n### ", start + 1)]


def _guide_section() -> str:
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    start = text.index("### `/sc:post-release` - Post-Release Follow-Through")
    return text[start : text.index("\n---\n", start)]


def test_the_tracked_issue_1386_evidence_cites_only_files_that_are_in_its_own_folder():
    # PR 1404 review (Augment): `.dev/issues/` is an untracked work folder, so a ledger that names
    # `.dev/issues/1386/...` points a reader of the pull request at files they cannot reach.
    folder = (
        ROOT / ".dev/tasks/done/TASK-WF-review-20261215-062601/artifacts/issue-1386"
    )
    if (
        not folder.is_dir()
    ):  # the package is archived or moved later; nothing to check then
        return
    for path in folder.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert ".dev/issues/1386/" not in text, path.name


def test_release_prep_heading_does_not_touch_the_list_above_it():
    lines = _changelog().splitlines()
    index = lines.index(
        "### New command: /sc:release-prep and the sc-release-prep-protocol skill (issue 1321)"
    )
    assert lines[index - 1] == ""


def test_unreleased_entry_names_the_change_in_plain_english():
    entry = _entry()
    assert "(issue 1386)" in entry
    for phrase in (
        "scripts/resolve.py",
        "`incomplete`",
        "schema_version` 2",
        "never a worker",
        "STOP rules",
        "`.new` pair",
    ):
        assert phrase in entry, phrase
    assert not [d for d in DASHES if d in entry]


def test_user_guide_says_a_person_runs_it_and_it_is_never_a_worker():
    section = _guide_section()
    assert "never-as-worker list" in section
    assert "a person, in their own session" in section
    assert "no `--unattended` mode" in section


def test_user_guide_says_what_it_writes_and_how_a_run_is_resumed():
    section = _guide_section()
    assert (
        "`post-release-report.md`" in section
        and "`post-release-manifest.json`" in section
    )
    assert re.search(r"say `incomplete`", section)
    assert "run the same command again" in section


def _the_one_line_starting(path: str, opening: str) -> str:
    # The list lives on one line; a mention of the command on another line must not rescue it.
    lines = [
        ln
        for ln in (ROOT / path).read_text(encoding="utf-8").splitlines()
        if ln.startswith(opening)
    ]
    assert len(lines) == 1, (path, opening, len(lines))
    return lines[0]


def test_developer_guide_never_as_worker_list_names_post_release():
    line = _the_one_line_starting(
        "docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md",
        "- The never-as-worker list (",
    )
    assert "`/sc:post-release`" in line


def test_orchestrator_page_never_worker_list_names_post_release():
    line = _the_one_line_starting(
        "docs/user-guide/orchestrator-mode.md", "- Some commands are never workers:"
    )
    assert "`/sc:post-release`" in line


# --- release prep runs the docs update (issue 1374) --------------------------------------------


def _guide(heading: str) -> str:
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    start = text.index(heading)
    return text[start : text.index("\n---\n", start)]


def test_user_guide_post_release_section_names_the_new_inputs_and_the_repair_role():
    section = _guide("### `/sc:post-release` - Post-Release Follow-Through")
    for flag in (
        "`--anchor",
        "`--since",
        "`--protect",
        "`drift`",
        "`--manifest",
        "`--head",
    ):
        assert flag in section, flag
    assert "release prep runs this command itself" in section
    assert "only as the repair after a tag" in section
    assert "It needs an existing release tag." not in section
    assert "needs an existing release tag unless `--anchor` is given" in section


def test_user_guide_release_prep_section_says_prep_runs_the_docs_update_in_two_commits():
    section = " ".join(_guide("### `/sc:release-prep` - Prepare a Release").split())
    assert "runs the docs update" in section and "two commits" in section
    assert "`docs(release): sync the docs of X.Y.Z`" in section
    for code in ("`E-SYNC`", "`E-PROTECT`", "`E-DOCS-COMMIT`"):
        assert code in section, code
    assert "`state` field" in section and "`synced`" in section


def test_user_guide_release_section_says_a_finished_run_ends_next_none():
    section = _guide("### `/sc:release` - Release a Tested Candidate")
    assert "a finished run ends with `next: none`" in section
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    assert "next: /sc:post-release" not in text


def test_no_page_sends_a_person_to_post_release_as_the_normal_next_step():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "followed by `/sc:post-release`" not in readme
    index = (ROOT / "docs/developer-guide/documentation-index.md").read_text(
        encoding="utf-8"
    )
    assert "and post-release follow-through" not in index
    for path in (
        "docs/developer-guide/documentation-index.md",
        "docs/developer-guide/README.md",
    ):
        text = (ROOT / path).read_text(encoding="utf-8")
        assert (
            "`/sc:release-prep`, `/sc:release-testing`, `/sc:release` and `/sc:post-release`"
            not in text
        ), path
    guide = _guide("### `/sc:release-testing`")
    assert "(runs after the release)" not in guide


def _changelog_entry(heading: str) -> str:
    # Found by its heading across the whole changelog: the entry sits under [Unreleased] until a
    # release cut moves it under its version heading, and the test must pass on both sides of the cut.
    text = _changelog()
    start = text.index("\n" + heading) + 1
    end = re.search(r"\n##+ ", text[start:])
    return text[start : start + end.start()] if end else text[start:]


DOCS_UPDATE_HEADING = "### Changed: release prep runs the docs update"


def test_the_changelog_entry_finder_works_before_and_after_a_release_cut(
    tmp_path, monkeypatch
):
    entry = f"{DOCS_UPDATE_HEADING} before the merge\n\n- the text of the entry\n"
    layouts = {
        "before the cut": f"# Changelog\n\n## [Unreleased]\n\n{entry}\n### Next\n\n- x\n",
        "after the cut": f"# Changelog\n\n## [Unreleased]\n\n## [6.5.0] - 2026-12-18\n\n{entry}\n## [6.4.1]\n\n- y\n",
    }
    monkeypatch.setitem(globals(), "ROOT", tmp_path)
    for name, text in layouts.items():
        (tmp_path / "CHANGELOG.md").write_text(text, encoding="utf-8")
        found = _changelog_entry(DOCS_UPDATE_HEADING)
        assert found == entry, name


def test_the_changelog_entry_for_the_docs_update_is_under_unreleased():
    entry = _changelog_entry(DOCS_UPDATE_HEADING)
    for phrase in (
        "`/sc:release-prep`",
        "`/sc:post-release`",
        "`--anchor ",
        "`--protect ",
        "`drift`",
    ):
        assert phrase in entry, phrase
    assert not [d for d in DASHES if d in entry]


def test_g06_still_expects_two_skill_matches_in_the_post_release_command_file():
    """Regression guard: the command file keeps its two `Skill sc:post-release-protocol` matches."""
    command = (ROOT / "src/superclaude/commands/post-release.md").read_text(
        encoding="utf-8"
    )
    assert command.count("Skill sc:post-release-protocol") >= 2
    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
        encoding="utf-8"
    )
    assert "grep -c 'Skill sc:post-release-protocol'" in g06
    assert "then `1`, then `2` or more" in g06


def test_g06_bare_command_step_names_the_before_tag_and_drift_forms():
    g06 = (ROOT / "docs/testing/release/G06-pr-git-closeout.md").read_text(
        encoding="utf-8"
    )
    step = g06[g06.index("#### cmd: post-release") :].split("#### ", 2)[1]
    assert "`--anchor" in step and "`drift`" in step


def test_user_guide_prep_row_and_scope_sentence_name_the_docs_update():
    text = (ROOT / "docs/user-guide/commands.md").read_text(encoding="utf-8")
    (row,) = [ln for ln in text.splitlines() if ln.startswith("| [`/sc:release-prep`]")]
    assert "runs the docs update" in row and "second commit" in row
    section = " ".join(_guide("### `/sc:release-prep` - Prepare a Release").split())
    assert (
        "Before the docs commit the check runs with `--docs` and the scope leg reads "
        "the staged docs paths; after the merge (in release testing's check) it also accepts "
        "the paths any commit of the pull request changed, the docs commit or a review fix; "
        "a path in a product-code folder never passes"
    ) in section


def test_user_guide_release_section_keeps_its_related_line_and_the_history_sentence():
    section = _guide("### `/sc:release` - Release a Tested Candidate")
    related = section.split("**Related:**", 1)[1]
    assert "`/sc:post-release` (the repair after a tag)" in related
    assert "a finished run ends with `next: none`" in section


def test_the_changelog_entry_names_the_right_owner_of_the_stop_codes():
    entry = _changelog_entry(DOCS_UPDATE_HEADING)
    assert (
        "the release-prep skill and command gain the stop codes `E-SYNC`, `E-PROTECT` "
        "and `E-DOCS-COMMIT`"
    ) in entry
    assert (
        "`scripts/release_prep.py` gains `check --docs`, the state `synced` and the `protect:` line"
        in entry
    )


# --- the developer guide block (issue 1582) -----------------------------------------------------
# Every function below is named test_guide_*, so `-k test_guide_` selects exactly this block. The guide is
# read through ROOT (so POST_RELEASE_DOCS_ROOT can point at a saved copy of the old guide); source files
# the block checks are read through REPO and never through ROOT.

REPO = Path(__file__).resolve().parents[2]
GUIDE = "docs/developer-guide/SuperClaude-Developer-Guide-Commands-Skills-Agents.md"


def _guide_text() -> str:
    """The guide text; reads the module global ROOT at call time (a test replaces ROOT with monkeypatch)."""
    return (ROOT / GUIDE).read_text(encoding="utf-8")


def _scan(text):
    """One pass over the Markdown: (line number, line, heading, role, fence info) for every line.

    role is "text" outside fences and "open", "body" or "close" for a fence. The heading is the nearest
    heading of level 1 to 3 outside any fence; a heading-like line inside a fence is never a heading. A
    fence opens with three or more backticks and closes with a bare run of at least as many, so a
    three-backtick block inside a four-backtick block stays inside it.
    """
    rows, heading, opener, info = [], "", 0, ""
    for n, line in enumerate(text.splitlines(), 1):
        if opener:
            if re.fullmatch(r"\s{0,3}`{%d,}\s*" % opener, line):
                rows.append((n, line, heading, "close", info))
                opener = 0
            else:
                rows.append((n, line, heading, "body", info))
            continue
        fence = re.match(r"\s{0,3}(`{3,})([^`]*)$", line)
        if fence:
            opener, info = len(fence.group(1)), fence.group(2).strip()
            rows.append((n, line, heading, "open", info))
            continue
        if re.match(r"#{1,3}\s+\S", line):
            heading = line.strip()
        rows.append((n, line, heading, "text", ""))
    return rows


def _fenced_blocks(text, require=None):
    """Each fenced block: language word, label word, body, start line and the heading it sits under.

    With require=<label> the call fails (AssertionError) when no block carries that label, so a test that
    needs examples of a kind cannot pass on zero examples.
    """
    blocks, current = [], None
    for n, line, heading, role, info in _scan(text):
        if role == "open":
            words = info.split()
            current = {
                "lang": words[0] if words else "",
                "label": words[1] if len(words) > 1 else "",
                "info": info,
                "start": n,
                "heading": heading,
                "lines": [],
            }
            blocks.append(current)
        elif role == "body":
            current["lines"].append(line)
        elif role == "close":
            current = None
    for block in blocks:
        block["body"] = "\n".join(block.pop("lines"))
    if require is not None:
        assert any(b["label"] == require for b in blocks), (
            f"no fenced example labelled {require!r} was found"
        )
    return blocks


def _frontmatter(body):
    """The mapping between the first two `---` lines of a block body; raises on malformed input.

    Each `<placeholder>` token is replaced by a plain string before yaml.safe_load, because a template
    shows names such as `<name>` that are not YAML.
    """
    lines = body.split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("the block does not start with ---")
    end = next((i for i in range(1, len(lines)) if lines[i].strip() == "---"), None)
    if end is None:
        raise ValueError("the frontmatter has no closing ---")
    data = yaml.safe_load(re.sub(r"<[^<>\n]+>", "x", "\n".join(lines[1:end])))
    return {} if data is None else data


def _prose_lines(text):
    """(line number, heading, text) of every line outside fences."""
    return [
        (n, heading, line)
        for n, line, heading, role, _ in _scan(text)
        if role == "text"
    ]


def _hits_message(hits):
    """A failure message that names the heading, the line number and the matched text of each hit."""
    return "\n".join(
        f"  line {n} under {heading or '(no heading)'}: {' '.join(str(text).split())[:160]}"
        for n, heading, text in hits
    )


def test_guide_example_extraction_handles_boundaries():
    # no example: a required kind fails
    try:
        _fenced_blocks("# T\n\nplain prose\n", require="command")
    except AssertionError:
        pass
    else:
        raise AssertionError("zero examples of a required kind must fail")

    # one example: it is found with its language, label, start line and heading, and it parses
    one = "## S\n\n```markdown command\n---\nname: <thing>\n---\nbody\n```\n"
    blocks = _fenced_blocks(one, require="command")
    assert len(blocks) == 1
    assert (
        blocks[0]["lang"],
        blocks[0]["label"],
        blocks[0]["start"],
        blocks[0]["heading"],
    ) == (
        "markdown",
        "command",
        3,
        "## S",
    )
    assert _frontmatter(blocks[0]["body"]) == {"name": "x"}

    # an empty frontmatter map, and a missing closing ---
    assert _frontmatter("---\n---\nbody") == {}
    try:
        _frontmatter("---\nname: x\nbody")
    except ValueError:
        pass
    else:
        raise AssertionError("a missing closing --- must raise")

    # a three-backtick block inside a four-backtick block stays inside it (one block)
    nested = "## N\n\n````markdown command\n```bash\nls\n```\ntext\n````\nafter\n"
    blocks = _fenced_blocks(nested)
    assert (
        len(blocks) == 1
        and "```bash" in blocks[0]["body"]
        and blocks[0]["body"].endswith("text")
    )
    assert _prose_lines(nested)[-1] == (9, "## N", "after")

    # a heading-like line inside a fence is never a heading: the prose after the fence keeps the real one
    fenced = "## Real\n\n```bash\n## Fake\n# also fake\n```\nprose line\n"
    assert _prose_lines(fenced)[-1] == (7, "## Real", "prose line")
    assert "line 7 under ## Real: prose line" in _hits_message(
        [_prose_lines(fenced)[-1]]
    )


ANCHORED_HEADINGS = (
    "## 3. Commands Deep Dive",
    "## 4. Agents Deep Dive",
    "## 5. Skills Deep Dive",
    "### 7.7 Orca Orchestration: Commands as Workers",
    "## 8. Development Workflow",
)
PINNED_LINE_START = "- The never-as-worker list ("


def _github_slug(heading_text: str) -> str:
    """The GitHub anchor of a heading text: lower case, punctuation dropped, spaces to hyphens."""
    return re.sub(r"[^\w\- ]", "", heading_text.strip().lower()).replace(" ", "-")


def test_guide_inbound_anchors_still_resolve():
    present = {line.strip() for _, _, line in _prose_lines(_guide_text())}
    missing = [heading for heading in ANCHORED_HEADINGS if heading not in present]
    assert not missing, (
        "anchored headings with their exact text are missing: " + "; ".join(missing)
    )


def test_guide_toc_targets_exist():
    prose = _prose_lines(_guide_text())
    headings = {}  # slug -> (line number, heading line)
    for n, _, line in prose:
        found = re.match(r"#{1,6}\s+(.+?)\s*#*\s*$", line)
        if found:
            headings[_github_slug(found.group(1))] = (n, line.strip())
    start = next(
        (
            i
            for i, (_, _, line) in enumerate(prose)
            if line.strip() == "## Table of Contents"
        ),
        None,
    )
    assert start is not None, "the guide has no '## Table of Contents' heading"
    toc, hits = [], []
    for n, heading, line in prose[start + 1 :]:
        if line.startswith("## ") or line.strip() == "---":
            break
        for slug in re.findall(r"\]\(#([^)]+)\)", line):
            toc.append(slug)
            if slug not in headings:
                hits.append(
                    (
                        n,
                        heading,
                        f"the table of contents links #{slug}, which no heading has",
                    )
                )
    for slug, (n, line) in headings.items():
        if re.match(r"## (\d+\.|Appendix [A-Z]:)", line) and slug not in toc:
            hits.append((n, line, "this heading has no table-of-contents entry"))
    assert not hits, "table of contents:\n" + _hits_message(sorted(hits))


def _contract_never_as_worker_line() -> str:
    text = (REPO / "src/superclaude/core/WORKER-CONTRACT.md").read_text(
        encoding="utf-8"
    )
    lines = [
        ln for ln in text.splitlines() if ln.startswith("- **Never-as-worker list**")
    ]
    assert len(lines) == 1, (
        f"the contract holds {len(lines)} never-as-worker list lines"
    )
    return lines[0]


def _pinned_guide_lines():
    return [
        (n, line)
        for n, line in enumerate(_guide_text().splitlines(), 1)
        if line.startswith(PINNED_LINE_START)
    ]


def test_guide_never_as_worker_line_matches_the_contract():
    contract = _contract_never_as_worker_line()
    listed = contract.split("These are never dispatched as workers")[0]
    wanted = set(re.findall(r"`(/sc:[a-z0-9-]+)`", listed))
    pinned = _pinned_guide_lines()
    assert len(pinned) == 1, (
        f"the guide has {len(pinned)} lines starting {PINNED_LINE_START!r}"
    )
    line_no, line = pinned[0]
    have = set(re.findall(r"`(/sc:[a-z0-9-]+)`", line))
    assert not wanted - have, (
        f"line {line_no} of the guide lacks the contract's commands: {sorted(wanted - have)}"
    )
    assert not [name for name in have if name not in contract], (
        f"line {line_no} of the guide names commands the contract line does not: "
        f"{sorted(name for name in have if name not in contract)}"
    )


def test_guide_never_as_worker_phrase_rules_hold():
    lines = _guide_text().splitlines()
    pinned = _pinned_guide_lines()
    assert len(pinned) == 1, (
        f"the guide has {len(pinned)} lines starting {PINNED_LINE_START!r}, not 1"
    )
    line_no, line = pinned[0]
    for name in ("/sc:agent", "/sc:closeout", "/sc:post-release"):
        assert f"`{name}`" in line, f"line {line_no} lacks `{name}` in backticks"
    following = lines[line_no] if line_no < len(lines) else ""
    assert (
        not following.strip()
        or following[:2] in ("- ", "* ")
        or following[:1] in "#|>`"
    ), f"line {line_no} wraps: line {line_no + 1} continues it"
    others = [
        (n, "", text)
        for n, text in enumerate(lines, 1)
        if n != line_no
        and "never-as-worker list" in text
        and "`/sc:agent`" in text
        and "`/sc:closeout`" not in text
    ]
    assert not others, (
        "another line names the never-as-worker list with /sc:agent but without /sc:closeout:\n"
        + _hits_message(others)
    )


DRIFT_PATTERNS = (
    re.compile(
        r"\b\d+\s+(?:commands|skills|agents|converted|templates|functions|hook scripts)\b"
    ),
    re.compile(r"\bphase \d+ commands\b", re.IGNORECASE),
    re.compile(r"\bat tag `?v\d"),
)
# The quoted forms the Constraints allow, and only these. A rule of the worker contract: the line holds the
# rule id, the file name WORKER-CONTRACT.md and a heading title of that rule, read from the contract itself
# (the guide's own "[section 7.7](#...)" links carry no heading title). The 500-line advice: the line holds
# "500 lines" and the link to the Claude Code skills page.
DRIFT_ADVICE_OK = re.compile(
    r"(?=.*\b500 lines\b)(?=.*code\.claude\.com/docs/en/skills)"
)
WC_CONTRACT = "src/superclaude/core/WORKER-CONTRACT.md"
OLD_SIZE_CLAIMS = re.compile(r"~\s?(?:80-150|200-500|40-120)\s+lines")
OLD_WRONG_SENTENCES = (
    "Every skill MUST have a command",
    "primary safety boundary",
    "which no command does at P0",
    "Each command declares a performance profile",
    "the skill never contains usage examples or flag definitions",
)
SKILLS_PAGE = "https://code.claude.com/docs/en/skills"


def _contract_rule_headings():
    """Rule id -> titles of the headings WORKER-CONTRACT.md defines it under (outside fences).

    A rule is defined by a `### WC-N.` heading or by a `- **WC-N` bullet; its titles are that
    heading's title and the titles of the `##` and `###` headings above it.
    """
    titles, top, sub = {}, "", ""
    for _, line, _, role, _ in _scan((REPO / WC_CONTRACT).read_text()):
        if role != "text":
            continue
        h2 = re.match(r"## (?:\d+\. )?(.+)", line)
        h3 = re.match(r"### (?:(WC-\d+)\. )?(.+)", line)
        bullet = re.match(r"- \*\*(WC-\d+)\b", line)
        if h2:
            top, sub = h2.group(1), ""
        elif h3:
            sub = h3.group(2)
            if h3.group(1):
                titles.setdefault(h3.group(1), set()).update((top, sub))
        elif bullet:
            titles.setdefault(bullet.group(1), set()).update(t for t in (top, sub) if t)
    return titles


def _drift_allowed(line, rules):
    if DRIFT_ADVICE_OK.search(line):
        return True
    return "WORKER-CONTRACT.md" in line and any(
        title in line
        for rule_id in re.findall(r"\bWC-\d+\b", line)
        for title in rules.get(rule_id, ())
    )


def _section_lines(text, heading):
    """(line number, heading, line) of every line of a section, fenced lines included.

    The section starts at the line equal to `heading` outside fences and ends before the next heading of
    the same or a higher level outside fences.
    """
    level = len(heading) - len(heading.lstrip("#"))
    rows, inside = [], False
    for n, line, under, role, _ in _scan(text):
        if role == "text":
            found = re.match(r"(#{1,6})\s+\S", line)
            if found and line.strip() == heading:
                inside = True
                rows.append((n, under, line))
                continue
            if inside and found and len(found.group(1)) <= level:
                break
        if inside:
            rows.append((n, under, line))
    return rows


def test_guide_has_no_drifting_counts_or_tag_fact_base():
    rules = _contract_rule_headings()
    assert rules, f"{WC_CONTRACT} defines no WC rule heading: moved or renamed?"
    # the allow-list checks a real heading title, not the word "section" of the guide's own links
    linked = "the 13 phase 1 commands by default (WC-2, [section 7.7](#77-orca-orchestration-commands-as-workers))"
    quoted = "13 phase 1 commands (WC-2, WORKER-CONTRACT.md, Command-side rules)"
    assert not _drift_allowed(linked, rules) and _drift_allowed(quoted, rules)
    hits = [
        (n, heading, line)
        for n, heading, line in _prose_lines(_guide_text())
        if any(p.search(line) for p in DRIFT_PATTERNS)
        and not _drift_allowed(line, rules)
    ]
    assert not hits, (
        "counts of source files or tag facts in running text:\n" + _hits_message(hits)
    )


def test_guide_has_no_typical_size_ranges():
    hits = [
        (n, heading, line)
        for n, line, heading, _, _ in _scan(_guide_text())
        if OLD_SIZE_CLAIMS.search(line)
    ]
    assert not hits, "old size-range claims:\n" + _hits_message(hits)


def test_guide_old_wrong_sentences_are_gone():
    hits = [
        (n, heading, line)
        for n, line, heading, _, _ in _scan(_guide_text())
        if any(phrase in line for phrase in OLD_WRONG_SENTENCES)
    ]
    assert not hits, "old wrong sentences:\n" + _hits_message(hits)


def test_guide_allowed_tools_is_described_as_preapproval():
    section = _section_lines(_guide_text(), "## 5. Skills Deep Dive")
    assert section, "the guide has no '## 5. Skills Deep Dive' heading"
    body = "\n".join(line for _, _, line in section)
    missing = [
        needle for needle in ("disallowed-tools", SKILLS_PAGE) if needle not in body
    ]
    assert not missing, f"section 5 does not name {missing}"


EXAMPLE_KINDS = ("command", "skill", "agent", "ref", "plain")
INSTALLED_KINDS = ("command", "skill", "agent", "ref")
SKILL_NAME_EXCEPTIONS = (
    "ccsession-tag",
    "Confidence Check",
    "sc-bare-review",
    "sc-crash-recovery",
    "sc-recommend",
    "sc-spec-panel-stoprule-protocol",
)
ACTIVATION_LINE = "**MANDATORY**: Before executing any protocol steps, invoke:"
REPO_PATH_PREFIXES = ("src/superclaude/", "tests/", "docs/", "plugins/")


def _labelled_blocks(kinds):
    """The guide's fenced blocks whose label is one of kinds; fails on zero (a function that needs examples
    must not pass because the guide has none)."""
    found = [b for b in _fenced_blocks(_guide_text()) if b["label"] in kinds]
    assert found, f"the guide has no fenced example labelled {' or '.join(kinds)}"
    return found


def _block_hit(block, text):
    return (block["start"], block["heading"], text)


def test_guide_examples_are_labelled():
    blocks = [
        b for b in _fenced_blocks(_guide_text()) if b["body"].lstrip().startswith("---")
    ]
    assert blocks, "the guide has no fenced block that starts with ---"
    hits = [
        _block_hit(b, f"fence '{b['info']}' starts with --- but has no label")
        for b in blocks
        if b["label"] not in EXAMPLE_KINDS
    ]
    assert not hits, "unlabelled examples:\n" + _hits_message(hits)


def test_guide_installed_primitive_examples_use_installed_paths():
    hits = [
        _block_hit(b, "contains src/superclaude/")
        for b in _labelled_blocks(INSTALLED_KINDS)
        if "src/superclaude/" in b["body"]
    ]
    assert not hits, (
        "installed-primitive examples must use installed paths:\n" + _hits_message(hits)
    )


def test_guide_agent_examples_state_a_model():
    hits = []
    for b in _labelled_blocks(("agent",)):
        try:
            has_model = "model" in _frontmatter(b["body"])
        except (ValueError, yaml.YAMLError) as err:
            hits.append(_block_hit(b, f"frontmatter does not parse: {err}"))
            continue
        if not has_model:
            hits.append(_block_hit(b, "agent example has no model: line"))
    assert not hits, "agent examples:\n" + _hits_message(hits)


def test_guide_command_templates_carry_activation():
    hits = []
    for b in _labelled_blocks(("command",)):
        lines = b["body"].splitlines()
        for need, ok in (
            ("## Activation", "## Activation" in lines),
            (ACTIVATION_LINE, ACTIVATION_LINE in b["body"]),
            (
                "a line starting '> Skill sc:'",
                any(ln.startswith("> Skill sc:") for ln in lines),
            ),
        ):
            if not ok:
                hits.append(_block_hit(b, f"skill-backed command example lacks {need}"))
    assert not hits, "command examples:\n" + _hits_message(hits)


def test_guide_backed_templates_invoke_their_skill():
    text = _guide_text()
    skills = {}
    for b in _fenced_blocks(text):
        if b["label"] == "skill":
            try:
                skills[str(_frontmatter(b["body"]).get("name"))] = b
            except (ValueError, yaml.YAMLError):
                pass
    hits, checked = [], 0
    for b in _labelled_blocks(("command",)):
        for ln in b["body"].splitlines():
            target = (
                ln[len("> Skill ") :].strip() if ln.startswith("> Skill ") else None
            )
            if not target or "<" in target:
                continue
            checked += 1
            if target not in skills:
                hits.append(
                    _block_hit(b, f"invokes {target}, which no skill example is named")
                )
            elif "sc-" + target[len("sc:") :] not in text:
                hits.append(
                    _block_hit(b, f"the folder form of {target} is never shown")
                )
    assert checked, (
        "no command example invokes a concrete skill (> Skill sc:<name>-protocol)"
    )
    assert not hits, "command examples:\n" + _hits_message(hits)


def test_guide_example_frontmatter_parses():
    # parses what exists; passes when the guide has no labelled block with ---
    hits = []
    for b in _fenced_blocks(_guide_text()):
        if b["label"] in EXAMPLE_KINDS and b["body"].lstrip().startswith("---"):
            try:
                _frontmatter(b["body"])
            except (ValueError, yaml.YAMLError) as err:
                hits.append(_block_hit(b, f"frontmatter does not parse: {err}"))
    assert not hits, "frontmatter:\n" + _hits_message(hits)


def test_guide_skill_examples_use_the_repo_naming_form():
    text = _guide_text()
    prose = " ".join(line for _, _, line in _prose_lines(text))
    hits = []
    for b in _labelled_blocks(("skill",)):
        try:
            name = str(_frontmatter(b["body"]).get("name"))
        except (ValueError, yaml.YAMLError) as err:
            hits.append(_block_hit(b, f"frontmatter does not parse: {err}"))
            continue
        if name in SKILL_NAME_EXCEPTIONS:
            if name not in prose:
                hits.append(
                    _block_hit(
                        b, f"exception {name!r} is not named in the guide's text"
                    )
                )
            continue
        # a `<name>` placeholder reads as "x" after _frontmatter, so the template form sc:<name>-protocol matches
        if not re.fullmatch(r"sc:[a-z0-9-]+-protocol", name):
            hits.append(_block_hit(b, f"skill name {name!r} is not sc:<name>-protocol"))
        elif name != "sc:x-protocol" and "sc-" + name[len("sc:") :] not in text:
            hits.append(_block_hit(b, f"the folder form sc-{name[3:]} is never shown"))
    assert not hits, "skill examples:\n" + _hits_message(hits)


def test_guide_section_10_copies_no_frontmatter():
    rows = _section_lines(_guide_text(), "## 10. Complete Examples")
    assert rows, "the guide has no '## 10. Complete Examples' heading"
    hits = [
        _block_hit(b, "section 10 copies a file with --- frontmatter")
        for b in _fenced_blocks("\n".join(line for _, _, line in rows))
        if b["body"].lstrip().startswith("---")
    ]
    # the block lines are numbered inside the section text, so name the real line
    first = rows[0][0]
    hits = [(first + n - 1, heading, text) for n, heading, text in hits]
    assert not hits, "section 10:\n" + _hits_message(hits)


def test_guide_inline_repo_paths_exist():
    hits, checked = [], 0
    for n, heading, line in _prose_lines(_guide_text()):
        for span in re.findall(r"`([^`\n]+)`", line):
            path = re.sub(
                r"(?::\d+(?:-\d+)?)?(?:#\S*)?$", "", span.strip().split("::")[0]
            )
            if not path.startswith(REPO_PATH_PREFIXES):
                continue
            if any(ch in path for ch in "<>*{}") or "..." in path:
                continue
            checked += 1
            if not (REPO / path).exists():
                hits.append(
                    (n, heading, f"`{span}` does not exist under the repository")
                )
    assert checked, "the guide names no inline repository path"
    assert not hits, "dead inline paths:\n" + _hits_message(hits)


def test_guide_example_values_exist_in_real_commands():
    real = {key: [] for key in ("complexity", "mcp-servers", "category")}
    for path in sorted((REPO / "src/superclaude/commands").glob("*.md")):
        for line in path.read_text(encoding="utf-8").splitlines():
            for key in real:
                if line.startswith(f"{key}:"):
                    real[key].append(line[len(key) + 1 :].strip())
    hits = []
    for b in _labelled_blocks(("command",)):
        try:
            data = _frontmatter(b["body"])
        except (ValueError, yaml.YAMLError) as err:
            hits.append(_block_hit(b, f"frontmatter does not parse: {err}"))
            continue
        for key, lines in real.items():
            values = data.get(key)
            for value in values if isinstance(values, list) else [values]:
                if value is None:
                    continue
                if not any(str(value) in line for line in lines):
                    hits.append(
                        _block_hit(b, f"{key}: {value} occurs in no real command")
                    )
    assert not hits, "example values:\n" + _hits_message(hits)
