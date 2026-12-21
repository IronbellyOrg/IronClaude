"""Quantitative layer (scoring-protocol A.1), deterministic; run: uv run python -I quant.py"""
import json
import re

D = "/home/coder/workspaces/worktrees/IronClaude/issue-1452/.dev/tasks/to-do/TASK-WF-remediationSourc-20261218-202752/artifacts/reflect-pre/adversarial/adversarial/"
TEXT = {n: open(D + "variant-%d-original.md" % n, encoding="utf-8").read() for n in (1, 2)}

# Source requirement set = the distinct valid review points that survived the debate (diff points C-001..C-008 less the pure-note split)
POINTS = {
    "P1 no recount of the diff after Task 5": {1, 2},
    "P2 no step carries out the split": {2},
    "P3 new tests run by id only in Task 4": {2},
    "P4 Task 4 integration test cannot use the sweep fixtures from tests/asks": {2},
    "P5 key helper signature against Task 5 dict views": {2},
    "P6 limits M18 and M21 missing from the pull request description duties": {2},
    "P7 test descriptions omit the refusal record and the payload dictionary shape": {2},
}
RC = {n: sum(1 for v in POINTS.values() if n in v) / len(POINTS) for n in (1, 2)}

# IC: contradictions inside one variant / claims (claim = one finding claim); none found by the orchestrator in either card
claims = {n: len(re.findall(r"^\s+claim:", TEXT[n], re.M)) for n in (1, 2)}
contradictions = {1: 0, 2: 0}
IC = {n: 1 - contradictions[n] / claims[n] for n in (1, 2)}

# SR: concrete indicators (file names with extension, line numbers, digits) vs vague words, over claim and consequence text
VAGUE = re.compile(r"\b(appropriate|as needed|properly|adequate|should consider|might|various|etc|best practices)\b", re.I)
CONCRETE = re.compile(r"\b[\w./-]+\.(?:py|md|yaml|json)\b|:\d+|\b\d+\b|`[^`]+`")
SR = {}
for n in (1, 2):
    body = " ".join(re.findall(r"^\s+(?:claim|consequence):\s*(.*(?:\n\s{6,}.*)*)", TEXT[n], re.M))
    c, v = len(CONCRETE.findall(body)), len(VAGUE.findall(body))
    SR[n] = c / (c + v) if c + v else 0.0

# DC: internal references (finding ids named inside a card) that resolve inside the same card
DC = {}
for n in (1, 2):
    ids = set(re.findall(r"^  - id: (F\d+)", TEXT[n], re.M))
    refs = [r for r in re.findall(r"\bbecomes (F\d+)\b|\b(?:see|per) (F\d+)\b", TEXT[n]) for r in r if r]
    DC[n] = (sum(1 for r in refs if r in ids) / len(refs)) if refs else 1.0

# SC: top-level keys of the card (its sections) / max
keys = {n: len(re.findall(r"^[a-z_]+:", TEXT[n], re.M)) for n in (1, 2)}
SC = {n: keys[n] / max(keys.values()) for n in (1, 2)}

out = {}
for n in (1, 2):
    q = RC[n] * 0.30 + IC[n] * 0.25 + SR[n] * 0.15 + DC[n] * 0.15 + SC[n] * 0.15
    out[n] = {"RC": round(RC[n], 4), "IC": round(IC[n], 4), "SR": round(SR[n], 4), "DC": round(DC[n], 4), "SC": round(SC[n], 4), "quant_score": round(q, 6),
              "claims": claims[n], "top_level_keys": keys[n]}
json.dump(out, open(D + "quant-scores.json", "w"), indent=1)
print(json.dumps(out, indent=1))
