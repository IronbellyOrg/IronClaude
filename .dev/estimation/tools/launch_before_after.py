"""Write ``evidence/launch-before-after.md``: the launch level and chain row of past claims, before and after the switch.

Run from the repository root: ``uv run python -I .dev/estimation/tools/launch_before_after.py``.

For every completed claim of a public repository with a linked merged pull request in the snapshot, the file shows the
launch level and chain row the claim gave before (its recorded word and recorded hours, as ``registry-per-claim.md``
has them) beside what the adopted estimator gives now. The new word and hours come from the lookup script itself
(``estimate_lookup.py``, loaded by path): ``check_table``, ``owner_values``, ``evaluate_class`` and ``_headline``.
The launch level and chain row come from ``per_claim.launch_level`` and ``per_claim.chain_row``. Claims of non-public
repositories appear as counts only. ``per_claim.generate`` is never called: it would overwrite ``registry-per-claim.md``.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import sys
from collections import Counter
from decimal import Decimal
from pathlib import Path

try:
    from tools import per_claim
except ImportError:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools import per_claim

SNAPSHOT = "941292874988"
ESTIMATION = Path(__file__).resolve().parents[1]
REPO = ESTIMATION.parents[1]
SKILL = REPO / "src" / "superclaude" / "skills" / "sc-issue-protocol"
LOOKUP = SKILL / "scripts" / "estimate_lookup.py"
TABLE = SKILL / "data" / "estimate-table.json"
CONSTANTS = SKILL / "refs" / "estimate.md"
OUT = ESTIMATION / "evidence" / "launch-before-after.md"
REBUILD = ESTIMATION / "evidence" / "dataset-rebuild-20261203.md"
REGISTRY_PER_CLAIM = ESTIMATION / "evidence" / "registry-per-claim.md"
PHASE = 3
NO_FIGURE = (
    "no class figure; recorded hours used (past claims have no worker breakdown)"
)
# Lines copied unedited from the rebuild record: the coverage counts, then the refusal and the fresh build.
COVERAGE_LINES = ("- Public records:", "- Non-public records", "- All records:")
REFUSAL_LINES = (
    "`uv run superclaude estimate rebuild",
    "superclaude.cli.estimate.rebuild.RebuildError",
    "The owner's coordinator decided",
    "Command: `uv run python -I",
)


class BeforeAfterError(Exception):
    """An input the writer refuses."""


def load_lookup(path=LOOKUP):
    """The lookup script as a module (it is a script, not a package)."""
    spec = importlib.util.spec_from_file_location("estimate_lookup", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def rel(path):
    return Path(path).resolve().relative_to(REPO).as_posix()


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def recorded_hours(value):
    """The recorded hours as a Decimal; None when the record holds no single number."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    return Decimal(str(value))


def fmt(lookup, value):
    return "none" if value is None else lookup.format_decimal(lookup._dec(value))


# ---- the lookup, per repository and per record ----


def table_for(lookup, raw, repo, root, constants_text, block):
    """``(table, owner, refusal)`` as the lookup reads the table for ``repo`` (``check_table``, then ``owner_values``)."""
    try:
        table = lookup.check_table(
            raw, repo, str(root), constants_text, block.get("registry_path")
        )
    except lookup.TableError as exc:
        return None, lookup.owner_values(block, None), str(exc)
    return (
        table,
        lookup.owner_values(block, table["header"]["policies"]["idle_thresholds_s"]),
        None,
    )


def pooled_n(lookup, table, word, owner):
    """n of the pooled class (all types) of ``word``: the row ``evaluate_class`` reads at its pooled level."""
    pooled = next(
        (
            c
            for c in table["family"]["classes"]
            if c.get("complexity") == word and c.get("issue_type") is None
        ),
        None,
    )
    return lookup._evaluate_row(pooled, owner)["n"]


def compare(lookup, rec, old, table, owner, refusal):
    """One before-and-after row (a dict) for a record that ``per_claim.claim_row`` lists (``old`` is that row)."""
    sub, kind = rec["subsystems"], rec["issue_type"]
    word = sub["structural"]
    # Stand-in for zero predicted paths: the linked pull requests hold no path. _look_up returns before
    # evaluate_class for it, so _headline keeps the Total (here the recorded hours) as the hours.
    zero_paths = sub["paths"]["acquired"] == 0
    total = recorded_hours(rec["claim_estimate_hours"])
    evaluated = None
    if table is not None and word is not None and not zero_paths:
        evaluated = lookup.evaluate_class(table, kind, word, owner)
    new_word = hours = source = None
    # The lookup needs a breakdown Total; the recorded hours stand in for it.
    if total is not None:
        summary = f"- Effort estimate: {lookup.format_decimal(total)} hours\n- Complexity: {rec['claim_complexity']}\n"
        state = {"owner": owner, "evaluated": evaluated, "table": table}
        _text, headline = lookup._headline(PHASE, summary, total, word, state)
        new_word, source = headline["complexity"], headline["source"]
        hours = None if headline["hours"] is None else Decimal(headline["hours"])
    shown = new_word or old["recorded"]
    level, chain = (
        per_claim.launch_level(kind, shown, hours),
        per_claim.chain_row(kind, shown),
    )
    if new_word is None:
        word_note = (
            "no new word (no structural word or no recorded hours): recorded word kept"
        )
    elif word == lookup.NOT_COMPLEX:
        side = "at most" if total <= owner["band"] else "above"
        word_note = (
            f"not-complex, recorded hours {side} the band {fmt(lookup, owner['band'])}"
        )
    else:
        word_note = f"structural word {word}"
    if total is None:
        hours_note = "no recorded hours: the lookup has no Total to start from"
    elif source == "class_p50":
        where = (
            "exact class"
            if evaluated["level"] == "exact"
            else "pooled class (all types)"
        )
        hours_note = f"class p50 of the {where}, n {evaluated['n']}"
    elif refusal:
        hours_note = f"table refused ({refusal}); recorded hours used"
    elif zero_paths:
        hours_note = (
            "zero paths: the lookup stops before the class; recorded hours used"
        )
    else:
        hours_note = NO_FIGURE
    thin = evaluated is not None and evaluated["level"] is None
    figure = evaluated is not None and not evaluated["thin"]
    return {
        "claim": rec["record_key"],
        "repo": rec["repo"],
        "number": rec["issue_number"],
        "type": kind,
        "structural": word,
        "old_word": old["recorded"],
        "old_hours": rec["claim_estimate_hours"],
        "old_level": old["level_recorded"],
        "old_chain": old["row_recorded"],
        "word": shown,
        "word_kept": new_word is None,
        "hours": hours,
        "source": source,
        "level": level,
        "chain": chain,
        "level_changed": level[0] != old["level_recorded"][0],
        "chain_changed": chain != old["row_recorded"],
        "class_level": None if evaluated is None else evaluated["level"],
        "n": None if evaluated is None else evaluated["n"],
        "p50": evaluated["active"]["p50"] if figure else None,
        "pooled_n": pooled_n(lookup, table, word, owner) if thin else None,
        "thin": thin,
        "zero_paths": zero_paths,
        "refusal": refusal,
        "note": f"{word_note}; {hours_note}",
    }


def evaluate(lookup, records, raw, constants_path, root):
    """The before-and-after rows of the records ``per_claim.claim_row`` lists, in repository and issue order."""
    constants_text, block = lookup.load_constants(str(constants_path))
    tables, rows = {}, []
    for rec in records:
        old = per_claim.claim_row(rec)
        if old is None:
            continue
        if rec["repo"] not in tables:
            tables[rec["repo"]] = table_for(
                lookup, raw, rec["repo"], root, constants_text, block
            )
        rows.append(compare(lookup, rec, old, *tables[rec["repo"]]))
    return sorted(rows, key=lambda r: (r["repo"], r["number"]))


# ---- facts for the text ----


def copied(text, starts, source):
    """The one line of ``text`` that starts with each prefix, unedited; a missing or repeated line is refused."""
    out = []
    for start in starts:
        hits = [ln for ln in text.splitlines() if ln.startswith(start)]
        if len(hits) != 1:
            raise BeforeAfterError(
                f"{source}: expected one line starting {start!r}, found {len(hits)}"
            )
        out.append(hits[0])
    return out


def committed_count(text):
    """``(snapshot id, n)`` the committed ``registry-per-claim.md`` states for its per-claim table; None when absent."""
    sid = re.search(r"^# Registry per claim, snapshot (\S+)$", text, re.MULTILINE)
    n = re.search(
        r"^n (\d+) claims of public repositories with a linked merged pull request",
        text,
        re.MULTILINE,
    )
    return (sid.group(1), int(n.group(1))) if sid and n else None


def type_label(value):
    if value is None:
        return "all types (pooled)"
    return value if isinstance(value, str) else "no type (a row the lookup never reads)"


def facts_for(
    lookup,
    raw,
    constants_path,
    public,
    hidden_records,
    rebuild_text,
    committed,
    dataset_sha,
):
    """Everything the text needs besides the rows. ``committed`` is ``(snapshot id, n, same dataset)`` or None."""
    _text, block = lookup.load_constants(str(constants_path))
    table = lookup.parse_table(raw)
    owner = lookup.owner_values(block, table["header"]["policies"]["idle_thresholds_s"])
    figures = []
    for c in table["family"]["classes"]:
        ev = lookup._evaluate_row(c, owner)
        if not ev["thin"]:
            figures.append(
                [
                    type_label(c.get("issue_type")),
                    c.get("complexity"),
                    ev["n"],
                    fmt(lookup, ev["active"]["p50"]),
                ]
            )

    def no_pr(recs):
        return sum(
            (r.get("subsystems") or {}).get("basis") == "no-linked-pr" for r in recs
        )

    return {
        "snapshot": SNAPSHOT,
        "table_path": rel(TABLE),
        "table_sha": hashlib.sha256(raw).hexdigest(),
        "adopted_arm": table["header"]["adopted_arm"],
        "table_dataset_sha": table["header"]["dataset_sha256"],
        "dataset_sha": dataset_sha,
        "constants_path": rel(CONSTANTS),
        "constants": block,
        "floor": owner["floor"],
        "idle": owner["primary_idle_s"],
        "band": fmt(lookup, owner["band"]),
        "figures": figures,
        "generator_count": sum(1 for rec in public if per_claim.claim_row(rec)),
        "committed": committed,
        "public_no_pr": no_pr(public),
        "hidden_records": len(hidden_records),
        "hidden_no_pr": no_pr(hidden_records),
        "rebuild_path": rel(REBUILD),
        "coverage": copied(rebuild_text, COVERAGE_LINES, rel(REBUILD)),
        "refusals": copied(rebuild_text, REFUSAL_LINES, rel(REBUILD)),
    }


# ---- text ----


def changed(r):
    return (
        ", ".join(
            name
            for name, hit in (
                ("LEVEL", r["level_changed"]),
                ("CHAIN", r["chain_changed"]),
            )
            if hit
        )
        or "same"
    )


def class_used(r):
    if r["refusal"]:
        return "not read (table refused)"
    if r["zero_paths"]:
        return "not read (zero paths)"
    if r["class_level"] is None and r["n"] is None:
        return "not read (no structural word)"
    return r["class_level"] or "none (exact and pooled thin)"


def rules_section(facts):
    band, floor, idle = facts["band"], facts["floor"], facts["idle"]
    return [
        "## How the new word and the new hours are made",
        "",
        f"- New word: `_headline` gives `complex` when the structural word of the record's `subsystems` is `complex`. When "
        f"it is `not-complex`, it gives `simple` when the recorded hours (`claim_estimate_hours`) are at most "
        f"`band_simple_medium_h` ({band}) and `medium` above it. The class p50 never decides the word, and the new word is "
        'never the "simple or medium" row of `chain_row`. With no structural word or no recorded hours there is no new '
        "word: the recorded word is kept and the row says so.",
        "- Approximation: `_headline` compares the breakdown `Total:` of the estimate worker with the band. Past claims have "
        "no worker breakdown, so the recorded hours stand in for the breakdown `Total:`. This is an approximation, because "
        "the worker's `Total:` was never stored.",
        f"- New hours: the active-hours p50 at {idle} s of the exact class (issue type and structural word) when its n is "
        f"at least {floor} (the floor), else the p50 of the pooled class (all types, same word) when its n is at least "
        f"{floor}, else the recorded hours, marked `{NO_FIGURE}`. n is the n of the figure at {idle} s that "
        "`evaluate_class` returns, not `n_records`. The new hours set only the `Effort estimate:` and never the word.",
        "- Type: the GitHub issue type of the record is the type the lookup gets. For a claim with no issue type the lookup "
        "reads no exact class (the table's no-type row is never read by it) and goes to the pooled class. A type other "
        "than Feature or Bug gives `worktree` and no chain row, before and after.",
        "- Zero predicted paths: a record with zero predicted paths counts as `not-complex`, but the lookup returns before "
        "`evaluate_class` for it, so `_headline` keeps the Total, here the recorded hours, as the hours; its word follows "
        "the band rule above. The dataset does not mark these records: past claims hold no predicted paths at all, and "
        "`subsystems` has no zero-paths mark. The stand-in used here is a linked merged pull request whose paths number "
        "zero (`subsystems.paths.acquired` is 0). Records with no linked merged pull request are marked `no-linked-pr` "
        "(the table's class `no-paths`) and are not rows here. Counts of both are under Counts.",
        "- Table check: `check_table` runs for each repository as the lookup runs it. A repository the table does not "
        "cover is refused (`repository not covered`), and its claims get the recorded hours.",
        "- Launch level and chain row: `per_claim.launch_level(type, new word, new hours)` and "
        "`per_claim.chain_row(type, new word)`. A row is marked when its launch level (full or worktree) or its chain row "
        "changed.",
        "",
    ]


def counts_section(lookup, rows, facts):
    groups = Counter(
        (
            r["type"] or "none",
            r["structural"],
            class_used(r),
            "-" if r["n"] is None else r["n"],
            fmt(lookup, r["p50"]),
        )
        for r in rows
    )
    from_class = [r for r in rows if r["source"] == "class_p50"]
    lines = [
        "## Counts",
        "",
        f"Public rows: {len(rows)}. Changed launch level: {sum(r['level_changed'] for r in rows)}. Changed chain row: "
        f"{sum(r['chain_changed'] for r in rows)}. Both changed: "
        f"{sum(r['level_changed'] and r['chain_changed'] for r in rows)}. Unchanged: "
        f"{sum(not (r['level_changed'] or r['chain_changed']) for r in rows)}.",
        "",
        f"New hours from a class p50: {len(from_class)} (exact class "
        f"{sum(r['class_level'] == 'exact' for r in from_class)}, pooled class "
        f"{sum(r['class_level'] == 'pooled' for r in from_class)}). Recorded hours used: "
        f"{sum(r['source'] == 'total' for r in rows)}. No recorded hours: {sum(r['source'] is None for r in rows)}. "
        f"Recorded word kept for lack of a new word: {sum(r['word_kept'] for r in rows)}.",
        "",
        f"Zero predicted paths (stand-in: zero paths in the linked pull requests): {sum(r['zero_paths'] for r in rows)} "
        f"public rows. Public records with no linked merged pull request (not rows): {facts['public_no_pr']}.",
        "",
        "The class each key of the public rows resolves to:",
        "",
        *per_claim.md(
            [
                "Type",
                "Structural word",
                "Class used",
                f"n at {facts['idle']} s (exact class when thin)",
                "p50 (hours)",
                "Rows",
            ],
            [
                [*key, count]
                for key, count in sorted(groups.items(), key=lambda kv: str(kv[0]))
            ],
        ),
        "",
    ]
    return lines


def hidden_section(hidden, facts):
    causes = Counter(r["refusal"] for r in hidden if r["refusal"])
    refused = (
        "; ".join(f"`{cause}`: {n}" for cause, n in sorted(causes.items())) or "none"
    )
    return [
        "## Non-public repositories (counts only)",
        "",
        f"Records: {facts['hidden_records']}. Rows (a linked merged pull request): {len(hidden)}. Changed launch level: "
        f"{sum(r['level_changed'] for r in hidden)}. Changed chain row: {sum(r['chain_changed'] for r in hidden)}. "
        f"Rows whose table check was refused, by cause: {refused}. Rows that rest on the recorded hours: "
        f"{sum(r['source'] == 'total' for r in hidden)}. Zero paths: {sum(r['zero_paths'] for r in hidden)}. Records "
        f"with no linked merged pull request: {facts['hidden_no_pr']}. No repository is named.",
        "",
    ]


def thin_section(rows, hidden, facts):
    floor = facts["floor"]
    lines = ["## What rests on thin data", ""]
    groups = {}
    for r in rows:
        if r["thin"]:
            groups.setdefault(
                (r["type"] or "none", r["structural"], r["n"], r["pooled_n"]), []
            ).append(r)
    for (kind, word, exact_n, pool_n), members in sorted(
        groups.items(), key=lambda kv: str(kv[0])
    ):
        lines.append(
            f"- Class `{kind}, {word}`: exact n {exact_n}"
            + (
                " (no issue type: the lookup reads no exact class)"
                if kind == "none"
                else ""
            )
            + f", pooled n {pool_n}, both below {floor}. Its "
            f"{len(members)} rows rest on the recorded hours only (no class figure): "
            + ", ".join(r["claim"] for r in members)
            + "."
        )
    zero = [r for r in rows if r["zero_paths"]]
    if zero:
        lines.append(
            f"- Zero paths, no class read: {len(zero)} rows rest on the recorded hours only: "
            + ", ".join(r["claim"] for r in zero)
            + "."
        )
    if len(lines) == 2:
        lines.append("No public row rests on thin data.")
    lines += [
        "",
        f"Rows of non-public repositories that rest on the recorded hours only: "
        f"{sum(r['source'] == 'total' for r in hidden)} of {len(hidden)} (counts only).",
        "",
    ]
    return lines


def coordinator_section(hidden, facts):
    causes = Counter(r["refusal"] for r in hidden if r["refusal"])
    this_run = (
        "; ".join(f"`{cause}` for {n} rows" for cause, n in sorted(causes.items()))
        or "nothing"
    )
    lines = [
        "## Input for the coordinator's report",
        "",
        "What `result.md` needs. Each part is generated from the file it names.",
        "",
        "### New coverage counts",
        "",
        f'Copied unedited from `{facts["rebuild_path"]}` (section "What the numbers say"):',
        "",
        *[f"> {ln}" for ln in facts["coverage"]],
        "",
        "### Final constants",
        "",
        f"Read from the `estimate_constants` block of `{facts['constants_path']}`:",
        "",
        *per_claim.md(
            ["Key", "Value"],
            [[k, f"`{json.dumps(v)}`"] for k, v in facts["constants"].items()],
        ),
        "",
        "### Classes that now have a figure",
        "",
        f"Rows of the structural family of `{facts['table_path']}` whose active-hours figure at {facts['idle']} s has n of "
        f"at least the floor {facts['floor']}:",
        "",
    ]
    if facts["figures"]:
        lines += per_claim.md(["Type", "Word", "n", "p50 (hours)"], facts["figures"])
    else:
        lines.append("None.")
    lines += [
        "",
        "### What the code refused",
        "",
        f"Copied unedited from `{facts['rebuild_path']}`: the rebuild command, its refusal, the decision to build afresh "
        "and the fresh build that was used instead:",
        "",
        *[part for ln in facts["refusals"] for part in (f"> {ln}", "")],
        f"In this run `check_table` refused the table for rows of non-public repositories: {this_run} (counts only). "
        "It refused no public row.",
        "",
    ]
    return lines


def render(lookup, rows, hidden, facts):
    """The text of ``launch-before-after.md``. ``hidden`` (rows of non-public repositories) appears as counts only."""
    refused = [r["refusal"] for r in rows if r["refusal"]]
    if refused:  # every public row is shown, so a refusal here would leave the file without new figures
        raise BeforeAfterError(
            f"check_table refused the table for a public repository: {refused[0]}"
        )
    same = (
        "equals"
        if facts["table_dataset_sha"] == facts["dataset_sha"]
        else "differs from"
    )
    body = [
        [
            r["claim"],
            r["type"] or "none",
            r["old_word"] or "none",
            "none" if r["old_hours"] is None else r["old_hours"],
            per_claim.level_text(r["old_level"]),
            r["old_chain"],
            r["word"] + (" (recorded word kept)" if r["word_kept"] else ""),
            fmt(lookup, r["hours"]),
            per_claim.level_text(r["level"]),
            r["chain"],
            changed(r),
            r["note"],
        ]
        for r in rows
    ]
    committed = facts["committed"]
    if committed is None:
        cross = "The committed `registry-per-claim.md` states no per-claim count that could be read."
    else:
        sid, n, same_data = committed
        cross = (
            f"The committed `registry-per-claim.md` is for snapshot `{sid}` and lists n {n} claims; the public "
            f"`dataset.jsonl` of that snapshot {'has the same' if same_data else 'does not have the same'} sha256 as "
            "this snapshot's."
        )
    lines = [
        f"# Launch level and chain row before and after the switch, snapshot {facts['snapshot']}",
        "",
        "This file shows, for every completed claim of a public repository with a linked merged pull request in snapshot "
        f"`{facts['snapshot']}`, the launch level and chain row the claim gave before the switch (its recorded complexity "
        "word and recorded hours, as in `registry-per-claim.md`) beside what the adopted estimator gives now. Every number "
        f"is computed by `.dev/estimation/tools/launch_before_after.py` from "
        f"`.dev/estimation/dataset/{facts['snapshot']}/dataset.jsonl` and `{facts['table_path']}` (sha256 "
        f"{facts['table_sha']}, adopted arm `{facts['adopted_arm']}`; its header `dataset_sha256` {same} the sha256 of "
        "this snapshot's `dataset.jsonl`). The new word and hours come from the lookup script itself "
        "(`scripts/estimate_lookup.py`, loaded by path: `check_table`, `owner_values`, `evaluate_class` and `_headline` "
        f"with phase {PHASE}); the constants are those of `{facts['constants_path']}`.",
        "",
        *rules_section(facts),
        "## Row count",
        "",
        f"Rows in this file: {len(rows)}. The `per_claim.py` generator lists every public record for which "
        f"`per_claim.claim_row` returns a row; `claim_row` over the same public records of this snapshot gives "
        f"{facts['generator_count']} rows. The two counts "
        f"{'are equal' if len(rows) == facts['generator_count'] else 'differ'}. `per_claim.generate` was not run here, "
        f"because it would overwrite `registry-per-claim.md`. {cross}",
        "",
        "## Rows of public repositories",
        "",
        *per_claim.md(
            [
                "Claim",
                "Type",
                "Old word",
                "Old hours",
                "Old level",
                "Old chain row",
                "New word",
                "New hours",
                "New level",
                "New chain row",
                "Changed",
                "Note",
            ],
            body,
        ),
        "",
        *counts_section(lookup, rows, facts),
        *hidden_section(hidden, facts),
        *thin_section(rows, hidden, facts),
        *coordinator_section(hidden, facts),
    ]
    return "\n".join(lines).rstrip("\n") + "\n"


# ---- files ----


def main():
    lookup = load_lookup()
    folder, local = ESTIMATION / "dataset" / SNAPSHOT, ESTIMATION / "local" / SNAPSHOT
    public, hidden_records = per_claim.load_side(folder), per_claim.load_side(local)
    raw = TABLE.read_bytes()
    rows = evaluate(lookup, public, raw, CONSTANTS, REPO)
    hidden = evaluate(lookup, hidden_records, raw, CONSTANTS, REPO)
    dataset_sha = sha256(folder / "dataset.jsonl")
    found = committed_count(REGISTRY_PER_CLAIM.read_text(encoding="utf-8"))
    committed = None
    if found:
        old = ESTIMATION / "dataset" / found[0] / "dataset.jsonl"
        committed = (*found, old.is_file() and sha256(old) == dataset_sha)
    facts = facts_for(
        lookup,
        raw,
        CONSTANTS,
        public,
        hidden_records,
        REBUILD.read_text(encoding="utf-8"),
        committed,
        dataset_sha,
    )
    if len(rows) != facts["generator_count"]:
        raise BeforeAfterError(
            f"{len(rows)} rows against {facts['generator_count']} rows of claim_row"
        )
    OUT.write_text(render(lookup, rows, hidden, facts), encoding="utf-8")
    print(
        f"wrote {rel(OUT)}: {len(rows)} public rows; per_claim.claim_row count {facts['generator_count']}"
    )


if __name__ == "__main__":
    main()
