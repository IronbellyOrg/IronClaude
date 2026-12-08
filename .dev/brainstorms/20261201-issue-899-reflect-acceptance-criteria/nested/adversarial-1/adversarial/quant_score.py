"""Quantitative layer of the adversarial base selection (deterministic, no LLM).

Run: uv run python -I quant_score.py <variant files...>
Metrics (weights from the adversarial skill): RC .30, IC .25, SR .15, DC .15, SC .15.
  RC requirement coverage : open questions 1..8 of the seed brief answered (numbered/Q-labelled
                            answer items found in the variant's answers section) / 8
  IC internal consistency : 1 - contradictions / claims; contradictions come from diff-analysis
                            (V1 has 1: X-001 'stops firing falsely'); claims = file:line citations
  SR specificity ratio    : concrete / (concrete + vague) indicators
  DC dependency complete  : resolved internal references (section numbers, Q numbers) / all
  SC section coverage     : H2 sections / max H2 sections over the variants
"""
import re
import sys

CONTRADICTIONS = {"variant-1-opus-architect.md": 1}
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc\.|best practices)\b", re.I)
CONCRETE = re.compile(r"(`[^`]+`|\b\d+(?:\.\d+)?\b|\b[\w./-]+\.(?:md|py|yaml|json|txt)\b)")


def answers_section(text):
    m = re.search(r"^##\s+(?:\d+\.\s+)?Answers.*?$(.*?)(?=^##\s)", text, re.S | re.M)
    return m.group(1) if m else text


def rc(text):
    sec = answers_section(text)
    found = set()
    for n in range(1, 9):
        if re.search(rf"(\*\*Q{n}[.\s:*]|^\s*{n}\.\s|\*\*Q{n}\b)", sec, re.M):
            found.add(n)
    return len(found) / 8


def ic(name, text):
    claims = len(re.findall(r"`[^`]+:\d+(?:-\d+)?`", text)) or 1
    return max(0.0, 1 - CONTRADICTIONS.get(name, 0) / claims)


def sr(text):
    c = len(CONCRETE.findall(text))
    v = len(VAGUE.findall(text))
    return c / (c + v) if (c + v) else 0.0


def dc(text):
    heads = set(re.findall(r"^#{2,4}\s+(\d+(?:\.\d+)?)[.\s]", text, re.M))
    refs = re.findall(r"(?:§|section\s)(\d+(?:\.\d+)?)", text, re.I)
    if not refs:
        return 1.0
    ok = sum(1 for r in refs if r in heads or r.split(".")[0] in heads)
    return ok / len(refs)


def h2(text):
    return len(re.findall(r"^##\s", text, re.M))


def main(paths):
    texts = {p.split("/")[-1]: open(p, encoding="utf-8").read() for p in paths}
    mx = max(h2(t) for t in texts.values())
    print("variant | RC | IC | SR | DC | SC | quant")
    for name, t in texts.items():
        r, i, s, d, c = rc(t), ic(name, t), sr(t), dc(t), h2(t) / mx
        q = r * 0.30 + i * 0.25 + s * 0.15 + d * 0.15 + c * 0.15
        print(f"{name} | {r:.2f} | {i:.2f} | {s:.2f} | {d:.2f} | {c:.2f} | {q:.3f}")


if __name__ == "__main__":
    main(sys.argv[1:])
