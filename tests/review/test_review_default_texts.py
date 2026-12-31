"""The texts say what the default environment is, and where Claude only is named (issue 1086)."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main

ROOT = Path(__file__).resolve().parents[2]
# Tests and task records may name it freely; every other file of the repository is searched.
NOT_SEARCHED = ("tests/", ".dev/")
# A new file that names anthropic-only has to be added here, after checking that it
# presents Claude only as a choice and not as the default.
NAMES_CLAUDE_ONLY = {
    "CHANGELOG.md",
    "docs/reference/model-aliases.md",
    "docs/reference/review-panel-callers.md",
    "docs/reference/review-panel-live7.md",
    "docs/testing/v6.4.0/user/D14-review-cli.md",
    "scripts/pinned_eval.py",
    # the caller evaluation runs Claude only unless a run says otherwise (issue 1115)
    "src/superclaude/cli/review/caller_eval/run.py",
    "src/superclaude/cli/review/caller_eval_cmd.py",
    "src/superclaude/cli/review/data/review-panel.live7.json",
    "src/superclaude/cli/review/data/review-panel.reflect-pre-x2.json",
    "src/superclaude/cli/review/data/review-panel.reflect-pre.json",
    "src/superclaude/cli/review/data/review-tiers.default.json",
    # the opt-in of /sc:design for a machine without the gateway (issue 1086)
    "src/superclaude/cli/review/panel_cmd.py",
    "src/superclaude/rules/prompts/document_review_loop_prompts.md",
    "src/superclaude/skills/sc-reflect-protocol/SKILL.md",
}
SENTENCE = (
    "The default environment is `gateway`; Claude only is an explicit choice (`--env "
    "anthropic-only` or `SUPERCLAUDE_REVIEW_ENV=anthropic-only`). The default reaches "
    "reflect's pre-work check and the document review loop, not reflect's post-work check "
    "or `superclaude reflect run`."
)
REFERENCE_PAGES = (
    "docs/reference/model-aliases.md",
    "docs/reference/review-panel-callers.md",
    "docs/reference/review-panel-live7.md",
)
TEST_GUIDE = "docs/testing/v6.4.0/user/D14-review-cli.md"
PANELS = "src/superclaude/cli/review/data"


def searched_files():
    """Every tracked or new file of the repository, ignored files left out."""
    listed = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    ).stdout.decode("utf-8")
    for name in listed.split("\0"):
        path = ROOT / name
        if name and not name.startswith(NOT_SEARCHED) and path.is_file():
            yield path


def test_the_search_reads_every_kind_of_file_but_tests_and_records():
    found = {path.relative_to(ROOT).as_posix() for path in searched_files()}
    for name in (
        "src/superclaude/skills/ccsession-tag/ccsession.env.example",
        "src/superclaude/hooks/scripts/pragmatic-subagent.js",
        "CONTRIBUTING.md",
        "scripts/pinned_eval.py",
    ):
        assert name in found, name
    assert not [name for name in found if name.startswith(NOT_SEARCHED)]


def test_only_listed_files_name_claude_only():
    found = {
        path.relative_to(ROOT).as_posix()
        for path in searched_files()
        if "anthropic-only" in path.read_text(encoding="utf-8", errors="ignore")
    }
    assert found == NAMES_CLAUDE_ONLY, (
        f"not listed: {sorted(found - NAMES_CLAUDE_ONLY)}; "
        f"listed but no longer naming it: {sorted(NAMES_CLAUDE_ONLY - found)}"
    )


@pytest.mark.parametrize("page", REFERENCE_PAGES)
def test_each_reference_page_states_the_default_and_its_reach(page):
    assert SENTENCE in (ROOT / page).read_text(encoding="utf-8")


def test_the_test_guide_states_the_default_and_its_reach():
    text = (ROOT / TEST_GUIDE).read_text(encoding="utf-8")
    assert "uses `$SUPERCLAUDE_REVIEW_ENV`, else `gateway`" in text
    assert "not reflect's post-work check or `superclaude reflect run`" in text


def descriptions() -> dict[str, str]:
    return {
        path.name: json.loads(path.read_text(encoding="utf-8")).get("description", "")
        for path in sorted((ROOT / PANELS).glob("review-panel.*.json"))
    }


def texts_about_the_default():
    for page in (*REFERENCE_PAGES, TEST_GUIDE):
        yield page, (ROOT / page).read_text(encoding="utf-8")
    yield from descriptions().items()
    for folder in ("commands", "skills", "agents", "core", "rules"):
        for path in sorted((ROOT / "src/superclaude" / folder).rglob("*.md")):
            # ccsession's pages name T3Model01 as a model slot, not as a panel switch
            if "ccsession-tag" not in path.parts:
                yield (
                    path.relative_to(ROOT).as_posix(),
                    path.read_text(encoding="utf-8"),
                )
    res = CliRunner().invoke(main, ["review", "panel", "resolve", "--help"])
    yield "panel resolve --help", res.output


def test_no_text_names_the_old_switch_or_the_old_default():
    bad = [
        where
        for where, text in texts_about_the_default()
        if "T3Model01" in text
        or "else anthropic-only" in text
        or "`anthropic-only` otherwise" in text
        or "default: anthropic-only" in text.lower()
    ]
    assert bad == []


@pytest.mark.parametrize("name", ["live7", "reflect-pre", "reflect-pre-x2"])
def test_the_changed_descriptions_call_claude_only_an_explicit_choice(name):
    text = descriptions()[f"review-panel.{name}.json"]
    assert "explicit" in text and "anthropic-only" in text


# old installed copies are visible (issue 1086)

AFTER_HEADING = "## After updating to the gateway default (issue 1086)"


def after_updating() -> str:
    page = (ROOT / "docs/reference/review-panel-callers.md").read_text(encoding="utf-8")
    return page.split(AFTER_HEADING, 1)[1].split("\n## ", 1)[0]


@pytest.mark.parametrize(
    "rule",
    [
        "Run `superclaude update`",
        "`pkill -f local-gateway-alias-proxy.py`. This affects every session using it",
        "Start a new session",
        "has no `--env anthropic-only`",
        "the four `reflect-reviewer-*` files exist",
        "`superclaude review panel resolve --help` lists `--launch-role`",
        "Without the new proxy every served model reads `unknown`",
        "More runs now end `partial`, so a tool that expects `success` must allow it",
        "An older usage-log loader skips the new rows",
        "Rolling back is a revert of the one pull request",
        "Open limit: an old installed skill with a new command looks like an explicit Claude-only choice",
    ],
)
def test_the_callers_page_says_how_to_update_and_check(rule):
    assert rule in after_updating()


def test_the_changelog_entry_is_labelled_and_points_to_the_page():
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    entry = log.split("## [Unreleased]", 1)[1].split("\n### ", 2)[1]
    heading = entry.splitlines()[0]
    assert heading.startswith("Changed: ") and "(issue 1086)" in heading
    assert (
        "review-panel-callers.md#after-updating-to-the-gateway-default-issue-1086"
        in entry
    )
    assert (
        len(list((ROOT / "src/superclaude/agents").glob("reflect-reviewer-*.md"))) == 4
    )
