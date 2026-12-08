"""Write ``evidence/registry-per-claim.md`` and its local twin from a snapshot built with the draft registry.

Run from the repository root: ``uv run python -I .dev/estimation/tools/per_claim.py <snapshot id>``.

The committed file lists, for every completed claim of a public repository with a linked merged pull request, the
entry count, the recorded complexity word, the structural word (``classify_paths.py``), and the launch level and chain
row each word gives today. For a non-public repository it holds counts only; its per-claim rows go to
``local/evidence/registry-per-claim-local.md`` (never committed). Every number in either file is computed here from the
snapshot; none is typed. The launch level and chain rows are taken from the installed issue protocol skill
(``refs/claim.md`` Wave 5 step 3 and ``refs/chains.md``), which the file quotes; a mapping the skill does not give is
labelled as such in the output.
"""
from __future__ import annotations

import hashlib
import json
import sys
from decimal import Decimal
from pathlib import Path

try:
    from tools import build_dataset, classify_paths, rebuild, table, visibility
except ImportError:  # run as a script
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools import build_dataset, classify_paths, rebuild, table, visibility

SKILL_REFS = Path.home() / ".claude" / "skills" / "sc-issue-protocol" / "refs"
RECORDED_WORDS = ("simple", "medium", "complex")
TYPES = ("feature", "bug")
HOURS_LIMIT = Decimal(16)  # claim.md Wave 5 step 3: "effort is 16 hours or less"
NOT_COMPLEX_ROW = "simple or medium (the skill has no row for not-complex)"
SHARE = Decimal("0.01")


class PerClaimError(Exception):
    """A snapshot the per-claim writer refuses."""


# ---- the skill's rules ----

def launch_level(issue_type, word, hours):
    """``(level, reason)`` by claim.md Wave 5 step 3 for a type, a complexity word and an effort in hours.

    ``not-complex`` stands for ``simple`` or ``medium``: the rule treats both alike (the skill has no word not-complex).
    """
    kind = (issue_type or "").lower()
    readable = kind in TYPES and word in (*RECORDED_WORDS, classify_paths.NOT_COMPLEX) and hours is not None
    if not readable:
        return "worktree", "could not read type, complexity or hours"
    if kind == "bug":
        return "full", "bug"
    if word == "complex":
        return "worktree", "complex feature"
    if hours > HOURS_LIMIT:
        return "worktree", "feature over 16 hours"
    return "full", "simple or medium feature of 16 hours or less"


def chain_row(issue_type, word):
    """The chains.md default row for a type and a word (rows exist for Feature and Bug and for simple, medium, complex)."""
    kind = (issue_type or "").lower()
    if kind not in TYPES:
        return f"no row (type {issue_type or 'none'})"
    name = kind.capitalize()
    if word in RECORDED_WORDS:
        return f"{name}, {word}"
    if word == classify_paths.NOT_COMPLEX:
        return f"{name}, {NOT_COMPLEX_ROW}"
    return "no row (word not readable)"


def quotes(skill_dir):
    """Verbatim lines the file quotes from the skill, with the sha256 of each source file; None when unreadable."""
    skill_dir = Path(skill_dir)
    try:
        claim = (skill_dir / "claim.md").read_bytes()
        chains = (skill_dir / "chains.md").read_bytes()
    except OSError:
        return None
    claim_lines = claim.decode("utf-8").splitlines()
    chain_lines = chains.decode("utf-8").splitlines()

    def pick(lines, start):
        return [ln.rstrip() for ln in lines if ln.startswith(start)]

    return {"rubric": pick(claim_lines, "| complex |"), "level": pick(claim_lines, "3. Resolve the level"),
            "rows": [ln.rstrip() for ln in chain_lines if ln.startswith(("| Feature, ", "| Bug, "))],
            "claim_sha256": hashlib.sha256(claim).hexdigest(), "chains_sha256": hashlib.sha256(chains).hexdigest(),
            "claim_path": shown(skill_dir / "claim.md"), "chains_path": shown(skill_dir / "chains.md")}


def shown(path):
    """A path with the home folder written as ``~`` so the committed text does not depend on the host."""
    return str(path).replace(str(Path.home()), "~", 1)


# ---- rows ----

def differs(recorded, structural):
    """True when the recorded word and the structural word disagree (complex against complex, simple or medium against not-complex)."""
    return (recorded == "complex") != (structural == classify_paths.COMPLEX)


def claim_row(rec):
    """One per-claim row (a dict) of a record with a linked merged pull request, or None."""
    sub = rec.get("subsystems")
    if not sub or sub["basis"] == "no-linked-pr":
        return None
    hours = rec["claim_estimate_hours"]
    recorded, structural = rec["claim_complexity"], sub["structural"]
    return {
        "claim": rec["record_key"], "repo": rec["repo"], "number": rec["issue_number"], "type": rec["issue_type"],
        "entry_count": sub["entry_count"], "entries": sub["entries"], "recorded": recorded, "structural": structural,
        "differs": differs(recorded, structural), "truncated": sub["basis"] == "files-truncated",
        "level_recorded": launch_level(rec["issue_type"], recorded, hours),
        "level_structural": launch_level(rec["issue_type"], structural, hours),
        "row_recorded": chain_row(rec["issue_type"], recorded), "row_structural": chain_row(rec["issue_type"], structural),
        "paths": sub["paths"], "checks": [p["check"] for p in sub["prs"]], "unmapped_labels": sub["unmapped_labels"],
        "flag_labels": sub["flag_labels"],
    }


def percent(part, total):
    return "n/a" if not total else f"{(Decimal(part) * 100 / Decimal(total)).quantize(SHARE)} percent"


def md(headers, rows):
    return table.md(headers, rows)


def label_counts(raw_folders):
    """``{label name: number of issues}`` over every stored issue of the given raw folders, and the issue total."""
    counts, total = {}, 0
    for folder in raw_folders:
        for labels in rebuild.issue_labels(folder).values():
            total += 1
            for name in set(labels):
                counts[name] = counts.get(name, 0) + 1
    return counts, total


# ---- text ----

def repo_totals(rows):
    paths = {k: sum(r["paths"][k] for r in rows) for k in ("acquired", "mapped", "ignored", "unmapped")}
    checks = [c for r in rows for c in r["checks"]]
    return paths, {k: checks.count(k) for k in (classify_paths.PASS, classify_paths.FAIL, classify_paths.TRUNCATED)}


def level_text(pair):
    return f"{pair[0]} ({pair[1]})"


def claim_table(rows):
    body = [[r["claim"], r["type"] or "none", r["entry_count"], r["recorded"] or "none", r["structural"],
             "DIFFERS" if r["differs"] else "same", level_text(r["level_recorded"]), level_text(r["level_structural"]),
             r["row_recorded"], r["row_structural"]] for r in sorted(rows, key=lambda x: (x["repo"], x["number"]))]
    return md(["Claim", "Type", "Entries", "Recorded word", "Structural word", "Words", "Launch level, recorded word",
               "Launch level, structural word", "Chain row, recorded word", "Chain row, structural word"], body)


def skill_section(q, skill_dir):
    lines = ["## Where the launch level, the chain row and the flag come from", ""]
    if q is None:
        return lines + [f"UNVERIFIED: the installed skill files under {skill_dir} could not be read, so nothing is quoted. "
                        "The mapping coded in per_claim.py is used as it stands.", ""]
    lines += [f"Read from `{q['claim_path']}` (sha256 {q['claim_sha256']}) and `{q['chains_path']}` (sha256 {q['chains_sha256']}). "
              "The recorded complexity word is the word the claim comment holds (`simple`, `medium` or `complex`). "
              "The skill's rubric row for it, verbatim:", ""]
    lines += [f"> {ln}" for ln in q["rubric"]] or ["> UNVERIFIED: the rubric row was not found in the file."]
    lines += ["", "The rule that turns the type, the complexity word and the effort estimate into a launch level (Wave 5 step 3), verbatim:", ""]
    lines += [f"> {ln}" for ln in q["level"]] or ["> UNVERIFIED: step 3 was not found in the file."]
    lines += ["", "The default chain rows (`refs/chains.md`), verbatim (the chain column is cut to the row name and tier line here; "
              "the file has the full chains):", ""]
    lines += [f"> {ln.split('|')[1].strip()} | {ln.split('|')[2].strip()}" for ln in q["rows"]] or ["> UNVERIFIED: no row found."]
    return lines + ["", "How the structural word is mapped onto these rules, and where the skill gives no mapping:", "",
                    "- The skill's launch rule reads the type, the complexity word and the hours. A launch level for the structural "
                    "word uses the same rule with the structural word in place of the recorded word. The skill has no word "
                    "`not-complex`; it is treated as `simple` or `medium`, which the launch rule treats alike.",
                    "- Chain rows exist for the types Feature and Bug and the words simple, medium and complex. The structural word "
                    "`complex` gives the row of that word. The word `not-complex` gives no single row: it stands for two rows, "
                    "simple or medium, and the file says so instead of picking one. This mapping cannot be taken from the skill.",
                    "- A type other than Feature or Bug (Task, or no type) is not one of the allowed words, so the rule gives "
                    "`worktree` and there is no chain row. A claim whose effort is a range has no single number of hours and "
                    "also gives `worktree`.",
                    "- The effort in hours is the claim-time estimate in the record, and the type is the GitHub issue type in the record. "
                    "The skill's rule reads both from the issue summary, which the dataset does not hold, so an issue with no GitHub "
                    "issue type shows type none here and gets `worktree`, which can differ from the level the skill gave at the time.", ""]


def flag_section(counts, total, flagged_public, flagged_nonpublic, nonpublic_claims):
    names = ", ".join(classify_paths.FLAG_LABELS)
    lines = ["## Source of the security and data-migration flag (UNVERIFIED)", "",
             f"The flag is read from the issue labels {names}. UNVERIFIED: the skill's rubric says \"a security or data-migration "
             "change\" but names no label, so these two label names are an assumption until Clay or the owner confirms them. "
             f"The raw data of the public repositories holds {total} issues; the labels on them are:", ""]
    lines += md(["Label", "Issues"], [[k, v] for k, v in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))]) if counts else ["No label."]
    lines += ["", f"Issues of public repositories that carry one of the two labels: {sum(counts.get(n, 0) for n in classify_paths.FLAG_LABELS)}; "
              f"claims in this table whose flag is set: {flagged_public}. Claims of non-public repositories whose flag is set: "
              f"{flagged_nonpublic} of {nonpublic_claims} (counts only).", ""]
    return lines


def counts_section(rows):
    paths, checks = repo_totals(rows)
    cross = {(w, s): sum(1 for r in rows if r["recorded"] == w and r["structural"] == s)
             for w in (*RECORDED_WORDS, None) for s in (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX)}
    differ = [r for r in rows if r["differs"]]
    lines = ["## Counts for public repositories", "",
             f"Claims with a linked merged pull request: {len(rows)}. Structural word `complex`: "
             f"{sum(r['structural'] == classify_paths.COMPLEX for r in rows)}; `not-complex`: "
             f"{sum(r['structural'] == classify_paths.NOT_COMPLEX for r in rows)}. Recorded word `complex`: "
             f"{sum(r['recorded'] == 'complex' for r in rows)}. Claims where the two words differ: {len(differ)} "
             "(complex against complex, and simple or medium against not-complex, count as the same word).", "",
             *md(["Recorded word", "Structural not-complex", "Structural complex"],
                 [[w or "none", cross[(w, classify_paths.NOT_COMPLEX)], cross[(w, classify_paths.COMPLEX)]]
                  for w in (*RECORDED_WORDS, None) if any(cross[(w, s)] for s in (classify_paths.NOT_COMPLEX, classify_paths.COMPLEX))]),
             "", f"Paths of these claims' pull requests: {paths['acquired']} acquired; {paths['mapped']} mapped to an entry "
             f"({percent(paths['mapped'], paths['acquired'])}); {paths['ignored']} ignored under `.dev/` or `.claude/` "
             f"({percent(paths['ignored'], paths['acquired'])}); {paths['unmapped']} unmapped "
             f"({percent(paths['unmapped'], paths['acquired'])}). Accounting check per pull request (mapped plus ignored plus "
             f"unmapped equals acquired): {checks['pass']} pass, {checks['fail']} fail, {checks['truncated']} counted separately "
             "because their file list is truncated (not counted as passing).", ""]
    unmapped = {}
    for r in rows:
        for label in r["unmapped_labels"]:
            unmapped[label] = unmapped.get(label, 0) + 1
    lines.append("Unmapped paths by top folder (claims that touch one): " + (
        "; ".join(f"{k} {v}" for k, v in sorted(unmapped.items())) or "none") + ".")
    return lines + [""]


def one_entry_section(rows):
    chosen = sorted((r for r in rows if r["recorded"] == "complex" and r["entry_count"] == 1), key=lambda r: (r["repo"], r["number"]))
    lines = ["## Completed complex claims whose paths map to one entry", "",
             f"Fixed list for this snapshot: claims of public repositories whose recorded word is `complex` and whose paths "
             f"touch exactly one entry. n {len(chosen)} of {sum(r['recorded'] == 'complex' for r in rows)} recorded complex claims "
             "with a linked merged pull request.", ""]
    if chosen:
        lines += md(["Claim", "Entry", "Structural word"], [[r["claim"], r["entries"][0], r["structural"]] for r in chosen]) + [""]
    return lines


def differ_section(rows):
    differ = [r for r in rows if r["differs"]]
    lines = ["## Claims where the structural word differs from the recorded word", "",
             f"n {len(differ)} of {len(rows)}. Each is also marked DIFFERS in the table below; none is left out.", ""]
    if differ:
        lines += md(["Claim", "Entries", "Recorded word", "Structural word"],
                    [[r["claim"], r["entry_count"], r["recorded"] or "none", r["structural"]]
                     for r in sorted(differ, key=lambda x: (x["repo"], x["number"]))]) + [""]
    return lines


def nonpublic_counts(by_repo):
    """One row for all non-public repositories together: counts only, no repository name
    (the project's repository is public, so a committed file never names a non-public one)."""
    total = [0, 0, 0, 0, 0]
    for recs in by_repo.values():
        linked = [r for r in (claim_row(x) for x in recs) if r]
        paths, _ = repo_totals(linked)
        for i, n in enumerate((len(recs), len(linked), paths["mapped"], paths["ignored"], paths["unmapped"])):
            total[i] += n
    return [[visibility.NON_PUBLIC_AGGREGATE, *total]]


def render(public, nonpublic, manifest, registry_hash, counts, total_issues, quoted, skill_dir, local=False):
    """The text of the committed file, or of the local file when ``local`` (per-claim rows of non-public repositories)."""
    rows = [r for r in (claim_row(x) for x in public) if r]
    by_repo = {}
    for rec in nonpublic:
        by_repo.setdefault(rec["repo"], []).append(rec)
    sid = manifest["snapshot_id"]
    if local:
        lines = [f"# Registry per claim, non-public repositories (local only), snapshot {sid}", "",
                 "This file is local only and is never committed (it sits under `.dev/estimation/local/`). It holds the per-claim rows "
                 "of non-public repositories; the committed `registry-per-claim.md` holds counts only for them. Columns are as "
                 "in the committed file; the structural word and the launch level and chain rows follow the same rules.", ""]
        for repo, recs in sorted(by_repo.items()):
            linked = [r for r in (claim_row(x) for x in recs) if r]
            lines += [f"## {repo}", "", f"Claims with a linked merged pull request: {len(linked)} of {len(recs)} records.", "",
                      *claim_table(linked), ""]
        return "\n".join(lines).rstrip("\n") + "\n"
    lines = [f"# Registry per claim, snapshot {sid}", "",
             f"This file compares, for every completed claim of a public repository with a linked merged pull request, the "
             f"recorded complexity word with the structural word of the draft subsystem registry "
             f"(`.dev/estimation/subsystems.json`, sha256 {registry_hash}). The registry is a draft proposal for Clay, and the "
             "granularity of the registry decides routes: the structural word is `complex` when two or more entries are touched "
             "or the security or data-migration flag is set. No complexity cutoff, band or floor is chosen here. The structural word "
             "is shown beside the recorded word; it replaces nothing. Every number is computed from the dataset of the snapshot by "
             "`.dev/estimation/tools/per_claim.py`.", "",
             *skill_section(quoted, skill_dir),
             *flag_section(counts, total_issues, sum(1 for r in rows if r["flag_labels"]),
                           sum(1 for rs in by_repo.values() for x in rs if (x.get("subsystems") or {}).get("flag_labels")),
                           sum(len(rs) for rs in by_repo.values())),
             *counts_section(rows), *one_entry_section(rows), *differ_section(rows)]
    if by_repo:
        lines += ["## Non-public repositories (counts only)", "",
                  "Per-claim rows of non-public repositories are not in this file; they are in a local file that is never committed.", "",
                  *md(["Repository", "Records", "Claims with a linked merged pull request", "Paths mapped", "Paths ignored", "Paths unmapped"],
                      nonpublic_counts(by_repo)), ""]
    no_pr = sum(1 for x in public if (x.get("subsystems") or {}).get("basis") == "no-linked-pr")
    lines += ["## Per-claim table", "",
              f"n {len(rows)} claims of public repositories with a linked merged pull request. {no_pr} further records have no "
              "linked merged pull request and are not listed (they have no changed paths). `Words` says DIFFERS when the structural "
              "word differs from the recorded word.", "", *claim_table(rows)]
    return "\n".join(lines).rstrip("\n") + "\n"


# ---- files ----

def load_side(folder):
    path = Path(folder) / "dataset.jsonl"
    return table.load(path) if path.is_file() else []


def generate(root, snapshot_id, skill_dir=SKILL_REFS):
    """Write the committed file and the local file for a finished snapshot; return both paths."""
    root = Path(root)
    folder, local_folder = root / "dataset" / snapshot_id, root / "local" / snapshot_id
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    registry_hash = manifest.get("registry_sha256")
    if not registry_hash or registry_hash != build_dataset.file_hash(root / "subsystems.json"):
        raise PerClaimError("the snapshot was not built with the current subsystems.json")
    public, nonpublic = load_side(folder), load_side(local_folder)
    raw_snapshot = manifest.get("input_snapshot") or snapshot_id
    public_repos = [r["repository"] for r in manifest["repositories"] if r["visibility"] == visibility.PUBLIC]
    counts, total = label_counts([root / "dataset" / raw_snapshot / "raw" / repo.replace("/", "__") for repo in public_repos])
    quoted = quotes(skill_dir)
    committed = root / "evidence" / "registry-per-claim.md"
    local = root / "local" / "evidence" / "registry-per-claim-local.md"
    committed.parent.mkdir(parents=True, exist_ok=True)
    committed.write_text(render(public, nonpublic, manifest, registry_hash, counts, total, quoted, skill_dir), encoding="utf-8")
    visibility.write_record(visibility.NON_PUBLIC, local, render(
        public, nonpublic, manifest, registry_hash, counts, total, quoted, skill_dir, local=True), root)
    return committed, local


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: per_claim.py <snapshot id>")
    for out in generate(visibility.ROOT, sys.argv[1]):
        print(f"wrote {out}")
