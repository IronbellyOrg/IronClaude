2536a878faa60f27a014b4f3778dd8b4a3f6df02
family class-lookup-coarser-fallback
defect form: the class lookup reads only the exact (issue type, word) class where the task text requires a lookup at each coarser level until n reaches the floor.
command: grep -nE 'coarser|issue_type|def evaluate_class|def find_class' src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py
before-output:
108:    or no family keyed ``issue_type`` + ``complex_or_not_complex``),
127:    structural family exists in phase 1: there is NO coarser fallback. The
219:    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``,
621:STRUCTURAL_FAMILY = ["issue_type", "complex_or_not_complex"]
914:def _same_type(value: object, issue_type: str | None) -> bool:
917:        and bool(issue_type)
918:        and value.lower() == issue_type.lower()
922:def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
929:            and _same_type(c.get("issue_type"), issue_type)
982:    table: dict, issue_type: str | None, word: str, owner: dict
990:            and _same_type(entry.get("issue_type"), issue_type)
1272:    issue_type = _type_of(summary_text)
1274:        evaluated = evaluate_class(table, issue_type, word, owner)
1276:        ratio = None if figures is None else step_ratio(table, issue_type, word, owner)
1281:    outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
1283:    key = f"{issue_type or 'unknown'}, {word}"
coupled sites: the phase 3 headline step (class p50, else coarser key, else Total), the basis forms, the docstring decision 1, the step_ratio lookup, tests/skills/test_issue_estimate_apply.py class tests.
after:
108:    or no family keyed ``issue_type`` + ``complex_or_not_complex``),
128:    same word (the row of the structural family whose ``issue_type`` is null).
225:    design's "class p50, else coarser key, else Total". A line the summary
232:    ``class_key`` (``{"issue_type", "complexity"}``), ``thin``, ``level``
635:STRUCTURAL_FAMILY = ["issue_type", "complex_or_not_complex"]
928:def _same_type(value: object, issue_type: str | None) -> bool:
931:        and bool(issue_type)
932:        and value.lower() == issue_type.lower()
967:def evaluate_class(table: dict, issue_type: str | None, word: str, owner: dict) -> dict:
971:    (``issue_type`` null). The first level that is not thin is the one used and
982:            and _same_type(c.get("issue_type"), issue_type)
994:                if c.get("complexity") == word and c.get("issue_type") is None
1032:    issue_type: str | None,
1039:    ``pooled`` reads the entry of the pooled level (``issue_type`` null).
1043:            entry.get("issue_type") is None
1045:            else _same_type(entry.get("issue_type"), issue_type)
1334:    issue_type = _type_of(summary_text)
1336:        evaluated = evaluate_class(table, issue_type, word, owner)
1342:            else step_ratio(table, issue_type, word, owner, pooled)
1348:    outcome["class_key"] = {"issue_type": issue_type, "complexity": word}
1351:    key = f"all types, {word}" if pooled else f"{issue_type or 'unknown'}, {word}"
