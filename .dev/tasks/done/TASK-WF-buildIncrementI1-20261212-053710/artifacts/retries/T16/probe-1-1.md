4d5c2642de3fa9addaa68b825ac77e5a214ffe07
## review r1-1 (A1): blocking family rule7-active-login (F1.1)
defect form: rule 7 tests a login against every configured person, not against the active ones, so a story held by a left person plus an outsider stays in
command: grep -rn -E 'held-outside-team|picked-up|team = ' src/superclaude/skills/sc-iteration-plan-protocol/scripts
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:473:    return Result("ok", 0, {"count": len(rows), "picked_up": sum(r["picked_up"] == "picked-up" for r in rows)}, outputs=["ongoing.tsv"])
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:274:    `picked-up` or `none`, and the evidence. Branch names are read only for a repository that has a pattern."""
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/snapshot.py:294:                         "branches": ",".join(hit), "picked_up": "picked-up" if evidence else "none", "evidence": "+".join(evidence)})
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:69:    if ongoing and ongoing["picked_up"] == "picked-up":
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:129:    if og and og["picked_up"] == "picked-up":                                       # 7
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:131:        team = {p["login"].lower() for p in inp.cfg["people"]}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:133:            return "out", "held-outside-team", ",".join(logins)
coupled sites: selection.first_rules rule 7 and its test in test_select.py (no other site decides held-outside-team)
after:
131:        team = {p["login"].lower() for p in inp.cfg["people"]}
132:        active = {p["login"].lower() for p in inp.cfg["people"] if p["status"] == "active"}
134:            return "out", "held-outside-team", ",".join(logins)
