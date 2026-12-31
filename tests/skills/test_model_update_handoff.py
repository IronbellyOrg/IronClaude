"""The two issues the model watcher writes (issue 1708) lead to ``/sc:model-update``.

The bodies are built with the filing code's own functions, the ids and the link are read
back with the update script's ``markers`` subcommand, and the script must accept them. No network or
GitHub call. Skips, naming the part, while that code is absent or writes no command
line; a skip is not a pass.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from tests.skills.test_model_update_script import tool

pm = pytest.importorskip(
    "superclaude.cli.issue_pipeline.paired_models",
    reason="issue 1708's paired_models is absent",
)

PARENT = "https://github.com/IronbellyOrg/IronClaude/issues/1"
URLS = {
    "ic": "https://github.com/IronbellyOrg/IronClaude/issues/11",
    "coder": "https://github.com/IronbellyOrg/Coder/issues/12",
}
IDS = ["example-opus-2", "example-sonnet-2"]
CANDIDATES = [f"gateway-model:{model}" for model in IDS]
RUN = re.compile(r"/sc:model-update --issue ([^\s`]+)")


def result(model: str, predecessor: str) -> dict:
    return {
        "candidate_id": f"gateway-model:{model}",
        "upstream_id": model,
        "action": "replace",
        "predecessor": predecessor,
        "group": CANDIDATES,
        "availability": {
            "requested_id": model,
            "served_id": model,
            "matches_candidate": True,
            "outcome": "answered",
            "at": "2026-12-26T00:00:00Z",
        },
        "placements": [
            {"tier": "tier1a", "index": 0, "tier_window": 1, "slot_window": 1}
        ],
        "settings": {"source": "predecessor", "effort": "high", "tier_window": 1},
        "evidence": None,
    }


@pytest.fixture
def filed(tmp_path: Path):
    """The record file, both first texts and both final bodies, as filing builds them."""
    record = {
        "schema": "model-decisions/1",
        "parent": PARENT,
        "results": [
            result("example-opus-2", "example-opus-1"),
            result("example-sonnet-2", "example-sonnet-1"),
        ],
    }
    path = tmp_path / "record.json"
    path.write_text(json.dumps(record))
    pairs, eligible, skipped = pm.evaluate(pm.load_record(path))
    assert not skipped and len(pairs) == 1, skipped
    members = [pm.public_member(eligible[candidate]) for candidate in pairs[0]]
    created = {
        # the IronClaude issue has no number yet when its text is written
        "ic": pm.description(PARENT, "ic", members),
        "coder": pm.description(PARENT, "coder", members, URLS["ic"]),
    }
    bodies = {}
    for side, other in (("ic", "coder"), ("coder", "ic")):
        block = pm.body_block(
            PARENT, side, members, URLS[other], 11, bool(RUN.search(created[side]))
        )
        bodies[side] = f"{created[side].rstrip()}\n\n{block}"
    if not RUN.search(bodies["ic"]):  # naming the command is not writing its line
        pytest.skip("issue 1708's bodies write no /sc:model-update line yet")
    return path, created, bodies


def read(tmp_path: Path, body: str) -> dict:
    """The body as the skill reads it: saved as the issue JSON, then ``markers``."""
    saved = tmp_path / "issue.json"
    saved.write_text(json.dumps({"body": body}))
    return tool.markers(saved)


def refusal(tmp_path: Path, body: str) -> str:
    with pytest.raises(tool.Refused) as refused:
        read(tmp_path, body)
    return refused.value.word


def test_each_issue_holds_exactly_one_command_for_the_ironclaude_issue(filed):
    _, created, bodies = filed
    found = {
        side: (RUN.findall(created[side]), RUN.findall(bodies[side])) for side in bodies
    }
    # IronClaude has no number until the link step adds it; Coder is created with it
    assert found == {"ic": ([], ["11"]), "coder": (["11"], ["11"])}
    assert "`/sc:model-update`" in created["ic"]  # named, without a number


def test_the_ids_read_from_the_ironclaude_body_are_accepted(filed, tmp_path):
    record, created, bodies = filed
    found = read(tmp_path, bodies["ic"])
    assert found == {"candidates": CANDIDATES, "sibling": URLS["coder"]}
    chosen = tool.select(record, found["candidates"])["results"]
    assert [row["candidate_id"] for row in chosen] == CANDIDATES
    assert refusal(tmp_path, bodies["coder"]) == "bad_marker"  # the wrong source
    assert refusal(tmp_path, created["ic"]) == "bad_sibling"  # not linked yet


def test_a_body_whose_two_marker_lists_disagree_is_refused(filed, tmp_path):
    _, _, bodies = filed
    first = next(x for x in bodies["ic"].splitlines() if "sc:model-pair v1" in x)
    extra = first.replace("example-", "example-extra-")
    body = bodies["ic"].replace(first, f"{extra}\n{first}", 1)  # description only
    assert refusal(tmp_path, body) == "conflicting_markers"


def test_a_body_without_a_marker_is_refused(filed, tmp_path):
    _, _, bodies = filed
    unmarked = "\n".join(
        line
        for line in bodies["ic"].splitlines()
        if "<!-- sc:model-pair v1" not in line
    )
    assert refusal(tmp_path, unmarked) == "no_marker"


def test_a_marker_without_a_matching_record_is_refused(filed, tmp_path):
    record, _, bodies = filed
    other = bodies["ic"].replace("example-opus-2", "example-other-9")
    with pytest.raises(tool.Refused) as refused:
        tool.select(record, read(tmp_path, other)["candidates"])
    assert refused.value.word == "unknown_candidate"
