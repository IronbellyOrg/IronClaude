"""Private and public reports rendered from the scores files (CORE layer).

Requirements: AC-A-18, FR-A-056, FR-A-063, FR-A-067, FR-A-073, FR-A-075, section 10, NFR-A-007.

`report --study <private root> [--public-dir <committed study folder>]` reads only
`scores/scores-private.json` (private root) and `scores/scores.json` (public dir, default the
private root). It never opens `keys/`: the owner's picks come from the private scores file.

Written:

- private root: `report.md` and `summary-<arm_id>.md` (per-case judge reasons and the arm's own
  rationale live only here);
- public dir: `report-public.md` (aggregates and opaque case ids only; no option text, no
  excerpt, no owner words, no raw reply and no per-case reason). The public dir may be a git
  checkout, so no checkout guard runs on it; the private root is guarded first.

Every file records the scores file's `freeze_root` (M10) and prints the section 10 text from
`data/limits-text.md` (n = 30) or `data/limits-text-n<n>.md` (any other n, chosen by the scores
file's `n`) byte for byte. The output is deterministic (no clock, no random order).
Exit 0; 1 with a code (`E-NO-SCORES`, `E-NO-FREEZE-ROOT`, `E-FREEZE-ROOT`, `E-SCORES`,
`E-PILOT`, `E-NO-LIMITS-TEXT`); 2 on usage. Cost warnings never appear; call counts are facts (NFR-A-007).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import tempfile
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

from superclaude.cli.review.decide.eval import leak, score

DATA_DIR = Path(__file__).resolve().parent / "data"
LIMITS_FILE = "limits-text.md"  # the n = 30 text; any other n uses limits-text-n<n>.md
LIMITS_BASE_N = 30
RANGE_FLAG = (
    0.20  # the stability range flag of FR-A-056, printed as a rate and as cases of n
)
_ARM_ID_RE = re.compile(r"[A-Za-z0-9._-]+")
_JUDGE_META = ("split_rate", "combined_equal_share")
_OUTCOME_KEYS = ("agree", "better", "worse", "equal", "unknown", "failed")


class ReportError(Exception):
    def __init__(self, message: str, code: str = "E-SCORES") -> None:
        super().__init__(message)
        self.code = code


def limits_file(n: int) -> str | None:
    """Name of the section 10 text file for a study of n cases, or None when there is none.

    n = 30 uses `limits-text.md`; any other n uses `limits-text-n<n>.md` when it exists in
    `DATA_DIR`. No text for an n is a refusal, never a fallback to another n's figures.
    """
    if n == LIMITS_BASE_N:
        return LIMITS_FILE
    name = f"limits-text-n{n}.md"
    return name if (DATA_DIR / name).is_file() else None


def limits_heading(n: int) -> str:
    return f"What the eval can and cannot show at n = {n}"


def limits_text(n: int) -> str:
    """The section 10 text for n, as stored (UTF-8, no newline translation)."""
    name = limits_file(n)
    if name is None:
        raise ReportError(
            f"no limits text for n = {n}: add data/limits-text-n{n}.md",
            "E-NO-LIMITS-TEXT",
        )
    return (DATA_DIR / name).read_bytes().decode("utf-8").rstrip("\n")


# ---------------------------------------------------------------- loading


def _read(path: Path, missing: str = "E-NO-SCORES") -> dict[str, Any]:
    if not path.is_file():
        raise ReportError(f"{path.name} is missing: run score first", missing)
    try:
        obj = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ReportError(f"cannot read {path.name}: {exc}") from exc
    if not isinstance(obj, dict):
        raise ReportError(f"{path.name} is not a JSON object")
    return obj


def load_scores(
    study: Path, public_dir: Path | None = None
) -> tuple[dict[str, Any], dict[str, Any]]:
    """(public scores, private scores), checked: schema, `freeze_root` present and equal."""
    public = _read((public_dir or study) / "scores" / "scores.json")
    private = _read(study / "scores" / "scores-private.json")
    if public.get("schema") != score.SCORES_SCHEMA:
        raise ReportError(f"scores.json schema is not {score.SCORES_SCHEMA}")
    if private.get("schema") != score.PRIVATE_SCHEMA:
        raise ReportError(f"scores-private.json schema is not {score.PRIVATE_SCHEMA}")
    for name, obj in (("scores.json", public), ("scores-private.json", private)):
        root = obj.get("freeze_root")
        if not (isinstance(root, str) and root):
            raise ReportError(f"{name} has no freeze_root", "E-NO-FREEZE-ROOT")
    if public["freeze_root"] != private["freeze_root"]:
        raise ReportError(
            "scores.json and scores-private.json have different freeze_root values",
            "E-FREEZE-ROOT",
        )
    if public.get("pilot"):
        raise ReportError("a pilot's scores are never reported as a result", "E-PILOT")
    for arm in public.get("arms", []):
        if not _ARM_ID_RE.fullmatch(str(arm.get("arm_id"))):
            raise ReportError("an arm id is not a plain name")
    return public, private


# ---------------------------------------------------------------- small formatters


def _f(value: Any) -> str:
    if value is None:
        return "n/a"
    if isinstance(value, bool):
        return "yes" if value else "no"
    if isinstance(value, float):
        return f"{value:.3f}"
    return str(value)


def _span(lo: Any, hi: Any) -> str:
    return "n/a" if lo is None or hi is None else f"{_f(lo)} to {_f(hi)}"


def _rate(rate: Mapping[str, Any] | None) -> str:
    """`k of n (value, Wilson lo to hi)` for a `{k, n, value, lo, hi}` rate."""
    if not rate:
        return "n/a"
    return (
        f"{rate['k']} of {rate['n']} ({_f(rate['value'])}, "
        f"95 percent Wilson interval {_span(rate['lo'], rate['hi'])})"
    )


def _one_line(value: Any) -> str:
    text = " ".join(str(value).split()) if value not in (None, "") else ""
    return text or "none recorded"


# ---------------------------------------------------------------- sections


def _head(title: str, public: Mapping[str, Any]) -> list[str]:
    gates = public.get("gates", {})
    return [
        f"# {title}",
        "",
        f"freeze_root: {public['freeze_root']}",
        f"study_id: {_f(public.get('study_id'))}",
        f"scored_at: {_f(public.get('scored_at'))}",
        f"Cases (n): {_f(public.get('n'))}; eligible cases (E): {_f(public.get('E'))}",
        f"Judge calibration passed: {_f(gates.get('calibration_passed'))}; "
        f"isolation ok: {_f(gates.get('isolation_ok'))}",
        "",
    ]


def _study_n(public: Mapping[str, Any]) -> int:
    n = public.get("n")
    if not isinstance(n, int) or isinstance(n, bool) or n < 1:
        raise ReportError("scores.json has no case count n")
    return n


def _limits_block(public: Mapping[str, Any]) -> list[str]:
    n = _study_n(public)
    lines = [f"## {limits_heading(n)}", "", limits_text(n), ""]
    lines += ["### Minimum significant split of each comparison", ""]
    for comp in public.get("comparisons", []):
        total = comp["k_plus"] + comp["k_minus"]
        split = comp["min_split"]
        floor = (
            "none (no split reaches it)"
            if split is None
            else f"{split[0]} to {split[1]}"
        )
        lines.append(
            f"- {comp['y']} against {comp['x']}: k+ + k- = {total}; "
            f"smallest split that reaches p < 0.05: {floor}"
        )
    if not public.get("comparisons"):
        lines.append("- No comparison in this study.")
    return [*lines, ""]


def _cells(private: Mapping[str, Any], arm: str) -> tuple[int, int]:
    rows = [r for r in private.get("rows", []) if r["arm_id"] == arm]
    return len(rows), sum(1 for r in rows if r["valid"])


def _arm_section(
    arm: Mapping[str, Any], private: Mapping[str, Any], n: int, level: str = "###"
) -> list[str]:
    q, agree, bwe = arm["q"], arm["agreement"], arm["bwe"]
    inv, stab = arm["invalid"], arm["stability"]
    n_valid = arm["valid_cases"]
    cells, valid_cells = _cells(private, arm["arm_id"])
    out = [
        f"{level} Arm {arm['arm_id']}",
        "",
        f"- Valid cases: {n_valid}",
        f"- Q (not-worse rate): {_f(q['value'])}; 95 percent bootstrap interval "
        f"{_span(q['boot_lo'], q['boot_hi'])}; bounds with every unknown counted as a failure "
        f"and as a success: {_span(q['unknown_lo'], q['unknown_hi'])}",
        "- Q per repeat (diagnostic): "
        + "; ".join(f"r{p['repeat']} {_rate(p)}" for p in q.get("per_repeat", [])),
        f"- Agreement with the owner: mean {_f(agree['mean'])}; "
        + "; ".join(f"r{p['repeat']} {_rate(p)}" for p in agree["per_repeat"]),
        f"- Differing calls: better {bwe['b']}, worse {bwe['w']}, equal {bwe['e']}, "
        f"unknown {bwe['u']} (differing {bwe['differing']})",
    ]
    for rep in bwe["per_repeat"]:
        rates = rep.get("rates")
        tail = (
            "; ".join(f"{k} {_rate(v)}" for k, v in rates.items())
            if rates
            else "counts only (fewer than 10 differing calls)"
        )
        out.append(
            f"  - r{rep['repeat']}: better {rep['b']}, worse {rep['w']}, equal {rep['e']}, "
            f"unknown {rep['u']}; {tail}"
        )
    out += [
        f"- Failed rows: {arm['failed']}",
        f"- INVALID: cases {inv['cases']}, calls {inv['calls']}, substitution rate "
        f"{_f(inv['substitution_rate'])}, timeouts {inv['timeouts']}",
        f"- Calls recorded: {cells} (arm, case, repeat) cells, {valid_cells} valid, "
        f"{cells - valid_cells} INVALID",
        f"- All repeats agree: {stab['all_agree_cases']} of {n_valid} valid cases "
        f"(share {_f(stab['all_agree_share'])})",
        f"- Stability range: per-repeat agreement {_f(stab['repeat_min'])} to "
        f"{_f(stab['repeat_max'])} (range {_f(stab['repeat_range'])})",
    ]
    if stab.get("range_exceeds_flag"):
        out.append(
            f"  - The range exceeds {RANGE_FLAG:.2f} ({round(RANGE_FLAG * n)} cases): "
            "differences between this arm and any other below that size cannot be called."
        )
    out += [
        f"- Tokens per case: {_f(arm['tokens_per_case'])}; "
        f"seconds per case: {_f(arm['seconds_per_case'])}",
        "",
    ]
    return out


def _comparison_section(
    comp: Mapping[str, Any], arms: Mapping[str, Mapping[str, Any]]
) -> list[str]:
    reading = f"; read as {comp['reading']}" if comp.get("reading") else ""
    md = comp["mean_direct"]
    out = [
        f"### {comp['y']} against {comp['x']} ({comp['role']}{reading})",
        "",
        f"- k+ = {comp['k_plus']}, k- = {comp['k_minus']}; exact two-sided sign test "
        f"p = {_f(comp['p_sign'])}",
        *[f"- {line}" for line in score.comparison_lines(comp)],
        f"- Mean direct score (a separate statistic): {_f(md['value'])}; paired "
        f"bootstrap interval {_span(md['boot_lo'], md['boot_hi'])}",
    ]
    value = md["value"]
    if value is not None and (
        (comp["k_plus"] > comp["k_minus"] and value < 0)
        or (comp["k_minus"] > comp["k_plus"] and value > 0)
    ):
        out.append(
            "  - The sign-test split and the mean direct score point opposite ways; "
            "both are shown and neither is called the result."
        )
    out += [
        f"- Same-pick ties: {comp['same_pick_ties']}",
        f"- Judged-equal ties: {comp['judged_equal_ties']}",
        f"- Both-failed ties: {comp['both_failed_ties']}",
        f"- Comparable cases: {comp['comparable']} (at least {comp['comparable_needed']} needed); "
        f"not comparable: {len(comp['non_comparable'])}",
        *[f"  - {n['case_id']}: {n['reason']}" for n in comp["non_comparable"]],
        f"- Unresolved pairs: {comp['unresolved_pairs']} of {comp['required_pairs']} required "
        f"(share {_f(comp['unresolved_share'])}); equal share of required pairs "
        f"{_f(comp['equal_share'])}",
    ]
    for label, key in (("as k-", "as_k_minus"), ("as k+", "as_k_plus")):
        w = comp["worst_case"][key]
        out.append(
            f"- Worst case, every non-comparable case counted {label}: {w['outcome']} "
            f"(k+ {w['k_plus']}, k- {w['k_minus']}, p = {_f(w['p_sign'])})"
        )
    if comp.get("no_verdict_reasons"):
        out.append("- NO VERDICT because: " + "; ".join(comp["no_verdict_reasons"]))
    for side in (comp["y"], comp["x"]):
        inv = arms.get(side, {}).get("invalid")
        if inv:
            out.append(
                f"- {side}: substitution rate {_f(inv['substitution_rate'])}, "
                f"timeouts {inv['timeouts']}"
            )
    return [*out, ""]


def _judges_section(public: Mapping[str, Any]) -> list[str]:
    judges = public.get("judges", {})
    out = ["## Judges", ""]
    for name in sorted(k for k in judges if k not in _JUDGE_META):
        j = judges[name]
        out.append(
            f"- {name}: position-flip rate {_f(j['flip_rate'])}; "
            f"equal share {_f(j['equal_share'])}"
        )
    out += [
        f"- Combined equal share: {_f(judges.get('combined_equal_share'))}",
        f"- Judges split: {_f(judges.get('split_rate'))}",
        "",
    ]
    return out


def _recommendation_section(private: Mapping[str, Any]) -> list[str]:
    rec = private["recommendation"]
    with_rec = rec["cases_with_recommendation"]
    return [
        "## The removed recommendation",
        "",
        f"- The owner followed it in {rec['owner_followed']} of {with_rec} cases that had one.",
        *[
            f"- {arm} matched it: {_rate(rate)}"
            for arm, rate in sorted(rec["arms"].items())
        ],
        "",
    ]


def _later_reversed_section(private: Mapping[str, Any], *, ids: bool) -> list[str]:
    out = ["## Cases the owner later reversed (reported separately)", ""]
    for arm, res in sorted(private["later_reversed"].items()):
        counts = ", ".join(f"{k} {res[k]}" for k in _OUTCOME_KEYS)
        line = (
            f"- {arm}: {len(res['cases'])} case(s), {res['calls']} call(s); {counts}; "
            f"Q on these calls {_f(res['q'])}"
        )
        if ids and res["cases"]:
            line += f"; cases {', '.join(res['cases'])}"
        out.append(line)
    if not private["later_reversed"]:
        out.append("- No arm in this study.")
    return [*out, ""]


def _closing() -> list[str]:
    return [score.NOT_EQUIVALENCE_LINE, ""]


# ---------------------------------------------------------------- documents


def render_report(
    public: Mapping[str, Any], private: Mapping[str, Any], *, is_public: bool
) -> str:
    arms = {a["arm_id"]: a for a in public["arms"]}
    title = "Decide eval report (public)" if is_public else "Decide eval report"
    out = _head(title, public)
    if not is_public:
        out += ["## Per-arm summaries (private)", ""]
        out += [f"- summary-{a}.md" for a in sorted(arms)]
        out.append("")
    out += _limits_block(public)
    out += ["## Arms", ""]
    for arm_id in sorted(arms):
        out += _arm_section(arms[arm_id], private, _study_n(public))
    out += ["## Comparisons", ""]
    for comp in public["comparisons"]:
        out += _comparison_section(comp, arms)
    out += _judges_section(public)
    out += _recommendation_section(private)
    out += _later_reversed_section(private, ids=not is_public)
    out += _closing()
    return "\n".join(out)


def _differing_block(arm_id: str, private: Mapping[str, Any]) -> list[str]:
    cases = private["cases"]
    pairs = {(v["case_id"], v["pair_key"]): v for v in private["verdicts"]}
    rows = [
        r
        for r in private["rows"]
        if r["arm_id"] == arm_id and r["outcome"] not in (None, "agree")
    ]
    out = ["## Differing cases", ""]
    if not rows:
        return [*out, "No call of this arm differed from the owner.", ""]
    for case_id in sorted({r["case_id"] for r in rows}):
        out += [
            f"### {case_id}",
            "",
            f"- Owner's pick: {cases[case_id]['human_option_id']}",
        ]
        mine = sorted(
            (r for r in rows if r["case_id"] == case_id), key=lambda r: r["repeat"]
        )
        groups: dict[tuple[Any, ...], list[Mapping[str, Any]]] = {}
        for r in mine:
            groups.setdefault(
                (r["pair_key"], r["outcome"], r["pick_option_id"]), []
            ).append(r)
        for (pair_key, outcome, pick), members in groups.items():
            reps = ", ".join(str(r["repeat"]) for r in members)
            pick_txt = pick if pick is not None else "none (failed row)"
            out.append(
                f"- Repeat(s) {reps}: arm's pick {pick_txt}; combined verdict "
                f"{_f(members[0]['verdict'])} (outcome for the arm: {outcome})"
            )
            entry = pairs.get((case_id, pair_key)) if pair_key else None
            if entry:
                out.append(
                    f"  - Order-sensitive: {_f(entry['order_sensitive'])}; "
                    f"judges split: {_f(entry['judges_split'])}"
                )
                for judge_id, orders in sorted(entry["detail"].items()):
                    for o in orders:
                        out.append(
                            f"  - Judge {judge_id}, order {o['order']}: verdict {_f(o['verdict'])}; "
                            f"decisive factor: {_one_line(o['decisive_factor'])}; "
                            f"reason: {_one_line(o['reason'])}"
                        )
            out.append("  - The arm's own rationale, after the verdict:")
            out += [
                f"    - Repeat {r['repeat']} (pick {_f(r['pick_option_id'])}): "
                f"{_one_line(r['rationale'])}"
                for r in members
            ]
        out.append("")
    return out


def render_summary(
    arm_id: str, public: Mapping[str, Any], private: Mapping[str, Any]
) -> str:
    arms = {a["arm_id"]: a for a in public["arms"]}
    out = _head(f"Decide eval summary: {arm_id}", public)
    out += _arm_section(arms[arm_id], private, _study_n(public), level="##")
    out += _limits_block(public)
    out += ["## Comparisons that name this arm", ""]
    mine = [c for c in public["comparisons"] if arm_id in (c["y"], c["x"])]
    for comp in mine:
        out += _comparison_section(comp, arms)
    if not mine:
        out += ["- None.", ""]
    out += _differing_block(arm_id, private)
    out += _closing()
    return "\n".join(out)


def _write(path: Path, text: str) -> None:
    """Write a new file and rename it over `path`: a symlink planted at `path` (the committed
    study folder is checkout content) is replaced, never followed to its target. The temporary
    file has its own random name (created exclusively), so two renders never share one."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=path.parent, prefix=f"{path.name}.", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(text.encode("utf-8"))
        os.replace(name, path)
    except BaseException:
        Path(name).unlink(missing_ok=True)
        raise


def render_study(study: Path, public_dir: Path | None = None) -> list[Path]:
    """Write the three kinds of report; returns the paths written. Raises `ReportError`."""
    public, private = load_scores(study, public_dir)
    written = [study / "report.md"]
    _write(written[0], render_report(public, private, is_public=False))
    for arm in sorted(a["arm_id"] for a in public["arms"]):
        path = study / f"summary-{arm}.md"
        _write(path, render_summary(arm, public, private))
        written.append(path)
    path = (public_dir or study) / "report-public.md"
    _write(path, render_report(public, private, is_public=True))
    return [*written, path]


# ---------------------------------------------------------------- entry


def report_main(args: Sequence[str]) -> None:
    """`report --study <private root> [--public-dir <committed study folder>]`; exit 0, 1 or 2."""
    parser = argparse.ArgumentParser(
        prog="superclaude review decide eval report", allow_abbrev=False
    )
    parser.add_argument("--study", required=True, help="the private root")
    parser.add_argument(
        "--public-dir", help="where scores.json lives (default --study)"
    )
    ns = parser.parse_args(list(args))
    study = Path(ns.study)
    leak.assert_private_root(study)
    if not study.is_dir():
        parser.error(f"--study is not a folder: {study}")
    try:
        written = render_study(study, Path(ns.public_dir) if ns.public_dir else None)
    except ReportError as exc:
        print(f"{exc.code}: {exc}", file=sys.stderr)
        sys.exit(1)
    for path in written:
        print(path)
    sys.exit(0)
