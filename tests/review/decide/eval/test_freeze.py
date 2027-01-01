"""Tests for freeze, verify, the committed manifest and frozen-copy execution (Task 11).

Synthetic studies only: invented case text, invented keys, a throwaway study key, fake
`panel resolve` and `claude --version` output. No live model call. The git tests build a
temporary repository with plain `subprocess` (allowed in this test file only).
"""

from __future__ import annotations

import ast
import hashlib
import hmac
import json
import os
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from types import SimpleNamespace

import pytest

FIX = Path(__file__).resolve().parent / "fixtures"
sys.path.insert(0, str(FIX))

import synthetic_study as syn  # noqa: E402
from click.testing import CliRunner  # noqa: E402

from superclaude.cli.main import main  # noqa: E402
from superclaude.cli.review.decide.eval import _proc, cases, freeze  # noqa: E402
from superclaude.cli.review.panel import sha256_json  # noqa: E402

REAL = freeze.PACKAGE_ROOT
REAL_RUN = _proc.run_readonly
V0_TEXT = (FIX / "v0-prompt-synthetic.md").read_text(encoding="utf-8")
KEY = bytes(range(32))  # a throwaway study key, never a real one
NOW = "2026-03-01T00:00:00Z"
EVAL = "cli/review/decide/eval"
STATS_FROZEN = f"frozen/superclaude/{EVAL}/stats.py"
ARMS = {
    "schema": "decide-eval-arms/1",
    "arms": [
        {
            "arm_id": "v0-t1b",
            "kind": "v0",
            "panel_template": "@decide-eval-solo-t1b",
            "resolve_args": {"env": "gateway", "run_id": "synthetic-s1"},
            "config": "v0",
            "effort": "high",
        },
        {
            "arm_id": "panel-small3",
            "kind": "v0-panel",
            "panel_template": "@decide-eval-small3",
            "resolve_args": {
                "env": "gateway",
                "run_id": "synthetic-s1",
                "strict_distinct": True,
                "hard_exclude_class": ["gpt", "muse"],
            },
            "config": "v0",
            "effort": "high",
            "chair": "first",
        },
    ],
}
PLAN = (
    "# Plan\n\n- bootstrap_seed: 917\n- bootstrap_n: 200\n- comparable_fraction: 0.9\n"
    '- wide_margin_bad_ratio: 0.75\n- wide_margin_consistency: "no lower"\n'
)
STUDY = {
    "study_id": "synthetic-s1",
    "repeats": 3,
    "proxy_slots": 3,
    "pilot": False,
    "E": 3,
    "n": 3,  # the three case files make_env builds
    "supersedes": None,
    "judges": [
        {"id": "J1", "model": "synthetic-judge-1", "effort": "high"},
        {"id": "J2", "model": "synthetic-judge-2", "effort": "high"},
    ],
}


def put(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def edit_json(path: Path, fn) -> None:
    obj = json.loads(path.read_text(encoding="utf-8"))
    fn(obj)
    path.write_text(json.dumps(obj), encoding="utf-8")


@dataclass
class Env:
    study: Path
    private: Path
    probes: Path
    pkg: Path
    repo: Path
    home: Path


def make_env(root: Path, *, study: Path | None = None, pilot: bool = False) -> Env:
    """A package tree, a study folder, a private root and a home, all synthetic."""
    repo = root / "repo"
    pkg = repo / "src" / "superclaude"
    shutil.copytree(
        REAL / "cli/review/decide",
        pkg / "cli/review/decide",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    for tpl in (REAL / "cli/review/data").glob("review-panel.decide-eval-*.json"):
        put(pkg / "cli/review/data" / tpl.name, tpl.read_text(encoding="utf-8"))
    put(pkg / "__init__.py", '__version__ = "9.9.9"\n')
    put(pkg / "cli/pipeline/process.py", "# synthetic launcher\n")
    put(pkg / freeze.V0_REL, V0_TEXT)
    put(repo / ".claude" / freeze.V0_REL, V0_TEXT)
    put(pkg / freeze.PROXY_REL, "# synthetic proxy\n")
    put(repo / "uv.lock", "# synthetic lock\n")
    home = root / "home"
    put(home / ".claude" / freeze.V0_REL, V0_TEXT)

    study = study or root / "study"
    private = root / "data" / "s1"
    probes = root / "data" / "probes"
    cfg = dict(STUDY, pilot=pilot)
    if pilot:
        cfg.pop("E"), cfg.pop("judges")
    put(study / "study.json", json.dumps(cfg))
    put(study / "arms.json", json.dumps(ARMS))
    put(study / "analysis-plan.md", PLAN)
    private.mkdir(parents=True)
    (private / "study.key").write_bytes(KEY)
    for n in (1, 2, 3):
        cid = f"c{n:02d}"
        syn.write_case(private, cid)
        public = cases.load_public(private / "cases" / f"{cid}.public.json")
        request = cases.build_request(
            public, config="v0", output_dir=private / "out" / cid
        )
        cases.write_json(private / "requests" / f"{cid}.json", request)
    audit = {"synthetic": "audit", "c01": "NONE", "complete": True}
    audit["inputs_digest"] = freeze.case_inputs_digest(private)
    put(private / "leak-audit.json", json.dumps(audit))
    put(private / "excluded.jsonl", '{"rule": "E1"}\n{"rule": "E1"}\n{"rule": "E7"}\n')
    if not pilot:
        for pid in ("p01", "p02"):
            put(probes / f"{pid}.json", json.dumps({"probe_id": pid, "label": "o1"}))
    return Env(study, private, probes, pkg, repo, home)


class Proc:
    """A stand-in for `_proc.run_readonly`: panel resolve, `claude --version`, git HEAD."""

    def __init__(self) -> None:
        self.version = "2.1.351 (Claude Code)"
        self.head = "a" * 40
        self.models = {
            "solo-t1b": ["claude-sonnet-5-5"],
            "small3": ["claude-haiku-5-5", "glm-5.4", "qwen4-max"],
        }
        self.calls: list[list[str]] = []

    def __call__(self, argv, *, cwd=None, timeout=60):
        self.calls.append(list(argv))
        done = subprocess.CompletedProcess
        if argv[:4] == ["superclaude", "review", "panel", "resolve"]:
            name = argv[argv.index("--template") + 1].rsplit("decide-eval-", 1)[1]
            reviewers = [
                {"model": m, "slot_id": f"s{i}"}
                for i, m in enumerate(self.models[name.removesuffix(".json")])
            ]
            body = {
                "environment": argv[argv.index("--env") + 1],
                "reviewers": reviewers,
            }
            return done(argv, 0, json.dumps(body), "")
        if argv == ["claude", "--version"]:
            if self.version is None:
                raise FileNotFoundError("claude")
            return done(argv, 0, self.version + "\n", "")
        if argv[:3] == ["git", "rev-parse", "HEAD"]:
            return done(argv, 0, self.head + "\n", "")
        return REAL_RUN(argv, cwd=cwd, timeout=timeout)


@pytest.fixture
def proc(monkeypatch):
    fake = Proc()
    monkeypatch.setattr(_proc, "run_readonly", fake)
    # the fake panel seats GLM, which a real freeze refuses
    monkeypatch.setattr(freeze, "OUT_OF_TESTING", ())
    return fake


def reaudit(env: Env) -> None:
    """Stand in for a new case-audit after the test changed the case files."""
    path = env.private / "leak-audit.json"
    audit = json.loads(path.read_text(encoding="utf-8"))
    audit["inputs_digest"] = freeze.case_inputs_digest(env.private)
    put(path, json.dumps(audit))


def do_freeze(env: Env, **kw):
    return freeze.freeze_study(
        env.study, env.private, probes_dir=env.probes, package_root=env.pkg,
        repo_root=env.repo, home=env.home, now=NOW, **kw,
    )  # fmt: skip


def do_verify(env: Env, **kw):
    return freeze.verify_study(
        env.study, env.private, probes_dir=env.probes, package_root=env.pkg,
        repo_root=env.repo, home=env.home, **kw,
    )  # fmt: skip


@pytest.fixture
def frozen(tmp_path, proc):
    env = make_env(tmp_path)
    return env, do_freeze(env)


def code_of(exc: pytest.ExceptionInfo) -> str:
    return exc.value.code


# ---------------------------------------------------------------- the manifest


def test_freeze_writes_the_manifest_resolved_files_and_frozen_copies(frozen):
    env, manifest = frozen
    assert manifest["schema"] == "decide-eval-freeze/2"
    assert manifest["study_id"] == "synthetic-s1" and manifest["frozen_at"] == NOW
    assert set(manifest["group_hashes"]) == {"cases", "scorers"}
    assert set(manifest["arm_hashes"]) == {"v0-t1b", "panel-small3"}
    assert json.loads((env.study / "freeze.json").read_text()) == manifest
    # root is the canonical hash of every other field; it is the freeze_root.
    assert manifest["root"] == sha256_json(
        {k: v for k, v in manifest.items() if k != "root"}
    )
    for aid, models in (
        ("v0-t1b", ["claude-sonnet-5-5"]),
        ("panel-small3", ["claude-haiku-5-5", "glm-5.4", "qwen4-max"]),
    ):
        resolved = json.loads((env.study / "resolved" / f"{aid}.json").read_text())
        assert [r["model"] for r in resolved["reviewers"]] == models
    f = env.private / "frozen"
    assert (f / "frozen_entry.py").is_file() and (
        f / "v0-prompt.md"
    ).read_text() == V0_TEXT
    assert (f / "proxy" / "local-gateway-alias-proxy.py").is_file()
    assert (f / f"superclaude/{EVAL}/score.py").read_bytes() == (
        env.pkg / EVAL / "score.py"
    ).read_bytes()
    assert (f / "superclaude/__init__.py").read_text() != (
        REAL / "__init__.py"
    ).read_text()
    assert manifest["counts"] == {"E": 3, "n": 3, "exclusions": {"E1": 2, "E7": 1}}
    assert do_verify(env)["root"] == manifest["root"]


def test_groups_hold_what_fr_a_080_lists(frozen):
    _, manifest = frozen
    ids = {
        g: {i["path_or_opaque_id"] for i in manifest["items"] if i["group"] == g}
        for g in ("cases", "scorers", "arm:panel-small3", "arm:v0-t1b")
    }
    assert {
        "cases/c01.public.json",
        "excerpts/c01/x01.txt",
        "keys/c01.key.json",
        "requests/c01.json",
        "leak-audit.json",
        "case_order",
        "counts",
    } <= ids["cases"]
    assert {
        "probes/p01.json",
        "study/analysis-plan.md",
        "study.json#judges",
        f"frozen/superclaude/{EVAL}/judge.py",
        f"frozen/superclaude/{EVAL}/stats.py",
        f"frozen/superclaude/{EVAL}/score.py",
        f"frozen/superclaude/{EVAL}/calls.py",
        f"frozen/superclaude/{EVAL}/cases.py",
        f"frozen/superclaude/{EVAL}/data/judge-prompt.md",
        "frozen/frozen_entry.py",
    } <= ids["scorers"]
    assert not any(i.endswith("chair-prompt.md") for i in ids["scorers"])
    assert {
        "arms.json#panel-small3",
        "resolved/panel-small3.json",
        "frozen/templates/panel-small3.json",
        "frozen/v0-prompt.md",
        f"frozen/superclaude/{EVAL}/data/chair-prompt.md",
        "study.json#repeats",
    } <= ids["arm:panel-small3"]
    assert not any(i.endswith("chair-prompt.md") for i in ids["arm:v0-t1b"])


def test_digest_kinds_and_hmac_value(frozen):
    env, manifest = frozen
    by = {i["path_or_opaque_id"]: i for i in manifest["items"] if i["group"] == "cases"}
    path = env.private / "cases" / "c02.public.json"
    want = hmac.new(
        KEY, freeze.canon(json.loads(path.read_text())), hashlib.sha256
    ).hexdigest()
    assert by["cases/c02.public.json"]["digest"] == want
    assert by["cases/c02.public.json"]["digest_kind"] == "hmac-sha256-json"
    assert by["excerpts/c02/x01.txt"]["digest_kind"] == "hmac-sha256"
    assert freeze.canon({"b": 1, "a": [2]}) == b'{"a":[2],"b":1}'
    assert hashlib.sha256(freeze.canon({"b": 1})).hexdigest() == sha256_json({"b": 1})
    kinds = {
        i["digest_kind"] for i in manifest["items"] if i["group"].startswith("arm:")
    }
    assert kinds <= {"sha256", "sha256-json"}


def test_committed_manifest_holds_only_hashes_counts_and_opaque_ids(frozen, tmp_path):
    env, manifest = frozen
    text = (env.study / "freeze.json").read_text(encoding="utf-8")
    for secret in (
        "How large should the queue be?",
        "Synthetic fact for c01",
        "Synthetic invented owner words",
        KEY.hex(),
        str(env.private),
    ):
        assert secret not in text
    for item in manifest["items"]:
        assert len(item["digest"]) == 64 and set(item["digest"]) <= set(
            "0123456789abcdef"
        )
        if item["digest_kind"].startswith("hmac"):
            assert freeze._OPAQUE_RE.fullmatch(item["path_or_opaque_id"])
    assert freeze.committed_view(manifest) == manifest
    out = freeze.write_committed_manifest(env.study, tmp_path / "public")
    assert json.loads(out.read_text()) == manifest and out.name == "freeze.json"


def test_committed_view_refuses_text_in_the_manifest(frozen):
    _, manifest = frozen
    for tamper in (
        lambda m: m["items"][0].update(
            path_or_opaque_id="cases/the owner chose o2.json", digest_kind="hmac-sha256"
        ),
        lambda m: m["items"][0].update(digest="the owner chose o2"),
        lambda m: m["counts"]["exclusions"].update({"the owner chose o2": 1}),
        lambda m: m["environment"].update(
            claude_code_version="the owner chose o2 on the queue question again"
        ),
        lambda m: m.pop("counts"),
    ):
        bad = json.loads(json.dumps(manifest))
        tamper(bad)
        with pytest.raises(freeze.FreezeError) as exc:
            freeze.committed_view(bad)
        assert code_of(exc) == "E-COMMITTED-VIEW"


def test_the_study_key_is_created_0600_and_never_written_out(tmp_path, proc):
    env = make_env(tmp_path)
    (env.private / "study.key").unlink()
    manifest = do_freeze(env)
    key_path = env.private / "study.key"
    key = key_path.read_bytes()
    assert len(key) == 32 and (key_path.stat().st_mode & 0o777) == 0o600
    for path in (env.study / "freeze.json", *(env.study / "resolved").glob("*.json")):
        assert (
            key.hex() not in path.read_text()
            and key.decode("latin-1") not in path.read_text()
        )
    assert manifest["items"] and do_verify(env)["root"] == manifest["root"]


# ---------------------------------------------------------------- hashes change in the right group


def variant(tmp_path, proc, mutate=None):
    """Freeze a fresh study at the same paths, with `mutate(env, proc)` applied first."""
    env = make_env(tmp_path / "w")
    if mutate:
        mutate(env, proc)
        if (env.private / "leak-audit.json").is_file():
            try:
                reaudit(env)
            except (
                ValueError
            ):  # a mutation that wrote an unreadable audit stays as written
                pass
    manifest = do_freeze(env)
    shutil.rmtree(tmp_path / "w")
    return {
        **{f"group:{k}": v for k, v in manifest["group_hashes"].items()},
        **{f"arm:{k}": v for k, v in manifest["arm_hashes"].items()},
    }


def m_case_file(e, p):
    put(e.private / "excerpts/c02/x01.txt", "edited excerpt text")


def m_key_file(e, p):
    edit_json(e.private / "keys/c01.key.json", lambda k: k.update(human_option_id="o2"))


def m_request(e, p):
    edit_json(e.private / "requests/c03.json", lambda r: r.update(config="v1"))


def m_leak_audit(e, p):
    put(e.private / "leak-audit.json", json.dumps({"changed": True, "complete": True}))


def m_exclusions(e, p):
    put(e.private / "excluded.jsonl", '{"rule": "E1"}\n')


def m_scorer(e, p):
    f = e.pkg / EVAL / "stats.py"
    f.write_text(f.read_text() + "\n# edited scorer\n")


def m_probe(e, p):
    edit_json(e.probes / "p01.json", lambda o: o.update(label="o2"))


def m_judges(e, p):
    edit_json(
        e.study / "study.json", lambda c: c["judges"][0].update(model="other-judge")
    )


def m_ratio(e, p):
    put(
        e.study / "analysis-plan.md",
        PLAN.replace("wide_margin_bad_ratio: 0.75", "wide_margin_bad_ratio: 0.70"),
    )


def m_consistency(e, p):
    put(e.study / "analysis-plan.md", PLAN.replace('"no lower"', '"strictly higher"'))


def m_arm_field(e, p):
    edit_json(e.study / "arms.json", lambda a: a["arms"][1].update(effort="medium"))


def m_v0_prompt(e, p):
    for base in (e.pkg, e.repo / ".claude"):
        f = base / freeze.V0_REL
        f.write_text(f.read_text() + "One more line.\n")


def m_chair(e, p):
    f = e.pkg / EVAL / "data/chair-prompt.md"
    f.write_text(f.read_text() + "\nedited chair paragraph\n")


def m_repeats(e, p):
    edit_json(e.study / "study.json", lambda c: c.update(repeats=5))


def m_resolution(e, p):
    p.models["small3"] = ["claude-haiku-5-5", "glm-5.4", "other-model"]


def m_template(e, p):
    f = e.pkg / "cli/review/data/review-panel.decide-eval-solo-t1b.json"
    f.write_text(f.read_text().replace("Decide eval", "Changed eval"))


ONLY_CASES = {"group:cases"}
ONLY_SCORERS = {"group:scorers"}
BOTH_ARMS = {"arm:v0-t1b", "arm:panel-small3"}


@pytest.mark.parametrize(
    ("mutate", "changed"),
    [
        (m_case_file, ONLY_CASES),
        (m_key_file, ONLY_CASES),
        (m_request, ONLY_CASES),
        (m_leak_audit, ONLY_CASES),
        (m_exclusions, ONLY_CASES),
        (m_scorer, ONLY_SCORERS),
        (m_probe, ONLY_SCORERS),
        (m_judges, ONLY_SCORERS),
        (m_ratio, ONLY_SCORERS),  # OWNER-2: wide_margin_bad_ratio
        (m_consistency, ONLY_SCORERS),  # OWNER-2: wide_margin_consistency
        (m_arm_field, {"arm:panel-small3"}),
        (m_v0_prompt, BOTH_ARMS),
        (m_chair, {"arm:panel-small3"}),
        (m_repeats, BOTH_ARMS),
        (m_resolution, {"arm:panel-small3"}),
        (m_template, {"arm:v0-t1b"}),
    ],
    ids=lambda v: v.__name__ if callable(v) else "-".join(sorted(v)),
)
def test_a_change_moves_exactly_the_right_hash(tmp_path, proc, mutate, changed):
    base = variant(tmp_path, proc)
    after = variant(tmp_path, proc, mutate)
    assert {k for k in base if base[k] != after[k]} == changed


def test_an_unchanged_rerun_gives_the_same_hashes(tmp_path, proc):
    assert variant(tmp_path, proc) == variant(tmp_path, proc)


# ---------------------------------------------------------------- verify


def mismatch(env: Env, **kw) -> str:
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env, **kw)
    assert code_of(exc) == "E-FREEZE-MISMATCH"
    return str(exc.value)


def test_verify_names_a_changed_frozen_scorer(frozen):
    env, _ = frozen
    f = env.private / STATS_FROZEN
    f.write_text(f.read_text() + "# edited after freeze\n")
    assert f"changed {STATS_FROZEN} [scorers]" in mismatch(env)


def test_verify_names_a_changed_case_a_missing_file_and_an_unlisted_file(frozen):
    env, _ = frozen
    edit_json(
        env.private / "cases/c02.public.json",
        lambda c: c.update(cutoff_at="2026-02-02T00:00:00Z"),
    )
    (env.private / "excerpts/c03/x01.txt").unlink()
    put(env.private / "keys/c01.later.txt", "extra synthetic file")
    text = mismatch(env)
    assert "changed cases/c02.public.json [cases]" in text
    assert "missing excerpts/c03/x01.txt [cases]" in text
    assert "unlisted keys/c01.later.txt [cases]" in text
    assert "edited" not in text and "2026-02-02" not in text  # names only, no content


def test_verify_names_a_changed_arm_item_and_a_resolution(frozen):
    env, _ = frozen
    edit_json(env.study / "arms.json", lambda a: a["arms"][0].update(effort="low"))
    edit_json(
        env.study / "resolved/panel-small3.json",
        lambda r: r.update(review_kind="re-review"),
    )
    text = mismatch(env)
    assert "changed arms.json#v0-t1b [arm:v0-t1b]" in text
    assert "changed resolved/panel-small3.json [arm:panel-small3]" in text


def test_verify_detects_an_altered_manifest(frozen):
    env, manifest = frozen
    forged = dict(manifest, root="0" * 64)
    (env.study / "freeze.json").write_text(json.dumps(forged))
    assert "altered root" in mismatch(env)
    forged = dict(
        manifest,
        group_hashes={
            "cases": "1" * 64,
            "scorers": manifest["group_hashes"]["scorers"],
        },
    )
    (env.study / "freeze.json").write_text(json.dumps(forged))
    assert "altered group_hashes" in mismatch(env)


def test_verify_needs_the_study_key(frozen):
    env, _ = frozen
    (env.private / "study.key").unlink()
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env)
    assert code_of(exc) == "E-STUDY-KEY"
    (env.private / "study.key").write_bytes(
        b"short"
    )  # a key that is not 32 bytes keeps its code too
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env)
    assert code_of(exc) == "E-STUDY-KEY"


# A deleted, unreadable or invalid input after the freeze is an E-FREEZE-MISMATCH line that
# names the item, never one of the freeze-time codes (E-NO-LEAK-AUDIT, E-FREEZE-INPUT, ...).
INVALID = "{not json, SECRETWORD"


def t_audit_deleted(e):
    (e.private / "leak-audit.json").unlink()


def t_audit_invalid(e):
    put(e.private / "leak-audit.json", INVALID)


def t_key_invalid(e):
    put(e.private / "keys/c01.key.json", INVALID)


def t_scorer_deleted(e):
    (e.private / STATS_FROZEN).unlink()


def t_entry_deleted(e):
    (e.private / "frozen/frozen_entry.py").unlink()


def t_template_deleted(e):
    (e.private / "frozen/templates/panel-small3.json").unlink()


def t_resolved_deleted(e):
    (e.study / "resolved/panel-small3.json").unlink()


def t_resolved_invalid(e):
    put(e.study / "resolved/panel-small3.json", INVALID)


def t_plan_deleted(e):
    (e.study / "analysis-plan.md").unlink()


def t_probes_gone(e):
    shutil.rmtree(e.probes)


def t_cases_gone(e):
    shutil.rmtree(e.private / "cases")


def t_judges_gone(e):
    edit_json(e.study / "study.json", lambda c: c.pop("judges"))


def t_exclusions_invalid(e):
    put(e.private / "excluded.jsonl", INVALID + "\n")


def t_study_deleted(e):
    (e.study / "study.json").unlink()


def t_arms_deleted(e):
    (e.study / "arms.json").unlink()


@pytest.mark.parametrize(
    ("tamper", "line"),
    [
        (t_audit_deleted, "missing leak-audit.json [cases]"),
        (t_audit_invalid, "changed leak-audit.json [cases]"),
        (t_key_invalid, "changed keys/c01.key.json [cases]"),
        (t_scorer_deleted, f"missing {STATS_FROZEN} [scorers]"),
        (t_entry_deleted, "missing frozen/frozen_entry.py [scorers]"),
        (
            t_template_deleted,
            "missing frozen/templates/panel-small3.json [arm:panel-small3]",
        ),
        (t_resolved_deleted, "missing resolved/panel-small3.json [arm:panel-small3]"),
        (t_resolved_invalid, "changed resolved/panel-small3.json [arm:panel-small3]"),
        (t_plan_deleted, "missing study/analysis-plan.md [scorers]"),
        (t_probes_gone, "missing probes/p01.json [scorers]"),
        (t_cases_gone, "missing cases/c01.public.json [cases]"),
        (t_judges_gone, "missing study.json#judges [scorers]"),
        (t_exclusions_invalid, "changed counts [cases]"),
        (t_study_deleted, "study.json is missing or not valid JSON"),
        (t_arms_deleted, "arms.json is missing or not valid JSON"),
    ],
    ids=lambda v: v.__name__ if callable(v) else None,
)
def test_verify_gives_a_mismatch_naming_the_item_for_a_deleted_or_invalid_input(
    frozen, tamper, line
):
    env, _ = frozen
    tamper(env)
    text = mismatch(env)
    assert line in text
    assert (
        "secretword" not in text.lower() and KEY.hex() not in text
    )  # names only, no content


def test_verify_lists_every_unbuildable_item_in_one_run(frozen):
    env, _ = frozen
    for tamper in (
        t_audit_deleted,
        t_key_invalid,
        t_resolved_deleted,
        t_plan_deleted,
        t_entry_deleted,
    ):
        tamper(env)
    edit_json(
        env.private / "cases/c02.public.json",
        lambda c: c.update(cutoff_at="2026-02-02T00:00:00Z"),
    )
    text = mismatch(env)
    for line in (
        "missing leak-audit.json [cases]",
        "changed keys/c01.key.json [cases]",
        "missing resolved/panel-small3.json [arm:panel-small3]",
        "missing study/analysis-plan.md [scorers]",
        "missing frozen/frozen_entry.py [scorers]",
        "changed cases/c02.public.json [cases]",
    ):
        assert text.count(line) == 1, (
            line
        )  # each item once, a lost item is not also reported by the diff
    assert text.startswith("6 item(s) differ from freeze.json")


def test_verify_names_a_private_file_with_a_non_opaque_name_only_by_a_hash(frozen):
    env, _ = frozen
    put(env.private / "keys/the-owner-said-yes.txt", "x")
    text = mismatch(env)
    assert "unlisted file with name sha256 " in text and "[cases]" in text
    assert "owner" not in text and "yes" not in text


def test_freeze_keeps_the_specific_codes_where_verify_says_mismatch(tmp_path, proc):
    env = make_env(tmp_path)
    (env.private / "leak-audit.json").unlink()
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-NO-LEAK-AUDIT"
    # The collectors alone (no `lost` list, the freeze path) refuse with their own codes too.
    args = (
        KEY,
        env.study,
        env.private,
        env.probes,
        json.loads((env.study / "study.json").read_text()),
    )
    arms = freeze.load_arms(env.study)
    with pytest.raises(freeze.FreezeError) as exc:
        freeze.collect_items(*args, arms)
    assert code_of(exc) == "E-NO-LEAK-AUDIT"
    lost: freeze.Lost = []
    freeze.collect_items(*args, arms, lost)  # the verify path records it instead
    assert "missing leak-audit.json [cases]" in [line for _, line in lost]


def test_freeze_refuses_an_incomplete_or_unreadable_case_audit(tmp_path, proc):
    """A case-audit reader that gave no valid answer, or a record without `"complete": true`,
    is never frozen."""
    env = make_env(tmp_path)
    good = json.loads((env.private / "leak-audit.json").read_text(encoding="utf-8"))
    for text in (
        json.dumps({**good, "complete": False}),
        json.dumps({k: v for k, v in good.items() if k != "complete"}),
        json.dumps({**good, "complete": "yes"}),
        json.dumps(["not", "an", "object"]),
        INVALID,
    ):
        put(env.private / "leak-audit.json", text)
        with pytest.raises(freeze.FreezeError) as exc:
            do_freeze(env)
        assert code_of(exc) == "E-LEAK-AUDIT-INCOMPLETE"
    put(env.private / "leak-audit.json", json.dumps(good))
    assert do_freeze(env)["root"]  # a complete audit freezes


def test_freeze_refuses_an_audit_written_for_other_case_files(tmp_path, proc):
    """A case edited or added after case-audit makes the audit stale: freeze refuses it."""
    env = make_env(tmp_path)
    request = env.private / "requests" / "c01.json"
    original = request.read_text(encoding="utf-8")
    request.write_text(original + " ", encoding="utf-8")
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-LEAK-AUDIT-STALE"
    request.write_text(original, encoding="utf-8")
    key = next((env.private / "keys").glob("c01.*"))
    key_text = key.read_text(encoding="utf-8")
    key.write_text(key_text + " ", encoding="utf-8")  # a key edited after the audit
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-LEAK-AUDIT-STALE"
    key.write_text(key_text, encoding="utf-8")
    syn.write_case(env.private, "c04")  # a case added after the audit
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-LEAK-AUDIT-STALE"


def test_freeze_refuses_a_request_that_differs_from_its_public_case(tmp_path, proc):
    """An edited public case with the old prebuilt request would be audited as one question and
    put to the arms as another."""
    env = make_env(tmp_path)
    request = env.private / "requests" / "c01.json"
    original = json.loads(request.read_text(encoding="utf-8"))
    changed = json.loads(request.read_text(encoding="utf-8"))
    changed["decisions"][0]["question"] = "A different question entirely?"
    put(request, json.dumps(changed))
    reaudit(
        env
    )  # the audit covers the files as they now are: only the mismatch is left
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-REQUEST-MISMATCH"
    request.unlink()
    reaudit(env)
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-REQUEST-MISMATCH"
    put(request, json.dumps(original))
    reaudit(env)
    assert do_freeze(env)["root"]


def test_an_environment_change_is_reported_and_never_fails_verify(frozen, proc):
    env, manifest = frozen
    proc.version, proc.head = "9.9.9 (Claude Code)", "b" * 40
    (env.repo / "uv.lock").write_text("# changed lock\n")
    f = env.pkg / EVAL / "runner.py"
    f.write_text(f.read_text() + "\n# changed launcher\n")
    (env.home / ".claude" / freeze.V0_REL).write_text("another installed copy\n")
    put(env.home / ".claude/skills/sc-decide-protocol/SKILL.md", "installed skill\n")
    edit_json(env.study / "study.json", lambda c: c.update(proxy_slots=4))
    result = do_verify(env)
    assert result["root"] == manifest["root"]
    changed = {line.split(":")[0] for line in result["environment_changes"]}
    assert {
        "claude_code_version",
        "git_head",
        "uv_lock",
        "launchers.runner.py",
        "primitives.v0_prompt_home",
        "primitives.skill_home",
        "proxy_slots",
    } <= changed
    assert not any("cases" in c or "scorers" in c for c in changed)


def test_the_environment_record_lists_what_fr_a_086_names(frozen):
    _, manifest = frozen
    env = manifest["environment"]
    assert (
        env["claude_code_version"] == "2.1.351 (Claude Code)"
        and env["git_head"] == "a" * 40
    )
    assert env["superclaude_version"] == "9.9.9" and env["proxy_slots"] == 3
    assert env["uv_lock"] and env["proxy_copy"]
    assert env["primitives"]["v0_prompt_home"] == env["primitives"]["v0_prompt_package"]
    assert set(env["launchers"]) == {
        "runner.py", "evidence.py", "process.py",
        "runner_env.py", "runner_supervisor.py", "runner_judge.py",
        "proxy.py", "decide_arm.py", "case_view.py", "runner_decide.py",
    }  # fmt: skip
    assert all(env["launchers"].values())


@pytest.mark.parametrize(
    "name", ["runner_env.py", "runner_supervisor.py", "runner_judge.py"]
)
def test_a_changed_runner_module_is_reported_and_never_gates_verify(frozen, name):
    env, _ = frozen
    f = env.pkg / EVAL / name
    f.write_text(f.read_text() + "\n# changed runner module\n")
    result = do_verify(env)
    assert any(
        line.startswith(f"launchers.{name}:") for line in result["environment_changes"]
    )


def test_freeze_takes_n_equal_to_the_case_files_and_hashes_it(frozen):
    _, manifest = frozen
    by = {(i["group"], i["path_or_opaque_id"]) for i in manifest["items"]}
    assert ("cases", "study.json#n") in by and ("scorers", "study.json#pilot") in by
    assert manifest["counts"]["n"] == 3


def test_freeze_with_n_16_and_16_case_files_succeeds(tmp_path, proc):
    env = make_env(tmp_path)
    for n in range(4, 17):
        cid = f"c{n:02d}"
        syn.write_case(env.private, cid)
        public = cases.load_public(env.private / "cases" / f"{cid}.public.json")
        request = cases.build_request(
            public, config="v0", output_dir=env.private / "out" / cid
        )
        cases.write_json(env.private / "requests" / f"{cid}.json", request)
    edit_json(env.study / "study.json", lambda c: c.update(n=16, E=16))
    reaudit(env)
    manifest = do_freeze(env)
    assert manifest["counts"]["n"] == 16
    assert do_verify(env)["root"] == manifest["root"]


@pytest.mark.parametrize(
    "bad", [15, None, True, "3"], ids=["fewer", "missing", "bool", "string"]
)
def test_freeze_refuses_an_n_that_is_not_the_number_of_case_files(tmp_path, proc, bad):
    env = make_env(tmp_path)
    if bad is None:
        edit_json(env.study / "study.json", lambda c: c.pop("n"))
    else:
        edit_json(env.study / "study.json", lambda c: c.update(n=bad))
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-FREEZE-INPUT" and "study.json n" in str(exc.value)
    assert (
        not (env.study / "freeze.json").exists()
        and not (env.private / "frozen").exists()
    )


def test_freeze_refuses_an_n_that_differs_from_the_case_files_for_a_pilot_too(
    tmp_path, proc
):
    env = make_env(tmp_path, pilot=True)
    edit_json(env.study / "study.json", lambda c: c.update(n=2))
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-FREEZE-INPUT"


def test_a_pilot_may_leave_n_out_and_may_carry_judges(tmp_path, proc):
    env = make_env(tmp_path, pilot=True)
    edit_json(
        env.study / "study.json",
        lambda c: (c.pop("n"), c.update(judges=STUDY["judges"])),
    )
    manifest = do_freeze(env)
    assert any(i["path_or_opaque_id"] == "study.json#judges" for i in manifest["items"])
    assert do_verify(env)["root"] == manifest["root"]


@pytest.mark.parametrize(
    "bad", [[], {"id": "J1"}, [{"id": "J1", "model": "m"}], ["J1"]]
)
def test_freeze_refuses_judges_that_are_not_id_model_effort_rows(tmp_path, proc, bad):
    env = make_env(tmp_path)
    edit_json(env.study / "study.json", lambda c: c.update(judges=bad))
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-FREEZE-INPUT"


def test_a_changed_n_after_the_freeze_is_a_mismatch_naming_the_item(frozen):
    env, _ = frozen
    edit_json(env.study / "study.json", lambda c: c.update(n=4))
    assert "changed study.json#n [cases]" in mismatch(env)


@pytest.mark.parametrize("study_pilot", [False, True])
def test_a_flipped_pilot_flag_after_the_freeze_is_a_mismatch_naming_the_item(
    tmp_path, proc, study_pilot
):
    env = make_env(tmp_path, pilot=study_pilot)
    do_freeze(env)
    edit_json(env.study / "study.json", lambda c: c.update(pilot=not study_pilot))
    assert "changed study.json#pilot [scorers]" in mismatch(env)


def test_a_fact_that_is_not_a_version_is_kept_only_as_a_hash(tmp_path, proc):
    assert freeze._fact("2.1.351 (Claude Code)") == "2.1.351 (Claude Code)"
    assert freeze._fact(None) is None and freeze._fact("a" * 40) == "a" * 40
    odd = freeze._fact("some free text the owner wrote")
    assert odd.startswith("unparsed-") and "owner" not in odd
    proc.version = "Claude Code build of the queue decision"
    manifest = do_freeze(make_env(tmp_path))
    assert manifest["environment"]["claude_code_version"].startswith("unparsed-")


def test_a_missing_claude_binary_is_an_unknown_fact_not_an_error(tmp_path, proc):
    proc.version = None
    env = make_env(tmp_path)
    assert do_freeze(env)["environment"]["claude_code_version"] is None
    assert do_verify(env)["environment_changes"] == []


# ---------------------------------------------------------------- refusals


def test_freeze_refuses_without_a_leak_audit(tmp_path, proc):
    env = make_env(tmp_path)
    (env.private / "leak-audit.json").unlink()
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-NO-LEAK-AUDIT"
    assert (
        not (env.study / "freeze.json").exists()
        and not (env.private / "frozen").exists()
    )
    assert not (env.study / "resolved").exists()


def test_freeze_refuses_when_the_v0_prompt_copies_differ(tmp_path, proc):
    env = make_env(tmp_path)
    copy = env.repo / ".claude" / freeze.V0_REL
    copy.write_text(V0_TEXT + "drift\n")
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-V0-PROMPT" and "make sync-dev" in str(exc.value)
    assert (
        not (env.study / "freeze.json").exists()
        and not (env.private / "frozen").exists()
    )
    copy.unlink()
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-V0-PROMPT"


def test_the_home_copy_is_recorded_and_never_gates(tmp_path, proc):
    env = make_env(tmp_path)
    (env.home / ".claude" / freeze.V0_REL).write_text("a different installed copy\n")
    manifest = do_freeze(env)
    assert (
        manifest["environment"]["primitives"]["v0_prompt_home"]
        != manifest["environment"]["primitives"]["v0_prompt_package"]
    )
    shutil.rmtree(env.home / ".claude")
    assert do_verify(env)["environment_changes"]  # reported, not failed


def test_a_second_freeze_is_refused(frozen):
    env, _ = frozen
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-ALREADY-FROZEN"


def m_no_e(e, p):
    edit_json(e.study / "study.json", lambda c: c.pop("E"))


def m_no_judges(e, p):
    edit_json(e.study / "study.json", lambda c: c.pop("judges"))


def m_no_probes(e, p):
    shutil.rmtree(e.probes)


def m_no_plan(e, p):
    (e.study / "analysis-plan.md").unlink()


def m_no_cases(e, p):
    shutil.rmtree(e.private / "cases")


def m_odd_name(e, p):
    put(e.private / "keys/the-owner-said-yes.txt", "x")


def m_outside_import(e, p):
    f = e.pkg / EVAL / "score.py"
    f.write_text(f.read_text() + "\nimport superclaude.cli.pipeline.process\n")


def m_bad_arm_kind(e, p):
    edit_json(e.study / "arms.json", lambda a: a["arms"][0].update(kind="other"))


@pytest.mark.parametrize(
    ("mutate", "code"),
    [
        (m_no_e, "E-FREEZE-INPUT"),
        (m_no_judges, "E-FREEZE-INPUT"),
        (m_no_probes, "E-NO-PROBES"),
        (m_no_plan, "E-NO-PLAN"),
        (m_no_cases, "E-NO-CASES"),
        (m_odd_name, "E-FREEZE-INPUT"),
        (m_outside_import, "E-FREEZE-INPUT"),
        (m_bad_arm_kind, "E-FREEZE-INPUT"),
    ],
    ids=lambda v: v.__name__ if callable(v) else v,
)
def test_freeze_refuses_incomplete_or_unfreezable_inputs(tmp_path, proc, mutate, code):
    env = make_env(tmp_path)
    mutate(env, proc)
    reaudit(env)
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == code
    # A refused freeze leaves nothing behind, so it can be run again after the fix.
    assert (
        not (env.study / "freeze.json").exists()
        and not (env.private / "frozen").exists()
    )
    assert not (env.study / "resolved").exists() or not list(
        (env.study / "resolved").glob("*.json")
    )


def test_a_pilot_study_needs_no_probes_judges_or_e(tmp_path, proc):
    env = make_env(tmp_path, pilot=True)
    manifest = do_freeze(env)
    assert manifest["counts"]["E"] is None
    assert do_verify(env)["root"] == manifest["root"]


def test_the_private_root_inside_a_checkout_is_refused_first(tmp_path, proc, capsys):
    env = make_env(tmp_path)
    (tmp_path / "data" / ".git").mkdir()
    with pytest.raises(SystemExit) as exc:
        do_freeze(env)
    assert exc.value.code == 1 and "E-PRIVATE-ROOT" in capsys.readouterr().err
    assert not (env.study / "freeze.json").exists()
    with pytest.raises(SystemExit):
        do_verify(env)


# ---------------------------------------------------------------- the order proof (M16)


def git(cwd: Path, *args: str, date: str | None = None) -> None:
    env = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null")
    if date:
        env.update(GIT_COMMITTER_DATE=date, GIT_AUTHOR_DATE=date)
    subprocess.run(
        ["git", "-c", "user.name=t", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false", *args],
        cwd=cwd, env=env, check=True, capture_output=True,
    )  # fmt: skip


def git_study(tmp_path: Path, *, pilot: bool = False) -> Env:
    repo = tmp_path / "gitrepo"
    repo.mkdir()
    git(repo, "init", "-q")
    return make_env(tmp_path / "w", study=repo / "studies" / "s1", pilot=pilot)


def commit(env: Env, date: str) -> None:
    git(env.study.parents[1], "add", "-A")
    git(env.study.parents[1], "commit", "-q", "-m", "freeze", date=date)


def scored_call(
    env: Env, started: str, where: str = "runs/v0-t1b/c01/run-1/eval"
) -> None:
    put(env.private / where / "timing.json", json.dumps({"started_at": started}))


def test_verify_passes_on_an_uncommitted_manifest_without_the_flag(tmp_path, proc):
    env = git_study(tmp_path)
    do_freeze(env)
    assert do_verify(env)["root"]
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env, require_committed=True)
    assert code_of(exc) == "E-NOT-COMMITTED"


def test_require_committed_passes_when_committed_before_every_scored_call(
    tmp_path, proc
):
    env = git_study(tmp_path)
    do_freeze(env)
    commit(env, "2026-01-01T00:00:00Z")
    scored_call(env, "2026-01-02T00:00:00Z")
    scored_call(env, "2026-01-03T00:00:00Z", "runs/v0-t1b/c02/run-1/eval")
    assert do_verify(env, require_committed=True)["root"]


def test_require_committed_fails_when_committed_after_a_scored_call(tmp_path, proc):
    env = git_study(tmp_path)
    do_freeze(env)
    commit(env, "2026-01-05T00:00:00Z")
    scored_call(env, "2026-01-02T00:00:00Z")
    scored_call(env, "2026-01-09T00:00:00Z", "runs/v0-t1b/c02/run-1/eval")
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env, require_committed=True)
    assert code_of(exc) == "E-FREEZE-ORDER"
    assert "2026-01-02T00:00:00Z" in str(exc.value) and "2026-01-05T00:00:00Z" in str(
        exc.value
    )
    assert do_verify(env)["root"]  # without the flag the commit time is not looked at


def test_require_committed_passes_with_no_scored_call_yet(tmp_path, proc):
    env = git_study(tmp_path)
    do_freeze(env)
    commit(env, "2026-01-05T00:00:00Z")
    assert do_verify(env, require_committed=True)["root"]
    # a smoke call under preflight/ is not a scored call
    scored_call(env, "2025-12-01T00:00:00Z", "preflight/smoke-1/eval")
    assert do_verify(env, require_committed=True)["root"]


def test_require_committed_fails_when_the_manifest_changed_after_the_commit(
    tmp_path, proc
):
    env = git_study(tmp_path)
    do_freeze(env)
    commit(env, "2026-01-01T00:00:00Z")
    path = env.study / "freeze.json"
    path.write_text(path.read_text() + "\n")
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env, require_committed=True)
    assert code_of(exc) == "E-NOT-COMMITTED"


def test_a_pilot_study_has_no_scored_call(tmp_path, proc):
    env = git_study(tmp_path, pilot=True)
    do_freeze(env)
    commit(env, "2026-01-05T00:00:00Z")
    scored_call(env, "2026-01-02T00:00:00Z")
    assert do_verify(env, require_committed=True)["root"]


def test_an_unreadable_started_at_fails_closed(tmp_path, proc):
    env = git_study(tmp_path)
    do_freeze(env)
    commit(env, "2026-01-01T00:00:00Z")
    scored_call(env, "yesterday")
    with pytest.raises(freeze.FreezeError) as exc:
        do_verify(env, require_committed=True)
    assert code_of(exc) == "E-FREEZE-ORDER"


# ---------------------------------------------------------------- _proc and the CLI


def test_commands_go_through_the_real_allow_list(tmp_path, monkeypatch):
    seen: list[list[str]] = []

    def fake_run(argv, **kw):
        seen.append(list(argv))
        if argv[:4] == ["superclaude", "review", "panel", "resolve"]:
            return subprocess.CompletedProcess(
                argv, 0, json.dumps({"reviewers": [{"model": "m1"}]}), ""
            )
        return subprocess.CompletedProcess(argv, 0, "x1\n", "")

    monkeypatch.setattr(
        _proc, "subprocess", SimpleNamespace(run=fake_run)
    )  # the real run_readonly stays
    env = make_env(tmp_path)
    do_freeze(env)
    do_verify(env)
    resolves = [
        a for a in seen if a[:4] == ["superclaude", "review", "panel", "resolve"]
    ]
    assert len(resolves) == 2
    small3 = next(a for a in resolves if "@decide-eval-small3" in a)
    assert small3[small3.index("--env") + 1] == "gateway"
    assert small3[small3.index("--run-id") + 1] == "synthetic-s1"
    assert "--strict-distinct" in small3
    assert [
        small3[i + 1] for i, a in enumerate(small3) if a == "--hard-exclude-class"
    ] == ["gpt", "muse"]
    assert ["claude", "--version"] in seen and ["git", "rev-parse", "HEAD"] in seen
    for argv in seen:
        _proc.check_allowed(argv)
    assert {a[0] for a in seen} == {"superclaude", "claude", "git"}


def test_a_failing_panel_resolve_stops_the_freeze(tmp_path, monkeypatch):
    def fake_run(argv, **kw):
        return subprocess.CompletedProcess(argv, 1, "", "no such template\n")

    monkeypatch.setattr(_proc, "subprocess", SimpleNamespace(run=fake_run))
    env = make_env(tmp_path)
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-RESOLVE" and not (env.study / "freeze.json").exists()


def test_the_cli_routes_freeze_and_verify(tmp_path, proc, monkeypatch):
    env = make_env(tmp_path)
    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
    args = [
        "--study",
        str(env.study),
        "--private",
        str(env.private),
        "--probes-dir",
        str(env.probes),
    ]
    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
    out = run("freeze", *args, "--committed-out", str(tmp_path / "pub"))
    assert out.exit_code == 0, out.output
    summary = json.loads(out.output.strip().splitlines()[-1])
    assert (tmp_path / "pub" / "freeze.json").is_file() and KEY.hex() not in out.output
    ok = run("verify", *args)
    assert ok.exit_code == 0 and f"verify ok root={summary['root']}" in ok.output
    f = env.private / STATS_FROZEN
    f.write_text(f.read_text() + "# edited\n")
    bad = run("verify", *args)
    assert (
        bad.exit_code == 1
        and "E-FREEZE-MISMATCH" in bad.output
        and STATS_FROZEN in bad.output
    )
    again = run("freeze", *args)
    assert again.exit_code == 1 and "E-ALREADY-FROZEN" in again.output


def test_the_cli_prints_environment_changes_and_exits_0(tmp_path, proc, monkeypatch):
    env = make_env(tmp_path)
    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
    monkeypatch.setattr(Path, "home", classmethod(lambda cls: env.home))
    args = [
        "--study",
        str(env.study),
        "--private",
        str(env.private),
        "--probes-dir",
        str(env.probes),
    ]
    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
    assert run("freeze", *args).exit_code == 0
    proc.version = "3.0.0 (Claude Code)"
    out = run("verify", *args)
    assert (
        out.exit_code == 0
        and "claude_code_version: 2.1.351 (Claude Code) -> 3.0.0 (Claude Code)"
        in out.output
    )


def test_the_cli_verify_exits_1_with_a_mismatch_for_a_deleted_leak_audit(
    tmp_path, proc, monkeypatch
):
    env = make_env(tmp_path)
    monkeypatch.setattr(freeze, "PACKAGE_ROOT", env.pkg)
    args = [
        "--study",
        str(env.study),
        "--private",
        str(env.private),
        "--probes-dir",
        str(env.probes),
    ]
    run = lambda *a: CliRunner().invoke(main, ["review", "decide", "eval", *a])  # noqa: E731
    assert run("freeze", *args).exit_code == 0
    (env.private / "leak-audit.json").unlink()
    bad = run("verify", *args)
    assert bad.exit_code == 1 and "E-FREEZE-MISMATCH" in bad.output
    assert (
        "missing leak-audit.json [cases]" in bad.output
        and "E-NO-LEAK-AUDIT" not in bad.output
    )


def test_a_study_can_name_its_own_probes_folder(tmp_path, proc):
    env = make_env(tmp_path)
    own = env.probes.parent / "probes-own"
    env.probes.rename(own)
    cfg = json.loads((env.study / "study.json").read_text())
    (env.study / "study.json").write_text(
        json.dumps({**cfg, "probes_dir": "probes-own"})
    )
    kw = dict(package_root=env.pkg, repo_root=env.repo, home=env.home)
    manifest = freeze.freeze_study(env.study, env.private, now=NOW, **kw)
    assert "probes/p01.json" in {i["path_or_opaque_id"] for i in manifest["items"]}
    assert freeze.verify_study(env.study, env.private, **kw)["root"] == manifest["root"]
    (own / "p01.json").write_text(json.dumps({"probe_id": "p01", "label": "o2"}))
    with pytest.raises(freeze.FreezeError) as exc:
        freeze.verify_study(env.study, env.private, **kw)
    assert code_of(
        exc
    ) == "E-FREEZE-MISMATCH" and "changed probes/p01.json [scorers]" in str(exc.value)


def test_the_default_probes_folder_and_a_bad_probes_dir(tmp_path):
    private = tmp_path / "data" / "s1"
    assert freeze.probes_folder(private, {}) == tmp_path / "data" / "probes"
    assert (
        freeze.probes_folder(private, {"probes_dir": "probes-x"})
        == tmp_path / "data" / "probes-x"
    )
    for bad in ("../x", "a/b", "", 3):
        with pytest.raises(freeze.FreezeError):
            freeze.probes_folder(private, {"probes_dir": bad})


# ---------------------------------------------------------------- layer and registry


def test_the_real_scorer_closure_holds_no_live_module():
    closure = freeze.scorer_closure(REAL)
    leaf = {name.rpartition(".")[2] for name in closure}
    assert {
        "score",
        "judge",
        "cases",
        "calls",
        "stats",
        "leak",
        "contract",
        "_proc",
    } <= leaf
    assert not leaf & {"runner", "evidence", "proxy", "case_audit"}
    assert all(n.startswith("superclaude.cli.review.decide") for n in closure)


def test_freeze_imports_no_live_module_and_no_subprocess():
    names = set()
    for node in ast.walk(ast.parse(Path(freeze.__file__).read_text(encoding="utf-8"))):
        if isinstance(node, ast.Import):
            names.update(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.add(node.module or "")
            names.update(f"{node.module}.{a.name}" for a in node.names)
            assert node.level == 0
    pkg = "superclaude.cli.review.decide.eval"
    live = {f"{pkg}.{m}" for m in ("runner", "evidence", "proxy", "case_audit")}
    assert not names & (live | {"subprocess", "superclaude.cli.pipeline.process"})
    assert "run_readonly" in Path(freeze.__file__).read_text(encoding="utf-8")
    compile(freeze.ENTRY_SOURCE, "frozen_entry.py", "exec")


def test_the_key_openers_are_registered_and_not_on_the_model_input_path():
    for name in ("freeze_study", "verify_study", "collect_case_items", "_hmac_file"):
        dotted = f"{freeze.__name__}.{name}"
        assert dotted in cases.KEY_OPENERS and callable(getattr(freeze, name))
        assert dotted not in cases.MODEL_INPUT_PATH


# ---------------------------------------------------------------- frozen-copy execution


def run_entry(entry: Path, *args: str, cwd: Path) -> dict:
    env = {
        k: v
        for k, v in os.environ.items()
        if k not in ("PYTHONPATH", "VIRTUAL_ENV", "PYTHONHOME")
    }
    done = subprocess.run(
        ["uv", "run", "--no-project", "python", str(entry), *args],
        cwd=cwd, env=env, capture_output=True, text=True, timeout=300,
    )  # fmt: skip
    assert done.returncode == 0, done.stderr
    return json.loads(done.stdout.strip().splitlines()[-1])


def score_args(study: Path, public: Path) -> list[str]:
    return [
        "score", "--study", str(study), "--freeze-root", syn.FREEZE_ROOT,
        "--calibration-passed", "--isolation-ok", "--public-dir", str(public),
        "--now", "2026-02-02T00:00:00Z",
    ]  # fmt: skip


def score_study(root: Path) -> Path:
    return syn.make_study(
        root, n_cases=2, arms=("v0-t1b",), picks={}, plan_file=True,
        verdicts={(1, "o1-vs-o3"): syn.agree("o1")},
    )  # fmt: skip


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH")
def test_the_frozen_copy_runs_unchanged_after_the_repository_copy_is_edited(
    tmp_path, proc
):
    env = make_env(tmp_path / "w")
    do_freeze(env)
    entry = env.private / "frozen" / "frozen_entry.py"
    frozen_dir = (env.private / "frozen").resolve()

    first = run_entry(
        entry,
        *score_args(score_study(tmp_path / "a"), tmp_path / "a-pub"),
        cwd=tmp_path,
    )
    # Break the repository copy of a scorer and of the entry's own sibling after the freeze.
    stats = env.pkg / EVAL / "stats.py"
    stats.write_text(
        'raise RuntimeError("the repository copy was edited after freeze")\n'
        + stats.read_text()
    )
    second = run_entry(
        entry,
        *score_args(score_study(tmp_path / "b"), tmp_path / "b-pub"),
        cwd=tmp_path,
    )

    assert (
        second["scores"] == first["scores"]
        and first["scores"]["schema"] == "decide-eval-scores/2"
    )
    assert first["scores"]["freeze_root"] == syn.FREEZE_ROOT
    for out in (first, second):
        files = [Path(m).resolve() for m in out["modules"]]
        assert len(files) >= 8 and all(f.is_relative_to(frozen_dir) for f in files), (
            files
        )
        assert Path(out["frozen_dir"]).resolve() == frozen_dir
    # The frozen copy is the hashed file: it is still the pre-edit text, and verify passes.
    assert "raise RuntimeError" not in (env.private / STATS_FROZEN).read_text()
    assert do_verify(env)[
        "root"
    ]  # verify hashes the frozen copy, so the source edit is no mismatch
    assert not list(frozen_dir.rglob("__pycache__"))
    # The same scores come out of the repository code at freeze time.
    from superclaude.cli.review.decide.eval import score

    direct = score.score_study(
        score_study(tmp_path / "c"), syn.FREEZE_ROOT, calibration_passed=True,
        isolation_ok=True, public_dir=tmp_path / "c-pub", now="2026-02-02T00:00:00Z",
    )  # fmt: skip
    assert json.loads(json.dumps(direct)) == first["scores"]


@pytest.mark.skipif(shutil.which("uv") is None, reason="uv is not on PATH")
def test_the_entry_lists_its_modules_from_the_frozen_folder(tmp_path, proc):
    env = make_env(tmp_path / "w")
    do_freeze(env)
    out = run_entry(env.private / "frozen" / "frozen_entry.py", "modules", cwd=tmp_path)
    frozen_dir = (env.private / "frozen").resolve()
    assert out["modules"] and all(
        Path(m).resolve().is_relative_to(frozen_dir) for m in out["modules"]
    )


# ---------------------------------------------------------------- frozen/ integrity (issue 1770)


def test_verify_reports_every_added_file_and_link_under_frozen(frozen, tmp_path):
    env, _ = frozen
    root = env.private / "frozen"
    put(root / "json.py", "raise SystemExit\n")
    put(root / "superclaude/extra.so", "x")
    put(root / "superclaude/cli/__pycache__/x.cpython-312.pyc", "x")
    (tmp_path / "elsewhere").mkdir()
    (root / "superclaude/linked").symlink_to(tmp_path / "elsewhere")
    text = mismatch(env)
    for name in (
        "json.py",
        "superclaude/extra.so",
        "superclaude/cli/__pycache__/x.cpython-312.pyc",
        "superclaude/linked",
    ):
        assert f"unlisted frozen/{name} [frozen]" in text


def test_an_untouched_freeze_without_a_panel_arm_verifies_after_a_source_edit(
    tmp_path, proc
):
    env = make_env(tmp_path)
    put(env.study / "arms.json", json.dumps({**ARMS, "arms": ARMS["arms"][:1]}))
    do_freeze(env)
    for rel in ("eval/score.py", "eval/leak.py"):
        source = env.pkg / "cli/review/decide" / rel
        source.write_text(source.read_text() + "\n# edited after the freeze\n")
    assert do_verify(env)["root"]


def test_a_refused_committed_view_leaves_no_frozen_folder(tmp_path, proc, monkeypatch):
    env = make_env(tmp_path)

    def refuse(manifest):
        raise freeze.FreezeError("not hash-only", "E-COMMITTED-VIEW")

    monkeypatch.setattr(freeze, "committed_view", refuse)
    with pytest.raises(freeze.FreezeError):
        do_freeze(env)
    assert not (env.private / "frozen").exists()
    assert not list((env.study / "resolved").glob("*"))


def test_freeze_refuses_a_seat_that_is_out_of_all_testing(tmp_path, proc, monkeypatch):
    env = make_env(tmp_path)
    monkeypatch.setattr(
        freeze, "OUT_OF_TESTING", ("glm-5.4",)
    )  # the fake panel seats it
    with pytest.raises(freeze.FreezeError) as exc:
        do_freeze(env)
    assert code_of(exc) == "E-ARMS" and "glm-5.4" in str(exc.value)
    assert not (env.private / "frozen").exists()


def test_verify_still_lists_every_item_when_frozen_is_gone(frozen):
    env, _ = frozen
    shutil.rmtree(env.private / "frozen")
    (env.private / "excerpts/c03/x01.txt").unlink()
    text = mismatch(env)
    assert "missing excerpts/c03/x01.txt [cases]" in text
    assert "cannot be listed" not in text


def test_verify_reports_a_broken_link_named_like_a_module_as_unlisted(frozen):
    env, _ = frozen
    (env.private / "frozen/superclaude/gone.py").symlink_to("/nowhere")
    assert "unlisted frozen/superclaude/gone.py [frozen]" in mismatch(env)
