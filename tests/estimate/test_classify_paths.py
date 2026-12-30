import copy
import json
import re
import shutil
import subprocess
from pathlib import Path

import pytest

from superclaude.cli.estimate import build_dataset as bd
from superclaude.cli.estimate import classify_paths as cp
from superclaude.cli.estimate import table as tb
from tests.estimate.test_records import claim, issue, make_raw, pr

REPO_ROOT = Path(__file__).resolve().parents[2]
ESTIMATION = REPO_ROOT / ".dev" / "estimation"
REGISTRY_FILE = ESTIMATION / "subsystems.json"
POLICY_SRC = ESTIMATION / "policy.json"
PLAIN = {
    "id": 12,
    "created_at": "2026-01-01T01:00:00Z",
    "updated_at": "2026-01-01T01:00:00Z",
    "body": "hello",
    "user": {"type": "User"},
}

SAMPLE = {
    "draft_notice": "DRAFT proposal for Clay to review; the granularity of the registry decides routes.",
    "repository": "IronbellyOrg/IronClaude",
    "ignore": [".dev/", ".claude/"],
    "entries": [
        {
            "name": "skills",
            "capability": "skill packages",
            "boundary": "one SKILL.md each",
            "prefixes": [
                "src/superclaude/skills/",
                "plugins/superclaude/skills/",
                "tests/skills/",
            ],
        },
        {
            "name": "issue",
            "capability": "issue claims",
            "boundary": "the claim marker",
            "prefixes": ["src/superclaude/cli/issue_pipeline/"],
        },
        {
            "name": "cli",
            "capability": "the command line",
            "boundary": "the cli groups",
            "prefixes": ["src/superclaude/cli/"],
        },
        {
            "name": "docs",
            "capability": "documents",
            "boundary": "prose under docs/",
            "prefixes": ["docs/"],
        },
    ],
    "restates": [
        {
            "prefix": "docs/user-guide/commands.md",
            "sources": ["src/superclaude/skills/"],
            "entry": "docs",
        }
    ],
}


def registry(**over):
    data = copy.deepcopy(SAMPLE)
    data.update(over)
    return cp.Registry(data)


REG = registry()


# ---- the classifier rules ----


def test_one_folder_under_one_entry_counts_one():
    out = cp.classify(
        [
            "src/superclaude/cli/a.py",
            "src/superclaude/cli/deep/b.py",
            "src/superclaude/cli/a.py",
        ],
        REG,
    )
    assert out["entries"] == ["cli"] and out["entry_count"] == 1


def test_a_source_its_test_its_sync_copy_and_its_plugin_mirror_count_one():
    paths = [
        "src/superclaude/skills/x/SKILL.md",
        "tests/skills/test_x.py",
        ".claude/skills/x/SKILL.md",
        "plugins/superclaude/skills/x/SKILL.md",
    ]
    out = cp.classify(paths, REG)
    assert out["entries"] == ["skills"] and out["entry_count"] == 1
    assert out["ignored"] == [".claude/skills/x/SKILL.md"] and len(out["mapped"]) == 3


def test_two_entries_in_one_folder_count_two_and_the_longest_prefix_wins():
    out = cp.classify(
        ["src/superclaude/cli/issue_pipeline/a.py", "src/superclaude/cli/doctor.py"],
        REG,
    )
    assert out["entries"] == ["cli", "issue"] and out["entry_count"] == 2
    assert REG.bucket("src/superclaude/cli/issue_pipeline/a.py")[1] == "issue"
    assert REG.bucket("src/superclaude/cli/issue_watch/a.py")[1] == "cli"


def test_an_unmatched_path_is_listed_as_unmapped_with_its_top_folder():
    out = cp.classify(
        ["scripts/x.py", "scripts/deep/y.py", "repro/z.py", "setup.cfg"], REG
    )
    assert out["unmapped"] == [
        "scripts/x.py",
        "scripts/deep/y.py",
        "repro/z.py",
        "setup.cfg",
    ]
    assert out["unmapped_labels"] == [
        "unmapped:.",
        "unmapped:repro",
        "unmapped:scripts",
    ]
    assert out["entry_count"] == 0


def test_the_ignore_list_is_applied_first():
    assert (
        REG.bucket(".dev/tasks/to-do/x.md")[0] == cp.IGNORED
        and REG.bucket(".claude/skills/a")[0] == cp.IGNORED
    )
    assert cp.classify([".dev/a", ".claude/b"], REG)["entry_count"] == 0
    with pytest.raises(
        cp.RegistryError, match="ignored folder"
    ):  # a prefix under an ignored folder could never match
        registry(entries=[{**SAMPLE["entries"][0], "prefixes": [".dev/estimation/"]}])


def test_a_restates_path_counts_zero_with_a_listed_source_and_one_without():
    doc, source = "docs/user-guide/commands.md", "src/superclaude/skills/a/SKILL.md"
    with_source = cp.classify([doc, source], REG)
    assert with_source["entries"] == ["skills"] and with_source["restates"] == [
        {"path": doc, "entry": "docs", "counts": 0}
    ]
    alone = cp.classify([doc], REG)
    assert alone["entries"] == ["docs"] and alone["restates"][0]["counts"] == 1
    other = cp.classify(
        [doc, "src/superclaude/cli/a.py"], REG
    )  # a source that is not listed does not count
    assert other["entries"] == ["cli", "docs"]
    assert cp.classify(["docs/other.md"], REG)["entries"] == [
        "docs"
    ]  # a plain path of the same entry is not restates


def test_the_restates_source_is_looked_up_in_the_whole_change_not_one_pull_request():
    prs = [
        {"number": 1, "paths": ["docs/user-guide/commands.md"]},
        {"number": 2, "paths": ["src/superclaude/skills/a.md"]},
    ]
    out = cp.classify_change(prs, REG)
    assert out["entries"] == ["skills"]
    assert (
        out["prs"][0]["mapped"] == 1
    )  # the restating path is still mapped in its own pull request


@pytest.mark.parametrize("field", ["name", "capability", "boundary", "prefixes"])
@pytest.mark.parametrize("empty", ["", "  ", None, []])
def test_an_entry_with_an_empty_name_capability_boundary_or_prefix_list_fails_validation(
    field, empty
):
    data = copy.deepcopy(SAMPLE)
    data["entries"][1][field] = empty
    with pytest.raises(
        cp.RegistryError, match=field if field != "prefixes" else "prefix list"
    ):
        cp.Registry(data)


def test_other_registry_defects_fail_validation():
    for change, message in (
        ({"draft_notice": ""}, "draft_notice"),
        ({"ignore": [".dev/"]}, "ignore"),
        ({"entries": []}, "no entries"),
        (
            {
                "restates": [
                    {"prefix": "docs/a.md", "sources": ["src/"], "entry": "nope"}
                ]
            },
            "unknown entry",
        ),
        (
            {"restates": [{"prefix": "docs/a.md", "sources": [], "entry": "docs"}]},
            "sources",
        ),
        (
            {"restates": [{"prefix": "docs/", "sources": ["src/"], "entry": "docs"}]},
            "held by both",
        ),
    ):
        with pytest.raises(cp.RegistryError, match=message):
            registry(**change)
    twin = copy.deepcopy(SAMPLE["entries"][0])
    with pytest.raises(cp.RegistryError, match="held by both"):
        registry(entries=[*SAMPLE["entries"], {**twin, "name": "twin"}])
    with pytest.raises(cp.RegistryError, match="not unique"):
        registry(entries=[*SAMPLE["entries"], {**twin, "prefixes": ["other/"]}])


def test_a_record_with_the_label_security_is_complex_with_one_entry():
    prs = [
        {"number": 1, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False}
    ]
    plain = cp.classify_change(prs, REG, ["enhancement"])
    assert (
        plain["entry_count"] == 1
        and plain["structural"] == "not-complex"
        and plain["flag_labels"] == []
    )
    flagged = cp.classify_change(prs, REG, ["Security"])  # case does not matter
    assert (
        flagged["entry_count"] == 1
        and flagged["structural"] == "complex"
        and flagged["flag_labels"] == ["security"]
    )
    assert cp.classify_change(prs, REG, ["data-migration"])["structural"] == "complex"
    assert (
        cp.classify_change(prs, REG, [])["structural"] == "not-complex"
    )  # neither label: not flagged


def test_the_structural_word_is_complex_from_two_entries():
    one = [{"number": 1, "paths": ["src/superclaude/cli/a.py"]}]
    two = [{"number": 1, "paths": ["src/superclaude/cli/a.py", "docs/a.md"]}]
    assert [cp.classify_change(p, REG)["structural"] for p in (one, two)] == [
        "not-complex",
        "complex",
    ]
    assert (
        cp.structural_word(2, False) == "complex"
        and cp.structural_word(0, False) == "not-complex"
    )
    assert cp.structural_word(0, True) == "complex"


def test_a_claim_without_a_pull_request_has_no_structural_word_unless_flagged():
    none = cp.classify_change([], REG)
    assert (
        none["basis"] == "no-linked-pr"
        and none["structural"] is None
        and none["entry_count"] == 0
    )
    assert cp.classify_change([], REG, ["security"])["structural"] == "complex"
    assert (
        cp.structural_of(none) is None
        and cp.structural_of(cp.classify_change([], REG, ["security"])) == "complex"
    )


# ---- accounting ----


def test_three_accounting_outputs_total_the_acquired_paths():
    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py", "docs/z.md"]
    out = cp.classify(paths, REG)
    acc = cp.accounting(out, paths)
    assert (
        acc["acquired"],
        acc["mapped"],
        acc["ignored"],
        acc["unmapped"],
        acc["ok"],
    ) == (4, 2, 1, 1, True)
    assert cp.check_accounting(out, paths)["ok"]


def test_removing_one_path_from_the_three_outputs_after_classification_fails_the_check():
    paths = ["src/superclaude/cli/a.py", ".dev/x.md", "scripts/y.py"]
    for bucket in ("mapped", "ignored", "unmapped"):
        out = cp.classify(paths, REG)
        out[bucket] = out[bucket][1:]  # the path is now in no output
        assert not cp.accounting(out, paths)["ok"]
        with pytest.raises(cp.AccountingError, match="differ"):
            cp.check_accounting(out, paths)
    swapped = cp.classify(
        paths, REG
    )  # the same count with a different path is also a failure
    swapped["ignored"] = [".dev/other.md"]
    assert not cp.accounting(swapped, paths)["ok"]


def test_a_truncated_pull_request_is_counted_separately_and_never_passes():
    prs = [
        {"number": 1, "paths": ["a.py", "b.py"], "files_truncated": True},
        {"number": 2, "paths": ["src/superclaude/cli/a.py"], "files_truncated": False},
    ]
    out = cp.classify_change(prs, REG)
    assert [p["check"] for p in out["prs"]] == [cp.TRUNCATED, cp.PASS]
    assert (
        out["basis"] == "files-truncated" and out["prs"][0]["files_truncated"] is True
    )
    assert (
        out["prs"][0]["mapped"] + out["prs"][0]["ignored"] + out["prs"][0]["unmapped"]
        == out["prs"][0]["acquired"]
    )
    assert cp.PASS not in [p["check"] for p in out["prs"] if p["files_truncated"]]


def test_per_pull_request_counts_add_up_in_a_change_with_two_pull_requests():
    prs = [
        {"number": 1, "paths": ["src/superclaude/cli/a.py", ".dev/x"]},
        {"number": 2, "paths": ["docs/a.md", "zz/y"]},
    ]
    out = cp.classify_change(prs, REG)
    assert out["paths"] == {"acquired": 4, "mapped": 2, "ignored": 1, "unmapped": 1}
    assert [
        (p["acquired"], p["mapped"], p["ignored"], p["unmapped"], p["check"])
        for p in out["prs"]
    ] == [(2, 1, 1, 0, "pass"), (2, 1, 0, 1, "pass")]
    assert out["unmapped_labels"] == ["unmapped:zz"]


# ---- the draft registry file ----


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


# ---- dataset-wide accounting ----


def dataset_problems(records, reg):
    """Every way a record's pull requests break the accounting; also the pass, fail and truncated counts."""
    problems, tally = [], {cp.PASS: 0, cp.FAIL: 0, cp.TRUNCATED: 0}
    for rec in records:
        every = [p for pr_ in rec["merged_prs"] for p in pr_["changed_paths"]]
        stored = {p["number"]: p for p in rec["subsystems"]["prs"]}
        for pr_ in rec["merged_prs"]:
            paths = pr_["changed_paths"]
            out = cp.classify(paths, reg, every)
            held = out["mapped"] + out["ignored"] + out["unmapped"]
            for path in set(paths) - set(held):
                problems.append(
                    f"{rec['record_key']}: {path} is neither mapped, ignored nor unmapped"
                )
            acc = cp.accounting(out, paths)
            truncated = stored[pr_["number"]]["files_truncated"]
            status = cp.TRUNCATED if truncated else cp.PASS if acc["ok"] else cp.FAIL
            tally[status] += 1
            if not acc["ok"]:
                problems.append(f"{rec['record_key']}#{pr_['number']}: {acc}")
            if stored[pr_["number"]]["check"] != status:
                problems.append(
                    f"{rec['record_key']}#{pr_['number']}: stored check {stored[pr_['number']]['check']} != {status}"
                )
    return problems, tally


def synthetic_records():
    def rec(key, prs, truncated=()):
        classified = cp.classify_change(
            [
                {"number": n, "paths": p, "files_truncated": n in truncated}
                for n, p in prs
            ],
            REG,
        )
        return {
            "record_key": key,
            "merged_prs": [{"number": n, "changed_paths": p} for n, p in prs],
            "subsystems": classified,
        }

    return [
        rec(
            "a#1",
            [(1, ["src/superclaude/cli/a.py", ".dev/x", "zz/y"]), (2, ["docs/a.md"])],
        ),
        rec(
            "a#2",
            [(3, ["src/superclaude/skills/a", "docs/user-guide/commands.md"])],
            truncated=(3,),
        ),
    ]


def test_the_dataset_wide_check_passes_on_a_consistent_dataset_and_counts_truncated_apart():
    problems, tally = dataset_problems(synthetic_records(), REG)
    assert problems == [] and tally == {cp.PASS: 2, cp.FAIL: 0, cp.TRUNCATED: 1}


def test_the_dataset_wide_check_fails_when_a_path_is_in_no_accounting_output(
    monkeypatch,
):
    recs = synthetic_records()
    assert dataset_problems(recs, REG)[0] == []
    original = cp.classify

    def drop_one(paths, reg, change_paths=None):
        out = original(paths, reg, change_paths)
        for bucket in ("mapped", "ignored", "unmapped"):
            if out[bucket]:
                out[bucket] = out[bucket][
                    1:
                ]  # one path removed from the three outputs after classification
                break
        return out

    monkeypatch.setattr(cp, "classify", drop_one)
    problems, tally = dataset_problems(recs, REG)
    assert problems and tally[cp.FAIL] >= 1
    assert any("neither mapped, ignored nor unmapped" in p for p in problems)
    monkeypatch.undo()
    assert (
        dataset_problems(recs, REG)[0] == []
    )  # the check passes again once the removal is gone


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
        pytest.skip("no snapshot built with the current subsystems.json is committed")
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


# ---- helpers that build a small snapshot with the registry ----


def first_snapshot(
    tmp_path,
    files=("src/superclaude/skills/a.md", "docs/a.md", "a.py"),
    labels=(),
    listed=(1,),
):
    issues = [issue(1), issue(2)]
    issues[0]["labels"] = [{"name": n} for n in labels]
    make_raw(
        tmp_path,
        issues,
        comments={1: [claim(11)], 2: [PLAIN]},
        pulls=[pr(10, ref="issue-1")],
        files={10: list(files)},
    )
    root = tmp_path / "estimation"
    shutil.copy(POLICY_SRC, root / "policy.json")
    (root / "policy-hash.txt").write_text(
        f"{bd.sha256_bytes((root / 'policy.json').read_bytes())} initial freeze\n"
    )
    survey = {
        "in_scope": ["IronbellyOrg/IronClaude"],
        "read_time": "2026-11-30T12:00:00Z",
        "repositories": [
            {
                "repository": "IronbellyOrg/IronClaude",
                "visibility": "public",
                "claim_issue_numbers": list(listed),
            }
        ],
    }
    (root / "dataset" / "pending" / "survey.json").write_text(json.dumps(survey))
    (root / "subsystems.json").write_text(json.dumps(SAMPLE, indent=2) + "\n")
    bd.run(root, summary_dir=None)
    return root, bd.finalize(root)


def test_the_local_per_claim_file_is_ignored_by_git():
    probe = ESTIMATION / "local" / "evidence" / "registry-per-claim-local.md"
    try:
        done = subprocess.run(
            ["git", "check-ignore", "-q", str(probe)],
            capture_output=True,
            cwd=ESTIMATION,
        )
    except OSError:
        pytest.skip("git is not available")
    assert done.returncode == 0


def test_the_live_committed_per_claim_file_names_no_non_public_claim():
    committed = ESTIMATION / "evidence" / "registry-per-claim.md"
    found = live_snapshot()
    if not committed.is_file() or found is None:
        pytest.skip(
            "no committed per-claim file for a snapshot built with the current registry"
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


def test_a_cut_file_list_never_reads_not_complex():
    """C-0504: only part of the paths is known, so the count is a lower bound."""
    one = {"number": 1, "paths": ["src/a.py"], "files_truncated": True}
    out = cp.classify_change([one], REG)
    assert out["basis"] == "files-truncated" and out["structural"] is None
    assert cp.structural_of(out) is None
    assert cp.classify_change([one], REG, ["security"])["structural"] == "complex"


def test_a_path_lost_before_classification_fails_the_accounting_check():
    """C-0503: GitHub's own count is the independent number."""
    pr = {"number": 1, "paths": ["src/a.py"], "files_truncated": False}
    assert (
        cp.classify_change([{**pr, "changed_files": 1}], REG)["prs"][0]["check"]
        == cp.PASS
    )
    assert (
        cp.classify_change([{**pr, "changed_files": 2}], REG)["prs"][0]["check"]
        == cp.FAIL
    )
