"""The live reads right before the plan review (read calls only): `data/qa-reads.json` lists them."""

from __future__ import annotations

import json
import re

from . import cards, links, render, state
from . import gh as ghmod
from . import keys as keymod

NO_ANSWER = ("not-now", "issue-owner-decides", "none")
PR_RX = re.compile(
    r"(?<![A-Za-z0-9._/-])([A-Za-z0-9._-]+/[A-Za-z0-9._-]+) PR (\d+)\b"
    r"|github\.com/([A-Za-z0-9._-]+/[A-Za-z0-9._-]+)/pull/(\d+)"
)
# A card names a pull request of its own repository in prose: "pull request 622", "pull requests 593 and 604", "PR 12, 14".
PR_PROSE = re.compile(
    r"(?i)\b(?:pull requests?|PRs?)\s+#?\d+(?:\s*(?:,|and|or)\s*#?\d+)*"
)


def answered(card: dict) -> bool:
    """A card question line `- <question> | <kind> | <answer>` with a recommended answer."""
    for line in (card.get("open-questions") or "").split("\n"):
        answer = (line.split("|") + ["", "", ""])[2].strip()
        if answer and not answer.startswith("answered") and answer not in NO_ANSWER:
            return True
    return False


def _prerequisite(g: ghmod.Gh, prefix: str, number: int) -> dict:
    """The issue a card names, or {} when GitHub does not hold it: 404 (none) or 410 (deleted)."""
    try:
        return g.api_json_optional(f"repos/{g.repos[prefix]}/issues/{number}") or {}
    except ghmod.GhError as exc:
        if "HTTP 410" not in exc.message:
            raise
        return {}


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
                issue = _prerequisite(g, *keymod.parse_key(d))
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
