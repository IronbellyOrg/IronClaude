import json
from decimal import Decimal

import pytest

from superclaude.cli.estimate import build_dataset as bd
from superclaude.cli.estimate import rebuild, records, visibility
from superclaude.cli.estimate import table as tb
from tests.estimate.test_classify_paths import SAMPLE, first_snapshot
from tools import per_claim


def skill_dir(tmp_path):
    folder = tmp_path / "refs"
    folder.mkdir(exist_ok=True)
    (folder / "claim.md").write_text("| complex | over 16 hours, or more than one subsystem, or a security or data-migration change |\n"
                                     "3. Resolve the level `<L>`. Feature complex gives worktree.\n")
    (folder / "chains.md").write_text("| Feature, simple | `/model claude-gw-tier2` | 1. a |\n| Bug, medium | `/model claude-gw-tier1b` | 1. b |\n")
    return folder


# ---- the per-claim table ----

def test_launch_level_and_chain_row_follow_the_skill_rules():
    level = per_claim.launch_level
    assert level("Bug", "complex", Decimal(40)) == ("full", "bug")
    assert level("Feature", "simple", Decimal(4)) == ("full", "simple or medium feature of 16 hours or less")
    assert level("Feature", "medium", Decimal(16)) == ("full", "simple or medium feature of 16 hours or less")
    assert level("Feature", "medium", Decimal("16.5")) == ("worktree", "feature over 16 hours")
    assert level("Feature", "complex", Decimal(2)) == ("worktree", "complex feature")
    assert level("Feature", "not-complex", Decimal(2))[0] == "full"
    for unreadable in (("Task", "simple", Decimal(1)), (None, "simple", Decimal(1)), ("Feature", None, Decimal(1)),
                       ("Feature", "huge", Decimal(1)), ("Bug", "simple", None)):
        assert level(*unreadable) == ("worktree", "could not read type, complexity or hours")
    assert per_claim.chain_row("Feature", "medium") == "Feature, medium" and per_claim.chain_row("Bug", "complex") == "Bug, complex"
    assert per_claim.chain_row("Feature", "not-complex").startswith("Feature, simple or medium")
    assert per_claim.chain_row("Task", "simple").startswith("no row")


def test_a_difference_is_complex_against_complex_and_simple_or_medium_against_not_complex():
    assert not per_claim.differs("complex", "complex") and not per_claim.differs("simple", "not-complex")
    assert not per_claim.differs("medium", "not-complex")
    assert per_claim.differs("medium", "complex") and per_claim.differs("complex", "not-complex")


def test_the_rebuild_gives_every_record_subsystems_and_the_per_claim_file_flags_a_difference(tmp_path):
    root, first = first_snapshot(tmp_path)
    sid = rebuild.rebuild(first, root, summary_dir=None)
    rows = tb.load(root / "dataset" / sid / "dataset.jsonl")
    assert [r["subsystems"]["entries"] for r in rows] == [["docs", "skills"]]  # the record is medium: its two entries differ
    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
    text = committed.read_text()
    assert "DIFFERS" in text and "ironbellyorg/ironclaude#1" in text
    assert "| ironbellyorg/ironclaude#1 | Feature | 2 | medium | complex | DIFFERS |" in text
    assert "UNVERIFIED" in text and "security, data-migration" in text
    assert text.endswith("\n") and not text.endswith("\n\n") and not any(ln != ln.rstrip() for ln in text.splitlines())


def test_the_committed_file_holds_no_per_claim_row_of_a_non_public_repository_and_the_local_file_does(tmp_path):
    root, first = first_snapshot(tmp_path)
    sid = rebuild.rebuild(first, root, summary_dir=None)
    public = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]
    secret = {**public, "record_key": "ironbellyorg/secretrepo#77", "repo": "IronbellyOrg/SecretRepo", "issue_number": 77,
              "issue_url": "https://github.com/IronbellyOrg/SecretRepo/issues/77"}
    (root / "local" / sid).mkdir(parents=True, exist_ok=True)
    (root / "local" / sid / "dataset.jsonl").write_text(bd.jsonl([secret], records.FIELDS))
    committed, local = per_claim.generate(root, sid, skill_dir(tmp_path))
    text, local_text = committed.read_text(), local.read_text()
    assert "secretrepo#77" not in text and "issues/77" not in text and "ironbellyorg/secretrepo" not in text
    assert "| (non-public repositories, aggregate) | 1 | 1 | 2 | 0 | 1 |" in text  # counts only: records, claims, mapped, ignored, unmapped
    assert "SecretRepo" not in text
    assert "| ironbellyorg/secretrepo#77 |" in local_text and "ironbellyorg/ironclaude#1 |" not in local_text
    assert committed == root / "evidence" / "registry-per-claim.md"
    assert local == root / "local" / "evidence" / "registry-per-claim-local.md"
    with pytest.raises(visibility.RouteError):  # the router refuses a per-record file of a non-public repository outside local/
        visibility.write_record(visibility.NON_PUBLIC, root / "evidence" / "x.md", "x", root)


def test_the_per_claim_writer_refuses_a_snapshot_built_with_another_registry(tmp_path):
    root, first = first_snapshot(tmp_path)
    sid = rebuild.rebuild(first, root, summary_dir=None)
    (root / "subsystems.json").write_text(json.dumps({**SAMPLE, "repository": "x/y"}, indent=2) + "\n")
    with pytest.raises(per_claim.PerClaimError):
        per_claim.generate(root, sid, skill_dir(tmp_path))
    with pytest.raises(tb.TableError, match="subsystems.json"):
        tb.run(root / "dataset" / sid)


def test_per_claim_reports_the_skill_as_unreadable_when_its_files_are_missing(tmp_path):
    root, first = first_snapshot(tmp_path)
    sid = rebuild.rebuild(first, root, summary_dir=None)
    committed, _ = per_claim.generate(root, sid, tmp_path / "nowhere")
    assert "UNVERIFIED: the installed skill files" in committed.read_text()


def test_the_flag_labels_of_the_issue_reach_the_record_and_the_per_claim_file(tmp_path):
    root, first = first_snapshot(tmp_path, files=("src/superclaude/cli/a.py",), labels=("security", "bug"))
    sid = rebuild.rebuild(first, root, summary_dir=None)
    row = tb.load(root / "dataset" / sid / "dataset.jsonl")[0]["subsystems"]
    assert row["entry_count"] == 1 and row["flag_labels"] == ["security"] and row["structural"] == "complex"
    text = per_claim.generate(root, sid, skill_dir(tmp_path))[0].read_text()
    assert "claims in this table whose flag is set: 1" in text and "| security | 1 |" in text
