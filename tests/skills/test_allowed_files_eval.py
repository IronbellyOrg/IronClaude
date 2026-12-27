"""Tests for the allowed-files eval of the sc-issue-protocol skill (issue 1616).

`scripts/eval_allowed_files.py` freezes the eval inputs, scores replies against a gold
list, writes the report and applies the frozen rule. No test starts a model: every call
row is built here, and the work directory is a temporary one.
"""

import importlib.util
import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "src/superclaude/skills/sc-issue-protocol"
SCRIPT = SKILL / "scripts/eval_allowed_files.py"


def _load(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # a dataclass looks its module up here
    spec.loader.exec_module(module)
    return module


ev = _load(SCRIPT, "eval_allowed_files_under_test")

CASES = ["101", "102", "103", "104", "105"]
GOLD_ROWS = [
    ("src/a.py", "touched", "The change edits it."),
    ("plugins/a.py", "copy", "A mirror of src/a.py."),
    ("docs/a.md", "wording-pin-doc", "It quotes the sentence."),
]
HEADER = "| Path | Category | Reason |\n|---|---|---|\n"
RULE = {
    "min_models": 6,
    "min_cases": 5,
    "min_recall": 0.8,
    "min_recall_copy_pin": 0.8,
    "tie_cost_margin": 0.1,
}


def table(rows) -> str:
    return HEADER + "".join(f"| {p} | {c} | {r} |\n" for p, c, r in rows)


def gold_dict(cases=CASES) -> dict:
    return {
        c: [{"path": p, "category": k, "reason": r} for p, k, r in GOLD_ROWS]
        for c in cases
    }


def entries(rows) -> list[dict]:
    return [{"path": p, "category": c} for p, c, *_ in rows]


# --- scoring ---------------------------------------------------------------------------


def test_score_call_compares_exact_paths_and_counts_by_category():
    reply = [
        {"path": "src/a.py", "category": "touched"},
        {"path": "plugins/a.py", "category": "touched"},  # found, another category
        {"path": "docs/A.md", "category": "wording-pin-doc"},  # not the gold path
        {"path": "tests/t.py", "category": "wording-pin-test"},  # wrongly added
    ]
    score = ev.score_call(entries(GOLD_ROWS), reply)
    assert score["missed"]["wording-pin-doc"] == ["docs/a.md"]
    assert sum(len(v) for v in score["missed"].values()) == 1
    assert score["added"]["wording-pin-doc"] == ["docs/A.md"]
    assert score["added"]["wording-pin-test"] == ["tests/t.py"]
    assert sum(len(v) for v in score["added"].values()) == 2
    assert score["found_by_category"]["touched"] == 1
    assert score["found_by_category"]["copy"] == 1
    assert score["format_error"] is False


def test_a_found_file_given_another_category_is_counted_not_missed():
    reply = entries(GOLD_ROWS)
    reply[1] = {"path": "plugins/a.py", "category": "wording-pin-test"}
    score = ev.score_call(entries(GOLD_ROWS), reply)
    assert score["recategorised"] == 1
    assert all(not v for v in score["missed"].values())
    assert all(not v for v in score["added"].values())


def test_a_reply_that_does_not_parse_misses_every_gold_file():
    score = ev.score_call(entries(GOLD_ROWS), None)
    assert score["format_error"] is True
    assert sorted(p for v in score["missed"].values() for p in v) == sorted(
        p for p, *_ in GOLD_ROWS
    )
    assert all(not v for v in score["added"].values())


# --- cost ------------------------------------------------------------------------------

PRICE = {"input": 2.0, "cached_input": 0.5, "output": 10.0}


def test_cost_comes_from_tokens_and_the_price_table():
    tokens = {"input": 1_000_000, "cached_input": 2_000_000, "output": 100_000}
    assert ev.cost_usd(tokens, PRICE) == pytest.approx(2.0 + 1.0 + 1.0)


def test_a_subscription_model_costs_zero_even_without_tokens():
    assert ev.cost_usd(None, {"subscription": True}) == 0.0
    assert ev.cost_usd({"input": None, "output": None}, {"subscription": True}) == 0.0


@pytest.mark.parametrize(
    ("tokens", "price"),
    [
        (None, PRICE),
        ({"input": None, "output": 5}, PRICE),
        ({"input": 5, "output": None}, PRICE),
        ({"input": 5, "output": 5}, None),
        ({"input": 5, "output": 5}, {"input": 1.0}),
    ],
)
def test_unknown_tokens_or_prices_give_a_null_cost(tokens, price):
    assert ev.cost_usd(tokens, price) is None


# --- rows, INVALID and the summary -------------------------------------------------------


def row(model, case, attempt=1, status="served", check="ok", seconds=10.0, **extra):
    base = {
        "case": int(case),
        "model": model,
        "role": "candidate",
        "attempt": attempt,
        "status": status,
        "check": check,
        "seconds": seconds,
        "tokens_in": 1_000_000,
        "tokens_cached": 0,
        "tokens_out": 100_000,
        "client_cost": None,
        "isolated": True,
        "reply": f"replies/{model}-{case}-{attempt}.md",
    }
    base.update(extra)
    return base


def as_practice(made: dict, missing: bool) -> dict:
    """The row as a ``--shared-log`` run leaves it, or one that lost the field."""
    if missing:
        del made["isolated"]
    else:
        made["isolated"] = False
    return made


def reader(texts):
    return lambda r: texts.get(r["reply"])


def perfect(rows):
    return {r["reply"]: table(GOLD_ROWS) for r in rows}


def test_the_highest_attempt_is_the_effective_row_and_only_served_rows_score():
    rows = [
        row("m", "101", 1, status="unserved"),
        row("m", "101", 2),  # effective, served
        row("m", "102", 1),
        row("m", "102", 2, status="substituted"),  # effective but not served
        row("m", "103", 1, status="unknown"),
    ]
    summary = ev.summarize(
        rows, gold_dict(CASES[:4]), {"m": PRICE}, CASES[:4], reader(perfect(rows))
    )
    m = summary["models"][0]
    assert m["cases_valid"] == 1
    assert m["invalid"] == {"substituted": 1, "unknown": 1, "missing": 1}
    assert m["invalid_count"] == 3
    # the INVALID rows are left out of every figure, never rescored
    assert m["found"] == m["gold_total"] == 3
    assert m["cost_usd"] == pytest.approx(2.0 + 1.0)


def test_the_summary_holds_recall_copy_pin_recall_cost_and_median_time():
    texts = {}
    rows = []
    for i, case in enumerate(CASES[:3]):
        r = row("m", case, seconds=[5.0, 7.0, 40.0][i])
        rows.append(r)
        # case 101 misses the mirror (a copy file), the others are perfect
        keep = GOLD_ROWS[:1] + GOLD_ROWS[2:] if case == "101" else GOLD_ROWS
        texts[r["reply"]] = table(keep)
    summary = ev.summarize(
        rows, gold_dict(CASES[:3]), {"m": PRICE}, CASES[:3], reader(texts)
    )
    m = summary["models"][0]
    assert m["missed"]["copy"] == 1 and m["missed"]["touched"] == 0
    assert m["recall"] == pytest.approx(8 / 9)
    assert m["copy_pin_total"] == 3 and m["copy_pin_found"] == 2
    assert m["recall_copy_pin"] == pytest.approx(2 / 3)
    assert m["cost_usd"] == pytest.approx(9.0)
    assert m["median_seconds"] == 7.0


def test_an_unparseable_reply_is_a_format_error_with_every_file_missed():
    rows = [row("m", "101")]
    summary = ev.summarize(
        rows,
        gold_dict(["101"]),
        {"m": PRICE},
        ["101"],
        reader({rows[0]["reply"]: "I cannot."}),
    )
    m = summary["models"][0]
    assert m["format_errors"] == 1 and m["recall"] == 0.0 and m["found"] == 0
    assert sum(m["missed"].values()) == 3


def test_a_reply_the_claim_check_refused_is_answered_and_finds_nothing():
    rows = [row("m", "101", check="refused:missing-path:x")]
    summary = ev.summarize(
        rows, gold_dict(["101"]), {"m": PRICE}, ["101"], reader(perfect(rows))
    )
    m = summary["models"][0]
    assert m["cases_valid"] == 1 and m["invalid_count"] == 0
    assert m["found"] == 0 and sum(m["missed"].values()) == m["gold_total"] == 3


def test_a_row_with_unknown_tokens_gives_the_model_an_unknown_total_cost():
    rows = [row("m", "101", tokens_in=None)]
    summary = ev.summarize(
        rows, gold_dict(["101"]), {"m": PRICE}, ["101"], reader(perfect(rows))
    )
    assert summary["models"][0]["cost_usd"] is None


# --- freeze and verify ------------------------------------------------------------------


def make_work(tmp_path, with_gold=True):
    work = tmp_path / "work"
    skill = tmp_path / "skill"
    (skill / "refs").mkdir(parents=True)
    (skill / "scripts").mkdir()
    for name in ev.SKILL_FILES:
        (skill / name).write_text(f"frozen {name}\n")
    work.mkdir()
    ev.write_json(
        work / "cases.json",
        {"cases": [{"number": int(c), "title": f"t{c}"} for c in CASES], "dropped": []},
    )
    ev.write_json(
        work / "models.json",
        {
            "gold": {"picker_id": "gold-model", "expected_native": "gold-native"},
            "candidates": [
                {"picker_id": f"m{i}", "expected_native": f"n{i}"} for i in range(1, 9)
            ],
        },
    )
    ev.write_json(work / "prices.json", {f"m{i}": PRICE for i in range(1, 9)})
    ev.write_json(work / "rule.json", RULE)
    if with_gold:
        ev.write_json(work / "gold.json", gold_dict())
    return work, skill


FROZEN_INPUTS = [*ev.INPUT_FILES, *ev.SKILL_FILES]


def test_freeze_then_verify_passes_and_lists_every_hashed_input(tmp_path):
    work, skill = make_work(tmp_path)
    manifest = ev.freeze(work, "inputs", skill)
    assert sorted(manifest["inputs"]["files"]) == sorted(FROZEN_INPUTS)
    assert ev.verify(work, "inputs", skill) == 7
    ev.freeze(work, "gold", skill)
    assert ev.verify(work, "gold", skill) == 1
    assert sorted(json.loads((work / "manifest.json").read_text())) == [
        "gold",
        "inputs",
    ]


@pytest.mark.parametrize("name", FROZEN_INPUTS)
def test_a_one_byte_change_to_any_frozen_input_makes_verify_refuse(tmp_path, name):
    work, skill = make_work(tmp_path)
    ev.freeze(work, "inputs", skill)
    path = (skill / name) if name in ev.SKILL_FILES else (work / name)
    path.write_bytes(path.read_bytes() + b" ")
    with pytest.raises(ev.EvalRefusal) as caught:
        ev.verify(work, "inputs", skill)
    assert caught.value.code == f"frozen-changed:{name}"


def test_a_one_byte_change_to_gold_makes_verify_refuse_and_the_cli_prints_it(
    tmp_path, capsys
):
    work, skill = make_work(tmp_path)
    ev.freeze(work, "inputs", skill)
    ev.freeze(work, "gold", skill)
    gold = work / "gold.json"
    gold.write_bytes(gold.read_bytes() + b" ")
    argv = [
        "verify",
        "--work-dir",
        str(work),
        "--skill-dir",
        str(skill),
        "--stage",
        "gold",
    ]
    assert ev.main(argv) == 1
    assert capsys.readouterr().out.strip() == "refused:frozen-changed:gold.json"


def test_verify_refuses_a_stage_that_was_never_frozen_and_freeze_never_repeats(
    tmp_path,
):
    work, skill = make_work(tmp_path)
    with pytest.raises(ev.EvalRefusal, match="not-frozen:inputs"):
        ev.verify(work, "inputs", skill)
    ev.freeze(work, "inputs", skill)
    with pytest.raises(ev.EvalRefusal, match="already-frozen:inputs"):
        ev.freeze(work, "inputs", skill)


def test_the_gold_freeze_needs_the_inputs_to_still_verify(tmp_path):
    work, skill = make_work(tmp_path)
    ev.freeze(work, "inputs", skill)
    (work / "rule.json").write_text("{}\n")
    with pytest.raises(ev.EvalRefusal, match="frozen-changed:rule.json"):
        ev.freeze(work, "gold", skill)


def test_the_runs_of_score_report_and_select_verify_first(tmp_path):
    work, skill = make_work(tmp_path)
    for command in ("score", "report", "select"):
        argv = [command, "--work-dir", str(work), "--skill-dir", str(skill)]
        assert ev.main(argv) == 1  # nothing is frozen yet
    assert not (work / "results.json").exists()
    assert not (work / "chosen-model.json").exists()


# --- report ------------------------------------------------------------------------------


def run_work(tmp_path, models, cases=CASES, texts_for=None):
    """A frozen work directory with calls for ``models`` (each a dict of settings)."""
    work, skill = make_work(tmp_path)
    ev.write_json(
        work / "cases.json",
        {"cases": [{"number": int(c), "title": f"t{c}"} for c in cases], "dropped": []},
    )
    ev.write_json(work / "gold.json", gold_dict(cases))
    prices = {}
    lines = []
    (work / "replies").mkdir()
    for spec in models:
        prices[spec["id"]] = spec.get("price", PRICE)
        for case in cases:
            r = row(
                spec["id"],
                case,
                status=spec.get("status", "served"),
                seconds=spec.get("seconds", 10.0),
                tokens_in=spec.get("tokens_in", 1_000_000),
                tokens_out=100_000,
            )
            keep = spec.get("rows", GOLD_ROWS)
            (work / r["reply"]).write_text(table(keep))
            lines.append(json.dumps(r))
    (work / "calls.jsonl").write_text("\n".join(lines) + "\n")
    ev.write_json(work / "prices.json", prices)
    ev.freeze(work, "inputs", skill)
    ev.freeze(work, "gold", skill)
    return work, skill


def cli(command, work, skill):
    return ev.main([command, "--work-dir", str(work), "--skill-dir", str(skill)])


SIX = [{"id": f"m{i}"} for i in range(1, 7)]


def test_report_writes_results_for_six_valid_models_with_the_table_and_the_limit(
    tmp_path,
):
    work, skill = run_work(tmp_path, SIX + [{"id": "m7", "status": "unserved"}])
    assert cli("report", work, skill) == 0
    data = json.loads((work / "results.json").read_text())
    assert [m["model"] for m in data["models"]][:2] == ["m1", "m2"]
    md = (work / "results.md").read_text()
    assert md.count("\n| m") == 7  # one table row per candidate
    assert "m7 (unserved:5)" in md  # the refused or unserved model is named
    assert "Models that ran with every case valid (6)" in md
    assert "gold-model" in md and "101, 102, 103, 104, 105" in md
    assert "headless main session" in md and "agent-file subagent" in md


def test_report_refuses_with_five_valid_models_and_writes_nothing(tmp_path, capsys):
    work, skill = run_work(tmp_path, SIX[:5] + [{"id": "m6", "status": "unknown"}])
    assert cli("report", work, skill) == 1
    assert capsys.readouterr().out.strip() == "refused:too-few-models:5/6"
    assert not (work / "results.json").exists() and not (work / "results.md").exists()


def test_report_refuses_with_fewer_than_min_cases(tmp_path, capsys):
    work, skill = run_work(tmp_path, SIX, cases=CASES[:4])
    assert cli("report", work, skill) == 1
    assert capsys.readouterr().out.strip() == "refused:too-few-cases:4/5"
    assert not (work / "results.json").exists()


# --- select ------------------------------------------------------------------------------


def price(rate):
    return {"input": rate, "cached_input": rate, "output": rate}


def selected(tmp_path, specs):
    work, skill = run_work(tmp_path, specs)
    assert cli("report", work, skill) == 0
    code = cli("select", work, skill)
    chosen = work / "chosen-model.json"
    return code, (json.loads(chosen.read_text()) if chosen.exists() else None), work


def test_select_takes_the_cheapest_eligible_model_and_records_the_hashes(tmp_path):
    specs = [{"id": f"m{i}", "price": price(1.0 + i)} for i in range(1, 7)]
    specs[0]["rows"] = GOLD_ROWS[:1]  # the cheapest misses too much: not eligible
    code, chosen, work = selected(tmp_path, specs)
    assert code == 0
    assert chosen["picker_id"] == "m2"
    assert chosen["expected_native"] == "n2"
    assert chosen["rule_sha256"] == ev.sha256_file(work / "rule.json")
    assert chosen["results_sha256"] == ev.sha256_file(work / "results.json")
    assert chosen["chosen_on"]["recall"] == 1.0


def test_a_cost_tie_is_decided_by_the_median_time(tmp_path):
    specs = [
        {"id": "m1", "price": price(1.00), "seconds": 30.0},
        {"id": "m2", "price": price(1.05), "seconds": 12.0},  # within the margin
        {"id": "m3", "price": price(1.50), "seconds": 1.0},  # outside it
        *[{"id": f"m{i}", "price": price(9.0)} for i in range(4, 7)],
    ]
    code, chosen, _ = selected(tmp_path, specs)
    assert (code, chosen["picker_id"]) == (0, "m2")


def test_two_costs_of_zero_always_tie_and_time_decides(tmp_path):
    free = {"subscription": True}
    specs = [
        {"id": "m1", "price": free, "seconds": 20.0},
        {"id": "m2", "price": free, "seconds": 8.0},
        *[{"id": f"m{i}", "price": price(1.0)} for i in range(3, 7)],
    ]
    code, chosen, _ = selected(tmp_path, specs)
    assert (code, chosen["picker_id"]) == (0, "m2")
    assert ev.costs_tie(0.0, 0.0, 0.0) and not ev.costs_tie(0.0, 0.5, 0.1)


def test_select_with_no_eligible_model_exits_one_and_writes_nothing(tmp_path, capsys):
    specs = [{"id": f"m{i}", "rows": GOLD_ROWS[:1]} for i in range(1, 7)]
    code, chosen, work = selected(tmp_path, specs)
    out = capsys.readouterr().out.strip().splitlines()[-1]
    assert code == 1 and chosen is None
    assert out.startswith("refused:no-model-eligible:") and "m1=recall" in out
    assert not (work / "chosen-model.json").exists()


def test_a_model_with_an_unknown_cost_is_never_eligible():
    summary = {
        "n_cases": 5,
        "models": [
            {
                "model": "a",
                "cases_valid": 5,
                "cost_usd": None,
                "recall": 1.0,
                "recall_copy_pin": 1.0,
                "median_seconds": 1.0,
            }
        ],
    }
    chosen, why = ev.select_model(summary, RULE)
    assert chosen is None and why == "a=cost-unknown"


# --- build-gold --------------------------------------------------------------------------


def gold_row(case, attempt=1, status="served", check="ok"):
    r = row("gold-model", case, attempt, status=status, check=check)
    r["role"] = "gold"
    return r


def gold_work(tmp_path, rows, texts, cases=CASES[:2]):
    work, _ = make_work(tmp_path, with_gold=False)
    ev.write_json(
        work / "cases.json",
        {"cases": [{"number": int(c), "title": f"t{c}"} for c in cases], "dropped": []},
    )
    (work / "replies").mkdir()
    for name, text in texts.items():
        (work / "replies" / name).write_text(text)
    (work / "calls.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    return work


def test_build_gold_takes_the_served_retry_after_an_unsuccessful_attempt(tmp_path):
    rows = [
        gold_row("101", 1, status="unserved"),
        gold_row("101", 2),
        gold_row("102", 1),
    ]
    texts = {
        "gold-model-101-1.md": "not a table",
        "gold-model-101-2.md": table(GOLD_ROWS),
        "gold-model-102-1.md": table(GOLD_ROWS[:2]),
    }
    work = gold_work(tmp_path, rows, texts)
    gold = ev.build_gold(work)
    assert [e["path"] for e in gold["101"]] == [p for p, *_ in GOLD_ROWS]
    assert [e["path"] for e in gold["102"]] == ["src/a.py", "plugins/a.py"]
    assert all(e["reason"] for es in gold.values() for e in es)
    assert json.loads((work / "gold.json").read_text()) == gold


@pytest.mark.parametrize(
    ("rows", "code"),
    [
        ([gold_row("101", status="unserved"), gold_row("102")], "gold-not-served:101"),
        (
            [gold_row("101", check="refused:missing-path:x"), gold_row("102")],
            "gold-check:101:refused:missing-path:x",
        ),
        ([gold_row("101")], "gold-missing:102"),
        (
            [gold_row("101", status="substituted"), gold_row("102")],
            "gold-not-served:101",
        ),
    ],
)
def test_build_gold_refuses_and_names_the_case(tmp_path, rows, code):
    texts = {r["reply"].removeprefix("replies/"): table(GOLD_ROWS) for r in rows}
    work = gold_work(tmp_path, rows, texts)
    with pytest.raises(ev.EvalRefusal) as caught:
        ev.build_gold(work)
    assert caught.value.code == code
    assert not (work / "gold.json").exists()


@pytest.mark.parametrize("missing", [False, True])
def test_build_gold_refuses_a_practice_row(tmp_path, missing):
    rows = [as_practice(gold_row("101"), missing), gold_row("102")]
    texts = {r["reply"].removeprefix("replies/"): table(GOLD_ROWS) for r in rows}
    work = gold_work(tmp_path, rows, texts)
    with pytest.raises(ev.EvalRefusal) as caught:
        ev.build_gold(work)
    assert caught.value.code == "gold-practice:101"
    assert not (work / "gold.json").exists()


@pytest.mark.parametrize("missing", [False, True])
def test_a_practice_row_is_counted_as_practice_and_never_scored(missing):
    rows = [as_practice(row("m", "101"), missing)]
    models, scores, invalid = ev.score_rows(
        rows, gold_dict(["101"]), ["101"], reader(perfect(rows))
    )
    assert scores == {"m": {}} and invalid == {"m": {"practice": 1}}


@pytest.mark.parametrize("missing", [False, True])
def test_a_practice_row_does_not_stop_the_next_real_call(tmp_path, missing):
    env = run_env(tmp_path, cases=("101",))
    made = as_practice(row("m1", "101", 1), missing)
    (env["work"] / "calls.jsonl").write_text(json.dumps(made) + "\n")
    pairs = ev.plan_pairs(env["work"], "candidate", None, None)
    assert [(m["picker_id"], c["number"], n) for m, c, n in pairs] == [("m1", 101, 2)]


def test_build_gold_refuses_an_effective_reply_the_checker_cannot_parse(tmp_path):
    rows = [gold_row("101"), gold_row("102")]
    texts = {
        "gold-model-101-1.md": table(GOLD_ROWS),
        "gold-model-102-1.md": "no table here",
    }
    work = gold_work(tmp_path, rows, texts)
    with pytest.raises(ev.EvalRefusal, match="gold-unparseable:102:no-table"):
        ev.build_gold(work)
    assert not (work / "gold.json").exists()


# --- run: the model calls, attribution and the probe -----------------------------------

GIT_ENV = {
    "GIT_AUTHOR_NAME": "t",
    "GIT_AUTHOR_EMAIL": "t@example.invalid",
    "GIT_COMMITTER_NAME": "t",
    "GIT_COMMITTER_EMAIL": "t@example.invalid",
}
REPO_FILES = {
    "src/a.py": "x = 1\n",
    "plugins/a.py": "x = 1\n",
    "docs/a.md": "doc\n",
    ".claude/skills/x.md": "synced copy\n",
}
OK_REPLY = table(GOLD_ROWS)  # every path of GOLD_ROWS exists in REPO_FILES
BAD_REPLY = table([("plugins/gone.py", "copy", "A mirror that does not exist.")])


def make_repo(tmp_path):
    repo = tmp_path / "repo"
    for name, text in REPO_FILES.items():
        (repo / name).parent.mkdir(parents=True, exist_ok=True)
        (repo / name).write_text(text)
    env = {**os.environ, **GIT_ENV}
    for argv in (["init", "-q"], ["add", "-A", "-f"], ["commit", "-q", "-m", "base"]):
        subprocess.run(["git", *argv], cwd=repo, env=env, check=True)
    head = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo,
        env=env,
        check=True,
        capture_output=True,
        text=True,
    )
    return repo, head.stdout.strip()


def request_lines(picker, native, requests=3):
    stamp = "2026-12-22T10:00:00"
    lines = [f"{stamp} REQUEST alias={picker} -> real={native}"] * requests
    return lines + [f"{stamp} RESPONSE backend served model={native}"] * requests


def tier_lines(tier, native):
    stamp = "2026-12-22T10:00:00"
    return [
        f"{stamp} TIER {tier}: primary -> {native}; answered status=200 count=0",
        f"{stamp} RESPONSE backend served model={native}",
    ]


class FakeModel:
    """Stands in for ``call_model``: appends proxy-log lines during the call."""

    def __init__(self, log=None, lines=None, reply=OK_REPLY, rc=0, stdout=None):
        self.log, self.lines, self.reply, self.rc, self.stdout = (
            log,
            lines,
            reply,
            rc,
            stdout,
        )
        self.calls = []

    def __call__(self, argv, cwd, timeout, env=None):
        self.calls.append(
            {
                "argv": argv,
                "cwd": cwd,
                "env": env,
                "claude_dir": (cwd / ".claude").exists(),
                "src": (cwd / "src/a.py").exists(),
            }
        )
        # ``log`` is a path (the shared log) or a dict that the fake proxy fills in.
        target = self.log["log"] if isinstance(self.log, dict) else self.log
        if target is not None and self.lines is not None:
            with target.open("a") as stream:
                stream.write("\n".join(self.lines(argv)) + "\n")
        payload = {
            "result": self.reply,
            "usage": {
                "input_tokens": 1000,
                "cache_creation_input_tokens": 200,
                "cache_read_input_tokens": 300,
                "output_tokens": 50,
            },
            "total_cost_usd": 0.02,
            "duration_ms": 1234,
        }
        return self.rc, self.stdout or json.dumps(payload), ""


def served_for(picker, native):
    return lambda argv: request_lines(picker, native)


def run_env(tmp_path, role="candidate", models=(("m1", "n1"),), cases=("101", "102")):
    repo, commit = make_repo(tmp_path)
    work, skill = make_work(tmp_path)
    ev.write_json(
        work / "cases.json",
        {
            "cases": [
                {
                    "number": int(c),
                    "title": f"title {c}",
                    "body": f"body {c}",
                    "createdAt": "2026-12-01T00:00:00Z",
                    "fetched_at": "2026-12-22T00:00:00Z",
                    "base_commit": commit,
                }
                for c in cases
            ],
            "dropped": [],
        },
    )
    ev.write_json(
        work / "models.json",
        {
            "gold": {"picker_id": "claude-gw-tier1a", "expected_native": "opus-native"},
            "candidates": [{"picker_id": m, "expected_native": n} for m, n in models],
        },
    )
    ev.write_json(work / "gold.json", gold_dict(list(cases)))
    ev.freeze(work, "inputs", skill)
    ev.freeze(work, "gold", skill)
    log = tmp_path / "proxy.log"
    log.write_text("2026-12-22T09:00:00 an earlier line of another session\n")
    return {
        "work": work,
        "skill": skill,
        "repo": repo,
        "log": log,
        "root": tmp_path / "co",
    }


def go(env, role="candidate", fake=None, **kwargs):
    """Run through the shared-log mode unless the test says ``shared_log=False``."""
    fake = fake or FakeModel()
    kwargs.setdefault("shared_log", True)
    rows = ev.run_eval(
        env["work"],
        role,
        proxy_log=kwargs.pop("proxy_log", env["log"]),
        checkout_root=env["root"],
        repo_root=env["repo"],
        skill_dir=env["skill"],
        call=fake,
        out=lambda line: None,
        **kwargs,
    )
    return rows, fake


ROW_KEYS = {
    "case", "model", "role", "attempt", "expected_native", "served_native", "proof",
    "status", "check", "seconds", "tokens_in", "tokens_cached", "tokens_out",
    "client_cost", "client_ms", "isolated", "proxy_log", "reply", "request_lines",
    "tier_lines", "response_lines",
}  # fmt: skip


def test_run_writes_one_row_per_pair_with_every_field(tmp_path):
    env = run_env(tmp_path, models=(("m1", "n1"), ("m2", "n2")))
    fake = FakeModel(
        env["log"],
        lambda argv: request_lines(
            argv[argv.index("--model") + 1], "n" + argv[argv.index("--model") + 1][1:]
        ),
    )
    rows, _ = go(env, fake=fake)
    assert (
        len(rows) == 4 and len(fake.calls) == 4
    )  # two models, two cases, one at a time
    on_disk = [
        json.loads(line)
        for line in (env["work"] / "calls.jsonl").read_text().splitlines()
    ]
    assert on_disk == rows
    first = rows[0]
    assert set(first) == ROW_KEYS
    assert (first["case"], first["model"], first["role"], first["attempt"]) == (
        101,
        "m1",
        "candidate",
        1,
    )
    assert first["expected_native"] == "n1" and first["served_native"] == "n1"
    assert (
        first["proof"] == "gateway"
        and first["status"] == "served"
        and first["check"] == "ok"
    )
    assert (first["tokens_in"], first["tokens_cached"], first["tokens_out"]) == (
        1200,
        300,
        50,
    )
    assert first["client_cost"] == 0.02 and first["seconds"] >= 0
    assert first["client_ms"] == 1234
    assert (first["isolated"], first["proxy_log"]) == (False, None)
    assert (first["request_lines"], first["response_lines"]) == (3, 3)
    reply = env["work"] / first["reply"]
    assert reply.read_text() == OK_REPLY
    argv = fake.calls[0]["argv"]
    assert argv[:2] == ["claude", "-p"] and "--output-format" in argv
    assert argv[argv.index("--tools") + 1] == "Read,Grep,Glob"
    assert (
        "frozen refs/allowed-files.md" in argv[2]
    )  # the whole ref is the prompt start
    assert "Issue #101: title 101" in argv[2] and str(env["root"] / "101") in argv[2]


def test_a_named_request_with_matching_response_lines_is_served(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    rows, _ = go(env, fake=FakeModel(env["log"], served_for("m1", "n1")))
    assert (rows[0]["status"], rows[0]["proof"]) == ("served", "gateway")


def test_a_tier_picker_window_with_a_tier_line_and_no_request_line_is_served(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    fake = FakeModel(env["log"], lambda argv: tier_lines("tier1a", "opus-native"))
    rows, _ = go(env, role="gold", fake=fake)
    assert (rows[0]["status"], rows[0]["served_native"]) == ("served", "opus-native")
    assert (rows[0]["request_lines"], rows[0]["tier_lines"]) == (0, 1)


def test_a_tier_line_that_names_another_model_is_not_served(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    fake = FakeModel(env["log"], lambda argv: tier_lines("tier1a", "other-native"))
    rows, _ = go(env, role="gold", fake=fake)
    assert rows[0]["status"] == "unknown"  # no tier line names the expected model


FOREIGN = "2026-12-22T10:00:01 RESPONSE backend served model=other"


def test_a_foreign_response_line_in_the_shared_log_makes_the_row_unknown(tmp_path):
    # Probe 1 (2026-12-22): the shared log holds other sessions' answered lines, so such
    # a line that names another model proves nothing about this call: unknown, and never
    # substituted (a matching foreign line cannot be told apart, see the test below).
    env = run_env(tmp_path, cases=("101",))
    lines = request_lines("m1", "n1") + [FOREIGN]
    rows, _ = go(env, fake=FakeModel(env["log"], lambda argv: lines))
    assert (rows[0]["status"], rows[0]["served_native"]) == ("unknown", None)
    assert rows[0]["isolated"] is False


def test_a_missing_log_or_a_window_without_a_matching_line_is_unknown(tmp_path):
    env = run_env(tmp_path, cases=("101", "102"))
    absent = tmp_path / "absent.log"
    rows, _ = go(env, proxy_log=absent, case="101", fake=FakeModel())
    assert not absent.exists()
    assert rows[0]["status"] == "unknown" and rows[0]["request_lines"] is None
    other = FakeModel(env["log"], served_for("someone-else", "n1"))
    rows, _ = go(env, case="102", fake=other)
    assert rows[0]["status"] == "unknown"  # no request line for this picker id


def test_a_nonzero_exit_or_unreadable_output_is_unserved_and_the_next_run_retries(
    tmp_path, monkeypatch
):
    env = run_env(tmp_path, cases=("101",))
    log = FakeProxies(monkeypatch).holder
    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1"), rc=1))
    assert (rows[0]["status"], rows[0]["check"], rows[0]["attempt"]) == (
        "unserved",
        "none",
        1,
    )
    # the fake proxy wants a new log per call; a real one refuses an old log too
    rows, _ = iso_go(
        env, fake=FakeModel(log, served_for("m1", "n1"), stdout="not json")
    )
    assert (rows[0]["status"], rows[0]["attempt"]) == ("unserved", 2)
    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1")))
    assert (rows[0]["status"], rows[0]["attempt"]) == ("served", 3)
    rows, fake = iso_go(env)
    assert rows == [] and fake.calls == []  # a served row is accepted


def test_a_served_gold_reply_the_checker_refuses_gets_a_new_attempt(
    tmp_path, monkeypatch
):
    env = run_env(tmp_path, cases=("101",))
    log = FakeProxies(monkeypatch).holder

    def make(reply):
        lines = lambda argv: tier_lines("tier1a", "opus-native")  # noqa: E731
        return FakeModel(log, lines, reply=reply)

    rows, _ = iso_go(env, role="gold", fake=make(BAD_REPLY))
    assert (rows[0]["status"], rows[0]["check"]) == (
        "served",
        "refused:missing-path:plugins/gone.py",
    )
    rows, _ = iso_go(env, role="gold", fake=make(OK_REPLY))
    assert (rows[0]["attempt"], rows[0]["check"]) == (2, "ok")
    rows, fake = iso_go(env, role="gold")
    assert rows == [] and fake.calls == []


def test_a_served_candidate_reply_the_checker_refuses_is_never_retried(
    tmp_path, monkeypatch
):
    env = run_env(tmp_path, cases=("101",))
    log = FakeProxies(monkeypatch).holder
    rows, _ = iso_go(env, fake=FakeModel(log, served_for("m1", "n1"), reply=BAD_REPLY))
    assert rows[0]["check"].startswith("refused:missing-path")
    again, fake = iso_go(env)
    assert again == [] and fake.calls == []
    prose = tmp_path / "second"
    prose.mkdir()
    env2 = run_env(prose, cases=("101",))
    rows, _ = iso_go(
        env2, fake=FakeModel(log, served_for("m1", "n1"), reply="no table")
    )
    assert rows[0]["check"] == "format-error"
    again, fake = iso_go(env2)
    assert again == [] and fake.calls == []


def test_the_default_proxy_log_follows_the_proxy_environment(tmp_path, monkeypatch):
    monkeypatch.delenv("GW_PROXY_LOGFILE", raising=False)
    monkeypatch.delenv("XDG_CACHE_HOME", raising=False)
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    assert ev.default_proxy_log() == tmp_path / "home/.cache/ccsession/proxy.log"
    monkeypatch.setenv("XDG_CACHE_HOME", str(tmp_path / "xdg"))
    assert ev.default_proxy_log() == tmp_path / "xdg/ccsession/proxy.log"
    monkeypatch.setenv("GW_PROXY_LOGFILE", str(tmp_path / "own.log"))
    assert ev.default_proxy_log() == tmp_path / "own.log"
    assert (
        ev.default_proxy_log({})
        == Path("~/.cache").expanduser() / "ccsession/proxy.log"
    )


def test_the_checkout_leaves_out_claude_and_no_folder_is_left_behind(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    rows, fake = go(env, fake=FakeModel(env["log"], served_for("m1", "n1")))
    call = fake.calls[0]
    assert call["src"] is True and call["claude_dir"] is False
    assert call["cwd"] == env["root"] / "101"
    assert not (env["root"] / "101").exists()  # removed after the call
    assert not any(p.is_dir() and p.name == "101" for p in env["work"].rglob("*"))


def test_a_default_checkout_root_is_a_temporary_folder_that_is_removed(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    fake = FakeModel(env["log"], served_for("m1", "n1"))
    ev.run_eval(
        env["work"], "candidate", proxy_log=env["log"], shared_log=True,
        repo_root=env["repo"], skill_dir=env["skill"], call=fake, out=lambda line: None,
    )  # fmt: skip
    used = fake.calls[0]["cwd"]
    assert used.parent.name.startswith("allowed-files-eval-")
    assert used.parent.parent != env["work"] and not used.parent.exists()


def test_run_refuses_before_the_inputs_and_the_gold_are_frozen(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    (env["work"] / "manifest.json").unlink()
    with pytest.raises(ev.EvalRefusal, match="not-frozen:inputs"):
        go(env)
    ev.freeze(env["work"], "inputs", env["skill"])
    with pytest.raises(ev.EvalRefusal, match="not-frozen:gold"):
        go(env)
    rows, _ = go(
        env,
        role="gold",
        fake=FakeModel(env["log"], lambda a: tier_lines("tier1a", "opus-native")),
    )
    assert len(rows) == 1  # the gold role needs only the frozen inputs


def test_dry_run_prints_the_log_and_every_command_and_writes_nothing(tmp_path):
    env = run_env(tmp_path, cases=("101", "102"))
    before = sorted(str(p) for p in tmp_path.rglob("*"))
    shown = []
    rows = ev.run_eval(
        env["work"], "candidate", dry_run=True, proxy_log=env["log"], shared_log=True,
        checkout_root=env["root"], repo_root=env["repo"], skill_dir=env["skill"],
        call=lambda *a: pytest.fail("called"), out=shown.append,
    )  # fmt: skip
    assert rows == [] and sorted(str(p) for p in tmp_path.rglob("*")) == before
    assert shown[0] == f"proxy-log: {env['log']}"
    assert sum(line.startswith("call:") for line in shown) == 2
    assert all("--model" in line and "m1" in line for line in shown[1:3])


def test_probe_dry_run_dispatch_never_calls_a_model_or_writes(
    tmp_path, monkeypatch, capsys
):
    skill = tmp_path / "skill"
    (skill / "refs").mkdir(parents=True)
    (skill / "refs/allowed-files.md").write_text("the complete finder ref\n")
    work = tmp_path / "not-created"
    log = tmp_path / "proxy.log"

    def forbidden(*args, **kwargs):
        pytest.fail("a probe preview must not start a model")

    monkeypatch.setattr(ev, "call_model", forbidden)
    before = {
        p.relative_to(tmp_path): p.read_bytes()
        for p in tmp_path.rglob("*")
        if p.is_file()
    }
    assert (
        ev.main(
            [
                "run",
                "--role",
                "candidate",
                "--work-dir",
                str(work),
                "--skill-dir",
                str(skill),
                "--shared-log",
                "--proxy-log",
                str(log),
                "--probe",
                "--model",
                "m9",
                "--expect",
                "n9",
                "--dry-run",
            ]
        )
        == 0
    )
    assert not work.exists() and not log.exists()
    assert before == {
        p.relative_to(tmp_path): p.read_bytes()
        for p in tmp_path.rglob("*")
        if p.is_file()
    }
    shown = capsys.readouterr().out
    assert f"proxy-log: {log}" in shown
    assert "call:" in shown and "m9" in shown and "--tools" in shown


def probe_env(tmp_path):
    work = tmp_path / "work"
    work.mkdir()
    skill = tmp_path / "skill"
    (skill / "refs").mkdir(parents=True)
    (skill / "refs/allowed-files.md").write_text("the ref\n")
    return work, skill


def test_the_probe_runs_with_expect_and_writes_only_under_its_role_folder(tmp_path):
    work, skill = probe_env(tmp_path)
    log = tmp_path / "proxy.log"
    log.write_text("")
    fake = FakeModel(
        log, served_for("m9", "n9"), reply=table([("src/a.py", "touched", "Edited.")])
    )
    row = ev.run_probe(
        work, "candidate", "m9", "n9", proxy_log=log, shared_log=True, skill_dir=skill,
        call=fake, out=lambda line: None, cwd=tmp_path,
    )  # fmt: skip
    assert row["status"] == "served" and row["case"] == "probe"
    assert sorted(p.name for p in work.iterdir()) == ["probe-candidate"]
    folder = work / "probe-candidate"
    assert sorted(p.name for p in folder.iterdir()) == [
        "proxy-window.log", "raw.json", "reply.md", "row.json", "stderr.txt",
    ]  # fmt: skip
    assert json.loads((folder / "row.json").read_text()) == row
    assert "REQUEST alias=m9" in (folder / "proxy-window.log").read_text()
    assert fake.calls[0]["cwd"] == tmp_path and "the ref" in fake.calls[0]["argv"][2]


def test_a_probe_tag_gives_each_candidate_probe_its_own_folder(tmp_path):
    work, skill = probe_env(tmp_path)
    log = tmp_path / "proxy.log"
    log.write_text("")
    for picker, native in (("claude-gw-a", "na"), ("claude-gw-b", "nb")):
        fake = FakeModel(log, lambda argv, n=native: request_lines(picker, n))
        row = ev.run_probe(
            work, "candidate", picker, native, proxy_log=log, shared_log=True,
            tag=native, skill_dir=skill, call=fake, out=lambda line: None, cwd=tmp_path,
        )  # fmt: skip
        assert row["reply"] == f"probe-candidate-{native}/reply.md"
    assert sorted(p.name for p in work.iterdir()) == [
        "probe-candidate-na",
        "probe-candidate-nb",
    ]
    assert ev.probe_folder("gold") == "probe-gold"
    for bad in ("../x", "a/b", "", "-x", "a b"):
        with pytest.raises(ev.EvalRefusal, match="bad-probe-tag"):
            ev.probe_folder("candidate", bad)


def test_the_probe_tag_needs_probe_and_the_dry_run_names_the_tagged_folder(
    tmp_path, capsys
):
    base = ["run", "--role", "candidate", "--work-dir", str(tmp_path / "w")]
    assert ev.main([*base, "--probe-tag", "x"]) == 1
    assert capsys.readouterr().out.strip() == "refused:probe-tag-needs-probe"
    argv = [*base, "--probe", "--model", "m9", "--expect", "n9", "--probe-tag", "n9",
            "--skill-dir", str(SKILL), "--shared-log", "--proxy-log", str(tmp_path / "p.log"),
            "--dry-run"]  # fmt: skip
    assert ev.main(argv) == 0
    assert not (tmp_path / "w").exists()


def test_each_probe_role_keeps_its_own_folder(tmp_path):
    work, skill = probe_env(tmp_path)
    log = tmp_path / "proxy.log"
    log.write_text("")
    for role, picker in (("candidate", "m9"), ("gold", "claude-gw-tier1a")):
        fake = FakeModel(log, lambda argv: request_lines("m9", "n9"))
        ev.run_probe(
            work, role, picker, "n9", proxy_log=log, shared_log=True, skill_dir=skill,
            call=fake, out=lambda line: None, cwd=tmp_path,
        )  # fmt: skip
    rows = {
        r: json.loads((work / f"probe-{r}/row.json").read_text())
        for r in ("candidate", "gold")
    }
    assert sorted(p.name for p in work.iterdir()) == ["probe-candidate", "probe-gold"]
    assert (rows["candidate"]["model"], rows["gold"]["model"]) == (
        "m9",
        "claude-gw-tier1a",
    )


# --- isolated attribution: one proxy and one log per call ------------------------------


class FakeProxies:
    """Replaces ``start_call_proxy``/``stop_call_proxy`` and records what the call saw."""

    def __init__(self, monkeypatch):
        self.holder = {"log": None}
        self.started, self.stopped, self.running = [], [], 0
        monkeypatch.setattr(ev, "start_call_proxy", self.start)
        monkeypatch.setattr(ev, "stop_call_proxy", self.stop)

    def start(self, log, upstream, skill_dir, ready_timeout=15.0):
        log.parent.mkdir(parents=True, exist_ok=True)
        assert not log.exists()
        log.write_text("")
        self.holder["log"] = log
        self.running += 1
        self.started.append((log, upstream))
        return object(), f"http://127.0.0.1:{4100 + len(self.started)}"

    def stop(self, process, grace=10.0):
        self.running -= 1
        self.stopped.append(process)


UPSTREAM = "https://gateway.example.invalid/cli"


def iso_go(env, role="candidate", fake=None, **kwargs):
    return go(env, role=role, fake=fake, shared_log=False, upstream=UPSTREAM, **kwargs)


def test_each_call_runs_through_its_own_proxy_and_log(tmp_path, monkeypatch):
    env = run_env(tmp_path, cases=("101", "102"))
    proxies = FakeProxies(monkeypatch)
    fake = FakeModel(proxies.holder, served_for("m1", "n1"))
    rows, _ = iso_go(env, fake=fake)
    assert len(rows) == 2 and len(proxies.started) == 2
    logs = [log for log, _ in proxies.started]
    assert logs[0] != logs[1] and all(
        p.parent == env["work"] / "proxy-logs" for p in logs
    )
    assert all(up == UPSTREAM for _, up in proxies.started)
    assert proxies.running == 0  # stopped after every call
    # the call's environment points the client at the proxy of this call only
    envs = [c["env"]["ANTHROPIC_BASE_URL"] for c in fake.calls]
    assert envs == ["http://127.0.0.1:4101", "http://127.0.0.1:4102"]
    assert all(r["isolated"] is True and r["status"] == "served" for r in rows)
    assert rows[0]["proxy_log"] == "proxy-logs/candidate-m1-101-1.log"
    # each log holds that call's lines only
    assert (env["work"] / rows[0]["proxy_log"]).read_text().count("REQUEST") == 3


def test_the_ambient_shared_log_is_never_read_in_isolated_mode(tmp_path, monkeypatch):
    env = run_env(tmp_path, cases=("101",))
    env["log"].write_text(
        "\n".join(request_lines("m1", "n1")) + "\n"
    )  # would make a shared-log row served
    proxies = FakeProxies(monkeypatch)
    rows, _ = iso_go(env, fake=FakeModel(proxies.holder, lambda argv: []))
    assert rows[0]["status"] == "unknown" and rows[0]["request_lines"] == 0


def test_a_gold_tier_call_answered_by_another_model_is_substituted_and_rerun(
    tmp_path, monkeypatch
):
    env = run_env(tmp_path, cases=("101",))
    proxies = FakeProxies(monkeypatch)
    lines = tier_lines("tier1a", "opus-native") + [FOREIGN]  # tier fell back mid-call
    rows, _ = iso_go(env, role="gold", fake=FakeModel(proxies.holder, lambda a: lines))
    assert (rows[0]["status"], rows[0]["served_native"]) == ("substituted", "other")
    # a substituted gold row is not accepted: the next run makes attempt 2
    rows, _ = iso_go(
        env, role="gold",
        fake=FakeModel(proxies.holder, lambda a: tier_lines("tier1a", "opus-native")),
    )  # fmt: skip
    assert (rows[0]["attempt"], rows[0]["status"]) == (2, "served")
    assert rows[0]["served_native"] == "opus-native"


def test_attribution_of_the_probe_1_windows_of_2026_12_22():
    stamp = "2026-12-22T19:49:09"
    window = [
        f"{stamp} REQUEST alias=claude-gw-gpt-6.1-terra -> real=gpt-6.1-terra",
        f"{stamp} RESPONSE backend served model=gpt-6.1-terra",
        f"{stamp} TIER tier1b: T1bModel01 -> sonnet-native; answered status=200 count=0",
        f"{stamp} RESPONSE backend served model=opus-native",
    ]
    args = (window, "claude-gw-gpt-6.1-terra", "gpt-6.1-terra")
    assert (
        ev.attribute(*args, isolated=False)[0] == "unknown"
    )  # shared: no proof either way
    assert ev.attribute(*args, isolated=True)[:2] == ("substituted", "gateway")
    only_own = window[:2]
    assert ev.attribute(only_own, *args[1:], isolated=True) == (
        "served", "gateway", "gpt-6.1-terra",
    )  # fmt: skip


def test_resolve_upstream_order_and_safety():
    env = {
        "GW_PROXY_UPSTREAM": "https://a.example.invalid/cli",
        "ANTHROPIC_BASE_URL": "http://127.0.0.1:4010",
    }
    assert (
        ev.resolve_upstream("https://own.example.invalid/cli", env)
        == "https://own.example.invalid/cli"
    )
    assert ev.resolve_upstream(None, env) == "https://a.example.invalid/cli"
    gw = {
        "CCSESSION_GATEWAY_URL": "http://127.0.0.1:4000/cli",
        "ANTHROPIC_BASE_URL": "http://127.0.0.1:4010",
    }
    assert ev.resolve_upstream(None, gw) == "http://127.0.0.1:4000/cli"
    for bad, code in (
        (
            {"ANTHROPIC_BASE_URL": "http://127.0.0.1:4010"},
            "no-upstream",
        ),  # the session's own shim
        ({}, "no-upstream"),
        (
            {"CCSESSION_GATEWAY_URL": "http://gateway.example.invalid/cli"},
            "upstream-cleartext",
        ),
    ):
        with pytest.raises(ev.EvalRefusal) as caught:
            ev.resolve_upstream(None, bad)
        assert caught.value.code == code


def test_a_cleartext_gateway_on_another_host_needs_the_explicit_opt_in(
    tmp_path, monkeypatch, capsys
):
    cleartext = {"CCSESSION_GATEWAY_URL": "http://gateway.example.invalid/cli"}
    assert (
        ev.resolve_upstream(None, cleartext, allow_cleartext=True)
        == "http://gateway.example.invalid/cli"
    )
    env = run_env(tmp_path, cases=("101",))
    monkeypatch.delenv("GW_PROXY_UPSTREAM", raising=False)
    monkeypatch.setenv("CCSESSION_GATEWAY_URL", cleartext["CCSESSION_GATEWAY_URL"])
    base = ["run", "--role", "candidate", "--work-dir", str(env["work"]),
            "--skill-dir", str(env["skill"]), "--repo-root", str(env["repo"]), "--dry-run"]  # fmt: skip
    assert (
        ev.main(base) == 0
    )  # a preview says what is missing and the script prints no host
    out = capsys.readouterr().out
    assert (
        "refused: a cleartext http gateway" in out
        and "--allow-cleartext-upstream" in out
    )
    assert "gateway.example.invalid" not in out
    assert ev.main([*base, "--allow-cleartext-upstream"]) == 0
    assert "gateway upstream found" in capsys.readouterr().out
    # a real run without the opt-in is refused before any call is made
    monkeypatch.setattr(ev, "call_model", lambda *a, **k: pytest.fail("called"))
    run = base[:-1]
    assert ev.main(run) == 1
    assert capsys.readouterr().out.strip() == "refused:upstream-cleartext"


def test_a_foreign_line_that_matches_the_request_can_still_make_a_shared_row_served():
    # The limit the text states: the shared log cannot prove attribution, so it is for
    # rehearsal only. An isolated log holds one call, so the same window is not an issue.
    own = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"
    foreign = "2026-12-22T10:00:00 REQUEST alias=m1 -> real=n1"  # another session
    answers = ["2026-12-22T10:00:01 RESPONSE backend served model=n1"] * 2
    assert (
        ev.attribute([own, foreign, *answers], "m1", "n1", isolated=False)[0]
        == "served"
    )
    assert (
        "for rehearsal only" in ev.__doc__
        and "cannot tell another session" in ev.__doc__
    )


def test_redaction_removes_the_gateway_address_in_every_form_and_keeps_the_rest(
    tmp_path,
):
    upstream = "http://gateway.example.invalid:4000/cli"
    path = tmp_path / "proxy.log.stderr"
    path.write_text(
        "[proxy] listening on http://127.0.0.1:46535  ->  http://gateway.example.invalid:4000/cli\n"
        "[proxy] retry gateway.example.invalid:4000 failed; host gateway.example.invalid\n"
    )
    assert ev.redact_gateway(path, upstream) is True
    text = path.read_text()
    assert "gateway.example.invalid" not in text and text.count(ev.GATEWAY_MASK) == 3
    assert "listening on http://127.0.0.1:46535" in text
    assert ev.redact_gateway(path, upstream) is False  # nothing left to change
    for loopback in ("http://127.0.0.1:9/cli", "http://localhost:9/cli"):
        keep = tmp_path / "keep.log"
        keep.write_text(f"listening -> {loopback}\n")
        assert ev.redact_gateway(keep, loopback) is False
        assert keep.read_text() == f"listening -> {loopback}\n"
    assert ev.redact_gateway(tmp_path / "absent.log", upstream) is False


def test_the_real_proxy_start_line_is_redacted_when_the_call_ends(tmp_path):
    log = tmp_path / "logs" / "two.log"
    upstream = "http://gateway.example.invalid:4000/cli"
    process, url = ev.start_call_proxy(log, upstream, SKILL)
    port = url.rsplit(":", 1)[1]
    try:
        deadline = time.monotonic() + 5
        stderr = Path(f"{log}.stderr")
        while (
            "gateway.example.invalid" not in stderr.read_text()
            and time.monotonic() < deadline
        ):
            time.sleep(0.05)
        assert (
            "gateway.example.invalid" in stderr.read_text()
        )  # the proxy does print it
    finally:
        ev.stop_call_proxy(process)
    text = stderr.read_text()
    assert "gateway.example.invalid" not in text and ev.GATEWAY_MASK in text
    assert f"listening on http://127.0.0.1:{port}" in text
    assert not log.exists() or "gateway.example.invalid" not in log.read_text()


@pytest.mark.parametrize(
    ("host", "userinfo"),
    [
        ("127.0.0.1", "made-up-user:made-up-pass"),
        ("localhost", "made-up-user:made-up-pass"),
        ("127.0.0.1", "made-up-token"),
        ("127.0.0.1", "made-up-user:"),
    ],
)
def test_redaction_masks_the_user_part_of_a_local_address(tmp_path, host, userinfo):
    upstream = f"http://{userinfo}@{host}:4000/cli"
    password = userinfo.partition(":")[2]
    partial = f"retry {password}@{host}:4000 failed\n" if password else ""
    path = tmp_path / "proxy.log.stderr"
    path.write_text(f"-> {upstream} mail a@b\n{partial}")
    assert ev.redact_gateway(path, upstream) is True
    text = path.read_text()
    assert "made-up" not in text
    assert f"-> http://<gateway>@{host}:4000/cli mail a@b" in text


def test_the_real_proxy_start_line_loses_a_local_password(tmp_path):
    log = tmp_path / "logs" / "local.log"
    upstream = "http://made-up-user:made-up-pass@127.0.0.1:9/cli"
    process, _ = ev.start_call_proxy(log, upstream, SKILL)
    stderr = Path(f"{log}.stderr")
    try:
        deadline = time.monotonic() + 5
        while "listening" not in stderr.read_text() and time.monotonic() < deadline:
            time.sleep(0.05)
        assert "made-up-pass" in stderr.read_text()  # the proxy does print it
    finally:
        ev.stop_call_proxy(process)
    for path in (stderr, log):
        if path.exists():
            assert "made-up" not in path.read_text()


SECRET_URL = "http://made-up-user:made-up-pass@127.0.0.1:4000/cli"


def leaky_call(log):
    """A model call whose reply, error output and proxy-log line all name ``SECRET_URL``."""

    def call(argv, cwd, timeout, env=None):
        if log is not None:  # None: the per-call proxy log is redact_gateway's job
            with log.open("a") as stream:
                stream.write(f"gateway unreachable at {SECRET_URL}\n")
        reply = f"ccsession: gateway unreachable at {SECRET_URL}: refused"
        return 0, json.dumps({"result": reply}), f"error at {SECRET_URL}\n"

    return call


def assert_nothing_saved_holds_the_secret(work):
    saved = [p for p in work.rglob("*") if p.is_file()]
    for path in saved:
        assert "made-up" not in path.read_text(), path.name
    assert any("<gateway>@127.0.0.1" in p.read_text() for p in saved)


def test_a_shared_log_run_saves_no_password(tmp_path):
    env = run_env(tmp_path, cases=("101",))
    rows, _ = go(env, fake=leaky_call(env["log"]))
    assert len(rows) == 1
    assert_nothing_saved_holds_the_secret(env["work"])


def test_a_run_through_its_own_proxy_saves_no_password_from_a_call(
    tmp_path, monkeypatch
):
    env = run_env(tmp_path, cases=("101",))
    FakeProxies(monkeypatch)
    rows, _ = iso_go(env, fake=leaky_call(None))
    assert len(rows) == 1
    assert_nothing_saved_holds_the_secret(env["work"])


def test_a_probe_saves_no_password_in_any_file(tmp_path):
    work, skill = probe_env(tmp_path)
    log = tmp_path / "proxy.log"
    log.write_text("")
    ev.run_probe(
        work, "candidate", "m9", "n9", proxy_log=log, shared_log=True, skill_dir=skill,
        call=leaky_call(log), out=lambda line: None, cwd=tmp_path,
    )  # fmt: skip
    assert_nothing_saved_holds_the_secret(work)


def test_the_real_proxy_starts_on_its_own_port_with_a_new_log_and_stops(tmp_path):
    log = tmp_path / "logs" / "one.log"
    process, url = ev.start_call_proxy(log, "http://127.0.0.1:9/cli", SKILL)
    try:
        assert url.startswith("http://127.0.0.1:") and process.poll() is None
        assert url != "http://127.0.0.1:4010"
        log.write_text("x\n")  # an existing log is refused, never appended to
        with pytest.raises(ev.EvalRefusal, match="proxy-log-exists"):
            ev.start_call_proxy(log, "http://127.0.0.1:9/cli", SKILL)
    finally:
        ev.stop_call_proxy(process)
    assert process.poll() is not None  # returns only after the process exited
    port = int(url.rsplit(":", 1)[1])
    with pytest.raises(OSError):
        socket.create_connection(("127.0.0.1", port), timeout=0.5).close()


def test_the_proxy_script_missing_is_refused(tmp_path):
    with pytest.raises(ev.EvalRefusal, match="proxy-script-missing"):
        ev.start_call_proxy(
            tmp_path / "x.log", "http://127.0.0.1:9/cli", tmp_path / "skill"
        )


def test_a_proxy_log_option_without_shared_log_is_refused(tmp_path, capsys):
    argv = [
        "run",
        "--role",
        "candidate",
        "--work-dir",
        str(tmp_path),
        "--proxy-log",
        "x.log",
    ]
    assert ev.main(argv) == 1
    assert capsys.readouterr().out.strip() == "refused:proxy-log-needs-shared-log"


def test_the_isolated_dry_run_names_the_plan_and_never_prints_the_gateway(
    tmp_path, monkeypatch, capsys
):
    env = run_env(tmp_path, cases=("101",))
    monkeypatch.setenv("GW_PROXY_UPSTREAM", UPSTREAM)
    monkeypatch.setattr(ev, "call_model", lambda *a, **k: pytest.fail("called"))
    before = sorted(str(p) for p in tmp_path.rglob("*"))
    argv = ["run", "--role", "candidate", "--work-dir", str(env["work"]),
            "--skill-dir", str(env["skill"]), "--repo-root", str(env["repo"]), "--dry-run"]  # fmt: skip
    assert ev.main(argv) == 0
    out = capsys.readouterr().out
    assert "one new log per call" in out and "gateway upstream found" in out
    assert "gateway.example.invalid" not in out and "call: role=candidate" in out
    assert sorted(str(p) for p in tmp_path.rglob("*")) == before


def test_the_isolated_probe_keeps_its_proxy_log_in_its_role_folder(
    tmp_path, monkeypatch
):
    work, skill = probe_env(tmp_path)
    proxies = FakeProxies(monkeypatch)
    fake = FakeModel(proxies.holder, lambda argv: tier_lines("tier1a", "n9"))
    row = ev.run_probe(
        work, "gold", "claude-gw-tier1a", "n9", upstream=UPSTREAM, skill_dir=skill,
        call=fake, out=lambda line: None, cwd=tmp_path,
    )  # fmt: skip
    assert (row["status"], row["isolated"], row["proxy_log"]) == (
        "served",
        True,
        "probe-gold/proxy.log",
    )
    assert (work / "probe-gold/proxy.log").read_text().count("TIER") == 1
    assert fake.calls[0]["env"]["ANTHROPIC_BASE_URL"].startswith("http://127.0.0.1:")


def test_the_probe_command_needs_model_and_expect_and_expect_needs_probe(
    tmp_path, capsys
):
    base = ["run", "--role", "candidate", "--work-dir", str(tmp_path)]
    assert ev.main([*base, "--probe", "--model", "m9"]) == 1
    assert capsys.readouterr().out.strip() == "refused:probe-needs-model-and-expect"
    assert ev.main([*base, "--expect", "n9"]) == 1
    assert capsys.readouterr().out.strip() == "refused:expect-needs-probe"


def test_run_help_lists_the_flags():
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "run", "--help"],
        capture_output=True,
        text=True,
        check=True,
    ).stdout
    for flag in (
        "--role",
        "--model",
        "--case",
        "--dry-run",
        "--shared-log",
        "--proxy-log",
        "--upstream",
        "--allow-cleartext-upstream",
        "--checkout-root",
        "--probe",
        "--expect",
        "--probe-tag",
    ):
        assert flag in out
    assert "GW_PROXY_LOGFILE" in out and "GW_PROXY_UPSTREAM" in out
    assert "own proxy" in out and "probe-<role>" in out


def test_extraction_refuses_an_unknown_commit_and_leaves_nothing(tmp_path):
    repo, _ = make_repo(tmp_path)
    with pytest.raises(ev.EvalRefusal, match="extract-failed"):
        ev.extract_checkout("0" * 40, tmp_path / "dest", repo)
    assert not (tmp_path / "dest").exists()


@pytest.mark.parametrize("commit", ["--output=x", "HEAD", "0" * 6, "A" * 40])
def test_extraction_refuses_a_value_that_is_not_a_commit_id(
    tmp_path, monkeypatch, commit
):
    started = []
    monkeypatch.setattr(ev.subprocess, "Popen", lambda *a, **k: started.append(a))
    with pytest.raises(ev.EvalRefusal, match="bad-base-commit"):
        ev.extract_checkout(commit, tmp_path / "dest", tmp_path)
    assert started == [] and not (tmp_path / "dest").exists()


def test_a_missing_tar_leaves_no_archive_process(tmp_path, monkeypatch):
    repo, _ = make_repo(tmp_path)
    started = []
    real_popen = ev.subprocess.Popen

    def popen(*args, **kwargs):
        started.append(real_popen(*args, **kwargs))
        return started[-1]

    def no_tar(*args, **kwargs):
        raise FileNotFoundError("tar")

    monkeypatch.setattr(ev.subprocess, "Popen", popen)
    monkeypatch.setattr(ev.subprocess, "run", no_tar)
    with pytest.raises(ev.EvalRefusal, match="extract-failed"):
        ev.extract_checkout("0" * 40, tmp_path / "dest", repo)
    assert started[0].returncode is not None
    assert not (tmp_path / "dest").exists()


@pytest.mark.parametrize(
    "name,change,reason",
    [
        (
            "cases.json",
            lambda d: d["cases"][0].update(number="1/../x"),
            "bad-case-number",
        ),
        ("models.json", lambda d: d["gold"].update(picker_id="a/b"), "bad-picker-id"),
        (
            "models.json",
            lambda d: d["candidates"][0].update(picker_id="a b"),
            "bad-picker-id",
        ),
    ],
)
def test_a_case_number_or_picker_id_that_is_not_a_name_is_refused(
    tmp_path, name, change, reason
):
    work, _ = make_work(tmp_path)
    data = json.loads((work / name).read_text())
    change(data)
    ev.write_json(work / name, data)
    before = sorted(work.rglob("*"))
    with pytest.raises(ev.EvalRefusal, match=reason):
        ev.plan_pairs(work, "candidate", None, None)
    assert sorted(work.rglob("*")) == before


@pytest.mark.parametrize("change", ["row added", "results edited"])
def test_select_refuses_results_that_are_not_of_the_current_rows(
    tmp_path, capsys, change
):
    specs = [{"id": f"m{i}", "price": price(1.0 + i)} for i in range(1, 7)]
    work, skill = run_work(tmp_path, specs)
    assert cli("report", work, skill) == 0
    if change == "row added":
        rows = [r for r in ev.load_rows(work) if r["model"] == "m1"]
        for row in rows:
            ev.append_row(work, {**row, "attempt": 9, "seconds": 999.0})
    else:
        data = json.loads((work / "results.json").read_text())
        data["models"][0]["recall"] = 0.0
        ev.write_json(work / "results.json", data)
    capsys.readouterr()
    assert cli("select", work, skill) == 1
    assert capsys.readouterr().out.strip() == "refused:results-stale"
    assert not (work / "chosen-model.json").exists()


def test_a_listener_that_is_not_the_proxy_does_not_make_it_ready(tmp_path, monkeypatch):
    skill = tmp_path / "skills" / "sc-issue-protocol"
    folder = skill.parent / "ccsession-tag"
    folder.mkdir(parents=True)
    (folder / "local-gateway-alias-proxy.py").write_text(
        "import time\ntime.sleep(60)\n"
    )
    with socket.socket() as other:
        other.bind(("127.0.0.1", 0))
        other.listen()
        monkeypatch.setattr(ev, "free_port", lambda: other.getsockname()[1])
        with pytest.raises(ev.EvalRefusal, match="proxy-not-ready"):
            ev.start_call_proxy(
                tmp_path / "p.log", "http://127.0.0.1:9/cli", skill, ready_timeout=1
            )


def test_a_reply_that_is_not_utf8_is_returned(tmp_path):
    code = "import sys; sys.stdout.buffer.write(b'a\\xff')"
    assert ev.call_model([sys.executable, "-c", code], tmp_path, 30) == (
        0,
        "a\ufffd",
        "",
    )
