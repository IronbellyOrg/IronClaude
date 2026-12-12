"""The reading side of the review loop (design section 10, DV10): `check qa`, the ledger the shared engine writes, and the gates built on it.

The session runs `superclaude review merge`, `ledger verdict`, `ledger revise` and `ledger defer` through Bash. This module only reads
the files they write (the ledger JSON and the reviewers' reports) and answers four questions: is a reviewer's report fit to merge
(`check_report`), what does a ledger row count as (`strictest`), does the ledger hold the gate of its wave (`ledger_gate`, which
`state.ends_4` and `state.ends_9` call) and does anything block the later steps (`refuse_while_blocking`, which `brief`,
`ruling approve`, `apply` and `publish-prep` share). Standard library only.
"""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

from . import qa, state

CATEGORIES = ("safety", "data-loss", "missing-requirement", "other")
ALWAYS_BLOCKING = ("safety", "data-loss", "missing-requirement")
SEVERITIES = ("CRITICAL", "MAJOR", "MINOR")
PRIOR_STATUSES = ("resolved", "open", "regressed")
UNREADABLE = "unreadable"  # a member whose report cannot be read back counts as the strictest kind: unknown is not no
STRICTNESS = {
    "safety": 0,
    "data-loss": 1,
    "missing-requirement": 2,
    UNREADABLE: 3,
    "other": 9,
}
FILL = re.compile(r"\{\{RF_PLACEHOLDER:[^{}]*\}\}|<!-- fill -->")
HEADING = re.compile(r"^#{1,6}\s+Findings block\s*$", re.M | re.I)
FENCE = re.compile(r"^\s{0,3}(`{3,}|~{3,})\s*([^`\s]*)\s*$")
TARGETS = ("links", "plan")


# ---------------------------------------------------------------- the findings block of a report
def parse_block(text: str) -> dict:
    """{"found", "closed", "findings", "priors", "errors"} of the `## Findings block` heading and its first fenced `findings-v1` block."""
    out: dict = {
        "found": False,
        "closed": False,
        "findings": [],
        "priors": [],
        "errors": [],
    }
    m = HEADING.search(text)
    if not m:
        out["errors"].append("the heading '## Findings block' is missing")
        return out
    lines = text[m.end() :].splitlines()
    start = fence = None
    for i, line in enumerate(lines):
        f = FENCE.match(line)
        if f and f.group(2) == "findings-v1":
            start, fence = i, f.group(1)
            break
    if start is None:
        out["errors"].append(
            "no fenced block with the info string findings-v1 follows the heading"
        )
        return out
    out["found"] = True
    body = []
    for line in lines[start + 1 :]:
        f = FENCE.match(line)
        if (
            f
            and f.group(1)[0] == fence[0]
            and len(f.group(1)) >= len(fence)
            and not f.group(2)
        ):
            out["closed"] = True
            break
        body.append(line)
    if not out["closed"]:
        out["errors"].append(
            "the findings-v1 block is not closed: the report ends inside it"
        )
    for raw in body:
        if not raw.strip():
            continue
        try:
            obj = json.loads(raw)
        except ValueError:
            out["errors"].append(
                f"a line of the block is not valid JSON: {raw.strip()[:60]}"
            )
            continue
        if not isinstance(obj, dict):
            out["errors"].append(
                f"a line of the block is not a JSON object: {raw.strip()[:60]}"
            )
        elif "prior" in obj:
            out["priors"].append(obj)
        else:
            out["findings"].append(obj)
    return out


def _flat(text: str) -> str:
    return " ".join(text.split())


def check_finding(f: dict, candidate: str, seen: set) -> list[str]:
    """The reasons one finding line is refused (empty when it is fit to merge)."""
    fid = f.get("id")
    if not isinstance(fid, str) or not re.fullmatch(
        r"[A-Za-z0-9][A-Za-z0-9._-]{0,15}", fid
    ):
        return [f"a finding has no usable id ({fid!r})"]
    if fid in seen:
        return [f"{fid}: the id is used twice in the report"]
    seen.add(fid)
    out = []
    if f.get("severity") not in SEVERITIES:
        out.append(f"{fid}: severity must be CRITICAL, MAJOR or MINOR")
    if not isinstance(f.get("blocking"), bool):
        out.append(f"{fid}: blocking must be true or false")
    if f.get("category") not in CATEGORIES:
        out.append(
            f"{fid}: category {f.get('category')!r} is not one of {', '.join(CATEGORIES)}"
        )
    elif f["category"] in ALWAYS_BLOCKING and f.get("blocking") is not True:
        out.append(f"{fid}: a {f['category']} finding is always blocking")
    if (
        not isinstance(f.get("claim"), str)
        or not f["claim"].strip()
        or len(f["claim"]) > 300
    ):
        out.append(f"{fid}: claim must be one line of at most 300 characters")
    for name in ("anchor", "anchor2"):
        if name == "anchor2" and f.get("anchor2") is None:
            continue
        a = f.get(name)
        if not isinstance(a, str) or not 12 <= len(a) <= 200 or "\n" in a:
            out.append(
                f"{fid}: {name} must be one line of 12 to 200 characters copied from the candidate"
            )
        elif a not in candidate:
            out.append(f"{fid}: {name} is not in the round's candidate: {a[:60]!r}")
    return out


def span_of(text: str, quote: str | None) -> tuple[int, int] | None:
    if not quote:
        return None
    i = text.find(quote)
    return (i, i + len(quote)) if i >= 0 else None


def check_report(
    report: str, candidate: str, ledger: dict | None
) -> tuple[list[str], dict]:
    """(problems, the parsed block) of one reviewer report for `candidate` against the ledger of the loop (None in round 1)."""
    problems: list[str] = []
    if FILL.search(report):
        problems.append("a fill marker is left in the report")
    block = parse_block(report)
    problems += block["errors"]
    rows = {r["lid"]: r for r in (ledger or {}).get("rows", [])}
    seen: set = set()
    for f in block["findings"]:
        problems += check_finding(f, candidate, seen)
    spans = [
        s
        for f in block["findings"]
        for s in (
            span_of(candidate, f.get("anchor")),
            span_of(candidate, f.get("anchor2")),
        )
        if s
    ]
    for p in block["priors"]:
        pid, status = p.get("prior"), p.get("status")
        if pid not in rows:
            problems.append(
                f"a prior line names {pid!r}, which is not a row of the ledger"
            )
        elif status not in PRIOR_STATUSES:
            problems.append(
                f"the prior line of {pid} has status {status!r}: resolved, open or regressed"
            )
        elif status in ("open", "regressed"):
            row_spans = [
                s
                for s in (
                    span_of(candidate, rows[pid].get("anchor")),
                    span_of(candidate, rows[pid].get("anchor2")),
                )
                if s
            ]
            if not any(a < d and c < b for a, b in row_spans for c, d in spans):
                problems.append(
                    f"the prior line of {pid} says {status}, but no finding is anchored in that row's text in the candidate: file the finding again"
                )
    return problems, block


def recorded(report: str, name: str) -> str:
    m = re.search(rf"^{re.escape(name)}: (\S+)\s*$", report, re.M)
    return m.group(1) if m else ""


def sha_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def stub_hash_problems(
    run: state.Run, target: str, report: str, cand_rel: str
) -> list[str]:
    """The hashes recorded in the stub must equal the current ones: the candidate file and, for the plan, the plan hash."""
    out = []
    if recorded(report, "Candidate hash") != state.sha256_file(run.p(cand_rel)):
        out.append(
            f"the candidate hash recorded in the stub differs from {cand_rel} now"
        )
    if target == "plan" and recorded(report, "Plan hash") != state.plan_hash(run):
        out.append(
            "the plan hash recorded in the stub differs from the plan now: the plan changed after the round was prepared"
        )
    return out


# ---------------------------------------------------------------- the ledger: rows graded by their strictest member
def read_report_text(run: state.Run, path: str) -> str | None:
    for p in (run.path / path, Path(path)):
        if p.is_file():
            return p.read_bytes().decode("utf-8", errors="replace")
    return None


def member_category(run: state.Run, ledger: dict, member: dict) -> str:
    """The category a member filed under, read from that member's own report (the ledger keeps only the first member's)."""
    rnd = next(
        (r for r in ledger.get("rounds", []) if r.get("n") == member.get("round")), None
    )
    entry = next(
        (
            e
            for e in (rnd or {}).get("reviewers", [])
            if e.get("reviewer_id") == member.get("reviewer_id")
        ),
        None,
    )
    text = (
        read_report_text(run, entry["report"])
        if entry and entry.get("report")
        else None
    )
    if text is None or sha_text(text) != entry.get("report_sha256"):
        return UNREADABLE
    for f in parse_block(text)["findings"]:
        if f.get("id") == member.get("fid"):
            return f.get("category") if f.get("category") in CATEGORIES else UNREADABLE
    return UNREADABLE


def strictest(run: state.Run, ledger: dict, row: dict) -> str:
    """A row counts at the strictest category of any member (the engine keeps the first member's and never changes it)."""
    cats = [member_category(run, ledger, m) for m in row.get("members", [])] or [
        row.get("category", "other")
    ]
    return min(cats, key=lambda c: STRICTNESS.get(c, STRICTNESS[UNREADABLE]))


def is_strict(category: str) -> bool:
    return category != "other"


def loop_ledger(run: state.Run, target: str) -> tuple[str, dict | None]:
    rel = qa.ledger_rel(target, qa.loop_hash(run, target))
    return rel, qa.read_ledger(run, rel)


def subject_current(run: state.Run, target: str, ledger: dict) -> bool:
    """The last round reviewed what the run holds now: the same candidate text and, for the plan, the same plan hash (no change after a PASS is exempt)."""
    last = ledger["rounds"][-1]
    try:
        text = qa.candidate_text(run, qa.candidate_parts(run, target))
    except qa.QaRefused:
        return False
    if sha_text(text) != last.get("doc_sha256"):
        return False
    if target == "plan":
        stub = run.p("qa", f"plan-r{last['n']}.md")
        if not stub.is_file() or recorded(
            stub.read_text(encoding="utf-8"), "Plan hash"
        ) != state.plan_hash(run):
            return False
    return True


def loop_state(run: state.Run, target: str) -> dict:
    """{"state", "ledger", "rounds", "deferred", "blocking"} for the current loop of a target.

    state: none (no round merged), revise, escalate, blocked (a PASS that defers or leaves a Missing, Safety or Data-loss row), stale (the
    work changed after the last round), pass, or accepted-at-cap (a PASS whose open Decision rows were deferred by the approver)."""
    rel, ledger = loop_ledger(run, target)
    base = {"state": "none", "ledger": rel, "rounds": 0, "deferred": [], "blocking": []}
    if not ledger or not ledger.get("rounds"):
        return base
    last = ledger["rounds"][-1]
    rows = ledger.get("rows", [])
    blocking = [
        {"lid": r["lid"], "category": c, "status": r.get("status", "")}
        for r in rows
        if is_strict(c := strictest(run, ledger, r)) and r.get("status") != "resolved"
    ]
    deferred = [r["lid"] for r in rows if r.get("status") == "deferred"]
    base.update(rounds=len(ledger["rounds"]), deferred=deferred, blocking=blocking)
    if last.get("verdict") != "PASS":
        base["state"] = "escalate" if last.get("decision") == "ESCALATE" else "revise"
    elif blocking:
        base["state"] = "blocked"
    elif not subject_current(run, target, ledger):
        base["state"] = "stale"
    else:
        base["state"] = "accepted-at-cap" if deferred else "pass"
    return base


def ledger_gate(run: state.Run, target: str) -> bool:
    """G5 and G10: the current loop's ledger holds PASS with no Missing, Safety or Data-loss row left, and the work is what was reviewed.
    A PASS that defers Decision rows holds the gate too, but is recorded as accepted at the cap, never as PASS."""
    return loop_state(run, target)["state"] in ("pass", "accepted-at-cap")


state.ledger_gate = ledger_gate


def status_word(run: state.Run, target: str) -> str:
    """What `status` prints for a target's review: PASS is never printed for a loop that was accepted at the cap."""
    s = loop_state(run, target)["state"]
    return {"pass": "PASS", "accepted-at-cap": "accepted at the cap"}.get(s, s)


def record_acceptance(run: state.Run, target: str) -> bool:
    """Write the accepted-at-the-cap line into record.md (once); True when a line was written. `ruling approve` calls it after its defers."""
    info = loop_state(run, target)
    if info["state"] != "accepted-at-cap":
        return False
    line = f"accepted at the cap: {target} review {info['ledger']} rows {','.join(info['deferred'])}"
    if line in state.record_text(run).split("\n"):
        return False
    state.append_record(run, line)
    return True


# ---------------------------------------------------------------- Decision rows the approver may accept at the cap
def open_decision_rows(run: state.Run, target: str) -> list[dict]:
    """Rows of the current loop that are still open and count as `other` at their strictest member: the only rows `accept-findings` may name."""
    _, ledger = loop_ledger(run, target)
    if not ledger:
        return []
    return [
        {"target": target, "lid": r["lid"], "status": r["status"]}
        for r in ledger.get("rows", [])
        if r.get("blocking")
        and r.get("status") in ("open", "regressed")
        and not is_strict(strictest(run, ledger, r))
    ]


def acceptance_problems(run: state.Run, tokens: list[str]) -> list[str]:
    """Why an `accept-findings` list is refused (empty when every token may be accepted): each token is `<target>:<ledger id>`, names an open
    row of that target's current loop whose strictest member is `other`, and the loop is at its cap. Nothing is deferred here: the session
    runs `superclaude review ledger defer` for the accepted rows only after the approval is recorded."""
    out = []
    for token in tokens:
        target, _, lid = token.partition(":")
        _, ledger = loop_ledger(run, target) if target in TARGETS else ("", None)
        row = next((r for r in (ledger or {}).get("rows", []) if r["lid"] == lid), None)
        if row is None:
            out.append(f"{token} is not a row of the {target} review of this loop")
        elif row.get("status") not in ("open", "regressed"):
            out.append(f"{token} is {row.get('status')}, not open: nothing to accept")
        elif not row.get("blocking"):
            out.append(f"{token} is not blocking: nothing to accept")
        elif is_strict(cat := strictest(run, ledger, row)):
            out.append(f"{token} counts as {cat}: only a Decision row can be accepted")
        elif loop_state(run, target)["state"] != "escalate":
            out.append(
                f"{token}: the {target} review is not at its cap, so a Decision row is fixed, not accepted"
            )
    return out


# ---------------------------------------------------------------- what blocks the later steps
def blocking_rows(run: state.Run) -> list[dict]:
    """Every row of a current loop's ledger that counts as Missing, Safety or Data-loss and is not `resolved` (a deferred one included)."""
    out = []
    for target in TARGETS:
        for b in loop_state(run, target)["blocking"]:
            out.append({"target": target, **b})
    return out


def refuse_while_blocking(run: state.Run) -> None:
    """The one helper `brief`, `ruling approve`, `apply` and `publish-prep` call: refuse (E-ITER-REVIEW-CAP, exit 5) while such a row stands."""
    rows = blocking_rows(run)
    if rows:
        names = ", ".join(
            f"{r['target']}:{r['lid']} ({r['category']}, {r['status']})" for r in rows
        )
        raise qa.QaRefused(
            "E-ITER-REVIEW-CAP",
            f"review rows that are not resolved and count as missing, safety or data-loss: {names}",
            5,
            f"DECISION NEEDED: fix {names} with rulings and a rebuild, then run a new review round; such a row can never be accepted at the cap.",
        )
