869f697f81c64f11e0af5163757ff4c659c81ab7
## review r1-1 (A1): blocking family light-ceiling (F1.1)
defect form: the light ceiling is applied only by rule 7, so rule 6 (the theme proposal and the overflow pick) can give a light person more stories than the ceiling
command: grep -n -E 'ceiling|max_share_percent|max_stories|lowest_ratio|propose_owner' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/assignment.py
before-output:
104:def lowest_ratio(held: dict, people: list) -> dict:
130:def propose_owner(inp: Inputs, theme_keys: list, cands: dict, placed: dict, held: dict) -> tuple:
147:        return lowest_ratio(held, holders)["id"], "lowest-ratio"
148:    return lowest_ratio(held, eligible)["id"], "lowest-ratio"
190:            owner, basis = propose_owner(inp, tkeys, cands, placed14, held)
200:                pick = lowest_ratio(held, cands[k])
232:    """Rule 7: move only rule-6 stories that fit the light profile to a light person, whole themes first, smallest first, up to the ceiling."""
237:        ceiling = len(keys) * lp["max_share_percent"] // 100
238:        if lp.get("max_stories") is not None:
239:            ceiling = min(ceiling, lp["max_stories"])
249:            if held.get(person["id"], 0) + len(fit) > ceiling:
coupled sites: propose_owner, the overflow pick in assign (lowest_ratio over cands), _light_rule ceiling computation, test_a_light_person_is_proposed_for_a_theme_only_when_every_story_fits
after:
104:def light_ceiling(inp: Inputs) -> int:
107:    ceiling = len(inp.selected) * lp["max_share_percent"] // 100
108:    return ceiling if lp.get("max_stories") is None else min(ceiling, lp["max_stories"])
111:def over_ceiling(inp: Inputs, person: dict, held: dict, extra: int) -> bool:
112:    """Would `extra` more stories take a light person past the ceiling? Rules 6 and 7 both stop there; a ruling is the approver's own act."""
113:    return person["load"] == "light" and held.get(person["id"], 0) + extra > light_ceiling(inp)
150:        if over_ceiling(inp, p, held, sum(1 for k in theme_keys if k not in placed)):
214:                room = [p for p in cands[k] if not over_ceiling(inp, p, held, 1)]
215:                pick = lowest_ratio(held, room or cands[k])          # a story whose only candidates are at the ceiling still needs an owner
247:    """Rule 7: move only rule-6 stories that fit the light profile to a light person, whole themes first, smallest first, up to the ceiling."""
252:        ceiling = light_ceiling(inp)
262:            if held.get(person["id"], 0) + len(fit) > ceiling:
