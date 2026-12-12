dee51d8148d43f3a9f87f318489dad4dae6fa76b
## review r1-1 (A1): blocking family f1.1
command: grep -n -E 'issue-field-values|approved_value|field\"\)|single_select' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py tests/skills/iteration_plan/test_ongoing_live.py tests/skills/iteration_plan/snapworld.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:114:def approved_value(g: ghmod.Gh, repo: str, number: int, field: str) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:118:        got = g.api_json_optional(f"repos/{repo}/issues/{int(number)}/issue-field-values")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:124:        name = (e.get("field") or {}).get("name") or e.get("name")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:127:            return str(value if value is not None else (e.get("single_select_option") or {}).get
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:170:            "approved": approved_value(g, repo, number, approved_f) if watcher and approved_f el
tests/skills/iteration_plan/test_ongoing_live.py:168:def test_the_watcher_fields_the_trigger_time_the_approved_value_and_each_owners_trigger_count(world, live_box, capsys
tests/skills/iteration_plan/snapworld.py:103:        m = re.match(r"repos/([^/]+/[^/?]+)/issues/(\d+)/issue-field-values$", path)
after:

## review r1-1 (A1): blocking family f1.2
command: grep -n -E 'hard_edges|hard-depends-on|link-dependencies|hard_prereqs' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:84:def hard_edges(run: state.Run) -> list:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:89:            edges += [(k, d) for d in re.split(r"[,\s]+", c.get("hard-depends-on", "none")) if KE
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:90:    if run.p("plan", "link-dependencies.tsv").is_file():
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:91:        edges += [(r["from_key"], r["to_key"]) for r in tables.read(run.p("plan", "link-dependenc
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:153:    edges = hard_edges(run)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:173:            "hard_prereqs": ",".join(f"{b}:{'open' if b in issues else 'closed'}" for a, b in ed
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:41:    hard_edges: list = field(default_factory=list)     # (story, prerequisite)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:176:    for story, prereq in inp.hard_edges:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:265:    hard = [(k, d) for k, c in card_map.items() for d in re.split(r"[,\s]+", c.get("hard-de
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:274:    hard += [(r["from_key"], r["to_key"]) for r in _read(run, "plan", "link-dependencies.ts
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:282:        hard_edges=sorted(set(hard)), theme_of=theme_of, live_access=facts.get("people_acce
after:

## review r1-1 (A1): blocking family f1.3
command: grep -n -E 'watched|watcher_ready|route_of' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py tests/skills/iteration_plan/test_ongoing_live.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:95:def route_of(run: state.Run, cfg: dict, assignment: dict, key: str) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:157:    watched = {k: bool((facts["repositories"].get(k) or {}).get("watched")) for k in in_scope}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:162:        watcher = bool(issue) and bool(label) and watched.get(keymod.parse_key(k)[0], False) and
tests/skills/iteration_plan/test_ongoing_live.py:102:    facts["repositories"]["WEB"]["watched"] = True
tests/skills/iteration_plan/test_ongoing_live.py:103:    facts["repositories"]["DOCS"]["watched"] = False
tests/skills/iteration_plan/test_ongoing_live.py:189:def test_a_story_on_the_manual_route_or_in_an_unwatched_repository_is_not_a_watcher_story(world, live_box, capsys):
after:

## review r1-1 (A1): blocking family f1.4
command: grep -n -E 'approver_rule' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/*.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:244:def approver_rule(g: ghmod.Gh, repo: str, daily: str | None, writer: dict) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:332:            rule = approver_rule(g, r["repo"], daily, writer)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/intake.py:339:                      "trigger_label_exists": label_ok, "approver_rule": rule}
src/superclaude/skills/sc-iteration-plan-protocol/scripts/iterplan.py:405:          "approver_rule": ",".join(f"{k}:{r['approver_rule']}" for k, r in facts["repositories"
after:

## review r1-1 (A1): blocking family f1.5
command: grep -n -E 'board_value|iteration\"' src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py
before-output:
19:FACT_COLUMNS = ["key", "state", "assignees", "board_value", "milestone", "open_blockers", "blocker_read", "pull_requests", "carry", "picked_up", "evidence"]
51:                     "board_value": (board.get(k) or {}).get("iteration", ""), "milestone": (issue or {}).get("milestone", ""),
167:            "key": k, "state": r["state"], "assignees": r["assignees"], "board_value": r["board_value"], "labels": (issue or {}).get("labels", ""),
after:

## after: issue_field_values|approved_value|issue_field_name
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:113:def approved_value(issue: dict, field: str) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:114:    """The value of the organization issue field `Approved` on one issue, read the way
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:115:    issue payload, each with an `issue_field_name` and a `single_select_option`. `unkn
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:116:    values = issue.get("issue_field_values")
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:120:        if e.get("issue_field_name") == field:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:165:            "approved": approved_value(out["json"]["issues.json"][k], approved_f) if w
## after: collect_hard|hard_edges|hard_prereqs
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:85:def hard_edges(run: state.Run) -> list:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:91:    return selection.collect_hard(run, card_map, rulings.read_all(run))
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:147:    edges = hard_edges(run)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:169:            "hard_prereqs": ",".join(f"{b}:{'open' if b in issues else 'closed'}" for 
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:41:    hard_edges: list = field(default_factory=list)     # (story, prerequisite)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:176:    for story, prereq in inp.hard_edges:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:249:def collect_hard(run: state.Run, card_map: dict, all_rulings: list) -> list:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:279:    hard = collect_hard(run, card_map, all_rulings)
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:291:        hard_edges=hard, theme_of=theme_of, live_access=facts.get("people_access"
## after: watcher_ready|route_of|ready\[
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:94:def route_of(run: state.Run, cfg: dict, assignment: dict, key: str) -> str:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:151:    ready = {k: bool((facts["repositories"].get(k) or {}).get("watched") and (facts["r
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:157:        watcher = bool(issue) and bool(label) and ready.get(keymod.parse_key(k)[0], Fa
## after: approver_rule|rules\[
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:152:    rules = {k: str((facts["repositories"].get(k) or {}).get("approver_rule", "")) for
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:166:            "approver_rule": rules.get(keymod.parse_key(k)[0], ""),
## after: NOT_ON_BOARD|NO_ITERATION
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:20:NOT_ON_BOARD = "(not on the board)"          # board membership is part of the projecti
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:21:NO_ITERATION = "(no iteration)"
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/live.py:52:                     "board_value": NOT_ON_BOARD if item is None else (item.get("iterat
