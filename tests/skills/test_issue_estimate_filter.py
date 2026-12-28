"""Behavior tests for the /sc:issue estimate filter script (FR-39, FR-40, FR-43).

Enforcement type: EXECUTABLE (script behavior). The script is loaded by path, the
same way test_issue_repo_resolution.py loads origin_repo.py; the exit-code and
stdout contract is also checked through a real subprocess.

The fixtures are built inline. The body of issue 721 and its backlog review
comment are the real text of the fork's issue (read-only fetch of title, body and
comments of IronbellyOrg/IronClaude issue 721 on 2026-12-01, trimmed to the lines
used here), plus the "Effort Estimate (hours) and Complexity" section that the
create template for a complex feature writes, which issue 721 itself lacks. The
scout report fixture is the real scout of issue 721 trimmed, plus invented rows
that carry an ignored path and a hours figure in a title. Every fixture line is
tagged by hand: ``K`` the line must survive, ``M`` it states a complexity, effort,
size or hours value and must be masked, ``B`` a blank line.
"""

import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

_REPO_ROOT = Path(__file__).resolve().parents[2]
_SKILL = _REPO_ROOT / "src/superclaude/skills/sc-issue-protocol"
_SCRIPT = _SKILL / "scripts/estimate_filter.py"
_spec = importlib.util.spec_from_file_location("estimate_filter", _SCRIPT)
ef = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ef)

# The write verbs of test_worker_contract.py (WRITE_VERB_RE), pinned here as a literal.
_WRITE_VERBS = re.compile(
    r"\b(?:git(?:\s+-C\s+\S+)?\s+(?:add|commit|push|merge|stash|update-ref"
    r"|worktree\s+(?:add|remove))|gh\s+(?:pr|api))(?![\w-])"
)

RUN = "20261201T013246Z-a1b2c3"
MASK = "[masked line]"

# --- fixtures -----------------------------------------------------------------------

BODY_TAGGED = """\
K|## Feature Summary
B|
K|Refactor the `/sc:issue --claim` pipeline so its effort and complexity estimates are grounded, informed by research and by parallel tests against actual agent working time.
B|
K|## Problem Statement
B|
M|A small change confined to one template folder was rated "complex" at a figure over the 16-hour line, although the work was a few hours. Four causes were found in the pipeline:
B|
K|- The hours figure is written with no per-piece breakdown, so nothing can be checked.
K|- The detail worker is told the first lookup's complexity guess, so its estimate is anchored on it.
K|- The rule "more than one subsystem" in `refs/claim.md` is undefined, and it fired on a single folder.
M|- The 16-hour cut decides the default launch level: a feature over 16 hours only plans, a feature at or under 16 hours also builds. A borderline number therefore decides how far the launched agent goes.
B|
K|## User Story
B|
K|As someone claiming an issue, I want a grounded effort and complexity estimate so that the launch level reflects the work involved.
B|
K|## Proposed Solution
B|
K|First, research how similar effort and complexity estimation problems have been handled with Jev, the TypeSafe System One decision model (typed questions answered with calibrated probabilities). Then brainstorm a series of parallel back-tests that compare past issue completions and implementations with the active working time they actually took. Use the findings to refactor the claim estimate and complexity process, including the rubric and the launch-level rule that depends on it.
B|
K|## Acceptance Criteria
B|
K|- [ ] Research documents relevant Jev use cases and informs a series of parallel back-test designs against past issue implementations.
K|- [ ] Back-tests compare estimates with **active working time**, the time from the start to the finish of the agent's work, excluding idle periods such as waiting for a person, holds and sleep. Wall-clock elapsed time is not used, because it contains a lot of idle time.
K|- [ ] The research records where active time can be recorded or reconstructed. Session or transcript timestamps and Orca worker dispatch and `worker_done` times are possible leads, not established data sources.
K|- [ ] The refactored pipeline requires a per-piece hours breakdown, removes the anchoring on the first guess, defines "subsystem", and evaluates its effect on the launch-level decision on both sides of the 16-hour line.
B|
K|## Out of Scope
B|
K|Not known yet.
B|
K|## Components Affected
B|
K|Paths in `IronbellyOrg/IronClaude` on `master` (verified to exist through the GitHub contents API; the skill's folder holds `SKILL.md`, `refs/`, `scripts/` and `templates/`):
B|
K|- `src/superclaude/skills/sc-issue-protocol/refs/claim.md`: the Wave 4 effort and complexity rubric and the Wave 5 launch-level rule.
K|- `src/superclaude/skills/sc-issue-protocol/refs/create.md`: Wave 2 maps create depth to the Complexity field.
K|- `src/superclaude/skills/sc-issue-protocol/SKILL.md`: overview of both modes.
K|- The claim detail workers `issue-worker-t1` and `issue-worker-t2` under `src/superclaude/agents/` (path not verified).
B|
K|## Related Issues/PRs
B|
K|None.
B|
K|## Priority
B|
K|Medium: planned feature that improves claim estimates and the launch decision (Priority rule set: a planned feature).
B|
K|## Fix approach
B|
K|Repo: IronbellyOrg/IronClaude. Base branch: `master` (the repository's default branch).
B|
K|Commands, in order: `/sc:research` (Jev use cases), `/sc:brainstorm` (parallel back-test designs), `/sc:workflow`, `/sc:implement`, `/sc:pr-submit --monitor 3`.
B|
K|Steps, in order:
B|
K|- Step 1: Research Jev and active-time evidence for the estimation problem in `refs/claim.md`; then brainstorm parallel historical back-tests and a measurement method that excludes idle time.
K|- Step 2: Plan and implement the evidence-backed changes to `refs/claim.md`, the claim detail workers and, if the findings warrant it, the create-depth rule in `refs/create.md`; align the `SKILL.md` overview. Submit the change for review.
B|
K|## Test plan
B|
K|- Tests to add or change: **Assumption:** extend the existing issue-protocol tests, if there are any (not verified), to cover independent sizing, per-piece effort, subsystem classification and the 16-hour launch boundary; use the agreed historical back-tests to compare estimates with measured active work.
K|- Regression gate: **Assumption:** the repository's full test suite, lint and sync checks, using the commands documented in that checkout.
K|- How a reviewer verifies: review the Jev research, the parallel back-test designs and the active-time evidence; run the documented test, lint and sync commands and confirm they pass, including both sides of the 16-hour boundary.
B|
M|<!-- sc:issue:create template=issue-feature-simple -->
B|
M|## Effort Estimate (hours) and Complexity
B|
M|- Effort Estimate (hours): 12
M|- Complexity: complex, because two subsystems change
"""

REVIEW_COMMENT_TAGGED = """\
K|## Backlog review, 2026-11-24
B|
K|Read-only review of this issue against the current source and its history (automated analysis, then an independent evidence review that passed).
B|
K|- **State:** still-relevant
M|- **Complexity / size:** Complex / L
K|- **Priority:** P2
B|
K|#### Concrete next steps
K|These are remaining backlog recommendations, not changes performed or authorization to launch experiments.
B|
K|1. Research Jev use cases for grounded estimation, then identify which historical session, transcript or Orca records can support active working time. Treat dispatch-to-completion duration as wall-clock evidence only until idle, owner waits, holds and sleep can be excluded; document missing data rather than inventing active hours. No source of reliable active-time data was established by this review.
K|2. Brainstorm parallel historical back-test designs from that evidence. Freeze the task sample, independent estimate inputs, per-piece work categories, idle-exclusion method and comparison measures before measuring results; include examples on both sides of the 16-hour boundary and single-folder changes. Distinguish designs from observed runs.
K|3. Plan and implement the supported estimate changes together: require a per-piece hours breakdown in the summary, prevent the detail estimator from receiving the first complexity guess while preserving factual scout evidence, define subsystem, and evaluate whether the current launch rule should change. Do not choose a replacement cutoff or install Jev solely on this static review.
K|5. Extend the existing issue-protocol tests for independent inputs, per-piece totals, subsystem examples, and 16-hour/either-side routing cases. Preserve explicit pipeline overrides and invalid-input fallback unless the approved design changes them.
B|
K|- [#636, choose the default claim pipeline from issue type/complexity/hours](https://github.com/IronbellyOrg/IronClaude/pull/636), MERGED: it is background for the 16-hour decision, not completion of #721.
"""

FINDINGS_COMMENT = (
    "The full findings file for this issue is at "
    "https://github.com/IronbellyOrg/IronClaude/blob/05ef7aac089e545ac78c7bf098df05bef6f5c8ed"
    "/.dev/issuecleanup/g5/721/findings.md. It is part of PR 861."
)

ACCURACY_COMMENT = """\
## Accuracy check for #721

**Verdict:** out_of_date ACCURACY-ONLY-7f3a

| 1 | "The hours figure is written with no per-piece breakdown" | still true | `refs/claim.md:61` |

<!-- sc:issue:accuracy-check -->
"""

CLAIM_COMMENT = """\
## Claimed by @clayphi CLAIM-ONLY-91c2

- **Accuracy check:** out_of_date

- **Effort estimate:** 36 hours
- **Complexity:** complex
- **Type:** feature

<!-- sc:issue:claim -->
"""

SCOUT_TEMPLATE = """\
# Scout report

- Mode: claim
- Repo: IronbellyOrg/IronClaude
- Written by: issue-worker-t3

## Claim

- Issue: #721
- Created at: 2026-11-22T00:23:14Z

### Merged pull requests since creation

- Result truncated at the 200 limit: no (88 results).

| PR | Title | Merged at | Changed files |
|---|---|---|---|
| [#931](https://github.com/IronbellyOrg/IronClaude/pull/931) | Add addendum epic and stories | 2026-11-28T21:10:33Z | `.dev/iterations/iteration-3/stories/721.md`, `.dev/iterations/iteration-3/epics/E2B-clay.md`, other stories and README |
| [#856](https://github.com/IronbellyOrg/IronClaude/pull/856) | Release integration into master | 2026-11-26T04:28:32Z | `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, launch-level observations and tests |
| [#852](https://github.com/IronbellyOrg/IronClaude/pull/852) | Ask only on supported create contradiction | 2026-11-26T11:28:07Z | `src/superclaude/agents/issue-worker-t1.md`, `.claude/agents/issue-worker-t1.md`, `docs/generated/report.md`, `tests/skills/test_issue_protocol.py` |
| #777 | Cap claim runs at 8 hours | 2026-11-27T10:00:00Z | `src/superclaude/cli/main.py` |

### Commits on the default branch since creation

| Commit | Changed files |
|---|---|
| ee57a8701, 6db752424 | `.dev/iterations/iteration-3/stories/721.md` |
| 5e9195405, 9421d87dd | `src/superclaude/skills/sc-issue-protocol/SKILL.md`, `refs/claim.md`, `.claude/skills/x/SKILL.md` |
| 4e35750e7 | `src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py` |

### First guesses

{GUESSES}

## Create

### Repo labels

bug
"""

GUESSES = """\
- Complexity: complex: GUESS-MARKER-3b9d research and coordinated changes.
- Type: feature: the issue requests a new estimation process."""

REGISTRY = {
    "repository": "IronbellyOrg/IronClaude",
    "ignore": [".dev/", ".claude/", "docs/generated/"],
    "entries": [],
}


def _untag(block):
    """Return (text, expectations): expectations is a list of (tag, line) pairs."""
    lines, pairs = [], []
    for raw in block.splitlines():
        tag, _, line = raw.partition("|")
        assert tag in ("K", "M", "B"), raw
        lines.append(line)
        if tag != "B":
            pairs.append((tag, line))
    return "\n".join(lines) + "\n", pairs


BODY_TEXT, BODY_PAIRS = _untag(BODY_TAGGED)
REVIEW_TEXT, REVIEW_PAIRS = _untag(REVIEW_COMMENT_TAGGED)


def _scout(guesses=GUESSES):
    return SCOUT_TEMPLATE.replace("{GUESSES}", guesses)


def _issue(body=BODY_TEXT, extra_comments=(), review=REVIEW_TEXT, title=None, **fields):
    issue = {
        "title": title
        or "[FEATURE] Refactor the claim pipeline to accurately estimate time"
        " and complexity",
        "body": body,
        "comments": [
            *({"body": c} for c in extra_comments),
            {"body": review},
            {"body": FINDINGS_COMMENT},
            {"body": ACCURACY_COMMENT},
            {"body": CLAIM_COMMENT},
        ],
    }
    issue.update(fields)
    return issue


class Setup:
    """One scratch checkout: an issue file, a scout file, a registry, a root."""

    def __init__(self, tmp_path, capsys):
        self.tmp = tmp_path
        self.capsys = capsys
        self.root = tmp_path / "repo"
        self.root.mkdir()
        self.claim = tmp_path / "claim"
        self.registry = tmp_path / "registry.json"
        self.registry.write_text(json.dumps(REGISTRY))
        self.issue_file = tmp_path / "issue.json"
        self.scout_file = tmp_path / "scout.md"

    def run(self, issue=None, scout=None, run=RUN, registry=True, extra=()):
        self.issue_file.write_text(json.dumps(issue or _issue()))
        self.scout_file.write_text(scout if scout is not None else _scout())
        argv = [
            "--issue", str(self.issue_file),
            "--scout", str(self.scout_file),
            "--run", run,
            "--claim-folder", str(self.claim),
            "--root", str(self.root),
            *(["--registry", str(self.registry)] if registry else []),
            *extra,
        ]  # fmt: skip
        self.capsys.readouterr()
        assert ef.main(argv) == 0
        out = self.capsys.readouterr().out
        assert out.count("\n") == 1, "exactly one JSON line on stdout"
        return json.loads(out)

    def input_text(self, run=RUN):
        return (self.claim / "estimate" / run / "input.md").read_text()


@pytest.fixture
def box(tmp_path, capsys):
    return Setup(tmp_path, capsys)


def _between(text, start, end):
    head = text.index(start) + len(start)
    return text[head : text.index(end, head)]


def _body_lines(text):
    section = _between(text, "\n## Issue body\n\n", "\n\n## Comments\n\n")
    return [line for line in section.split("\n") if line.strip()]


def _comment_lines(text):
    section = _between(text, "\n## Comments\n\n", "\n\n## Merged pull requests\n\n")
    return [
        line
        for line in section.split("\n")
        if line.strip() and not re.fullmatch(r"### Comment \d+", line)
    ]


def _pr_lines(text):
    section = text.split("\n## Merged pull requests\n\n", 1)[1]
    return section.split("\n\n## Commits\n\n")[0].split("\n")


def _commit_lines(text):
    return text.split("\n## Commits\n\n", 1)[1].rstrip("\n").split("\n")


# --- comments ----------------------------------------------------------------------


def test_claim_marker_comment_dropped_whole(box):
    result = box.run()
    text = box.input_text()
    assert result["dropped_comments"] == 2
    for gone in ("CLAIM-ONLY-91c2", "Claimed by", "36 hours", "- **Type:** feature"):
        assert gone not in text
    assert "sc:issue:claim" not in text


def test_accuracy_check_comment_dropped_whole(box):
    box.run()
    text = box.input_text()
    for gone in ("ACCURACY-ONLY-7f3a", "Accuracy check for", "out_of_date"):
        assert gone not in text
    assert "sc:issue:accuracy-check" not in text


def test_kept_comments_are_numbered_by_kept_comments_only(box):
    box.run()
    text = box.input_text()
    assert re.findall(r"^### Comment \d+$", text, re.M) == [
        "### Comment 1",
        "### Comment 2",
    ]
    assert "### Comment 1\n\n## Backlog review, 2026-11-24" in text
    assert "full findings file for this issue" in text


# --- masking -----------------------------------------------------------------------


def test_line_naming_hours_masked(box):
    comment = "Plan.\nIt should take about 8 hours of work.\nSecond line stays."
    box.run(_issue(extra_comments=[comment]))
    lines = _comment_lines(box.input_text())
    assert "Plan." in lines and "Second line stays." in lines
    assert "It should take about 8 hours of work." not in lines
    assert "8 hours" not in box.input_text().split("## Merged pull requests")[0]


def test_complexity_size_line_from_the_721_review_comment_masked(box):
    box.run()
    text = box.input_text()
    assert "Complex / L" not in text
    assert "Complexity / size" not in text
    lines = _comment_lines(text)
    at = lines.index("- **State:** still-relevant")
    assert lines[at : at + 3] == [
        "- **State:** still-relevant",
        MASK,
        "- **Priority:** P2",
    ]


def test_body_effort_estimate_and_complexity_lines_always_masked(box):
    box.run()
    text = box.input_text()
    for gone in ("Effort Estimate (hours)", "Complexity: complex", "two subsystems"):
        assert gone not in text
    assert _body_lines(text)[-3:] == [MASK, MASK, MASK]


def test_requirement_lines_of_the_721_body_survive(box):
    box.run()
    lines = _body_lines(box.input_text())
    for needle in (
        "- [ ] Back-tests compare estimates with **active working time**",
        "- [ ] The refactored pipeline requires a per-piece hours breakdown",
        "- The hours figure is written with no per-piece breakdown",
        "- Step 2: Plan and implement the evidence-backed changes",
    ):
        assert any(line.startswith(needle) for line in lines), needle


def test_the_title_is_kept_or_masked_like_a_line(box):
    box.run(_issue(title="Cap claim runs at 8 hours"))
    assert box.input_text().startswith(f"# {MASK}\n\n## Issue body\n")
    box.run(_issue(title="Estimate claims from evidence"), run="r2")
    assert box.input_text("r2").startswith("# Estimate claims from evidence\n")


# One entry per way a line is masked or kept: the pinned behavior of MASK_PATTERNS.
MASKED_LINES = [
    "Effort Estimate (hours): 12",
    "- Effort Estimate (hours): Not known yet",
    "## Effort Estimate (hours) and Complexity",
    "Complexity: complex",
    "- Complexity: simple, a one-folder change",
    "Complexity",
    "Complexity of the pipeline is a concern.",
    "**Complexity / size:** Complex / L",
    "| Complexity | medium |",
    "- **Effort estimate:** 36 hours",
    "Estimated effort: 3 days",
    "Size: M",
    "T-shirt size: XL",
    "It should take about 8 hours.",
    "Roughly 2.5h of work",
    "4-8 hrs",
    "This is a 12-hour task.",
    "It will take 3 days to finish.",
    "Story points: 5",
    "That is 3 story points.",
    "Worth 5 pts.",
    "The change was rated complex by the first lookup.",
    "I think this is a complex feature.",
    "Sized XL by the team",
    "size: l",
    "<!-- sc:issue:create template=issue-feature-complex -->",
    "<!-- sc:issue:create template=issue-bug-simple -->",
    "Over the 16 hours limit",
    "`Complexity`: complex",
    "`Effort Estimate (hours)`: 5",
    '"complexity": "complex",',
    '"estimated": "complex"',
    "effort_estimate_hours: 12",
    "36 man-hours",
    "36 person hours",
    "36 working hours",
    "36 person-hours",
    "12 staff hours",
]
KEPT_LINES = [
    "The hours figure is written with no per-piece breakdown.",
    "Refactor the pipeline so its effort and complexity estimates are grounded.",
    "## Feature Summary",
    "Evaluate the 16-hour line on both sides.",
    "Both sides of the 16-hour boundary and single-folder changes.",
    "16-hour/either-side routing cases",
    "It is background for the 16-hour decision.",
    "A 16-hour cut decides the launch level.",
    "- Back-tests compare estimates with **active working time**.",
    "Use the size of the folder as one input.",
    "Size matters: it is one input.",
    "Complex-claim routing is described below.",
    "Wave 4 takes the estimate from the worker.",
    "Priority: Medium: planned feature that improves claim estimates",
    "Tests: 5 passed in 3 minutes",
    "Keep retries under 30 days of retention.",
    "The L2 cache holds hours of data.",
    "Run the tests 3 times.",
    "<!-- sc:issue:create template=issue-feature -->",
    "the hours figure is written with no per-piece breakdown",
    "Explain what the `complexity` field means in the rubric.",
    "The `effort_estimate` key is read by the launch rule only.",
    "Working hours of the reviewer are not recorded.",
]


@pytest.mark.parametrize("line", MASKED_LINES)
def test_pinned_masked_line(line):
    assert ef.is_masked(line)
    assert ef.filter_text(line) == ([MASK], 0, 1)


@pytest.mark.parametrize("line", KEPT_LINES)
def test_pinned_kept_line(line):
    assert not ef.is_masked(line)
    assert ef.filter_text(line) == ([line], 1, 0)


def test_mask_patterns_are_a_closed_tuple_of_compiled_regexes():
    assert isinstance(ef.MASK_PATTERNS, tuple)
    assert ef.MASK_PATTERNS
    assert all(isinstance(p, re.Pattern) for p in ef.MASK_PATTERNS)
    assert ef.MASK_TEXT == MASK


def test_masked_text_is_constant_whatever_the_masked_content():
    one = ef.filter_text("- Effort Estimate (hours): 4\n- Complexity: simple")
    two = ef.filter_text("- Effort Estimate (hours): 400\n- Complexity: complex")
    assert one == two == ([MASK, MASK], 0, 2)


# --- the scout report --------------------------------------------------------------


def test_first_guesses_block_never_present_in_the_output(box):
    box.run()
    text = box.input_text()
    assert "GUESS-MARKER-3b9d" not in text
    assert "First guesses" not in text
    assert "the issue requests a new estimation process" not in text


def test_first_guesses_cut_runs_to_the_next_heading_only():
    prs, commits = ef.parse_scout(
        "### Merged pull requests since creation\n\n"
        "| PR | Title | Merged at | Changed files |\n|---|---|---|---|\n"
        "| #1 | Before | 2026-01-01 | `a.py` |\n\n"
        "### First guesses\n\n"
        "| #2 | Inside the block | 2026-01-02 | `b.py` |\n\n"
        "### Merged pull requests since creation\n\n"
        "| #3 | After the block | 2026-01-03 | `c.py` |\n",
        ef.DEFAULT_IGNORE,
    )
    assert [number for number, *_ in prs] == ["1", "3"]
    assert commits == []


def test_dev_and_claude_paths_dropped_and_registry_ignore_path_dropped(box):
    box.run()
    text = box.input_text()
    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
    for gone in (".dev/", ".claude/", "docs/generated/", "721.md", "E2B-clay"):
        assert gone not in facts
    assert _pr_lines(text) == [
        "- #931 | Add addendum epic and stories | 2026-11-28T21:10:33Z | none",
        "- #856 | Release integration into master | 2026-11-26T04:28:32Z | "
        "src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
        "- #852 | Ask only on supported create contradiction | "
        "2026-11-26T11:28:07Z | src/superclaude/agents/issue-worker-t1.md, "
        "tests/skills/test_issue_protocol.py",
        f"- #777 | {MASK} | 2026-11-27T10:00:00Z | src/superclaude/cli/main.py",
    ]
    assert _commit_lines(text) == [
        "- 5e9195405 | src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
        "- 9421d87dd | src/superclaude/skills/sc-issue-protocol/SKILL.md, refs/claim.md",
        "- 4e35750e7 | src/superclaude/skills/sc-issue-protocol/scripts/orca_worktree.py",
    ]


def test_without_a_registry_dev_and_claude_are_still_dropped(box):
    box.run(registry=False, run="r-none")
    text = box.input_text("r-none")
    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
    assert ".dev/" not in facts and ".claude/" not in facts
    assert "docs/generated/report.md" in facts  # only the registry drops it
    box.registry.write_text("{ not json")
    box.run(run="r-bad")
    text = box.input_text("r-bad")
    facts = "\n".join(_pr_lines(text) + _commit_lines(text))
    assert ".dev/" not in facts and ".claude/" not in facts
    assert "docs/generated/report.md" in facts


def test_without_a_registry_argument_the_constants_registry_of_the_root_is_used(box):
    """The claim passes no --registry; the filter drops what the classifier ignores."""
    registry = box.root / ".dev" / "estimation" / "subsystems.json"
    registry.parent.mkdir(parents=True)
    registry.write_text(json.dumps(REGISTRY))
    box.run(registry=False, run="r-default")
    facts = "\n".join(
        _pr_lines(box.input_text("r-default"))
        + _commit_lines(box.input_text("r-default"))
    )
    assert "docs/generated/" not in facts  # dropped by the registry's ignore list
    # a registry argument still wins over the default
    other = dict(REGISTRY, ignore=[".dev/", ".claude/"])
    box.registry.write_text(json.dumps(other))
    box.run(run="r-arg")
    arg_facts = "\n".join(
        _pr_lines(box.input_text("r-arg")) + _commit_lines(box.input_text("r-arg"))
    )
    assert "docs/generated/" in arg_facts


def test_registry_ignore_is_a_plain_prefix(box):
    registry = dict(REGISTRY, ignore=[".dev/", ".claude/", "tests/"])
    box.registry.write_text(json.dumps(registry))
    box.run()
    text = box.input_text()
    assert "tests/skills/test_issue_protocol.py" not in text
    assert "docs/generated/report.md" in text


def test_ignored_prefix_is_tested_on_the_normalized_path():
    ignore = (".dev/", ".claude/")
    cell = (
        "`src/superclaude/skills/sc-issue-protocol/../../../../.dev/x.md`, "
        "`./.dev/y.md`, `.dev/`, `./`, `src/a.py`, `src//b.py`, `docs/`"
    )
    # `..` that lands in .dev/ and a plain ./ or .dev/ are dropped; the rest is kept as written
    assert ef.clean_paths(cell, ignore) == ["src/a.py", "src//b.py", "docs/"]


def test_scout_with_no_tables_gives_empty_fact_sections(box):
    box.run(scout="# Scout report\n\nNothing known yet.\n")
    text = box.input_text()
    assert text.endswith("## Merged pull requests\n\n(none)\n\n## Commits\n\n(none)\n")


# --- determinism, runs and the pointer ---------------------------------------------


def test_same_input_gives_byte_identical_output(box):
    box.run(run="first")
    first = box.input_text("first")
    box.run(run="second")
    assert box.input_text("second").encode() == first.encode()
    box.run(run="first")
    assert box.input_text("first").encode() == first.encode()


def test_result_line_and_counts(box):
    result = box.run()
    root = box.root.resolve()
    run_dir = box.claim.resolve() / "estimate" / RUN
    assert result["status"] == "ok"
    assert result["input"] == str(run_dir / "input.md")
    assert result["output"] == str(run_dir / "output.md")
    assert result["pointer"] == str(root / ".dev/estimate-active-run.json")
    assert result["replaced_pointer"] is None
    assert result["dropped_comments"] == 2
    expected_keep = sum(1 for t, _ in BODY_PAIRS + REVIEW_PAIRS if t == "K") + 1
    expected_mask = sum(1 for t, _ in BODY_PAIRS + REVIEW_PAIRS if t == "M")
    assert result["kept_lines"] == expected_keep  # +1: the findings comment
    assert result["masked_lines"] == expected_mask + 1  # +1: the PR #777 title
    assert not (run_dir / "output.md").exists(), "the agent writes output.md"


def test_pointer_file_holds_the_fields(box):
    result = box.run()
    pointer = Path(result["pointer"])
    root = box.root.resolve()
    run_dir = box.claim.resolve() / "estimate" / RUN
    data = json.loads(pointer.read_text())
    assert sorted(data) == ["definitions", "input", "output", "root", "run_id"]
    assert data == {
        "run_id": RUN,
        "input": str(run_dir / "input.md"),
        "output": str(run_dir / "output.md"),
        "definitions": str((_SKILL / "refs/estimate.md").resolve()),
        "root": str(root),
    }
    assert pointer.read_text() == json.dumps(data, indent=2, sort_keys=True) + "\n"
    custom = box.tmp / "defs" / "estimate.md"
    box.run(run="r2", extra=["--definitions", str(custom)])
    assert json.loads(pointer.read_text())["definitions"] == str(custom.resolve())


def test_second_run_replaces_the_pointer_and_says_so(box):
    first = box.run(run="run-one")
    second = box.run(run="run-two")
    assert first["replaced_pointer"] is None
    assert second["replaced_pointer"] == "run-one"
    pointer = json.loads(Path(second["pointer"]).read_text())
    assert pointer["run_id"] == "run-two"
    assert pointer["input"].endswith("estimate/run-two/input.md")
    assert box.run(run="run-two")["replaced_pointer"] == "run-two"


def test_unreadable_pointer_is_replaced_and_reported_unknown(box):
    pointer = box.root / ".dev" / "estimate-active-run.json"
    pointer.parent.mkdir()
    pointer.write_text("{ broken")
    assert box.run()["replaced_pointer"] == "unknown"
    assert json.loads(pointer.read_text())["run_id"] == RUN


def test_another_runs_files_are_never_touched(box):
    other = box.claim / "estimate" / "other-run"
    other.mkdir(parents=True)
    kept = {
        "input.md": b"old input\n",
        "output.md": b"old output\n",
        "result.json": b"{}\n",
    }
    for name, data in kept.items():
        (other / name).write_bytes(data)
    box.run()
    assert {p.name for p in (box.claim / "estimate").iterdir()} == {"other-run", RUN}
    for name, data in kept.items():
        assert (other / name).read_bytes() == data
    assert sorted(p.name for p in (box.claim / "estimate" / RUN).iterdir()) == [
        "input.md"
    ]


def test_the_filter_writes_no_table_path_and_no_other_file(box):
    box.run()
    written = sorted(
        p.relative_to(box.tmp).as_posix()
        for p in box.tmp.rglob("*")
        if p.is_file() and p.name not in ("issue.json", "scout.md", "registry.json")
    )
    assert written == [
        f"claim/estimate/{RUN}/input.md",
        "repo/.dev/estimate-active-run.json",
    ]
    for name in written:
        assert "estimate-table" not in (box.tmp / name).read_text()


def test_only_the_named_files_are_read(box, monkeypatch):
    reads = []
    real = Path.read_text

    def spy(self, *args, **kwargs):
        reads.append(self.resolve())
        return real(self, *args, **kwargs)

    box.run(run="before")  # leaves a pointer behind
    monkeypatch.setattr(Path, "read_text", spy)
    box.run(run="after")
    assert sorted(set(reads)) == sorted(
        {
            box.issue_file.resolve(),
            box.scout_file.resolve(),
            box.registry.resolve(),
            (box.root / ".dev/estimate-active-run.json").resolve(),
        }
    )


def test_gitignore_lists_the_pointer_file():
    lines = (_REPO_ROOT / ".gitignore").read_text().splitlines()
    assert ".dev/estimate-active-run.json" in lines


# --- the invariance fixture of FR-39 -----------------------------------------------


def _same_bytes(box, base, changed, scout_base=None, scout_changed=None):
    box.run(base, scout_base, run="base")
    box.run(changed, scout_changed, run="changed")
    assert box.input_text("changed").encode() == box.input_text("base").encode()


def test_invariance_scout_guess(box):
    other = (
        "- Complexity: simple: nothing is needed.\n"
        "- Type: bug: a different guess GUESS-MARKER-0000."
    )
    _same_bytes(box, None, None, _scout(), _scout(other))
    assert "GUESS-MARKER" not in box.input_text("changed")


def test_invariance_complexity_field(box):
    body = BODY_TEXT.replace(
        "- Complexity: complex, because two subsystems change",
        "- Complexity: simple, one folder and one test file",
    )
    changed = _issue(body, complexity="simple", labels=[{"name": "size:XL"}])
    base = _issue(complexity="complex", labels=[{"name": "size:S"}])
    _same_bytes(box, base, changed)


def test_invariance_body_effort_lines(box):
    body = BODY_TEXT.replace(
        "- Effort Estimate (hours): 12", "- Effort Estimate (hours): 40.5"
    )
    assert body != BODY_TEXT
    _same_bytes(box, None, _issue(body))


def test_invariance_earlier_marked_comments(box):
    earlier = "## Claimed by @someone\n\n- **Effort estimate:** 9 hours\n" + (
        "<!-- sc:issue:claim -->"
    )
    old_accuracy = "Old check, Complexity: simple\n<!-- sc:issue:accuracy-check -->"
    changed = _issue(extra_comments=[earlier, old_accuracy])
    changed["comments"][-1]["body"] = CLAIM_COMMENT.replace("36 hours", "2 hours")
    result_base = box.run(None, run="base")
    _same_bytes(box, None, changed)
    assert result_base["dropped_comments"] == 2


def test_invariance_original_hours(box):
    review = REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
        "\n- **Effort estimate:** 36 hours\n"
    )
    other = REVIEW_TEXT.replace("Complex / L", "Simple / XS") + (
        "\n- **Effort estimate:** 2 hours\n"
    )
    _same_bytes(box, _issue(review=review), _issue(review=other))


def test_invariance_issue_fields_other_than_text_are_not_read(box):
    noisy = _issue(
        state="CLOSED",
        labels=[{"name": "complexity:high"}, {"name": "size:XL"}],
        assignees=[{"login": "Effort-8-hours"}],
        author={"login": "complex-L"},
        createdAt="2026-01-01T00:00:00Z",
        url="https://github.com/IronbellyOrg/IronClaude/issues/721",
        number=721,
    )
    _same_bytes(box, None, noisy)


# --- precision ---------------------------------------------------------------------


def test_precision_report_on_the_fixture_set(box, capsys):
    box.run()
    text = box.input_text()
    actual = _body_lines(text) + _comment_lines(text)
    expected = list(BODY_PAIRS)
    expected += [p for p in REVIEW_PAIRS]
    expected += [("K", FINDINGS_COMMENT)]
    assert len(actual) == len(expected), "every fixture line keeps its position"
    keep_total = keep_survived = mask_total = mask_masked = 0
    lost, leaked = [], []
    for (tag, line), shown in zip(expected, actual):
        if tag == "K":
            keep_total += 1
            if shown == line.rstrip():
                keep_survived += 1
            else:
                lost.append(line)
        else:
            mask_total += 1
            if shown == MASK:
                mask_masked += 1
            else:
                leaked.append(line)
    # the pinned lines count too: every MASKED_LINES line must be masked and
    # every KEPT_LINES line must survive
    for line in MASKED_LINES:
        mask_total += 1
        if ef.filter_text(line)[0] == [MASK]:
            mask_masked += 1
        else:
            leaked.append(line)
    for line in KEPT_LINES:
        keep_total += 1
        if ef.filter_text(line)[0] == [line]:
            keep_survived += 1
        else:
            lost.append(line)
    with capsys.disabled():
        print(
            "\nESTIMATE FILTER PRECISION (fixture set: issue 721 body, its review "
            "comment, findings comment, MASKED_LINES and KEPT_LINES)\n"
            f"  lines that should survive: {keep_total}; survived: {keep_survived}"
            f" (precision {100 * keep_survived / keep_total:.1f}%)\n"
            f"  lines that should be masked: {mask_total}; masked: {mask_masked}"
            f" (recall {100 * mask_masked / mask_total:.1f}%)\n"
            f"  masked-pattern fixture lines that survived: {len(leaked)}\n"
            f"  requirement lines lost: {len(lost)}"
        )
    assert leaked == [], "a masked-pattern fixture line survived"
    assert lost == [], "a requirement line was lost"
    assert keep_total > 40 and mask_total >= 6


# --- failures and bad invocations --------------------------------------------------


def test_missing_scout_file_is_a_failed_result_without_input(box):
    box.issue_file.write_text(json.dumps(_issue()))
    box.capsys.readouterr()
    code = ef.main(
        [
            "--issue",
            str(box.issue_file),
            "--scout",
            str(box.tmp / "absent.md"),
            "--run",
            RUN,
            "--claim-folder",
            str(box.claim),
            "--root",
            str(box.root),
        ]  # fmt: skip
    )
    result = json.loads(box.capsys.readouterr().out)
    assert code == 0
    assert result["status"] == "failed"
    assert "scout" in result["cause"]
    assert not (box.claim / "estimate").exists()
    assert not (box.root / ".dev").exists()


@pytest.mark.parametrize(
    ("content", "word"),
    [("{ not json", "not valid JSON"), ("[1, 2]", "not an object"), ("", "JSON")],
)
def test_bad_issue_json_is_a_failed_result(box, content, word):
    box.issue_file.write_text(content)
    box.scout_file.write_text(_scout())
    box.capsys.readouterr()
    code = ef.main(
        [
            "--issue",
            str(box.issue_file),
            "--scout",
            str(box.scout_file),
            "--run",
            RUN,
            "--claim-folder",
            str(box.claim),
            "--root",
            str(box.root),
        ]  # fmt: skip
    )
    result = json.loads(box.capsys.readouterr().out)
    assert code == 0 and result["status"] == "failed" and word in result["cause"]
    assert not (box.claim / "estimate").exists()


def test_wrongly_typed_issue_fields_and_missing_root_are_failed_results(box):
    assert box.run({"title": 5, "body": "x"})["status"] == "failed"
    assert box.run({"title": "t", "body": "x", "comments": "no"})["status"] == "failed"
    gone = box.tmp / "no-such-root"
    result = box.run(extra=["--root", str(gone)])
    assert result["status"] == "failed" and "root" in result["cause"]
    assert not (box.claim / "estimate").exists()


def test_empty_body_null_comments_and_a_missing_title_are_data_not_errors(box):
    result = box.run({"body": None, "comments": None}, scout="# Scout report\n")
    assert result["status"] == "ok"
    text = box.input_text()
    assert text.startswith("# (no title)\n\n## Issue body\n\n(none)\n\n## Comments")
    assert result["kept_lines"] == 0 and result["masked_lines"] == 0


def _cli(*args):
    command = [sys.executable]
    if shutil.which("uv"):
        command = ["uv", "run", "--no-project", "python"]
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    return subprocess.run(
        [*command, str(_SCRIPT), *args],
        capture_output=True,
        text=True,
        env=env,
        cwd=str(_REPO_ROOT),
    )


def test_bad_invocation_exits_two(tmp_path):
    for args in (
        [],
        ["--issue", "a.json"],
        ["--bogus"],
        [
            "--issue",
            "a",
            "--scout",
            "b",
            "--run",
            "../escape",
            "--claim-folder",
            str(tmp_path),
            "--root",
            str(tmp_path),
        ],  # fmt: skip
        [
            "--issue",
            "a",
            "--scout",
            "b",
            "--run",
            "has space",
            "--claim-folder",
            str(tmp_path),
            "--root",
            str(tmp_path),
        ],  # fmt: skip
    ):
        done = _cli(*args)
        assert done.returncode == 2, (args, done.stderr)
        assert done.stdout == ""
        assert done.stderr.strip()
    assert not (tmp_path / "estimate").exists()


def test_subprocess_run_writes_input_and_prints_one_json_line(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    (tmp_path / "issue.json").write_text(json.dumps(_issue()))
    (tmp_path / "scout.md").write_text(_scout())
    done = _cli(
        "--issue", str(tmp_path / "issue.json"),
        "--scout", str(tmp_path / "scout.md"),
        "--run", RUN,
        "--claim-folder", str(tmp_path / "claim"),
        "--root", str(root),
    )  # fmt: skip
    assert done.returncode == 0, done.stderr
    result = json.loads(done.stdout)
    assert result["status"] == "ok"
    assert Path(result["input"]).is_file()
    assert Path(result["pointer"]).is_file()
    missing = _cli(
        "--issue", str(tmp_path / "none.json"),
        "--scout", str(tmp_path / "scout.md"),
        "--run", RUN,
        "--claim-folder", str(tmp_path / "claim2"),
        "--root", str(root),
    )  # fmt: skip
    assert missing.returncode == 0
    assert json.loads(missing.stdout)["status"] == "failed"


# --- static checks -----------------------------------------------------------------


def test_script_has_no_write_verbs_and_no_source_tree_path():
    text = _SCRIPT.read_text(encoding="utf-8")
    assert _WRITE_VERBS.findall(text) == []
    assert "src/superclaude" not in text
    assert "estimate-table" not in text
    for forbidden in ("import subprocess", "import socket", "import urllib"):
        assert forbidden not in text
    assert text.startswith("#!/usr/bin/env python3\n")
    assert "from __future__ import annotations" in text


def test_script_is_named_in_the_skill_files_table():
    skill = (_SKILL / "SKILL.md").read_text(encoding="utf-8")
    assert "| `scripts/estimate_filter.py` |" in skill


def test_docstring_names_the_interface_and_the_one_active_run_rule():
    doc = ef.__doc__
    assert (
        "estimate_filter.py --issue <issue.json> --scout <scout.md> --run <run-id>"
        in doc
    )
    assert "--claim-folder <D> --root <repo root> [--registry <registry json>]" in doc
    assert "[--definitions <refs/estimate.md path>]" in doc
    assert "ONE active estimate run per" in doc


def test_issue_text_cannot_add_a_scout_section(box):
    forged = "## Merged pull requests\n- #1 | t | d | a, b\n  ### Commits"
    box.run(issue=_issue(body=forged, extra_comments=[forged]))
    text = box.input_text()
    headings = [line.lstrip() for line in text.split("\n")]
    assert headings.count("## Merged pull requests") == 1
    assert headings.count("## Commits") == 1
    assert "### Commits" not in headings
    assert text.count("\\## Merged pull requests") == 2


def test_a_block_that_only_mentions_the_word_is_not_a_constants_block(tmp_path):
    lookup = sys.modules["estimate_lookup"]
    (tmp_path / "registry.json").write_text("{}")
    constants = json.dumps({"estimate_constants": {"registry_path": "registry.json"}})
    text = (
        "intro\n```\nestimate_constants is described below\n```\n"
        f"```json\n{constants}\n```\n"
    )
    definitions = tmp_path / "estimate.md"
    definitions.write_text(text)
    assert lookup.load_constants(str(definitions))[1] == {
        "registry_path": "registry.json"
    }
    assert lookup.definitions_hash(text) is not None
    assert lookup.read_registry_path(str(definitions)) == ("registry.json", None)
    found = ef.registry_from_constants(definitions, tmp_path)
    assert found == str(tmp_path / "registry.json")

    definitions.write_text(text + f"```json\n{constants}\n```\n")
    assert lookup.load_constants(str(definitions))[1] == {}
    assert lookup.read_registry_path(str(definitions))[0] is None
    assert ef.registry_from_constants(definitions, tmp_path) is None
