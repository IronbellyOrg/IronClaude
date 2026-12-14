"""The files of one review round (design section 10, REQ 9.3 as changed by DV10), built by `prepare qa`.

A round has one fresh reviewer, so everything the reviewer needs is written first: the live reads of its target
(`data/qa-reads.json`, into `qa/live/<target>/`), the joined candidate it quotes, the stub it fills, the prompt it reads and,
from round 2, the fix map for the ledger. The ledger itself belongs to the shared review engine (`superclaude review merge`
creates it with a cap of 3): this module only reads it, to know the round number and whether the cap is reached. Standard
library only; GitHub is read through `lib/gh.py`, which refuses every write.
"""

from __future__ import annotations

import json
import re

from . import cards, links, live, render, snapshot, state, tables
from . import gh as ghmod
from . import keys as keymod

SKILL_BASE = state.SKILL_BASE
TEMPLATES = SKILL_BASE / "templates"
with open(SKILL_BASE / "data" / "qa-reads.json", encoding="utf-8") as _fh:
    READS = json.load(_fh)
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)

TARGET_WAVE = {"links": 4, "plan": 9}
CAP = 3
PLAN_STALE = "apply-plan.tsv is missing or older than the last build or ruling: run `live`, then `plan-writes`, and prepare the round again"
RECOMMENDED_NOT = ("not-now", "issue-owner-decides", "none")
KEY_RX = re.compile(r"\b[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*\b")
PR_RX = re.compile(
    r"(?<![A-Za-z0-9._/-])([A-Za-z0-9._-]+/[A-Za-z0-9._-]+) PR (\d+)\b|github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)/pull/(\d+)"
)


def _one(text: str) -> str:
    """A reviewer's claim on one neutral line (the reviewer wrote it from GitHub text)."""
    return render.untrusted_title(text, 500)


class QaRefused(Exception):
    """A refusal with the error code (empty for a plain failed check), exit code and (for a wait) the one DECISION NEEDED line."""

    def __init__(self, code: str, message: str, exit_code: int, wait: str = ""):
        self.code, self.message, self.exit_code, self.wait = (
            code,
            message,
            exit_code,
            wait,
        )
        super().__init__(f"{code}: {message}")


# ---------------------------------------------------------------- targets, staleness, the loop
def unbuilt_message(target: str) -> str | None:
    """The not-built line of a target this version does not build; None for a built target (an unknown one is a usage error)."""
    if target in VOCAB["review_targets_unbuilt"]:
        return state.UNBUILT_LINE.format(n=8 if target == "handoffs" else "R")
    return None


def plan_stale(run: state.Run) -> str | None:
    """`apply-plan.tsv` is what the last `plan-writes` wrote from the files it read: missing, a changed map or ruling file, a newer
    live read, or a hand-edited plan file make it stale. The message names the verbs to run."""
    receipt = None
    for r in state.receipts(run):
        if r["verb"] == "plan-writes" and r["status"] == "ok":
            receipt = r
    if receipt is None or not run.p("apply-plan.tsv").is_file():
        return PLAN_STALE
    for rel, sha in receipt["input_hashes"].items():
        if state.sha256_file(run.p(rel)) != sha:
            return PLAN_STALE
    reads = live.reads_in_order(run)
    if not reads or f"live/{reads[-1].name}" not in receipt["input_hashes"]:
        return PLAN_STALE
    if state.sha256_file(run.p("apply-plan.tsv")) != receipt["output_hashes"].get(
        "apply-plan.tsv"
    ):
        return PLAN_STALE
    return None


state.STOP_REASON[9] = (
    plan_stale  # a resumed run that stops at wave 9 for this reason: `NEXT wave=9 reason=<the same message `prepare qa` gives>`
)


def loop_hash(run: state.Run, target: str) -> str:
    """What the target's review loop stands on: the config the target's wave reads and the facts read from GitHub. Rulings and rebuilt
    plan files are not in it, so a fix keeps the ledger; an amended config or a change on GitHub starts a new one."""
    if target == "plan":
        pairs = [("config", state.config_slice(run, state.PLAN_CONFIG_WAVE))]
        names = ["live/plan-facts.tsv", "keys.tsv"]
    else:
        pairs = [("config", state.config_slice(run, TARGET_WAVE[target]))]
        names = ["keys.tsv", "issues.tsv", "parents.tsv", "blocked-by.tsv"]
    pairs += [(n, run.p(n).read_bytes()) for n in names if run.p(n).is_file()]
    return state.hash_pairs(pairs)


def ledger_rel(target: str, h: str) -> str:
    return f"qa/{target}-{h[:12]}.ledger.json"


def read_ledger(run: state.Run, rel: str) -> dict | None:
    p = run.p(rel)
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def blocking_rows(ledger: dict) -> list[dict]:
    return [
        r
        for r in ledger["rows"]
        if r.get("blocking")
        and r.get("status") in ("open", "regressed", "resolved_check")
    ]


def check_cap(target: str, rel: str, ledger: dict | None) -> int:
    """The number of the next round; refuses a fourth with E-ITER-REVIEW-CAP (exit 5, the wait line names the open blocking rows)."""
    rounds = (ledger or {}).get("rounds", [])
    cap = (ledger or {}).get("cap_reviews", CAP)
    last = rounds[-1] if rounds else {}
    if len(rounds) >= cap or last.get("decision") == "ESCALATE":
        open_ids = [r["lid"] for r in blocking_rows(ledger)] if ledger else []
        what = (
            f"with blocking rows still open ({', '.join(open_ids)})"
            if open_ids
            else "with nothing blocking open"
        )
        raise QaRefused(
            "E-ITER-REVIEW-CAP",
            f"the {target} review ledger {rel} holds {len(rounds)} rounds {what}: no further round",
            5,
            f"DECISION NEEDED: the {target} review is at its cap of {cap} rounds {what}. Only the approver can accept a Decision row, "
            f"by `accept-findings {target}:<ledger id>` in the approval line; a Safety or Missing row needs a fix that starts a new loop "
            f"(an amended team file or a change found by `live`).",
        )
    return len(rounds) + 1


# ---------------------------------------------------------------- the candidate, the fix map and the loop record
def candidate_parts(run: state.Run, target: str) -> list[str]:
    """The run files of the joined candidate, in order. Raises QaRefused when a part is missing or a link report is not complete."""
    if target == "plan":
        parts = ["PLAN.md", "apply-plan.tsv"]
        missing = [p for p in parts if not run.p(p).is_file()]
        if missing:
            raise QaRefused(
                "",
                f"{missing[0]} is missing: build the plan record first (build map)",
                1,
            )
        return parts
    reports = (
        sorted(
            f.relative_to(run.path).as_posix()
            for f in run.p("plan", "links").glob("links-*.md")
        )
        if run.p("plan", "links").is_dir()
        else []
    )
    if not reports:
        raise QaRefused(
            "",
            "there are no link reports to review: run pairs first (a run with no pairs has no review)",
            1,
        )
    if any(
        run.p(r).read_text(encoding="utf-8").split("\n", 1)[0] != "Status: complete"
        for r in reports
    ):
        raise QaRefused(
            "", "the link reports are not complete: run check links first", 1
        )
    deps = "plan/link-dependencies.tsv"
    if not run.p(deps).is_file():
        raise QaRefused("", f"{deps} is missing: run apply links first", 1)
    return reports + [deps]


def candidate_text(run: state.Run, parts: list[str]) -> str:
    """Each part under a heading that names its path, so a finding can anchor on a plan line or a table row."""
    return "\n".join(
        f"## {p}\n\n{run.p(p).read_text(encoding='utf-8').rstrip(chr(10))}\n"
        for p in parts
    )


def fix_lines(run: state.Run, target: str, ledger: dict | None) -> list[dict]:
    """One line per open ledger row that a ruling answers (`<target>:<ledger id>` as the ruling's source); the latest ruling wins."""
    from . import rulings

    open_rows = {
        r["lid"]
        for r in (ledger or {}).get("rows", [])
        if r.get("status") in ("open", "regressed")
    }
    named: dict[str, str] = {}
    for r in rulings.read_effective(run):
        for lid in re.findall(
            rf"(?<![A-Za-z0-9]){re.escape(target)}:(L[0-9]+)\b", r["source"]
        ):
            if lid in open_rows:
                named[lid] = r["id"]
    return [
        {"id": lid, "action": "applied", "reason": named[lid]}
        for lid in sorted(named, key=lambda s: int(s[1:]))
    ]


def fixmap_text(
    target: str, n: int, run_id: str, ledger: str, lines: list[dict]
) -> str:
    tpl = (TEMPLATES / "build" / "fixmap.md").read_text(encoding="utf-8")
    body = "\n".join(json.dumps(x, sort_keys=True) for x in lines)
    for k, v in {
        "TARGET": target,
        "ROUND": str(n),
        "RUN": run_id,
        "LEDGER": ledger,
        "LINES": body,
    }.items():
        tpl = tpl.replace("{{%s}}" % k, v)
    if re.search(r"\{\{[A-Z_]+\}\}", tpl):
        raise ValueError("the fix map template still holds a {{NAME}} marker")
    return tpl


def check_ids(target: str) -> list[tuple[str, str]]:
    """(id, text) of every line of the target's check list."""
    out = []
    for line in (
        (TEMPLATES / "prompts" / "qa-checks" / f"{target}.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    ):
        m = re.match(rf"^(Q-{target}-\d+): (.+)$", line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def stub_text(
    run_id: str,
    target: str,
    n: int,
    candidate: str,
    cand_hash: str,
    plan_hash: str,
    ledger: str,
) -> str:
    """The reviewer's stub: the `m_` names filled, one check row per check line, the judgment markers left."""
    tpl = (TEMPLATES / "qa-report.md").read_text(encoding="utf-8")
    begin, end = "<!-- checks-begin -->\n", "<!-- checks-end -->\n"
    head, rest = tpl.split(begin, 1)
    block, tail = rest.split(end, 1)
    machine = {
        "m_target": target,
        "m_round": str(n),
        "m_run": run_id,
        "m_candidate": candidate,
        "m_candidate_hash": cand_hash,
        "m_plan_hash": plan_hash,
        "m_ledger": ledger,
    }
    rows = "".join(
        cards._fill_machine(block, {"m_check": cid}) for cid, _ in check_ids(target)
    )
    return (
        cards._fill_machine(head, machine)
        + begin
        + rows
        + end
        + cards._fill_machine(tail, machine)
    )


def prior_text(ledger: dict | None) -> str:
    rows = (ledger or {}).get("rows", [])
    if not rows:
        return "This is the first round: there are no earlier rows, and you write no `prior` line."
    lines = [
        'Write one `prior` line per row below, as `{"prior": "<row id>", "status": "resolved"}` (`resolved`, `open` or `regressed`):',
        "",
    ]
    for r in rows:
        flag = "blocking" if r.get("blocking") else "not blocking"
        lines.append(
            f"- {r['lid']} ({r.get('status')}, {flag}, {r.get('category')}): {_one(r.get('claim', ''))}"
        )
    return "\n".join(lines)


def prompt_text(
    run_id: str,
    target: str,
    n: int,
    stub: str,
    candidate: str,
    live_files: list[str],
    run_files: list[str],
    ledger: dict | None,
) -> str:
    tpl = (TEMPLATES / "prompts" / "prompt-qa.md").read_text(encoding="utf-8")
    checks = "\n".join(f"- {cid}: {text}" for cid, text in check_ids(target))
    return cards.fill_prompt(
        tpl,
        {
            "TARGET": target,
            "ROUND": str(n),
            "RUN": run_id,
            "STUB": stub,
            "CANDIDATE": candidate,
            "LIVE": "\n".join(f"  - `{f}`" for f in live_files) or "  - none",
            "RUN_FILES": "\n".join(f"  - `{f}`" for f in run_files) or "  - none",
            "CHECKS": checks,
            "PRIORS": prior_text(ledger),
        },
    )


def run_file_list(run: state.Run, target: str) -> list[str]:
    """The run files the target's checks read (`run_files` of data/qa-reads.json), the ones that exist, in order."""
    out: list[str] = []
    for pat in READS["targets"][target]["run_files"]:
        out += sorted(
            f.relative_to(run.path).as_posix()
            for f in run.path.glob(pat)
            if f.is_file()
        )
    return list(dict.fromkeys(out))


# ---------------------------------------------------------------- the live reads (qa/live/<target>/)
def _cards_by_key(run: state.Run) -> dict:
    out: dict = {}
    for f in (
        sorted(run.p("cards").glob("batch-*.md")) if run.p("cards").is_dir() else []
    ):
        out.update(cards.parse_cards(f.read_text(encoding="utf-8")))
    return out


def has_recommended_answer(card: dict) -> bool:
    """A card question line is `- <question> | <kind> | <answer>`; an answer that is not one of the closed words or `answered ...` is a recommendation."""
    for line in (card.get("open-questions") or "").split("\n"):
        parts = [p.strip() for p in line.strip().lstrip("-").strip().split("|")]
        if (
            len(parts) >= 3
            and parts[2]
            and parts[2] not in RECOMMENDED_NOT
            and not parts[2].startswith("answered")
        ):
            return True
    return False


def pr_refs(text: str, repos: set) -> list[tuple[str, int]]:
    """Every pull request a text names as `<repository> PR <number>` or by its URL, in configured repositories, in order of first mention."""
    found: list[tuple[str, int]] = []
    for m in PR_RX.finditer(text):
        repo, number = (
            (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        )
        if repo in repos and (repo, int(number)) not in found:
            found.append((repo, int(number)))
    return found


class _Reads:
    """What one round's reads share: the run, the config, the GitHub reader and the rows the readers fill."""

    def __init__(self, run: state.Run, cfg: dict, g: ghmod.Gh, target: str):
        self.run, self.cfg, self.g, self.target = run, cfg, g, target
        self.repos = {r["key"]: r["repo"] for r in cfg["repositories"]}
        self.repo_keys = {r["repo"].lower(): r["key"] for r in cfg["repositories"]}
        self.folder = run.p("qa", "live", target)
        self.issue_rows: dict[str, dict] = {}
        self.files: list[str] = []
        self.keys: list[str] = []
        self.answer_keys: list[str] = []
        self.owners: dict[str, str] = {}
        self.cards: dict = {}

    def rel(self, name: str) -> str:
        return f"qa/live/{self.target}/{name}"

    def issue(self, key: str) -> dict:
        prefix, number = keymod.parse_key(key)
        return self.g.issue(prefix, number)

    def row(self, key: str) -> dict:
        return self.issue_rows.setdefault(
            key,
            {
                "key": key,
                "state": "open",
                "assignees": "",
                "blocked_by": "",
                "parent": "",
            },
        )

    def write_table(self, name: str, rows: list[dict], schema: str) -> None:
        tables.write(self.folder / name, rows, schema)
        self.files.append(self.rel(name))


def _issue_state(r: _Reads) -> None:
    for key in r.keys:
        payload = r.issue(key)
        row = r.row(key)
        row["state"] = "closed" if payload.get("state") == "closed" else "open"
        row["assignees"] = ",".join(
            sorted(
                render.untrusted_title(a.get("login", ""))
                for a in payload.get("assignees") or []
            )
        )
        row["_payload"] = payload


def _issue_assignees(r: _Reads) -> None:
    """The assignees are read with the state (one issue read answers both); nothing more to read."""
    for key in r.keys:
        r.row(key)


def _blocked_by(r: _Reads) -> None:
    for key in r.keys:
        prefix, number = keymod.parse_key(key)
        got = snapshot.read_blocked_by(r.g, r.repos[prefix], number)
        if got is None:
            r.row(key)["blocked_by"] = "unknown"
            continue
        names = []
        for blk in got:
            brepo = snapshot.blocker_repo(
                blk, r.repos[prefix]
            )  # the REST list names the repository by `repository_url` only
            names.append(
                keymod.format_key(r.repo_keys[brepo], int(blk["number"]))
                if brepo in r.repo_keys
                else render.untrusted_title(f"{brepo}#{blk['number']}")
            )
        if not all(
            keymod.RE_EXTERNAL.fullmatch(n) or KEY_RX.fullmatch(n) for n in names
        ):  # a repository name that is not an owner/name pair cannot be named: unknown, never no blocker
            r.row(key)["blocked_by"] = "unknown"
            continue
        r.row(key)["blocked_by"] = ",".join(
            sorted(names, key=keymod.sort_key)
        )  # display keys first, then external ones (`<owner>/<name>#<number>`)


def _parent(r: _Reads) -> None:
    for key in r.keys:
        payload = r.issue_rows.get(key, {}).get("_payload") or r.issue(key)
        r.row(key)["parent"] = snapshot.parent_key(payload, r.repo_keys)


def _comments(r: _Reads) -> None:
    for key in r.answer_keys:
        prefix, number = keymod.parse_key(key)
        text = cards.read_comments(r.g, r.repos[prefix], number)
        name = f"comments-{key}.md"
        r.folder.mkdir(parents=True, exist_ok=True)
        (r.folder / name).write_text(
            f"# Comments of {key}, read right before the round\n\n{cards._data('comments', text)}\n",
            encoding="utf-8",
        )
        r.files.append(r.rel(name))


def _access(r: _Reads) -> None:
    people = {p["id"]: p["login"] for p in r.cfg["people"]}
    seen: dict = {}
    rows = []
    for key in r.keys:
        prefix = keymod.parse_key(key)[0]
        login = people.get(r.owners.get(key, ""), "")
        if not login:
            continue
        if (prefix, login) not in seen:
            got = (
                r.g.api_json_optional(
                    f"repos/{r.repos[prefix]}/collaborators/{login}/permission"
                )
                or {}
            )
            seen[(prefix, login)] = str(
                got.get("permission") or got.get("role_name") or "none"
            )
        rows.append(
            {
                "key": key,
                "repo": r.repos[prefix],
                "login": login,
                "permission": seen[(prefix, login)],
            }
        )
    r.write_table("access.tsv", rows, "qa-access.tsv")


def _pulls(r: _Reads) -> None:
    rows, seen = [], set()
    for key, card in sorted(r.cards.items(), key=lambda kv: links.order_key(kv[0])):
        for repo, number in pr_refs(
            "\n".join(str(v) for v in card.values()), set(r.repos.values())
        ):
            if (repo, number) in seen:
                continue
            seen.add((repo, number))
            got = r.g.api_json_optional(f"repos/{repo}/pulls/{number}")
            state_ = (
                "not-found"
                if got is None
                else (
                    "merged"
                    if got.get("merged_at") or got.get("merged")
                    else str(got.get("state") or "open")
                )
            )
            rows.append(
                {
                    "pr": f"{repo} PR {number}",
                    "repo": repo,
                    "number": str(number),
                    "state": state_,
                    "title": render.untrusted_title((got or {}).get("title", "")),
                    "named_by": key,
                }
            )
    r.write_table("pulls.tsv", rows, "qa-pulls.tsv")


READERS = {
    "issue-state-and-assignees-of-every-planned-key": _issue_state,
    "comments-of-every-card-with-a-recommended-answer": _comments,
    "access-of-each-planned-owner": _access,
    "every-pull-request-a-card-names": _pulls,
    "issue-state-of-every-key-a-link-report-names": _issue_state,
    "issue-assignees-of-every-key-a-link-report-names": _issue_assignees,
    "blocked-by-links-of-every-key-a-link-report-names": _blocked_by,
    "parent-links-of-every-key-a-link-report-names": _parent,
    "comments-of-every-issue-whose-link-report-carries-a-recommended-answer": _comments,
}


def link_report_facts(run: state.Run) -> tuple[list[str], list[str]]:
    """(every key a link report names, the keys of the pairs whose report carries a recommended answer)."""
    named: set = set()
    answered: set = set()
    for f in sorted(run.p("plan", "links").glob("links-*.md")):
        issues, pairs = links.parse_report(f.read_text(encoding="utf-8"))
        named |= set(issues)
        for pair in pairs.values():
            keys = set(KEY_RX.findall(pair.get("Issues", "")))
            named |= keys
            if pair.get("recommended-answer", "none").strip() not in ("", "none"):
                answered |= keys
    return sorted(named, key=links.order_key), sorted(answered, key=links.order_key)


def run_reads(run: state.Run, cfg: dict, g: ghmod.Gh, target: str) -> list[str]:
    """Write the target's reads into `qa/live/<target>/`; returns the run-relative files this round wrote. The skill deletes nothing in a
    run folder (design section 11): a file of an earlier round stays, is overwritten when this round writes it again, and is never
    listed to a reviewer unless this round wrote it."""
    r = _Reads(run, cfg, g, target)
    r.folder.mkdir(parents=True, exist_ok=True)
    r.cards = _cards_by_key(run)
    if target == "plan":
        data = json.loads(run.p("plan", "map.json").read_text(encoding="utf-8"))[
            "stories"
        ]
        r.keys = sorted(data, key=links.order_key)
        r.owners = {k: s["owner"] for k, s in data.items()}
        r.answer_keys = sorted(
            (k for k, c in r.cards.items() if has_recommended_answer(c)),
            key=links.order_key,
        )
    else:
        r.keys, r.answer_keys = link_report_facts(run)
        r.owners = {}
    for slug in READS["targets"][target]["live_reads"]:
        READERS[slug](r)
    if r.issue_rows:
        rows = [
            {k: v for k, v in row.items() if not k.startswith("_")}
            for _, row in sorted(
                r.issue_rows.items(), key=lambda kv: links.order_key(kv[0])
            )
        ]
        r.write_table("issues.tsv", rows, "qa-issues.tsv")
    return sorted(set(r.files))
