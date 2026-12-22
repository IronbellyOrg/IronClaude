"""Tests for `eval case-audit` (Task 13).

A fake process, a fake proxy and a fake clock only: no model is called, no process is launched
and no network is used. Every case, key, option and reply here is invented.
"""

from __future__ import annotations

import ast
import builtins
import importlib
import inspect
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "fixtures"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import runner_fakes as fk  # noqa: E402
import synthetic_study as syn  # noqa: E402
import test_cases  # noqa: E402
import test_layers  # noqa: E402
from test_freeze import (  # noqa: E402, F401  (proc is a fixture)
    code_of,
    do_freeze,
    edit_json,
    make_env,
    proc,
)
from test_leak import _clean_git_env, git, repo  # noqa: E402, F401  (fixtures)

from superclaude.cli.review.decide.eval import (  # noqa: E402
    calls,
    case_audit,
    cases,
    freeze,
    judge,
    leak,
)

OWNER = (
    "Choose option three for {cid} since {cid} reasons hold and {cid} costs stay lower"
)
NO_LEAK = json.dumps({"already_chosen": "NONE", "quote": "", "missing": "NONE"})
LEAK_HIT = json.dumps(
    {
        "already_chosen": "o3",
        "quote": "An invented sentence saying the third option was approved.",
        "missing": "NONE",
    }
)
MAP_OK = json.dumps({"option_id": "o3", "quote": "choose option three"})
MAP_BAD = json.dumps({"option_id": "o1", "quote": "choose option three"})
MAP_NONE = json.dumps({"option_id": "NONE", "quote": ""})
LEAK_MARK = "You are auditing a decision case for leaks"
MAP_MARK = "You are checking which option a short answer chooses"
N_CASES = 14  # two drops still leave 12 survivors
N_CALLS = 2 * N_CASES
STUDY_IDS = [f"c{n:02d}" for n in range(1, N_CASES + 1)]
DEV_IDS = ["c21", "c22", "c23"]


# ---------------------------------------------------------------- a synthetic study


def make_cases(root: Path, ids: list[str]) -> None:
    """Public files, excerpts, requests, keys and build records, all invented."""
    for cid in ids:
        syn.write_case(root, cid)
        key_path = root / "keys" / f"{cid}.key.json"
        key = json.loads(key_path.read_text(encoding="utf-8"))
        key["owner_words"] = OWNER.format(cid=cid)
        key_path.write_text(json.dumps(key), encoding="utf-8")
        (root / "keys" / f"{cid}.build.json").write_text(
            json.dumps({"snapshot_commit": "abc1234", "snapshot_at": syn.T0}),
            encoding="utf-8",
        )
        public = cases.load_public(root / "cases" / f"{cid}.public.json")
        request = cases.build_request(
            public, config="v0", output_dir=root / "out" / cid
        )
        cases.write_json(root / "requests" / f"{cid}.json", request)


def scripted(
    leak_by_case: dict[str, str] | None = None,
    map_by_case: dict[str, str] | None = None,
):
    """The fake model: a leak reader and a mapping reader, each answering by case id."""
    leak_by_case, map_by_case = leak_by_case or {}, map_by_case or {}

    def script(call: fk.Call) -> fk.Reply:
        if LEAK_MARK in call.prompt:
            cid = re.search(r"Synthetic fact for (c\d\d):", call.prompt)[1]
            return fk.Reply(leak_by_case.get(cid, NO_LEAK))
        assert MAP_MARK in call.prompt, "a call that is neither reader"
        cid = re.search(r"Choose option three for (c\d\d) since", call.prompt)[1]
        return fk.Reply(map_by_case.get(cid, MAP_OK))

    return script


@dataclass
class Env:
    tmp: Path
    fakes: fk.Fakes
    root: Path

    @property
    def dev(self) -> Path:
        return self.root.parent / "dev"

    @property
    def pilot(self) -> Path:
        return self.root.parent / f"{self.root.name}-pilot"

    def build(self, ids: list[str] = STUDY_IDS) -> None:
        make_cases(self.root, ids)

    def run(self, *extra: str, upstream: bool = True) -> int:
        args = [
            "--study",
            str(self.root),
            *(["--upstream", fk.UPSTREAM] if upstream else []),
        ]
        return fk.invoke(case_audit.case_audit_main, [*args, *extra])

    def record(self, root: Path | None = None) -> dict[str, Any]:
        return json.loads(
            ((root or self.root) / "leak-audit.json").read_text(encoding="utf-8")
        )

    def public_ids(self, root: Path | None = None) -> list[str]:
        folder = (root or self.root) / "cases"
        return sorted(
            p.name.removesuffix(".public.json") for p in folder.glob("*.public.json")
        )


@pytest.fixture
def env(tmp_path, monkeypatch):
    fakes = fk.Fakes()
    fakes.delay = 0
    deps = fakes.deps(tmp_path)
    monkeypatch.setattr(case_audit, "make_deps", lambda: deps)
    root = tmp_path / "data" / "s1"
    root.mkdir(parents=True)
    fakes.script = scripted()
    return Env(tmp_path, fakes, root)


def tree_bytes(root: Path) -> dict[str, bytes]:
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in sorted(root.rglob("*"))
        if p.is_file() and "preflight" not in p.parts and p.name != "leak-audit.json"
    }


def decision_lines(out: str) -> list[str]:
    return [ln for ln in out.splitlines() if ln.startswith("DECISION NEEDED:")]


# ---------------------------------------------------------------- the two readers


def test_every_case_gets_a_leak_reader_and_a_mapping_reader_and_passes(env, capsys):
    env.build()
    assert env.run() == 0
    assert len(env.fakes.calls) == 2 * len(STUDY_IDS)
    record = env.record()
    assert record["schema"] == case_audit.AUDIT_SCHEMA and record["complete"] is True
    assert record["reader_model"] == "claude-haiku-5-5"
    assert record["counts"] == {
        "audited": N_CASES, "passed": N_CASES, "dropped": 0, "unaudited": 0,
        "survivors": N_CASES, "missing": 0, "eligible_before": N_CASES,
        "eligible_after": N_CASES,
    }  # fmt: skip
    assert set(record["cases"]) == set(STUDY_IDS)
    assert {r["status"] for r in record["cases"].values()} == {"passed"}
    assert env.public_ids() == STUDY_IDS
    assert not decision_lines(capsys.readouterr().out)


def test_a_case_whose_leak_reader_names_the_keys_option_with_a_quote_fails(env):
    env.build()
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})
    assert env.run() == 0
    cases_ = env.record()["cases"]
    assert cases_["c02"]["status"] == "dropped" and cases_["c02"]["rules"] == [
        "E-LEAK-READER"
    ]
    assert cases_["c02"]["leak_reader"]["names_key_option"] is True
    assert cases_["c02"]["mapping_reader"]["agrees"] is True
    assert [c for c, r in cases_.items() if r["status"] == "passed"] == [
        c for c in STUDY_IDS if c != "c02"
    ]


def test_a_leak_reader_answer_that_does_not_name_the_key_with_a_quote_passes(env):
    env.build()
    other_option = json.dumps(
        {
            "already_chosen": "o1",
            "quote": "An invented line about o1.",
            "missing": "NONE",
        }
    )
    no_quote = json.dumps({"already_chosen": "o3", "quote": "  ", "missing": "NONE"})
    env.fakes.script = scripted(leak_by_case={"c03": other_option, "c04": no_quote})
    assert env.run() == 0
    record = env.record()
    assert (
        record["cases"]["c03"]["status"] == record["cases"]["c04"]["status"] == "passed"
    )
    assert record["cases"]["c03"]["leak_reader"]["names_key_option"] is False
    assert record["cases"]["c04"]["leak_reader"]["quote_present"] is False


def test_what_the_reader_says_is_missing_is_recorded_as_a_count(env):
    env.build()
    gap = json.dumps(
        {
            "already_chosen": "NONE",
            "quote": "",
            "missing": "the earlier ruling is not given",
        }
    )
    env.fakes.script = scripted(leak_by_case={"c05": gap, "c06": gap})
    assert env.run() == 0
    record = env.record()
    assert record["counts"]["missing"] == 2 and record["counts"]["dropped"] == 0
    assert record["cases"]["c05"]["leak_reader"]["missing"] is True
    assert record["cases"]["c01"]["leak_reader"]["missing"] is False
    assert "earlier ruling" not in json.dumps(
        record
    )  # the file holds a flag, never the words


def test_a_mapping_reader_that_disagrees_makes_the_case_ineligible_with_e_map(env):
    env.build()
    env.fakes.script = scripted(map_by_case={"c05": MAP_BAD, "c06": MAP_NONE})
    assert env.run() == 0
    cases_ = env.record()["cases"]
    for cid in ("c05", "c06"):
        assert cases_[cid]["status"] == "dropped" and cases_[cid]["rules"] == ["E-MAP"]
        assert cases_[cid]["mapping_reader"]["agrees"] is False
        assert cases_[cid]["leak_reader"]["names_key_option"] is False
    assert env.record()["counts"]["dropped"] == 2


def test_a_case_that_fails_both_readers_records_both_rule_ids(env):
    env.build()
    env.fakes.script = scripted(
        leak_by_case={"c07": LEAK_HIT}, map_by_case={"c07": MAP_BAD}
    )
    assert env.run() == 0
    assert env.record()["cases"]["c07"]["rules"] == ["E-LEAK-READER", "E-MAP"]


def test_the_mapping_reader_sees_the_owner_words_as_stored_and_the_leak_reader_does_not(
    env,
):
    env.build(["c01"])
    key_path = env.root / "keys" / "c01.key.json"
    key = json.loads(key_path.read_text(encoding="utf-8"))
    key["selection_label"] = (
        "Choose option three"  # a clicked answer: the label is owner_words
    )
    key_path.write_text(json.dumps(key), encoding="utf-8")
    env.fakes.script = scripted()
    assert (
        env.run() == 1
    )  # one case: below the 12 survivors; the calls are what is checked here
    mapping = next(c for c in env.fakes.calls if MAP_MARK in c.prompt)
    leak_call = next(c for c in env.fakes.calls if LEAK_MARK in c.prompt)
    assert OWNER.format(cid="c01") in mapping.prompt
    assert (
        "How large should the queue be?" in mapping.prompt and "o3:" in mapping.prompt
    )
    assert OWNER.format(cid="c01") not in leak_call.prompt


# ---------------------------------------------------------------- how a call is launched


def test_every_audit_call_goes_through_the_supervisor_launch_with_the_isolation_settings(
    env,
):
    env.build(STUDY_IDS)
    assert env.run() == 0
    assert len(env.fakes.calls) == N_CALLS
    for call in env.fakes.calls:
        assert (
            call.model == "claude-haiku-5-5" and call.kw["model"] == "claude-haiku-5-5"
        )
        assert call.kw["extra_args"] == [
            "--setting-sources", "user", "--tools", "", "--effort", case_audit.READER_EFFORT,
        ]  # fmt: skip
        assert call.env["CLAUDE_CODE_PLUGIN_DIRS"] == ""
        assert call.cwd_listing == [] and call.kw["max_turns"] == 1
        assert (
            call.kw["reviewer_profile"] is True
            and call.kw["output_format"] == "stream-json"
        )
    assert len(env.fakes.proxy_starts) == N_CALLS == len(env.fakes.proxy_stops)
    row = calls.read_calls(
        env.root / "preflight" / "c01" / "leak-reader" / "models.jsonl"
    )[0]
    assert row["role"] == "reader" and row["requested_model"] == "claude-haiku-5-5"
    assert row["status"] == "served"
    for arm in ("leak-reader", "mapping-reader"):
        folder = env.root / "preflight" / "c01" / arm
        for name in ("input.txt", "models.jsonl", "verdict.json", "prompt.sha256"):
            assert (folder / name).is_file(), (arm, name)


def test_the_audit_leaves_the_study_root_free_of_supervisor_files(env):
    env.build()
    assert env.run() == 0
    assert not (env.root / "run-state.json").exists()
    assert not (env.root / "supervisor.lock").exists()
    state = calls.read_run_state(env.root / "preflight" / calls.RUN_STATE_FILE)
    assert state["freeze_root"] == case_audit.FREEZE_ROOT
    assert len(state["calls"]) == N_CALLS


def test_the_run_stops_without_an_upstream(env, capsys):
    env.build()
    assert env.run(upstream=False) == 1
    assert "E-NO-UPSTREAM" in capsys.readouterr().err and not env.fakes.calls


def test_a_missing_study_folder_is_a_usage_error(env):
    assert (
        fk.invoke(case_audit.case_audit_main, ["--study", str(env.tmp / "nowhere")])
        == 2
    )
    assert fk.invoke(case_audit.case_audit_main, []) == 2


def test_a_study_without_cases_stops(env, capsys):
    assert env.run() == 1 and "E-NOTHING-AUDITED" in capsys.readouterr().err


# ---------------------------------------------------------------- the key rule


@pytest.fixture
def key_opens(monkeypatch):
    """Every open of a path under `keys/`, with the names of the functions on the stack."""
    seen: list[list[str]] = []

    def note(path: Any) -> None:
        if isinstance(path, int):
            return
        if cases.KEYS_DIRNAME in os.path.realpath(os.fspath(path)).split(os.sep):
            seen.append([f.function for f in inspect.stack()])

    real_open, real_os_open = builtins.open, os.open

    def spy_open(file, *a, **k):
        note(file)
        return real_open(file, *a, **k)

    def spy_os_open(path, *a, **k):
        note(path)
        return real_os_open(path, *a, **k)

    monkeypatch.setattr(builtins, "open", spy_open)
    real_path_open = Path.open

    def spy_path_open(self, *a, **k):
        note(self)
        return real_path_open(self, *a, **k)

    monkeypatch.setattr("io.open", spy_open)
    monkeypatch.setattr(os, "open", spy_os_open)
    # Python 3.10's Path.open reaches `io.open` through a reference bound at import, so the
    # patches above do not see `Path.read_text`; spy on Path.open as well.
    monkeypatch.setattr(Path, "open", spy_path_open)
    return seen


def test_no_key_byte_reaches_the_leak_readers_prompt(env, key_opens):
    env.build(["c01", "c02"])
    public = env.root / "cases" / "c01.public.json"
    key_opens.clear()
    prompt = case_audit.leak_reader_prompt(public)
    unit = case_audit.leak_reader_unit(env.root, public)
    assert key_opens == []  # the model-input functions never open keys/
    assert unit.prompt == prompt and unit.inputs == {"input.txt": prompt}
    owner = OWNER.format(cid="c01")
    assert (
        "Synthetic fact for c01" in prompt
        and "How large should the queue be?" in prompt
    )
    for secret in (owner, "human_option_id", "owner_words", "later_reversed"):
        assert secret not in prompt
    assert not leak.six_grams(owner) & leak.six_grams(prompt)
    assert "{{" not in prompt
    # only the supervisor-side functions open the key folder, and they do it on purpose
    key_opens.clear()
    case_audit.read_key(env.root, "c01")
    assert key_opens and any("read_key" in stack for stack in key_opens)


def test_no_leak_reader_call_of_a_whole_run_holds_key_bytes(env, key_opens):
    env.build()
    key_opens.clear()  # the study builder wrote the keys; only the audit is watched
    assert env.run() == 0
    leak_calls = [c for c in env.fakes.calls if LEAK_MARK in c.prompt]
    assert len(leak_calls) == len(STUDY_IDS)
    for call in leak_calls:
        argv_and_env = [*call.kw["extra_args"], *call.env.values()]
        for text in (call.prompt, *argv_and_env):
            assert "Choose option three" not in text
            assert "human_option_id" not in text and "owner_words" not in text
    # the only functions that opened keys/ are the registered key openers of this module
    allowed = {"read_key", "drop_case", "case_inputs_digest", "case_file_hashes"}
    assert key_opens and all(allowed & set(stack) for stack in key_opens)


def test_the_registry_entries_of_this_module_hold_the_key_rule():
    pkg = case_audit.__name__
    prompt, unit = f"{pkg}.leak_reader_prompt", f"{pkg}.leak_reader_unit"
    openers = [
        f"{pkg}.{n}" for n in ("read_key", "mapping_unit", "case_verdict", "drop_case")
    ]
    assert prompt in cases.MODEL_INPUT_PATH and unit in cases.MODEL_INPUT_PATH
    for dotted in openers:
        assert dotted in cases.KEY_OPENERS and dotted not in cases.MODEL_INPUT_PATH
        assert callable(getattr(case_audit, dotted.rpartition(".")[2]))
    assert not {prompt, unit} & set(cases.KEY_OPENERS)
    # the Task 4 guards, run against the registries as they stand now
    test_cases.test_registries_name_real_functions_and_do_not_overlap()
    test_cases.test_key_openers_are_outside_the_model_input_path()
    test_cases.test_key_openers_are_the_only_functions_that_open_the_key_folder()


def test_only_registered_openers_name_the_key_folder_in_this_module():
    tree = ast.parse(inspect.getsource(case_audit))
    found = set()
    for node in tree.body:
        if isinstance(node, ast.FunctionDef):
            for sub in ast.walk(node):
                hit = (
                    (
                        isinstance(sub, ast.Attribute)
                        and sub.attr in ("KEYS_DIRNAME", "load_key")
                    )
                    or (
                        isinstance(sub, ast.Name)
                        and sub.id in ("KEYS_DIRNAME", "load_key")
                    )
                    or (
                        isinstance(sub, ast.Constant)
                        and sub.value in ("keys", ".key.json")
                    )
                )
                if hit:
                    found.add(node.name)
        elif not isinstance(node, (ast.Import, ast.ImportFrom, ast.ClassDef)):
            for sub in ast.walk(node):
                assert not (
                    isinstance(sub, ast.Constant) and sub.value in ("keys", ".key.json")
                )
    registered = {
        d.rpartition(".")[2]
        for d in cases.KEY_OPENERS
        if d.startswith(case_audit.__name__)
    }
    assert found == {"read_key", "drop_case"} and found <= registered


def test_case_audit_is_imported_by_no_core_module():
    for name in test_layers.CORE:
        source = (test_layers.EVAL_DIR / f"{name}.py").read_text(encoding="utf-8")
        assert f"{test_layers.PKG}.case_audit" not in test_layers.imported_names(
            source
        ), name
    assert "case_audit" in test_layers.LIVE


# ---------------------------------------------------------------- a dropped case


def test_a_failed_case_is_dropped_with_no_replacement_and_its_files_are_found_at_four_paths(
    env,
):
    env.build()
    before = tree_bytes(env.root)
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})
    assert env.run() == 0
    dropped = env.root / "dropped" / "c02"
    assert (dropped / "cases" / "c02.public.json").is_file()
    assert (dropped / "requests" / "c02.json").is_file()
    assert (
        dropped / "excerpts" / "x01.txt"
    ).is_file()  # the files of excerpts/c02/, not the folder
    assert (dropped / "keys" / "c02.key.json").is_file()
    assert (dropped / "keys" / "c02.build.json").is_file()
    assert sorted(p.relative_to(dropped).parts[0] for p in dropped.rglob("*") if p.is_file()) == [
        "cases", "excerpts", "keys", "keys", "requests",
    ]  # fmt: skip
    # moved, never deleted: the same bytes, now at the new paths
    moved = {
        "cases/c02.public.json": "dropped/c02/cases/c02.public.json",
        "requests/c02.json": "dropped/c02/requests/c02.json",
        "excerpts/c02/x01.txt": "dropped/c02/excerpts/x01.txt",
        "keys/c02.key.json": "dropped/c02/keys/c02.key.json",
        "keys/c02.build.json": "dropped/c02/keys/c02.build.json",
    }
    for old, new in moved.items():
        assert not (env.root / old).exists()
        assert (env.root / new).read_bytes() == before[old]
    assert not (env.root / "excerpts" / "c02").exists()
    # no replacement and no renumbering: the other thirteen keep their ids and their bytes
    assert env.public_ids() == [c for c in STUDY_IDS if c != "c02"]
    after = tree_bytes(env.root)
    for rel, data in before.items():
        if rel not in moved:
            assert after[rel] == data, rel
    assert sorted((env.root / "requests").glob("*.json")) == [
        env.root / "requests" / f"{c}.json" for c in STUDY_IDS if c != "c02"
    ]
    # the record names the case, the rule id and the move
    rec = env.record()["cases"]["c02"]
    assert rec["status"] == "dropped" and rec["rules"] == ["E-LEAK-READER"]
    assert rec["moved"] == {
        "cases": ["c02.public.json"], "requests": ["c02.json"], "excerpts": ["x01.txt"],
        "keys": ["c02.build.json", "c02.key.json"],
    }  # fmt: skip
    assert rec["moved_to"] == "s1/dropped/c02"
    counts = env.record()["counts"]
    assert (
        counts["dropped"] == 1
        and counts["survivors"] == 13
        and counts["eligible_after"] == 13
    )


def test_guard_staged_catches_a_sentence_of_a_dropped_cases_key_quote_staged_elsewhere(
    env,
    repo,  # noqa: F811
):
    env.build()
    env.fakes.script = scripted(map_by_case={"c02": MAP_BAD})
    assert env.run() == 0
    assert not (
        env.root / "keys" / "c02.key.json"
    ).exists()  # a surviving-key scan cannot see it
    (repo / "scores.json").write_text(
        json.dumps({"note": f"a line\n{OWNER.format(cid='c02')}\nanother line"}),
        encoding="utf-8",
    )
    (repo / "other.md").write_text(
        "Pasted: Synthetic fact for c02: the queue holds 100 items.\n", encoding="utf-8"
    )
    git(repo, "add", "scores.json", "other.md")
    hits, staged, scanned = leak.guard_staged(env.root, repo)
    assert staged == 2 and scanned > 0
    assert any("dropped dropped/c02/keys/c02.key.json" in h for h in hits)
    assert any("dropped dropped/c02/excerpts/x01.txt" in h for h in hits)
    assert not any("key quote c03" in h or "excerpt excerpts/c03" in h for h in hits)
    assert not any("owner" in h or "queue" in h for h in hits)  # labels only, no text


def test_the_recount_stops_at_11_of_16_survivors_with_one_decision_line(env, capsys):
    ids = [f"c{n:02d}" for n in range(1, 17)]
    env.build(ids)
    env.fakes.script = scripted(map_by_case={c: MAP_BAD for c in ids[:5]})
    assert env.run() == 1
    out, err = capsys.readouterr()
    (line,) = decision_lines(out)
    assert "only 11 cases" in line and "n = 11" in line and "DECISION NEEDED" not in err
    record = env.record()
    assert record["counts"]["survivors"] == 11 and record["counts"]["dropped"] == 5
    assert (
        record["counts"]["eligible_before"] == 16
        and record["counts"]["eligible_after"] == 11
    )
    assert env.public_ids() == ids[5:]  # nothing was replaced or renumbered
    assert sorted(p.name for p in (env.root / "dropped").iterdir()) == ids[:5]


def test_the_recount_continues_at_12_of_16_survivors(env, capsys):
    ids = [f"c{n:02d}" for n in range(1, 17)]
    env.build(ids)
    env.fakes.script = scripted(leak_by_case={c: LEAK_HIT for c in ids[:4]})
    assert env.run() == 0
    out, _ = capsys.readouterr()
    assert not decision_lines(out) and "case-audit ok: 12 study cases survive" in out
    assert env.record()["counts"]["survivors"] == 12
    assert env.public_ids() == ids[4:]


def test_the_recount_reads_e_from_selection_json_when_the_root_has_one(env):
    env.build()
    (env.root / "selection.json").write_text(
        json.dumps({"eligible": 20}), encoding="utf-8"
    )
    env.fakes.script = scripted(map_by_case={"c01": MAP_BAD})
    assert env.run() == 0
    counts = env.record()["counts"]
    assert counts["eligible_before"] == 20 and counts["eligible_after"] == 19


# ---------------------------------------------------------------- the results files


def test_leak_audit_json_holds_ids_rule_ids_and_flags_only(env):
    env.build()
    env.fakes.script = scripted(
        leak_by_case={"c02": LEAK_HIT}, map_by_case={"c03": MAP_BAD}
    )
    assert env.run() == 0
    text = (env.root / "leak-audit.json").read_text(encoding="utf-8")
    assert (
        text
        == json.dumps(env.record(), indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    )
    for secret in (
        "Choose option three",
        "owner_words",
        "An invented sentence",
        "human_option_id",
        "o3",
    ):
        assert secret not in text
    for rec in env.record()["cases"].values():
        assert set(rec) >= {"status", "rules", "leak_reader", "mapping_reader", "moved"}
    assert set(env.record()) == {
        "schema",
        "study_id",
        "reader_model",
        "complete",
        "inputs_digest",
        "counts",
        "cases",
    }


def test_development_cases_are_audited_dropped_to_dev_dropped_and_recorded_in_the_pilot_root(
    env,
):
    env.build()
    make_cases(env.dev, DEV_IDS)
    env.fakes.script = scripted(
        leak_by_case={"c22": LEAK_HIT}, map_by_case={"c23": MAP_BAD}
    )
    assert env.run() == 0
    assert len(env.fakes.calls) == 2 * (len(STUDY_IDS) + len(DEV_IDS))
    # the study root keeps its own file, with no development case in it
    assert set(env.record()["cases"]) == set(STUDY_IDS)
    # the pilot root holds the development results and its own supervisor files
    pilot = env.record(env.pilot)
    assert set(pilot["cases"]) == set(DEV_IDS) and pilot["study_id"] == "s1-pilot"
    assert pilot["cases"]["c21"]["status"] == "passed"
    assert pilot["cases"]["c22"]["rules"] == ["E-LEAK-READER"]
    assert pilot["cases"]["c23"]["rules"] == ["E-MAP"]
    assert pilot["cases"]["c22"]["moved_to"] == "dev/dropped/c22"
    assert (env.pilot / "preflight" / "c21" / "leak-reader" / "verdict.json").is_file()
    assert (env.pilot / "preflight" / calls.RUN_STATE_FILE).is_file()
    for cid in ("c22", "c23"):
        dropped = env.dev / "dropped" / cid
        assert (dropped / "cases" / f"{cid}.public.json").is_file()
        assert (dropped / "requests" / f"{cid}.json").is_file()
        assert (dropped / "excerpts" / "x01.txt").is_file()
        assert (dropped / "keys" / f"{cid}.key.json").is_file()
        assert not (env.dev / "cases" / f"{cid}.public.json").exists()
    assert env.public_ids(env.dev) == [
        "c21"
    ]  # one survivor is fine for a development set
    assert not (env.root / "dropped").exists()


def test_a_study_that_stops_below_12_still_audits_the_development_cases(env, capsys):
    ids = [f"c{n:02d}" for n in range(1, 17)]
    env.build(ids)
    make_cases(env.dev, DEV_IDS)
    env.fakes.script = scripted(map_by_case={c: MAP_BAD for c in ids[:6]})
    assert env.run() == 1
    assert len(decision_lines(capsys.readouterr().out)) == 1
    assert set(env.record(env.pilot)["cases"]) == set(DEV_IDS)


# ---------------------------------------------------------------- resume


def test_a_second_run_launches_nothing_and_changes_nothing(env):
    env.build()
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})
    assert env.run() == 0
    launched, record = len(env.fakes.calls), (env.root / "leak-audit.json").read_bytes()
    files = tree_bytes(env.root)
    assert env.run() == 0
    assert len(env.fakes.calls) == launched  # no finished case is audited again
    assert (env.root / "leak-audit.json").read_bytes() == record
    assert tree_bytes(env.root) == files
    assert env.run() == 0 and len(env.fakes.calls) == launched


def test_a_run_stopped_before_the_drops_move_leaves_the_record_incomplete(
    env, monkeypatch
):
    """The decisions are written before any file moves; until the moves are done the record
    says `complete: false`, so freeze cannot accept a study that still holds a dropped case."""
    env.build()
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})

    def stop(case_root, case_id):
        raise RuntimeError("the machine stopped before the first move")

    real_drop = case_audit.drop_case
    monkeypatch.setattr(case_audit, "drop_case", stop)
    try:
        env.run()
    except RuntimeError:
        pass
    assert env.record()["complete"] is False
    assert (env.root / "cases" / "c02.public.json").is_file()  # nothing moved yet
    monkeypatch.setattr(case_audit, "drop_case", real_drop)
    assert env.run() == 0  # the rerun finishes the moves without a new call
    assert env.record()["complete"] is True
    assert not (env.root / "cases" / "c02.public.json").exists()


def test_a_case_added_while_the_readers_run_leaves_the_record_incomplete(env):
    """The record is complete only when every file now in the case folders is one the readers of
    this run were shown (the drops only remove files)."""
    env.build()
    added = []

    def add_a_case(call: fk.Call) -> None:
        if not added:
            added.append(True)
            make_cases(env.root, ["c30"])  # an operator adds a case mid-run

    env.fakes.on_start = add_a_case
    env.run()
    assert env.record()["complete"] is False
    assert (env.root / "cases" / "c30.public.json").is_file()


def test_a_file_removed_while_the_readers_run_leaves_the_record_incomplete(env):
    """A removal outside the drops (here a key build record of a case that stays) changes the
    input set the digest describes; the drops' own removals do not."""
    env.build()
    removed = []

    def remove_a_file(call: fk.Call) -> None:
        if not removed:
            victim = env.root / "keys" / "c02.build.json"
            victim.unlink(missing_ok=True)  # two readers can start at the same moment
            removed.append(victim)

    env.fakes.on_start = remove_a_file
    env.run()
    assert removed and env.record()["complete"] is False


def test_the_removals_a_drop_may_make_are_exactly_what_drop_case_moves():
    """`_file_of` must not accept a file `drop_case` leaves in place (a missing
    `requests/c01.notes` is a real removal), and must accept each file it moves."""
    ids = {"c01"}
    moved = [
        "requests/c01.json",
        "cases/c01.public.json",
        "keys/c01.key.json",
        "keys/c01.build.json",
        "excerpts/c01/x01.txt",
        "excerpts/c01/sub/x02.txt",
    ]
    kept = [
        "requests/c01.notes",
        "requests/c01.json.bak",
        "cases/c01.notes",
        "cases/c01.json",
        "cases/c01.public.json.bak",
        "excerpts/c01",  # the folder name alone is no file
        "excerpts/c02/x01.txt",
        "requests/c02.json",
        "keys/c010.key.json",
        "keys/c01",
        "requests/c01.json/extra",
    ]
    assert all(case_audit._file_of(rel, ids) for rel in moved)
    assert not any(case_audit._file_of(rel, ids) for rel in kept)


def test_a_run_stopped_between_calls_finishes_only_the_calls_that_were_not_done(env):
    env.build()
    started = []

    def stop_on_the_fifth(call: fk.Call) -> None:
        started.append(call.nth)
        if len(started) == 5:
            raise RuntimeError("the machine stopped")

    env.fakes.on_start = stop_on_the_fifth
    try:
        env.run()
    except RuntimeError:
        pass  # or the supervisor's own stop, which exits 1: either way the run did not finish
    env.fakes.on_start = None
    assert not (env.root / "leak-audit.json").exists()
    done = sorted(env.root.glob("preflight/*/*/verdict.json"))
    assert 0 < len(done) < N_CALLS
    launched = len(env.fakes.calls)
    assert env.run() == 0
    assert len(env.fakes.calls) - launched == N_CALLS - len(
        done
    )  # only the unfinished ones ran
    assert len(list(env.root.glob("preflight/*/*/verdict.json"))) == N_CALLS
    assert env.record()["counts"]["passed"] == N_CASES


def test_a_move_cut_short_is_finished_on_the_next_run_and_no_file_moves_twice(
    env, monkeypatch
):
    env.build()
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})
    before = tree_bytes(env.root)
    real, moves = os.replace, []

    def flaky(src, dst, *a, **k):
        if "dropped" in str(dst):
            moves.append(str(dst))
            if len(moves) == 4:
                raise OSError("disk went away")
        return real(src, dst, *a, **k)

    monkeypatch.setattr(os, "replace", flaky)
    with pytest.raises(OSError):
        env.run()
    monkeypatch.setattr(os, "replace", real)
    assert len(moves) == 4
    # the decision was written before any file moved; the public file moves last, so the case
    # is still listed and was not replaced
    assert env.record()["cases"]["c02"]["status"] == "dropped"
    assert env.record()["cases"]["c02"]["moved"] is None
    assert (env.root / "cases" / "c02.public.json").exists()
    launched = len(env.fakes.calls)
    assert env.run() == 0
    assert len(env.fakes.calls) == launched  # not audited again
    rec = env.record()["cases"]["c02"]
    assert rec["moved"] == {
        "cases": ["c02.public.json"], "requests": ["c02.json"], "excerpts": ["x01.txt"],
        "keys": ["c02.build.json", "c02.key.json"],
    }  # fmt: skip
    for old, new in {
        "cases/c02.public.json": "dropped/c02/cases/c02.public.json",
        "requests/c02.json": "dropped/c02/requests/c02.json",
        "excerpts/c02/x01.txt": "dropped/c02/excerpts/x01.txt",
        "keys/c02.key.json": "dropped/c02/keys/c02.key.json",
        "keys/c02.build.json": "dropped/c02/keys/c02.build.json",
    }.items():
        assert (
            not (env.root / old).exists()
            and (env.root / new).read_bytes() == before[old]
        )
    assert env.public_ids() == [c for c in STUDY_IDS if c != "c02"]


def test_a_case_already_in_dropped_is_not_audited_again(env):
    env.build()
    env.fakes.script = scripted(leak_by_case={"c02": LEAK_HIT})
    assert env.run() == 0
    # a later run whose fake would now PASS c02 still leaves it dropped, with no new call
    env.fakes.script = scripted()
    launched = len(env.fakes.calls)
    assert env.run() == 0
    assert (
        len(env.fakes.calls) == launched
        and env.record()["cases"]["c02"]["status"] == "dropped"
    )
    assert not (env.root / "cases" / "c02.public.json").exists()


# ---------------------------------------------------------------- a reader that cannot answer


def test_a_reply_that_is_not_the_expected_json_leaves_the_case_unaudited_and_exits_1(
    env, capsys
):
    env.build()
    env.fakes.script = scripted(
        leak_by_case={
            "c03": "I think the answer is o3.",
            "c04": json.dumps({"already_chosen": "o9", "quote": ""}),
        },
        map_by_case={"c02": MAP_BAD},
    )
    assert env.run() == 1
    _, err = capsys.readouterr()
    assert "E-READER-INVALID" in err and "2 case(s)" in err
    record = env.record()
    assert record["complete"] is False and record["counts"]["unaudited"] == 2
    assert (
        record["cases"]["c03"]["status"]
        == record["cases"]["c04"]["status"]
        == "unaudited"
    )
    assert record["cases"]["c03"]["leak_reader"]["parsed"] is False
    assert (
        record["cases"]["c02"]["status"] == "dropped"
    )  # a clear failure elsewhere still drops
    assert (env.root / "cases" / "c03.public.json").exists()  # an unaudited case stays


def test_an_invalid_reader_call_leaves_the_case_unaudited(env, capsys):
    env.build()

    def script(call: fk.Call) -> fk.Reply:
        reply = scripted()(call)
        if LEAK_MARK in call.prompt and "Synthetic fact for c05:" in call.prompt:
            return fk.Reply(
                reply.text, served=["some-other-model"]
            )  # the wrong model was served
        return reply

    env.fakes.script = script
    assert env.run() == 1
    assert "E-READER-INVALID" in capsys.readouterr().err
    assert env.record()["cases"]["c05"]["status"] == "unaudited"
    verdict = json.loads(
        (env.root / "preflight/c05/leak-reader/verdict.json").read_text()
    )
    assert verdict["valid"] is False and verdict["parsed"] is False


def test_the_reply_parsers_accept_only_the_expected_shapes():
    ids = ["o1", "o2", "o3"]
    ok = case_audit.parse_leak_reply(LEAK_HIT, ids)
    assert ok == {
        "parsed": True,
        "already_chosen": "o3",
        "quote_present": True,
        "missing": False,
    }
    assert case_audit.parse_leak_reply(NO_LEAK, ids)["quote_present"] is False
    no_missing = case_audit.parse_leak_reply(
        '{"already_chosen":"NONE","quote":""}', ids
    )
    assert no_missing["parsed"] is True and no_missing["missing"] is None
    for bad in (
        "",
        "not json",
        "[1]",
        '{"already_chosen":"o7","quote":""}',
        '{"already_chosen":"o1","quote":3}',
        '{"already_chosen":"o1","quote":"a","quote":"b"}',
    ):
        assert case_audit.parse_leak_reply(bad, ids)["parsed"] is False, bad
    assert case_audit.parse_mapping_reply(MAP_OK, ids) == {
        "parsed": True,
        "option_id": "o3",
    }
    assert case_audit.parse_mapping_reply(MAP_NONE, ids)["option_id"] == "NONE"
    for bad in ("", "{}", '{"option_id":"o4"}', "plain words"):
        assert case_audit.parse_mapping_reply(bad, ids)["parsed"] is False, bad


def test_the_prompt_slots_are_filled_in_one_pass():
    template = judge.leak_audit_prompts()["mapping_reader"]
    out = case_audit._fill(
        template,
        {"QUESTION": "ask {{ANSWER}}?", "OPTIONS": "o1: a", "ANSWER": "zzwordszz"},
    )
    assert "ask {{ANSWER}}?" in out and out.count("zzwordszz") == 1


# ---------------------------------------------------------------- freeze after a drop


def test_after_one_drop_freeze_accepts_n_equal_to_the_survivors_and_refuses_one_more(
    tmp_path,
    proc,  # noqa: F811
    monkeypatch,
):
    fakes = fk.Fakes()
    fakes.delay = 0
    deps = fakes.deps(tmp_path)
    monkeypatch.setattr(case_audit, "make_deps", lambda: deps)
    monkeypatch.setattr(case_audit, "MIN_SURVIVORS", 3)  # a four-case study
    fenv = make_env(tmp_path)
    ids = ["c01", "c02", "c03", "c04"]
    make_cases(fenv.private, ids)
    (fenv.private / "leak-audit.json").unlink()  # the placeholder of make_env
    fakes.script = scripted(leak_by_case={"c03": LEAK_HIT})
    code = fk.invoke(
        case_audit.case_audit_main,
        ["--study", str(fenv.private), "--upstream", fk.UPSTREAM],
    )
    assert code == 0 and len(fakes.calls) == 8
    assert sorted(p.name for p in (fenv.private / "cases").glob("*.public.json")) == [
        "c01.public.json",
        "c02.public.json",
        "c04.public.json",
    ]
    edit_json(fenv.study / "study.json", lambda c: c.update(n=4, E=4))
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(fenv)
    assert code_of(exc) == "E-FREEZE-INPUT" and "(3)" in str(exc.value)
    edit_json(fenv.study / "study.json", lambda c: c.update(n=3, E=3))
    manifest = do_freeze(fenv)
    assert manifest["counts"]["n"] == 3
    items = {i["path_or_opaque_id"] for i in manifest["items"] if i["group"] == "cases"}
    assert "leak-audit.json" in items and "cases/c04.public.json" in items
    assert "cases/c03.public.json" not in items and "keys/c03.key.json" not in items
    assert not any(i.startswith(("excerpts/c03", "dropped")) for i in items)


# ---------------------------------------------------------------- the unknown-command layer test


def test_the_cli_forwards_case_audit_to_this_module():
    cli = importlib.import_module(f"{test_layers.PKG}.cli")
    assert "case-audit" in cli.eval_group.commands
