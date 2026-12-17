"""The data of the replay (test_replay_fixture.py): an invented team and iteration with the shape of the published Iteration 4 (design section 7.3), and
the answers the four worker jobs give for it.

Nothing here is recorded text: `fixtures/recorded/iteration4-shape.json` holds only the shape (theme names, counts, owners) and its provenance line;
every issue title, body and login is generated below, from the issue number alone, so a rerun gives the same files byte for byte.
"""

import json
import re
from pathlib import Path

from .snapworld import issue, item

SHAPE = json.loads(
    (
        Path(__file__).parent / "fixtures" / "recorded" / "iteration4-shape.json"
    ).read_text(encoding="utf-8")
)
REPO = "sample-org/web"
ITERATION = "Iteration 4"
LOGIN = {p["id"]: p["login"] for p in SHAPE["people"]}
CONSONANTS, VOWELS = "bdfgklmnprstvz", "aeiou"
SYLLABLES = [c + v for c in CONSONANTS for v in VOWELS]
KINDS = ["enhancement", "bug-fix", "chore"]
SIZES = ["S", "M", "S", "XS"]


def stories() -> list[dict]:
    """Every story, numbered from 1 in the order of the shape: key, number, theme, feature id, feature name, owner id."""
    out, n = [], 0
    for feature in SHAPE["features"]:
        for theme in feature["themes"]:
            for _ in range(theme["stories"]):
                n += 1
                out.append(
                    {
                        "n": n,
                        "key": f"WEB-{n}",
                        "theme": theme["name"],
                        "feature": feature["id"],
                        "owner": theme["owner"],
                    }
                )
    return out


def word(m: int) -> str:
    """A distinct invented word per number (two or three syllables), so no two titles share a meaningful word."""
    base = len(SYLLABLES)
    m += base
    parts = []
    while m:
        parts.append(SYLLABLES[m % base])
        m //= base
    return "".join(parts)


def title(n: int) -> str:
    return " ".join(word(n * 3 + k) for k in range(3))


def related() -> tuple:
    return tuple(SHAPE["related_pair"])


def team_edit(raw: dict) -> None:
    """The sample team file turned into this team: three people, the five features with their themes, one approver who is the writer."""
    raw["people"] = [
        {
            "id": p["id"],
            "name": p["name"],
            "login": p["login"],
            "role": p["role"],
            "status": "active",
            "access": {"WEB": "write", "DOCS": "none"},
            "capabilities": [],
            "launch": "watcher",
        }
        for p in SHAPE["people"]
    ]
    raw["writer"] = "ceri"
    raw["capability_tags"] = []
    raw["areas"] = []
    raw["light_profile"] = {
        "sizes": ["XS", "S"],
        "max_share_percent": 100,
        "max_stories": 999,
        "exclude": [],
    }
    raw["features"] = [
        {
            "id": f["id"],
            "name": f["name"],
            "meaning": f["meaning"],
            "themes": [t["name"] for t in f["themes"]],
        }
        for f in SHAPE["features"]
    ]


def issue_payloads() -> list:
    out = []
    for s in stories():
        body = f"Invented body of story {s['n']}."
        if s["n"] == related()[0]:
            body += f" It relates to #{related()[1]}."
        p = issue(s["n"], [LOGIN[s["owner"]]], title=title(s["n"]))
        p["body"] = body
        p["issue_field_values"] = []
        out.append(p)
    return out


def board_items() -> list:
    return [item(s["n"], REPO, ITERATION) for s in stories()]


# ---------------------------------------------------------------- the card job
def card_values(s: dict) -> dict:
    n = s["n"]
    return {
        "review-check": "confirmed",
        "theme": s["theme"],
        "kind": KINDS[n % 3],
        "still-relevant": "yes",
        "size": SIZES[n % 4],
        "architecture-change": "none",
        "hard-depends-on": "none",
        "blocks": "none",
        "soft-related": "none",
        "overlap-candidates": "none",
        "gate": "none",
        "priority-proposal": "Medium",
        "priority-change": "same",
        "priority-evidence": "no change seen",
        "iteration-fit": "ready",
        "fit-reason": "small and clear",
        "evidence-read": "the issue body",
        "unverified": "none",
        "area": "none",
        "needs": "none",
        "open-questions": "none",
    }


def fill_cards(text: str) -> str:
    """What a card worker does to its stub: every judgment marker of every block replaced."""
    by_key = {s["key"]: s for s in stories()}
    out = []
    for block in re.split(r"(?m)^(?=## )", text):
        head = re.match(r"## (\S+)", block)
        if head and head.group(1) in by_key:
            for name, value in card_values(by_key[head.group(1)]).items():
                block = block.replace("{{RF_PLACEHOLDER:%s}}" % name, value)
        out.append(block)
    return "".join(out)


# ---------------------------------------------------------------- the merge job
def buckets() -> tuple:
    """(the themes text, the dependencies text) of the merge worker: every theme with its feature and its stories in order."""
    by_theme: dict = {}
    for s in stories():
        by_theme.setdefault((s["theme"], s["feature"]), []).append(s["key"])
    lines = []
    for (theme, feature), keys in by_theme.items():
        lines += [
            f"### Theme: {theme}",
            f"feature: {feature}",
            "feature_reason: listed",
        ]
        lines += [
            f"- {k} | {i} | in the theme by its card" for i, k in enumerate(keys, 1)
        ]
    return "\n".join(lines) + "\n", "none\n"


def fill_buckets(text: str) -> str:
    themes, deps = buckets()
    return text.replace("{{RF_PLACEHOLDER:themes}}", themes.rstrip("\n")).replace(
        "{{RF_PLACEHOLDER:dependencies}}", deps.rstrip("\n")
    )


# ---------------------------------------------------------------- the links job
def fill_links(text: str) -> str:
    """One touches line per issue, and the one candidate pair judged related."""
    answers = {
        "touches": "unknown",
        "type": "related",
        "evidence": "the body of one story names the other",
        "adjustment": "none",
        "recommended-answer": "none",
    }
    for name, value in answers.items():
        text = text.replace("{{RF_PLACEHOLDER:%s}}" % name, value)
    return text


# ---------------------------------------------------------------- the review job
def fill_review(
    text: str,
    checked: str = "Read the candidate and the live files and recounted what each check names.",
) -> str:
    """A reviewer that finds nothing: it says what it checked, answers each check row and leaves the findings block empty."""
    text = text.replace("{{RF_PLACEHOLDER:checked}}", checked)
    text = re.sub(
        r"\{\{RF_PLACEHOLDER:result\}\}",
        "recounted from the run files, no difference",
        text,
    )
    return text.replace("{{RF_PLACEHOLDER:findings}}", "")
