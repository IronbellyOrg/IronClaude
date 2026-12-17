4d5c2642de3fa9addaa68b825ac77e5a214ffe07
## review r2-1 (A2): blocking family held-outside-team-evidence (F2.1)
defect form: rule 7 takes the login evidence from the assignee column only; the pull request author and the branch login prefix are never read
command: grep -rn -E "pull_requests|\['branches'\]|\[\"branches\"\]|og\[|ongoing\[" src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py
before-output:
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:129:    if og and og["picked_up"] == "picked-up":                                       # 7
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/selection.py:130:        logins = [a for a in og["assignees"].split(",") if a]
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:69:    if ongoing and ongoing["picked_up"] == "picked-up":
src/superclaude/skills/sc-iteration-plan-protocol/scripts/lib/cards.py:70:        lines += [f"Picked up: {ongoing['evidence']}", f"Pull requests: {ongoing['pull_requests'] or 'none'}"]
coupled sites: selection.first_rules rule 7, selection.load_inputs (must supply PR authors and branch logins), Inputs fields, the rule 7 test in test_select.py; cards.input_file_text only prints the ongoing columns for the worker and decides nothing
after:
45:    authors: dict = field(default_factory=dict)        # key -> logins of the authors of the pull requests that close or name it
48:def evidence_logins(inp: Inputs, key: str, og: dict) -> list:
49:    """Every login in the evidence that marks an issue picked up: its assignees, the authors of its pull requests and the text before
51:    logins = [a for a in og["assignees"].split(",") if a] + list(inp.authors.get(key, []))
54:        if slash and head and head.lower() not in VOCAB["branch_kind_prefixes"]:
142:        logins = evidence_logins(inp, key, og)
236:def pull_authors(run: state.Run, ongoing: dict) -> dict:
237:    """key -> logins of the authors of the pull requests named in `ongoing.tsv`, read from the current snapshot (none without one)."""
243:        authors = sorted({(pr.get("user") or {}).get("login") for pr in pulls if pr.get("number") in numbers} - {None, ""})
244:        if authors:
245:            out[key] = authors
280:        ongoing=ongoing, authors=pull_authors(run, ongoing), rulings=all_rulings,
