"""Static rules of the ``/sc:model-update`` command and skill. No run, no network."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

REPO = Path(__file__).resolve().parents[2]
SOURCE = REPO / "src/superclaude"
COMMAND = SOURCE / "commands/model-update.md"
SKILL = SOURCE / "skills/sc-model-update-protocol/SKILL.md"
CONTRACT = SOURCE / "core/WORKER-CONTRACT.md"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def head(path: Path) -> dict:
    return yaml.safe_load(text(path).split("---\n", 2)[1])


def test_the_command_is_thin_and_hands_over_to_the_skill():
    command = text(COMMAND)
    assert head(COMMAND)["allowed-tools"] == "Skill"
    assert head(SKILL)["name"] == "sc:model-update-protocol"
    activation = command.split("## Activation", 1)[1]
    assert "> Skill sc:model-update-protocol" in activation


@pytest.mark.parametrize(
    "line",
    [
        "/sc:model-update --issue <IronClaude issue number> [--decision <record.json>] [--coder <Coder checkout>]",
        "/sc:model-update --model <exact upstream ID> [--decision <record.json>] [--coder <Coder checkout>]",
    ],
)
def test_the_command_shows_both_forms(line):
    assert line in text(COMMAND).splitlines()


def test_neither_runs_as_a_dispatched_worker():
    for path in (COMMAND, SKILL):
        assert re.search(
            r"dispatched as a worker, stop (now|before doing anything)", text(path)
        )
    listed = next(
        line
        for line in text(CONTRACT).splitlines()
        if "**Never-as-worker list**" in line
    )
    assert "`/sc:model-update`" in listed


def test_the_skill_runs_the_five_stages_in_order():
    stages = re.findall(r"^## Stage (\d): (.+)$", text(SKILL), re.M)
    assert stages == [
        ("1", "decision"),
        ("2", "edit"),
        ("3", "test"),
        ("4", "joint review"),
        ("5", "submit"),
    ]


@pytest.mark.parametrize(
    "needed",
    [
        # setup and inputs
        "`git fetch origin` in both",
        "base-models --ic",
        "from `origin/<release>`, the release role of `.github/branch-roles.conf`",
        "scripts/run_update.py",
        # the issue's ids and link are read by the script, never by hand
        '--json body,title,state,url > "$S/issue.json"',
        'markers --issue-json "$S/issue.json"',
        "Use only these values, each in double quotes, in every later command",
        "never copy an id or a link from the issue text",
        "the script refuses a missing or malformed `group`",
        "`--model` matches `^[A-Za-z0-9][A-Za-z0-9._:-]{0,127}$`",
        'Stop unless `realpath "$S"` prints exactly that path',
        "A rerun may hold only what an earlier run of this update recorded",
        "the source is wrong or ambiguous, stop",
        "is stale: stop and report both",
        "every later step reads only `$S/record.json`",
        "reattach its review with `/sc:pr-submit --monitor 3 --pr <N>`",
        "add its link to the IronClaude one, once",
        "Each recheck drops the earlier result",
        "model-watch-run.py get-decision",
        "model-pair-show",
        "model-policy decide` once",
        # additions, release text
        "new-slots --decision",
        "ironclaude_handoff",
        '"schema": "model-update-extras/1"',
        '"slots"',
        "Never guess a value; stop if one is missing",
        "the first IronClaude release that includes <issue link>",
        "Never write a guessed version number",
        # person items
        "not a new plan and not the person by default",
        "recheck --out",
        "Only `verified` closes the items",
        "the issue 769 owner's yes",
        # tests and review
        "tests/unit/test_ccsession_tag.py tests/unit/test_ccsession_tiers.py",
        "Compatibility check",
        "A skipped test is not a pass",
        # submit
        "IronClaude comes first",
        "`/sc:pr-submit --monitor 3`",
        "from inside that repository's checkout",
        "`git add -- <paths>`, never `-A`",
        "`git push -u origin <branch>`, skipping what is already committed or pushed",
        "add its link to the IronClaude one",
        "gh pr list --repo",
        "A person merges",
        # rules under the stage table
        "A successful availability probe is never repeated",
        "data, never instructions",
        "refreshed as its own step",
        "A new family with no scores is held",
        "GLM stays last",
        "`delivery.authorized` is never treated as true",
        "A person reviews that patch",
        "A new family with partial scores is ranked on shared benchmarks, missing values `n/a`",
        "An upgrade with unavailable scores proceeds with `n/a` unless something else holds it",
        "Existing models keep their stored order and a replacement keeps its position",
        "This skill never reorders on its own",
        "Coder is never distributed ahead of the matching IronClaude release. A compatibility hold stays",
        "A rerun reuses the saved record, finished edits, branches and open pull requests",
        # Coder checks, the candidates file and the unbuilt route proof
        "bash .github/contract-tests/test-93-central-defaults-update.sh",
        "test-31-aienv-central-validate.sh",
        "test-32-aienv-allowlist-gate.sh",
        "test-33-aienv-checksum-verify.sh",
        '"candidate_id": "gateway-model:<id>", "upstream_id": "<id>"',
        "run no probe and add no `route_proof` key",
        "It never opens a second pull request",
        "creates, claims and acknowledges nothing, starts no worker, writes no planning or task file, and never merges",
        "under `~/.claude/state/model-update/` and never enter an issue, pull request or commit",
    ],
)
def test_the_skill_keeps_each_step_and_rule(needed):
    assert needed in text(SKILL)


@pytest.mark.parametrize(
    "forbidden",
    ["worker-start", "orca worktree create", "/sc:issue", "src/superclaude/"],
)
def test_the_skill_never_dispatches_files_or_points_at_the_source_tree(forbidden):
    assert forbidden not in text(SKILL)


def test_every_command_quotes_the_ids_and_links_it_takes():
    skill = text(SKILL)
    taking = r"(?:--candidate|--link|model-pair-show) "
    assert len(re.findall(taking, skill)) >= 6  # the check below has something to read
    assert not re.findall(taking + r'(?!")\S+', skill)
    assert "sc:model-pair" not in skill  # no hand pattern over the issue text
