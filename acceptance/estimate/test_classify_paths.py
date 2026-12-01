import json
import re

import pytest

from acceptance.estimate.inputs import evidence_root
from superclaude.cli.estimate import build_dataset as bd
from superclaude.cli.estimate import classify_paths as cp
from superclaude.cli.estimate import table as tb
from tests.estimate.test_classify_paths import dataset_problems

ESTIMATION = evidence_root()
REGISTRY_FILE = ESTIMATION / "subsystems.json"


def test_the_draft_registry_validates_and_carries_the_proposal_header():
    reg = cp.load_registry(REGISTRY_FILE)
    notice = reg.data["draft_notice"]
    assert (
        "proposal" in notice.lower()
        and "Clay reviews" in notice
        and "granularity of the registry decides routes" in notice
    )
    assert reg.data["repository"] == "IronbellyOrg/IronClaude" and reg.data[
        "ignore"
    ] == [".dev/", ".claude/"]
    assert len(reg.names) == len(set(reg.names)) >= 10
    for entry in reg.data["entries"]:
        assert all(entry[f].strip() for f in cp.ENTRY_FIELDS) and entry["prefixes"]
    assert all(
        link["sources"] and link["entry"] in reg.names for link in reg.data["restates"]
    )


def test_the_draft_registry_chooses_no_complexity_cutoff_band_or_floor():
    def keys(node):
        if isinstance(node, dict):
            for k, v in node.items():
                yield k
                yield from keys(v)
        elif isinstance(node, list):
            for v in node:
                yield from keys(v)

    banned = re.compile(r"cutoff|band|floor|threshold|hours|limit", re.I)
    assert not [
        k for k in keys(json.loads(REGISTRY_FILE.read_text())) if banned.search(k)
    ]
    text = REGISTRY_FILE.read_text()
    assert (
        text.endswith("}\n")
        and not text.endswith("\n\n")
        and not any(ln != ln.rstrip() for ln in text.splitlines())
    )


def test_the_draft_registry_maps_the_layout_it_describes():
    reg = cp.load_registry(REGISTRY_FILE)
    got = {
        p: reg.bucket(p)
        for p in (
            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
            "tests/skills/test_issue_protocol.py",
            "plugins/superclaude/skills/sc-workflow-protocol/SKILL.md",
            ".claude/skills/sc-issue-protocol/SKILL.md",
            ".dev/tasks/to-do/x.md",
            "src/superclaude/cli/issue_watch/a.py",
            "docs/user-guide/commands.md",
            "CHANGELOG.md",
        )
    }
    assert (
        got["src/superclaude/skills/sc-issue-protocol/SKILL.md"][1]
        == got["tests/skills/test_issue_protocol.py"][1]
        == "issue-claims"
    )
    assert (
        got["plugins/superclaude/skills/sc-workflow-protocol/SKILL.md"][1]
        == "workflow-and-implementation"
    )
    assert (
        got[".claude/skills/sc-issue-protocol/SKILL.md"][0] == cp.IGNORED
        and got[".dev/tasks/to-do/x.md"][0] == cp.IGNORED
    )
    assert got["src/superclaude/cli/issue_watch/a.py"][1] == "issue-watcher"
    assert (
        got["docs/user-guide/commands.md"][2] is not None
        and got["CHANGELOG.md"][2] is not None
    )  # restates links
    everything = cp.classify(
        [
            "src/superclaude/skills/sc-issue-protocol/SKILL.md",
            "tests/skills/test_issue_protocol.py",
            ".claude/skills/sc-issue-protocol/SKILL.md",
        ],
        reg,
    )
    assert everything["entries"] == [
        "issue-claims"
    ]  # a source, its test and its sync copy count one


def live_snapshot():
    """The newest committed snapshot built with the current subsystems.json, or None."""
    if not REGISTRY_FILE.is_file():
        return None
    digest = bd.file_hash(REGISTRY_FILE)
    for manifest in sorted((ESTIMATION / "dataset").glob("*/manifest.json")):
        data = json.loads(manifest.read_text())
        if (
            data.get("registry_sha256") == digest
            and (manifest.parent / "dataset.jsonl").is_file()
        ):
            return manifest.parent, data
    return None


def test_live_dataset_every_path_is_mapped_ignored_or_unmapped_and_the_outputs_add_up():
    found = live_snapshot()
    if found is None:
        pytest.fail(
            "INCOMPLETE: "
            + "no snapshot built with the current subsystems.json is committed"
        )
    folder, manifest = found
    reg = cp.load_registry(REGISTRY_FILE)
    recs = tb.load(folder / "dataset.jsonl")
    assert recs and all(r["subsystems"] for r in recs)
    problems, tally = dataset_problems(recs, reg)
    assert problems == []
    assert tally[cp.FAIL] == 0 and tally[cp.PASS] + tally[cp.TRUNCATED] == sum(
        len(r["merged_prs"]) for r in recs
    )
    for r in recs:  # the stored value is what the classifier gives today
        prs = [
            {
                "number": p["number"],
                "paths": p["changed_paths"],
                "files_truncated": next(
                    s for s in r["subsystems"]["prs"] if s["number"] == p["number"]
                )["files_truncated"],
            }
            for p in r["merged_prs"]
        ]
        assert r["subsystems"] == cp.classify_change(
            prs, reg, r["subsystems"]["flag_labels"]
        ), r["record_key"]
    # the removal check on the real data: dropping one path from one pull request's outputs makes the check fail
    victim = next(p for r in recs for p in r["merged_prs"] if p["changed_paths"])
    out = cp.classify(victim["changed_paths"], reg)
    for bucket in ("mapped", "ignored", "unmapped"):
        if out[bucket]:
            out[bucket] = out[bucket][:-1]
            break
    assert not cp.accounting(out, victim["changed_paths"])["ok"]


def test_the_live_committed_per_claim_file_names_no_non_public_claim():
    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
    found = live_snapshot()
    if not committed.is_file() or found is None:
        pytest.fail(
            "INCOMPLETE: "
            + "no committed per-claim file for a snapshot built with the current registry"
        )
    manifest = found[1]
    text = committed.read_text()
    assert f"snapshot {manifest['snapshot_id']}" in text
    for repo in (
        r["repository"] for r in manifest["repositories"] if r["visibility"] != "public"
    ):
        assert f"{repo.lower()}#" not in text.lower(), (
            repo
        )  # no claim key of a non-public repository
        assert f"github.com/{repo}/issues" not in text
    assert (
        text.endswith("\n")
        and not text.endswith("\n\n")
        and not any(ln != ln.rstrip() for ln in text.splitlines())
    )
    assert (
        "DIFFERS" in text or "n 0 of" in text
    )  # a difference is flagged, never hidden
    assert len(text.encode()) < 1000 * 1024
