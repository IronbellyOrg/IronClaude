"""Wave 9, the one review of the plan: `prepare qa` builds it for one fresh reviewer,
`check qa` accepts the report (verdict PASS or FAIL; findings with a quote that stands in
the candidate, a grade and evidence). One re-check may follow a fix; a blocking finding
open after it holds the approval (`gate`). The live reads are read calls only."""

from __future__ import annotations

import hashlib
import json
import re

from . import cards, links, live, render, state, workers, writeplan
from . import gh as ghmod
from . import keys as keymod

TEMPLATES = state.SKILL_BASE / "templates"
with open(state.SKILL_BASE / "data" / "qa-reads.json", encoding="utf-8") as _fh:
    READS = json.load(_fh)

PARTS = ("PLAN.md", "apply-plan.tsv")
PLAN_STALE = (
    "apply-plan.tsv is missing or older than the last build or ruling: run "
    "`live`, then `plan-writes`, and prepare the review again"
)
DECISION = (
    "DECISION NEEDED: the plan review still has a blocking finding after its one "
    "re-check. Only the approver decides: change the plan (a new review starts) "
    "or leave it unapproved."
)
NO_ANSWER = ("not-now", "issue-owner-decides", "none")
BLOCKING = "E-ITER-REVIEW-BLOCKING"
STALE = "E-ITER-REVIEW-STALE"
PR_RX = re.compile(
    r"(?<![A-Za-z0-9._/-])([A-Za-z0-9._-]+/[A-Za-z0-9._-]+) PR (\d+)\b"
    r"|github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)/pull/(\d+)"
)
# A card names a pull request of its own repository in prose: "pull request 622", "pull requests 593 and 604", "PR 12, 14".
PR_PROSE = re.compile(
    r"(?i)\b(?:pull requests?|PRs?)\s+#?\d+(?:\s*(?:,|and|or)\s*#?\d+)*"
)
FENCE = re.compile(r"```findings-v1\n(.*?)```", re.S)


class QaRefused(Exception):
    """A refusal: error code (empty for a plain failed check), exit code, wait line."""

    def __init__(self, code: str, message: str, exit_code: int, wait: str = ""):
        super().__init__(f"{code}: {message}")
        self.code, self.message = code, message
        self.exit_code, self.wait = exit_code, wait


def plan_stale(run: state.Run) -> str | None:
    """`apply-plan.tsv` is missing, or older than the map, rulings or newest read."""
    plan, reads = run.p("apply-plan.tsv"), live.reads_in_order(run)
    if not plan.is_file() or not reads:
        return PLAN_STALE
    made = plan.stat().st_mtime_ns
    newer = [run.p("plan", "map.json"), run.p("rulings.tsv"), reads[-1]]
    return (
        PLAN_STALE
        if any(f.is_file() and f.stat().st_mtime_ns > made for f in newer)
        else None
    )


# ---------------------------------------------------------------- the rounds
def rel(n: int) -> tuple[str, str, str]:
    """(report, candidate, prompt) of round n."""
    return f"qa/plan-r{n}.md", f"qa/candidate-r{n}.md", f"prompts/qa-plan-r{n}.md"


def field(text: str | None, name: str) -> str:
    m = re.search(rf"^{name}: (\S+)\s*$", text or "", re.M)
    return m.group(1) if m else ""


def verdict_of(text: str | None) -> str:
    m = re.search(r"^## Verdict\s*\n+(\S+)", text or "", re.M)
    return m.group(1) if m else ""


def report(run: state.Run, n: int) -> str | None:
    p = run.p(rel(n)[0])
    return p.read_text(encoding="utf-8") if p.is_file() else None


def latest(run: state.Run) -> int:
    return 2 if report(run, 2) is not None else 1


def next_round(run: state.Run, recheck: bool) -> int:
    """The round to prepare: a first round is refused while the plan is the one a finished
    first round reviewed; a re-check needs a failed first round and a changed plan, once."""
    code, one, two = state.plan_code(run), report(run, 1), report(run, 2)
    if not recheck:
        if field(one, "Status") == "complete" and field(one, "Plan code") == code:
            msg = "the plan was reviewed: fix it and run `prepare qa --recheck`"
            raise QaRefused("", msg + ", or change the plan to start a new review", 1)
        return 1
    if field(one, "Status") != "complete" or verdict_of(one) != "FAIL":
        raise QaRefused("", "a re-check follows a first review that failed", 1)
    if field(one, "Plan code") == code:
        raise QaRefused("", "the plan has not changed since the first review", 1)
    if field(two, "Status") == "complete":
        raise QaRefused(BLOCKING, "the one re-check was used", 5, DECISION)
    return 2


def candidate_text(run: state.Run) -> str:
    """Each part under a heading that names its path, so a quote can anchor on it."""
    for p in PARTS:
        if not run.p(p).is_file():
            raise QaRefused("", f"{p} is missing: run build map, then plan-writes", 1)
    body = [run.p(p).read_text(encoding="utf-8").rstrip("\n") for p in PARTS]
    # Say what each write row does, so a left-alone row is not read as a write: write, re-read (no call) or left-alone (never written).
    lines = body[-1].split("\n")
    done = ["what happens"] + [
        writeplan.classify(dict(zip(lines[0].split("\t"), ln.split("\t"))))
        for ln in lines[1:]
    ]
    body[-1] = "\n".join(f"{ln}\t{d}" for ln, d in zip(lines, done))
    return "\n".join(f"## {p}\n\n{b}\n" for p, b in zip(PARTS, body))


def check_report(text: str, candidate: str) -> tuple[list[str], list[dict]]:
    """(problems, findings): the shape of the report; each quote stands in the candidate."""
    bad, findings, verdict = [], [], verdict_of(text)
    if workers.FILL.search(text):
        bad.append("a fill marker is left in the report")
    if verdict not in ("PASS", "FAIL"):
        bad.append("the verdict is not PASS or FAIL")
    block = FENCE.search(text)
    if not block:
        bad.append("the report has no findings-v1 block")
    for raw in filter(str.strip, (block.group(1) if block else "").splitlines()):
        try:
            f = json.loads(raw)
        except ValueError:
            f = None
        findings.append(f if isinstance(f, dict) else {})
    for f in findings:
        fid, quote = f.get("id"), f.get("quote")
        if not isinstance(fid, str) or not fid:
            bad.append("a finding has no usable id")
            continue
        if f.get("grade") not in ("blocking", "minor"):
            bad.append(f"{fid}: grade must be blocking or minor")
        if not isinstance(quote, str) or not 12 <= len(quote) <= 200 or "\n" in quote:
            bad.append(f"{fid}: quote must be one line of 12 to 200 characters")
        elif quote not in candidate:
            bad.append(f"{fid}: the quote is not in the candidate: {quote[:60]!r}")
        bad += [f"{fid}: {k} is empty" for k in ("claim", "evidence") if not f.get(k)]
    blocking = any(f.get("grade") == "blocking" for f in findings)
    if verdict == "PASS" and blocking:
        bad.append("the verdict is PASS but a finding is blocking")
    if verdict == "FAIL" and not blocking:
        bad.append("the verdict is FAIL but no finding is blocking")
    return bad, findings


def gate(run: state.Run) -> None:
    """Refuse unless the review of this plan passed; a blocking finding left after the
    re-check is a wait for the approver."""
    code = state.plan_code(run)
    for n in (2, 1):
        text = report(run, n)
        if field(text, "Status") != "complete" or field(text, "Plan code") != code:
            continue
        if verdict_of(text) == "PASS":
            return
        if n == 2:
            msg = "a blocking finding is still open after the re-check"
            raise QaRefused(BLOCKING, msg, 5, DECISION)
        msg = "the plan review failed: fix it, then run `prepare qa --recheck`"
        raise QaRefused(STALE, msg, 4)
    msg = "the plan review has not passed for this plan: run `prepare qa`, `check qa`"
    raise QaRefused(STALE, msg, 4)


# ---------------------------------------------------------------- the live reads
def answered(card: dict) -> bool:
    """A card question line `- <question> | <kind> | <answer>` with a recommended answer."""
    for line in (card.get("open-questions") or "").split("\n"):
        answer = (line.split("|") + ["", "", ""])[2].strip()
        if answer and not answer.startswith("answered") and answer not in NO_ANSWER:
            return True
    return False


def run_reads(run: state.Run, cfg: dict, g: ghmod.Gh) -> list[str]:
    """Write `qa/live/plan/reads.md` (what `data/qa-reads.json` lists): state and assignees
    of each planned story, access of each owner, the state of each pull request a card
    names and the comments of each card with a recommended answer."""
    repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
    people = {p["id"]: p["login"] for p in cfg["people"]}
    stories = json.loads(run.p("plan", "map.json").read_text("utf-8"))["stories"]
    found: dict = {}
    for f in sorted(run.p("cards").glob("*.md")) if run.p("cards").is_dir() else []:
        found.update(cards.parse_cards(f.read_text(encoding="utf-8")))
    keys = sorted(stories, key=links.order_key)
    out, access = ["# Live reads, right before the review", "", "## Issues"], set()
    for key in keys:
        issue = g.issue(*keymod.parse_key(key))
        who = ",".join(sorted(a.get("login", "") for a in issue.get("assignees") or []))
        who = render.untrusted_title(who) or "none"
        out.append(f"- {key}: {issue.get('state')}, assignees {who}")
    out += ["", "## Access of each owner"]
    for key in keys:
        prefix, login = keymod.parse_key(key)[0], people.get(stories[key]["owner"], "")
        if login and (prefix, login) not in access:
            access.add((prefix, login))
            path = f"repos/{repos[prefix]}/collaborators/{login}/permission"
            got = g.api_json_optional(path) or {}
            # a read the signed-in account may not make (it needs admin rights) is not "none": the config value counts
            perm = (
                got.get("permission")
                or got.get("role_name")
                or "unknown (not readable)"
            )
            out.append(f"- {login} on {repos[prefix]}: {render.untrusted_title(perm)}")
    out += ["", "## Pull requests the cards name"]
    seen: set = set()
    for key in sorted(found, key=links.order_key):
        text = "\n".join(str(v) for v in found[key].values())
        named = []
        for m in PR_RX.finditer(text):
            named.append((m.group(1), m.group(2)) if m.group(1) else m.group(3, 4))
        own = repos.get(keymod.parse_key(key)[0], "")
        for m in PR_PROSE.finditer(text):
            named += [(own, n) for n in re.findall(r"\d+", m.group(0))]
        for repo, number in named:
            if repo in repos.values() and (repo, number) not in seen:
                seen.add((repo, number))
                pr = g.api_json_optional(f"repos/{repo}/pulls/{number}") or {}
                now = "merged" if pr.get("merged_at") else pr.get("state", "not-found")
                title = render.untrusted_title(pr.get("title", ""))
                out.append(f"- {repo} PR {number} ({key}): {now}, {title}")
    out += ["", "## Prerequisites a card names that are not in the plan"]
    for key in sorted(found, key=links.order_key):
        for d in re.split(r"[,\s]+", found[key].get("hard-depends-on", "none")):
            if keymod.RE_KEY.fullmatch(d) and d not in stories and d not in seen:
                seen.add(d)
                issue = g.issue(*keymod.parse_key(d))
                out.append(
                    f"- {d} (needed by {key}): {issue.get('state', 'not-found')}"
                )
    out += ["", "## Comments of the cards with a recommended answer"]
    for key in (k for k in keys if k in found and answered(found[k])):
        prefix, number = keymod.parse_key(key)
        text = cards.read_comments(g, repos[prefix], number)
        out += ["", f"### {key}", cards._data("comments", text)]
    path = run.p("qa", "live", "plan", "reads.md")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8")
    return ["qa/live/plan/reads.md"]


# ---------------------------------------------------------------- prepare and check
def prepare(run: state.Run, cfg: dict, g: ghmod.Gh, recheck: bool) -> dict:
    """Round 1 or the re-check: reads, candidate, stub and prompt."""
    if reason := plan_stale(run):
        raise QaRefused("E-ITER-LIVE-STALE", reason, 4)
    n = next_round(run, recheck)
    text = candidate_text(run)
    live_files = run_reads(run, cfg, g)
    report_rel, cand_rel, prompt_rel = rel(n)
    for stale in rel(2) if n == 1 else ():  # a new first round drops an old re-check
        run.p(stale).unlink(missing_ok=True)
    run.p("prompts").mkdir(exist_ok=True)
    run.p(cand_rel).write_text(text, encoding="utf-8")
    stub = (TEMPLATES / "qa-report.md").read_text(encoding="utf-8")
    machine = {
        "m_round": str(n),
        "m_run": run.id,
        "m_plan_code": state.plan_code(run),
        "m_candidate": cand_rel,
        "m_candidate_hash": hashlib.sha256(text.encode("utf-8")).hexdigest(),
    }
    cards.write_stub(run, report_rel, cards._fill_machine(stub, machine))
    bullet = lambda xs: "\n".join(f"  - `{x}`" for x in xs)  # noqa: E731
    checks = (TEMPLATES / "prompts" / "qa-checks" / "plan.txt").read_text("utf-8")
    template = (TEMPLATES / "prompts" / "prompt-qa.md").read_text(encoding="utf-8")
    values = {
        "ROUND": str(n),
        "RUN": run.id,
        "STUB": report_rel,
        "CANDIDATE": cand_rel,
        "LIVE": bullet(live_files),
        "RUN_FILES": bullet(READS["run_files"]),
        "CHECKS": checks.strip(),
    }
    run.p(prompt_rel).write_text(cards.fill_prompt(template, values), encoding="utf-8")
    return {"round": n, "candidate": cand_rel, "worker": f"qa-plan-r{n}"}


def check(run: state.Run, n: int) -> dict:
    """Judge the report of round `n`; only a report that passes has its first line flipped."""
    report_rel, cand_rel, _ = rel(n)
    stub, text, cand = run.p("stubs", report_rel), report(run, n), run.p(cand_rel)
    if text is None or not cand.is_file() or not stub.is_file():
        raise QaRefused(
            "", f"{report_rel} or its candidate is missing: run prepare qa", 1
        )
    cand_text = cand.read_text(encoding="utf-8")
    bad, findings = check_report(text, cand_text)
    if not workers.matches_stub(stub.read_text("utf-8"), text, flipped_ok=True):
        bad.append("the report changed text outside the fill markers")
    if field(text, "Candidate hash") != hashlib.sha256(cand_text.encode()).hexdigest():
        bad.append("the candidate changed after the round was prepared")
    if field(text, "Plan code") != state.plan_code(run):
        bad.append(
            "the plan changed after the round was prepared: run prepare qa again"
        )
    if bad:
        raise QaRefused("", f"{len(bad)} problem(s), first: {bad[0]}", 1)
    if not text.startswith("Status: complete\n"):
        flipped = "Status: complete\n" + text.split("\n", 1)[1]
        run.p(report_rel).write_text(flipped, encoding="utf-8")
    if verdict_of(text) == "PASS":
        state.end_wave(run, 9)
    hard = sum(f["grade"] == "blocking" for f in findings)
    return {"round": n, "verdict": verdict_of(text), "blocking": hard}
