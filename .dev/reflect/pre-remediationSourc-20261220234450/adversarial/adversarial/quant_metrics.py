"""Step 3 quantitative layer (deterministic, no LLM). Heuristics are fixed here so a rerun gives identical numbers.

RC: the source requirements are the eight acceptance bullets of source.md lines 26-33. A card matches a bullet when it cites
    a source.md line range covering that bullet's line, or contains 3+ consecutive words of the bullet text (case-folded).
IC: 1 - (intra-variant contradictions listed in diff-analysis.md / scorable claims); claims = findings in the card.
SR: concrete sentences (digit, path or backticked identifier) / (concrete + vague) over the card text; headings, tables, fences excluded.
DC: references F<n> inside the card text that resolve to a defined finding id / all such references.
SC: H2 headings in the card / max over the variants.
"""
import json
import pathlib
import re

import yaml

ROOT = pathlib.Path("/home/coder/workspaces/worktrees/IronClaude/issue-1153")
ADV = ROOT / ".dev/reflect/pre-remediationSourc-20261220234450/adversarial/adversarial"
SPEC = ROOT / ".dev/tasks/to-do/TASK-WF-remediationSourc-20261220-234135/source.md"
spec_lines = SPEC.read_text().splitlines()
bullets = {ln: spec_lines[ln - 1].lstrip("- ").strip() for ln in range(26, 34)}
CONTRADICTIONS = {1: 0, 2: 1}  # X-002 is listed against variant 2
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices?)\b", re.I)


def words(s):
    return re.findall(r"[a-z0-9_]+", s.casefold())


def has_3gram(text_words, bullet_words):
    grams = {tuple(text_words[i:i + 3]) for i in range(len(text_words) - 2)}
    return any(tuple(bullet_words[i:i + 3]) in grams for i in range(len(bullet_words) - 2))


out = {}
mx_sections = 0
cards = {}
for n in (1, 2):
    card = yaml.safe_load((ADV / f"variant-{n}-original.md").read_text())
    md = card["card_markdown"]
    cards[n] = (card, md)
    mx_sections = max(mx_sections, len(re.findall(r"^## ", md, re.M)))

for n, (card, md) in cards.items():
    tw = words(md)
    covered = set()
    for f in card["findings"]:
        for c in f.get("citations", []):
            if c["path"].endswith("source.md"):
                covered.update(range(c["line_start"], c["line_end"] + 1))
    for m in re.finditer(r"source\.md`?:(\d+)(?:-(\d+))?", md):
        a = int(m.group(1)); b = int(m.group(2) or a)
        covered.update(range(a, b + 1))
    matched = [ln for ln, text in bullets.items() if ln in covered or has_3gram(tw, words(text))]
    rc = len(matched) / len(bullets)
    claims = len(card["findings"])
    ic = 1 - CONTRADICTIONS[n] / claims
    prose = []
    in_fence = False
    for line in md.splitlines():
        if line.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence or line.startswith("#") or line.startswith("|"):
            continue
        prose.extend(s for s in re.split(r"(?<=[.!?])\s+", line) if s.strip())
    concrete = sum(1 for s in prose if re.search(r"\d|/|`", s))
    vague = sum(1 for s in prose if VAGUE.search(s))
    sr = concrete / (concrete + vague) if concrete + vague else 0.0
    refs = re.findall(r"\bF(\d)\b", md)
    defined = set(re.findall(r"\*\*F(\d)\b", md)) | set(re.findall(r'"id":"F(\d)"', md))
    dc = (sum(1 for r in refs if r in defined) / len(refs)) if refs else 1.0
    sc = len(re.findall(r"^## ", md, re.M)) / mx_sections
    q = rc * 0.30 + ic * 0.25 + sr * 0.15 + dc * 0.15 + sc * 0.15
    out[f"variant-{n}"] = {"RC": round(rc, 4), "IC": round(ic, 4), "SR": round(sr, 4), "DC": round(dc, 4), "SC": round(sc, 4),
                          "quant_score": round(q, 6), "matched_bullet_lines": matched, "claims": claims, "concrete": concrete, "vague": vague,
                          "refs": len(refs)}
(ADV / "quant-metrics.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
