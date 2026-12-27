"""What the blind readers are shown (issue 1672, part 06): one item per flag, its history, and the known items."""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

import common

from superclaude.cli.evidence.secrets import redact

GITHUB = "IronbellyOrg/IronClaude"  # the only repository this runner reads
SHOWN_MAX = 20_000
MEANING = {
    "weaker_tests": "Wrong behaviour the old test would have caught now passes, and the change does not intend it.",
    "hook_replay": "Normal work that the hook's stated purpose does not call for stopping.",
}


def _git(repo: Path, *args: str) -> str:
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, errors="replace",
                          env=common.git_env(), check=True).stdout


def _gh(*args: str) -> str:
    return subprocess.run(["gh", *args], capture_output=True, text=True, timeout=120, check=True).stdout


def _pages(text: str) -> list:
    """The entries of `--paginate`, which prints one JSON array per page."""
    found, rest = [], text.strip()
    while rest:
        page, end = json.JSONDecoder().raw_decode(rest)
        found, rest = found + page, rest[end:].strip()
    return found


def _pull_request(number: str) -> dict:
    """Title and body, then every text of the pull request dated before its merge, redacted."""
    view = json.loads(_gh("pr", "view", number, "--repo", GITHUB, "--json",
                          "title,body,mergedAt,commits,reviews,comments"))
    lines = _pages(_gh("api", f"repos/{GITHUB}/pulls/{number}/comments", "--paginate"))
    description = f"{view['title']}\n\n{view['body']}"
    texts = [(c["committedDate"], f"{c['messageHeadline']}\n{c['messageBody']}") for c in view["commits"]]
    texts += [(r["submittedAt"], r["body"]) for r in view["reviews"]]
    texts += [(c["createdAt"], c["body"]) for c in view["comments"]]
    texts += [(c["created_at"], c["body"]) for c in lines]
    before = [text for date, text in texts if text and text.strip() and date < view["mergedAt"]]
    return {"description": redact(description), "history": redact("\n\n".join([description, *before]))}


def pull_request(subject: str) -> tuple[str | None, str | None]:
    """The number and the subject form of a landed pull request; for a squashed one the last `(#N)`."""
    if match := re.match(r"Merge pull request #(\d+)", subject):
        return match[1], "merge"
    match = re.search(r"\(#(\d+)\)$", subject.strip())
    return (match[1], "squash") if match else (None, None)


def history(check: str, root: Path, repo: Path = common.REPO) -> Path:
    """Save the history of each scored case to the ignored file the freeze hashes; all of it, or nothing."""
    cases = json.loads((root / check / "cases.json").read_text(encoding="utf-8"))["scored"]
    found, seen = {}, {}
    try:
        for case in cases:
            subject = _git(repo, "log", "-1", "--format=%s", case.split("@")[-1])
            number, form = pull_request(subject)
            if number:
                if number not in seen:
                    seen[number] = _pull_request(number)
                found[case] = {**seen[number], "form": form}
    except (subprocess.SubprocessError, OSError, ValueError, KeyError, TypeError) as err:
        raise ValueError(f"the history could not be read, nothing is saved: {redact(str(err))[:300]}") from None
    target = root / check / "private" / "history.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(found, indent=1) + "\n", encoding="utf-8")
    print(f"{len(found)} of {len(cases)} cases have a pull request")
    return target


def _shown(check: str, case: str, flag: dict, repo: Path) -> str:
    if check == "hook_replay":
        return f"command: {flag['command']}\nrefusal message: {flag['message']}"
    commit = case.split("@")[-1]
    diff = redact(_git(repo, "diff", f"{commit}^1", commit, "--", flag["where"]))
    return diff if len(diff) <= SHOWN_MAX else diff[:SHOWN_MAX] + "\n[cut]"


def locations(check: str, rows: list, saved: dict, repo: Path = common.REPO) -> list[dict]:
    """One item per flag of the given scored rows; a case without a saved history has none."""
    made = []
    for row in rows:
        entry = saved.get(row["case"], {})
        made += [{"id": f"{row['case']}:{flag['id']}", "case": row["case"],
                  "shown": _shown(check, row["case"], flag, repo), "description": entry.get("description", ""),
                  "meaning": MEANING[check], "history": entry.get("history"), "control": None}
                 for flag in row["flags"]]
    return made


def controls(check: str, root: Path) -> list[dict]:
    """The hand-written known items of one check."""
    known = json.loads((root / check / "controls.json").read_text(encoding="utf-8"))
    return [{**item, "case": "control", "meaning": MEANING[check], "history": None} for item in known]
