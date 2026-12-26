"""Tests for the /sc:handoff engine adapter: one review round on the review engine.

Everything is synthetic and lives under tmp_path. No model or network call: the
reviewer replies are written by the test, and the ``superclaude review`` verbs the
engine starts are the local deterministic ones.
"""

from __future__ import annotations

import hashlib
import json
from importlib import resources
from pathlib import Path

import pytest

from superclaude.cli.review import findings as fnd
from superclaude.cli.review import manifest as mf
from superclaude.cli.review.handoff import engine
from superclaude.cli.review.handoff.roles import load_roles, write_run_tiers
from superclaude.cli.review.handoff.runstate import (
    RunState,
    load,
    record_attempt,
    save,
)

DATA = resources.files("superclaude.cli.review") / "data"
PROVEN = (
    "claude-haiku-5-5",
    "muse-ember-1.1",
    "muse-wonder-1.0",
    "muse-spark-1.3",
    "gpt-6-luna",
    "gpt-6.1-sol",
    "grok-4.7",
)
SOL = "gpt-6.1-sol"
ANCHOR = "The deploy step was verified on staging."
DRAFT_1 = f"# Handoff\n\n## State\n\n{ANCHOR}\n\n## Next\n\nRun the tests.\n"
DRAFT_2 = DRAFT_1.replace(ANCHOR, "The deploy step has not been verified yet.")
ROSTER = ("ra-1", "rb-1", "rb-2")


# ---- building a run ------------------------------------------------------------


def make_run(tmp_path: Path, *, proven=PROVEN, writer=SOL, run_id="hf-test"):
    roles_file = tmp_path / "roles.json"
    raw = json.loads((DATA / "handoff-roles.default.json").read_text(encoding="utf-8"))
    for mid, entry in raw["models"].items():
        entry["route_proof"]["passed"] = mid in proven
    # the engine's own roster: three second-tier models, so that a seat can change
    raw["seats"]["reviewer_rb"] = ["claude-haiku-5-5", "muse-ember-1.1", "grok-4.7"]
    roles_file.write_text(json.dumps(raw), encoding="utf-8")
    roles = load_roles(roles_file)

    folder = tmp_path / "run"
    folder.mkdir()
    (folder / "frozen.jsonl").write_text('{"ln": 1}\n' * 5, encoding="utf-8")
    (folder / "draft-1.md").write_text(DRAFT_1, encoding="utf-8")
    write_run_tiers(roles, folder)
    state = RunState(
        run_id=run_id,
        source={"frozen_lines": 5},
        briefs={"reviewer-brief.md": hashlib.sha256(b"brief").hexdigest()},
    )
    wrote(state, "draft-1", writer)
    save(folder, state)
    return engine.EngineRun(folder, roles)


def wrote(state: RunState, subject: str, model: str, completion="complete") -> None:
    record_attempt(
        state,
        role="assembler",
        subject=subject,
        requested_model=model,
        completion=completion,
    )


def add_draft_2(run, writer=SOL, text=DRAFT_2) -> None:
    state = load(run.folder)
    wrote(state, "draft-2", writer)
    save(run.folder, state)
    (run.folder / "draft-2.md").write_text(text, encoding="utf-8")


def reply(*findings: dict, read="Read: frozen.jsonl L1-5") -> str:
    lines = "".join(json.dumps(f) + "\n" for f in findings)
    return f"{read}\n\n## Findings block\n\n```findings-v2\n{lines}```\n"


def blocking(**over) -> dict:
    finding = {
        "id": "F1",
        "severity": "MAJOR",
        "blocking": True,
        "category": "other",
        "anchor": ANCHOR,
        "claim": "the log shows no staging check",
        "citations": [
            {"role": "artifact", "path": "draft-1.md", "line_start": 5, "line_end": 5},
            {
                "role": "artifact",
                "path": "frozen.jsonl",
                "line_start": 1,
                "line_end": 2,
            },
        ],
    }
    return {**finding, **over}


def clean(run, n: int, *ids: str) -> None:
    for rid in ids or ROSTER:
        assert engine.record_reviewer(run, n, rid, "complete", reply()) == "complete"


def manifest_of(run, n: int) -> dict:
    return mf.load(engine.round_dir(run, n) / "panel" / "manifest.json")


def resolution_of(run, n: int) -> dict:
    path = engine.round_dir(run, n) / "panel" / "resolution.json"
    return json.loads(path.read_text(encoding="utf-8"))


def forbidden(*_args, **_kwargs):
    raise AssertionError("no subprocess may start")


# ---- end to end ----------------------------------------------------------------


def test_two_rounds_reach_published_with_one_ledger(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    info = engine.open_round(run, 1)
    assert info.degraded == []
    assert [(r["reviewer_id"], r["lens"]) for r in info.reviewers] == [
        ("ra-1", "support"),
        ("rb-1", "coverage"),
        ("rb-2", "operations"),
    ]
    assert manifest_of(run, 1)["state"] == "resolved"

    text = reply(blocking())
    assert engine.record_reviewer(run, 1, "ra-1", "complete", text) == "complete"
    clean(run, 1, "rb-1", "rb-2")
    folder = engine.round_dir(run, 1)
    assert sorted(p.name for p in (folder / "panel" / "cards").iterdir()) == [
        "ra-1.md",
        "rb-1.md",
        "rb-2.md",
    ]

    verdict = engine.close_round(run, 1)
    assert (verdict["decision"], verdict["blocking_ids"]) == ("REVISE", ["L1"])
    assert verdict["reviewers_complete"] == 3
    assert verdict["lenses_complete"] == ["support", "coverage", "operations"]
    mf.read_committed(folder / "panel" / "manifest.json")
    for name in mf.PUBLISH_FILES:
        assert (folder / name).is_file()
    precheck = json.loads((folder / "panel" / "precheck.json").read_text("utf-8"))
    # rooted at the run folder: both cited files are found
    assert (precheck["checked"], precheck["flagged"]) == (2, 0)
    assert engine.close_round(run, 1) == verdict  # a replay changes nothing

    add_draft_2(run)
    (run.folder / "fixmap-2.md").write_text(
        '## Fix map\n\n```fixmap-v1\n{"id": "L1", "action": "applied"}\n```\n',
        encoding="utf-8",
    )
    assert engine.revise_ledger(run)["resolved_check"] == ["L1"]

    second = engine.open_round(run, 2)
    assert resolution_of(run, 2)["review_kind"] == "re-review"
    assert "change_from_round_1" not in resolution_of(run, 2)
    assert [r["model"] for r in second.reviewers] == [
        r["model"] for r in info.reviewers
    ]
    clean(run, 2)
    verdict = engine.close_round(run, 2)
    assert (verdict["decision"], verdict["blocking_ids"]) == ("PASS", [])
    assert manifest_of(run, 2)["state"] == "published"
    ledger = json.loads((run.folder / "ledger.json").read_text("utf-8"))
    assert [r["n"] for r in ledger["rounds"]] == [1, 2]
    assert ledger["rows"][0]["status"] == "resolved"


def test_clean_reviews_pass_with_no_blocking_ids(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    engine.open_round(run, 1)
    clean(run, 1)
    verdict = engine.close_round(run, 1)
    assert (verdict["decision"], verdict["blocking_ids"]) == ("PASS", [])
    assert manifest_of(run, 1)["state"] == "published"


@pytest.mark.parametrize(
    "read",
    [
        "Read: frozen.jsonl L1-2, L3-5",
        "Read: `frozen.jsonl` L1-2 and L4-5",
        "Read: draft-1.md, frozen.jsonl L2-3",
    ],
)
def test_the_ranges_after_the_log_name_count_as_read(tmp_path: Path, read: str) -> None:
    run = make_run(tmp_path)
    info = engine.open_round(run, 1)
    reviewer = info.reviewers[0]["reviewer_id"]
    done = engine.record_reviewer(run, 1, reviewer, "complete", reply(read=read))
    assert done == "complete"


def test_collected_needs_every_attempt_and_a_failure_allows_a_retry(
    tmp_path: Path,
) -> None:
    run = make_run(tmp_path)
    engine.open_round(run, 1)
    assert engine.record_reviewer(run, 1, "ra-1", "failed", "") == "failed"
    assert engine.record_reviewer(run, 1, "ra-1", "complete", reply()) == "complete"
    clean(run, 1, "rb-1")
    with pytest.raises(mf.Invalid, match="rb-2"):
        engine.close_round(run, 1)
    ra = [a for a in manifest_of(run, 1)["attempts"] if a["reviewer_id"] == "ra-1"]
    assert [(a["attempt_id"], a["completion"]) for a in ra] == [
        ("1", "failed"),
        ("2", "complete"),
    ]
    with pytest.raises(mf.Conflict):  # a completed reviewer gets no second vote
        engine.record_reviewer(run, 1, "ra-1", "complete", reply())
    with pytest.raises(mf.Invalid):  # not a resolved reviewer, so no file either
        engine.record_reviewer(run, 1, "../x", "complete", reply())


def test_a_secret_in_a_reply_reaches_no_card(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    engine.open_round(run, 1)
    token = "ghs_" + hashlib.sha256(b"canary").hexdigest()[:40]
    text = reply(blocking(claim=f"the token {token} is in the log"))
    assert engine.record_reviewer(run, 1, "ra-1", "complete", text) == "complete"
    for path in engine.round_dir(run, 1).rglob("*"):
        if path.is_file():
            assert token not in path.read_text(encoding="utf-8")


# ---- fewer than two reviewers ---------------------------------------------------


@pytest.mark.parametrize("good", [0, 1])
def test_too_few_reviewers_is_degraded_without_a_subprocess(
    tmp_path: Path, good: int
) -> None:
    run = make_run(tmp_path)
    run = engine.EngineRun(run.folder, run.roles, runner=forbidden)
    engine.open_round(run, 1)
    for i, rid in enumerate(ROSTER):
        engine.record_reviewer(
            run, 1, rid, "complete" if i < good else "failed", reply()
        )
    verdict = engine.close_round(run, 1)
    assert (verdict["decision"], verdict["reviewers_complete"]) == ("DEGRADED", good)
    assert verdict["reasons"] == ["too_few_reviewers"]


# ---- replies --------------------------------------------------------------------


@pytest.mark.parametrize(
    "text",
    [
        reply(read=""),
        reply(read="Read: all of the log"),
        reply(read="Read: frozen.jsonl L4-99"),
        reply(read="Read: draft-1.md L1-5"),
        reply(read="Read: frozen.jsonl not opened, draft-1.md L1-5"),
        reply(blocking(anchor=None)),
        reply(blocking(coverage_rows=[])),
        reply(blocking(lens="spec")),
        reply(blocking(), read="").replace("```findings-v2", "```findings-v1"),
    ],
)
def test_a_reply_that_does_not_pass_is_invalid(tmp_path: Path, text: str) -> None:
    run = make_run(tmp_path)
    engine.open_round(run, 1)
    assert engine.record_reviewer(run, 1, "ra-1", "complete", text) == "invalid"
    assert not list((engine.round_dir(run, 1) / "panel" / "cards").iterdir())


def test_project_v1_renames_only_the_fence() -> None:
    text = reply(blocking(claim="findings-v2 is named in a claim"))
    out = engine.project_v1(text)
    assert out == text.replace("```findings-v2", "```findings-v1")
    assert fnd.parse_block(out)["ok"]
    assert fnd.parse_block(engine.project_v1(reply()))["ok"]


@pytest.mark.parametrize(
    "extra", [{"coverage_rows": []}, {"self_confidence": 0.5}, {"other": 1}]
)
def test_project_v1_rejects_a_key_outside_the_allowed_set(extra: dict) -> None:
    assert engine.project_v1(reply(blocking(**extra))) is None


# ---- exclusion ------------------------------------------------------------------


def test_a_gpt_draft_leaves_three_distinct_reviewers(tmp_path: Path) -> None:
    info = engine.open_round(make_run(tmp_path), 1)
    assert info.excluded == ["gpt-6-luna", "gpt-6.1-sol", "gpt-6.1-terra"]
    models = [r["model"] for r in info.reviewers]
    assert len(set(models)) == 3
    assert not set(models) & set(info.excluded)


def test_a_muse_draft_exhausts_the_fixed_slot(tmp_path: Path) -> None:
    run = make_run(tmp_path, writer="muse-wonder-1.0")
    run = engine.EngineRun(run.folder, run.roles, runner=forbidden)
    info = engine.open_round(run, 1)
    assert info.reviewers == []
    assert [d["slot_id"] for d in info.degraded] == ["ra"]
    assert resolution_of(run, 1)["degraded"] == info.degraded
    assert not (engine.round_dir(run, 1) / "panel" / "manifest.json").exists()
    verdict = engine.close_round(run, 1)
    assert verdict["decision"] == "DEGRADED"
    assert verdict["reasons"][0].startswith("ra: no model available for tier2")


def test_a_two_model_tier4_with_a_grok_draft_skips_a_slot(tmp_path: Path) -> None:
    proven = tuple(m for m in PROVEN if m != "muse-ember-1.1")
    info = engine.open_round(make_run(tmp_path, proven=proven, writer="grok-4.7"), 1)
    assert info.reviewers == []
    assert [d["slot_id"] for d in info.degraded] == ["rb"]


def _run_id_that_seats(tmp_path: Path, model: str) -> str:
    """A run id whose round 1 (gpt draft) seats ``model``."""
    for i in range(20):
        base = tmp_path / f"probe{i}"
        base.mkdir()
        info = engine.open_round(make_run(base, run_id=f"hf-{i}"), 1)
        if model in [r["model"] for r in info.reviewers]:
            return f"hf-{i}"
    raise AssertionError(f"no run id seats {model}")


def test_round_2_records_the_change_a_new_reviser_makes(tmp_path: Path) -> None:
    run = make_run(tmp_path, run_id=_run_id_that_seats(tmp_path, "grok-4.7"))
    engine.open_round(run, 1)
    clean(run, 1)
    engine.close_round(run, 1)
    add_draft_2(run, writer="grok-4.7")
    info = engine.open_round(run, 2)
    assert "grok-4.7" in info.excluded and "gpt-6.1-sol" in info.excluded
    assert info.degraded == []
    change = resolution_of(run, 2)["change_from_round_1"]
    assert change["added_exclusions"] == ["grok-4.7"]
    assert "grok-4.7" in [old for old, _new in change["reviewers"].values()]


def test_round_2_with_a_muse_reviser_ends_degraded(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    engine.open_round(run, 1)
    add_draft_2(run, writer="muse-spark-1.3")
    info = engine.open_round(run, 2)
    assert [d["slot_id"] for d in info.degraded] == ["ra"]


def test_a_failed_assembler_attempt_excludes_nothing(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    state = load(run.folder)
    wrote(state, "draft-1", "muse-wonder-1.0", completion="invalid")
    save(run.folder, state)
    assert engine.open_round(run, 1).degraded == []


def test_a_class_word_is_no_exclusion(tmp_path: Path) -> None:
    run = make_run(tmp_path)
    with pytest.raises(engine.EngineError, match="muse"):
        engine.guard_exclusion(run.roles, ["gpt-6.1-sol", "muse"])
