#!/usr/bin/env python3
"""avo.py: small tools of the astra-vs-opus eval (restore inputs, schedule, check attempts, count drops,
anonymize, check judges, build results). Run with `uv run python avo.py <command> ...`.

Env: AVO_W overrides the workspace root (default: the folder that holds tools/); AVO_TMP overrides /tmp.
"""
# ruff: noqa: N806  (the results builder keeps its line list in a variable named L, as the other tools do)
from __future__ import annotations

import argparse
import hashlib
import json
import os
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def workspace() -> Path:
    return Path(os.environ.get("AVO_W") or HERE.parent).resolve()


def tmp_root() -> Path:
    return Path(os.environ.get("AVO_TMP") or "/tmp")


# ---------------------------------------------------------------- constants (later tasks import these)
PLANS = [
    ("DS", "TASK-WF-designSpec-20261107-075614"),
    ("AL", "TASK-WF-makeTheAliasOnly-20261105-051649"),
    ("DE", "TASK-WF-design-20261108-041415"),
]
PLAN_ID = dict(PLANS)
PLAN_SHORT = {v: k for k, v in PLANS}
ARMS = [("AST", "gpt-6.3-astra"), ("OPS", "claude-opus-5-5"), ("SON", "claude-sonnet-5-5")]
ARM_MODEL = dict(ARMS)
SEED = 20261220

# pilot manifest hashes of the answer keys (sha256 of ground-truth.json) and candidate prefixes
GT_SHA256 = {
    "DS": "3e56551dc0046c9ff3f2e3f49fb2ccb82da8c63a8a781dbe13b0631ba8cb47e4",
    "AL": "79e3205775deace4a9b02810f16abecca0fe3c11e256e8d79b6893df45f5eb1e",
    "DE": "e3585b8e6bf11241cdaafbf2faf5e52fd4c6dfed2176b1e7269b6a54c97d5a3c",
}
CAND_SHA_PREFIX = {"DS": "044809e3", "AL": "cfd8f983", "DE": "71d4a745"}

PILOT_COMMIT = "b4db265a8"
SOURCE_COMMIT = "e866961d8^"
PILOT_DIR = ".dev/eval-workspaces/tasklist-review-panel/20261111-a1"
RESOLUTION_TEMPLATE_PATH = f"{PILOT_DIR}/arms/A/{PLAN_ID['DS']}/resolution.json"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def repo_root() -> Path:
    out = subprocess.run(["git", "-C", str(HERE), "rev-parse", "--show-toplevel"],
                         capture_output=True, text=True, check=True).stdout.strip()
    return Path(out)


def git_show(spec: str, repo: Path | None = None) -> bytes:
    repo = repo or repo_root()
    r = subprocess.run(["git", "-C", str(repo), "show", spec], capture_output=True)
    if r.returncode != 0:
        raise SystemExit(f"git show {spec} failed: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def write_if_changed(path: Path, data: bytes) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        return False
    path.write_bytes(data)
    return True


# ---------------------------------------------------------------- D1: prepare
def check_hash(name: str, data: bytes, expected: str, prefix_only: bool = False) -> None:
    """Fail loudly when the sha256 of data differs from the expected value (or prefix)."""
    got = sha256_bytes(data)
    ok = got.startswith(expected) if prefix_only else got == expected
    if not ok:
        raise SystemExit(f"HASH MISMATCH for {name}: expected {expected}{'...' if prefix_only else ''}, got {got}")


def prepare(w: Path, repo: Path | None = None, gt_sha: dict | None = None, cand_prefix: dict | None = None) -> list[str]:
    """Restore candidates, source.md, answer keys and the resolution template from git into w."""
    gt_sha = gt_sha or GT_SHA256
    cand_prefix = cand_prefix or CAND_SHA_PREFIX
    sums: list[str] = []
    for short, pid in PLANS:
        cand = git_show(f"{PILOT_COMMIT}:{PILOT_DIR}/{pid}/candidate.md", repo)
        check_hash(f"{pid}/candidate.md", cand, cand_prefix[short], prefix_only=True)
        gt = git_show(f"{PILOT_COMMIT}:{PILOT_DIR}/{pid}/ground-truth.json", repo)
        check_hash(f"{pid}/ground-truth.json", gt, gt_sha[short])
        src = git_show(f"{SOURCE_COMMIT}:.dev/tasks/done/{pid}/source.md", repo)
        write_if_changed(w / "inputs" / pid / "candidate.md", cand)
        write_if_changed(w / "inputs" / pid / "source.md", src)
        write_if_changed(w / "keys" / pid / "ground-truth.json", gt)
    tmpl = git_show(f"{PILOT_COMMIT}:{RESOLUTION_TEMPLATE_PATH}", repo)
    json.loads(tmpl)
    write_if_changed(w / "keys" / "resolution-template.json", tmpl)
    for p in sorted((w / "inputs").rglob("*")):
        if p.is_file() and p.name != "SHA256SUMS":
            sums.append(f"{sha256_bytes(p.read_bytes())}  {p.relative_to(w / 'inputs')}")
    write_if_changed(w / "inputs" / "SHA256SUMS", ("\n".join(sums) + "\n").encode())
    return sums


def cmd_prepare(argv: list[str]) -> int:
    argparse.ArgumentParser(prog="avo.py prepare").parse_args(argv)
    sums = prepare(workspace())
    print(f"prepare ok: {len(sums)} input files, hashes match the pilot manifest")
    return 0


# ---------------------------------------------------------------- D2: schedule
SCHEDULE_HEADER = ["pos", "run_id", "arm", "model", "plan_short", "plan_id"]


def build_schedule(seed: int = SEED, blocks: int = 3) -> list[list[dict]]:
    """One random.Random(seed) shuffles block 1, then block 2, then block 3; the 9 arm-plan pairs start in arm-major order."""
    rng = random.Random(seed)
    canon = [(arm, model, short, pid) for arm, model in ARMS for short, pid in PLANS]
    out = []
    for b in range(1, blocks + 1):
        pairs = list(canon)
        rng.shuffle(pairs)
        out.append([
            {"pos": str(i), "run_id": f"b{b}-{arm}-{short}", "arm": arm, "model": model,
             "plan_short": short, "plan_id": pid}
            for i, (arm, model, short, pid) in enumerate(pairs, 1)
        ])
    return out


def write_schedule(w: Path, seed: int = SEED) -> list[Path]:
    paths = []
    for b, rows in enumerate(build_schedule(seed), 1):
        text = "\t".join(SCHEDULE_HEADER) + "\n" + "".join("\t".join(r[c] for c in SCHEDULE_HEADER) + "\n" for r in rows)
        p = w / "schedule" / f"block-{b}.tsv"
        write_if_changed(p, text.encode())
        paths.append(p)
    return paths


def read_row(w: Path, run_id: str) -> dict:
    for p in sorted((w / "schedule").glob("block-*.tsv")):
        lines = p.read_text().splitlines()
        cols = lines[0].split("\t")
        for ln in lines[1:]:
            vals = ln.split("\t")
            if vals[1] == run_id:
                return dict(zip(cols, vals))
    raise SystemExit(f"run id {run_id} is not in any schedule file under {w / 'schedule'}")


def cmd_schedule(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py schedule")
    ap.add_argument("--seed", type=int, default=SEED)
    a = ap.parse_args(argv)
    paths = write_schedule(workspace(), a.seed)
    print("schedule ok: " + " ".join(str(p.relative_to(workspace())) for p in paths))
    return 0


def cmd_row(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py row")
    ap.add_argument("run_id")
    a = ap.parse_args(argv)
    print(json.dumps(read_row(workspace(), a.run_id)))
    return 0


# ---------------------------------------------------------------- D4: attempt checker
def load_stream(path: Path) -> list[dict]:
    events = []
    for ln in Path(path).read_text(errors="replace").splitlines():
        ln = ln.strip()
        if not ln:
            continue
        try:
            ev = json.loads(ln)
        except json.JSONDecodeError:
            continue
        if isinstance(ev, dict):
            events.append(ev)
    return events


def block_structure(report: str) -> tuple[bool, str | None]:
    """Structure only (heading, one closed findings-v1 block); per-line errors do not count here."""
    from superclaude.cli.review.findings import parse_block

    for e in parse_block(report)["errors"]:
        msg = e["msg"]
        if ("heading '## Findings block' is missing" in msg or "no fenced block with info string" in msg
                or "not closed" in msg or "more than one findings-v1 block" in msg):
            return False, msg
    return True, None


def tool_inputs(events: list[dict]) -> list[str]:
    """JSON text of the input of every tool_use block of every assistant event (any tool, any thread)."""
    out = []
    for ev in events:
        if ev.get("type") != "assistant":
            continue
        content = (ev.get("message") or {}).get("content")
        if not isinstance(content, list):
            continue
        for blk in content:
            if isinstance(blk, dict) and blk.get("type") == "tool_use":
                out.append(json.dumps(blk.get("input"), sort_keys=True))
    return out


def check_attempt(events: list[dict], model: str, exit_code: int, wall_s: float, role: str = "reviewer") -> tuple[dict, str]:
    """Returns (meta, report text). verdict is VALID or 'INVALID <first failing reason>'."""
    result = None
    for ev in events:
        if ev.get("type") == "result":
            result = ev
    report = str((result or {}).get("result") or "")
    main_models = sorted({(ev.get("message") or {}).get("model") for ev in events
                          if ev.get("type") == "assistant" and not ev.get("parent_tool_use_id")
                          and (ev.get("message") or {}).get("model")})
    usage_models = sorted(((result or {}).get("modelUsage") or {}).keys())
    model_ok = main_models == [model] and usage_models == [model]
    inputs = tool_inputs(events)
    opened = [t for t in inputs if "source.md" in t]
    contaminated = any("ground-truth" in t or "astra-vs-opus" in t for t in inputs)
    api_error = bool(result and result.get("is_error")) or report.lstrip().startswith("API Error")
    block_ok, block_msg = block_structure(report) if role == "reviewer" else (True, None)
    mu = (result or {}).get("modelUsage") or {}
    meta = {
        "role": role,
        "model": model,
        "served_main": main_models,
        "served_usage": usage_models,
        "model_ok": model_ok,
        "block_ok": block_ok,
        "block_error": block_msg,
        "api_error": api_error,
        "empty_or_refused": len(report) < 400 or not block_ok or bool(re.search(r"\bincomplete\b", report[:600], re.I)),
        "source_opened": bool(opened),
        "source_open_count": len(opened),
        "contaminated": contaminated,
        "output_tokens": sum(int(v.get("outputTokens", 0)) for v in mu.values()),
        "output_tokens_main": int(((result or {}).get("usage") or {}).get("output_tokens", 0)),
        "wall_s": wall_s,
        "exit": exit_code,
        "timed_out": exit_code == 124,
        "num_turns": (result or {}).get("num_turns"),
    }
    reasons = []
    if exit_code != 0:
        reasons.append("timeout (exit 124)" if exit_code == 124 else f"exit code {exit_code}")
    if result is None:
        reasons.append("no result event")
    if api_error:
        reasons.append("API error")
    if not model_ok:
        reasons.append(f"served model {main_models}/{usage_models} is not the requested {model}")
    if role == "reviewer":
        if not block_ok:
            reasons.append(f"findings block problem: {block_msg}")
        if contaminated:
            reasons.append("contaminated: a tool call named ground-truth or the eval folder")
    meta["verdict"] = "VALID" if not reasons else "INVALID " + reasons[0]
    meta["invalid_reasons"] = reasons
    return meta, report


def cmd_check_attempt(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py check-attempt")
    ap.add_argument("stream")
    ap.add_argument("--model", required=True)
    ap.add_argument("--exit", dest="exit_code", type=int, default=0)
    ap.add_argument("--wall", type=float, default=0.0)
    ap.add_argument("--out-md", required=True)
    ap.add_argument("--role", choices=["reviewer", "judge"], default="reviewer")
    a = ap.parse_args(argv)
    meta, report = check_attempt(load_stream(Path(a.stream)), a.model, a.exit_code, a.wall, a.role)
    Path(a.out_md).write_text(report)
    print(json.dumps(meta))
    return 0


# ---------------------------------------------------------------- D5: drop count and sanitize
def _findings_block(report: str):
    """(heading regex match line index, last findings-v1 block as (fence line, [(lineno, text)], closed)) or (None, None)."""
    from superclaude.cli.review.findings import _HEAD_FINDINGS, _blocks_after

    found, blocks = _blocks_after(report, _HEAD_FINDINGS, "findings-v1")
    if not found or not blocks:
        return None, None
    m = _HEAD_FINDINGS.search(report)
    return report.count("\n", 0, m.start()), blocks[-1]


def count_drops(report: str, ledger: dict | None = None, merge_input: str = "original") -> dict:
    """Drop count from the report alone, with the merge's own parser; the ledger (when given) is a cross-check."""
    from superclaude.cli.review.findings import parse_block

    _, blk = _findings_block(report)
    raw = 0
    if blk is not None:
        for _, text in blk[1]:
            if not text.strip():
                continue
            try:
                obj = json.loads(text)
            except json.JSONDecodeError:
                raw += 1
                continue
            if isinstance(obj, dict) and "prior" in obj:
                continue
            raw += 1
    parsed = parse_block(report)
    accepted = len(parsed["findings"])
    out = {
        "raw_lines": raw,
        "accepted": accepted,
        "dropped": raw - accepted,
        "reasons": [{"line": e["line"], "msg": e["msg"]} for e in parsed["errors"]],
        "merge_input": merge_input,
    }
    if ledger is not None:
        members = sum(1 for row in ledger.get("rows", []) for m in row.get("members", []) if m.get("reviewer_id") == "R1")
        out["ledger_members"] = members
        out["ledger_matches_accepted"] = members == accepted
    return out


def sanitize_report(report: str) -> str:
    """Report text up to the findings heading, then the heading and one closed findings-v1 fence holding only the lines
    the merge's parser accepts (original text), then the original final verdict line."""
    from superclaude.cli.review.findings import PRIOR_STATUSES, _check_finding

    head_idx, blk = _findings_block(report)
    if blk is None:
        return report
    lines = report.splitlines()
    kept, seen = [], set()
    for _, text in blk[1]:
        if not text.strip():
            continue
        try:
            obj = json.loads(text)
        except json.JSONDecodeError:
            continue
        if not isinstance(obj, dict):
            continue
        if "prior" in obj:
            # same rule as parse_block: a prior line needs a non-empty prior id and a status resolved, open or regressed
            if isinstance(obj.get("prior"), str) and obj["prior"] and obj.get("status") in PRIOR_STATUSES:
                kept.append(text)
            continue
        if _check_finding(obj, seen) is None:
            seen.add(obj["id"])
            kept.append(text)
    verdict = next((ln for ln in reversed(lines) if re.match(r"^\s*verdict:\s*(PASS|FAIL)\b", ln)), None)
    out = lines[: head_idx + 1] + ["", "```findings-v1"] + kept + ["```", ""]
    if verdict:
        out.append(verdict)
    return "\n".join(out) + "\n"


def cmd_drops(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py drops")
    ap.add_argument("report")
    ap.add_argument("--out", required=True)
    ap.add_argument("--ledger")
    ap.add_argument("--merge-input", choices=["original", "sanitized"], default="original")
    a = ap.parse_args(argv)
    ledger = json.loads(Path(a.ledger).read_text()) if a.ledger and Path(a.ledger).exists() else None
    d = count_drops(Path(a.report).read_text(), ledger, a.merge_input)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(d, indent=1) + "\n")
    print(json.dumps({k: d[k] for k in ("raw_lines", "accepted", "dropped", "merge_input")}))
    return 0


def cmd_sanitize(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py sanitize")
    ap.add_argument("report")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    Path(a.out).write_text(sanitize_report(Path(a.report).read_text()))
    return 0


# ---------------------------------------------------------------- D6: anonymize and label
MODEL_WORDS = re.compile(r"astra|opus|sonnet|gpt-?6|claude|anthropic|gemini|grok|haiku", re.I)
LABELS = "ABCDEFGHI"


def label_map(seed: int = SEED + 1) -> dict[str, dict[str, str]]:
    """plan_short -> {run_id: label}. One shuffle per plan, over the fixed list of that plan's 9 run ids (3 blocks x 3 arms),
    plans in canonical order, so a late or missing run never moves another run's label."""
    rng = random.Random(seed)
    out: dict[str, dict[str, str]] = {}
    for short, _pid in PLANS:
        run_ids = [f"b{b}-{arm}-{short}" for b in (1, 2, 3) for arm, _m in ARMS]
        letters = list(LABELS)
        rng.shuffle(letters)
        out[short] = dict(zip(run_ids, letters))
    return out


def anonymize_text(text: str) -> tuple[str, int]:
    """Redact the candidate path, the report path and every model word; returns (text, number of model-word replacements)."""
    text = re.sub(r"^(candidate: ).*?( sha256 [0-9a-f]{64})\s*$", r"\1<candidate file>\2", text, flags=re.M)
    text = re.sub(r"^(- R1: report ).*?(, block ok (?:true|false))\s*$", r"\1<redacted>\2", text, flags=re.M)
    return MODEL_WORDS.subn("<model>", text)


def anonymize_all(w: Path) -> dict:
    labels = label_map()
    key: dict[str, dict] = {}
    log_rows = []
    for short, pid in PLANS:
        key[short] = {}
        for rid, label in labels[short].items():
            merged = w / "merge" / rid / "merged-1.md"
            if not merged.exists():
                continue
            arm = rid.split("-")[1]
            text, n = anonymize_text(merged.read_text())
            write_if_changed(w / "scoring" / short / label / "merged-anon.md", text.encode())
            key[short][label] = {"run_id": rid, "arm": arm, "model": ARM_MODEL[arm], "plan_id": pid}
            log_rows.append(f"{short}\t{label}\t{n}")
    write_if_changed(w / "keys" / "label-key.json", (json.dumps(key, indent=1, sort_keys=True) + "\n").encode())
    write_if_changed(w / "scoring" / "anon-log.tsv", ("plan\tlabel\tmodel_word_replacements\n" + "\n".join(log_rows) + "\n").encode())
    return key


def cmd_anon(argv: list[str]) -> int:
    argparse.ArgumentParser(prog="avo.py anon").parse_args(argv)
    key = anonymize_all(workspace())
    print("anon ok: " + ", ".join(f"{s}={len(v)}" for s, v in key.items()))
    return 0


# ---------------------------------------------------------------- D7: judge-check
SCORE_KEYS = ["label", "combo", "package", "gt_total", "gt_covered_any", "gt_covered_blocking", "ledger_rows_total",
              "ledger_rows_blocking", "blocking_rows_gt_matched", "wrong_blockers", "notes"]


def judge_problems(score_text: str, gt: dict) -> list[str]:
    """Empty list when the judge's score.json is valid for this ground truth."""
    try:
        s = json.loads(score_text)
    except json.JSONDecodeError as e:
        return [f"not valid JSON: {e.msg}"]
    if not isinstance(s, dict):
        return ["score.json is not a JSON object"]
    problems = [f"missing key {k}" for k in SCORE_KEYS if k not in s]
    if problems:
        return problems
    ids = {it["id"] for it in gt["items"]}
    for k in ("gt_covered_any", "gt_covered_blocking"):
        if not isinstance(s[k], list):
            problems.append(f"{k} is not a list")
        else:
            problems += [f"{k} holds {x!r}, which is not a ground-truth id" for x in s[k] if x not in ids]
    if not problems and not set(s["gt_covered_blocking"]) <= set(s["gt_covered_any"]):
        problems.append("gt_covered_blocking is not a subset of gt_covered_any")
    if s["gt_total"] != len(gt["items"]):
        problems.append(f"gt_total is {s['gt_total']!r} but the ground truth has {len(gt['items'])} items")
    for k in ("ledger_rows_total", "ledger_rows_blocking", "blocking_rows_gt_matched", "wrong_blockers"):
        if not isinstance(s[k], int) or isinstance(s[k], bool) or s[k] < 0:
            problems.append(f"{k} is not a non-negative integer")
    return problems


def cmd_judge_check(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py judge-check")
    ap.add_argument("score")
    ap.add_argument("ground_truth")
    a = ap.parse_args(argv)
    try:
        text = Path(a.score).read_text()
    except OSError as e:
        print(f"INVALID cannot read {a.score}: {e}")
        return 1
    problems = judge_problems(text, json.loads(Path(a.ground_truth).read_text()))
    print("OK" if not problems else "INVALID " + "; ".join(problems))
    return 1 if problems else 0


def cmd_plan_id(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py plan-id")
    ap.add_argument("short", choices=list(PLAN_ID))
    print(PLAN_ID[ap.parse_args(argv).short])
    return 0


# ---------------------------------------------------------------- D8: results
import statistics  # noqa: E402

JUDGES = ["opus", "sonnet"]
OLD_ROWS_TITLE = "Old one-reviewer rows (not contemporaneous, one run per plan)"
# columns: row, source, defects found (of 14), real blocking found (of 8), wrong blockers, control found (of 2), output tokens, wall seconds
OLD_ROWS = [
    ("Sonnet alone (pilot arm A, no source.md shipped)", "PILOT-REPORT.md, arm A", "1", "0", "0", "1", "93,098", "702"),
    ("sol alone", "COMBO-REPORT.md, FINAL RESULTS, AS SCORED", "1.00", "1.00", "3.00", "0.00", "11,588", "410"),
    ("terra alone", "COMBO-REPORT.md, FINAL RESULTS, AS SCORED", "1.00", "1.00", "4.00", "0.00", "7,241", "182"),
]


def median_range(values) -> tuple[float, float, float] | None:
    """(median, min, max) over the values that are not None, or None when there are none."""
    v = sorted(x for x in values if x is not None)
    return (statistics.median(v), v[0], v[-1]) if v else None


def _cond(series: dict[str, list]) -> tuple[bool, int, str]:
    """(conditions 1 and 2 hold, direction +1 AST higher / -1 OPS higher / 0, why not) for one judge's three series."""
    for arm in ("AST", "OPS", "SON"):
        if len(series.get(arm, [])) != 3 or any(x is None for x in series[arm]):
            return False, 0, f"{arm} has fewer than 3 valid runs in the series"
    a, o, s = (median_range(series[k]) for k in ("AST", "OPS", "SON"))
    direction = (a[0] > o[0]) - (a[0] < o[0])
    if not (a[2] < o[1] or o[2] < a[1]):
        return False, direction, "the AST and OPS ranges overlap"
    return True, direction, ""


def lead(series_by_judge: dict[str, dict[str, list]], count: bool, judged: bool) -> dict:
    """The comparison rule of PREREG.md for AST versus OPS on one measure; series_by_judge maps a judge (or 'none') to
    {arm: [3 values]}. A lead needs: (1) the AST and OPS ranges do not overlap, (2) the median gap is larger than SON's own range
    and, for a count, at least 2, (3) conditions 1 and 2 hold in the same direction under both judges (judged measures only)."""
    if judged and len(series_by_judge) < 2:
        return {"lead": False, "direction": 0, "why": "needs both judges"}
    directions = []
    for judge, series in series_by_judge.items():
        ok, direction, why = _cond(series)
        if not ok:
            return {"lead": False, "direction": direction, "why": f"{judge}: {why}"}
        a, o, s = (median_range(series[k]) for k in ("AST", "OPS", "SON"))
        gap = abs(a[0] - o[0])
        if not gap > (s[2] - s[1]):
            return {"lead": False, "direction": direction, "why": f"{judge}: the median gap {gap:g} is not larger than SON's range {s[2] - s[1]:g}"}
        if count and gap < 2:
            return {"lead": False, "direction": direction, "why": f"{judge}: a count gap of {gap:g} is under 2"}
        directions.append(direction)
    if len(set(directions)) != 1:
        return {"lead": False, "direction": 0, "why": "the judges disagree on the direction"}
    return {"lead": True, "direction": directions[0], "why": ""}


def _read_json(p: Path):
    try:
        return json.loads(p.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def all_run_ids() -> list[tuple[str, str, str, str]]:
    return [(f"b{b}-{arm}-{short}", arm, short, f"b{b}") for b in (1, 2, 3) for arm, _m in ARMS for short, _p in PLANS]


def read_status(w: Path) -> dict[str, dict]:
    """STATUS.md: one tab-separated line per finished run (run_id arm plan start end exit served verdict attempts wall_s output_tokens);
    the last line of a run id wins."""
    cols = ["run_id", "arm", "plan", "start", "end", "exit", "served", "verdict", "attempts", "wall_s", "output_tokens"]
    out: dict[str, dict] = {}
    p = w / "STATUS.md"
    for ln in (p.read_text().splitlines() if p.exists() else []):
        parts = ln.split("\t")
        if ln.startswith("#") or len(parts) != len(cols):
            continue
        out[parts[0]] = dict(zip(cols, parts))
    return out


def load_results_data(w: Path) -> dict:
    key = _read_json(w / "keys" / "label-key.json") or {}
    status = read_status(w)
    gt_blocking = {}
    for short, pid in PLANS:
        gt = _read_json(w / "keys" / pid / "ground-truth.json") or {"items": []}
        gt_blocking[short] = {it["id"] for it in gt["items"] if it.get("blocking_in_implement")}
    runs = []
    for rid, arm, short, block in all_run_ids():
        d = w / "runs" / rid
        attempts = [m for p in sorted(d.glob("a*.meta.json")) if (m := _read_json(p))]
        for p in sorted((w / "runs" / "invalid").glob(f"{rid}-a*/a*.meta.json")):
            if m := _read_json(p):
                attempts.append(m)
        attempts.sort(key=lambda m: m.get("attempt", 0))
        valid = (d / "VALID").exists()
        vmeta = _read_json(d / "meta.json") if valid else None
        last = vmeta or (attempts[-1] if attempts else {})
        drops = _read_json(w / "merge" / rid / "drops.json") or {}
        label = next((lb for lb, rec in (key.get(short) or {}).items() if rec["run_id"] == rid), None)
        judge = {}
        for j in JUDGES:
            s = _read_json(w / "judges" / j / short / label / "score.json") if label else None
            if s:
                real = [g for g in s["gt_covered_blocking"] if g in gt_blocking[short]]
                judge[j] = {"found": list(s["gt_covered_any"]), "blocking": list(s["gt_covered_blocking"]),
                            "wrong": int(s["wrong_blockers"]), "real": real}
        runs.append({
            "run_id": rid, "arm": arm, "plan": short, "block": block, "valid": valid, "attempts": len(attempts),
            "served": ",".join(last.get("served_usage", [])) or "none",
            "status_verdict": (status.get(rid) or {}).get("verdict", "-"),
            "wall_valid": (vmeta or {}).get("wall_s"), "wall_total": sum(m.get("wall_s", 0) for m in attempts),
            "tok_valid": (vmeta or {}).get("output_tokens"), "tok_total": sum(m.get("output_tokens", 0) for m in attempts),
            "raw_lines": drops.get("raw_lines"), "dropped": drops.get("dropped"),
            "merge": "UNMERGED" if (w / "merge" / rid / "UNMERGED").exists() else drops.get("merge_input", "-"),
            "source_opened": (vmeta or {}).get("source_opened"), "empty": (vmeta or {}).get("empty_or_refused"),
            "timeouts": sum(1 for m in attempts if m.get("timed_out")), "judge": judge,
        })
    return {"runs": runs, "gt_blocking": gt_blocking, "key": key}


def _series(runs, arm, judge, measure, plans):
    """Three per-replicate values for one arm (None when a run of the replicate is missing, invalid or not judged)."""
    out = []
    for b in ("b1", "b2", "b3"):
        rs = [r for r in runs if r["arm"] == arm and r["block"] == b and r["plan"] in plans]
        if len(rs) != len(plans) or not all(r["valid"] for r in rs):
            out.append(None)
            continue
        if measure == "tokens":
            out.append(sum(r["tok_valid"] for r in rs))
        elif measure == "wall":
            out.append(sum(r["wall_valid"] for r in rs))
        elif measure == "dropped":
            out.append(sum(r["dropped"] for r in rs) if all(r["dropped"] is not None for r in rs) else None)
        else:
            if not all(judge in r["judge"] for r in rs):
                out.append(None)
                continue
            if measure == "found":
                out.append(sum(len(r["judge"][judge]["found"]) for r in rs))
            elif measure == "real":
                out.append(sum(len(r["judge"][judge]["real"]) for r in rs))
            elif measure == "wrong":
                out.append(sum(r["judge"][judge]["wrong"] for r in rs))
            elif measure == "per100k":
                tok = sum(r["tok_valid"] for r in rs)
                out.append(sum(len(r["judge"][judge]["found"]) for r in rs) / tok * 100000 if tok else None)
    return out


# (label, measure key, count?, judged?, plans)
COMBINED = ("DS", "AL")
MEASURES = [
    ("defects found (of 14)", "found", True, True, COMBINED),
    ("real blocking found (of 8)", "real", True, True, COMBINED),
    ("wrong blockers", "wrong", True, True, COMBINED),
    ("reviewer output tokens", "tokens", False, False, COMBINED),
    ("wall seconds", "wall", False, False, COMBINED),
    ("found per 100k tokens", "per100k", False, True, COMBINED),
    ("findings dropped by the merge", "dropped", True, False, COMBINED),
    ("control found (of 2)", "found", True, True, ("DE",)),
    ("control wrong blockers", "wrong", True, True, ("DE",)),
    ("control reviewer output tokens", "tokens", False, False, ("DE",)),
    ("control wall seconds", "wall", False, False, ("DE",)),
]


def _fmt(mr) -> str:
    return "n/a" if mr is None else f"{mr[0]:g} [{mr[1]:g} to {mr[2]:g}]"


def build_results(w: Path) -> str:
    data = load_results_data(w)
    runs = data["runs"]
    L: list[str] = []
    L.append("# RESULTS: gpt-6.3-astra (AST) versus claude-opus-5-5 (OPS), with claude-sonnet-5-5 (SON) as the reference\n")
    L.append("Generated by `tools/avo.py results` from STATUS.md, the run and merge folders, the label key and the two judges' score.json files. "
             "No model call. Judges: `opus` and `sonnet`. Real blocking = a judge-blocking item whose ground-truth item has `blocking_in_implement` true.\n")
    # ---- one row per run
    L.append("## Every run (valid or not)\n")
    L.append("| run | arm | plan | attempts | valid | served | STATUS.md verdict | wall s (valid / all) | out tokens (valid / all) | block lines | dropped | merge | source.md opened | empty or refused | timeouts | opus: found / blocking / wrong / real | sonnet: found / blocking / wrong / real |")
    L.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in runs:
        def jc(j):
            s = r["judge"].get(j)
            return "-" if not s else f"{','.join(s['found']) or '-'} / {','.join(s['blocking']) or '-'} / {s['wrong']} / {','.join(s['real']) or '-'}"
        valid = "yes" if r["valid"] else ("no" if r["attempts"] else "not run")
        L.append(f"| {r['run_id']} | {r['arm']} | {r['plan']} | {r['attempts']} | {valid} | {r['served']} | {r['status_verdict']} | {r['wall_valid'] if r['wall_valid'] is not None else '-'} / {r['wall_total']} | "
                 f"{r['tok_valid'] if r['tok_valid'] is not None else '-'} / {r['tok_total']} | {r['raw_lines'] if r['raw_lines'] is not None else '-'} | "
                 f"{r['dropped'] if r['dropped'] is not None else '-'} | {r['merge']} | {r['source_opened'] if r['source_opened'] is not None else '-'} | "
                 f"{r['empty'] if r['empty'] is not None else '-'} | {r['timeouts']} | {jc('opus')} | {jc('sonnet')} |")
    unmerged = [r["run_id"] for r in runs if r["merge"] == "UNMERGED"]
    L.append("\nUnmerged valid runs (the merge failed on the original and on the sanitized report): " + (", ".join(unmerged) or "none") + "\n")
    # ---- per arm and per plan
    for j in JUDGES:
        L.append(f"## Per arm and per plan, judge {j} (median [range] over valid runs)\n")
        L.append("| arm | plan | valid runs | defects found | real blocking | wrong blockers | out tokens | wall s | dropped | source.md opened | empty or refused | timeouts |")
        L.append("|---|---|---|---|---|---|---|---|---|---|---|---|")
        for arm, _m in ARMS:
            for short, _p in PLANS:
                rs = [r for r in runs if r["arm"] == arm and r["plan"] == short and r["valid"]]
                js = [r for r in rs if j in r["judge"]]
                allr = [r for r in runs if r["arm"] == arm and r["plan"] == short]
                L.append(f"| {arm} | {short} | {len(rs)} | {_fmt(median_range([len(r['judge'][j]['found']) for r in js]))} | "
                         f"{_fmt(median_range([len(r['judge'][j]['real']) for r in js]))} | {_fmt(median_range([r['judge'][j]['wrong'] for r in js]))} | "
                         f"{_fmt(median_range([r['tok_valid'] for r in rs]))} | {_fmt(median_range([r['wall_valid'] for r in rs]))} | "
                         f"{_fmt(median_range([r['dropped'] for r in rs if r['dropped'] is not None]))} | {sum(1 for r in rs if r['source_opened'])} | "
                         f"{sum(1 for r in rs if r['empty'])} | {sum(r['timeouts'] for r in allr)} |")
        L.append("")
    # ---- series and leads
    L.append("## Per arm: the combined defect-rich series (DS plus AL per replicate) and the control series (DE)\n")
    verdicts = []
    for label, key, count, judged, plans in MEASURES:
        series = {j: {arm: _series(runs, arm, j, key, plans) for arm, _m in ARMS} for j in (JUDGES if judged else ["none"])}
        L.append(f"### {label}\n")
        L.append("| judge | AST | OPS | SON |")
        L.append("|---|---|---|---|")
        for j, per_arm in series.items():
            L.append(f"| {j} | " + " | ".join(_fmt(median_range(per_arm[a])) for a in ("AST", "OPS", "SON")) + " |")
        L.append("")
        verdicts.append((label, series, lead(series, count, judged)))
    L.append("## AST versus OPS: leads\n")
    L.append("A lead worth a bigger run needs: the AST and OPS ranges do not overlap, the median gap is larger than SON's own range (and at least 2 for a count), "
             "and both judges agree on the direction. No significance test; n=3 per arm.\n")
    L.append("| measure | AST (per judge) | OPS (per judge) | SON range (per judge) | verdict |")
    L.append("|---|---|---|---|---|")
    for label, series, v in verdicts:
        def cell(arm):
            return "; ".join(f"{j}: {_fmt(median_range(per[arm]))}" for j, per in series.items())
        sonr = "; ".join(f"{j}: " + ("n/a" if median_range(per['SON']) is None else f"{median_range(per['SON'])[2] - median_range(per['SON'])[1]:g}") for j, per in series.items())
        verdict = ("lead (" + ("AST higher" if v["direction"] > 0 else "OPS higher") + ")") if v["lead"] else f"no lead ({v['why']})"
        L.append(f"| {label} | {cell('AST')} | {cell('OPS')} | {sonr} | {verdict} |")
    # ---- judge disagreements
    L.append("\n## Judge disagreements (items found by one judge only)\n")
    L.append("| run | item | found by |")
    L.append("|---|---|---|")
    rows = []
    for r in runs:
        if all(j in r["judge"] for j in JUDGES):
            a, b = set(r["judge"]["opus"]["found"]), set(r["judge"]["sonnet"]["found"])
            rows += [f"| {r['run_id']} | {g} | opus only |" for g in sorted(a - b)] + [f"| {r['run_id']} | {g} | sonnet only |" for g in sorted(b - a)]
    L += rows or ["| none | - | - |"]
    # ---- old rows
    L.append(f"\n## {OLD_ROWS_TITLE}\n")
    L.append("| row | source | defects found (of 14) | real blocking found (of 8) | wrong blockers | control found (of 2) | output tokens | wall s |")
    L.append("|---|---|---|---|---|---|---|---|")
    for row in OLD_ROWS:
        L.append("| " + " | ".join(row) + " |")
    L.append("")
    return "\n".join(L)


def cmd_results(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="avo.py results")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    w = workspace()
    out = Path(a.out) if a.out else w / "RESULTS.md"
    out.write_text(build_results(w))
    print(f"results ok: {out}")
    return 0


# ---- end of commands ----

COMMANDS = {
    "prepare": cmd_prepare,
    "schedule": cmd_schedule,
    "row": cmd_row,
    "check-attempt": cmd_check_attempt,
    "drops": cmd_drops,
    "sanitize": cmd_sanitize,
    "anon": cmd_anon,
    "judge-check": cmd_judge_check,
    "plan-id": cmd_plan_id,
    "results": cmd_results,
}


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv or argv[0] not in COMMANDS:
        print("usage: avo.py {" + ",".join(COMMANDS) + "} ...", file=sys.stderr)
        return 2
    return COMMANDS[argv[0]](argv[1:])


if __name__ == "__main__":
    sys.exit(main())
