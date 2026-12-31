"""Panel run manifest: states, idempotency, resume, atomic publish and the `review manifest` commands."""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.main import main
from superclaude.cli.review import manifest as mf


def h(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def frozen(tree="tree-1", template="tpl-1"):
    return {
        "snapshot_ref": "artifacts/input-snapshot.yaml",
        "snapshot_sha256": h("snap"),
        "input_tree_sha256": h(tree),
        "template_sha256": h(template),
        "tiers_sha256": h("tiers"),
        "brief_template_sha256": h("brief"),
        "schema_ids": ["review-panel/1", "findings-v2"],
    }


def fresh(engine="shadow", **kw):
    return mf.new_manifest(
        run_id="r1",
        frozen=frozen(**kw),
        engine_requested=engine,
        engine_effective=engine,
    )


RESOLVED = {
    "reviewers_requested": 3,
    "reviewers_resolved": 3,
    "outputs": {"resolution.json": h("res")},
}


def walk(m, upto="published"):
    for stage in mf.STATES[1 : mf.STATES.index(upto) + 1]:
        payload = (
            RESOLVED
            if stage == "resolved"
            else {"outputs": {f"{stage}.json": h(stage)}}
        )
        if stage == "collected" and m["t2_engine_effective"] == "panel":
            # a panel run records one collected attempt per resolved reviewer, as the gate requires
            for i in range(m["reviewers_resolved"]):
                mf.record_attempt(m, "collected", f"w{i}", "a1", "complete")
        mf.advance_stage(m, stage, payload)
    return m


# ------------------------------------------------------------ states and idempotency (AC1)


def test_a_new_manifest_carries_both_engines_and_validates():
    m = fresh()
    assert (m["t2_engine_requested"], m["t2_engine_effective"]) == ("shadow", "shadow")
    assert m["state"] == "frozen" and mf.validate(m) == []
    assert m["policy_sha256"] == mf.policy_sha256(m["frozen"])


@pytest.mark.parametrize("key", ["t2_engine_requested", "t2_engine_effective"])
def test_validate_fails_when_an_engine_is_missing(key):
    m = fresh()
    del m[key]
    assert any(key in e for e in mf.validate(m))
    m[key] = "turbo"
    assert any(key in e for e in mf.validate(m))


def test_all_states_are_advanced_in_order_with_none_skipped():
    m = walk(fresh())
    assert m["state"] == "published" and list(m["stages"]) == list(mf.STATES)
    assert mf.validate(m) == []
    assert (m["reviewers_requested"], m["reviewers_resolved"]) == (3, 3)


# ------------------------------------------------------------ pins that stand on literals (issue 1041)
# The tests above build their stages from `mf.STATES`, so they cannot notice an edit of the stage tuple.


def test_stage_tuple_is_pinned():
    assert mf.STATES == (
        "frozen",
        "resolved",
        "dispatched",
        "collected",
        "calibrated",
        "clustered",
        "debated",
        "validated",
        "published",
    )


# Captured once on the untouched base (branch head 7efa22639, base gate green) by
# capture_base_constants.py of the plan package TASK-WF-designSpecRegen1-20261222-053854;
# never regenerated from edited code.
DEFAULT_MANIFEST_SHA256 = (
    "a1722320b365f3adb1f84a45a59f562b542e96526ea1661b32d25610f7333398"
)


def test_default_manifest_shape_is_pinned():
    m = fresh()
    assert sorted(m) == sorted(
        [
            "schema",
            "run_id",
            "invocation",
            "history",
            "t2_engine_requested",
            "t2_engine_effective",
            "frozen",
            "input_tree_sha256",
            "policy_sha256",
            "state",
            "stages",
            "attempts",
            "reviewers_requested",
            "reviewers_resolved",
            "reviewers_complete",
        ]
    )
    assert m["schema"] == "review-panel-manifest/1"
    assert m["state"] == "frozen"
    assert list(m["stages"]) == ["frozen"]
    assert sorted(m["frozen"]) == sorted(
        [
            "snapshot_ref",
            "snapshot_sha256",
            "input_tree_sha256",
            "template_sha256",
            "tiers_sha256",
            "brief_template_sha256",
            "schema_ids",
        ]
    )
    assert mf.sha256_json(fresh()) == DEFAULT_MANIFEST_SHA256


RECORDED_SHADOW_RUNS = [
    "detachTheCcsessi-20261102-034618-shadow03",
    "addTheSharedCode-20261111-193909-shadow04",
    "fixTheScIssueWor-20261104-162205-shadow05",
    "authorizedNarrow-20261106-214325-shadow06",
    "renameTheScIssue-20261104-174359-shadow07",
    "planTheExplicitl-20261110-024937-shadow08",
    "implementIronbel-20261104-130647-shadow09",
    "implementFrOnb1O-20261023-180618-shadow10",
    "implementTheDesi-20261031-182028-shadow11",
    "devGuideFenceFix-20261104-204854-shadow12",
    "fixIssue412SVeri-20261106-215543-shadow13",
    "designOutput-20261111-193642-shadow14",
    "analyzeCodegraph-20261111-193557-shadow15",
]


def test_recorded_shadow_manifests_still_validate():
    reflect = Path(__file__).resolve().parents[2] / ".dev" / "reflect"
    if not reflect.is_dir():
        pytest.skip("no .dev/reflect folder (source archive or trimmed checkout)")
    for name in RECORDED_SHADOW_RUNS:
        path = reflect / f"pre-TASK-WF-{name}" / "panel" / "manifest.json"
        assert path.is_file(), f"recorded manifest missing: {path}"
        m = json.loads(path.read_text())
        assert mf.validate(m) == [], name
        assert set(m["stages"]) == set(mf.STATES), name


# ---- engine-edit guard: the content of the recorded runs, the default manifest and the stage tuple ----
# Item 15 of the Decide spec test plan: an engine edit must leave the default manifest output, the pinned
# stage tuple and the 13 recorded manifests unchanged. The tests above check the shape of each; these pin
# the bytes of the 13 recorded files, and prove (on changed copies) that each pin fails when its subject
# changes. Digests are the sha256 of each tracked `panel/manifest.json` as of the base of this change.

PINNED_STATES = (
    "frozen",
    "resolved",
    "dispatched",
    "collected",
    "calibrated",
    "clustered",
    "debated",
    "validated",
    "published",
)
RECORDED_MANIFEST_SHA256 = {
    "detachTheCcsessi-20261102-034618-shadow03": "83aef4640c73bfcf1fc79973d6c15c64e9f8c4e8d94168b6fa7f76a335b069ac",
    "addTheSharedCode-20261111-193909-shadow04": "a3651f9f632dd97fe600c6e8e6cecb859ce3deb6eb0e827f486e02443349433a",
    "fixTheScIssueWor-20261104-162205-shadow05": "908bf1e198f6d54c7b41a8824a3fc9a23987d344671c1cc5b0cecffd3b810f36",
    "authorizedNarrow-20261106-214325-shadow06": "5486fe8b4470e666a1b977c182f277bb90295b7dffcb22c79558dfa47d6e415b",
    "renameTheScIssue-20261104-174359-shadow07": "eed26045e5fb064b558f50cc24a77aba8e3ccc91e552490796455bf403b9522a",
    "planTheExplicitl-20261110-024937-shadow08": "a4f5e6edde34d2c4eef8efb35b4a6aafecf905bc97563295927a4d73139c6a87",
    "implementIronbel-20261104-130647-shadow09": "62cec6657fab97df8337c6f2b646928392d40375d30089ba27900fb4b4d3fcf7",
    "implementFrOnb1O-20261023-180618-shadow10": "cc86da2abef908985996832a831b177670212646d3ca3434d97f4682ae0518ba",
    "implementTheDesi-20261031-182028-shadow11": "82cca0ab1cc8fe43d16b7f0fc65881b0c4852a52dbac19c20e3d05661acc0674",
    "devGuideFenceFix-20261104-204854-shadow12": "2e37b3669c7f4443812ebeeb5cb9768efe5c65cf310631f4e272207bfb9418f3",
    "fixIssue412SVeri-20261106-215543-shadow13": "d65d8b42706970a1bdb7e673ebc71c2a2fef5260dc96509fdbc28d376316f9bb",
    "designOutput-20261111-193642-shadow14": "14fc5b7e5344d9fc1661d5df2e9b6f24088227b6ebe8c193c9ee4d2f6a8f05ea",
    "analyzeCodegraph-20261111-193557-shadow15": "fe5aa329258cb2928960694b561969984c08c9674b82f6e694053cceb899b59e",
}


def _recorded_manifest_problems(reflect: Path) -> list[str]:
    problems = []
    for name, want in RECORDED_MANIFEST_SHA256.items():
        path = reflect / f"pre-TASK-WF-{name}" / "panel" / "manifest.json"
        if not path.is_file():
            problems.append(f"{name}: missing")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != want:
            problems.append(f"{name}: content changed")
    return problems


def _stage_tuple_problems(states) -> list[str]:
    return [] if tuple(states) == PINNED_STATES else [f"stage tuple is {tuple(states)}"]


def _default_manifest_problems(manifest: dict) -> list[str]:
    changed = mf.sha256_json(manifest) != DEFAULT_MANIFEST_SHA256
    return ["default manifest output changed"] if changed else []


def _real_reflect_dir() -> Path:
    reflect = Path(__file__).resolve().parents[2] / ".dev" / "reflect"
    if not reflect.is_dir():
        pytest.skip("no .dev/reflect folder (source archive or trimmed checkout)")
    return reflect


def test_the_pinned_recorded_runs_are_the_13_named_ones():
    assert list(RECORDED_MANIFEST_SHA256) == RECORDED_SHADOW_RUNS


def test_engine_guard_passes_on_the_real_tree():
    assert _recorded_manifest_problems(_real_reflect_dir()) == []
    assert _stage_tuple_problems(mf.STATES) == []
    assert _default_manifest_problems(fresh()) == []


def test_engine_guard_fails_on_a_deliberately_changed_copy(tmp_path, monkeypatch):
    real = _real_reflect_dir()
    copy_dir = tmp_path / "reflect"
    for name in RECORDED_MANIFEST_SHA256:
        src = real / f"pre-TASK-WF-{name}" / "panel" / "manifest.json"
        dst = copy_dir / f"pre-TASK-WF-{name}" / "panel" / "manifest.json"
        dst.parent.mkdir(parents=True)
        dst.write_bytes(src.read_bytes())
    assert _recorded_manifest_problems(copy_dir) == []  # an unchanged copy passes

    names = list(RECORDED_MANIFEST_SHA256)
    first = copy_dir / f"pre-TASK-WF-{names[0]}" / "panel" / "manifest.json"
    first.write_bytes(first.read_bytes() + b" ")  # one extra byte in one recorded run
    last = copy_dir / f"pre-TASK-WF-{names[-1]}" / "panel" / "manifest.json"
    last.unlink()  # one recorded run removed
    assert _recorded_manifest_problems(copy_dir) == [
        f"{names[0]}: content changed",
        f"{names[-1]}: missing",
    ]

    m = fresh()
    m["state"] = "published"  # the default manifest output changes
    assert _default_manifest_problems(m) == ["default manifest output changed"]
    extra = fresh()
    extra["added_by_an_engine_edit"] = True
    assert _default_manifest_problems(extra) != []

    assert _stage_tuple_problems(PINNED_STATES[:-1]) != []  # a stage dropped
    assert _stage_tuple_problems(PINNED_STATES + ("archived",)) != []  # a stage added
    assert _stage_tuple_problems(tuple(reversed(PINNED_STATES))) != []  # order changed
    monkeypatch.setattr(mf, "STATES", PINNED_STATES[:-1])
    assert _stage_tuple_problems(mf.STATES) != []  # the real module attribute, changed


def test_replaying_an_identical_advance_is_a_no_op():
    m = walk(fresh(), "dispatched")
    before = copy.deepcopy(m)
    assert mf.advance_stage(m, "resolved", RESOLVED) is False
    assert (
        mf.advance_stage(
            m, "dispatched", {"outputs": {"dispatched.json": h("dispatched")}}
        )
        is False
    )
    assert m == before


def test_a_conflicting_payload_is_rejected():
    m = walk(fresh(), "dispatched")
    with pytest.raises(mf.Conflict):
        mf.advance_stage(m, "dispatched", {"outputs": {"dispatched.json": h("other")}})
    with pytest.raises(mf.Conflict):
        mf.advance_stage(m, "resolved", {**RESOLVED, "reviewers_resolved": 2})


@pytest.mark.parametrize("stage", ["dispatched", "published", "frozen", "collected"])
def test_an_out_of_order_state_is_rejected(stage):
    m = fresh()  # frozen: the only legal next stage is resolved
    with pytest.raises(mf.OutOfOrder):
        mf.advance_stage(m, stage, {})
    assert m["state"] == "frozen"


def test_resolved_needs_the_counts():
    m = fresh()
    with pytest.raises(mf.Invalid):
        mf.advance_stage(m, "resolved", {})
    with pytest.raises(mf.Invalid):
        mf.advance_stage(
            m, "resolved", {"reviewers_requested": 2, "reviewers_resolved": 3}
        )
    assert m["state"] == "frozen"


def test_outputs_must_be_sha256_values():
    m = walk(fresh(), "resolved")
    with pytest.raises(mf.Invalid):
        mf.advance_stage(m, "dispatched", {"outputs": {"x": "not-a-hash"}})


def test_a_failed_run_accepts_nothing_more():
    m = walk(fresh(), "resolved")
    mf.fail(m, "deadline")
    assert m["state"] == "failed" and m["failure_reason"] == "deadline"
    with pytest.raises(mf.OutOfOrder):
        mf.advance_stage(m, "dispatched", {})
    with pytest.raises(mf.OutOfOrder):
        mf.record_attempt(m, "dispatched", "t1b-1", "a1", "complete")


# ------------------------------------------------------------ attempts


def test_attempt_replay_is_a_no_op_and_a_different_payload_conflicts():
    m = walk(fresh(), "resolved")
    assert (
        mf.record_attempt(m, "dispatched", "t1b-1", "a1", "failed", {"why": "timeout"})
        is True
    )
    assert (
        mf.record_attempt(m, "dispatched", "t1b-1", "a1", "failed", {"why": "timeout"})
        is False
    )
    with pytest.raises(mf.Conflict):
        mf.record_attempt(m, "dispatched", "t1b-1", "a1", "failed", {"why": "other"})
    with pytest.raises(mf.Conflict):
        mf.record_attempt(
            m, "dispatched", "t1b-1", "a1", "complete", {"why": "timeout"}
        )


def test_a_new_attempt_supersedes_a_failed_one_without_adding_a_vote():
    m = walk(fresh(), "dispatched")
    mf.record_attempt(m, "collected", "t1b-1", "a1", "timed_out")
    mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
    assert m["reviewers_complete"] == 1
    mf.record_attempt(m, "collected", "t1b-1", "a2", "complete")
    assert m["reviewers_complete"] == 2  # two reviewers, not three attempts
    assert [a.get("superseded_by") for a in m["attempts"]] == ["a2", None, None]
    with pytest.raises(mf.Conflict, match="add a vote"):
        mf.record_attempt(m, "collected", "t1b-1", "a3", "complete")
    assert m["reviewers_complete"] == 2


def test_attempts_are_recorded_only_while_their_stage_is_open():
    m = fresh()
    with pytest.raises(mf.OutOfOrder):
        mf.record_attempt(m, "collected", "t1b-1", "a1", "complete")
    with pytest.raises(mf.OutOfOrder):
        mf.record_attempt(m, "clustered", "t1b-1", "a1", "complete")
    walk(m, "dispatched")
    mf.record_attempt(m, "collected", "t1b-1", "a1", "complete")
    walk_rest = {"outputs": {"collected.json": h("c")}}
    mf.advance_stage(m, "collected", walk_rest)
    with pytest.raises(mf.OutOfOrder):  # collected is committed
        mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
    assert (
        mf.record_attempt(m, "collected", "t1b-1", "a1", "complete") is False
    )  # identical replay


def test_attempt_inputs_are_checked():
    m = walk(fresh(), "resolved")
    with pytest.raises(mf.Invalid):
        mf.record_attempt(m, "dispatched", "t1b-1", "a1", "weird")
    with pytest.raises(mf.Invalid):
        mf.record_attempt(m, "dispatched", "", "a1", "complete")


# ------------------------------------------------------------ the panel collected gate

COLLECTED = {"outputs": {"collected.json": h("c")}}


def panel_at_dispatched():
    return walk(fresh("panel"), "dispatched")  # 3 reviewers resolved


def test_a_panel_run_cannot_collect_without_a_recorded_attempt_per_reviewer():
    m = panel_at_dispatched()
    with pytest.raises(mf.Invalid) as err:
        mf.advance_stage(m, "collected", COLLECTED)
    assert "0 recorded, 3 resolved" in str(err.value)
    assert "--stage collected --reviewer-id" in str(err.value)
    assert m["state"] == "dispatched"  # nothing was committed


def test_a_failed_or_timed_out_reviewer_still_counts_as_recorded():
    m = panel_at_dispatched()
    mf.record_attempt(m, "collected", "t1b-1", "a1", "failed")
    mf.record_attempt(m, "collected", "t4-1", "a1", "timed_out")
    mf.record_attempt(m, "collected", "t2-1", "a1", "complete")
    assert mf.advance_stage(m, "collected", COLLECTED) is True
    assert m["reviewers_complete"] == 1  # the gate counts attempts, not completes


def test_two_of_three_recorded_is_refused_and_the_third_opens_the_gate():
    m = panel_at_dispatched()
    mf.record_attempt(m, "collected", "t1b-1", "a1", "complete")
    mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
    with pytest.raises(mf.Invalid, match="2 recorded, 3 resolved"):
        mf.advance_stage(m, "collected", COLLECTED)
    mf.record_attempt(m, "collected", "t2-1", "a1", "complete")
    assert mf.advance_stage(m, "collected", COLLECTED) is True
    assert m["reviewers_complete"] == 3


def test_a_second_attempt_of_one_reviewer_does_not_count_twice():
    m = panel_at_dispatched()
    mf.record_attempt(m, "collected", "t1b-1", "a1", "failed")
    mf.record_attempt(m, "collected", "t1b-1", "a2", "complete")
    mf.record_attempt(m, "collected", "t4-1", "a1", "complete")
    with pytest.raises(mf.Invalid, match="2 recorded, 3 resolved"):
        mf.advance_stage(m, "collected", COLLECTED)


@pytest.mark.parametrize("engine", ["shadow", "legacy"])
def test_shadow_and_legacy_runs_collect_without_attempts_as_before(engine):
    m = walk(fresh(engine), "dispatched")
    assert mf.advance_stage(m, "collected", COLLECTED) is True


def test_replaying_a_committed_collected_stage_on_a_panel_run_is_a_no_op():
    m = panel_at_dispatched()
    for rid in ("t1b-1", "t4-1", "t2-1"):
        mf.record_attempt(m, "collected", rid, "a1", "complete")
    assert mf.advance_stage(m, "collected", COLLECTED) is True
    assert mf.advance_stage(m, "collected", COLLECTED) is False


IDS = frozenset({"t1b-1", "t4-1", "t2-1"})


def test_with_the_resolved_ids_the_gate_names_the_reviewers_that_are_missing():
    m = panel_at_dispatched()
    mf.record_attempt(m, "collected", "t1b-1", "a1", "complete", allowed_ids=IDS)
    with pytest.raises(mf.Invalid) as err:
        mf.advance_stage(m, "collected", COLLECTED, expected_ids=IDS)
    assert "no recorded attempt for t2-1, t4-1" in str(err.value)
    assert "--completion failed for a reviewer that failed" in str(err.value)


def test_made_up_reviewer_ids_are_refused_when_the_resolved_ids_are_known():
    m = panel_at_dispatched()
    with pytest.raises(mf.Invalid, match="not a resolved reviewer"):
        mf.record_attempt(m, "collected", "typo-1", "a1", "complete", allowed_ids=IDS)
    assert m["attempts"] == []  # nothing was recorded
    # a manifest that holds typo'd ids still cannot pass the gate by count when the real ids are known
    for rid in ("x1", "x2", "x3"):
        mf.record_attempt(m, "collected", rid, "a1", "complete")
    with pytest.raises(mf.Invalid, match="no recorded attempt for t1b-1, t2-1, t4-1"):
        mf.advance_stage(m, "collected", COLLECTED, expected_ids=IDS)


def test_the_resolved_ids_open_the_gate_when_every_one_has_an_attempt():
    m = panel_at_dispatched()
    for rid, completion in (
        ("t1b-1", "failed"),
        ("t4-1", "complete"),
        ("t2-1", "complete"),
    ):
        mf.record_attempt(m, "collected", rid, "a1", completion, allowed_ids=IDS)
    assert mf.advance_stage(m, "collected", COLLECTED, expected_ids=IDS) is True
    assert (
        m["reviewers_complete"] == 2
    )  # a failed reviewer is recorded but not counted complete


def test_a_resolution_listing_fewer_ids_than_were_resolved_does_not_lower_the_bar():
    m = panel_at_dispatched()  # 3 reviewers resolved
    mf.record_attempt(m, "collected", "t1b-1", "a1", "complete")
    with pytest.raises(mf.Invalid, match="1 recorded, 3 resolved"):
        mf.advance_stage(m, "collected", COLLECTED, expected_ids=frozenset({"t1b-1"}))


# ------------------------------------------------------------ resume


def test_resume_reuses_the_manifest_when_the_frozen_fields_match():
    m = walk(fresh(), "dispatched")
    same, new = mf.resume(m, frozen=frozen())
    assert new is False and same is m
    assert mf.reusable_stages(m) == ["resolved", "dispatched"]


@pytest.mark.parametrize("change", [{"tree": "tree-2"}, {"template": "tpl-2"}])
def test_a_changed_plan_or_policy_hash_starts_a_new_invocation(change):
    m = walk(fresh(), "dispatched")
    new_m, new = mf.resume(m, frozen=frozen(**change))
    assert new is True
    assert new_m["invocation"] == 2 and new_m["state"] == "frozen"
    assert new_m["run_id"] == "r1" and new_m["t2_engine_requested"] == "shadow"
    assert new_m["history"] == [
        {
            "invocation": 1,
            "input_tree_sha256": m["input_tree_sha256"],
            "policy_sha256": m["policy_sha256"],
            "state": "dispatched",
        }
    ]
    assert list(new_m["stages"]) == ["frozen"] and mf.validate(new_m) == []


def test_resume_refuses_another_run_and_a_changed_engine_starts_a_new_invocation():
    m = walk(fresh(), "dispatched")
    with pytest.raises(mf.Conflict, match="r1"):
        mf.resume(m, frozen=frozen(), run_id="r2")
    same, new = mf.resume(
        m,
        frozen=frozen(),
        run_id="r1",
        engine_requested="shadow",
        engine_effective="shadow",
    )
    assert new is False and same is m
    changed, new = mf.resume(
        m,
        frozen=frozen(),
        run_id="r1",
        engine_requested="shadow",
        engine_effective="legacy",
    )
    assert (
        new is True
        and changed["t2_engine_effective"] == "legacy"
        and changed["invocation"] == 2
    )


def test_fail_keeps_the_first_reason():
    m = walk(fresh(), "resolved")
    mf.fail(m, "a")
    mf.fail(m, "b")
    assert m["failure_reason"] == "a"


def test_a_stage_is_reusable_only_while_its_dependency_hashes_match():
    m = walk(fresh(), "calibrated")
    assert mf.reusable_stages(m) == list(
        mf.STATES[1 : mf.STATES.index("calibrated") + 1]
    )
    m["stages"]["dispatched"]["deps"]["prev"] = h("tampered")
    assert mf.reusable_stages(m) == ["resolved"]
    m["stages"]["resolved"]["deps"]["input_tree_sha256"] = h("old input")
    assert mf.reusable_stages(m) == []


# ------------------------------------------------------------ publish


def contents():
    return {n: f"{n} body\n".encode() for n in mf.PUBLISH_FILES}


def test_publish_renames_the_three_files_then_commits(tmp_path):
    path = tmp_path / "panel" / "manifest.json"
    m = walk(fresh("panel"), "validated")
    mf.save(path, m)
    hashes = mf.publish_files(tmp_path, contents(), path)
    committed = mf.read_committed(path)
    assert committed["state"] == "published"
    assert committed["stages"]["published"]["outputs"] == hashes
    assert {n: (tmp_path / n).read_bytes() for n in mf.PUBLISH_FILES} == contents()
    assert not [p for p in tmp_path.iterdir() if ".tmp-" in p.name]


def test_every_file_is_flushed_before_any_is_renamed(tmp_path, monkeypatch):
    path = tmp_path / "panel" / "manifest.json"
    mf.save(path, walk(fresh("panel"), "validated"))
    for name in mf.PUBLISH_FILES:
        (tmp_path / name).write_bytes(b"old")
    real, calls = mf.os.fsync, []

    def fail_second(fd):
        calls.append(fd)
        if len(calls) == 2:
            raise OSError("disk full")
        real(fd)

    monkeypatch.setattr(mf.os, "fsync", fail_second)
    with pytest.raises(OSError):
        mf.publish_files(tmp_path, contents(), path)
    assert [(tmp_path / n).read_bytes() for n in mf.PUBLISH_FILES] == [b"old"] * 3


def test_a_crash_between_rename_and_commit_leaves_a_manifest_readers_refuse(tmp_path):
    path = tmp_path / "panel" / "manifest.json"
    mf.save(path, walk(fresh("panel"), "validated"))

    def crash(manifest_path, hashes):
        raise RuntimeError("crash before commit")

    with pytest.raises(RuntimeError):
        mf.publish_files(tmp_path, contents(), path, commit=crash)
    assert all((tmp_path / n).exists() for n in mf.PUBLISH_FILES)  # renamed
    assert mf.load(path)["state"] == "validated"  # not committed
    with pytest.raises(mf.NotCommitted):
        mf.read_committed(path)
    # recovery: the same publish can run again and commits
    mf.publish_files(tmp_path, contents(), path)
    assert mf.read_committed(path)["state"] == "published"


def _tree(path):
    return {p.name: p.read_bytes() for p in path.iterdir() if p.is_file()}


def test_publish_checks_the_manifest_before_touching_any_file(tmp_path):
    path = tmp_path / "panel" / "manifest.json"
    for n in mf.PUBLISH_FILES:
        (tmp_path / n).write_text("legacy")
    legacy = _tree(tmp_path)
    # not yet validated
    mf.save(path, walk(fresh("panel"), "debated"))
    with pytest.raises(mf.OutOfOrder, match="validated"):
        mf.publish_files(tmp_path, contents(), path)
    assert _tree(tmp_path) == legacy
    # shadow engine: the legacy writers own the files
    mf.save(path, walk(fresh("shadow"), "validated"))
    with pytest.raises(mf.OutOfOrder, match="shadow"):
        mf.publish_files(tmp_path, contents(), path)
    assert _tree(tmp_path) == legacy


def test_publishing_twice_is_a_no_op_and_different_files_conflict_before_writing(
    tmp_path,
):
    path = tmp_path / "panel" / "manifest.json"
    mf.save(path, walk(fresh("panel"), "validated"))
    mf.publish_files(tmp_path, contents(), path)
    published = _tree(tmp_path)
    assert mf.publish_files(tmp_path, contents(), path)  # identical replay
    different = {n: b"other" for n in mf.PUBLISH_FILES}
    with pytest.raises(mf.Conflict):
        mf.publish_files(tmp_path, different, path)
    assert _tree(tmp_path) == published
    committed = mf.read_committed(path)
    assert committed["stages"]["published"]["outputs"] == {
        n: hashlib.sha256(published[n]).hexdigest() for n in mf.PUBLISH_FILES
    }


def test_shadow_publish_records_the_hashes_and_rewrites_nothing(tmp_path):
    for n, data in contents().items():
        (tmp_path / n).write_bytes(data)
    stat = {n: (tmp_path / n).stat().st_mtime_ns for n in mf.PUBLISH_FILES}
    hashes = mf.hash_published_files(tmp_path)
    m = walk(fresh(), "validated")
    mf.advance_stage(m, "published", {"outputs": hashes})
    assert {n: (tmp_path / n).stat().st_mtime_ns for n in mf.PUBLISH_FILES} == stat
    assert m["stages"]["published"]["outputs"] == {
        n: hashlib.sha256(d).hexdigest() for n, d in contents().items()
    }
    (tmp_path / "audit.log").unlink()
    with pytest.raises(mf.Invalid, match="audit.log"):
        mf.hash_published_files(tmp_path)


def test_save_is_atomic_and_load_rejects_garbage(tmp_path):
    path = tmp_path / "panel" / "manifest.json"
    mf.save(path, fresh())
    assert not [p for p in path.parent.iterdir() if ".tmp-" in p.name]
    path.write_text("{ not json")
    with pytest.raises(mf.Invalid):
        mf.load(path)


# ------------------------------------------------------------ commands


def run(*args):
    return CliRunner().invoke(main, ["review", "manifest", *args])


@pytest.fixture
def cli_run(tmp_path):
    snap = tmp_path / "input-snapshot.yaml"
    snap.write_text(f"input_tree_sha256: {h('tree-1')}\nfile_list: []\n")
    return tmp_path, snap


def init_args(tmp_path, snap, **over):
    opts = {
        "--out": str(tmp_path), "--run-id": "r1", "--snapshot": str(snap),
        "--template-sha256": h("tpl"), "--tiers-sha256": h("tiers"), "--brief-template-sha256": h("brief"),
        "--t2-engine-requested": "shadow", "--t2-engine-effective": "shadow",
    }  # fmt: skip
    opts.update(over)
    args = [x for kv in opts.items() for x in kv]
    return [*args, "--schema-id", "review-panel/1"]


def test_init_on_an_existing_manifest_checks_run_id_and_engines(cli_run):
    tmp, snap = cli_run
    assert run("init", *init_args(tmp, snap)).exit_code == 0
    other = run("init", *init_args(tmp, snap, **{"--run-id": "r2"}))
    assert other.exit_code == 1 and "Conflict" in other.output
    assert json.loads((tmp / "panel/manifest.json").read_text())["run_id"] == "r1"
    engines = {"--t2-engine-requested": "legacy", "--t2-engine-effective": "legacy"}
    res = json.loads(run("init", *init_args(tmp, snap, **engines)).output)
    assert res["result"] == "new-invocation" and res["invocation"] == 2
    data = json.loads((tmp / "panel/manifest.json").read_text())
    assert (data["t2_engine_requested"], data["t2_engine_effective"]) == (
        "legacy",
        "legacy",
    )


def test_cli_publish_from_refuses_in_shadow_mode_and_before_validated(cli_run):
    tmp, snap = cli_run
    run("init", *init_args(tmp, snap))  # shadow / shadow
    staging = tmp / "staging"
    staging.mkdir()
    for n, data in contents().items():
        (staging / n).write_bytes(data)
    res = run(
        "advance",
        "--out",
        str(tmp),
        "--stage",
        "published",
        "--publish-from",
        str(staging),
    )
    assert res.exit_code == 1 and "OutOfOrder" in res.output
    assert not [n for n in mf.PUBLISH_FILES if (tmp / n).exists()]


def test_help_lists_the_three_subcommands():
    res = run("--help")
    assert res.exit_code == 0
    for name in ("init", "advance", "validate"):
        assert name in res.output
    assert "manifest" in CliRunner().invoke(main, ["review", "--help"]).output


def test_init_carries_both_engines_and_validate_fails_when_one_is_missing(cli_run):
    tmp, snap = cli_run
    res = run("init", *init_args(tmp, snap))
    assert res.exit_code == 0, res.output
    path = tmp / "panel/manifest.json"
    data = json.loads(path.read_text())
    assert (data["t2_engine_requested"], data["t2_engine_effective"]) == (
        "shadow",
        "shadow",
    )
    assert run("validate", "--out", str(tmp)).exit_code == 0
    del data["t2_engine_effective"]
    path.write_text(json.dumps(data))
    bad = run("validate", "--out", str(tmp))
    assert bad.exit_code == 1 and "t2_engine_effective" in bad.output


def test_init_requires_both_engine_values(cli_run):
    tmp, snap = cli_run
    args = init_args(tmp, snap)
    i = args.index("--t2-engine-effective")
    res = run("init", *args[:i], *args[i + 2 :])
    assert res.exit_code == 2 and "t2-engine-effective" in res.output
    assert not (tmp / "panel/manifest.json").exists()


def test_init_twice_reuses_and_a_changed_snapshot_starts_a_new_invocation(cli_run):
    tmp, snap = cli_run
    assert json.loads(run("init", *init_args(tmp, snap)).output)["result"] == "created"
    assert json.loads(run("init", *init_args(tmp, snap)).output)["result"] == "reused"
    snap.write_text(f"input_tree_sha256: {h('tree-2')}\nfile_list: []\n")
    res = json.loads(run("init", *init_args(tmp, snap)).output)
    assert res == {"result": "new-invocation", "state": "frozen", "invocation": 2}


def test_advance_flow_with_replay_conflict_and_out_of_order(cli_run):
    tmp, snap = cli_run
    run("init", *init_args(tmp, snap))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    first = run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    assert json.loads(first.output) == {"result": "advanced", "state": "resolved"}
    again = run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    assert json.loads(again.output)["result"] == "noop"
    payload.write_text(json.dumps({**RESOLVED, "reviewers_resolved": 2}))
    conflict = run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    assert conflict.exit_code == 1 and "Conflict" in conflict.output
    skip = run("advance", *out, "--stage", "collected")
    assert skip.exit_code == 1 and "OutOfOrder" in skip.output
    attempt = run(
        "advance",
        *out,
        "--stage",
        "dispatched",
        "--reviewer-id",
        "t1b-1",
        "--attempt-id",
        "a1",
        "--completion",
        "complete",
    )
    assert attempt.exit_code == 0, attempt.output
    half = run("advance", *out, "--stage", "dispatched", "--reviewer-id", "t1b-1")
    assert half.exit_code != 0


def test_cli_collected_is_refused_on_a_panel_run_without_attempts(cli_run):
    tmp, snap = cli_run
    panel = {"--t2-engine-requested": "panel", "--t2-engine-effective": "panel"}
    run("init", *init_args(tmp, snap, **panel))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    assert (
        run("advance", *out, "--stage", "resolved", "--payload", str(payload)).exit_code
        == 0
    )
    assert run("advance", *out, "--stage", "dispatched").exit_code == 0
    refused = run("advance", *out, "--stage", "collected")
    assert refused.exit_code == 1, refused.output
    assert "0 recorded, 3 resolved" in refused.output
    assert "--stage collected --reviewer-id" in refused.output
    for rid in ("t1b-1", "t4-1", "t2-1"):
        rec = run(
            "advance", *out, "--stage", "collected", "--reviewer-id", rid,
            "--attempt-id", "1", "--completion", "complete",
        )  # fmt: skip
        assert rec.exit_code == 0, rec.output
    assert run("advance", *out, "--stage", "collected").exit_code == 0


def test_cli_reads_the_resolved_reviewer_ids_from_resolution_json(cli_run):
    tmp, snap = cli_run
    panel = {"--t2-engine-requested": "panel", "--t2-engine-effective": "panel"}
    run("init", *init_args(tmp, snap, **panel))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    assert (
        run("advance", *out, "--stage", "resolved", "--payload", str(payload)).exit_code
        == 0
    )
    assert run("advance", *out, "--stage", "dispatched").exit_code == 0
    (tmp / "panel" / "resolution.json").write_text(
        json.dumps(
            {"reviewers": [{"reviewer_id": r} for r in ("t1b-1", "t4-1", "t2-1")]}
        )
    )

    def rec(rid, completion="complete"):
        return run(
            "advance", *out, "--stage", "collected", "--reviewer-id", rid,
            "--attempt-id", "1", "--completion", completion,
        )  # fmt: skip

    bad = rec("typo-1")
    assert bad.exit_code == 1 and "not a resolved reviewer" in bad.output
    assert rec("t1b-1").exit_code == 0 and rec("t4-1", "failed").exit_code == 0
    refused = run("advance", *out, "--stage", "collected")
    assert refused.exit_code == 1 and "no recorded attempt for t2-1" in refused.output
    assert rec("t2-1").exit_code == 0
    assert run("advance", *out, "--stage", "collected").exit_code == 0


def _panel_at_dispatched(cli_run, resolved_count):
    tmp, snap = cli_run
    panel = {"--t2-engine-requested": "panel", "--t2-engine-effective": "panel"}
    run("init", *init_args(tmp, snap, **panel))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps({**RESOLVED, "reviewers_resolved": resolved_count}))
    out = ["--out", str(tmp)]
    assert (
        run("advance", *out, "--stage", "resolved", "--payload", str(payload)).exit_code
        == 0
    )
    assert run("advance", *out, "--stage", "dispatched").exit_code == 0
    return tmp, out


def _attempt(out, rid):
    return run(
        "advance", *out, "--stage", "collected", "--reviewer-id", rid,
        "--attempt-id", "1", "--completion", "complete",
    )  # fmt: skip


def test_cli_requires_only_the_retained_prefix_of_the_resolution(cli_run):
    # the saved resolution lists three reviewers but the run kept two (reviewers_resolved 2)
    tmp, out = _panel_at_dispatched(cli_run, 2)
    (tmp / "panel" / "resolution.json").write_text(
        json.dumps({"reviewers": [{"reviewer_id": r} for r in ("a-1", "b-1", "c-1")]})
    )
    refused = _attempt(out, "c-1")  # the third reviewer was never dispatched
    assert refused.exit_code == 1 and "not a resolved reviewer" in refused.output
    assert _attempt(out, "a-1").exit_code == 0 and _attempt(out, "b-1").exit_code == 0
    assert run("advance", *out, "--stage", "collected").exit_code == 0


@pytest.mark.parametrize(
    "body",
    [
        {"reviewers": []},
        {"reviewers": [{"reviewer_id": "a-1"}]},
        {"reviewers": [{"reviewer_id": "a-1"}, {"model": "no-id"}]},
        {"reviewers": [{"reviewer_id": "a-1"}, {"reviewer_id": "a-1"}]},
        ["not", "an", "object"],
    ],
)
def test_cli_refuses_a_resolution_that_cannot_supply_the_retained_ids(cli_run, body):
    tmp, out = _panel_at_dispatched(cli_run, 2)
    (tmp / "panel" / "resolution.json").write_text(json.dumps(body))
    refused = _attempt(out, "a-1")
    assert refused.exit_code == 1 and "must list 2 reviewers" in refused.output
    gate = run("advance", *out, "--stage", "collected")
    assert gate.exit_code == 1 and "must list 2 reviewers" in gate.output


def test_cli_falls_back_to_the_count_when_there_is_no_resolution_file(cli_run):
    tmp, out = _panel_at_dispatched(cli_run, 2)
    assert not (tmp / "panel" / "resolution.json").exists()
    assert _attempt(out, "x-1").exit_code == 0 and _attempt(out, "x-2").exit_code == 0
    assert run("advance", *out, "--stage", "collected").exit_code == 0


def test_cli_publish_in_shadow_mode_records_hashes_of_the_legacy_files(cli_run):
    tmp, snap = cli_run
    run("init", *init_args(tmp, snap))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    for stage in mf.STATES[2:-1]:
        assert run("advance", *out, "--stage", stage).exit_code == 0
    early = run("advance", *out, "--stage", "published")
    assert (
        early.exit_code == 1 and "REPORT.md" in early.output
    )  # legacy files not written yet
    for n, data in contents().items():
        (tmp / n).write_bytes(data)
    done = run("advance", *out, "--stage", "published")
    assert done.exit_code == 0, done.output
    assert {n: (tmp / n).read_bytes() for n in mf.PUBLISH_FILES} == contents()
    assert run("validate", *out, "--require-published").exit_code == 0
    assert mf.read_committed(tmp / "panel/manifest.json")["state"] == "published"


def test_cli_publish_from_a_staging_directory_uses_temporaries_and_renames(cli_run):
    tmp, snap = cli_run
    run(
        "init",
        *init_args(
            tmp,
            snap,
            **{"--t2-engine-requested": "panel", "--t2-engine-effective": "panel"},
        ),
    )
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    for stage in mf.STATES[2:-1]:
        if (
            stage == "collected"
        ):  # the panel gate: one recorded attempt per resolved reviewer
            for rid in ("t1b-1", "t4-1", "t2-1"):
                rec = run(
                    "advance", *out, "--stage", "collected", "--reviewer-id", rid,
                    "--attempt-id", "1", "--completion", "complete",
                )  # fmt: skip
                assert rec.exit_code == 0, rec.output
        run("advance", *out, "--stage", stage)
    staging = tmp / "staging"
    staging.mkdir()
    # no record names a model here, so the class floor is unmet and the file says so
    files = {
        **contents(),
        "return-contract.yaml": b"status: partial\ndegraded_components: [t2_floor_unmet]\n",
    }
    for n, data in files.items():
        (staging / n).write_bytes(data)
    done = run("advance", *out, "--stage", "published", "--publish-from", str(staging))
    assert done.exit_code == 0, done.output
    assert {n: (tmp / n).read_bytes() for n in mf.PUBLISH_FILES} == files
    assert not [p for p in tmp.iterdir() if ".tmp-" in p.name]


def test_failed_stage_and_validate_require_published(cli_run):
    tmp, snap = cli_run
    run("init", *init_args(tmp, snap))
    res = run("advance", "--out", str(tmp), "--stage", "failed", "--reason", "deadline")
    assert json.loads(res.output)["state"] == "failed"
    assert run("validate", "--out", str(tmp)).exit_code == 0
    assert run("validate", "--out", str(tmp), "--require-published").exit_code == 1


def test_validate_reports_an_unreadable_manifest(tmp_path):
    res = run("validate", "--out", str(tmp_path))
    assert res.exit_code == 1


# ---------------------------------------------------------------------------
# Issue 1361: publish from an allowed draft (--report-draft)
# ---------------------------------------------------------------------------


def _validated(cli_run, engine="shadow"):
    """A manifest in state `validated`; returns (tmp, ['--out', tmp])."""
    tmp, snap = cli_run
    engines = {"--t2-engine-requested": engine, "--t2-engine-effective": engine}
    run("init", *init_args(tmp, snap, **engines))
    payload = tmp / "resolved.json"
    payload.write_text(json.dumps(RESOLVED))
    out = ["--out", str(tmp)]
    run("advance", *out, "--stage", "resolved", "--payload", str(payload))
    for stage in mf.STATES[2:-1]:
        if engine == "panel" and stage == "collected":
            for rid in ("t1b-1", "t4-1", "t2-1"):
                rec = run(
                    "advance", *out, "--stage", "collected", "--reviewer-id", rid,
                    "--attempt-id", "1", "--completion", "complete",
                )  # fmt: skip
                assert rec.exit_code == 0, rec.output
        done = run("advance", *out, "--stage", stage)
        assert done.exit_code == 0, done.output
    return tmp, out


def _siblings(folder):
    for n in mf.PUBLISH_FILES[1:]:
        (folder / n).write_bytes(contents()[n])


def _recorded_report_hash(tmp):
    manifest = mf.read_committed(tmp / "panel/manifest.json")
    return manifest["stages"]["published"]["outputs"]["REPORT.md"]


def test_report_draft_publishes_in_the_no_staging_path(cli_run):
    tmp, out = _validated(cli_run)
    _siblings(tmp)
    body = contents()["REPORT.md"]
    draft = tmp / "REPORT.md.draft"
    draft.write_bytes(body)
    done = run("advance", *out, "--stage", "published", "--report-draft", str(draft))
    assert done.exit_code == 0, done.output
    assert (tmp / "REPORT.md").read_bytes() == body
    assert not draft.exists()  # the rename consumed the draft
    want = hashlib.sha256(body).hexdigest()
    assert _recorded_report_hash(tmp) == want == mf.sha256_file(tmp / "REPORT.md")


def test_report_draft_publishes_through_a_staging_directory(cli_run):
    tmp, out = _validated(cli_run, engine="panel")
    staging = tmp / "staging"
    staging.mkdir()
    _siblings(staging)
    (staging / "return-contract.yaml").write_text(
        "status: partial\ndegraded_components: [t2_floor_unmet]\n"
    )
    body = contents()["REPORT.md"]
    draft = staging / "REPORT.md.draft"
    draft.write_bytes(body)
    done = run(
        "advance", *out, "--stage", "published", "--publish-from", str(staging),
        "--report-draft", str(draft),
    )  # fmt: skip
    assert done.exit_code == 0, done.output
    assert (tmp / "REPORT.md").read_bytes() == body
    assert draft.exists()  # the staging path only reads the draft
    assert _recorded_report_hash(tmp) == hashlib.sha256(body).hexdigest()


@pytest.mark.parametrize(
    "case",
    [
        "empty", "missing", "symlink", "outside", "sibling-missing", "wrong-state",
        "audit-log-as-draft", "contract-as-draft", "manifest-as-draft",
    ],
)  # fmt: skip
def test_first_publication_rejections_create_no_report(cli_run, case):
    if case == "wrong-state":
        tmp, snap = cli_run
        run("init", *init_args(tmp, snap))
        out = ["--out", str(tmp)]
    else:
        tmp, out = _validated(cli_run)
    _siblings(tmp)
    draft = tmp / "REPORT.md.draft"
    body = contents()["REPORT.md"]
    if case == "empty":
        draft.write_bytes(b"  \n")
    elif case == "missing":
        pass
    elif case == "symlink":
        real = tmp / "real-draft.txt"
        real.write_bytes(body)
        draft.symlink_to(real)
    elif case == "outside":
        draft = tmp.parent / "elsewhere-REPORT.md.draft"
        draft.write_bytes(body)
    elif case == "sibling-missing":
        draft.write_bytes(body)
        (tmp / "audit.log").unlink()
    elif case in ("audit-log-as-draft", "contract-as-draft", "manifest-as-draft"):
        # A required file passed as the draft would be moved onto REPORT.md and lost.
        draft = {
            "audit-log-as-draft": tmp / "audit.log",
            "contract-as-draft": tmp / "return-contract.yaml",
            "manifest-as-draft": tmp / "panel/manifest.json",
        }[case]
        kept = draft.read_bytes()
    else:
        draft.write_bytes(body)
    res = run("advance", *out, "--stage", "published", "--report-draft", str(draft))
    assert res.exit_code == 1, res.output
    assert not (tmp / "REPORT.md").exists()
    if case.endswith("-as-draft"):
        assert draft.read_bytes() == kept  # the required file is still in place
    if case in ("sibling-missing", "wrong-state", "outside"):
        assert draft.exists()  # nothing was moved
    state = mf.load(tmp / "panel/manifest.json")["state"]
    assert state != "published"


def test_replay_of_the_same_draft_is_a_noop_and_a_different_one_conflicts(cli_run):
    tmp, out = _validated(cli_run)
    _siblings(tmp)
    body = contents()["REPORT.md"]
    draft = tmp / "REPORT.md.draft"
    draft.write_bytes(body)
    assert (
        run(
            "advance", *out, "--stage", "published", "--report-draft", str(draft)
        ).exit_code
        == 0
    )
    before = _recorded_report_hash(tmp)
    draft.write_bytes(body)  # the first publication consumed it: write it again
    again = run("advance", *out, "--stage", "published", "--report-draft", str(draft))
    assert again.exit_code == 0, again.output
    assert json.loads(again.output)["result"] == "noop"
    draft.write_bytes(b"a different report\n")
    clash = run("advance", *out, "--stage", "published", "--report-draft", str(draft))
    assert clash.exit_code == 1 and "Conflict" in clash.output
    assert (tmp / "REPORT.md").read_bytes() == body  # the published file is kept
    assert _recorded_report_hash(tmp) == before


def test_report_draft_with_another_stage_is_a_usage_error(cli_run):
    tmp, snap = cli_run
    run("init", *init_args(tmp, snap))
    res = run(
        "advance", "--out", str(tmp), "--stage", "resolved", "--report-draft", "x"
    )
    assert res.exit_code == 2


def test_plain_advance_finishes_a_publish_whose_manifest_save_failed(cli_run):
    """After a failed save the draft is consumed; plain advance records the three files."""
    tmp, out = _validated(cli_run)
    _siblings(tmp)
    (tmp / "REPORT.md").write_bytes(contents()["REPORT.md"])  # the rename happened
    done = run("advance", *out, "--stage", "published")
    assert done.exit_code == 0, done.output
    assert _recorded_report_hash(tmp) == mf.sha256_file(tmp / "REPORT.md")


@pytest.mark.parametrize("damage", ["not a manifest", "no invocation"])
def test_write_commands_refuse_an_invalid_manifest_and_leave_it(cli_run, damage):
    tmp, snap = cli_run
    assert run("init", *init_args(tmp, snap)).exit_code == 0
    path = tmp / "panel" / "manifest.json"
    if damage == "no invocation":
        data = json.loads(path.read_text())
        del data["invocation"]
        path.write_text(json.dumps(data))
    else:
        path.write_text('{"state": "frozen"}')
    before = path.read_bytes()
    calls = [
        ["advance", "--out", str(tmp), "--stage", "failed"],
        ["init", *init_args(tmp, snap)],
    ]
    for args in calls:
        out = run(*args)
        assert out.exit_code == 1 and "Invalid" in out.output, out.output
        assert isinstance(out.exception, SystemExit)
        assert path.read_bytes() == before
