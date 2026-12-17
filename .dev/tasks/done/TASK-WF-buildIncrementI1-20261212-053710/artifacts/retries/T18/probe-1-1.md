84cfae32198394a925cc31c4890abd0ed491fd39
## review r1-1 (A1): blocking family order-key (F1.1)
defect form: the story order shown in task themes, overviews and section 2 comes from a global sort rank that has no prerequisite-first term, so it can list a dependent before its same-owner prerequisite
command: grep -n -E "\[\"rank\"\]|rank = |ranked|sort_tuple\(|lanes.sort|by_rank" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:86:def sort_tuple(inp: Inputs, key: str, unblocks: dict) -> tuple:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:158:    lanes.sort(key=lambda lane: sorts[lane[0]])
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:260:        best = min(stories[k]["rank"] for k in ks)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:263:            tk = sorted(tk, key=lambda k: stories[k]["rank"])
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:264:            themes_out.append({"theme": name, "stories": tk, "_best": stories[tk[0]]["rank"]})
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:315:    owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:323:    sorts = {k: sort_tuple(inp, k, unblocks) for k in keys}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:324:    ranked = sorted(keys, key=lambda k: sorts[k])
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:325:    rank = {k: i for i, k in enumerate(ranked)}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py:95:    by_rank = sorted(st, key=lambda k: st[k]["rank"])
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py:98:                for i, k in enumerate(by_rank, 1)])
coupled sites: workmap.build (rank), lanes_for lane order, build_tasks (theme order), planrecord section 2 and overview_text (both read rank or task themes)
after:
47:    merge_scope: list = field(default_factory=list)    # (key_a, key_b)
120:    for a, b in sorted(inp.merge_scope):                       # a partner pair is ordered by the sort key unless that closes a cycle
158:    lanes.sort(key=lambda lane: min(sorts[k] for k in lane))      # a lane follows its best story
193:    for a, b in inp.merge_scope:
196:            if other in owner_of and owner_of[other] != owner_of[key] and sorts[key] > sorts[other]:   # the later story of the pair waits, never both
315:    owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
331:    place = {k: (min(sorts[x] for x in lane), pos) for lanes in all_lanes.values() for _lid, lane in lanes for pos, k in enumerate(lane)}
332:    rank = {k: i for i, k in enumerate(sorted(keys, key=lambda k: place[k]))}
416:    merge_scope = [(r["key_a"], r["key_b"]) for r in _read(run, "plan", "overlaps.tsv") if r["kind"] == "merge-scope"]
421:                  assignees=assignees, edges=edges, merge_scope=sorted(set(merge_scope)), overlaps=_read(run, "plan", "overlaps.tsv"),

## review r1-1 (A1): blocking family lane-edges (F2.1)
defect form: pairs that are not merge-scope edges feed lanes and start checks, and a cross-owner merge-scope pair makes both stories wait on each other
command: grep -n -E "merge_scope|same_owner|same-owner|merge-scope" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/planrecord.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:4:connected pieces of one owner's stories over `hard`, `partial`, `planned-order` and `merge-scope` edges, each in topological 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:47:    merge_scope: list = field(default_factory=list)    # (key_a, key_b)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:120:    for a, b in sorted(inp.merge_scope):                       # a partner pair is ordered by the sort key unless that clos
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:193:    for a, b in inp.merge_scope:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:197:                between.append({"story": other, "owner": owner_of[other], "kind": "merge-scope", "scope": ""})
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:414:    merge_scope = [(r["key_a"], r["key_b"]) for r in _read(run, "plan", "overlaps.tsv") if r["kind"] == "merge-scope"]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:415:    merge_scope += [(r["key_a"], r["key_b"]) for r in _read(run, "plan", "same-owner.tsv")]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/workmap.py:420:                  assignees=assignees, edges=edges, merge_scope=sorted(set(merge_scope)), overlaps=_read(run, "plan", "over
coupled sites: load_inputs (merge_scope built from same-owner.tsv), start_info (between_people for merge-scope), tests of merge-scope
after:
47:    merge_scope: list = field(default_factory=list)    # (key_a, key_b)
120:    for a, b in sorted(inp.merge_scope):                       # a partner pair is ordered by the sort key unless that closes a cycle
158:    lanes.sort(key=lambda lane: min(sorts[k] for k in lane))      # a lane follows its best story
193:    for a, b in inp.merge_scope:
196:            if other in owner_of and owner_of[other] != owner_of[key] and sorts[key] > sorts[other]:   # the later story of the pair waits, never both
315:    owner_rank = {p["id"]: i for i, p in enumerate(cfg["people"])}
331:    place = {k: (min(sorts[x] for x in lane), pos) for lanes in all_lanes.values() for _lid, lane in lanes for pos, k in enumerate(lane)}
332:    rank = {k: i for i, k in enumerate(sorted(keys, key=lambda k: place[k]))}
416:    merge_scope = [(r["key_a"], r["key_b"]) for r in _read(run, "plan", "overlaps.tsv") if r["kind"] == "merge-scope"]
421:                  assignees=assignees, edges=edges, merge_scope=sorted(set(merge_scope)), overlaps=_read(run, "plan", "overlaps.tsv"),
