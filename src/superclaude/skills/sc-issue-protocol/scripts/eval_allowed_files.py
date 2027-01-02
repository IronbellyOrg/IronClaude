#!/usr/bin/env python3
"""The allowed-files eval of issue 1616: frozen inputs, scoring, report and model choice.

Standard library only. This is not a claim step. It compares the models that can build
the allowed-files list (``refs/allowed-files.md``) with a gold list that one reference
model built for the same issues, on accuracy, cost and speed, and picks the model the
``issue-allowed-files`` agent is pinned to. Every scored call is made by a person's
launcher, never by a test; this script only freezes, checks, scores and reports.

One work directory (``--work-dir``) holds ``cases.json``, ``models.json``,
``prices.json``, ``rule.json``, ``gold.json``, ``calls.jsonl`` and ``replies/``.

Usage:
    eval_allowed_files.py freeze --work-dir <dir> --stage inputs|gold
        Write or extend ``manifest.json`` with the sha256 of the frozen files and the
        UTC time. Stage ``inputs``: cases, models, prices, rule, the finder ref and the
        two scripts. Stage ``gold``: ``gold.json`` (stage ``inputs`` must verify first).
        A stage that is already frozen is refused: a new freeze means starting over and
        rerunning every scored call, never rescoring.
    eval_allowed_files.py verify --work-dir <dir> --stage inputs|gold
        Exit 1 with ``refused:frozen-changed:<name>`` when a frozen file differs.
    eval_allowed_files.py build-gold --work-dir <dir>
        Write ``gold.json`` from the highest-attempt gold reply of every case.
    eval_allowed_files.py score --work-dir <dir>
        Write ``scores.json``: the score of every valid candidate call.
    eval_allowed_files.py report --work-dir <dir>
        Write ``results.json`` and ``results.md``.
    eval_allowed_files.py select --work-dir <dir>
        Apply the frozen rule and write ``chosen-model.json``, or exit 1 with
        ``refused:no-model-eligible:<why>``.
    eval_allowed_files.py run --role gold|candidate --work-dir <dir> [--model <picker id>]
            [--case <n>] [--dry-run] [--upstream <url>] [--checkout-root <dir>]
            [--shared-log [--proxy-log <path>]] [--probe --expect <native id>
            [--probe-tag <tag>]]
        Make the model calls, one at a time. Each call runs through its own proxy on its
        own port with a new log file (``<work-dir>/proxy-logs/``), so the log holds that
        call only; the shared proxy log mixes the lines of every session of the
        workspace (probe 1, 2026-12-22), so ``--shared-log`` is for rehearsal only: it
        cannot tell another session's lines from this call's. A foreign line that names
        another model makes the row ``unknown``, but a foreign line that matches the
        request and names the expected model can still make it ``served``. The gateway
        address that the proxy prints at its start is removed from the proxy's log and
        error file when the call ends. The call's reply, output and log window are saved with
        the user and password part of any ``http`` or ``https`` address masked.
        Each pair of ``models.json`` and ``cases.json`` without an accepted row gets
        one new attempt: the case's base commit is extracted with ``git archive`` into a
        temporary folder (``.claude`` left out) that is removed after the call; the
        prompt is the whole of ``refs/allowed-files.md``, the saved issue text and the
        line naming the checkout root; one row goes to ``calls.jsonl`` and the reply to
        ``replies/``. Status follows the gateway attribution rule (``attribute``). A
        pair is skipped when its highest-attempt row is ``served`` and, for role gold,
        its ``check`` is ``ok``; a candidate reply that the list checker refuses is an
        accuracy result and is never retried. A ``--shared-log`` row (``isolated`` not
        true) never counts: its pair is not skipped, not scored and not built into a
        gold list. A gold row counts only when its isolated
        log shows the expected Opus model on every answer (a tier id can be answered by
        another model of its tier). ``--dry-run`` prints the proxy plan and each command
        and writes nothing. ``--probe`` makes one call for ``--model`` (``--expect`` is
        the native model id the proxy should name) against a built-in issue text in the
        current checkout, reads no ``models.json``, ``cases.json`` or ``manifest.json``
        and writes only under ``<work-dir>/probe-<role>/``. Settled by probe 1
        (2026-12-22): the headless JSON fields (``usage``, ``total_cost_usd``,
        ``duration_ms``), the ``--tools`` flag, and that ``claude -p`` goes through the
        proxy that ``ANTHROPIC_BASE_URL`` names.

``score``, ``report`` and ``select`` verify both frozen stages first; ``run`` verifies
stage ``inputs`` (and stage ``gold`` for role candidate) unless it is a probe.

Exit codes: 0 success, 1 refused (``refused:<code>`` on stdout), 2 bad arguments.
"""

from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import os
import re
import shutil
import socket
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlsplit

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_DIR = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

import atomic_file  # noqa: E402
from issue_allowed_files import CATEGORIES, ListError, parse_list  # noqa: E402

INPUT_FILES = ("cases.json", "models.json", "prices.json", "rule.json")
SKILL_FILES = (
    "refs/allowed-files.md",
    "scripts/issue_allowed_files.py",
    "scripts/eval_allowed_files.py",
    "scripts/atomic_file.py",
)
COPY_PIN = ("copy", "byte-copy-pin")
EXTRACT_TIMEOUT = 600.0  # seconds for each process
STAGES = ("inputs", "gold")
KNOWN_LIMIT = (
    "Known limit: the eval runs each model as a headless main session that holds Read, "
    "Grep and Glob; in production the finder runs as an agent-file subagent with another "
    "system prompt and hooks, so cost, time and accuracy may differ there."
)


class EvalRefusal(Exception):
    """A refusal; ``code`` is the text printed after ``refused:``."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


# --------------------------------------------------------------------------
# Files and the freeze
# --------------------------------------------------------------------------


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_file.write_text(
        path, json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    )


def load_json(path: Path) -> object:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise EvalRefusal(f"unreadable:{path.name}") from exc


def _frozen_paths(stage: str, work_dir: Path, skill_dir: Path) -> dict[str, Path]:
    if stage == "gold":
        return {"gold.json": work_dir / "gold.json"}
    paths = {name: work_dir / name for name in INPUT_FILES}
    paths.update({name: skill_dir / name for name in SKILL_FILES})
    return paths


def freeze(
    work_dir: Path,
    stage: str,
    skill_dir: Path = SKILL_DIR,
    now: datetime | None = None,
) -> dict:
    """Hash the files of ``stage`` into ``manifest.json``; return the manifest."""
    manifest_path = work_dir / "manifest.json"
    manifest = load_json(manifest_path) if manifest_path.exists() else {}
    if stage in manifest:
        raise EvalRefusal(f"already-frozen:{stage}")
    if stage == "gold":
        verify(work_dir, "inputs", skill_dir)
    files: dict[str, str] = {}
    for name, path in _frozen_paths(stage, work_dir, skill_dir).items():
        if not path.is_file():
            raise EvalRefusal(f"missing-input:{name}")
        files[name] = sha256_file(path)
    stamp = (now or datetime.now(timezone.utc)).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest[stage] = {"frozen_at": stamp, "files": files}
    write_json(manifest_path, manifest)
    return manifest


def verify(work_dir: Path, stage: str, skill_dir: Path = SKILL_DIR) -> int:
    """Check every frozen file of ``stage``; return the file count or refuse."""
    manifest_path = work_dir / "manifest.json"
    manifest = load_json(manifest_path) if manifest_path.exists() else {}
    if stage not in manifest:
        raise EvalRefusal(f"not-frozen:{stage}")
    paths = _frozen_paths(stage, work_dir, skill_dir)
    for name, expected in manifest[stage]["files"].items():
        path = paths.get(name)
        if path is None or not path.is_file() or sha256_file(path) != expected:
            raise EvalRefusal(f"frozen-changed:{name}")
    return len(manifest[stage]["files"])


def verify_all(work_dir: Path, skill_dir: Path = SKILL_DIR) -> None:
    for stage in STAGES:
        verify(work_dir, stage, skill_dir)


# --------------------------------------------------------------------------
# Scoring
# --------------------------------------------------------------------------


def _path_category(entry: object) -> tuple[str, str]:
    if isinstance(entry, dict):
        return entry["path"], entry["category"]
    return entry.path, entry.category  # type: ignore[attr-defined]


def score_call(gold_entries: list, reply_entries: list | None) -> dict:
    """Compare one reply with its gold list by exact repository-relative path.

    ``missed`` holds the gold files the reply lacks, by the gold category; ``added`` holds
    the reply files the gold list lacks, by the category the model gave; ``recategorised``
    counts files both lists hold under different categories. ``reply_entries`` None is a
    reply that did not parse or that the claim check refused: every gold file is missed and
    ``format_error`` is true.
    """
    gold = dict(_path_category(e) for e in gold_entries)
    result: dict = {
        "format_error": reply_entries is None,
        "missed": {c: [] for c in CATEGORIES},
        "added": {c: [] for c in CATEGORIES},
        "gold_by_category": {c: 0 for c in CATEGORIES},
        "found_by_category": {c: 0 for c in CATEGORIES},
        "recategorised": 0,
    }
    reply = dict(_path_category(e) for e in reply_entries or [])
    for path, category in sorted(gold.items()):
        result["gold_by_category"][category] += 1
        if path not in reply:
            result["missed"][category].append(path)
            continue
        result["found_by_category"][category] += 1
        if reply[path] != category:
            result["recategorised"] += 1
    for path, category in sorted(reply.items()):
        if path not in gold:
            result["added"][category].append(path)
    return result


def cost_usd(tokens: dict | None, price: dict | None) -> float | None:
    """Cost of one call from its tokens and ``prices.json`` (USD per million tokens).

    A ``subscription`` model costs 0.0 USD, a known cost. Unknown tokens or an incomplete
    price give None.
    """
    if price is None:
        return None
    if price.get("subscription"):
        return 0.0
    if not tokens or tokens.get("input") is None or tokens.get("output") is None:
        return None
    try:
        rates = (price["input"], price["cached_input"], price["output"])
    except KeyError:
        return None
    used = (tokens["input"], tokens.get("cached_input") or 0, tokens["output"])
    return sum(n * rate for n, rate in zip(used, rates, strict=True)) / 1_000_000


def load_rows(work_dir: Path) -> list[dict]:
    path = work_dir / "calls.jsonl"
    if not path.exists():
        return []
    rows = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except ValueError as exc:
            raise EvalRefusal(f"unreadable:calls.jsonl:{number}") from exc
    return rows


def effective_rows(rows: list[dict], role: str) -> dict[tuple[str, str], dict]:
    """The highest-attempt row of each (model, case) of ``role``; a later row wins a tie."""
    best: dict[tuple[str, str], dict] = {}
    for row in rows:
        if row.get("role") != role:
            continue
        key = (row["model"], str(row["case"]))
        if key not in best or row["attempt"] >= best[key]["attempt"]:
            best[key] = row
    return best


def _practice(row: dict) -> bool:
    """A row not made through its own proxy (``--shared-log``): it never counts."""
    return row.get("isolated") is not True


def _parse(text: str | None) -> list | None:
    if text is None:
        return None
    try:
        return parse_list(text)
    except ListError:
        return None


def score_rows(
    rows: list[dict], gold: dict, case_ids: list[str], read_reply
) -> tuple[list[str], dict[str, dict[str, dict]], dict[str, dict[str, int]]]:
    """Score the effective candidate row of every model and case.

    Returns the model ids in order of first appearance, the score of each valid
    (served) pair and, per model, how many pairs are INVALID by status. A pair whose
    highest attempt is not ``served``, or that has no row, is INVALID and never scored.
    A served reply whose ``check`` is not ``ok`` counts as answered and finds nothing.
    """
    effective = effective_rows(rows, "candidate")
    models = list(
        dict.fromkeys(row["model"] for row in rows if row.get("role") == "candidate")
    )
    scores: dict[str, dict[str, dict]] = {m: {} for m in models}
    invalid: dict[str, dict[str, int]] = {m: {} for m in models}
    for model in models:
        for case in case_ids:
            row = effective.get((model, case))
            if row is None:
                status = "missing"
            else:
                status = "practice" if _practice(row) else row["status"]
            if status != "served":
                invalid[model][status] = invalid[model].get(status, 0) + 1
                continue
            # _parse has no checkout, so a refused reply (a missing path) would pass it
            entries = _parse(read_reply(row)) if row["check"] == "ok" else None
            scores[model][case] = {
                "row": row,
                "score": score_call(gold[case], entries),
            }
    return models, scores, invalid


def summarize(
    rows: list[dict],
    gold: dict,
    prices: dict,
    case_ids: list[str],
    read_reply,
) -> dict:
    models, scores, invalid = score_rows(rows, gold, case_ids, read_reply)
    out = []
    for model in models:
        pairs = scores[model].values()
        missed = {c: 0 for c in CATEGORIES}
        added = {c: 0 for c in CATEGORIES}
        gold_total = found = pin_total = pin_found = recat = format_errors = 0
        costs: list[float | None] = []
        seconds: list[float] = []
        for pair in pairs:
            score, row = pair["score"], pair["row"]
            for c in CATEGORIES:
                missed[c] += len(score["missed"][c])
                added[c] += len(score["added"][c])
            gold_total += sum(score["gold_by_category"].values())
            found += sum(score["found_by_category"].values())
            pin_total += sum(score["gold_by_category"][c] for c in COPY_PIN)
            pin_found += sum(score["found_by_category"][c] for c in COPY_PIN)
            recat += score["recategorised"]
            format_errors += int(score["format_error"])
            tokens = {
                "input": row.get("tokens_in"),
                "cached_input": row.get("tokens_cached"),
                "output": row.get("tokens_out"),
            }
            costs.append(cost_usd(tokens, prices.get(model)))
            if row.get("seconds") is not None:
                seconds.append(row["seconds"])
        valid = len(scores[model])
        known = valid > 0 and all(c is not None for c in costs)
        out.append(
            {
                "model": model,
                "cases_valid": valid,
                "invalid": dict(invalid[model]),
                "invalid_count": sum(invalid[model].values()),
                "missed": missed,
                "added": added,
                "recategorised": recat,
                "format_errors": format_errors,
                "found": found,
                "gold_total": gold_total,
                "recall": found / gold_total if gold_total else float(valid > 0),
                "copy_pin_found": pin_found,
                "copy_pin_total": pin_total,
                "recall_copy_pin": pin_found / pin_total
                if pin_total
                else float(valid > 0),
                "cost_usd": sum(costs) if known else None,
                "median_seconds": statistics.median(seconds) if seconds else None,
            }
        )
    return {"n_cases": len(case_ids), "models": out}


# --------------------------------------------------------------------------
# The rule and the choice
# --------------------------------------------------------------------------


def costs_tie(a: float, b: float, margin: float) -> bool:
    """Two total costs tie when they differ by at most ``margin`` of the larger one."""
    if a == 0.0 and b == 0.0:
        return True
    return abs(a - b) <= margin * max(a, b)


def select_model(summary: dict, rule: dict) -> tuple[dict | None, str]:
    """Pick the model by the frozen rule; return ``(row, "")`` or ``(None, why)``."""
    eligible, why = [], []
    for row in summary["models"]:
        lacking = []
        if (
            row["cases_valid"] != summary["n_cases"]
            or row["cases_valid"] < rule["min_cases"]
        ):
            lacking.append("cases")
        if row["cost_usd"] is None:
            lacking.append("cost-unknown")
        if row["recall"] < rule["min_recall"]:
            lacking.append("recall")
        if row["recall_copy_pin"] < rule["min_recall_copy_pin"]:
            lacking.append("recall-copy-pin")
        if lacking:
            why.append(f"{row['model']}={'+'.join(lacking)}")
        else:
            eligible.append(row)
    if not eligible:
        return None, ";".join(why) or "no-models"
    cheapest = min(row["cost_usd"] for row in eligible)
    tied = [
        row
        for row in eligible
        if costs_tie(row["cost_usd"], cheapest, rule["tie_cost_margin"])
    ]
    chosen = min(
        tied,
        key=lambda r: (
            r["median_seconds"] if r["median_seconds"] is not None else float("inf"),
            r["cost_usd"],
            r["model"],
        ),
    )
    return chosen, ""


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------


def load_case_list(work_dir: Path) -> list[dict]:
    """The cases of ``cases.json``; a number goes into file names, so digits only."""
    cases = load_json(work_dir / "cases.json")["cases"]
    for case in cases:
        if not re.fullmatch(r"[0-9]+", str(case["number"])):
            raise EvalRefusal("bad-case-number")
    return cases


def load_models(work_dir: Path) -> dict:
    """``models.json``; a picker id goes into file names, so a closed character set."""
    models = load_json(work_dir / "models.json")
    for model in [models["gold"], *models["candidates"]]:
        if not re.fullmatch(r"[A-Za-z0-9._:\[\]-]+", str(model["picker_id"])):
            raise EvalRefusal("bad-picker-id")
    return models


def load_cases(work_dir: Path) -> list[str]:
    return [str(case["number"]) for case in load_case_list(work_dir)]


def build_gold(work_dir: Path) -> dict:
    """Write ``gold.json`` from the highest-attempt served, checked gold reply per case."""
    case_ids = load_cases(work_dir)
    latest: dict[str, dict] = {}
    for row in load_rows(work_dir):
        if row.get("role") == "gold":
            case = str(row["case"])
            if case not in latest or row["attempt"] >= latest[case]["attempt"]:
                latest[case] = row
    gold: dict[str, list[dict]] = {}
    for case in case_ids:
        row = latest.get(case)
        if row is None:
            raise EvalRefusal(f"gold-missing:{case}")
        if _practice(row):
            raise EvalRefusal(f"gold-practice:{case}")
        if row["status"] != "served":
            raise EvalRefusal(f"gold-not-served:{case}")
        if row["check"] != "ok":
            raise EvalRefusal(f"gold-check:{case}:{row['check']}")
        try:
            text = (work_dir / row["reply"]).read_text(encoding="utf-8")
            entries = parse_list(text)
        except OSError as exc:
            raise EvalRefusal(f"gold-unreadable:{case}") from exc
        except ListError as exc:
            raise EvalRefusal(f"gold-unparseable:{case}:{exc.code}") from exc
        gold[case] = [
            {"path": e.path, "category": e.category, "reason": e.reason}
            for e in entries
        ]
    write_json(work_dir / "gold.json", gold)
    return gold


def _reader(work_dir: Path):
    def read_reply(row: dict) -> str | None:
        try:
            return (work_dir / row["reply"]).read_text(encoding="utf-8")
        except (OSError, KeyError, TypeError):
            return None

    return read_reply


def _load_run(work_dir: Path, skill_dir: Path) -> tuple[dict, dict, dict, list[str]]:
    verify_all(work_dir, skill_dir)
    return (
        load_json(work_dir / "gold.json"),
        load_json(work_dir / "prices.json"),
        load_json(work_dir / "rule.json"),
        load_cases(work_dir),
    )


def cmd_score(work_dir: Path, skill_dir: Path) -> int:
    gold, _, _, case_ids = _load_run(work_dir, skill_dir)
    models, scores, invalid = score_rows(
        load_rows(work_dir), gold, case_ids, _reader(work_dir)
    )
    out = [
        {
            "model": m,
            "case": case,
            "attempt": pair["row"]["attempt"],
            **pair["score"],
        }
        for m in models
        for case, pair in scores[m].items()
    ]
    write_json(work_dir / "scores.json", {"scores": out, "invalid": invalid})
    print(f"scored calls={len(out)}")
    return 0


def _count_text(counts: dict[str, int]) -> str:
    shown = [f"{c}:{n}" for c, n in counts.items() if n]
    return ", ".join(shown) or "none"


def render_results(summary: dict, case_ids: list[str], gold_model: dict) -> str:
    lines = [
        "# Allowed-files eval results",
        "",
        "| Model | Cases valid | INVALID | Files missed | Files wrongly added | Recall |"
        " Copy + byte-copy-pin recall | Total cost (USD) | Median seconds per case |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for m in summary["models"]:
        invalid = (
            f"{m['invalid_count']} ({_count_text(m['invalid'])})"
            if m["invalid_count"]
            else "0"
        )
        cost = "unknown" if m["cost_usd"] is None else f"{m['cost_usd']:.4f}"
        seconds = (
            "unknown" if m["median_seconds"] is None else f"{m['median_seconds']:.1f}"
        )
        lines.append(
            f"| {m['model']} | {m['cases_valid']}/{summary['n_cases']} | {invalid} "
            f"| {_count_text(m['missed'])} | {_count_text(m['added'])} "
            f"| {m['recall']:.2f} | {m['recall_copy_pin']:.2f} | {cost} | {seconds} |"
        )
    complete = [
        m["model"] for m in summary["models"] if m["cases_valid"] == summary["n_cases"]
    ]
    refused = [
        f"{m['model']} ({_count_text(m['invalid'])})"
        for m in summary["models"]
        if m["invalid_count"]
    ]
    lines += [
        "",
        f"Models that ran with every case valid ({len(complete)}): {', '.join(complete) or 'none'}.",
        f"Refused or unserved: {', '.join(refused) or 'none'}.",
        f"Gold model: {gold_model['picker_id']} (expected native model {gold_model['expected_native']}).",
        f"Cases ({len(case_ids)}): {', '.join(case_ids)}.",
        "",
        KNOWN_LIMIT,
        "",
    ]
    return "\n".join(lines)


def report_data(work_dir: Path, skill_dir: Path) -> tuple[dict, int]:
    """The content of ``results.json`` from the current rows, and the complete models."""
    gold, prices, rule, case_ids = _load_run(work_dir, skill_dir)
    summary = summarize(load_rows(work_dir), gold, prices, case_ids, _reader(work_dir))
    if summary["n_cases"] < rule["min_cases"]:
        raise EvalRefusal(f"too-few-cases:{summary['n_cases']}/{rule['min_cases']}")
    full = [m for m in summary["models"] if m["cases_valid"] == summary["n_cases"]]
    if len(full) < rule["min_models"]:
        raise EvalRefusal(f"too-few-models:{len(full)}/{rule['min_models']}")
    data = {
        "case_ids": case_ids,
        "gold_model": load_models(work_dir)["gold"],
        "rule_sha256": sha256_file(work_dir / "rule.json"),
        **summary,
    }
    return data, len(full)


def cmd_report(work_dir: Path, skill_dir: Path) -> int:
    data, complete = report_data(work_dir, skill_dir)
    write_json(work_dir / "results.json", data)
    (work_dir / "results.md").write_text(
        render_results(data, data["case_ids"], data["gold_model"]), encoding="utf-8"
    )
    print(f"report models={len(data['models'])} complete={complete}")
    return 0


def cmd_select(work_dir: Path, skill_dir: Path) -> int:
    verify_all(work_dir, skill_dir)
    rule = load_json(work_dir / "rule.json")
    results = load_json(work_dir / "results.json")
    current = report_data(work_dir, skill_dir)[0]
    if results != json.loads(json.dumps(current)):
        raise EvalRefusal("results-stale")
    chosen, why = select_model(results, rule)
    if chosen is None:
        raise EvalRefusal(f"no-model-eligible:{why}")
    expected = {
        c["picker_id"]: c["expected_native"]
        for c in load_models(work_dir)["candidates"]
    }
    write_json(
        work_dir / "chosen-model.json",
        {
            "picker_id": chosen["model"],
            "expected_native": expected.get(chosen["model"]),
            "chosen_on": chosen,
            "rule_sha256": sha256_file(work_dir / "rule.json"),
            "results_sha256": sha256_file(work_dir / "results.json"),
        },
    )
    print(f"chosen:{chosen['model']}")
    return 0


# --------------------------------------------------------------------------
# The model calls (run)
# --------------------------------------------------------------------------

_REQUEST = re.compile(r"\bREQUEST alias=(\S+)")
_TIER = re.compile(r"\bTIER (\S+?): (\S+) -> (\S+?); answered")
_RESPONSE = re.compile(r"\bRESPONSE backend served model=(\S+)")
TIER_PICKER_PREFIX = "claude-gw-tier"
GATEWAY_PREFIX = "claude-gw-"
PROBE_ISSUE = (
    "Issue #0: Rename SCOPE_NOTE to LIST_NOTE\n\n"
    "The fixed sentence that `scripts/issue_allowed_files.py` writes above every allowed-"
    "files list is named `SCOPE_NOTE`. Rename it to `LIST_NOTE` everywhere it is used."
)


def default_proxy_log(env: dict | None = None) -> Path:
    """The proxy's own log path (``GW_PROXY_LOGFILE``, else the cache folder)."""
    env = os.environ if env is None else env
    if env.get("GW_PROXY_LOGFILE"):
        return Path(env["GW_PROXY_LOGFILE"])
    cache = env.get("XDG_CACHE_HOME") or os.path.expanduser("~/.cache")
    return Path(cache) / "ccsession" / "proxy.log"


def call_model(
    argv: list[str], cwd: Path, timeout: float, env: dict | None = None
) -> tuple[int, str, str]:
    """Run one model call: ``(exit code, stdout, stderr)``; 124 on a timeout.

    ``env`` replaces the environment of the call (the isolated proxy address goes here)."""
    try:
        done = subprocess.run(
            argv,
            cwd=cwd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
            env=env,
        )
    except subprocess.TimeoutExpired:
        return 124, "", "timeout"
    except OSError as exc:
        return 127, "", f"cannot start: {exc.__class__.__name__}"
    return done.returncode, done.stdout, done.stderr


def model_argv(prompt: str, picker_id: str) -> list[str]:
    # Probe 1 (2026-12-22): `--tools Read,Grep,Glob` is accepted, the call used tools
    # (num_turns 9 and 11) and reached the proxy; that the tool set is really limited is
    # not shown by the output.
    return [
        "claude",
        "-p",
        prompt,
        "--model",
        picker_id,
        "--output-format",
        "json",
        "--tools",
        "Read,Grep,Glob",
    ]


def parse_cli_output(stdout: str) -> dict | None:
    """Reply text, tokens and client cost from the headless JSON; None when unreadable.

    Field names seen in probe 1 (2026-12-22): ``result`` (the reply), ``usage`` with
    ``input_tokens``, ``cache_creation_input_tokens``, ``cache_read_input_tokens`` and
    ``output_tokens``, ``total_cost_usd``, ``duration_ms``, ``num_turns``, ``is_error``.
    ``modelUsage`` is keyed by the requested picker id, so it never proves the served
    model. A missing field is None.
    """
    try:
        data = json.loads(stdout)
    except ValueError:
        return None
    if not isinstance(data, dict):
        return None
    usage = data.get("usage") if isinstance(data.get("usage"), dict) else {}

    def number(*keys: str) -> int | None:
        found = [usage[k] for k in keys if isinstance(usage.get(k), int | float)]
        return sum(found) if found else None

    reply = data.get("result")
    return {
        "reply": reply if isinstance(reply, str) else None,
        "tokens_in": number("input_tokens", "cache_creation_input_tokens"),
        "tokens_cached": number("cache_read_input_tokens"),
        "tokens_out": number("output_tokens"),
        "client_cost": data.get("total_cost_usd"),
        "client_ms": data.get("duration_ms")
        if isinstance(data.get("duration_ms"), int | float)
        else None,
        "is_error": bool(data.get("is_error")),
    }


def log_size(path: Path) -> int | None:
    try:
        return path.stat().st_size
    except OSError:
        return None


def read_window(path: Path, offset: int | None) -> list[str] | None:
    """The proxy-log lines written since ``offset``; None when the log cannot be read."""
    try:
        with path.open("rb") as stream:
            size = stream.seek(0, os.SEEK_END)
            stream.seek(offset if offset is not None and offset <= size else 0)
            return stream.read().decode("utf-8", "replace").splitlines()
    except OSError:
        return None


def count_lines(window: list[str] | None) -> dict[str, int | None]:
    if window is None:
        return {"request_lines": None, "tier_lines": None, "response_lines": None}
    return {
        "request_lines": sum(1 for line in window if _REQUEST.search(line)),
        "tier_lines": sum(1 for line in window if _TIER.search(line)),
        "response_lines": sum(1 for line in window if _RESPONSE.search(line)),
    }


def attribute(
    window: list[str] | None,
    picker_id: str,
    expected_native: str,
    isolated: bool = True,
) -> tuple[str, str, str | None]:
    """Gateway attribution of one call window: ``(status, proof, served native model)``.

    ``served`` needs a request line for the picker id (for a tier picker id such as
    ``claude-gw-tier1a`` a ``TIER <tier>: <slot> -> <native>; answered`` line naming the
    expected native model instead, because a tier request writes no ``REQUEST`` line),
    at least one ``RESPONSE ... served model=`` line, and every such line naming the
    expected native model. A missing log or no matching line is ``unknown``.

    ``isolated`` says the window is the whole log of a proxy that served this one call
    (``start_call_proxy``): then any other served model is ``substituted``, and that is
    how a tier id that fell back to another model is caught (the gold must be Opus). A
    shared log (``--shared-log``) holds other sessions' lines (probe 1, 2026-12-22: 39
    foreign answered lines in one window), so a foreign line that names another model
    proves nothing about this call and the row is ``unknown``, never ``substituted``. The
    shared log cannot prove attribution: a foreign request line for the same picker id
    and foreign answers that name the expected model still give ``served``, so a shared
    log is for rehearsal and never for a frozen eval.
    """
    if window is None:
        return "unknown", "none", None
    if picker_id.startswith(TIER_PICKER_PREFIX):
        names = {picker_id, picker_id.removeprefix(GATEWAY_PREFIX)}
        requested = any(
            m.group(1) in names and m.group(3) == expected_native
            for m in map(_TIER.search, window)
            if m
        )
    else:
        requested = any(
            m.group(1) == picker_id for m in map(_REQUEST.search, window) if m
        )
    served = [m.group(1) for m in map(_RESPONSE.search, window) if m]
    if not requested or not served:
        return "unknown", "none", None
    others = [model for model in served if model != expected_native]
    if others:
        if not isolated:
            return "unknown", "none", None
        return "substituted", "gateway", others[0]
    return "served", "gateway", expected_native


def _upstream_is_safe(url: str) -> bool:
    """True for any ``https`` address and for ``http`` only on a loopback host."""
    try:
        parts = urlsplit(url)
        host = parts.hostname
    except ValueError:
        return False
    if parts.scheme == "https":
        return bool(host)
    if parts.scheme != "http" or not host:
        return False
    if host == "localhost":
        return True
    try:
        return ipaddress.ip_address(host).is_loopback
    except ValueError:
        return False


def resolve_upstream(
    explicit: str | None,
    environ: dict | None = None,
    allow_cleartext: bool = False,
) -> str:
    """The gateway the per-call proxy forwards to: ``--upstream``, else ``GW_PROXY_UPSTREAM``,
    else ``CCSESSION_GATEWAY_URL`` (the gateway behind this session's own shim). The
    session's own ``ANTHROPIC_BASE_URL`` is never used: it is that session's shim. This
    script never prints the URL; the proxy prints it once at its start, and
    ``stop_call_proxy`` removes it from the proxy's log and error file.

    A cleartext ``http`` address on another host is refused (credentials and prompts would
    cross the network unencrypted) unless ``allow_cleartext`` is set by the person who runs
    the eval: this workspace's own shim forwards to such a gateway already, so the opt-in
    adds no exposure that every session does not have, but it is never silent."""
    environ = os.environ if environ is None else environ
    for value in (
        explicit,
        environ.get("GW_PROXY_UPSTREAM"),
        environ.get("CCSESSION_GATEWAY_URL"),
    ):
        if value and value.startswith(("http://", "https://")):
            if not allow_cleartext and not _upstream_is_safe(value):
                raise EvalRefusal("upstream-cleartext")
            return value
    raise EvalRefusal("no-upstream")


def free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def proxy_script(skill_dir: Path) -> tuple[Path, Path]:
    """The proxy script and its support folder (``ccsession-tag``, beside this skill)."""
    folder = skill_dir.parent / "ccsession-tag"
    return folder / "local-gateway-alias-proxy.py", folder


def start_call_proxy(
    log: Path, upstream: str, skill_dir: Path, ready_timeout: float = 15.0
) -> tuple[subprocess.Popen, str]:
    """Start one proxy for one call: its own port and a new log file, so the log holds
    the lines of that call only. Returns ``(process, url)``."""
    script, support = proxy_script(skill_dir)
    if not script.is_file():
        raise EvalRefusal("proxy-script-missing")
    if log.exists():
        raise EvalRefusal(f"proxy-log-exists:{log.name}")
    log.parent.mkdir(parents=True, exist_ok=True)
    port = free_port()
    env = dict(os.environ)
    env.update(
        GW_PROXY_PORT=str(port),
        GW_PROXY_LOGFILE=str(log),
        GW_PROXY_UPSTREAM=upstream,
        CCSESSION_DIR=str(support),
    )
    stderr = open(f"{log}.stderr", "wb")  # noqa: SIM115 - closed by stop_call_proxy
    process = subprocess.Popen(  # noqa: S603 - fixed argv, no shell
        [sys.executable, str(script)],
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.DEVNULL,
        stderr=stderr,
    )
    process._eval_stderr = stderr  # type: ignore[attr-defined]
    process._eval_upstream = upstream  # type: ignore[attr-defined]
    process._eval_log = log  # type: ignore[attr-defined]
    deadline = time.monotonic() + ready_timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            break
        try:
            with socket.create_connection(("127.0.0.1", port), timeout=0.2):
                pass
            # another program may hold the port: take only our proxy's own start line
            said = Path(f"{log}.stderr").read_text(encoding="utf-8", errors="replace")
            line = f"listening on http://127.0.0.1:{port} "
            if process.poll() is None and line in said:
                return process, f"http://127.0.0.1:{port}"
        except OSError:
            pass
        time.sleep(0.05)
    stop_call_proxy(process)
    raise EvalRefusal("proxy-not-ready")


GATEWAY_MASK = "<gateway>"


_URL_USERINFO = re.compile(r'(https?://)[^/\s"]+@', re.IGNORECASE)


def mask_userinfo(text: str) -> str:
    """Mask the user and password part of every ``http`` or ``https`` address in ``text``."""
    return _URL_USERINFO.sub(rf"\1{GATEWAY_MASK}@", text)


def redact_gateway(path: Path, upstream: str) -> bool:
    """Replace the gateway address in the file ``path`` by ``<gateway>``; return whether
    anything changed. For another host the address is the full URL, its ``host:port`` and
    its host. A loopback host and port stay: they name no other machine. The user part and
    the password of ``upstream`` are masked too, for a loopback address as well."""
    try:
        parts = urlsplit(upstream)
        host = parts.hostname
    except ValueError:
        return False
    userinfo = parts.netloc.rpartition("@")[0]
    local = not host or host == "localhost"
    if not local:
        try:
            local = ipaddress.ip_address(host).is_loopback
        except ValueError:
            pass
    if local and not userinfo:
        return False
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return False
    redacted = text
    if not local:
        for secret in (upstream.rstrip("/"), parts.netloc):
            redacted = redacted.replace(secret, GATEWAY_MASK)
    for secret in (userinfo, parts.password):
        if secret:
            redacted = redacted.replace(f"{secret}@", f"{GATEWAY_MASK}@")
    if not local:
        redacted = redacted.replace(host, GATEWAY_MASK)
    if redacted == text:
        return False
    path.write_text(redacted, encoding="utf-8")
    return True


def stop_call_proxy(process: subprocess.Popen, grace: float = 10.0) -> None:
    """Stop the proxy and return only after it exited, so no late line reaches the log.

    The proxy prints the gateway address once at its start, so the call's log and error
    file are redacted here, after the exit and before anything reads the log."""
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=grace)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()
    stream = getattr(process, "_eval_stderr", None)
    if stream is not None:
        stream.close()
    upstream = getattr(process, "_eval_upstream", None)
    log = getattr(process, "_eval_log", None)
    if upstream and log is not None:
        for name in (log, Path(f"{log}.stderr")):
            redact_gateway(name, upstream)


def extract_checkout(commit: str, dest: Path, repo: Path) -> None:
    """Extract ``commit`` into the new folder ``dest`` (``.claude`` left out)."""
    if not re.fullmatch(r"[0-9a-f]{7,64}", str(commit)):
        raise EvalRefusal("bad-base-commit")
    dest.mkdir(parents=True, exist_ok=False)
    archive = subprocess.Popen(
        ["git", "archive", commit], cwd=repo, stdout=subprocess.PIPE
    )
    try:
        untar = subprocess.run(
            ["tar", "-x", "--exclude=.claude", "-C", str(dest)],
            stdin=archive.stdout,
            check=False,
            timeout=EXTRACT_TIMEOUT,
        )
        archive.stdout.close()
        archive.wait(timeout=EXTRACT_TIMEOUT)
    except (OSError, subprocess.TimeoutExpired) as exc:
        archive.kill()
        shutil.rmtree(dest, ignore_errors=True)
        raise EvalRefusal(f"extract-failed:{commit[:12]}") from exc
    finally:
        archive.stdout.close()
        archive.wait()
    if archive.returncode != 0 or untar.returncode != 0:
        shutil.rmtree(dest, ignore_errors=True)
        raise EvalRefusal(f"extract-failed:{commit[:12]}")


def build_prompt(ref_text: str, issue_text: str, checkout: Path) -> str:
    return (
        ref_text.rstrip("\n")
        + "\n\n## The issue\n\n"
        + issue_text.strip("\n")
        + f"\n\nThe repository root is {checkout}. Search only under it, and reply with the table only.\n"
    )


def case_issue_text(case: dict) -> str:
    return f"Issue #{case['number']}: {case['title']}\n\n{case.get('body') or ''}"


def check_reply(text: str | None, root: Path) -> str:
    """``ok``, ``refused:<code>`` or ``format-error`` for one reply."""
    if not text or not text.strip():
        return "format-error"
    try:
        parse_list(text, root)
    except ListError as exc:
        return "format-error" if exc.code == "no-table" else f"refused:{exc.code}"
    return "ok"


def make_row(
    *,
    case: str,
    picker_id: str,
    expected_native: str,
    role: str,
    attempt: int,
    done: dict,
    checkout: Path,
    reply_path: str,
) -> tuple[dict, str | None]:
    """One ``calls.jsonl`` row from a finished call; also returns the reply text."""
    parsed = parse_cli_output(done["stdout"]) if done["returncode"] == 0 else None
    reply = parsed["reply"] if parsed else None
    window = done["window"]
    if done["returncode"] != 0 or parsed is None or parsed["is_error"]:
        status, proof, served = "unserved", "none", None
    else:
        status, proof, served = attribute(
            window, picker_id, expected_native, done.get("isolated", True)
        )
    unserved = status == "unserved"
    parsed = parsed or {}
    row = {
        "case": int(case) if str(case).isdigit() else case,
        "model": picker_id,
        "role": role,
        "attempt": attempt,
        "expected_native": expected_native,
        "served_native": served,
        "proof": proof,
        "status": status,
        "check": "none" if unserved else check_reply(reply, checkout),
        "seconds": done["seconds"],
        "tokens_in": parsed.get("tokens_in"),
        "tokens_cached": parsed.get("tokens_cached"),
        "tokens_out": parsed.get("tokens_out"),
        "client_cost": parsed.get("client_cost"),
        "client_ms": parsed.get("client_ms"),
        "isolated": bool(done.get("isolated", True)),
        "proxy_log": done.get("log_name"),
        "reply": reply_path,
        **count_lines(window),
    }
    return row, reply


def attributed_call(
    argv: list[str],
    cwd: Path,
    proxy_log: Path | None,
    timeout: float,
    call,
    iso: dict | None = None,
) -> dict:
    """One model call and the proxy-log lines that belong to it.

    With ``iso`` (``{"log": Path, "upstream": str, "skill_dir": Path}``) the call runs
    through its own proxy on its own port with a new log file; the proxy is stopped after
    the call returns and the whole log is the window. Without it the window is the part of
    the shared log written during the call, which other sessions write to as well.

    The output and the window are returned with the user part of every ``http`` and
    ``https`` address masked."""
    if iso is None:
        offset = log_size(proxy_log)
        started = time.monotonic()
        returncode, stdout, stderr = call(argv, cwd, timeout, None)
        seconds = round(time.monotonic() - started, 3)
        window = read_window(proxy_log, offset)
        return {
            "returncode": returncode,
            "stdout": mask_userinfo(stdout),
            "stderr": mask_userinfo(stderr),
            "seconds": seconds,
            "window": None if window is None else [mask_userinfo(w) for w in window],
            "isolated": False,
            "log_name": None,
        }
    process, url = start_call_proxy(iso["log"], iso["upstream"], iso["skill_dir"])
    env = dict(os.environ)
    env["ANTHROPIC_BASE_URL"] = url
    try:
        started = time.monotonic()
        returncode, stdout, stderr = call(argv, cwd, timeout, env)
        seconds = round(time.monotonic() - started, 3)
    finally:
        stop_call_proxy(process)
    window = read_window(iso["log"], 0)
    return {
        "returncode": returncode,
        "stdout": mask_userinfo(stdout),
        "stderr": mask_userinfo(stderr),
        "seconds": seconds,
        "window": None if window is None else [mask_userinfo(w) for w in window],
        "isolated": True,
        "log_name": iso.get("name", iso["log"].name),
    }


def accepted(row: dict | None, role: str) -> bool:
    """A pair is skipped only for a served row of its own proxy (and, for gold, a checked
    reply)."""
    return bool(
        row
        and not _practice(row)
        and row["status"] == "served"
        and (role != "gold" or row["check"] == "ok")
    )


def plan_pairs(
    work_dir: Path, role: str, model: str | None, case: str | None
) -> list[tuple[dict, dict, int]]:
    models = load_models(work_dir)
    listed = [models["gold"]] if role == "gold" else models["candidates"]
    if model:
        listed = [m for m in listed if m["picker_id"] == model]
        if not listed:
            raise EvalRefusal(f"unknown-model:{model}")
    cases = load_case_list(work_dir)
    if case:
        cases = [c for c in cases if str(c["number"]) == str(case)]
        if not cases:
            raise EvalRefusal(f"unknown-case:{case}")
    effective = effective_rows(load_rows(work_dir), role)
    pairs = []
    for m in listed:
        for c in cases:
            row = effective.get((m["picker_id"], str(c["number"])))
            if not accepted(row, role):
                pairs.append((m, c, (row["attempt"] + 1) if row else 1))
    return pairs


def append_row(work_dir: Path, row: dict) -> None:
    with (work_dir / "calls.jsonl").open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row, ensure_ascii=False) + "\n")


def run_eval(
    work_dir: Path,
    role: str,
    *,
    model: str | None = None,
    case: str | None = None,
    dry_run: bool = False,
    proxy_log: Path | None = None,
    shared_log: bool = False,
    upstream: str | None = None,
    allow_cleartext: bool = False,
    checkout_root: Path | None = None,
    repo_root: Path = Path("."),
    skill_dir: Path = SKILL_DIR,
    timeout: float = 1800,
    call=None,
    out=print,
) -> list[dict]:
    """Make the calls of every pair that has no accepted row; return the new rows.

    Each call runs through its own proxy and its own log file under ``proxy-logs/`` of the
    work directory (``shared_log=False``); ``shared_log=True`` reads the shared proxy log
    instead, where other sessions' lines make a row ``unknown`` at best."""
    call = call or call_model
    verify(work_dir, "inputs", skill_dir)
    if role == "candidate":
        verify(work_dir, "gold", skill_dir)
    log = (proxy_log or default_proxy_log()) if shared_log else None
    pairs = plan_pairs(work_dir, role, model, case)
    ref_text = (skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
    if dry_run:
        out(
            describe_proxy(
                f"one new log per call under {work_dir / 'proxy-logs'}",
                log,
                upstream,
                allow_cleartext,
            )
        )
        for m, c, attempt in pairs:
            prompt = build_prompt(ref_text, case_issue_text(c), Path("<checkout>"))
            shown = model_argv(f"<prompt {len(prompt)} characters>", m["picker_id"])
            out(f"call: role={role} case={c['number']} attempt={attempt} argv={shown}")
        out(f"calls planned: {len(pairs)}")
        return []
    resolved = None if shared_log else resolve_upstream(upstream, None, allow_cleartext)
    own_root = checkout_root is None
    root = (
        Path(tempfile.mkdtemp(prefix="allowed-files-eval-"))
        if own_root
        else checkout_root
    )
    rows = []
    try:
        for m, c, attempt in pairs:
            name = f"{role}-{m['picker_id']}-{c['number']}-{attempt}"
            iso = (
                None
                if shared_log
                else {
                    "log": work_dir / "proxy-logs" / f"{name}.log",
                    "name": f"proxy-logs/{name}.log",
                    "upstream": resolved,
                    "skill_dir": skill_dir,
                }
            )
            row = run_pair(
                work_dir,
                role,
                m,
                c,
                attempt,
                ref_text,
                root,
                repo_root,
                log,
                timeout,
                call,
                iso,
            )
            append_row(work_dir, row)
            rows.append(row)
            out(
                f"row: model={row['model']} case={row['case']} attempt={attempt} "
                f"status={row['status']} check={row['check']} seconds={row['seconds']}"
            )
    finally:
        if own_root:
            shutil.rmtree(root, ignore_errors=True)
    return rows


def run_pair(
    work_dir: Path,
    role: str,
    model: dict,
    case: dict,
    attempt: int,
    ref_text: str,
    root: Path,
    repo_root: Path,
    log: Path | None,
    timeout: float,
    call,
    iso: dict | None = None,
) -> dict:
    checkout = root / str(case["number"])
    extract_checkout(case["base_commit"], checkout, repo_root)
    try:
        prompt = build_prompt(ref_text, case_issue_text(case), checkout)
        done = attributed_call(
            model_argv(prompt, model["picker_id"]), checkout, log, timeout, call, iso
        )
        name = f"{role}-{model['picker_id']}-{case['number']}-{attempt}"
        row, reply = make_row(
            case=str(case["number"]),
            picker_id=model["picker_id"],
            expected_native=model["expected_native"],
            role=role,
            attempt=attempt,
            done=done,
            checkout=checkout,
            reply_path=f"replies/{name}.md",
        )
    finally:
        shutil.rmtree(checkout, ignore_errors=True)
    (work_dir / "replies").mkdir(parents=True, exist_ok=True)
    (work_dir / row["reply"]).write_text(reply or "", encoding="utf-8")
    (work_dir / f"replies/{name}.json").write_text(done["stdout"], encoding="utf-8")
    return row


_PROBE_TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def probe_folder(role: str, tag: str | None = None) -> str:
    """The folder name of a probe: ``probe-<role>``, or ``probe-<role>-<tag>`` so that
    several probes of one role (one per candidate model) never overwrite each other."""
    if tag is None:
        return f"probe-{role}"
    if not _PROBE_TAG.fullmatch(tag):
        raise EvalRefusal("bad-probe-tag")
    return f"probe-{role}-{tag}"


def run_probe(
    work_dir: Path,
    role: str,
    model: str,
    expect: str,
    *,
    proxy_log: Path | None = None,
    shared_log: bool = False,
    upstream: str | None = None,
    allow_cleartext: bool = False,
    tag: str | None = None,
    skill_dir: Path = SKILL_DIR,
    timeout: float = 1800,
    call=None,
    out=print,
    cwd: Path | None = None,
) -> dict:
    """One call against a built-in issue in the current checkout.

    Writes only under ``<work-dir>/probe-<role>[-<tag>]/`` (one folder per role and tag,
    so a second probe never overwrites the first), through its own proxy unless
    ``shared_log``."""
    call = call or call_model
    log = (proxy_log or default_proxy_log()) if shared_log else None
    checkout = cwd or Path.cwd()
    folder = probe_folder(role, tag)
    probe_dir = work_dir / folder
    iso = (
        None
        if shared_log
        else {
            "log": probe_dir / "proxy.log",
            "name": f"{folder}/proxy.log",
            "upstream": resolve_upstream(upstream, None, allow_cleartext),
            "skill_dir": skill_dir,
        }
    )
    ref_text = (skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
    prompt = build_prompt(ref_text, PROBE_ISSUE, checkout)
    probe_dir.mkdir(parents=True, exist_ok=True)
    done = attributed_call(model_argv(prompt, model), checkout, log, timeout, call, iso)
    row, reply = make_row(
        case="probe",
        picker_id=model,
        expected_native=expect,
        role=role,
        attempt=1,
        done=done,
        checkout=checkout,
        reply_path=f"{folder}/reply.md",
    )
    (probe_dir / "reply.md").write_text(reply or "", encoding="utf-8")
    (probe_dir / "raw.json").write_text(done["stdout"], encoding="utf-8")
    (probe_dir / "stderr.txt").write_text(done["stderr"], encoding="utf-8")
    window = done["window"]
    (probe_dir / "proxy-window.log").write_text(
        "\n".join(window or []) + ("\n" if window else ""), encoding="utf-8"
    )
    write_json(probe_dir / "row.json", row)
    out(
        f"probe: model={model} status={row['status']} served={row['served_native']} "
        f"request_lines={row['request_lines']} tier_lines={row['tier_lines']} "
        f"response_lines={row['response_lines']} seconds={row['seconds']}"
    )
    return row


def describe_proxy(
    where: str, shared: Path | None, upstream: str | None, allow_cleartext: bool = False
) -> str:
    """The first line of a preview: which proxy log the calls will be read from (the
    gateway address itself is never printed)."""
    if shared is not None:
        return f"proxy-log: {shared}"
    try:
        resolve_upstream(upstream, None, allow_cleartext)
        found = "found"
    except EvalRefusal as exc:
        found = (
            "refused: a cleartext http gateway on another host (add --allow-cleartext-upstream "
            "to accept it)"
            if exc.code == "upstream-cleartext"
            else "none found (pass --upstream, or set GW_PROXY_UPSTREAM or CCSESSION_GATEWAY_URL)"
        )
    return (
        f"proxy-log: {where}, each call through its own proxy; gateway upstream {found}"
    )


def cmd_run(args: argparse.Namespace) -> int:
    if args.proxy_log and not args.shared_log:
        raise EvalRefusal("proxy-log-needs-shared-log")
    if args.probe_tag and not args.probe:
        raise EvalRefusal("probe-tag-needs-probe")
    shared = (args.proxy_log or default_proxy_log()) if args.shared_log else None
    if args.probe:
        if not args.model or not args.expect:
            raise EvalRefusal("probe-needs-model-and-expect")
        if args.dry_run:
            ref = (args.skill_dir / "refs/allowed-files.md").read_text(encoding="utf-8")
            prompt = build_prompt(ref, PROBE_ISSUE, Path.cwd())
            shown = model_argv(f"<prompt {len(prompt)} characters>", args.model)
            print(
                describe_proxy(
                    f"{args.work_dir / probe_folder(args.role, args.probe_tag) / 'proxy.log'}"
                    " (a new file)",
                    shared,
                    args.upstream,
                    args.allow_cleartext_upstream,
                )
            )
            print(f"call: role={args.role} case=probe argv={shown}")
            return 0
        run_probe(
            args.work_dir,
            args.role,
            args.model,
            args.expect,
            proxy_log=args.proxy_log,
            shared_log=args.shared_log,
            upstream=args.upstream,
            allow_cleartext=args.allow_cleartext_upstream,
            tag=args.probe_tag,
            skill_dir=args.skill_dir,
            timeout=args.timeout,
        )
        return 0
    if args.expect:
        raise EvalRefusal("expect-needs-probe")
    run_eval(
        args.work_dir,
        args.role,
        model=args.model,
        case=args.case,
        dry_run=args.dry_run,
        proxy_log=args.proxy_log,
        shared_log=args.shared_log,
        upstream=args.upstream,
        allow_cleartext=args.allow_cleartext_upstream,
        checkout_root=args.checkout_root,
        repo_root=args.repo_root,
        skill_dir=args.skill_dir,
        timeout=args.timeout,
    )
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0], allow_abbrev=False
    )
    sub = parser.add_subparsers(dest="command", required=True)

    def add(name: str, help_text: str, stage: bool = False) -> argparse.ArgumentParser:
        p = sub.add_parser(name, help=help_text, allow_abbrev=False)
        p.add_argument(
            "--work-dir", required=True, type=Path, help="the eval work directory"
        )
        p.add_argument(
            "--skill-dir", type=Path, default=SKILL_DIR, help=argparse.SUPPRESS
        )
        if stage:
            p.add_argument("--stage", required=True, choices=STAGES)
        return p

    add("freeze", "hash the frozen files of a stage", stage=True)
    add("verify", "check the frozen files of a stage", stage=True)
    add("build-gold", "write gold.json from the gold replies")
    add("score", "score every valid candidate call")
    add("report", "write results.json and results.md")
    add("select", "apply the frozen rule and write chosen-model.json")
    run = add("run", "make the model calls of the pairs that have no accepted row")
    run.epilog = (
        "Each call runs through its own proxy with a new log file, so a log holds one "
        "call and no other session's lines (the shared proxy log mixes about twenty "
        "sessions). Probe 1 (2026-12-22) settled the headless JSON fields (usage, "
        "total_cost_usd, duration_ms) and the --tools flag; the gold served-by-Opus "
        "proof comes from the isolated log of the corrected probe, UNVERIFIED until "
        "that probe has run."
    )
    run.add_argument("--role", required=True, choices=("gold", "candidate"))
    run.add_argument("--model", help="only this picker id")
    run.add_argument("--case", help="only this case (issue number)")
    run.add_argument(
        "--dry-run", action="store_true", help="print the plan, write nothing"
    )
    run.add_argument(
        "--shared-log",
        action="store_true",
        help="rehearsal only: do not start a proxy per call, read the shared proxy log "
        "instead (other sessions write to it and cannot be told from this call, so a "
        "row there proves nothing; never use it for a frozen eval)",
    )
    run.add_argument(
        "--proxy-log",
        type=Path,
        help="with --shared-log: the proxy log (default: GW_PROXY_LOGFILE, else "
        "XDG_CACHE_HOME/ccsession/proxy.log, else ~/.cache/ccsession/proxy.log)",
    )
    run.add_argument(
        "--allow-cleartext-upstream",
        action="store_true",
        help="accept a gateway that is a cleartext http address on another host (the "
        "workspace's own shim forwards to one; credentials and prompts then cross the "
        "network unencrypted, as they do for every session)",
    )
    run.add_argument(
        "--upstream",
        help="the gateway the per-call proxy forwards to (default: GW_PROXY_UPSTREAM, "
        "else CCSESSION_GATEWAY_URL; this script never prints it, and the proxy's log "
        "and error file of each call are redacted)",
    )
    run.add_argument(
        "--checkout-root",
        type=Path,
        help="folder for the per-call checkouts (default: a new temporary folder)",
    )
    run.add_argument(
        "--probe",
        action="store_true",
        help="one call for --model against a built-in issue; writes only "
        "probe-<role>/ (one folder per role)",
    )
    run.add_argument("--expect", help="with --probe: the native model id to expect")
    run.add_argument(
        "--probe-tag",
        help="with --probe: write to probe-<role>-<tag>/ so that several probes of one "
        "role keep their own folders",
    )
    run.add_argument("--timeout", type=float, default=1800, help="seconds per call")
    run.add_argument(
        "--repo-root", type=Path, default=Path("."), help=argparse.SUPPRESS
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(sys.argv[1:] if argv is None else argv)
    work_dir, skill_dir = args.work_dir, args.skill_dir
    try:
        if args.command == "freeze":
            manifest = freeze(work_dir, args.stage, skill_dir)
            print(
                f"frozen stage={args.stage} files={len(manifest[args.stage]['files'])}"
            )
        elif args.command == "verify":
            print(
                f"ok stage={args.stage} files={verify(work_dir, args.stage, skill_dir)}"
            )
        elif args.command == "build-gold":
            print(f"gold cases={len(build_gold(work_dir))}")
        elif args.command == "score":
            return cmd_score(work_dir, skill_dir)
        elif args.command == "report":
            return cmd_report(work_dir, skill_dir)
        elif args.command == "select":
            return cmd_select(work_dir, skill_dir)
        elif args.command == "run":
            return cmd_run(args)
    except EvalRefusal as exc:
        print(f"refused:{exc.code}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
