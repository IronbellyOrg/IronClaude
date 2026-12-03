588d4d231395a63b337eef627d406998859f1e58
Review one task for spec compliance.

Task brief: 
## Task 9: Write the before-and-after table of launch levels and chains

Depends on: Task 8

The pull request description needs, for a sample of past claims, the launch level and chain row that the claim gave before (recorded complexity word and recorded hours, as in `.dev/estimation/evidence/registry-per-claim.md`) beside what the adopted estimator gives now. Add `.dev/estimation/tools/launch_before_after.py`, which reads `dataset.jsonl` of the new snapshot and `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json`, reuses `launch_level` and `chain_row` of `.dev/estimation/tools/per_claim.py`, and gets the new figures from the lookup itself: load `src/superclaude/skills/sc-issue-protocol/scripts/estimate_lookup.py` by path with `importlib` and call `owner_values` (constants of `refs/estimate.md`), `evaluate_class` (the exact class first, then the pooled class, `estimate_lookup.py:1042-1076`) and the headline rules of `_headline` (`:1467-1498`) rather than re-implementing them: call `_headline` with phase 3, `total` = the recorded hours as a `Decimal`, the structural word, a stand-in summary holding one `- Effort estimate:` line and one `- Complexity:` line, and `state` = `{"owner", "evaluated", "table"}`, and read `complexity` and `hours` from the result. For each completed claim of a public repository with a linked merged pull request it prints: issue key, type, old word, old hours, old level, old chain row; new word (`complex` when the structural word of the record's `subsystems` is complex; when it is `not-complex`, `simple` when the recorded hours (`claim_estimate_hours`) are at most `band_simple_medium_h` and `medium` above it; with no structural word or no recorded hours, no new word (the recorded word is kept and the row says so); the class p50 never decides the word, and the word is never the "simple or medium" row of `chain_row`; past claims have no worker breakdown, so the recorded hours stand in for the breakdown `Total:` that `_headline` compares with the band; this is an approximation, because the worker's `Total:` was never stored); new hours (the class p50 of the exact class when its n is at least 3, else the class p50 of the pooled class when its n is at least 3, else the recorded hours marked `no class figure; recorded hours used (past claims have no worker breakdown)`), which sets only the `Effort estimate:` and never the word; new level (`launch_level(type, new word, new hours)`), new chain row (`chain_row(type, new word)`); and a mark for every row whose level or chain changed. Here n is the n of the figure at 900 seconds that `evaluate_class` returns, not `n_records`. A record with zero predicted paths counts as `not-complex`, but the lookup returns before `evaluate_class` for it, so `_headline` keeps `total` as the hours: such a record gets the recorded hours as its new hours and its word by the rule above, and the file says whether the dataset marks these records. Below the rows it prints counts of changed levels and changed chains, and a section "What rests on thin data" that lists each class whose exact and pooled n are both below 3 and says plainly that its row rests on the recorded hours only. Non-public claims appear as counts only. It writes `.dev/estimation/evidence/launch-before-after.md`, which ends with a section "Input for the coordinator's report" listing what `result.md` needs: the new coverage counts (copied from `dataset-rebuild-20261203.md`), the final constants, the classes that now have a figure with their p50 and n, and anything the code refused. Add `.dev/estimation/tools/test_launch_before_after.py` with one fixture dataset that covers an unchanged row, a changed level, a not-complex row that becomes `simple` or `medium` by the band applied to its recorded hours, and a thin class.

Acceptance criteria:
- T9.AC1: `uv run python -I .dev/estimation/tools/launch_before_after.py` writes `.dev/estimation/evidence/launch-before-after.md`; the file shows every public completed claim of the new snapshot, and its row count equals the count the `per_claim.py` generator reports for the same snapshot, or the difference is explained in the file.
- T9.AC2: `uv run pytest .dev/estimation/tools/test_launch_before_after.py -q` passes and fails when the band rule or the pooled fallback is bypassed or when the word is taken from the class p50; its fixture holds a `not-complex` row whose recorded hours and class p50 lie on opposite sides of the band (band 4, recorded 8, class p50 3 gives `medium` and 3 hours).
- T9.AC3: The file names no non-public repository and `uv run pytest tests/estimate/test_committed_privacy.py -q` passes.
- T9.AC4: A section "What rests on thin data" and a section "Input for the coordinator's report" exist.
- T9.AC5: The files of this task are staged with `git add .dev/tasks` and the changed paths and committed with the subject `docs(estimate): before-and-after launch levels for the switch (issue 721)`.
Global constraints: 
## Constraints

- The owner's brief is `.dev/issues/721/owner-wrapup-1.md`; its decisions are final and are restated in the tasks. Owner values: floor 3, primary idle threshold 900 seconds, clock end `merge`, range quantiles p25 and p75, no extra allowance (`allowance_form` `total_share` with `allowance` 0), simple versus medium line recomputed from the rebuilt data (4 hours unless the data moves it). Acceptance margin, confusion cap and minimum evaluable coverage (id O-9) are "not applicable: no earlier estimator, owner decision 3 Dec 2026". Do not build `superclaude estimate backtest`.
- Work on the branch `clayphi/issue-721-wrapup` (already created from `origin/integration`). Never commit to `integration`, `master` or `main`. Never merge. Never force-push. Never add a remote. Push and the pull request are made by the coordinator session with `/sc:pr-submit --monitor 3`, not by a task. After the pull request is open and its reviews are handled, the coordinator (not a task) writes `.dev/issues/721/result.md` as `owner-wrapup-1.md` asks under "Report back": the new coverage counts, the final values, what the table says for the classes that now have a figure, anything the code refused, and the pull request link. Task 3, Task 4 and Task 9 leave the figures for that report in their evidence files.
- Use UV for every Python run (`uv run pytest`, `uv run python -I`, `uv run superclaude ...`). No network call is needed or allowed in this plan (`rebuild` is offline).
- Commit nothing from a non-public repository: everything under `.dev/estimation/local/` stays ignored by `.dev/estimation/.gitignore`. Public and non-public records stay in their own folders as the snapshot rules say.
- Edit skill text only under `src/superclaude/skills/sc-issue-protocol/`; run `make sync-dev` then `make verify-sync` after a skill text change. The dev copies that `make sync-dev` writes under `.claude/` are never staged and `git add -f` is never used.
- `.dev/tasks/` is always staged with `git add .dev/tasks` when a commit is made. Commit messages end with the line `Co-Authored-By: Claude Code <noreply@anthropic.com>`. Untracked `.dev/issues/` and `.dev/reflect/` files may stay untracked.
- Order matters: `policy.json` is edited before the dataset is rebuilt (a snapshot records the policy hash and `estimate build-table` refuses a mismatch), and `data/estimate-table.json` is rebuilt after the last edit of `refs/estimate.md` (its header holds the definitions hash and the lookup refuses a table whose hash differs).
- Snapshot names: `4af79006e845` is the first snapshot (it holds `survey.json`, `survey-local.json`, `raw/` and `transcript-intervals.jsonl`, and is the input of the rebuild); `4ee616f7a807` is the old rebuilt dataset (the one the old counts 7, 16 and 32 of its 55 public records come from, and the one several tests name). The rebuild writes a third snapshot, called the new snapshot below, and its id is read from the command output.
Start sha: 588d4d231395a63b337eef627d406998859f1e58
Diff against the start snapshot: 
diff --git a/.dev/estimation/tools/launch_before_after.py b/.dev/estimation/tools/launch_before_after.py
new file mode 100644
index 000000000..1a4a9ceec
--- /dev/null
+++ b/.dev/estimation/tools/launch_before_after.py
@@ -0,0 +1,652 @@
+"""Write ``evidence/launch-before-after.md``: the launch level and chain row of past claims, before and after the switch.
+
+Run from the repository root: ``uv run python -I .dev/estimation/tools/launch_before_after.py``.
+
+For every completed claim of a public repository with a linked merged pull request in the snapshot, the file shows the
+launch level and chain row the claim gave before (its recorded word and recorded hours, as ``registry-per-claim.md``
+has them) beside what the adopted estimator gives now. The new word and hours come from the lookup script itself
+(``estimate_lookup.py``, loaded by path): ``check_table``, ``owner_values``, ``evaluate_class`` and ``_headline``.
+The launch level and chain row come from ``per_claim.launch_level`` and ``per_claim.chain_row``. Claims of non-public
+repositories appear as counts only. ``per_claim.generate`` is never called: it would overwrite ``registry-per-claim.md``.
+"""
+
+from __future__ import annotations
+
+import hashlib
+import importlib.util
+import json
+import re
+import sys
+from collections import Counter
+from decimal import Decimal
+from pathlib import Path
+
+try:
+    from tools import per_claim
+except ImportError:  # run as a script
+    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
+    from tools import per_claim
+
+SNAPSHOT = "941292874988"
+ESTIMATION = Path(__file__).resolve().parents[1]
+REPO = ESTIMATION.parents[1]
+SKILL = REPO / "src" / "superclaude" / "skills" / "sc-issue-protocol"
+LOOKUP = SKILL / "scripts" / "estimate_lookup.py"
+TABLE = SKILL / "data" / "estimate-table.json"
+CONSTANTS = SKILL / "refs" / "estimate.md"
+OUT = ESTIMATION / "evidence" / "launch-before-after.md"
+REBUILD = ESTIMATION / "evidence" / "dataset-rebuild-20261203.md"
+REGISTRY_PER_CLAIM = ESTIMATION / "evidence" / "registry-per-claim.md"
+PHASE = 3
+NO_FIGURE = (
+    "no class figure; recorded hours used (past claims have no worker breakdown)"
+)
+# Lines copied unedited from the rebuild record: the coverage counts, then the refusal and the fresh build.
+COVERAGE_LINES = ("- Public records:", "- Non-public records", "- All records:")
+REFUSAL_LINES = (
+    "`uv run superclaude estimate rebuild",
+    "superclaude.cli.estimate.rebuild.RebuildError",
+    "The owner's coordinator decided",
+    "Command: `uv run python -I",
+)
+
+
+class BeforeAfterError(Exception):
+    """An input the writer refuses."""
+
+
+def load_lookup(path=LOOKUP):
+    """The lookup script as a module (it is a script, not a package)."""
+    spec = importlib.util.spec_from_file_location("estimate_lookup", path)
+    module = importlib.util.module_from_spec(spec)
+    spec.loader.exec_module(module)
+    return module
+
+
+def rel(path):
+    return Path(path).resolve().relative_to(REPO).as_posix()
+
+
+def sha256(path):
+    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
+
+
+def recorded_hours(value):
+    """The recorded hours as a Decimal; None when the record holds no single number."""
+    if isinstance(value, bool) or not isinstance(value, (int, float)):
+        return None
+    return Decimal(str(value))
+
+
+def fmt(lookup, value):
+    return "none" if value is None else lookup.format_decimal(lookup._dec(value))
+
+
+# ---- the lookup, per repository and per record ----
+
+
+def table_for(lookup, raw, repo, root, constants_text, block):
+    """``(table, owner, refusal)`` as the lookup reads the table for ``repo`` (``check_table``, then ``owner_values``)."""
+    try:
+        table = lookup.check_table(
+            raw, repo, str(root), constants_text, block.get("registry_path")
+        )
+    except lookup.TableError as exc:
+        return None, lookup.owner_values(block, None), str(exc)
+    return (
+        table,
+        lookup.owner_values(block, table["header"]["policies"]["idle_thresholds_s"]),
+        None,
+    )
+
+
+def pooled_n(lookup, table, word, owner):
+    """n of the pooled class (all types) of ``word``: the row ``evaluate_class`` reads at its pooled level."""
+    pooled = next(
+        (
+            c
+            for c in table["family"]["classes"]
+            if c.get("complexity") == word and c.get("issue_type") is None
+        ),
+        None,
+    )
+    return lookup._evaluate_row(pooled, owner)["n"]
+
+
+def compare(lookup, rec, old, table, owner, refusal):
+    """One before-and-after row (a dict) for a record that ``per_claim.claim_row`` lists (``old`` is that row)."""
+    sub, kind = rec["subsystems"], rec["issue_type"]
+    word = sub["structural"]
+    # Stand-in for zero predicted paths: the linked pull requests hold no path. _look_up returns before
+    # evaluate_class for it, so _headline keeps the Total (here the recorded hours) as the hours.
+    zero_paths = sub["paths"]["acquired"] == 0
+    total = recorded_hours(rec["claim_estimate_hours"])
+    evaluated = None
+    if table is not None and word is not None and not zero_paths:
+        evaluated = lookup.evaluate_class(table, kind, word, owner)
+    new_word = hours = source = None
+    # The lookup needs a breakdown Total; the recorded hours stand in for it.
+    if total is not None:
+        summary = f"- Effort estimate: {lookup.format_decimal(total)} hours\n- Complexity: {rec['claim_complexity']}\n"
+        state = {"owner": owner, "evaluated": evaluated, "table": table}
+        _text, headline = lookup._headline(PHASE, summary, total, word, state)
+        new_word, source = headline["complexity"], headline["source"]
+        hours = None if headline["hours"] is None else Decimal(headline["hours"])
+    shown = new_word or old["recorded"]
+    level, chain = (
+        per_claim.launch_level(kind, shown, hours),
+        per_claim.chain_row(kind, shown),
+    )
+    if new_word is None:
+        word_note = (
+            "no new word (no structural word or no recorded hours): recorded word kept"
+        )
+    elif word == lookup.NOT_COMPLEX:
+        side = "at most" if total <= owner["band"] else "above"
+        word_note = (
+            f"not-complex, recorded hours {side} the band {fmt(lookup, owner['band'])}"
+        )
+    else:
+        word_note = f"structural word {word}"
+    if total is None:
+        hours_note = "no recorded hours: the lookup has no Total to start from"
+    elif source == "class_p50":
+        where = (
+            "exact class"
+            if evaluated["level"] == "exact"
+            else "pooled class (all types)"
+        )
+        hours_note = f"class p50 of the {where}, n {evaluated['n']}"
+    elif refusal:
+        hours_note = f"table refused ({refusal}); recorded hours used"
+    elif zero_paths:
+        hours_note = (
+            "zero paths: the lookup stops before the class; recorded hours used"
+        )
+    else:
+        hours_note = NO_FIGURE
+    thin = evaluated is not None and evaluated["level"] is None
+    figure = evaluated is not None and not evaluated["thin"]
+    return {
+        "claim": rec["record_key"],
+        "repo": rec["repo"],
+        "number": rec["issue_number"],
+        "type": kind,
+        "structural": word,
+        "old_word": old["recorded"],
+        "old_hours": rec["claim_estimate_hours"],
+        "old_level": old["level_recorded"],
+        "old_chain": old["row_recorded"],
+        "word": shown,
+        "word_kept": new_word is None,
+        "hours": hours,
+        "source": source,
+        "level": level,
+        "chain": chain,
+        "level_changed": level[0] != old["level_recorded"][0],
+        "chain_changed": chain != old["row_recorded"],
+        "class_level": None if evaluated is None else evaluated["level"],
+        "n": None if evaluated is None else evaluated["n"],
+        "p50": evaluated["active"]["p50"] if figure else None,
+        "pooled_n": pooled_n(lookup, table, word, owner) if thin else None,
+        "thin": thin,
+        "zero_paths": zero_paths,
+        "refusal": refusal,
+        "note": f"{word_note}; {hours_note}",
+    }
+
+
+def evaluate(lookup, records, raw, constants_path, root):
+    """The before-and-after rows of the records ``per_claim.claim_row`` lists, in repository and issue order."""
+    constants_text, block = lookup.load_constants(str(constants_path))
+    tables, rows = {}, []
+    for rec in records:
+        old = per_claim.claim_row(rec)
+        if old is None:
+            continue
+        if rec["repo"] not in tables:
+            tables[rec["repo"]] = table_for(
+                lookup, raw, rec["repo"], root, constants_text, block
+            )
+        rows.append(compare(lookup, rec, old, *tables[rec["repo"]]))
+    return sorted(rows, key=lambda r: (r["repo"], r["number"]))
+
+
+# ---- facts for the text ----
+
+
+def copied(text, starts, source):
+    """The one line of ``text`` that starts with each prefix, unedited; a missing or repeated line is refused."""
+    out = []
+    for start in starts:
+        hits = [ln for ln in text.splitlines() if ln.startswith(start)]
+        if len(hits) != 1:
+            raise BeforeAfterError(
+                f"{source}: expected one line starting {start!r}, found {len(hits)}"
+            )
+        out.append(hits[0])
+    return out
+
+
+def committed_count(text):
+    """``(snapshot id, n)`` the committed ``registry-per-claim.md`` states for its per-claim table; None when absent."""
+    sid = re.search(r"^# Registry per claim, snapshot (\S+)$", text, re.MULTILINE)
+    n = re.search(
+        r"^n (\d+) claims of public repositories with a linked merged pull request",
+        text,
+        re.MULTILINE,
+    )
+    return (sid.group(1), int(n.group(1))) if sid and n else None
+
+
+def type_label(value):
+    if value is None:
+        return "all types (pooled)"
+    return value if isinstance(value, str) else "no type (a row the lookup never reads)"
+
+
+def facts_for(
+    lookup,
+    raw,
+    constants_path,
+    public,
+    hidden_records,
+    rebuild_text,
+    committed,
+    dataset_sha,
+):
+    """Everything the text needs besides the rows. ``committed`` is ``(snapshot id, n, same dataset)`` or None."""
+    _text, block = lookup.load_constants(str(constants_path))
+    table = lookup.parse_table(raw)
+    owner = lookup.owner_values(block, table["header"]["policies"]["idle_thresholds_s"])
+    figures = []
+    for c in table["family"]["classes"]:
+        ev = lookup._evaluate_row(c, owner)
+        if not ev["thin"]:
+            figures.append(
+                [
+                    type_label(c.get("issue_type")),
+                    c.get("complexity"),
+                    ev["n"],
+                    fmt(lookup, ev["active"]["p50"]),
+                ]
+            )
+
+    def no_pr(recs):
+        return sum(
+            (r.get("subsystems") or {}).get("basis") == "no-linked-pr" for r in recs
+        )
+
+    return {
+        "snapshot": SNAPSHOT,
+        "table_path": rel(TABLE),
+        "table_sha": hashlib.sha256(raw).hexdigest(),
+        "adopted_arm": table["header"]["adopted_arm"],
+        "table_dataset_sha": table["header"]["dataset_sha256"],
+        "dataset_sha": dataset_sha,
+        "constants_path": rel(CONSTANTS),
+        "constants": block,
+        "floor": owner["floor"],
+        "idle": owner["primary_idle_s"],
+        "band": fmt(lookup, owner["band"]),
+        "figures": figures,
+        "generator_count": sum(1 for rec in public if per_claim.claim_row(rec)),
+        "committed": committed,
+        "public_no_pr": no_pr(public),
+        "hidden_records": len(hidden_records),
+        "hidden_no_pr": no_pr(hidden_records),
+        "rebuild_path": rel(REBUILD),
+        "coverage": copied(rebuild_text, COVERAGE_LINES, rel(REBUILD)),
+        "refusals": copied(rebuild_text, REFUSAL_LINES, rel(REBUILD)),
+    }
+
+
+# ---- text ----
+
+
+def changed(r):
+    return (
+        ", ".join(
+            name
+            for name, hit in (
+                ("LEVEL", r["level_changed"]),
+                ("CHAIN", r["chain_changed"]),
+            )
+            if hit
+        )
+        or "same"
+    )
+
+
+def class_used(r):
+    if r["refusal"]:
+        return "not read (table refused)"
+    if r["zero_paths"]:
+        return "not read (zero paths)"
+    if r["class_level"] is None and r["n"] is None:
+        return "not read (no structural word)"
+    return r["class_level"] or "none (exact and pooled thin)"
+
+
+def rules_section(facts):
+    band, floor, idle = facts["band"], facts["floor"], facts["idle"]
+    return [
+        "## How the new word and the new hours are made",
+        "",
+        f"- New word: `_headline` gives `complex` when the structural word of the record's `subsystems` is `complex`. When "
+        f"it is `not-complex`, it gives `simple` when the recorded hours (`claim_estimate_hours`) are at most "
+        f"`band_simple_medium_h` ({band}) and `medium` above it. The class p50 never decides the word, and the new word is "
+        'never the "simple or medium" row of `chain_row`. With no structural word or no recorded hours there is no new '
+        "word: the recorded word is kept and the row says so.",
+        "- Approximation: `_headline` compares the breakdown `Total:` of the estimate worker with the band. Past claims have "
+        "no worker breakdown, so the recorded hours stand in for the breakdown `Total:`. This is an approximation, because "
+        "the worker's `Total:` was never stored.",
+        f"- New hours: the active-hours p50 at {idle} s of the exact class (issue type and structural word) when its n is "
+        f"at least {floor} (the floor), else the p50 of the pooled class (all types, same word) when its n is at least "
+        f"{floor}, else the recorded hours, marked `{NO_FIGURE}`. n is the n of the figure at {idle} s that "
+        "`evaluate_class` returns, not `n_records`. The new hours set only the `Effort estimate:` and never the word.",
+        "- Type: the GitHub issue type of the record is the type the lookup gets. For a claim with no issue type the lookup "
+        "reads no exact class (the table's no-type row is never read by it) and goes to the pooled class. A type other "
+        "than Feature or Bug gives `worktree` and no chain row, before and after.",
+        "- Zero predicted paths: a record with zero predicted paths counts as `not-complex`, but the lookup returns before "
+        "`evaluate_class` for it, so `_headline` keeps the Total, here the recorded hours, as the hours; its word follows "
+        "the band rule above. The dataset does not mark these records: past claims hold no predicted paths at all, and "
+        "`subsystems` has no zero-paths mark. The stand-in used here is a linked merged pull request whose paths number "
+        "zero (`subsystems.paths.acquired` is 0). Records with no linked merged pull request are marked `no-linked-pr` "
+        "(the table's class `no-paths`) and are not rows here. Counts of both are under Counts.",
+        "- Table check: `check_table` runs for each repository as the lookup runs it. A repository the table does not "
+        "cover is refused (`repository not covered`), and its claims get the recorded hours.",
+        "- Launch level and chain row: `per_claim.launch_level(type, new word, new hours)` and "
+        "`per_claim.chain_row(type, new word)`. A row is marked when its launch level (full or worktree) or its chain row "
+        "changed.",
+        "",
+    ]
+
+
+def counts_section(lookup, rows, facts):
+    groups = Counter(
+        (
+            r["type"] or "none",
+            r["structural"],
+            class_used(r),
+            "-" if r["n"] is None else r["n"],
+            fmt(lookup, r["p50"]),
+        )
+        for r in rows
+    )
+    from_class = [r for r in rows if r["source"] == "class_p50"]
+    lines = [
+        "## Counts",
+        "",
+        f"Public rows: {len(rows)}. Changed launch level: {sum(r['level_changed'] for r in rows)}. Changed chain row: "
+        f"{sum(r['chain_changed'] for r in rows)}. Both changed: "
+        f"{sum(r['level_changed'] and r['chain_changed'] for r in rows)}. Unchanged: "
+        f"{sum(not (r['level_changed'] or r['chain_changed']) for r in rows)}.",
+        "",
+        f"New hours from a class p50: {len(from_class)} (exact class "
+        f"{sum(r['class_level'] == 'exact' for r in from_class)}, pooled class "
+        f"{sum(r['class_level'] == 'pooled' for r in from_class)}). Recorded hours used: "
+        f"{sum(r['source'] == 'total' for r in rows)}. No recorded hours: {sum(r['source'] is None for r in rows)}. "
+        f"Recorded word kept for lack of a new word: {sum(r['word_kept'] for r in rows)}.",
+        "",
+        f"Zero predicted paths (stand-in: zero paths in the linked pull requests): {sum(r['zero_paths'] for r in rows)} "
+        f"public rows. Public records with no linked merged pull request (not rows): {facts['public_no_pr']}.",
+        "",
+        "The class each key of the public rows resolves to:",
+        "",
+        *per_claim.md(
+            [
+                "Type",
+                "Structural word",
+                "Class used",
+                f"n at {facts['idle']} s (exact class when thin)",
+                "p50 (hours)",
+                "Rows",
+            ],
+            [
+                [*key, count]
+                for key, count in sorted(groups.items(), key=lambda kv: str(kv[0]))
+            ],
+        ),
+        "",
+    ]
+    return lines
+
+
+def hidden_section(hidden, facts):
+    causes = Counter(r["refusal"] for r in hidden if r["refusal"])
+    refused = (
+        "; ".join(f"`{cause}`: {n}" for cause, n in sorted(causes.items())) or "none"
+    )
+    return [
+        "## Non-public repositories (counts only)",
+        "",
+        f"Records: {facts['hidden_records']}. Rows (a linked merged pull request): {len(hidden)}. Changed launch level: "
+        f"{sum(r['level_changed'] for r in hidden)}. Changed chain row: {sum(r['chain_changed'] for r in hidden)}. "
+        f"Rows whose table check was refused, by cause: {refused}. Rows that rest on the recorded hours: "
+        f"{sum(r['source'] == 'total' for r in hidden)}. Zero paths: {sum(r['zero_paths'] for r in hidden)}. Records "
+        f"with no linked merged pull request: {facts['hidden_no_pr']}. No repository is named.",
+        "",
+    ]
+
+
+def thin_section(rows, hidden, facts):
+    floor = facts["floor"]
+    lines = ["## What rests on thin data", ""]
+    groups = {}
+    for r in rows:
+        if r["thin"]:
+            groups.setdefault(
+                (r["type"] or "none", r["structural"], r["n"], r["pooled_n"]), []
+            ).append(r)
+    for (kind, word, exact_n, pool_n), members in sorted(
+        groups.items(), key=lambda kv: str(kv[0])
+    ):
+        lines.append(
+            f"- Class `{kind}, {word}`: exact n {exact_n}"
+            + (
+                " (no issue type: the lookup reads no exact class)"
+                if kind == "none"
+                else ""
+            )
+            + f", pooled n {pool_n}, both below {floor}. Its "
+            f"{len(members)} rows rest on the recorded hours only (no class figure): "
+            + ", ".join(r["claim"] for r in members)
+            + "."
+        )
+    zero = [r for r in rows if r["zero_paths"]]
+    if zero:
+        lines.append(
+            f"- Zero paths, no class read: {len(zero)} rows rest on the recorded hours only: "
+            + ", ".join(r["claim"] for r in zero)
+            + "."
+        )
+    if len(lines) == 2:
+        lines.append("No public row rests on thin data.")
+    lines += [
+        "",
+        f"Rows of non-public repositories that rest on the recorded hours only: "
+        f"{sum(r['source'] == 'total' for r in hidden)} of {len(hidden)} (counts only).",
+        "",
+    ]
+    return lines
+
+
+def coordinator_section(hidden, facts):
+    causes = Counter(r["refusal"] for r in hidden if r["refusal"])
+    this_run = (
+        "; ".join(f"`{cause}` for {n} rows" for cause, n in sorted(causes.items()))
+        or "nothing"
+    )
+    lines = [
+        "## Input for the coordinator's report",
+        "",
+        "What `result.md` needs. Each part is generated from the file it names.",
+        "",
+        "### New coverage counts",
+        "",
+        f'Copied unedited from `{facts["rebuild_path"]}` (section "What the numbers say"):',
+        "",
+        *[f"> {ln}" for ln in facts["coverage"]],
+        "",
+        "### Final constants",
+        "",
+        f"Read from the `estimate_constants` block of `{facts['constants_path']}`:",
+        "",
+        *per_claim.md(
+            ["Key", "Value"],
+            [[k, f"`{json.dumps(v)}`"] for k, v in facts["constants"].items()],
+        ),
+        "",
+        "### Classes that now have a figure",
+        "",
+        f"Rows of the structural family of `{facts['table_path']}` whose active-hours figure at {facts['idle']} s has n of "
+        f"at least the floor {facts['floor']}:",
+        "",
+    ]
+    if facts["figures"]:
+        lines += per_claim.md(["Type", "Word", "n", "p50 (hours)"], facts["figures"])
+    else:
+        lines.append("None.")
+    lines += [
+        "",
+        "### What the code refused",
+        "",
+        f"Copied unedited from `{facts['rebuild_path']}`: the rebuild command, its refusal, the decision to build afresh "
+        "and the fresh build that was used instead:",
+        "",
+        *[part for ln in facts["refusals"] for part in (f"> {ln}", "")],
+        f"In this run `check_table` refused the table for rows of non-public repositories: {this_run} (counts only). "
+        "It refused no public row.",
+        "",
+    ]
+    return lines
+
+
+def render(lookup, rows, hidden, facts):
+    """The text of ``launch-before-after.md``. ``hidden`` (rows of non-public repositories) appears as counts only."""
+    refused = [r["refusal"] for r in rows if r["refusal"]]
+    if refused:  # every public row is shown, so a refusal here would leave the file without new figures
+        raise BeforeAfterError(
+            f"check_table refused the table for a public repository: {refused[0]}"
+        )
+    same = (
+        "equals"
+        if facts["table_dataset_sha"] == facts["dataset_sha"]
+        else "differs from"
+    )
+    body = [
+        [
+            r["claim"],
+            r["type"] or "none",
+            r["old_word"] or "none",
+            "none" if r["old_hours"] is None else r["old_hours"],
+            per_claim.level_text(r["old_level"]),
+            r["old_chain"],
+            r["word"] + (" (recorded word kept)" if r["word_kept"] else ""),
+            fmt(lookup, r["hours"]),
+            per_claim.level_text(r["level"]),
+            r["chain"],
+            changed(r),
+            r["note"],
+        ]
+        for r in rows
+    ]
+    committed = facts["committed"]
+    if committed is None:
+        cross = "The committed `registry-per-claim.md` states no per-claim count that could be read."
+    else:
+        sid, n, same_data = committed
+        cross = (
+            f"The committed `registry-per-claim.md` is for snapshot `{sid}` and lists n {n} claims; the public "
+            f"`dataset.jsonl` of that snapshot {'has the same' if same_data else 'does not have the same'} sha256 as "
+            "this snapshot's."
+        )
+    lines = [
+        f"# Launch level and chain row before and after the switch, snapshot {facts['snapshot']}",
+        "",
+        "This file shows, for every completed claim of a public repository with a linked merged pull request in snapshot "
+        f"`{facts['snapshot']}`, the launch level and chain row the claim gave before the switch (its recorded complexity "
+        "word and recorded hours, as in `registry-per-claim.md`) beside what the adopted estimator gives now. Every number "
+        f"is computed by `.dev/estimation/tools/launch_before_after.py` from "
+        f"`.dev/estimation/dataset/{facts['snapshot']}/dataset.jsonl` and `{facts['table_path']}` (sha256 "
+        f"{facts['table_sha']}, adopted arm `{facts['adopted_arm']}`; its header `dataset_sha256` {same} the sha256 of "
+        "this snapshot's `dataset.jsonl`). The new word and hours come from the lookup script itself "
+        "(`scripts/estimate_lookup.py`, loaded by path: `check_table`, `owner_values`, `evaluate_class` and `_headline` "
+        f"with phase {PHASE}); the constants are those of `{facts['constants_path']}`.",
+        "",
+        *rules_section(facts),
+        "## Row count",
+        "",
+        f"Rows in this file: {len(rows)}. The `per_claim.py` generator lists every public record for which "
+        f"`per_claim.claim_row` returns a row; `claim_row` over the same public records of this snapshot gives "
+        f"{facts['generator_count']} rows. The two counts "
+        f"{'are equal' if len(rows) == facts['generator_count'] else 'differ'}. `per_claim.generate` was not run here, "
+        f"because it would overwrite `registry-per-claim.md`. {cross}",
+        "",
+        "## Rows of public repositories",
+        "",
+        *per_claim.md(
+            [
+                "Claim",
+                "Type",
+                "Old word",
+                "Old hours",
+                "Old level",
+                "Old chain row",
+                "New word",
+                "New hours",
+                "New level",
+                "New chain row",
+                "Changed",
+                "Note",
+            ],
+            body,
+        ),
+        "",
+        *counts_section(lookup, rows, facts),
+        *hidden_section(hidden, facts),
+        *thin_section(rows, hidden, facts),
+        *coordinator_section(hidden, facts),
+    ]
+    return "\n".join(lines).rstrip("\n") + "\n"
+
+
+# ---- files ----
+
+
+def main():
+    lookup = load_lookup()
+    folder, local = ESTIMATION / "dataset" / SNAPSHOT, ESTIMATION / "local" / SNAPSHOT
+    public, hidden_records = per_claim.load_side(folder), per_claim.load_side(local)
+    raw = TABLE.read_bytes()
+    rows = evaluate(lookup, public, raw, CONSTANTS, REPO)
+    hidden = evaluate(lookup, hidden_records, raw, CONSTANTS, REPO)
+    dataset_sha = sha256(folder / "dataset.jsonl")
+    found = committed_count(REGISTRY_PER_CLAIM.read_text(encoding="utf-8"))
+    committed = None
+    if found:
+        old = ESTIMATION / "dataset" / found[0] / "dataset.jsonl"
+        committed = (*found, old.is_file() and sha256(old) == dataset_sha)
+    facts = facts_for(
+        lookup,
+        raw,
+        CONSTANTS,
+        public,
+        hidden_records,
+        REBUILD.read_text(encoding="utf-8"),
+        committed,
+        dataset_sha,
+    )
+    if len(rows) != facts["generator_count"]:
+        raise BeforeAfterError(
+            f"{len(rows)} rows against {facts['generator_count']} rows of claim_row"
+        )
+    OUT.write_text(render(lookup, rows, hidden, facts), encoding="utf-8")
+    print(
+        f"wrote {rel(OUT)}: {len(rows)} public rows; per_claim.claim_row count {facts['generator_count']}"
+    )
+
+
+if __name__ == "__main__":
+    main()

diff --git a/.dev/estimation/tools/test_launch_before_after.py b/.dev/estimation/tools/test_launch_before_after.py
new file mode 100644
index 000000000..ce6c1dd23
--- /dev/null
+++ b/.dev/estimation/tools/test_launch_before_after.py
@@ -0,0 +1,221 @@
+"""Before-and-after launch levels: one fixture dataset run through the real lookup script (no real repository named)."""
+
+import hashlib
+import json
+from decimal import Decimal
+
+import pytest
+
+from tools import launch_before_after as lba
+
+PUBLIC = "example/public-fixture"
+HIDDEN = "example/hidden-fixture"
+CONSTANTS = {
+    "phase": 3,
+    "floor": 3,
+    "registry_path": "registry.json",
+    "primary_idle_s": 900,
+    "clock_end": "merge",
+    "band_simple_medium_h": 4,
+}
+REBUILD_TEXT = "\n".join(
+    [
+        "`uv run superclaude estimate rebuild fixture` (fixture).",
+        "superclaude.cli.estimate.rebuild.RebuildError: fixture refusal",
+        "The owner's coordinator decided on a fixture build.",
+        "Command: `uv run python -I fixture.py`.",
+        "- Public records: 6 included.",
+        "- Non-public records: 1 included.",
+        "- All records: 7 included.",
+    ]
+)
+
+
+def cls(issue_type, word, n, p50=None):
+    value = p50 if n else None
+    active = {
+        "n": n,
+        "min": value,
+        "p25": value,
+        "p50": value,
+        "p75": value,
+        "max": value,
+    }
+    return {
+        "issue_type": issue_type,
+        "complexity": word,
+        "n_records": n,
+        "by_threshold": [{"idle_seconds": 900, "active_hours": active}],
+    }
+
+
+# Feature, complex and pooled complex have a figure; Bug, complex is thin and falls to the
+# pooled class; Feature, not-complex has a figure below the band (it sets the hours, never the
+# word); Bug, not-complex is thin at both levels, so its rows rest on the recorded hours.
+CLASSES = [
+    cls("Feature", "complex", 3, 6),
+    cls("Feature", "not-complex", 3, 3),
+    cls("Bug", "complex", 1, 9),
+    cls(None, "complex", 4, 5),
+    cls("Bug", "not-complex", 1, 7),
+    cls(None, "not-complex", 2, 7),
+]
+
+
+def record(
+    number, issue_type, word, hours, structural, repo=PUBLIC, acquired=3, basis="paths"
+):
+    paths = {"acquired": acquired, "mapped": acquired, "ignored": 0, "unmapped": 0}
+    sub = {
+        "basis": basis,
+        "structural": structural,
+        "entry_count": 2 if structural == "complex" else 1,
+        "entries": [],
+        "flag_labels": [],
+        "unmapped_labels": [],
+        "prs": [{"check": "pass"}],
+        "paths": paths,
+    }
+    return {
+        "record_key": f"{repo}#{number}",
+        "repo": repo,
+        "issue_number": number,
+        "issue_type": issue_type,
+        "claim_complexity": word,
+        "claim_estimate_hours": hours,
+        "subsystems": sub,
+    }
+
+
+# 1 unchanged; 2 changed level (full to worktree); 3 band 4, recorded 8, class p50 3 gives
+# medium and 3 hours; 4 thin exact class, pooled p50 5; 5 thin class, recorded hours 2, band
+# gives simple; 6 zero paths, no class read; 7 no linked merged pull request, not a row.
+RECORDS = [
+    record(1, "Feature", "complex", 20, "complex"),
+    record(2, "Feature", "medium", 8, "complex"),
+    record(3, "Feature", "simple", 8, "not-complex"),
+    record(4, "Bug", "complex", 10, "complex"),
+    record(5, "Bug", "medium", 2, "not-complex"),
+    record(6, "Feature", "complex", 6, "not-complex", acquired=0),
+    record(7, "Feature", "complex", 6, None, basis="no-linked-pr"),
+]
+HIDDEN_RECORDS = [record(8, "Feature", "medium", 8, "complex", repo=HIDDEN)]
+
+
+@pytest.fixture
+def setup(tmp_path):
+    lookup = lba.load_lookup()
+    constants = tmp_path / "estimate.md"
+    block = json.dumps({"estimate_constants": CONSTANTS}, indent=2)
+    constants.write_text(f"# Constants\n\n```json\n{block}\n```\n", encoding="utf-8")
+    registry = tmp_path / "registry.json"
+    registry.write_text("{}", encoding="utf-8")
+    header = {
+        "schema_version": "1",
+        "snapshot_date": "2026-01-01",
+        "source_commit": "0" * 40,
+        "dataset_sha256": "fixture",
+        "registry_sha256": hashlib.sha256(registry.read_bytes()).hexdigest(),
+        "definitions_sha256": lookup.definitions_hash(
+            constants.read_text(encoding="utf-8")
+        ),
+        "repositories_covered": [PUBLIC],
+        "policies": {"idle_thresholds_s": [900]},
+        "adopted_arm": "class-median",
+    }
+    family = {
+        "class_key": ["issue_type", "complex_or_not_complex"],
+        "classes": CLASSES,
+        "ratios": [],
+    }
+    raw = json.dumps({"header": header, "families": [family]}).encode("utf-8")
+    return lookup, raw, constants, tmp_path
+
+
+def rows(setup, records=RECORDS):
+    lookup, raw, constants, root = setup
+    return {r["number"]: r for r in lba.evaluate(lookup, records, raw, constants, root)}
+
+
+def test_an_unchanged_row_keeps_its_level_and_chain(setup):
+    r = rows(setup)[1]
+    assert (r["word"], r["hours"], r["class_level"]) == ("complex", Decimal(6), "exact")
+    assert r["level"] == r["old_level"] == ("worktree", "complex feature")
+    assert r["chain"] == r["old_chain"] == "Feature, complex"
+    assert not r["level_changed"] and not r["chain_changed"]
+
+
+def test_a_structural_complex_word_changes_the_level_of_a_medium_feature(setup):
+    r = rows(setup)[2]
+    assert r["old_level"][0] == "full" and r["level"] == ("worktree", "complex feature")
+    assert (
+        r["level_changed"] and r["chain_changed"] and r["chain"] == "Feature, complex"
+    )
+
+
+def test_the_band_on_the_recorded_hours_gives_the_word_and_the_class_p50_gives_the_hours(
+    setup,
+):
+    got = rows(setup)
+    band = got[3]  # band 4, recorded 8, class p50 3
+    assert (band["word"], band["hours"], band["source"]) == (
+        "medium",
+        Decimal(3),
+        "class_p50",
+    )
+    assert (
+        band["chain"] == "Feature, medium"
+        and band["chain_changed"]
+        and not band["level_changed"]
+    )
+    low = got[5]  # recorded 2: at most the band
+    assert (low["word"], low["chain"]) == ("simple", "Bug, simple")
+    assert all(
+        r["word"] != "not-complex" and "simple or medium" not in r["chain"]
+        for r in got.values()
+    )
+
+
+def test_a_thin_exact_class_falls_to_the_pooled_class(setup):
+    r = rows(setup)[4]
+    assert (r["class_level"], r["n"], r["hours"]) == ("pooled", 4, Decimal(5))
+    assert "pooled class" in r["note"]
+
+
+def test_a_thin_class_uses_the_recorded_hours_and_is_marked(setup):
+    r = rows(setup)[5]
+    assert r["thin"] and (r["n"], r["pooled_n"]) == (1, 2)
+    assert (r["hours"], r["source"]) == (Decimal(2), "total") and lba.NO_FIGURE in r[
+        "note"
+    ]
+
+
+def test_zero_paths_read_no_class_and_keep_the_recorded_hours(setup):
+    r = rows(setup)[6]
+    assert r["zero_paths"] and r["class_level"] is None and r["n"] is None
+    # 6 hours, not the Feature, not-complex p50 of 3
+    assert (r["word"], r["hours"]) == ("medium", Decimal(6))
+    assert r["level"][0] == "full" and r["level_changed"]
+
+
+def test_the_file_counts_rows_like_claim_row_and_names_no_hidden_repository(setup):
+    lookup, raw, constants, root = setup
+    public = rows(setup)
+    hidden = lba.evaluate(lookup, HIDDEN_RECORDS, raw, constants, root)
+    assert [r["refusal"] for r in hidden] == ["repository not covered"]
+    facts = lba.facts_for(
+        lookup, raw, constants, RECORDS, HIDDEN_RECORDS, REBUILD_TEXT, None, "fixture"
+    )
+    assert len(public) == facts["generator_count"] == 6
+    text = lba.render(lookup, list(public.values()), hidden, facts)
+    assert (
+        "## What rests on thin data" in text
+        and "## Input for the coordinator's report" in text
+    )
+    assert "Class `Bug, not-complex`: exact n 1, pooled n 2, both below 3." in text
+    assert "> - Public records: 6 included." in text
+    assert (
+        "| Feature | complex | 3 | 6 |" in text
+        and "| all types (pooled) | complex | 4 | 5 |" in text
+    )
+    assert HIDDEN not in text and "`repository not covered`: 1" in text

diff --git a/.dev/estimation/evidence/launch-before-after.md b/.dev/estimation/evidence/launch-before-after.md
new file mode 100644
index 000000000..902b1c49c
--- /dev/null
+++ b/.dev/estimation/evidence/launch-before-after.md
@@ -0,0 +1,156 @@
+# Launch level and chain row before and after the switch, snapshot 941292874988
+
+This file shows, for every completed claim of a public repository with a linked merged pull request in snapshot `941292874988`, the launch level and chain row the claim gave before the switch (its recorded complexity word and recorded hours, as in `registry-per-claim.md`) beside what the adopted estimator gives now. Every number is computed by `.dev/estimation/tools/launch_before_after.py` from `.dev/estimation/dataset/941292874988/dataset.jsonl` and `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` (sha256 3ab2b665f91cb5f5a24f24e48e6f2c05f4abc991ae9f8e280693482ecb3bb321, adopted arm `class-median`; its header `dataset_sha256` equals the sha256 of this snapshot's `dataset.jsonl`). The new word and hours come from the lookup script itself (`scripts/estimate_lookup.py`, loaded by path: `check_table`, `owner_values`, `evaluate_class` and `_headline` with phase 3); the constants are those of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`.
+
+## How the new word and the new hours are made
+
+- New word: `_headline` gives `complex` when the structural word of the record's `subsystems` is `complex`. When it is `not-complex`, it gives `simple` when the recorded hours (`claim_estimate_hours`) are at most `band_simple_medium_h` (4) and `medium` above it. The class p50 never decides the word, and the new word is never the "simple or medium" row of `chain_row`. With no structural word or no recorded hours there is no new word: the recorded word is kept and the row says so.
+- Approximation: `_headline` compares the breakdown `Total:` of the estimate worker with the band. Past claims have no worker breakdown, so the recorded hours stand in for the breakdown `Total:`. This is an approximation, because the worker's `Total:` was never stored.
+- New hours: the active-hours p50 at 900 s of the exact class (issue type and structural word) when its n is at least 3 (the floor), else the p50 of the pooled class (all types, same word) when its n is at least 3, else the recorded hours, marked `no class figure; recorded hours used (past claims have no worker breakdown)`. n is the n of the figure at 900 s that `evaluate_class` returns, not `n_records`. The new hours set only the `Effort estimate:` and never the word.
+- Type: the GitHub issue type of the record is the type the lookup gets. For a claim with no issue type the lookup reads no exact class (the table's no-type row is never read by it) and goes to the pooled class. A type other than Feature or Bug gives `worktree` and no chain row, before and after.
+- Zero predicted paths: a record with zero predicted paths counts as `not-complex`, but the lookup returns before `evaluate_class` for it, so `_headline` keeps the Total, here the recorded hours, as the hours; its word follows the band rule above. The dataset does not mark these records: past claims hold no predicted paths at all, and `subsystems` has no zero-paths mark. The stand-in used here is a linked merged pull request whose paths number zero (`subsystems.paths.acquired` is 0). Records with no linked merged pull request are marked `no-linked-pr` (the table's class `no-paths`) and are not rows here. Counts of both are under Counts.
+- Table check: `check_table` runs for each repository as the lookup runs it. A repository the table does not cover is refused (`repository not covered`), and its claims get the recorded hours.
+- Launch level and chain row: `per_claim.launch_level(type, new word, new hours)` and `per_claim.chain_row(type, new word)`. A row is marked when its launch level (full or worktree) or its chain row changed.
+
+## Row count
+
+Rows in this file: 50. The `per_claim.py` generator lists every public record for which `per_claim.claim_row` returns a row; `claim_row` over the same public records of this snapshot gives 50 rows. The two counts are equal. `per_claim.generate` was not run here, because it would overwrite `registry-per-claim.md`. The committed `registry-per-claim.md` is for snapshot `4ee616f7a807` and lists n 50 claims; the public `dataset.jsonl` of that snapshot has the same sha256 as this snapshot's.
+
+## Rows of public repositories
+
+| Claim | Type | Old word | Old hours | Old level | Old chain row | New word | New hours | New level | New chain row | Changed | Note |
+| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+| ironbellyorg/ironclaude#289 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#290 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#315 | Bug | complex | 24 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#326 | Feature | complex | 40 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#331 | Feature | complex | 48 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#346 | none | complex | 24 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#352 | none | medium | 12 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 12 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#361 | none | complex | 24 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#375 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#384 | none | complex | 40 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#389 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#390 | none | complex | 10 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#393 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#394 | none | complex | 48 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#438 | none | complex | 18 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#440 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#441 | none | complex | 40 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#443 | none | medium | 6 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 6 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#450 | none | complex | 20 | worktree (could not read type, complexity or hours) | no row (type none) | medium | 20 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#454 | none | complex | 38 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#472 | none | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#473 | none | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | simple | 2 | worktree (could not read type, complexity or hours) | no row (type none) | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#504 | Feature | complex | 18 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#512 | Feature | complex | 12 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#517 | Bug | medium | 8 | full (bug) | Bug, medium | complex | 5.079722 | full (bug) | Bug, complex | CHAIN | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#597 | Bug | simple | 3 | full (bug) | Bug, simple | simple | 3 | full (bug) | Bug, simple | same | not-complex, recorded hours at most the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#599 | Feature | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#606 | Feature | complex | 56 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#610 | Task | simple | 2 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#624 | Feature | complex | 30 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#638 | Feature | complex | 14 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#651 | Feature | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | medium | 8 | full (simple or medium feature of 16 hours or less) | Feature, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#668 | Feature | complex | 18 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#669 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#676 | none | medium | 8 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#687 | Feature | complex | 30 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#698 | Bug | complex | 20 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#703 | Task | medium | 6 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#737 | Bug | medium | 6 | full (bug) | Bug, medium | complex | 5.079722 | full (bug) | Bug, complex | CHAIN | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#751 | Bug | medium | 8 | full (bug) | Bug, medium | medium | 8 | full (bug) | Bug, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#758 | Feature | simple | 3 | full (simple or medium feature of 16 hours or less) | Feature, simple | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#764 | Bug | complex | 18 | full (bug) | Bug, complex | complex | 5.079722 | full (bug) | Bug, complex | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#780 | Bug | medium | 8 | full (bug) | Bug, medium | medium | 8 | full (bug) | Bug, medium | same | not-complex, recorded hours above the band 4; no class figure; recorded hours used (past claims have no worker breakdown) |
+| ironbellyorg/ironclaude#826 | Feature | complex | 12 | worktree (complex feature) | Feature, complex | complex | 6.736667 | worktree (complex feature) | Feature, complex | same | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#834 | Feature | medium | 12 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#838 | none | complex | 32 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#848 | Feature | medium | 6 | full (simple or medium feature of 16 hours or less) | Feature, medium | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+| ironbellyorg/ironclaude#879 | none | complex | 12 | worktree (could not read type, complexity or hours) | no row (type none) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type none) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#922 | Task | simple | 3 | worktree (could not read type, complexity or hours) | no row (type Task) | complex | 5.079722 | worktree (could not read type, complexity or hours) | no row (type Task) | same | structural word complex; class p50 of the pooled class (all types), n 5 |
+| ironbellyorg/ironclaude#926 | Feature | simple | 3 | full (simple or medium feature of 16 hours or less) | Feature, simple | complex | 6.736667 | worktree (complex feature) | Feature, complex | LEVEL, CHAIN | structural word complex; class p50 of the exact class, n 3 |
+
+## Counts
+
+Public rows: 50. Changed launch level: 6. Changed chain row: 8. Both changed: 6. Unchanged: 42.
+
+New hours from a class p50: 38 (exact class 16, pooled class 22). Recorded hours used: 12. No recorded hours: 0. Recorded word kept for lack of a new word: 0.
+
+Zero predicted paths (stand-in: zero paths in the linked pull requests): 0 public rows. Public records with no linked merged pull request (not rows): 5.
+
+The class each key of the public rows resolves to:
+
+| Type | Structural word | Class used | n at 900 s (exact class when thin) | p50 (hours) | Rows |
+| --- | --- | --- | --- | --- | --- |
+| Bug | complex | pooled | 5 | 5.079722 | 5 |
+| Bug | not-complex | none (exact and pooled thin) | 1 | none | 3 |
+| Feature | complex | exact | 3 | 6.736667 | 16 |
+| Feature | not-complex | none (exact and pooled thin) | 0 | none | 2 |
+| Task | complex | pooled | 5 | 5.079722 | 3 |
+| none | complex | pooled | 5 | 5.079722 | 14 |
+| none | not-complex | none (exact and pooled thin) | 0 | none | 7 |
+
+## Non-public repositories (counts only)
+
+Records: 7. Rows (a linked merged pull request): 7. Changed launch level: 0. Changed chain row: 0. Rows whose table check was refused, by cause: `repository not covered`: 7. Rows that rest on the recorded hours: 7. Zero paths: 0. Records with no linked merged pull request: 0. No repository is named.
+
+## What rests on thin data
+
+- Class `Bug, not-complex`: exact n 1, pooled n 1, both below 3. Its 3 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#597, ironbellyorg/ironclaude#751, ironbellyorg/ironclaude#780.
+- Class `Feature, not-complex`: exact n 0, pooled n 1, both below 3. Its 2 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#651, ironbellyorg/ironclaude#669.
+- Class `none, not-complex`: exact n 0 (no issue type: the lookup reads no exact class), pooled n 1, both below 3. Its 7 rows rest on the recorded hours only (no class figure): ironbellyorg/ironclaude#352, ironbellyorg/ironclaude#393, ironbellyorg/ironclaude#440, ironbellyorg/ironclaude#443, ironbellyorg/ironclaude#450, ironbellyorg/ironclaude#472, ironbellyorg/ironclaude#473.
+
+Rows of non-public repositories that rest on the recorded hours only: 7 of 7 (counts only).
+
+## Input for the coordinator's report
+
+What `result.md` needs. Each part is generated from the file it names.
+
+### New coverage counts
+
+Copied unedited from `.dev/estimation/evidence/dataset-rebuild-20261203.md` (section "What the numbers say"):
+
+> - Public records: 55 included; `complete` 7, `partial` 16, `unavailable` 32. These are the same three counts as the old snapshot `4ee616f7a807` (7, 16, 32).
+> - Non-public records (bare counts, no repository named): 7 included; `complete` 0, `partial` 1, `unavailable` 6.
+> - All records: 62 included (55 public and 7 non-public, as in the old manifest); `complete` 7, `partial` 17, `unavailable` 38.
+
+### Final constants
+
+Read from the `estimate_constants` block of `src/superclaude/skills/sc-issue-protocol/refs/estimate.md`:
+
+| Key | Value |
+| --- | --- |
+| phase | `3` |
+| floor | `3` |
+| registry_path | `".dev/estimation/subsystems.json"` |
+| table_path | `"data/estimate-table.json"` |
+| primary_idle_s | `900` |
+| clock_end | `"merge"` |
+| band_simple_medium_h | `4` |
+| range_quantiles | `["p25", "p75"]` |
+| allowance_form | `"total_share"` |
+| allowance | `0` |
+
+### Classes that now have a figure
+
+Rows of the structural family of `src/superclaude/skills/sc-issue-protocol/data/estimate-table.json` whose active-hours figure at 900 s has n of at least the floor 3:
+
+| Type | Word | n | p50 (hours) |
+| --- | --- | --- | --- |
+| Feature | complex | 3 | 6.736667 |
+| all types (pooled) | complex | 5 | 5.079722 |
+
+### What the code refused
+
+Copied unedited from `.dev/estimation/evidence/dataset-rebuild-20261203.md`: the rebuild command, its refusal, the decision to build afresh and the fresh build that was used instead:
+
+> `uv run superclaude estimate rebuild 4af79006e845 --rescan-transcripts` (run from the repository root, 3 Dec 2026, about 20:49 UTC).
+
+> superclaude.cli.estimate.rebuild.RebuildError: the inputs read for the rebuild differ from the hashes of the first snapshot
+
+> The owner's coordinator decided on 3 Dec 2026 that a fresh build over the same raw pages is allowed. The refusal record above is kept as it was written (its "No coverage counts exist" line was true when written and is replaced by the counts below). The first snapshot, its manifests and `survey-local.json` were not edited.
+
+> Command: `uv run python -I ./artifacts/fresh-build.py` of the plan package (`.dev/tasks/to-do/TASK-WF-finishIssue721Th-20261203-205450/artifacts/fresh-build.py`), run from the repository root, 3 Dec 2026 about 21:00 UTC. It exited 0 and printed `new snapshot 941292874988; included 62, excluded 229`. It printed no refusal and no skipped-input message.
+
+In this run `check_table` refused the table for rows of non-public repositories: `repository not covered` for 7 rows (counts only). It refused no public row.


Codegraph context
index_state: fresh
checked_at: 2026-12-03T20:32:18Z
worktree_root: /home/coder/workspaces/worktrees/IronClaude/issue-721
projectPath: /home/coder/workspaces/worktrees/IronClaude/issue-721
call codegraph only when index_state: fresh, never to widen scope
Q2b: not run for this task (no source symbol changed).

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
