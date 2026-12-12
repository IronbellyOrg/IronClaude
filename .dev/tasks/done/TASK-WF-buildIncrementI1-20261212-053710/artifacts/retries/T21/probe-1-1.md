c35639747083b05fc32ee4b2614ec36faf8a1288
## review r1-1 (A1): blocking family removal-row-reads-as-re-read (F1.1)
defect form: a row whose observed value equals its desired value reads as a re-read, so a ruled removal (observed login, desired login) is counted and classified as read-only
command: grep -n -E 'assignee-remove|def classify|re-read|desired' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
before-output:
4: - a write: `observed before` differs from `desired` and is a value the release may write over (empty; for the Status also `Backlog`);
5: - a re-read: `observed before` equals `desired`, so `apply` reads the piece again and writes nothing;
27:ORDER = {"board-add": 1, "iteration": 2, "assignee-remove": 3, "assignee-add": 3, "trigger-label": 5, "pipeline": 6, "status": 7, "approved": 8}
102:def action_id(inp: Inputs, key: str, kind: str, desired: str) -> str:
103:    return "a-" + hashlib.sha256(f"{inp.generation}|{key}|{kind}|{desired}".encode()).hexdigest()[:10]
113:def make_row(inp: Inputs, key: str, kind: str, field_name: str, desired: str, observed: str, requires: list, reason: str, route: str, blocks: str = "") -> dict:
120:    return {"action id": action_id(inp, key, kind, desired), "story key": key, "repository": repo["repo"], "issue": str(keymod.parse_key(key)[1]), "kind": kind,
121:            "field": field_name, "desired": desired, "observed before": observed, "requires": ",".join(requires), "order": str(ORDER[kind]), "reason": reason,
125:def classify(row: dict) -> str:
126:    """`left-alone`, `re-read` or `write`."""
129:    return "re-read" if row["observed before"] == row["desired"] else "write"
132:def piece(inp: Inputs, key: str, kind: str, field_name: str, desired: str, observed: str, requires: list, reason: str, route: str,
134:    """One piece: a write when the current value is one the release may write over, a re-read when it is the planned value, else left alone."""
135:    blocks = "" if observed == desired or observed in writable else blocks_if_other
136:    return make_row(inp, key, kind, field_name, desired, observed, requires, reason, route, blocks)
163:    ruled = {r["value"].lower() for r in inp.rulings if r["kind"] == "assignee-remove" and r["key"] == key}
164:    removals = [make_row(inp, key, "assignee-remove", "assignee", a, a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
165:        if on("assignee-remove") else []
200:                blockers.append(f"{r['observed before']} {who}; ruling `assignee-remove` would clear it")
202:                blockers.append(f"the {r['kind']} is already set to {r['observed before']}; the plan wanted {r['desired']}; left alone")
coupled sites: the removal row in story_rows, classify, the result counts of the verb, the test that pins the removal row
after:

## review r1-1 (A1): blocking family assignee-case (F1.2)
defect form: the assignee comparison ignores case but the row keeps GitHub's spelling, so classify can call an assigned owner a write
command: grep -n -E 'lower\(\)|remaining|owner\[.login.\]' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/writeplan.py
before-output:
163:    ruled = {r["value"].lower() for r in inp.rulings if r["kind"] == "assignee-remove" and r["key"] == key}
164:    removals = [make_row(inp, key, "assignee-remove", "assignee", a, a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
166:    remaining = [a for a in now if a.lower() not in ruled]
169:        if not remaining:
170:            reason = "owner-add-after-ruled-removals" if len(remaining) != len(now) else "owner-add"
171:            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], "", ids(removals), reason, route)]
172:        elif [a.lower() for a in remaining] == [owner["login"].lower()]:
173:            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], remaining[0], ids(removals), "owner", route)]
175:            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], ",".join(remaining), ids(removals), "other-assignee", route, "yes")]
198:                leaving = {p["login"].lower() for p in inp.cfg["people"] if p["status"] in ("leaving", "left")}
199:                who = "is still assigned and is not the owner" if any(a.lower() in leaving for a in r["observed before"].split(",")) else "is assigned beside or inste
coupled sites: the re-read assignee row in story_rows and its test
after:
27:ORDER = {"board-add": 1, "iteration": 2, "assignee-remove": 3, "assignee-add": 3, "trigger-label": 5, "pipeline": 6, "status": 7, "approved": 8}
125:def classify(row: dict) -> str:
163:    ruled = {r["value"].lower() for r in inp.rulings if r["kind"] == "assignee-remove" and r["key"] == key}
164:    removals = [make_row(inp, key, "assignee-remove", "assignee", f"without {a}", a, [], "assignee-remove-ruling", route) for a in now if a.lower() in ruled] \
165:        if on("assignee-remove") else []                                                 # observed is the login, desired says it is gone: a write, never a re-read
173:            assigns = [make_row(inp, key, "assignee-add", "assignee", owner["login"], owner["login"], ids(removals), "owner", route)]   # the configured spelling: Git
200:                blockers.append(f"{r['observed before']} {who}; ruling `assignee-remove` would clear it")
