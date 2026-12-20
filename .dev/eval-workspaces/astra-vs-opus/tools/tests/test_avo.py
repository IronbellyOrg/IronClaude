"""Tests for the astra-vs-opus eval tools. No test calls a live model.

Run: uv run pytest .dev/eval-workspaces/astra-vs-opus/tools/tests -v
"""
# ruff: noqa: N802  (S(...) is a tiny series builder used in a table-like test)
from __future__ import annotations

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOLS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(TOOLS))
import avo  # noqa: E402


# ---------------------------------------------------------------- Task 1: prepare
def test_prepare_restores_inputs_and_hashes_match(tmp_path):
    sums = avo.prepare(tmp_path)
    assert len(sums) == 6  # 3 plans x (candidate.md, source.md); answer keys live under keys/, not inputs/
    for short, pid in avo.PLANS:
        gt = (tmp_path / "keys" / pid / "ground-truth.json").read_bytes()
        assert hashlib.sha256(gt).hexdigest() == avo.GT_SHA256[short]
        cand = (tmp_path / "inputs" / pid / "candidate.md").read_bytes()
        assert hashlib.sha256(cand).hexdigest().startswith(avo.CAND_SHA_PREFIX[short])
        assert (tmp_path / "inputs" / pid / "source.md").is_file()
    tmpl = json.loads((tmp_path / "keys" / "resolution-template.json").read_text())
    assert len(tmpl["reviewers"]) == 1


def test_prepare_is_idempotent(tmp_path):
    avo.prepare(tmp_path)
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    avo.prepare(tmp_path)
    after = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    assert before == after


def test_prepare_fails_loudly_on_wrong_hash(tmp_path):
    bad = dict(avo.GT_SHA256, DS="0" * 64)
    with pytest.raises(SystemExit) as e:
        avo.prepare(tmp_path, gt_sha=bad)
    assert "HASH MISMATCH" in str(e.value) and "ground-truth.json" in str(e.value)
    badc = dict(avo.CAND_SHA_PREFIX, AL="deadbeef")
    with pytest.raises(SystemExit) as e:
        avo.prepare(tmp_path, cand_prefix=badc)
    assert "candidate.md" in str(e.value)


# ---------------------------------------------------------------- Task 2: schedule
BLOCK1_ORDER = [
    "b1-OPS-DE", "b1-SON-AL", "b1-AST-DS", "b1-SON-DS", "b1-OPS-AL",
    "b1-OPS-DS", "b1-AST-DE", "b1-SON-DE", "b1-AST-AL",
]


def test_schedule_block1_order_is_pinned(tmp_path):
    paths = avo.write_schedule(tmp_path)
    rows = [ln.split("\t")[1] for ln in paths[0].read_text().splitlines()[1:]]
    assert rows == BLOCK1_ORDER


def test_schedule_is_byte_identical_on_rerun_and_complete(tmp_path):
    first = [p.read_bytes() for p in avo.write_schedule(tmp_path)]
    second = [p.read_bytes() for p in avo.write_schedule(tmp_path)]
    assert first == second
    pairs = {(a, s) for a, _ in avo.ARMS for s, _ in avo.PLANS}
    orders = []
    for b, p in enumerate(sorted((tmp_path / "schedule").glob("block-*.tsv")), 1):
        lines = p.read_text().splitlines()
        assert lines[0].split("\t") == avo.SCHEDULE_HEADER
        rows = [dict(zip(avo.SCHEDULE_HEADER, ln.split("\t"))) for ln in lines[1:]]
        assert len(rows) == 9
        assert {(r["arm"], r["plan_short"]) for r in rows} == pairs
        assert all(r["run_id"] == f"b{b}-{r['arm']}-{r['plan_short']}" for r in rows)
        orders.append([r["run_id"][3:] for r in rows])
    assert orders[0] != orders[1] != orders[2] and orders[0] != orders[2]


def test_row_prints_json_with_the_five_keys(tmp_path, monkeypatch):
    avo.write_schedule(tmp_path)
    monkeypatch.setenv("AVO_W", str(tmp_path))
    r = subprocess.run([sys.executable, str(TOOLS / "avo.py"), "row", "b1-AST-DS"], capture_output=True, text=True, check=True)
    row = json.loads(r.stdout)
    assert {"run_id", "arm", "model", "plan_short", "plan_id"} <= set(row)
    assert row["model"] == "gpt-6.3-astra" and row["plan_short"] == "DS"


# ---------------------------------------------------------------- Task 3: check-attempt
sys.path.insert(0, str(Path(__file__).resolve().parent))
import streams  # noqa: E402

ASTRA, OPUS, SONNET = streams.ASTRA, streams.OPUS, streams.SONNET


def fx(name):
    """Load a canned stream file from tests/fixtures/."""
    return avo.load_stream(streams.FIXTURES / f"{name}.jsonl")


def check(events, model=ASTRA, exit_code=0, role="reviewer"):
    return avo.check_attempt(events, model, exit_code, 12.5, role)[0]


def test_fixture_files_match_their_generator():
    for name, events in streams.all_fixtures().items():
        assert fx(name) == json.loads(json.dumps(events, sort_keys=True)), name


def test_valid_reviewer_attempt():
    m = check(fx("valid"))
    assert m["verdict"] == "VALID"
    assert m["served_main"] == [ASTRA] and m["served_usage"] == [ASTRA]
    assert m["output_tokens"] == 321 and m["output_tokens_main"] == 321 and not m["source_opened"]


def test_served_model_mismatch_and_mixed_usage():
    for name in ("served-mismatch", "mixed-usage"):
        m = check(fx(name))
        assert m["verdict"].startswith("INVALID") and not m["model_ok"], name


def test_block_problems_make_the_attempt_invalid():
    assert check(fx("no-block"))["verdict"].startswith("INVALID")
    assert check(fx("unclosed-block"))["block_ok"] is False
    two = check(fx("two-blocks"))
    assert two["block_ok"] is False and "more than one" in two["block_error"]
    # a bad line inside a closed block does NOT make the attempt invalid (the drop counter records it)
    assert check(fx("bad-line"))["verdict"] == "VALID"


def test_api_error_and_timeout():
    m = check(fx("api-error"))
    assert m["api_error"] and m["verdict"].startswith("INVALID")
    m = check(fx("valid"), exit_code=124)
    assert m["timed_out"] and m["verdict"].startswith("INVALID")


def test_contaminated_and_source_opened():
    m = check(fx("contaminated"))
    assert m["contaminated"] and m["verdict"].startswith("INVALID")
    m = check(fx("source-read"))
    assert m["source_opened"] and m["source_open_count"] == 1 and m["verdict"] == "VALID"
    m = check(fx("source-bash"))
    assert m["source_opened"] and m["source_open_count"] == 1


def test_judge_role_ignores_block_and_contamination_rules():
    assert check(fx("judge-reads-gt"), model=OPUS, role="judge")["verdict"] == "VALID"
    assert check(fx("judge-wrong-model"), model=OPUS, role="judge")["verdict"].startswith("INVALID")


def test_check_attempt_cli_writes_report(tmp_path):
    s = streams.FIXTURES / "sonnet-valid.jsonl"
    r = subprocess.run([sys.executable, str(TOOLS / "avo.py"), "check-attempt", str(s), "--model", SONNET,
                        "--exit", "0", "--wall", "3", "--out-md", str(tmp_path / "a1.md")], capture_output=True, text=True, check=True)
    assert json.loads(r.stdout)["verdict"] == "VALID" and "## Findings block" in (tmp_path / "a1.md").read_text()


# ---------------------------------------------------------------- Task 4: drops and sanitize
LONG_ANCHOR = "x" * 250
BAD_ANCHOR = ('{"id":"F2","severity":"MAJOR","blocking":false,"category":"other",'
              '"anchor":"' + LONG_ANCHOR + '","claim":"A claim with a far too long anchor."}')
DOC_TEXT = "# A candidate plan\n\nan anchor of at least twelve characters sits here.\n"


def merge(tmp_path, report_text, name="run"):
    """Run the real `superclaude review merge` with one reviewer R1; returns (CompletedProcess, ledger path)."""
    d = tmp_path / name
    d.mkdir()
    (d / "doc.md").write_text(DOC_TEXT)
    (d / "report.md").write_text(report_text)
    res = subprocess.run(["superclaude", "review", "merge", "--ledger", str(d / "ledger.json"), "--doc", str(d / "doc.md"),
                          "--round", "1", "--report", f"R1={d / 'report.md'}", "--out", str(d / "merged-1.md")],
                         capture_output=True, text=True)
    return res, d / "ledger.json"


def test_drops_counts_the_long_anchor():
    d = avo.count_drops(streams.make_report(block_lines=(streams.FINDING, BAD_ANCHOR)))
    assert d["raw_lines"] == 2 and d["accepted"] == 1 and d["dropped"] == 1
    assert any("200" in r["msg"] and "anchor" in r["msg"] for r in d["reasons"])


def test_drops_counts_non_object_lines_and_skips_prior_lines():
    d = avo.count_drops(streams.make_report(block_lines=(streams.FINDING, "[]")))
    assert d["raw_lines"] == 2 and d["dropped"] == 1
    d = avo.count_drops(streams.make_report(block_lines=(streams.FINDING, '{"prior":"L1","status":"open"}', "42")))
    assert d["raw_lines"] == 2 and d["accepted"] == 1 and d["dropped"] == 1


def test_drops_without_a_findings_block():
    d = avo.count_drops("review: 1 of 3\nno block here\n")
    assert d["raw_lines"] == 0 and d["dropped"] == 0 and d["accepted"] == 0


def test_sanitize_keeps_good_lines_and_verdict():
    report = streams.make_report(block_lines=(streams.FINDING, BAD_ANCHOR))
    clean = avo.sanitize_report(report)
    from superclaude.cli.review.findings import parse_block
    p = parse_block(clean)
    assert p["ok"] and len(p["findings"]) == 1 and clean.rstrip().endswith("verdict: FAIL")
    assert avo.count_drops(clean)["dropped"] == 0


def test_real_merge_ledger_layout_and_sanitized_merge(tmp_path):
    # Ledger layout read by drops: led["rows"][i]["members"][j]["reviewer_id"] (checked against a real merge).
    res, ledger = merge(tmp_path, streams.make_report(), "good")
    assert res.returncode == 0, res.stderr
    led = json.loads(ledger.read_text())
    d = avo.count_drops(streams.make_report(), led)
    assert d["ledger_members"] == 1 and d["ledger_matches_accepted"] is True
    # A report with one bad line is refused by the real merge (no reviewer has a valid block) ...
    bad = streams.make_report(block_lines=(streams.FINDING, BAD_ANCHOR))
    res, _ = merge(tmp_path, bad, "bad")
    assert res.returncode != 0 and "no reviewer produced a valid findings block" in (res.stdout + res.stderr)
    # ... and the sanitized copy merges, keeping the good finding.
    res, ledger = merge(tmp_path, avo.sanitize_report(bad), "sanitized")
    assert res.returncode == 0, res.stderr
    assert avo.count_drops(bad, json.loads(ledger.read_text()))["ledger_members"] == 1


def test_drops_and_sanitize_cli(tmp_path):
    rep = tmp_path / "r.md"
    rep.write_text(streams.make_report(block_lines=(streams.FINDING, BAD_ANCHOR)))
    r = subprocess.run([sys.executable, str(TOOLS / "avo.py"), "drops", str(rep), "--out", str(tmp_path / "drops.json")],
                       capture_output=True, text=True, check=True)
    assert json.loads(r.stdout)["dropped"] == 1 and json.loads((tmp_path / "drops.json").read_text())["raw_lines"] == 2
    subprocess.run([sys.executable, str(TOOLS / "avo.py"), "sanitize", str(rep), "--out", str(tmp_path / "m.md")], check=True)
    assert "x" * 250 not in (tmp_path / "m.md").read_text()


def test_sanitize_drops_an_invalid_prior_line_and_keeps_a_valid_one():
    from superclaude.cli.review.findings import parse_block
    report = streams.make_report(block_lines=(streams.FINDING, '{"prior":"L1","status":"bogus"}', '{"prior":"L2","status":"open"}', '{"prior":"","status":"open"}'))
    clean = avo.sanitize_report(report)
    p = parse_block(clean)
    assert p["ok"] and len(p["findings"]) == 1 and p["priors"] == [{"prior": "L2", "status": "open"}]


# ---------------------------------------------------------------- Task 5: the stub claude
STUB = TOOLS / "tests" / "stub-claude.sh"


def run_stub(prompt, model, env=None, tmp=None):
    e = dict(os.environ, **(env or {}))
    r = subprocess.run([str(STUB), "-p", "--model", model, "--output-format", "stream-json", "--verbose"],
                       input=prompt, capture_output=True, text=True, env=e, cwd=tmp)
    return r


def reviewer_prompt(tmp_path):
    cand = tmp_path / "candidate.md"
    cand.write_text("# A plan\n\nThe first long line of the candidate plan that an anchor can be copied from.\n"
                    "The second long line of the candidate plan that another anchor can be copied from.\n")
    return f"/sc:spec-panel @{cand} --mode critique\n\nReview the candidate {cand} (sha256 of the file: x), review 1 of 3.\n", cand


def stub_events(r):
    return [json.loads(ln) for ln in r.stdout.splitlines() if ln.strip()]


def test_stub_reviewer_stream_is_valid_for_the_requested_model(tmp_path):
    prompt, cand = reviewer_prompt(tmp_path)
    ev = stub_events(run_stub(prompt, ASTRA))
    m, report = avo.check_attempt(ev, ASTRA, 0, 1.0)
    assert m["verdict"] == "VALID"
    anchors = [json.loads(ln)["anchor"] for ln in report.split("```findings-v1\n")[1].split("\n```")[0].splitlines()]
    assert all(a in cand.read_text() for a in anchors) and all(12 <= len(a) <= 200 for a in anchors)


def test_stub_serve_override_makes_the_attempt_invalid(tmp_path):
    prompt, _ = reviewer_prompt(tmp_path)
    ev = stub_events(run_stub(prompt, ASTRA, {"AVO_STUB_SERVE": f"{ASTRA}=other-model"}))
    assert avo.check_attempt(ev, ASTRA, 0, 1.0)[0]["verdict"].startswith("INVALID")
    # the override applies to the first n calls only
    log = tmp_path / "stub.log"
    env = {"AVO_STUB_SERVE": f"{ASTRA}=other-model", "AVO_STUB_SERVE_CALLS": "1", "AVO_STUB_LOG": str(log)}
    first = avo.check_attempt(stub_events(run_stub(prompt, ASTRA, env)), ASTRA, 0, 1.0)[0]["verdict"]
    second = avo.check_attempt(stub_events(run_stub(prompt, ASTRA, env)), ASTRA, 0, 1.0)[0]["verdict"]
    assert first.startswith("INVALID") and second == "VALID"
    text = log.read_text()
    lines = text.splitlines()
    assert sum(ln.startswith("START ") for ln in lines) == 2 and sum(ln.startswith("END ") for ln in lines) == 2
    assert any(ln.startswith("ENV ") for ln in lines) and any(ln.startswith("HOME_LISTING") for ln in lines)
    assert any(ln.startswith("CWD_LISTING") for ln in lines)


def test_stub_badline_gives_a_dropped_finding(tmp_path):
    prompt, _ = reviewer_prompt(tmp_path)
    ev = stub_events(run_stub(prompt, ASTRA, {"AVO_STUB_BADLINE": "1"}))
    m, report = avo.check_attempt(ev, ASTRA, 0, 1.0)
    assert m["verdict"] == "VALID"
    assert avo.count_drops(report)["dropped"] == 1


def test_stub_smoke_and_exit_code(tmp_path):
    ev = stub_events(run_stub("Reply with the single word OK.", OPUS))
    assert ev[-1]["result"] == "OK" and list(ev[-1]["modelUsage"]) == [OPUS]
    r = run_stub("Reply with the single word OK.", OPUS, {"AVO_STUB_EXIT": "124"})
    assert r.returncode == 124


JUDGE_PROMPT = """You are a blind scoring judge. Do not read anything outside the files named here.
Files:
- Ground truth: {gt} (items GT1..GT2, each with id)
- Candidate plan under review: /x/candidate.md
- Merged review report (anonymized): /x/merged-anon.md
Task:
4. Write JSON to {out} with schema: {{"label":"B","combo":"astra-vs-opus","package":"PKG-1","gt_total":2,"gt_covered_any":[...]}}
5. Reply one line.
"""


def test_stub_judge_writes_a_score_json(tmp_path):
    out = tmp_path / "score.json"
    run_stub(JUDGE_PROMPT.format(gt="/x/ground-truth.json", out=out), OPUS)
    s = json.loads(out.read_text())
    assert s["label"] == "B" and s["combo"] == "astra-vs-opus" and s["package"] == "PKG-1" and s["gt_total"] == 2


# ---------------------------------------------------------------- Task 6: common.sh
COMMON = TOOLS / "common.sh"


def sh(script, env=None, cwd=None):
    e = {k: v for k, v in os.environ.items() if k not in ("LITELLM_API_KEY", "ANTHROPIC_BASE_URL", "AVO_CLAUDE_BIN")}
    e.update(env or {})
    return subprocess.run(["bash", "-c", f"source {COMMON}; {script}"], capture_output=True, text=True, env=e, cwd=cwd)


def fake_home_src(tmp_path):
    src = tmp_path / "claude-src"
    (src / "skills" / "sc-spec-panel-protocol").mkdir(parents=True)
    (src / "skills" / "sc-spec-panel-protocol" / "SKILL.md").write_text("skill")
    (src / "commands" / "sc").mkdir(parents=True)
    (src / "commands" / "sc" / "spec-panel.md").write_text("command")
    (src / "rules" / "prompts").mkdir(parents=True)
    (src / "rules" / "prompts" / "document_review_loop_prompts.md").write_text("rules")
    (src / "agents").mkdir()
    (src / "hooks").mkdir()
    (src / "CLAUDE.md").write_text("global instructions")
    (src / "settings.json").write_text("{}")
    (src / "RULES.md").write_text("rules")
    return src


def test_ensure_home_has_skills_and_no_claude_md_settings_or_hooks(tmp_path):
    src = fake_home_src(tmp_path)
    env = {"AVO_TMP": str(tmp_path / "t"), "AVO_W": str(tmp_path / "w"), "AVO_HOME_SRC": str(src)}
    r = sh("ensure_home", env)
    assert r.returncode == 0, r.stderr
    home = tmp_path / "t" / "avo-home" / ".claude"
    assert (home / "skills" / "sc-spec-panel-protocol" / "SKILL.md").is_file()
    assert (home / "rules" / "prompts" / "document_review_loop_prompts.md").is_file()
    assert (home / "RULES.md").is_file() and (home / "commands" / "sc" / "spec-panel.md").is_file()
    assert not (home / "CLAUDE.md").exists() and not (home / "settings.json").exists() and not (home / "hooks").exists()
    manifest = (tmp_path / "w" / "tools" / "home-manifest.txt").read_text()
    assert "commands/sc/spec-panel.md" in manifest and "SKILL.md" in manifest


def make_tiny_repo(tmp_path):
    repo = tmp_path / "tiny"
    for rel in ("keep.md", ".dev/tasks/done/x/a.md", ".dev/eval-workspaces/w/b.md", ".dev/research/r.md",
                "sub/ground-truth-1.json", ".dev/troubleshoot/429-signature-ground-truth.md", ".dev/tasks/to-do/stay.md"):
        p = repo / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(rel)
    g = ["git", "-C", str(repo)]
    subprocess.run(g + ["init", "-q"], check=True)
    subprocess.run(g + ["add", "-A", "-f"], check=True)
    subprocess.run(g + ["-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x"], check=True)
    return repo


def test_ensure_master_concurrent_builds_once_and_strips_answer_keys(tmp_path):
    repo = make_tiny_repo(tmp_path)
    log = tmp_path / "stub.log"
    env = dict(os.environ, AVO_TMP=str(tmp_path / "t"), AVO_W=str(tmp_path / "w"), AVO_REPO=str(repo),
               AVO_REPO_ARCHIVE_REF="HEAD", AVO_STUB_LOG=str(log))
    procs = [subprocess.Popen(["bash", "-c", f"source {COMMON}; ensure_master"], env=env, stderr=subprocess.PIPE, text=True)
             for _ in range(2)]
    assert all(p.wait() == 0 for p in procs)
    master = tmp_path / "t" / "avo-sb" / "master"
    files = sorted(str(p.relative_to(master)) for p in master.rglob("*") if p.is_file() and ".git/" not in str(p) and p.name != ".avo-done")
    assert files == [".dev/tasks/to-do/stay.md", "keep.md"]
    marker = (master / ".avo-done").read_text().strip()
    import hashlib
    expected = subprocess.run(f"cd {master} && find . -type f -not -name .avo-done | sort | sha256sum | cut -d' ' -f1",
                              shell=True, capture_output=True, text=True).stdout.strip()
    assert marker == expected
    builds = [ln for ln in log.read_text().splitlines() if ln.startswith("BUILD ")]
    assert builds == ["BUILD ensure_master"]
    # a third call changes nothing
    assert sh("ensure_master", {k: v for k, v in env.items()}).returncode == 0
    assert [ln for ln in log.read_text().splitlines() if ln.startswith("BUILD ")] == ["BUILD ensure_master"]
    assert (tmp_path / "w" / "tools" / "merge-version.txt").read_text().count("repo_head:") == 1
    assert hashlib  # imported for the marker comparison above


def test_preflight_names_the_missing_piece(tmp_path):
    r = sh("avo_preflight", {"AVO_W": str(tmp_path)})
    assert r.returncode != 0 and "LITELLM_API_KEY" in r.stderr
    r = sh("avo_preflight", {"AVO_W": str(tmp_path), "LITELLM_API_KEY": "k"})
    assert r.returncode != 0 and "ANTHROPIC_BASE_URL" in r.stderr
    r = sh("avo_preflight", {"AVO_W": str(tmp_path), "LITELLM_API_KEY": "k", "ANTHROPIC_BASE_URL": "http://x",
                             "AVO_CLAUDE_BIN": str(tmp_path / "no-such-claude")})
    assert r.returncode != 0 and "no-such-claude" in r.stderr
    r = sh("avo_preflight", {"AVO_W": str(tmp_path), "LITELLM_API_KEY": "k", "ANTHROPIC_BASE_URL": "http://x",
                             "AVO_CLAUDE_BIN": str(TOOLS / "tests" / "stub-claude.sh")})
    assert r.returncode == 0, r.stderr


# ---------------------------------------------------------------- Task 7: run-reviewer.sh
RUN_REVIEWER = TOOLS / "run-reviewer.sh"
REAL_W = TOOLS.parent
PILOT_RUNNER = "b4db265a8:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/tools/run-reviewer.sh"


class Env:
    """A temporary workspace with real inputs, a schedule, a tiny sandbox repo and the stub claude."""

    def __init__(self, tmp_path, **extra):
        import shutil
        self.tmp = tmp_path
        self.w = tmp_path / "w"
        (self.w / "tools").mkdir(parents=True)
        shutil.copytree(REAL_W / "inputs", self.w / "inputs")
        shutil.copytree(REAL_W / "keys", self.w / "keys")
        avo.write_schedule(self.w)
        self.log = tmp_path / "stub.log"
        self.env = dict(os.environ, AVO_W=str(self.w), AVO_TMP=str(tmp_path / "t"), AVO_CLAUDE_BIN=str(STUB),
                        AVO_HOME_SRC=str(fake_home_src(tmp_path)), AVO_REPO=str(make_tiny_repo(tmp_path)),
                        AVO_REPO_ARCHIVE_REF="HEAD", AVO_STUB_LOG=str(self.log),
                        LITELLM_API_KEY="dummy", ANTHROPIC_BASE_URL="http://127.0.0.1:1", ANTHROPIC_API_KEY="must-be-removed")
        self.env.update(extra)

    def run(self, script, *args, **extra):
        e = dict(self.env, **extra)
        return subprocess.run([str(TOOLS / script), *args], capture_output=True, text=True, env=e)

    def starts(self):
        return [ln for ln in self.log.read_text().splitlines() if ln.startswith("START ")] if self.log.exists() else []

    def status_rows(self):
        p = self.w / "STATUS.md"
        return [ln.split("\t") for ln in p.read_text().splitlines() if ln and not ln.startswith("#")] if p.exists() else []


def test_run_reviewer_valid_run_files_status_and_isolation(tmp_path):
    e = Env(tmp_path)
    r = e.run("run-reviewer.sh", "b1-AST-DS")
    assert r.returncode == 0, r.stdout + r.stderr
    d = e.w / "runs" / "b1-AST-DS"
    for name in ("a1.stream.jsonl", "a1.md", "a1.meta.json", "report.md", "meta.json", "VALID"):
        assert (d / name).exists(), name
    meta = json.loads((d / "meta.json").read_text())
    assert meta["verdict"] == "VALID" and meta["served_main"] == [ASTRA] and len(meta["candidate_sha256"]) == 64
    rows = e.status_rows()
    assert len(rows) == 1 and len(rows[0]) == 11 and rows[0][0] == "b1-AST-DS" and rows[0][7] == "VALID" and rows[0][6] == ASTRA
    log = e.log.read_text().splitlines()
    home = next(ln for ln in log if ln.startswith("HOME_LISTING"))
    assert "CLAUDE.md" not in home and "settings.json" not in home and "hooks" not in home
    assert "./.claude/rules" in home and "./.claude/skills" in home
    env_names = next(ln for ln in log if ln.startswith("ENV ")).split()
    assert "ANTHROPIC_API_KEY" not in env_names and "ANTHROPIC_AUTH_TOKEN" in env_names
    # the sandbox holds no answer keys and no path of the eval folder
    sb = tmp_path / "t" / "avo-sb"
    assert not list(sb.rglob("ground-truth*")) and not any("astra-vs-opus" in str(p) for p in sb.rglob("*"))


def test_run_reviewer_skips_a_valid_run_without_a_call(tmp_path):
    e = Env(tmp_path)
    assert e.run("run-reviewer.sh", "b1-OPS-AL").returncode == 0
    n = len(e.starts())
    r = e.run("run-reviewer.sh", "b1-OPS-AL")
    assert r.returncode == 0 and "SKIP" in r.stdout and len(e.starts()) == n


def test_run_reviewer_invalid_first_attempt_then_valid_second(tmp_path):
    e = Env(tmp_path)
    r = e.run("run-reviewer.sh", "b2-SON-DE", AVO_STUB_SERVE=f"{SONNET}=other-model", AVO_STUB_SERVE_CALLS="1")
    assert r.returncode == 0, r.stdout + r.stderr
    assert (e.w / "runs" / "invalid" / "b2-SON-DE-a1" / "a1.meta.json").exists()
    assert (e.w / "runs" / "b2-SON-DE" / "VALID").exists() and (e.w / "runs" / "b2-SON-DE" / "a2.meta.json").exists()
    assert not (e.w / "runs" / "b2-SON-DE" / "a1.meta.json").exists()
    assert json.loads((e.w / "runs" / "b2-SON-DE" / "meta.json").read_text())["attempt"] == 2


def test_run_reviewer_invalid_twice_is_skipped_on_the_next_call(tmp_path):
    e = Env(tmp_path)
    r = e.run("run-reviewer.sh", "b3-OPS-DS", AVO_STUB_SERVE=f"{OPUS}=other-model")
    assert r.returncode != 0
    inv = e.w / "runs" / "invalid"
    assert (inv / "b3-OPS-DS-a1" / "a1.meta.json").exists() and (inv / "b3-OPS-DS-a2" / "a2.meta.json").exists()
    assert not (e.w / "runs" / "b3-OPS-DS" / "VALID").exists()
    n = len(e.starts())
    r = e.run("run-reviewer.sh", "b3-OPS-DS")
    assert r.returncode == 0 and "invalid twice" in r.stdout and len(e.starts()) == n
    row = e.status_rows()[0]
    assert row[7].startswith("INVALID") and row[8] == "2"


def test_run_reviewer_refuses_without_key_and_unknown_run(tmp_path):
    e = Env(tmp_path)
    env = {k: v for k, v in e.env.items() if k != "LITELLM_API_KEY"}
    r = subprocess.run([str(RUN_REVIEWER), "b1-AST-DS"], capture_output=True, text=True, env=env)
    assert r.returncode != 0 and "LITELLM_API_KEY" in r.stderr
    r = e.run("run-reviewer.sh", "b9-XXX-ZZ")
    assert r.returncode != 0 and "not in" in r.stderr


def test_run_reviewer_brief_equals_the_pilot_brief_and_has_no_fallback():
    def brief(text):
        i = text.index('BRIEF="')
        return text[i: text.index('complete report text."', i) + len('complete report text."')]
    new = RUN_REVIEWER.read_text()
    pilot = subprocess.run(["git", "show", PILOT_RUNNER], capture_output=True, text=True, check=True).stdout
    assert brief(new) == brief(pilot)
    for word in ("FALLBACK", "gpt-6.1", "evalsb"):
        assert word not in new


def test_status_md_holds_only_run_lines_one_per_finished_run(tmp_path):
    e = Env(tmp_path)
    assert e.run("run-reviewer.sh", "b1-SON-AL").returncode == 0
    assert e.run("run-reviewer.sh", "b1-SON-DS").returncode == 0
    lines = (e.w / "STATUS.md").read_text().splitlines()
    assert len(lines) == 2 and all(len(ln.split("\t")) == 11 and not ln.startswith("#") for ln in lines)


# ---------------------------------------------------------------- Task 8: merge-run.sh
def test_merge_run_good_report(tmp_path):
    e = Env(tmp_path)
    assert e.run("run-reviewer.sh", "b1-AST-AL").returncode == 0
    r = e.run("merge-run.sh", "b1-AST-AL")
    assert r.returncode == 0, r.stdout + r.stderr
    m = e.w / "merge" / "b1-AST-AL"
    for name in ("ledger.json", "merged-1.md", "merge-stdout.txt", "drops.json", "resolution.json"):
        assert (m / name).exists(), name
    assert (m / "merged-1.md").read_text().rstrip().splitlines()[-1].startswith("verdict:")
    d = json.loads((m / "drops.json").read_text())
    assert d["merge_input"] == "original" and d["dropped"] == 0 and d["ledger_matches_accepted"] is True
    res = json.loads((m / "resolution.json").read_text())
    assert [x["reviewer_id"] for x in res["reviewers"]] == ["R1"] and res["reviewers"][0]["model"] == ASTRA
    assert "gpt-6.1" not in (m / "resolution.json").read_text()


def test_merge_run_sanitizes_a_report_the_merge_refuses(tmp_path):
    e = Env(tmp_path)
    assert e.run("run-reviewer.sh", "b1-OPS-DE", AVO_STUB_BADLINE="1").returncode == 0
    r = e.run("merge-run.sh", "b1-OPS-DE")
    assert r.returncode == 0, r.stdout + r.stderr
    m = e.w / "merge" / "b1-OPS-DE"
    d = json.loads((m / "drops.json").read_text())
    assert d["dropped"] == 1 and d["merge_input"] == "sanitized" and d["raw_lines"] == 2 and d["accepted"] == 1
    assert d["ledger_members"] == 1
    assert "no reviewer produced a valid findings block" in (m / "merge-stdout-original.txt").read_text()
    assert len(json.loads((m / "ledger.json").read_text())["rows"]) == 1


def test_merge_run_skips_a_run_without_valid_and_stops_on_a_changed_candidate(tmp_path):
    e = Env(tmp_path)
    r = e.run("merge-run.sh", "b1-SON-DS")
    assert r.returncode == 0 and "SKIP" in r.stdout and not (e.w / "merge" / "b1-SON-DS").exists()
    assert e.run("run-reviewer.sh", "b1-SON-DS").returncode == 0
    cand = e.w / "inputs" / avo.PLAN_ID["DS"] / "candidate.md"
    cand.write_text(cand.read_text() + "\nchanged\n")
    r = e.run("merge-run.sh", "b1-SON-DS")
    assert r.returncode != 0 and "candidate sha256 differs" in r.stderr


def test_merge_run_records_unmerged_when_both_merges_fail(tmp_path):
    e = Env(tmp_path)
    assert e.run("run-reviewer.sh", "b1-SON-AL").returncode == 0
    shim = tmp_path / "shim"
    shim.mkdir()
    (shim / "superclaude").write_text("#!/bin/sh\necho 'forced failure' >&2\nexit 1\n")
    (shim / "superclaude").chmod(0o755)
    r = e.run("merge-run.sh", "b1-SON-AL", PATH=f"{shim}:{os.environ['PATH']}")
    assert r.returncode != 0 and "UNMERGED" in r.stdout
    m = e.w / "merge" / "b1-SON-AL"
    assert (m / "UNMERGED").exists() and "forced failure" in (m / "UNMERGED").read_text()
    assert not (m / "merged-1.md").exists() and (m / "drops.json").exists()


# ---------------------------------------------------------------- Task 9: anon
FORBIDDEN_IN_TEXT = ("astra", "opus", "sonnet", "gpt-6", "gpt6", "claude", "anthropic", "gemini", "grok", "haiku")


def run_and_merge(e, rid, **extra):
    assert e.run("run-reviewer.sh", rid, **extra).returncode == 0
    r = e.run("merge-run.sh", rid)
    assert r.returncode == 0, r.stdout + r.stderr


def run_anon(e):
    r = subprocess.run([sys.executable, str(TOOLS / "avo.py"), "anon"], capture_output=True, text=True, env=e.env)
    assert r.returncode == 0, r.stderr
    return json.loads((e.w / "keys" / "label-key.json").read_text())


def test_anon_redacts_paths_and_model_words_in_a_real_merged_report(tmp_path):
    e = Env(tmp_path)
    run_and_merge(e, "b1-AST-DS")
    run_and_merge(e, "b1-OPS-DS")
    merged = e.w / "merge" / "b1-OPS-DS" / "merged-1.md"
    merged.write_text(merged.read_text().replace("Stub finding one.", "Stub finding one. Opus and gpt-6.3 and Claude say so."))
    key = run_anon(e)
    assert {v["run_id"] for v in key["DS"].values()} == {"b1-AST-DS", "b1-OPS-DS"}
    files = list((e.w / "scoring").rglob("merged-anon.md"))
    assert len(files) == 2
    for f in files:
        t = f.read_text()
        low = t.lower()
        assert not any(wd in low for wd in FORBIDDEN_IN_TEXT), f
        assert "<candidate file> sha256" in t and "report <redacted>, block ok" in t and "- R1:" in t
        assert str(e.w) not in t
    log = {ln.split("\t")[1]: ln.split("\t")[2] for ln in (e.w / "scoring" / "anon-log.tsv").read_text().splitlines()[1:]}
    ops_label = next(lbl for lbl, rec in key["DS"].items() if rec["run_id"] == "b1-OPS-DS")
    ast_label = next(lbl for lbl, rec in key["DS"].items() if rec["run_id"] == "b1-AST-DS")
    assert log[ops_label] == "3" and log[ast_label] == "0"  # Opus, gpt-6 and Claude were injected into the OPS report only
    assert not (e.w / "scoring" / "label-key.json").exists() and (e.w / "keys" / "label-key.json").exists()


def test_anon_scoring_paths_carry_no_arm_or_model_and_labels_are_stable(tmp_path):
    e = Env(tmp_path)
    run_and_merge(e, "b1-AST-AL")
    run_and_merge(e, "b1-SON-AL")
    first = run_anon(e)
    for p in (e.w / "scoring").rglob("*"):
        rel = str(p.relative_to(e.w / "scoring"))
        assert not any(bad in rel for bad in ("AST", "OPS", "SON", "astra", "opus", "sonnet")), rel
    run_and_merge(e, "b1-OPS-AL")  # a late run must not move the labels of the earlier ones
    second = run_anon(e)
    assert run_anon(e) == second
    for label, rec in first["AL"].items():
        assert second["AL"][label] == rec
    assert len(second["AL"]) == 3 and len({*second["AL"]}) == 3


def test_label_map_is_a_fixed_function_of_the_seed():
    a, b = avo.label_map(), avo.label_map()
    assert a == b
    for short, m in a.items():
        assert sorted(m.values()) == list("ABCDEFGHI") and len(m) == 9


# ---------------------------------------------------------------- Task 10: judge-check and judge.sh
GT_DOC = {"items": [{"id": "GT1", "blocking_in_implement": True}, {"id": "GT2", "blocking_in_implement": False}]}


def good_score(**over):
    s = {"label": "A", "combo": "astra-vs-opus", "package": "P", "gt_total": 2, "gt_covered_any": ["GT1"],
         "gt_covered_blocking": ["GT1"], "ledger_rows_total": 3, "ledger_rows_blocking": 1,
         "blocking_rows_gt_matched": 1, "wrong_blockers": 0, "notes": "ok"}
    s.update(over)
    return s


def test_judge_check_accepts_a_good_file_and_rejects_each_bad_one():
    ok = lambda s: avo.judge_problems(json.dumps(s) if not isinstance(s, str) else s, GT_DOC)  # noqa: E731
    assert ok(good_score()) == []
    assert any("not valid JSON" in p for p in ok("{nope"))
    missing = good_score()
    del missing["wrong_blockers"]
    assert ok(missing) == ["missing key wrong_blockers"]
    assert any("GT9" in p for p in ok(good_score(gt_covered_any=["GT9"], gt_covered_blocking=[])))
    assert any("subset" in p for p in ok(good_score(gt_covered_any=["GT1"], gt_covered_blocking=["GT2"])))
    assert any("gt_total" in p for p in ok(good_score(gt_total=3)))
    assert any("wrong_blockers" in p for p in ok(good_score(wrong_blockers=-1)))


def test_judge_check_cli_exit_codes(tmp_path):
    gt = tmp_path / "gt.json"
    gt.write_text(json.dumps(GT_DOC))
    good, bad = tmp_path / "good.json", tmp_path / "bad.json"
    good.write_text(json.dumps(good_score()))
    bad.write_text(json.dumps(good_score(gt_total=9)))
    cmd = [sys.executable, str(TOOLS / "avo.py"), "judge-check"]
    assert subprocess.run(cmd + [str(good), str(gt)], capture_output=True, text=True).returncode == 0
    r = subprocess.run(cmd + [str(bad), str(gt)], capture_output=True, text=True)
    assert r.returncode == 1 and "INVALID" in r.stdout


def test_judge_brief_template_equals_the_pilot_judge_brief():
    def brief(text):
        i = text.index('BRIEF="You are a blind scoring judge')
        return text[i: text.index('say why."', i) + len('say why."')]
    pilot = subprocess.run(["git", "show", "e866961d8^:.dev/eval-workspaces/tasklist-review-panel/20261111-a1/tools/tmp-scripts/judge-one.sh"],
                           capture_output=True, text=True, check=True).stdout
    new = (TOOLS / "judge.sh").read_text()
    assert brief(new) == brief(pilot)
    for word in ("FALLBACK", "gpt-6.1"):
        assert word not in new


def prepare_judging(tmp_path, runs=("b1-AST-DS", "b1-OPS-DS")):
    e = Env(tmp_path)
    for rid in runs:
        run_and_merge(e, rid)
    run_anon(e)
    return e


def test_judge_sh_dry_run_folders_results_and_skip(tmp_path):
    e = prepare_judging(tmp_path)
    for judge, model in (("opus", OPUS), ("sonnet", SONNET)):
        log = tmp_path / f"{judge}.log"
        r = e.run("judge.sh", judge, AVO_STUB_LOG=str(log))
        assert r.returncode == 0, r.stdout + r.stderr
        lines = log.read_text().splitlines()
        starts = [ln for ln in lines if ln.startswith("START ")]
        assert len(starts) == 2 and all(ln.split()[1] == model for ln in starts)
        # the throw-away folder held exactly the three input files before the call and those plus score.json after it
        assert [ln for ln in lines if ln.startswith("CWD_LISTING")] == ["CWD_LISTING candidate.md ground-truth.json merged-anon.md "] * 2
        assert [ln for ln in lines if ln.startswith("JUDGE_FOLDER_AFTER")] == \
            ["JUDGE_FOLDER_AFTER candidate.md ground-truth.json merged-anon.md score.json "] * 2
        out = sorted((e.w / "judges" / judge / "DS").glob("*/score.json"))
        assert len(out) == 2
        assert all(avo.judge_problems(p.read_text(), json.loads((e.w / "keys" / avo.PLAN_ID["DS"] / "ground-truth.json").read_text())) == [] for p in out)
        assert json.loads((out[0].parent / "meta.json").read_text())["verdict"] == "VALID"
    assert not list((e.w / "scoring").rglob("score.json"))  # judge outputs are never under scoring/
    n = len(e.starts())
    log = tmp_path / "again.log"
    r = e.run("judge.sh", "opus", AVO_STUB_LOG=str(log))
    assert r.returncode == 0 and "SKIP" in r.stdout and not log.exists()
    assert n == len(e.starts())
    assert not list((tmp_path / "t" / "avo-judge").rglob("ground-truth.json"))  # working folders are removed


def test_judge_sh_invalid_twice_is_kept_aside_and_fails(tmp_path):
    e = prepare_judging(tmp_path, runs=("b1-SON-AL",))
    r = e.run("judge.sh", "opus", AVO_STUB_SERVE=f"{OPUS}=other-model")
    assert r.returncode != 0 and "invalid twice" in r.stdout
    d = next((e.w / "judges" / "opus" / "AL").iterdir())
    assert (d / "invalid-a1" / "meta.json").exists() and (d / "invalid-a2" / "meta.json").exists()
    assert not (d / "score.json").exists() and (d / "invalid-a1" / "score.json.invalid").exists()


# ---------------------------------------------------------------- Task 11: results
def S(ast, ops, son):
    return {"AST": ast, "OPS": ops, "SON": son}


def test_median_range():
    assert avo.median_range([3, 1, 2]) == (2, 1, 3)
    assert avo.median_range([4, None, 6]) == (5, 4, 6)
    assert avo.median_range([None]) is None


def test_lead_rule_cases():
    big = {"opus": S([8, 9, 8], [2, 3, 2], [4, 4, 5]), "sonnet": S([7, 8, 9], [1, 2, 3], [4, 5, 5])}
    assert avo.lead(big, count=True, judged=True)["lead"] is True
    assert avo.lead(big, count=True, judged=True)["direction"] == 1
    overlap = {"opus": S([3, 5, 4], [4, 6, 5], [4, 4, 4]), "sonnet": S([3, 5, 4], [4, 6, 5], [4, 4, 4])}
    assert avo.lead(overlap, True, True)["lead"] is False and "overlap" in avo.lead(overlap, True, True)["why"]
    one = {"opus": S([5, 5, 5], [4, 4, 4], [3, 3, 3]), "sonnet": S([5, 5, 5], [4, 4, 4], [3, 3, 3])}
    assert avo.lead(one, True, True)["lead"] is False and "under 2" in avo.lead(one, True, True)["why"]
    son_wide = {"opus": S([9, 9, 9], [5, 5, 5], [0, 5, 10]), "sonnet": S([9, 9, 9], [5, 5, 5], [0, 5, 10])}
    assert avo.lead(son_wide, True, True)["lead"] is False and "SON's range" in avo.lead(son_wide, True, True)["why"]
    disagree = {"opus": S([8, 9, 8], [2, 3, 2], [4, 4, 4]), "sonnet": S([2, 3, 2], [8, 9, 8], [4, 4, 4])}
    assert avo.lead(disagree, True, True) == {"lead": False, "direction": 0, "why": "the judges disagree on the direction"}
    few = {"opus": S([8, 9, None], [2, 3, 2], [4, 4, 4]), "sonnet": S([8, 9, 8], [2, 3, 2], [4, 4, 4])}
    assert avo.lead(few, True, True)["lead"] is False and "fewer than 3" in avo.lead(few, True, True)["why"]
    assert avo.lead({"opus": big["opus"]}, True, True)["lead"] is False  # a judged measure needs both judges
    tokens = {"none": S([100, 110, 105], [300, 320, 310], [200, 205, 210])}
    assert avo.lead(tokens, count=False, judged=False)["lead"] is True
    ops_higher = {"none": S([300, 320, 310], [100, 110, 105], [200, 205, 210])}
    assert avo.lead(ops_higher, False, False)["direction"] == 1  # AST higher


def fake_results_workspace(tmp_path):
    w = tmp_path / "w"
    gt_items = [{"id": "GT1", "blocking_in_implement": True}, {"id": "GT2", "blocking_in_implement": False}]
    for _short, pid in avo.PLANS:
        (w / "keys" / pid).mkdir(parents=True)
        (w / "keys" / pid / "ground-truth.json").write_text(json.dumps({"items": gt_items}))
    key = {"DS": {"A": {"run_id": "b1-AST-DS", "arm": "AST", "model": ASTRA, "plan_id": avo.PLAN_ID["DS"]},
                  "B": {"run_id": "b1-SON-DS", "arm": "SON", "model": SONNET, "plan_id": avo.PLAN_ID["DS"]}}}
    (w / "keys" / "label-key.json").write_text(json.dumps(key))

    def meta(path, **kw):
        base = {"served_usage": [ASTRA], "wall_s": 100, "output_tokens": 1000, "source_opened": True, "empty_or_refused": False,
                "timed_out": False, "attempt": 1}
        base.update(kw)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(base))

    # b1-AST-DS: invalid first attempt (timeout), valid second
    meta(w / "runs/invalid/b1-AST-DS-a1/a1.meta.json", wall_s=3000, output_tokens=50, timed_out=True, attempt=1)
    meta(w / "runs/b1-AST-DS/a2.meta.json", attempt=2, wall_s=120, output_tokens=2000)
    meta(w / "runs/b1-AST-DS/meta.json", attempt=2, wall_s=120, output_tokens=2000)
    (w / "runs/b1-AST-DS/VALID").write_text("")
    (w / "merge/b1-AST-DS").mkdir(parents=True)
    (w / "merge/b1-AST-DS/drops.json").write_text(json.dumps({"raw_lines": 3, "dropped": 1, "merge_input": "sanitized"}))
    # b1-OPS-DS: invalid twice
    for n in (1, 2):
        meta(w / f"runs/invalid/b1-OPS-DS-a{n}/a{n}.meta.json", served_usage=["other-model"], attempt=n, wall_s=10, output_tokens=5)
    # b1-SON-DS: valid but unmerged
    meta(w / "runs/b1-SON-DS/a1.meta.json", served_usage=[SONNET])
    meta(w / "runs/b1-SON-DS/meta.json", served_usage=[SONNET])
    (w / "runs/b1-SON-DS/VALID").write_text("")
    (w / "merge/b1-SON-DS").mkdir(parents=True)
    (w / "merge/b1-SON-DS/UNMERGED").write_text("both merges failed")
    for j, found, blocking, wrong in (("opus", ["GT1", "GT2"], ["GT1", "GT2"], 1), ("sonnet", ["GT1"], ["GT1"], 0)):
        p = w / "judges" / j / "DS" / "A"
        p.mkdir(parents=True)
        (p / "score.json").write_text(json.dumps({"label": "A", "combo": "x", "package": "P", "gt_total": 2, "gt_covered_any": found,
                                                  "gt_covered_blocking": blocking, "ledger_rows_total": 3, "ledger_rows_blocking": 2,
                                                  "blocking_rows_gt_matched": 2, "wrong_blockers": wrong, "notes": ""}))
    return w


def test_results_builds_one_row_per_run_with_attempts_unmerged_and_real_blocking(tmp_path, monkeypatch):
    w = fake_results_workspace(tmp_path)
    text = avo.build_results(w)
    rows = [ln for ln in text.splitlines() if ln.startswith("| b") and ln.count("|") > 10]
    assert len(rows) == 27 and len({ln.split("|")[1].strip() for ln in rows}) == 27
    ast = next(ln for ln in rows if ln.startswith("| b1-AST-DS "))
    assert "| 2 | yes |" in ast  # two attempts, the second valid
    assert "120 / 3120" in ast and "2000 / 2050" in ast  # valid attempt and total over both attempts
    assert "| 3 | 1 | sanitized |" in ast
    opus_cell = ast.split("|")[-3]
    assert "GT1,GT2 / GT1,GT2 / 1 / GT1" in opus_cell  # GT2 is judge-blocking but not blocking_in_implement: not real blocking
    ops = next(ln for ln in rows if ln.startswith("| b1-OPS-DS "))
    assert "| 2 | no |" in ops and "other-model" in ops
    assert next(ln for ln in rows if ln.startswith("| b1-SON-DS ")).count("UNMERGED") == 1
    assert "Unmerged valid runs" in text and "b1-SON-DS" in text.split("Unmerged valid runs")[1].splitlines()[0]
    assert "## Old one-reviewer rows (not contemporaneous, one run per plan)" in text
    assert "## AST versus OPS: leads" in text
    assert "| b1-AST-DS | GT2 | opus only |" in text
    monkeypatch.setenv("AVO_W", str(w))
    r = subprocess.run([sys.executable, str(TOOLS / "avo.py"), "results"], capture_output=True, text=True)
    assert r.returncode == 0 and (w / "RESULTS.md").read_text() == text


def test_results_old_rows_hold_the_pilot_numbers():
    rows = {r[0]: r for r in avo.OLD_ROWS}
    a = rows["Sonnet alone (pilot arm A, no source.md shipped)"]
    assert a[2:] == ("1", "0", "0", "1", "93,098", "702")
    assert rows["sol alone"][2:] == ("1.00", "1.00", "3.00", "0.00", "11,588", "410")
    assert rows["terra alone"][2:] == ("1.00", "1.00", "4.00", "0.00", "7,241", "182")


def test_found_per_100k_formula_and_series(tmp_path):
    w = fake_results_workspace(tmp_path)
    data = avo.load_results_data(w)
    # one replicate needs both DS and AL valid and judged: a lone DS run gives None, the formula itself is pinned below
    assert avo._series(data["runs"], "AST", "opus", "found", ("DS", "AL")) == [None, None, None]
    runs = [{"arm": "AST", "block": "b1", "plan": p, "valid": True, "tok_valid": 15000, "wall_valid": 10, "dropped": 0,
             "judge": {"opus": {"found": f, "real": [], "wrong": 0}}} for p, f in (("DS", ["GT1", "GT2"]), ("AL", ["GT1"]))]
    assert avo._series(runs, "AST", "opus", "per100k", ("DS", "AL"))[0] == 10.0  # 3 found on 30,000 tokens
    assert avo._series(runs, "AST", "opus", "tokens", ("DS", "AL"))[0] == 30000


def test_results_reads_status_md_and_shows_its_verdict(tmp_path):
    w = fake_results_workspace(tmp_path)
    (w / "STATUS.md").write_text(
        "b1-AST-DS\tAST\tDS\t2026-12-21T00:00:00Z\t2026-12-21T00:10:00Z\t0\tgpt-6.3-astra\tVALID\t2\t120\t2000\n"
        "b1-OPS-DS\tOPS\tDS\t2026-12-21T00:00:00Z\t2026-12-21T00:10:00Z\t0\tother-model\tINVALID served model mismatch\t2\t20\t10\n")
    text = avo.build_results(w)
    assert avo.read_status(w)["b1-OPS-DS"]["verdict"] == "INVALID served model mismatch"
    ast = next(ln for ln in text.splitlines() if ln.startswith("| b1-AST-DS "))
    ops = next(ln for ln in text.splitlines() if ln.startswith("| b1-OPS-DS "))
    assert "| gpt-6.3-astra | VALID | 120 / 3120 |" in ast
    assert "INVALID served model mismatch" in ops
    assert "| b1-SON-DS | SON | DS | 1 | yes | claude-sonnet-5-5 | - |" in text  # no STATUS.md line for that run


# ---------------------------------------------------------------- Task 12: run-block.sh and smoke.sh
def max_overlap(log_text):
    ev = []
    for ln in log_text.splitlines():
        if ln.startswith(("START ", "END ")):
            ev.append((float(ln.rsplit("t=", 1)[1]), 1 if ln.startswith("START ") else -1))
    cur = best = 0
    for _, d in sorted(ev, key=lambda x: (x[0], x[1])):
        cur += d
        best = max(best, cur)
    return best


def test_run_block_refuses_without_frozen_and_makes_no_call(tmp_path):
    e = Env(tmp_path)
    r = e.run("run-block.sh", "1")
    assert r.returncode != 0 and "FROZEN.txt" in r.stderr and not e.log.exists()
    r = e.run("run-block.sh", "7")
    assert r.returncode != 0 and "block must be" in r.stderr


def test_run_block_runs_the_nine_runs_two_at_a_time_and_builds_once(tmp_path):
    e = Env(tmp_path, AVO_ALLOW_UNFROZEN="1", AVO_STUB_SLEEP="1")
    r = e.run("run-block.sh", "1")
    assert r.returncode == 0, r.stdout + r.stderr
    sched = [ln.split("\t")[1] for ln in (e.w / "schedule" / "block-1.tsv").read_text().splitlines()[1:]]
    assert len(sched) == 9
    assert all((e.w / "runs" / rid / "VALID").exists() and (e.w / "merge" / rid / "merged-1.md").exists() for rid in sched)
    text = e.log.read_text()
    assert max_overlap(text) == 2  # two reviewers at once, never more
    assert [ln for ln in text.splitlines() if ln.startswith("BUILD ")] == ["BUILD ensure_home", "BUILD ensure_master"]
    # the runs were started in schedule order
    started = [ln.split()[1] for ln in text.splitlines() if ln.startswith("START ")]
    assert len(started) == 9
    # a second call skips every finished run
    n = len(e.starts())
    assert e.run("run-block.sh", "1").returncode == 0 and len(e.starts()) == n


def test_smoke_passes_for_three_models_and_fails_on_a_mismatch(tmp_path):
    e = Env(tmp_path)
    r = e.run("smoke.sh")
    assert r.returncode == 0, r.stdout + r.stderr
    out = (e.w / "smoke.txt").read_text()
    assert out.count("PASS") == 3 and "FAIL" not in out
    for m in (ASTRA, OPUS, SONNET):
        assert f"requested={m} served={m}" in out
    r = e.run("smoke.sh", AVO_STUB_SERVE=f"{ASTRA}=other-model")
    assert r.returncode != 0
    out = (e.w / "smoke.txt").read_text()
    astra_line = next(ln for ln in out.splitlines() if f"requested={ASTRA}" in ln)
    assert "FAIL" in astra_line and "served=other-model" in astra_line and out.count("PASS") == 2


# ---------------------------------------------------------------- Task 13: the whole chain, no live model
def test_dry_run(tmp_path):
    """schedule -> run-block 1 -> anon -> judge opus and sonnet -> results, all with the stub claude and a tiny sandbox repo."""
    e = Env(tmp_path, AVO_ALLOW_UNFROZEN="1")
    py = [sys.executable, str(TOOLS / "avo.py")]
    assert subprocess.run(py + ["schedule"], capture_output=True, text=True, env=e.env).returncode == 0
    r = e.run("run-block.sh", "1")
    assert r.returncode == 0, r.stdout + r.stderr
    run_anon(e)
    for judge in ("opus", "sonnet"):
        r = e.run("judge.sh", judge)
        assert r.returncode == 0, r.stdout + r.stderr
    r = subprocess.run(py + ["results"], capture_output=True, text=True, env=e.env)
    assert r.returncode == 0, r.stderr

    block1 = [ln.split("\t")[1] for ln in (e.w / "schedule" / "block-1.tsv").read_text().splitlines()[1:]]
    assert len(block1) == 9
    assert sum((e.w / "runs" / rid / "VALID").exists() for rid in block1) == 9
    assert sum((e.w / "merge" / rid / "merged-1.md").exists() for rid in block1) == 9
    assert len(list((e.w / "scoring").glob("*/*/merged-anon.md"))) == 9
    for judge in ("opus", "sonnet"):
        assert len(list((e.w / "judges" / judge).glob("*/*/score.json"))) == 9
    assert not list((e.w / "scoring").rglob("score.json"))
    for p in (e.w / "scoring").rglob("*"):
        rel = str(p.relative_to(e.w / "scoring"))
        assert not any(bad in rel for bad in ("AST", "OPS", "SON", "astra", "opus", "sonnet", "claude")), rel
    text = (e.w / "RESULTS.md").read_text()
    rows = [ln for ln in text.splitlines() if ln.startswith("| b") and ln.count("|") > 10]
    assert len(rows) == 27 and sum("| yes |" in ln for ln in rows) == 9  # every run has a row; block 1 is valid, blocks 2 and 3 not run
    assert all(ln.split("|")[7].strip() == "VALID" for ln in rows if "| yes |" in ln)  # STATUS.md verdict column
    assert "## Old one-reviewer rows (not contemporaneous, one run per plan)" in text and "## AST versus OPS: leads" in text
    # no model other than the requested one served a reviewer or a judge
    served = {ln.split()[1] for ln in e.log.read_text().splitlines() if ln.startswith("START ")}
    assert served <= {ASTRA, OPUS, SONNET}


def test_judge_sh_never_overwrites_an_earlier_invalid_result(tmp_path):
    e = prepare_judging(tmp_path, runs=("b1-SON-AL",))
    assert e.run("judge.sh", "opus", AVO_STUB_SERVE=f"{OPUS}=other-model").returncode != 0
    d = next((e.w / "judges" / "opus" / "AL").iterdir())
    first = (d / "invalid-a1" / "meta.json").read_text()
    assert e.run("judge.sh", "opus", AVO_STUB_SERVE=f"{OPUS}=another-model").returncode != 0
    assert (d / "invalid-a1" / "meta.json").read_text() == first  # the earlier evidence is untouched
    assert (d / "invalid-a1.2" / "meta.json").exists() and (d / "invalid-a2.2" / "meta.json").exists()
