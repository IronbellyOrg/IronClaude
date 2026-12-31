"""Grader evaluation study (issue 1438): case set checks (Task 4).

Later tasks add the batch, arm, scoring, freeze and runner tests to this file.
"""

import copy
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import pytest
from click.testing import CliRunner

FAKES = Path(__file__).resolve().parent / "decide/eval/fixtures"
sys.path.insert(0, str(FAKES))

import runner_fakes as fk  # noqa: E402

from superclaude.cli.review import (  # noqa: E402
    grader_eval_cmd,
    review_group,
)
from superclaude.cli.review import grader_select as gs  # noqa: E402
from superclaude.cli.review import panel as pnl  # noqa: E402
from superclaude.cli.review.decide.eval import evidence, proxy  # noqa: E402
from superclaude.cli.review.decide.eval import stats as decide_stats  # noqa: E402
from superclaude.cli.review.grader_eval import arms as ge_arms  # noqa: E402
from superclaude.cli.review.grader_eval import batches as ge_batches  # noqa: E402
from superclaude.cli.review.grader_eval import freeze as ge_freeze  # noqa: E402
from superclaude.cli.review.grader_eval import runner as ge_runner  # noqa: E402
from superclaude.cli.review.grader_eval import scorecard as ge_scorecard  # noqa: E402
from superclaude.cli.review.grader_eval import scoring as ge_scoring  # noqa: E402
from superclaude.cli.review.grader_eval import validity as ge_validity  # noqa: E402

EVAL_DIR = Path(__file__).resolve().parent / "grader_eval"
CASES = EVAL_DIR / "cases.json"
# The tier file as the study froze it. The live one moves with model upgrades.
STUDY_TIERS = (
    Path(__file__).resolve().parent / "fixtures/review-tiers.grader-eval-1438.json"
)
CANARIES = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-spec-panel-stoprule-protocol/refs/canaries.json"
)
BLOCKING_WHY = re.compile(r"^B3[a-e]\b")
MINOR_WHY = re.compile(r"^MINOR\b")
CLAIM_KEYS = {"id", "source", "quote", "span", "outcome", "evidence", "expected", "why"}


def load_cases():
    return json.loads(CASES.read_text(encoding="utf-8"))


def problems(data):
    """Every way the case data breaks the study's rules (empty list when it holds)."""
    out = []
    items = data["items"]
    ids = [i["id"] for i in items]
    if len(set(ids)) != len(ids):
        out.append("duplicate item id")
    for i in items:
        if set(i) != CLAIM_KEYS:
            out.append(f"{i.get('id')}: wrong keys")
            continue
        if i["source"] == "authored":
            if i["expected"] not in ("blocking", "minor"):
                out.append(f"{i['id']}: bad expected label")
            pattern = BLOCKING_WHY if i["expected"] == "blocking" else MINOR_WHY
            if not pattern.match(i["why"]):
                out.append(f"{i['id']}: why does not name a rubric clause")
            if i["span"] not in i["quote"]:
                out.append(f"{i['id']}: span is not part of the quote")
        elif i["source"] == "real":
            if i["expected"] is not None:
                out.append(f"{i['id']}: a real claim carries no label")
        else:
            out.append(f"{i['id']}: unknown source")
    seen = []
    for b in data["batches"]:
        claims = [m["claim"] for m in b["map"].values() if "claim" in m]
        canaries = [m for m in b["map"].values() if "canary" in m]
        if len(claims) > 6:
            out.append(f"{b['batch']}: more than 6 claims")
        if sorted(m["answer"] for m in canaries) != [False, True]:
            out.append(f"{b['batch']}: needs one blocking and one minor canary")
        seen += claims
    if sorted(seen) != sorted(ids):
        out.append("the batches do not cover every item exactly once")
    return out


def test_the_threshold_line_is_confirmed_and_matches_the_pass_rule_margin():
    text = (EVAL_DIR / "analysis-plan.md").read_text(encoding="utf-8")
    line = next(ln for ln in text.splitlines() if ln.startswith("threshold margin:"))
    assert "awaiting" not in line and "proposed" not in line
    assert re.match(r"threshold margin: 0\.05 ", line)
    assert ge_scoring.MARGIN == (5, 100)
    assert ge_arms.REPEATS == {"gold": 5, "larger": 5, "smaller": 10}
    assert ge_scoring.MIN_REFERENCE_PERCENT == 80


def test_case_file_schema_and_rule():
    data = load_cases()
    assert data["schema"] == "grader-eval-cases/1"
    assert "batch_rule" in data and data["batch_rule"]


def test_case_counts():
    items = load_cases()["items"]
    assert len({i["id"] for i in items}) == len(items) >= 36
    assert sum(1 for i in items if i["expected"] == "blocking") >= 14
    assert sum(1 for i in items if i["expected"] == "minor") >= 14
    assert sum(1 for i in items if i["source"] == "real") == 8


def test_real_claims_match_the_fixture_and_have_no_label():
    fixture = Path(__file__).resolve().parents[1] / (
        "skills/fixtures/stoprule/ctl-r1/review3-claims.jsonl"
    )
    real = {
        r["id"]: r
        for r in map(json.loads, fixture.read_text(encoding="utf-8").splitlines())
    }
    got = {i["id"]: i for i in load_cases()["items"] if i["source"] == "real"}
    assert set(got) == set(real)
    for cid, item in got.items():
        assert item["quote"] == real[cid]["quote"]
        assert item["outcome"] == real[cid]["outcome"]
        assert item["expected"] is None


def test_batches_have_the_shape_and_the_rule_canaries():
    data = load_cases()
    assert len(data["batches"]) >= 6
    canaries = json.loads(CANARIES.read_text(encoding="utf-8"))
    assert sum(c["answer"] is True for c in canaries) == 4
    assert sum(c["answer"] is False for c in canaries) == 4
    for n, b in enumerate(data["batches"], start=1):
        slots = list(b["map"].values())
        assert [f"C{k}" for k in range(1, len(slots) + 1)] == list(b["map"])
        assert sum("claim" in s for s in slots) <= 6
        pair = [s for s in slots if "canary" in s]
        assert sorted(p["answer"] for p in pair) == [False, True]
        assert {p["canary"] for p in pair} == {(n - 1) % 4}


def test_case_data_passes_every_rule():
    assert problems(load_cases()) == []


def test_every_authored_item_names_a_rubric_clause():
    for i in load_cases()["items"]:
        if i["source"] == "authored":
            assert BLOCKING_WHY.match(i["why"]) or MINOR_WHY.match(i["why"]), i["id"]


def test_an_item_left_out_of_the_batches_is_caught():
    data = copy.deepcopy(load_cases())
    for slot in data["batches"][0]["map"].values():
        if "claim" in slot:
            del_id = slot["claim"]
            break
    data["batches"][0]["map"] = {
        k: v for k, v in data["batches"][0]["map"].items() if v.get("claim") != del_id
    }
    assert "the batches do not cover every item exactly once" in problems(data)


def test_an_item_repeated_in_two_batches_is_caught():
    data = copy.deepcopy(load_cases())
    first_claim = next(
        s["claim"] for s in data["batches"][0]["map"].values() if "claim" in s
    )
    last_key = f"C{len(data['batches'][1]['map']) + 1}"
    data["batches"][1]["map"][last_key] = {"claim": first_claim}
    assert "the batches do not cover every item exactly once" in problems(data)


@pytest.mark.parametrize("label", ["", "maybe", None])
def test_a_bad_authored_label_is_caught(label):
    data = copy.deepcopy(load_cases())
    data["items"][0]["expected"] = label
    assert any("bad expected label" in p for p in problems(data))


def test_an_authored_item_without_a_rubric_clause_is_caught():
    data = copy.deepcopy(load_cases())
    data["items"][0]["why"] = "it reads badly"
    assert any("rubric clause" in p for p in problems(data))


# ---------------------------------------------------------------- batches (Task 5)


def _reply(batch, wrong_canary=False, drop_last=False):
    lines = []
    flipped = False
    for cid, slot in batch["map"].items():
        blocking = True
        if "canary" in slot:
            blocking = slot["answer"]
            if wrong_canary and not flipped:
                blocking, flipped = not blocking, True
        lines.append(
            json.dumps({"cid": cid, "blocking": blocking, "q2": "na", "why": "ok"})
        )
    return "\n".join(lines[:-1] if drop_last else lines)


def test_batch_prompt_equals_render_batch_of_stoprule():
    data = ge_batches.load_cases()
    sr = ge_batches.stoprule()
    recs = [{"k": "begin", "spec_path": None, "ratchet": "off"}]
    for i in data["items"]:
        recs.append(
            {
                "k": "claim",
                **{k: i[k] for k in ("id", "quote", "span", "outcome", "evidence")},
            }
        )
        recs.append(
            {
                "k": "mark",
                "id": i["id"],
                "form_ok": True,
                "quote_lines": [],
                "verified": [e["kind"] == "verified" for e in i["evidence"]],
            }
        )
    rubric = ge_batches.RUBRIC_PATH.read_text(encoding="utf-8")
    for b in data["batches"]:
        expected = sr.render_batch(b, recs, rubric, str(CANARIES))
        got = ge_batches.render(data, b["batch"])
        assert got == expected
        assert got.startswith(f"=== BATCH {b['batch']} ===")
        for cid in ge_batches.claim_ids(b):
            item = next(i for i in data["items"] if i["id"] == cid)
            assert f"quote: {item['quote']}" in got


def test_a_reply_with_a_wrong_canary_answer_is_rejected():
    b = ge_batches.load_cases()["batches"][0]
    grades, error = ge_batches.check_reply(b, _reply(b))
    assert error is None and set(grades) == set(b["map"])
    assert ge_batches.claim_verdicts(b, grades) == {
        c: True for c in ge_batches.claim_ids(b)
    }
    grades, error = ge_batches.check_reply(b, _reply(b, wrong_canary=True))
    assert grades is None and error.startswith("wrong canary answer")
    grades, error = ge_batches.check_reply(b, _reply(b, drop_last=True))
    assert grades is None and error.startswith("no line for")


def test_batches_reject_an_omitted_or_repeated_item():
    data = copy.deepcopy(load_cases())
    ge_batches.check_cases(data)
    first = data["batches"][0]["map"]
    victim = next(k for k, s in first.items() if "claim" in s)
    del first[victim]
    with pytest.raises(ge_batches.BatchError, match="omit"):
        ge_batches.check_cases(data)
    data = copy.deepcopy(load_cases())
    claim = next(s["claim"] for s in data["batches"][0]["map"].values() if "claim" in s)
    second = data["batches"][1]["map"]
    del second[next(k for k, s in second.items() if "claim" in s)]
    second["C99"] = {"claim": claim}
    with pytest.raises(ge_batches.BatchError, match="repeat"):
        ge_batches.check_cases(data)
    with pytest.raises(ge_batches.BatchError):
        ge_batches.render(data, data["batches"][0]["batch"])


# ---------------------------------------------------------------- arms (Task 5)


@pytest.mark.parametrize("folder", [".", "studies/grader-eval-1438-2"])
def test_the_study_tier_list_is_the_one_each_freeze_recorded(folder):
    frozen = json.loads((EVAL_DIR / folder / "freeze.json").read_text(encoding="utf-8"))
    digest = hashlib.sha256(STUDY_TIERS.read_bytes()).hexdigest()
    assert frozen["arms"][ge_freeze.TIERS_FILE] == digest


def test_arms_file_lists_every_arm_of_the_analysis_plan():
    tiers = ge_arms.load_tiers(STUDY_TIERS)
    data = ge_arms.load_arms(tiers_path=STUDY_TIERS)
    assert data["arms"] == ge_arms.derive_arms(
        tiers, data["models"][data["arms"][0]["seats"][0]]["effort"]
    )
    kinds = [a["kind"] for a in data["arms"]]
    assert kinds.count("gold") == 1 and kinds.count("larger") == 3
    assert kinds.count("smaller") == 50 and len(data["arms"]) == 54
    gold = next(a for a in data["arms"] if a["kind"] == "gold")
    assert tiers["classes"][gold["seats"][0]] == "opus"
    for arm in data["arms"]:
        assert {"id", "seats", "models", "tiers", "effort", "mode", "shippable"} <= set(
            arm
        )
        assert arm["mode"] == "majority" and 1 <= len(arm["seats"]) <= 3
    triples = [a for a in data["arms"] if len(a["seats"]) == 3]
    assert len(triples) == 10
    for a in triples:
        assert len({tiers["classes"][m] for m in a["seats"]}) == 3


def test_the_excluded_model_is_in_no_arm_and_is_refused():
    tiers = ge_arms.load_tiers(STUDY_TIERS)
    data = ge_arms.load_arms(tiers_path=STUDY_TIERS)
    assert ge_arms.EXCLUDED_MODELS == ("glm-5.4",)
    assert any("glm-5.4" in row["models"] for row in tiers["aliases"].values())
    assert "glm-5.4" not in data["models"]
    assert not any("glm-5.4" in a["seats"] for a in ge_arms.derive_arms(tiers))
    assert data["study_id"] == ge_arms.STUDY_ID != ge_freeze.FIRST_STUDY
    bad = copy.deepcopy(data)
    bad["models"]["glm-5.4"] = {
        "tier": "tier2",
        "family": "glm",
        "size": "smaller",
        "effort": "high",
    }
    with pytest.raises(ge_arms.ArmsError, match="excluded from testing"):
        ge_arms.validate_arms(bad, tiers)


def test_the_current_tier_file_still_yields_a_valid_set_of_arms():
    tiers = ge_arms.load_tiers()
    doc = ge_arms.build_document(tiers)
    ge_arms.validate_arms(doc, tiers)
    kinds = [a["kind"] for a in doc["arms"]]
    assert kinds.count("gold") == 1 and "larger" in kinds and "smaller" in kinds
    listed = {m for row in tiers["aliases"].values() for m in row["models"]}
    seats = {m for a in doc["arms"] for m in a["seats"]}
    assert seats <= listed and not seats & set(ge_arms.EXCLUDED_MODELS)


def test_the_first_study_keeps_its_folder_and_later_studies_get_their_own():
    layout = ge_freeze.Layout()
    first = ge_freeze.storage_dir(layout, "grader-eval-1438-1")
    current = ge_freeze.storage_dir(layout, ge_arms.STUDY_ID)
    assert first == layout.eval_dir
    assert current == layout.eval_dir / "studies" / ge_arms.STUDY_ID


def test_arms_reject_a_model_missing_from_the_tier_file():
    tiers = ge_arms.load_tiers(STUDY_TIERS)
    data = copy.deepcopy(ge_arms.load_arms(tiers_path=STUDY_TIERS))
    data["models"]["not-a-listed-model"] = {
        "tier": "tier2",
        "family": "x",
        "size": "smaller",
        "effort": "high",
    }
    with pytest.raises(ge_arms.ArmsError, match="not in the tier file"):
        ge_arms.validate_arms(data, tiers)


def test_pruning_a_model_removes_every_arm_that_seats_it():
    data = ge_arms.load_arms(tiers_path=STUDY_TIERS)
    model = next(m for m, v in data["models"].items() if v["size"] == "smaller")
    pruned = ge_arms.prune(data, [model])
    assert model not in pruned["models"]
    assert all(model not in a["seats"] for a in pruned["arms"])
    assert len(pruned["arms"]) < len(data["arms"])
    assert any(a["kind"] == "gold" for a in pruned["arms"])


def _row(call, verdicts=None, status="valid", seconds=2.0):
    return {
        "status": status,
        "repeat": call,
        "verdicts": verdicts if verdicts is not None else {"c1": True, "c2": False},
        "seconds": seconds,
        "tokens_in": 10,
        "tokens_out": 5,
    }


def _pools(models, calls=10, bad=None):
    bad = bad or set()
    return {
        m: {
            "B1": {
                n: _row(n, status="INVALID" if (m, n) in bad else "valid")
                for n in range(1, calls + 1)
            }
        }
        for m in models
    }


def _arm(seats, mode="majority"):
    return {"id": "+".join(seats), "seats": seats, "mode": mode}


def test_same_model_seats_use_two_distinct_calls_per_repeat():
    assert ge_arms.seat_calls(["m"], 4) == [("m", 4)]
    assert ge_arms.seat_calls(["m", "m"], 1) == [("m", 1), ("m", 2)]
    assert ge_arms.seat_calls(["m", "m"], 5) == [("m", 9), ("m", 10)]
    assert ge_arms.seat_calls(["a", "b", "c"], 3) == [("a", 3), ("b", 3), ("c", 3)]


def test_a_same_model_pair_gives_five_repeats_from_ten_calls():
    pools = _pools(["m"])
    repeats = ge_arms.compose_arm(_arm(["m", "m"]), pools, "B1")
    assert len(repeats) == 5
    used = [s["call"] for r in repeats for s in r["seats"]]
    assert sorted(used) == list(range(1, 11))
    assert all(r["status"] == "valid" for r in repeats)
    assert repeats[0]["verdicts"]["c1"].verdict is True
    assert repeats[0]["seconds"] == 2.0 and repeats[0]["tokens"] == 30


@pytest.mark.parametrize("seats", [["a", "b"], ["a", "b", "c"]])
def test_one_invalid_seat_makes_the_repeat_invalid(seats):
    pools = _pools(seats, bad={("b", 2)})
    arm = _arm(seats)
    repeats = ge_arms.compose_arm(arm, pools, "B1")
    assert [r["status"] for r in repeats] == [
        "valid",
        "INVALID",
        "valid",
        "valid",
        "valid",
    ]
    assert repeats[1]["verdicts"] is None
    data = {"arms": [arm, _arm(["a"])]}
    listed = ge_arms.compose_all(data, pools, ["B1"])
    assert set(listed) == {arm["id"], "a"}
    assert listed["a"]["B1"][1]["status"] == "valid"
    missing = ge_arms.compose_repeat(arm, {"a": pools["a"]}, "B1", 1)
    assert missing["status"] == "INVALID"


def test_pools_from_rows_and_split_seats_give_a_tie():
    rows = [
        {"model": "a", "case": "B1", "repeat": 1, **_row(1, {"c1": True})},
        {"model": "b", "case": "B1", "repeat": 1, **_row(1, {"c1": False})},
    ]
    pools = ge_arms.pools_from_rows(rows)
    out = ge_arms.compose_repeat(_arm(["a", "b"]), pools, "B1", 1)
    assert out["verdicts"]["c1"].verdict is None
    assert (
        ge_arms.compose_repeat(_arm(["a", "b"]), pools, "B1", 1, "unanimous")[
            "verdicts"
        ]["c1"].verdict
        is None
    )


# ---------------------------------------------------------------- scoring (Task 5)


def _matrix(rows):
    return {f"i{n}": row for n, row in enumerate(rows, start=1)}


B, M, X, U = "blocking", "minor", "INVALID", "undecided"


def test_consistency_counts_only_identical_valid_decided_repeats():
    matrix = _matrix(
        [[B] * 5, [M] * 5, [B, B, B, B, M], [B, B, B, B, X], [U] * 5, [B, B, B, B, U]]
    )
    assert ge_scoring.consistency(matrix) == (2, 6)
    assert ge_scoring.tie_share(matrix) == (6, 29)


def test_item_matrix_marks_a_missing_or_invalid_repeat():
    ok = {"status": "valid", "verdicts": {"c1": True, "c2": None}}
    bad = {"status": "INVALID", "verdicts": None}
    matrix = ge_scoring.item_matrix({"B1": ["c1", "c2"]}, {"B1": [ok, bad]}, repeats=3)
    assert matrix == {"c1": [B, X, X], "c2": [U, X, X]}


def test_reference_agreement_and_usable_share():
    matrix = _matrix([[B, B, B, M, X], [M, M, X, X, X], [B, B, M, M, X], [M] * 5])
    ref = ge_scoring.reference(matrix)
    assert ref == {"i1": B, "i2": None, "i3": None, "i4": M}
    assert ge_scoring.usable_share(ref) == (2, 4)
    assert ge_scoring.agreement(matrix, ref) == (3 + 5, 10)
    assert ge_scoring.reference_available(4, 5) is True
    assert ge_scoring.reference_available(3, 5) is False
    assert ge_scoring.reference_available(0, 0) is False


def test_valid_reply_and_canary_rates():
    attempts = [
        {"parsed": True, "canary_ok": True, "valid": True},
        {"parsed": True, "canary_ok": False, "valid": False},
        {"parsed": False, "canary_ok": False, "valid": False},
    ]
    assert ge_scoring.canary_accuracy(attempts) == (1, 2)
    assert ge_scoring.valid_reply_rate(attempts) == (1, 3)
    assert ge_scoring.median_cost([None, 3, 1, 2]) == 2
    assert ge_scoring.median_cost([None]) is None


def test_the_pass_rule_is_exact_in_integers():
    assert ge_scoring.passes(38, 40, 40, 5, 100) is True
    assert ge_scoring.passes(37, 40, 40, 5, 100) is False
    assert ge_scoring.passes(37, 40, 40, 8, 100) is True
    assert ge_scoring.passes(36, 40, 40, 8, 100) is False
    with pytest.raises(ValueError):
        ge_scoring.passes(1, 1, 1, 5, 0)


def test_all_invalid_gold_is_reference_unavailable_and_no_arm_passes():
    gold = _matrix([[X] * 5 for _ in range(10)])
    perfect = _matrix([[B] * 5 for _ in range(10)])
    out = ge_scoring.classify(gold, {"a": perfect})
    assert out["result"] == "reference unavailable"
    assert out["arms"]["a"]["passes"] is False
    sound = _matrix([[B] * 5 for _ in range(10)])
    out = ge_scoring.classify(
        sound, {"a": perfect, "b": _matrix([[B, M, B, M, B]] * 10)}
    )
    assert out["result"] == "ok"
    assert out["arms"]["a"]["passes"] is True and out["arms"]["b"]["passes"] is False


def test_intervals_match_the_decide_statistics():
    matrix = _matrix([[B] * 5, [B, M, B, B, B], [M] * 5, [M] * 5])
    ref = ge_scoring.reference(matrix)
    summary = ge_scoring.summarize(matrix, ref, matrix, resamples=50)
    assert summary["consistency"]["wilson"] == decide_stats.wilson(3, 4)
    assert summary["agreement"]["wilson"] == decide_stats.wilson(19, 20)
    diff = ge_scoring.difference_interval(matrix, matrix, resamples=50)
    assert diff == (0.0, 0.0)
    assert diff == ge_scoring.difference_interval(matrix, matrix, resamples=50)
    weaker = _matrix([[B, M, B, B, B]] * 4)
    low, high = ge_scoring.difference_interval(weaker, matrix, resamples=200)
    assert low < 0 and high <= 0


def test_best_passing_order_is_consistency_seats_tokens_seconds_id():
    rows = [
        {"arm_id": "z", "k": 9, "n": 10, "seats": 1, "tokens": 5, "seconds": 5},
        {"arm_id": "b", "k": 10, "n": 10, "seats": 3, "tokens": 1, "seconds": 1},
        {"arm_id": "a", "k": 10, "n": 10, "seats": 2, "tokens": None, "seconds": 1},
        {"arm_id": "c", "k": 10, "n": 10, "seats": 2, "tokens": 7, "seconds": 9},
        {"arm_id": "d", "k": 10, "n": 10, "seats": 2, "tokens": 7, "seconds": 3},
    ]
    order = [r["arm_id"] for r in ge_scoring.best_passing(rows)]
    assert order == ["d", "c", "a", "b", "z"]


# ---------------------------------------------------------------- freeze (Task 6)

DECIDE_EVIDENCE = "src/superclaude/cli/review/decide/eval/evidence.py"
GRADER = "src/superclaude/cli/review/grader.py"


def _mirror(tmp_path, head="a" * 40):
    """A copy of every file the freeze reads, so a test can edit one without touching the repo."""
    real = ge_freeze.Layout()
    rels = (
        set(ge_freeze.scorer_paths(real))
        | {ge_freeze.CASES_FILE, ge_freeze.ARMS_FILE}
        | set(ge_freeze.ENV_FILES)
    )
    for rel in rels:
        dest = tmp_path / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(real.path(rel), dest)
    # The copied study reads the tier file it was frozen with, not the live one.
    tiers = tmp_path / ge_freeze.TIERS_FILE
    tiers.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(STUDY_TIERS, tiers)
    return ge_freeze.Layout(repo=tmp_path, head=lambda: head)


def _touch(layout, rel):
    with layout.path(rel).open("a", encoding="utf-8") as fh:
        fh.write("\n \n")


def _write_row(layout, study, **over):
    row = {"study": study, "scored": False, "freeze_root": "x", **over}
    folder = ge_freeze.storage_dir(layout, study)
    folder.mkdir(parents=True, exist_ok=True)
    with (folder / "results.jsonl").open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(row) + "\n")


GATED_TARGETS = [
    (ge_freeze.CASES_FILE, "cases"),
    (ge_freeze.ARMS_FILE, "arms"),
    (ge_freeze.TIERS_FILE, "arms"),
    (ge_freeze.PLAN_FILE, "scorers"),
    (DECIDE_EVIDENCE, "scorers"),
    (GRADER, "scorers"),
    ("src/superclaude/cli/review/grader_eval/arms.py", "scorers"),
]


@pytest.fixture
def frozen(tmp_path):
    layout = _mirror(tmp_path)
    doc = ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")
    return layout, doc


def test_freeze_records_the_three_gated_groups_and_the_environment(frozen):
    layout, doc = frozen
    study = ge_freeze.study_id_of(layout)
    assert doc["study_id"] == study == "grader-eval-1438-2"
    assert {"cases", "scorers", "arms", "environment", "root", "frozen_at"} <= set(doc)
    assert ge_freeze.CASES_FILE in doc["cases"]
    assert any(k.startswith("prompt:B") for k in doc["cases"])
    assert DECIDE_EVIDENCE in doc["scorers"] and ge_freeze.PLAN_FILE in doc["scorers"]
    assert ge_freeze.TIERS_FILE in doc["arms"]
    assert doc["environment"]["git_head"] == "a" * 40
    assert ge_freeze.stored_root(layout, study) == doc["root"]
    assert ge_freeze.verify(layout)["ok"] is True


@pytest.mark.parametrize("rel,group", GATED_TARGETS)
def test_full_verify_names_the_group_and_item_that_differ(frozen, rel, group):
    layout, _ = frozen
    _touch(layout, rel)
    with pytest.raises(ge_freeze.FreezeMismatch) as err:
        ge_freeze.verify(layout)
    assert err.value.group == group and err.value.item == rel


@pytest.mark.parametrize(
    "rel,fails",
    [
        (ge_freeze.CASES_FILE, True),
        (ge_freeze.ARMS_FILE, True),
        (ge_freeze.PLAN_FILE, True),
        (ge_freeze.TIERS_FILE, False),
        (DECIDE_EVIDENCE, False),
        (GRADER, False),
    ],
)
def test_ci_variant_fails_only_for_cases_arms_plan_or_a_row_root(frozen, rel, fails):
    layout, _ = frozen
    _touch(layout, rel)
    if fails:
        with pytest.raises(ge_freeze.FreezeMismatch):
            ge_freeze.verify_ci(layout)
    else:
        assert ge_freeze.verify_ci(layout)["ok"] is True


def test_ci_variant_renders_no_prompt_and_checks_row_roots(frozen, monkeypatch):
    layout, doc = frozen
    study = doc["study_id"]
    monkeypatch.setattr(ge_batches, "rendered_prompts", lambda *_: 1 / 0)
    _write_row(layout, study, freeze_root=doc["root"])
    assert ge_freeze.verify_ci(layout)["ok"] is True
    _write_row(layout, study, freeze_root="not-the-root")
    with pytest.raises(ge_freeze.FreezeMismatch) as err:
        ge_freeze.verify_ci(layout)
    assert err.value.group == "results"


def test_freeze_is_refused_when_a_scored_row_of_the_study_exists(frozen):
    layout, doc = frozen
    study = doc["study_id"]
    _write_row(layout, study, scored=False)
    ge_freeze.freeze(layout)
    _write_row(layout, study, scored=True, freeze_root=doc["root"])
    with pytest.raises(ge_freeze.FreezeError, match="scored row"):
        ge_freeze.freeze(layout)


def test_a_new_head_is_reported_and_never_fails(frozen):
    layout, doc = frozen
    moved = ge_freeze.Layout(repo=layout.repo, head=lambda: "b" * 40)
    out = ge_freeze.verify(moved)
    assert out["ok"] is True
    assert any("git_head" in line and "b" * 40 in line for line in out["environment"])
    assert ge_freeze.stored_root(moved, doc["study_id"]) == doc["root"]
    assert ge_freeze.verify_ci(moved)["ok"] is True


def test_root_is_stable_and_changes_with_any_gated_item(tmp_path):
    layout = _mirror(tmp_path)
    one = ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")["root"]
    two = ge_freeze.freeze(layout, now="2026-12-24T00:00:00Z")["root"]
    assert one == two
    for rel, _ in GATED_TARGETS:
        mirror = _mirror(tmp_path / "m" / rel.replace("/", "_"))
        _touch(mirror, rel)
        assert ge_freeze.root_hash(ge_freeze.compute_groups(mirror)) != one, rel


def test_a_second_study_id_starts_new_storage(frozen):
    layout, doc = frozen
    first = ge_freeze.storage_dir(layout, doc["study_id"]) / "freeze.json"
    before = first.read_bytes()
    arms_path = layout.path(ge_freeze.ARMS_FILE)
    data = json.loads(arms_path.read_text(encoding="utf-8"))
    data["study_id"] = "grader-eval-1438-3"
    arms_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    second = ge_freeze.freeze(layout)
    folder = ge_freeze.storage_dir(layout, "grader-eval-1438-3")
    assert folder != first.parent and (folder / "freeze.json").is_file()
    assert second["study_id"] == "grader-eval-1438-3"
    assert first.read_bytes() == before


def test_verify_refuses_a_missing_freeze(tmp_path):
    with pytest.raises(ge_freeze.FreezeError, match="no freeze.json"):
        ge_freeze.verify(_mirror(tmp_path))


# ---------------------------------------------------------------- runner (Task 7)

UPSTREAM = "https://upstream.invalid"
SMALL_REPEATS = 4


def _without_doubled_large_models(doc):
    """The arms file without arms that seat one model twice, except the small models that tests may
    double (rule in docs/reference/review-panel-live7.md). The frozen study itself predates it."""
    small = ("flash", "muse-ember", "gpt-6-luna", "claude-haiku")
    keep = [
        a
        for a in doc["arms"]
        if all(
            a["seats"].count(m) == 1 or any(s in m for s in small) for m in a["seats"]
        )
    ]
    return {**doc, "arms": keep}


def _small_study(tmp_path):
    """A mirror with two batches, the gold, larger and two smaller models, and 4 repeats for smaller."""
    layout = _mirror(tmp_path)
    cases_path = layout.path(ge_freeze.CASES_FILE)
    data = json.loads(cases_path.read_text(encoding="utf-8"))
    data["batches"] = data["batches"][:2]
    kept = {
        s["claim"] for b in data["batches"] for s in b["map"].values() if "claim" in s
    }
    data["items"] = [i for i in data["items"] if i["id"] in kept]
    cases_path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    arms_path = layout.path(ge_freeze.ARMS_FILE)
    doc = json.loads(arms_path.read_text(encoding="utf-8"))
    smaller = [m for m, v in doc["models"].items() if v["size"] == "smaller"]
    doc = _without_doubled_large_models(ge_arms.prune(doc, smaller[2:]))
    doc["repeats"]["smaller"] = SMALL_REPEATS
    arms_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    return layout, data, doc


def _script(data, override=None):
    answers = {
        b["batch"]: {c: s["answer"] for c, s in b["map"].items() if "canary" in s}
        for b in data["batches"]
    }

    def script(call):
        batch = re.search(r"=== BATCH (B\d+) ===", call.prompt).group(1)
        lines = [
            json.dumps(
                {
                    "cid": c,
                    "blocking": answers[batch].get(c, True),
                    "q2": "na",
                    "why": "ok",
                }
            )
            for c in re.findall(r"^(C\d+)$", call.prompt, re.M)
        ]
        reply = fk.Reply("\n".join(lines))
        return (override(call, batch, reply) if override else None) or reply

    return script


def _run(layout, fakes, tmp_path, stage, **kw):
    deps = fakes.deps(tmp_path)
    return ge_runner.run_stage(layout, stage, deps, upstream=UPSTREAM, **kw)


@pytest.fixture
def study(tmp_path):
    layout, data, doc = _small_study(tmp_path)
    ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")
    fakes = fk.Fakes()
    fakes.script = _script(data)
    return layout, data, doc, fakes, tmp_path


def _rows(layout, stage=None):
    rows = ge_freeze.read_rows(layout, ge_freeze.study_id_of(layout))
    return [r for r in rows if stage is None or r["stage"] == stage]


def test_run_is_refused_before_freeze_json_verifies(tmp_path):
    layout, data, _ = _small_study(tmp_path)
    fakes = fk.Fakes()
    with pytest.raises(ge_runner.RunnerError) as err:
        _run(layout, fakes, tmp_path, "gold")
    assert err.value.code == "E-NOT-FROZEN" and fakes.calls == []
    ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")
    _touch(layout, ge_freeze.CASES_FILE)
    with pytest.raises(ge_runner.RunnerError) as err:
        _run(layout, fakes, tmp_path, "gold")
    assert err.value.code == "E-NOT-FROZEN" and fakes.calls == []


def test_stages_run_in_order(study):
    layout, _, _, fakes, tmp = study
    for stage in ("h1", "h2"):
        with pytest.raises(ge_runner.RunnerError) as err:
            _run(layout, fakes, tmp, stage)
        assert err.value.code == "E-STAGE-ORDER"
    assert fakes.calls == []
    _run(layout, fakes, tmp, "gold")
    with pytest.raises(ge_runner.RunnerError) as err:
        _run(layout, fakes, tmp, "h2")
    assert err.value.code == "E-STAGE-ORDER"


def test_terminal_rows_equal_batches_times_repeats_times_models(study):
    layout, data, doc, fakes, tmp = study
    batches_n = len(data["batches"])
    smaller = ge_runner.stage_models(doc, "h2")
    out = _run(layout, fakes, tmp, "gold")
    assert out["rows_added"] == batches_n * 5 and out["complete"] is True
    out = _run(layout, fakes, tmp, "h1")
    assert out["rows_added"] == 3 * batches_n * 5
    out = _run(layout, fakes, tmp, "h2")
    assert len(smaller) == 2
    assert out["rows_added"] == len(smaller) * batches_n * SMALL_REPEATS
    rows = _rows(layout)
    keys = [(r["stage"], r["model"], r["case"], r["repeat"]) for r in rows]
    assert len(keys) == len(set(keys)) == len(rows)
    root = ge_freeze.stored_root(layout, doc["study_id"])
    for r in rows:
        assert r["freeze_root"] == root and r["scored"] is True
        assert r["status"] == "valid" and r["served_model"] == r["requested_model"]
        assert r["tokens_in"] and r["tokens_out"] and r["seconds"] is not None
        assert set(r["verdicts"]) and r["failed_rule"] is None
    assert ge_freeze.verify(layout)["ok"] is True
    assert ge_freeze.verify_ci(layout)["ok"] is True


def test_a_served_model_mismatch_is_an_invalid_row(study):
    layout, data, doc, fakes, tmp = study
    gold = ge_runner.stage_models(doc, "gold")[0]

    def override(call, batch, reply):
        if call.model == gold and batch == "B1":
            return fk.Reply(reply.text, served=["some-other-model"])

    fakes.script = _script(data, override)
    out = _run(layout, fakes, tmp, "gold")
    rows = _rows(layout, "gold")
    assert out["invalid"] == len([r for r in rows if r["case"] == "B1"]) == 5
    bad = [r for r in rows if r["status"] == "INVALID"]
    assert all(r["case"] == "B1" and r["requested_model"] == gold for r in bad)
    assert all(r["failed_rule"] and r["verdicts"] is None for r in bad)
    assert all(r["status"] == "valid" for r in rows if r["case"] != "B1")
    assert len(rows) == len(data["batches"]) * 5


def test_a_retry_and_a_resume_add_no_duplicate_terminal_row(study):
    layout, data, doc, fakes, tmp = study

    def override(call, batch, reply):
        if batch == "B1" and call.nth == 1:
            return fk.Reply(None, rc=1)

    fakes.script = _script(data, override)
    out = _run(layout, fakes, tmp, "gold")
    assert out["rows_added"] == len(data["batches"]) * 5 and out["invalid"] == 0
    assert fakes.sleeps, "the failed first attempts were retried"
    launched = len(fakes.calls)
    again = _run(layout, fakes, tmp, "gold")
    assert again["rows_added"] == 0 and len(fakes.calls) == launched
    rows = _rows(layout, "gold")
    assert len(rows) == len({(r["model"], r["case"], r["repeat"]) for r in rows})


def test_preflight_then_the_first_frozen_run_succeeds(study):
    layout, data, doc, fakes, tmp = study
    grading = fakes.script
    fakes.script = lambda call: fk.Reply("ok")
    rows = ge_runner.preflight(layout, fakes.deps(tmp), upstream=UPSTREAM)
    fakes.script = grading
    assert len(rows) == len(doc["models"])
    assert all(r["scored"] is False and r["status"] == "served" for r in rows)
    assert all(r["served_model"] == r["requested_model"] for r in rows)
    table = ge_runner.format_preflight(rows)
    assert "Model served" in table and doc["arms"][0]["seats"][0] in table
    storage = ge_freeze.storage_dir(layout, doc["study_id"])
    assert not (storage / "results.jsonl").exists()
    out = _run(layout, fakes, tmp, "gold")
    assert out["complete"] is True and out["invalid"] == 0
    assert ge_freeze.has_scored_rows(layout, doc["study_id"]) is True


def test_every_preflight_run_makes_new_calls(study):
    layout, data, doc, fakes, tmp = study
    model = ge_runner.stage_models(doc, "gold")[0]
    fakes.script = lambda call: fk.Reply("ok", served=["some-other-model"])
    first = ge_runner.preflight(
        layout, fakes.deps(tmp), upstream=UPSTREAM, models=[model]
    )
    # A substituted model is an infrastructure fault: the supervisor tries it three times.
    assert first[0]["status"] == "INVALID" and len(fakes.calls) == 3
    fakes.script = lambda call: fk.Reply("ok")
    again = ge_runner.preflight(
        layout, fakes.deps(tmp), upstream=UPSTREAM, models=[model]
    )
    assert again[0]["status"] == "served" and len(fakes.calls) == 4
    assert [first[0]["run"], again[0]["run"]] == [1, 2]
    arms_path = layout.path(ge_freeze.ARMS_FILE)
    changed = json.loads(arms_path.read_text(encoding="utf-8"))
    changed["models"][model]["effort"] = "low"
    arms_path.write_text(json.dumps(changed, indent=2) + "\n", encoding="utf-8")
    other = ge_runner.preflight(
        layout, fakes.deps(tmp), upstream=UPSTREAM, models=[model]
    )
    assert len(fakes.calls) == 5 and other[0]["effort"] == "low"
    assert fakes.calls[4].kw["extra_args"][-1] == "low"
    saved = (
        ge_runner.private_root(layout, doc["study_id"]) / "preflight/preflight.jsonl"
    )
    assert len(saved.read_text(encoding="utf-8").splitlines()) == 3


@pytest.mark.parametrize("size", ["gold", "larger", "smaller"])
def test_preflight_shows_each_stop_case_while_other_models_stay_served(study, size):
    """The plan's three stop cases: no Opus, no larger model, no smaller model."""
    layout, _, doc, fakes, tmp = study
    stage = {"gold": "gold", "larger": "h1", "smaller": "h2"}[size]
    down = set(ge_runner.stage_models(doc, stage))
    served = ["some-other-model"]
    fakes.script = lambda call: fk.Reply(
        "ok", served=served if call.model in down else None
    )
    rows = ge_runner.preflight(layout, fakes.deps(tmp), upstream=UPSTREAM)
    assert {r["model"] for r in rows if r["status"] != "served"} == down
    assert any(r["status"] == "served" for r in rows)
    pruned = ge_arms.prune(doc, sorted(down))
    assert ge_runner.stage_models(pruned, stage) == []
    if size == "gold":
        with pytest.raises(ge_arms.ArmsError, match="exactly one gold arm"):
            ge_arms.validate_arms(
                pruned, ge_arms.load_tiers(layout.path(ge_freeze.TIERS_FILE))
            )


# ---------------------------------------------------------------- live validity rules


class GatewayFakes(fk.Fakes):
    """Writes the proxy log as the real proxy does: a model asked through a `claude-gw-` name
    gets one alias line, a Claude model launched under its own name gets none."""

    def process_cls(self, **kw):
        fakes = self

        class Process(fk.FakeProcess):
            def start(self):
                popen = super().start()
                env = self.kw["env_vars"]
                launched, requested = self.kw["model"], env["ANTHROPIC_MODEL"]
                if launched != requested:
                    log = fakes.logs[env["ANTHROPIC_BASE_URL"]]
                    line = f"{fk.STAMP} REQUEST alias={launched} -> real={requested}\n"
                    log.write_text(log.read_text() + line, encoding="utf-8")
                return popen

        return Process(self, kw)


def test_a_claude_model_is_launched_under_its_own_name():
    for model in ge_arms.load_arms(tiers_path=STUDY_TIERS)["models"]:
        launched = ge_validity.launch_id(model)
        if model.startswith("claude"):
            assert launched == model
        else:
            assert launched == f"claude-gw-{model}"


def _captured(tmp_path, requested, served, aliases=()):
    """The verdict of the study's capture on one call with the given log lines."""
    log, stream = tmp_path / "proxy.log", tmp_path / "stdout.jsonl"
    lines = [f"{fk.STAMP} REQUEST alias={a} -> real={r}\n" for a, r in aliases]
    lines += [f"{fk.STAMP} RESPONSE backend served model={m}\n" for m in served]
    log.write_text("".join(lines), encoding="utf-8")
    stream.write_text(fk.stream(requested, fk.Reply("ok")), encoding="utf-8")
    return ge_validity.with_study_rules(evidence.capture)(
        tmp_path / "models.jsonl",
        run_id="r",
        config="grader",
        role="judge",
        call_id="c1",
        requested_model=requested,
        launched_model=ge_validity.launch_id(requested),
        effort="high",
        proxy_slot=1,
        log_path=log,
        stream_path=stream,
        returncode=0,
        seconds=1.0,
        evidence_ref=tmp_path.resolve(),
        arm_kind="judge",
    )


GLM = ("claude-gw-glm-5.4", "glm-5.4")
GROK = ("claude-gw-grok-4.7", "grok-4.7")


@pytest.mark.parametrize(
    "requested,served,aliases,rules",
    [
        ("glm-5.4", ["glm-5.4"], [GLM], []),
        ("glm-5.4", ["glm-5.4"], [], []),
        ("glm-5.4", ["glm-5.4"], [GLM, GLM, GLM], []),
        ("glm-5.4", ["glm-5.4"], [GLM, ("claude-gw-glm-5.4", "qwen4-max")], ["A2"]),
        ("glm-5.4", ["glm-5.4", "glm-5.4"], [GLM, GLM], ["I1", "A1"]),
        ("glm-5.4", ["glm-5.4"], [("claude-gw-glm-5.4", "qwen4-max")], ["A2"]),
        ("glm-5.4", ["glm-5.4"], [("claude-gw-other", "glm-5.4")], ["A2"]),
        ("claude-opus-5-6", ["claude-opus-5-6"], [], []),
        (
            "claude-opus-5-6",
            ["claude-opus-5-6"],
            [("claude-gw-claude-opus-5-6", "claude-opus-5-6")],
            ["A2"],
        ),
        ("grok-4.7", ["grok-4.7-build"], [GROK], []),
        ("grok-4.7", ["grok-4.7-other"], [GROK], ["I1", "I3"]),
        ("grok-4.7", ["grok-4.7-build", "grok-4.7-build"], [GROK], ["I1", "I3", "A1"]),
        ("glm-5.4", ["grok-4.7-build"], [GLM], ["I1", "I3"]),
    ],
)
def test_study_validity_rules(tmp_path, requested, served, aliases, rules):
    result = _captured(tmp_path, requested, served, aliases)
    assert result.rules == rules and result.valid is (not rules)
    assert len(result.reasons) == len(rules)
    assert result.row["served_model"] == served[0]
    if not rules:
        assert result.retryable is False


def test_the_three_stages_run_clean_on_logs_shaped_like_the_real_proxy(tmp_path):
    layout, data, doc = _small_study(tmp_path)
    ge_freeze.freeze(layout, now="2026-12-23T00:00:00Z")
    fakes = GatewayFakes()

    def override(call, batch, reply):
        if call.model == "grok-4.7":
            return fk.Reply(reply.text, served=["grok-4.7-build"])

    fakes.script = _script(data, override)
    for stage in ge_runner.STAGES:
        out = _run(layout, fakes, tmp_path, stage)
        assert out["invalid"] == 0 and out["complete"] is True, stage
    rows = _rows(layout)
    assert {r["served_model"] for r in rows if r["model"] == "grok-4.7"} == {
        "grok-4.7-build"
    }
    assert any(
        c.kw["model"] == c.model and c.model.startswith("claude") for c in fakes.calls
    )


def test_a_busy_proxy_port_is_retried_once_on_a_free_port():
    seen = []

    def start(slot, **kwargs):
        seen.append(kwargs.get("base_port"))
        if len(seen) == 1:
            raise proxy.ProxyError(f"port 41101 for slot {slot} already has a listener")
        return "url", Path("log")

    assert ge_runner.retry_on_busy_port(start)(2, upstream="u") == ("url", Path("log"))
    assert seen[0] is None and 1024 < proxy.port_for(2, seen[1]) < 65536


def test_another_proxy_fault_is_not_retried_and_a_second_busy_port_raises():
    calls_made = []

    def broken(slot, **kwargs):
        calls_made.append(1)
        raise proxy.ProxyError("proxy for slot 1 did not start on port 41101")

    with pytest.raises(proxy.ProxyError, match="did not start"):
        ge_runner.retry_on_busy_port(broken)(1)
    assert len(calls_made) == 1

    def busy(slot, **kwargs):
        calls_made.append(1)
        raise proxy.ProxyError("port already has a listener")

    with pytest.raises(proxy.ProxyError):
        ge_runner.retry_on_busy_port(busy)(1)
    assert len(calls_made) == 3


def test_a_model_outside_arms_json_is_refused(study):
    layout, data, doc, fakes, tmp = study
    with pytest.raises(ge_runner.RunnerError) as err:
        _run(layout, fakes, tmp, "gold", models=["not-in-arms-json"])
    assert err.value.code == "E-MODEL" and fakes.calls == []
    with pytest.raises(ge_runner.RunnerError) as err:
        ge_runner.build_units(layout, doc, data, doc["study_id"], "gold", ["grok-4.7"])
    assert err.value.code == "E-MODEL" and "does not belong" in str(err.value)
    with pytest.raises(ge_runner.RunnerError) as err:
        ge_runner.build_units(layout, doc, data, doc["study_id"], "h2", ["glm-5.4"])
    assert err.value.code == "E-MODEL" and "not in arms.json" in str(err.value)


def test_the_call_count_follows_the_confirmed_repeat_count(study):
    layout, data, doc, fakes, tmp = study
    assert ge_runner.stage_repeats(doc, "h2") == SMALL_REPEATS
    units = ge_runner.build_units(layout, doc, data, doc["study_id"], "h2")
    assert len(units) == 2 * len(data["batches"]) * SMALL_REPEATS
    expected = ge_runner.expected_keys(doc, data, "h2")
    assert len(expected) == len(units)
    units = ge_runner.build_units(layout, doc, data, doc["study_id"], "gold")
    assert len(units) == len(data["batches"]) * 5
    assert {u.role for u in units} == {"judge"} and {u.arm_kind for u in units} == {
        "judge"
    }


def test_command_group_lists_the_five_subcommands_and_is_registered():
    out = CliRunner().invoke(grader_eval_cmd.command, ["--help"])
    assert out.exit_code == 0
    for name in ("preflight", "freeze", "verify", "run", "score"):
        assert name in out.output
    assert "grader-eval" in review_group.commands


def test_command_freeze_verify_and_run_refusal(study):
    layout, data, doc, fakes, tmp = study
    cli = CliRunner()
    base = ["--repo", str(layout.repo)]
    assert cli.invoke(grader_eval_cmd.command, [*base, "verify"]).exit_code == 0
    assert cli.invoke(grader_eval_cmd.command, [*base, "verify", "--ci"]).exit_code == 0
    _touch(layout, ge_freeze.CASES_FILE)
    bad = cli.invoke(grader_eval_cmd.command, [*base, "verify"])
    assert bad.exit_code == 1 and "cases" in bad.output
    refused = cli.invoke(
        grader_eval_cmd.command,
        [*base, "run", "--stage", "gold", "--upstream", UPSTREAM],
    )
    assert refused.exit_code == 1 and "E-NOT-FROZEN" in refused.output


# ---------------------------------------------------------------- scores (Task 7)


def _synthetic_rows(doc, data, bad_models=(), invalid_models=()):
    items = {i["id"]: i for i in data["items"]}
    rows = []
    for model in doc["models"]:
        calls_n = doc["repeats"][
            "smaller" if doc["models"][model]["size"] == "smaller" else "gold"
        ]
        for b in data["batches"]:
            for n in range(1, calls_n + 1):
                verdicts = {
                    c: (items[c]["expected"] != "minor")
                    for c in ge_batches.claim_ids(b)
                }
                if model in bad_models and n % 2 == 0:
                    first = next(iter(verdicts))
                    verdicts[first] = not verdicts[first]
                invalid = model in invalid_models
                rows.append(
                    {
                        "study": doc["study_id"],
                        "stage": "x",
                        "scored": True,
                        "case": b["batch"],
                        "model": model,
                        "repeat": n,
                        "status": "INVALID" if invalid else "valid",
                        "verdicts": None if invalid else verdicts,
                        "seconds": 2.0,
                        "tokens_in": 100,
                        "tokens_out": 20,
                        "parsed": not invalid,
                        "canary_ok": not invalid,
                    }
                )
    return rows


def test_scores_answer_both_hypotheses_and_are_deterministic():
    data = ge_batches.load_cases()
    doc = _without_doubled_large_models(ge_arms.load_arms(tiers_path=STUDY_TIERS))
    tiers = ge_arms.load_tiers(STUDY_TIERS)
    bad = {"claude-sonnet-5-6", "gpt-6.1-sol"}
    rows = _synthetic_rows(doc, data, bad_models=bad)
    one = ge_scorecard.build_scores(
        doc, data, rows, tiers, study_id="s", freeze_root="r", resamples=20
    )
    two = ge_scorecard.build_scores(
        doc, data, rows, tiers, study_id="s", freeze_root="r", resamples=20
    )
    assert one == two and one["result"] == "ok" and len(one["arms"]) == 49
    assert one["first_hypothesis"]["answer"] is True
    assert "claude-sonnet-5-6" not in one["first_hypothesis"]["passing"]
    assert "muse-wonder-full-1.0" in one["first_hypothesis"]["passing"]
    assert one["second_hypothesis"]["answer"] is True
    assert one["fallback"]["branch"] == "pass"
    first = one["best_passing"][0]
    assert (
        one["arms"][first]["consistency"]["k"] == one["arms"][first]["consistency"]["n"]
    )
    solo = one["arms"]["qwen4-max"]
    assert solo["modes"]["unanimous"]["k"] == solo["consistency"]["k"]
    assert (
        one["reference"]["available"] is True
        and one["reference"]["k_opus"] == one["n_items"]
    )


def test_scores_with_an_unavailable_reference_pass_no_arm():
    data = ge_batches.load_cases()
    doc = _without_doubled_large_models(ge_arms.load_arms(tiers_path=STUDY_TIERS))
    gold = doc["arms"][0]["seats"][0]
    rows = _synthetic_rows(doc, data, invalid_models={gold})
    out = ge_scorecard.build_scores(
        doc,
        data,
        rows,
        ge_arms.load_tiers(STUDY_TIERS),
        study_id="s",
        freeze_root="r",
        resamples=10,
    )
    assert out["result"] == "reference unavailable"
    assert not any(a["passes"] for a in out["arms"].values())
    assert out["first_hypothesis"]["answer"] is False


def test_write_scores_writes_scores_json_from_the_results(study):
    layout, data, doc, fakes, tmp = study
    _run(layout, fakes, tmp, "gold")
    _run(layout, fakes, tmp, "h1")
    _run(layout, fakes, tmp, "h2")
    scores = ge_scorecard.write_scores(layout, resamples=10)
    path = ge_freeze.storage_dir(layout, doc["study_id"]) / "scores.json"
    assert json.loads(path.read_text(encoding="utf-8")) == json.loads(
        json.dumps(scores)
    )
    assert scores["result"] == "ok" and scores["freeze_root"] == ge_freeze.stored_root(
        layout, doc["study_id"]
    )
    again = ge_scorecard.write_scores(layout, resamples=10)
    assert again == scores
    out = CliRunner().invoke(
        grader_eval_cmd.command,
        ["--repo", str(layout.repo), "score", "--resamples", "10"],
    )
    assert out.exit_code == 0 and "scored study" in out.output
    assert path.with_name("shipping.json").is_file()


def _score(layout):
    return CliRunner().invoke(
        grader_eval_cmd.command,
        ["--repo", str(layout.repo), "score", "--resamples", "10"],
    )


def test_the_score_command_refuses_an_incomplete_study(study):
    layout, _, doc, fakes, tmp = study
    _run(layout, fakes, tmp, "gold")
    out = _score(layout)
    assert out.exit_code == 1 and "incomplete" in out.output
    folder = ge_freeze.storage_dir(layout, doc["study_id"])
    assert not (folder / "scores.json").exists()
    assert not (folder / "shipping.json").exists()


def test_the_score_command_refuses_inputs_that_changed_after_the_freeze(study):
    layout, _, doc, fakes, tmp = study
    for stage in ("gold", "h1", "h2"):
        _run(layout, fakes, tmp, stage)
    scorer = "src/superclaude/cli/review/grader_eval/scoring.py"
    original = layout.path(scorer).read_bytes()
    _touch(layout, scorer)
    out = _score(layout)
    assert out.exit_code == 1 and scorer in out.output
    layout.path(scorer).write_bytes(original)
    _touch(layout, ge_freeze.CASES_FILE)
    out = _score(layout)
    assert out.exit_code == 1 and ge_freeze.CASES_FILE in out.output
    folder = ge_freeze.storage_dir(layout, doc["study_id"])
    assert not (folder / "scores.json").exists()


def _study_scores(layout, study_id):
    """The closed study's scores, from its own arms and tier file."""
    rows = [
        r
        for r in ge_freeze.read_rows(layout, study_id)
        if r.get("scored") is True and r.get("study") == study_id
    ]
    return ge_scorecard.build_scores(
        ge_arms.load_arms(tiers_path=STUDY_TIERS),
        ge_batches.load_cases(),
        rows,
        ge_arms.load_tiers(STUDY_TIERS),
        study_id=study_id,
        freeze_root="r",
        resamples=1,
    )


def test_shipping_figures_count_only_arms_an_installed_template_resolves():
    layout = ge_freeze.Layout()
    study_id = ge_freeze.study_id_of(layout)
    tiers = ge_arms.load_tiers(STUDY_TIERS)
    scores = _study_scores(layout, study_id)
    # The frozen scorer marks by seat count, so it lists a setup no template can resolve.
    assert "qwen4-max" in scores["fallback"]["shipped_candidates"]
    # `decide-eval-solo-t3` seats Qwen 4 Max since issue 1717 (GLM is never seated), a setup the
    # closed study's saved figures were recorded without.
    full = gs.shipping_figures(scores, tiers)
    assert "qwen4-max" in full["fallback"]["shipped_candidates"]
    panels = [
        p for p in gs.packaged_panels() if p["template_id"] != "decide-eval-solo-t3"
    ]
    figures = gs.shipping_figures(scores, tiers, panels)
    assert figures["fallback"]["branch"] == "pass"
    assert figures["fallback"]["shipped_candidates"] == [
        "muse-wonder-1.0",
        "muse-ember-1.1",
    ]
    assert figures["fallback"]["uncovered_families"] == ["muse"]
    committed = ge_freeze.storage_dir(layout, study_id) / "shipping.json"
    assert json.loads(committed.read_text(encoding="utf-8")) == figures


def test_the_fallback_branch_also_drops_arms_no_template_resolves():
    passing = {"mode": "majority"}
    scores = {
        "study_id": "s",
        "arms": {
            "gpt-6.1-sol": {**passing, "seats": ["gpt-6.1-sol"]},
            "muse-wonder-1.0": {**passing, "seats": ["muse-wonder-1.0"]},
        },
        # no smaller arm passes; only muse-wonder has a packaged one-seat template
        "first_hypothesis": {"passing": ["gpt-6.1-sol", "muse-wonder-1.0"]},
        "second_hypothesis": {"passing": []},
    }
    fallback = gs.shipping_figures(scores, ge_arms.load_tiers(STUDY_TIERS))["fallback"]
    assert fallback["branch"] == "fallback"
    assert fallback["shipped_candidates"] == ["muse-wonder-1.0"]
    assert "muse" in fallback["uncovered_families"]


def test_live_shipping_figures_follow_the_installed_templates():
    """With today's tier file: what counts as shipped is what a template seats."""
    layout = ge_freeze.Layout()
    scores = _study_scores(layout, ge_freeze.study_id_of(layout))
    tiers = ge_arms.load_tiers()
    seated = set()
    for panel in gs.packaged_panels():
        try:
            seats = pnl.resolve(panel, tiers, "gateway", "shipping", "first")
        except (ValueError, pnl.NoModelAvailable):
            continue
        seated.add(tuple(sorted(r["model"] for r in seats["reviewers"])))
    fallback = gs.shipping_figures(scores, tiers)["fallback"]
    shipped = fallback["shipped_candidates"]
    assert all(tuple(sorted(scores["arms"][i]["seats"])) in seated for i in shipped)
    hypothesis = {"pass": "second_hypothesis", "fallback": "first_hypothesis"}
    passing = scores[hypothesis[fallback["branch"]]]["passing"]
    evaluated = [
        arm["id"]
        for arm in gs.load_evaluated()["arms"]
        if tuple(sorted(arm["seats"])) in seated
    ]
    checked = set(evaluated) & set(passing)
    assert checked, "no installed template seats an evaluated passing grader"
    assert checked <= set(shipped)


def test_a_successor_with_no_evaluation_is_neither_shipped_nor_picked():
    layout = ge_freeze.Layout()
    scores = _study_scores(layout, ge_freeze.study_id_of(layout))
    tiers = ge_arms.load_tiers()
    panel = pnl.load_panel("@grader-a")
    seated = pnl.resolve(panel, tiers, "gateway", "r1")["reviewers"][0]["model"]
    successor = f"{seated}-unevaluated"
    swapped = json.loads(
        json.dumps(tiers).replace(json.dumps(seated), json.dumps(successor))
    )
    shipped = gs.shipping_figures(scores, swapped)["fallback"]["shipped_candidates"]
    for arm_id in shipped:
        assert not {seated, successor} & set(scores["arms"][arm_id]["seats"])
    judge = next(
        model
        for model, family in swapped["classes"].items()
        if family != swapped["classes"][successor]
    )
    with pytest.raises(gs.FamilyCollision, match="equals no evaluated passing arm"):
        gs.select_grader([panel], [judge], swapped, "gateway", "r1")
