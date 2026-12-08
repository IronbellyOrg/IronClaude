#!/usr/bin/env python3
"""Monthly merged pull request counts for IronbellyOrg/IronClaude and IronbellyOrg/Coder, 2026.

Read-only. Reads the JSON files that `gh pr list --json` wrote under <data-dir>, plus the
control files under <data-dir>/control, prints the tables of findings/monthly-pr-activity.md
and writes the headline CSV.

    uv run python -I count_prs.py <data-dir> [--csv <out.csv>]
    uv run python -I count_prs.py --self-test

The JSON files are downloaded data: this script only parses them (json.load) and never
evaluates, imports or executes anything read from them. File names are fixed here; nothing
read from a file is used as a path.

Month assignment: the first 7 characters of each PR's own `mergedAt` field (UTC, ISO 8601).
Deduplication: repository + PR number.
"""

import argparse
import collections
import csv
import datetime as dt
import json
import pathlib
import sys

REPOS = ("IronClaude", "Coder")
DEFAULT_BRANCH = {"IronClaude": "integration", "Coder": "main"}
MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]
PARTIAL = "2026-12"

# Window used in the `gh pr list --search "merged:<start>..<end>"` query of each month file.
# GitHub search date ranges are inclusive on both ends, so a PR on the first or last day
# can appear in two files; the mergedAt month decides which month it is counted in.
QUERY_WINDOW = {
    "2026-01": ("2025-12-31", "2026-02-01"),
    "2026-02": ("2026-01-31", "2026-03-01"),
    "2026-03": ("2026-02-28", "2026-04-01"),
    "2026-04": ("2026-03-31", "2026-05-01"),
    "2026-05": ("2026-04-30", "2026-06-01"),
    "2026-06": ("2026-05-31", "2026-07-01"),
    "2026-07": ("2026-06-30", "2026-08-01"),
    "2026-08": ("2026-07-31", "2026-09-01"),
    "2026-09": ("2026-08-31", "2026-10-01"),
    "2026-10": ("2026-09-30", "2026-11-01"),
    "2026-11": ("2026-10-31", "2026-12-01"),
    "2026-12": ("2026-11-30", "2026-12-08"),
}

# ---- classification rules (exact; first match wins) --------------------------------------
# "automated" when any holds:
#   R1  author.is_bot is true
#   R2  head branch starts with auto/, dependabot/ or renovate/
#   R3  author login is dependabot, dependabot-preview or renovate-bot
# "promotion" (release promotion or merge-back) when not automated and any holds:
#   R4  head branch is "integration" and base branch is "master"
#   R5  head branch is "master" and base branch is "integration"
# "maintenance" when neither of the above and any holds:
#   R6  title type is chore, docs, style, lint, format or refactor
#   R7  title starts with "Merge pull request", "Merge remote-tracking branch" or "Rebase from"
#   R8  title starts with "Revert"
# "work" is everything else (feat, fix, test, ci, perf and titles without a type).
AUTOMATED_HEAD_PREFIXES = ("auto/", "dependabot/", "renovate/")
AUTOMATED_AUTHORS = ("dependabot", "dependabot-preview", "renovate-bot")
MAINT_TYPES = ("chore", "docs", "style", "lint", "format", "refactor")
MAINT_TITLE_PREFIXES = ("Merge pull request", "Merge remote-tracking branch", "Rebase from", "Revert")


def login(obj):
    return (obj or {}).get("login") or ""


def title_type(title):
    """Word at the start of the title, up to the first ':' or '('; '' when there is none."""
    t = ""
    for ch in title:
        if ch.isalnum() or ch in "-_":
            t += ch
        else:
            break
    return t.lower()


def classify(pr):
    head = pr.get("headRefName") or ""
    base = pr.get("baseRefName") or ""
    author = login(pr.get("author"))
    title = pr.get("title") or ""
    is_bot = bool((pr.get("author") or {}).get("is_bot"))
    if is_bot or head.startswith(AUTOMATED_HEAD_PREFIXES) or author in AUTOMATED_AUTHORS:
        return "automated"
    if {head, base} == {"integration", "master"}:
        return "promotion"
    if title_type(title) in MAINT_TYPES or title.startswith(MAINT_TITLE_PREFIXES):
        return "maintenance"
    return "work"


def head_family(h):
    """Coarse head branch family: the first path segment, or the name after auto/ without its version or hash suffix."""
    parts = h.split("/")
    if parts[0] == "auto" and len(parts) > 1:
        stem = parts[1]
        if stem in ("upstream", "release-verifier") and len(parts) > 2:
            stem += "/" + parts[2]
            return "auto/" + stem.rsplit("-", 1)[0]
        return "auto/" + stem.rsplit("-", 1)[0]
    return parts[0] if len(parts) > 1 else "(no slash)"


def load_jsonl(path):
    rows = []
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rows.append(json.loads(line))
    return rows


def load(data):
    """Return repo -> {number: pr}, deduplicated across the 12 month files, plus row statistics."""
    prs = {r: {} for r in REPOS}
    stats = {r: collections.Counter() for r in REPOS}
    for repo in REPOS:
        for m in MONTHS:
            rows = json.loads((data / f"{repo}-{m}.json").read_text(encoding="utf-8"))
            stats[repo][f"rows:{m}"] = len(rows)
            for pr in rows:
                num = int(pr["number"])
                month = pr["mergedAt"][:7]
                if month != m:
                    stats[repo]["boundary_rows"] += 1
                if num in prs[repo]:
                    stats[repo]["duplicate_rows"] += 1
                    if prs[repo][num]["mergedAt"][:7] != m and month == m:
                        prs[repo][num] = pr  # keep the row whose month matches the file
                    continue
                prs[repo][num] = pr
            if len(rows) >= 1000:
                stats[repo]["possibly_capped"] += 1
    return prs, stats


def month_rows(prs, repo, m):
    return [p for p in prs[repo].values() if p["mergedAt"][:7] == m]


def self_test():
    def mk(head, base, title, bot=False, author="x"):
        return {"number": 1, "mergedAt": "2026-06-10T00:00:00Z", "headRefName": head, "baseRefName": base,
                "author": {"login": author, "is_bot": bot}, "title": title}

    assert classify(mk("auto/ironclaude-bump-abc1234", "main", "chore(deps): bump", bot=True)) == "automated"
    assert classify(mk("main", "main", "chore(deps): bump", bot=True)) == "automated"
    assert classify(mk("dependabot/npm_and_yarn/x-1.0", "integration", "chore(deps): bump")) == "automated"
    assert classify(mk("feat/x", "integration", "chore(deps): bump", author="renovate-bot")) == "automated"
    assert classify(mk("integration", "master", "release: 6.1.0")) == "promotion"
    assert classify(mk("master", "integration", "chore(release): sync master back")) == "promotion"
    assert classify(mk("master", "master", "release: x")) == "work"
    assert classify(mk("feat/x", "main", "docs(aidev02): note")) == "maintenance"
    assert classify(mk("feat/x", "main", "chore(deps): bump IronClaude pin")) == "maintenance"
    assert classify(mk("feat/x", "main", 'Revert "cleanup Past releases"')) == "maintenance"
    assert classify(mk("feat/x", "main", "Merge pull request #1 from a/b")) == "maintenance"
    assert classify(mk("feat/x", "main", "fix(ci): pass SPEC2")) == "work"
    assert classify(mk("feat/x", "main", "Keep Orca pairing visible")) == "work"
    assert classify(mk("feat/x", "main", "fix(x): docs typo")) == "work"
    assert classify(mk("master", "main", "chore(release): close v1.3")) == "maintenance"
    assert title_type("feat(scope, other): thing") == "feat"
    assert title_type("Docs: thing") == "docs"
    assert title_type("3.7 task") == "3"
    assert classify({"number": 1, "mergedAt": "2026-06-10T00:00:00Z", "headRefName": "feat/x", "baseRefName": "main", "author": None, "title": "feat: x"}) == "work"
    assert head_family("auto/ironclaude-bump-cda6e2d") == "auto/ironclaude-bump"
    assert head_family("auto/d0011-apt-pins-20260801") == "auto/d0011-apt-pins"
    assert head_family("auto/upstream/ruff-0.x") == "auto/upstream/ruff"
    assert head_family("auto/orca-pin-1.4.245-aidev02.5fa1a6608658") == "auto/orca-pin-1.4.245"
    assert head_family("auto/release-verifier/gh-2.106.1") == "auto/release-verifier/gh"
    assert head_family("ironbelly/issue-890") == "ironbelly"
    assert head_family("master") == "(no slash)"
    assert dt.datetime.fromtimestamp(0, dt.timezone.utc).strftime("%Y-%m") == "1970-01"
    assert "through 19:33 UTC" in csv_note("2026-12", 174, 19, {"IronClaude": {"2026-12": (173, False)}, "Coder": {"2026-12": (19, False)}})
    assert csv_note("2026-11", 282, 78, {"IronClaude": {"2026-11": (282, False)}, "Coder": {"2026-11": (78, False)}}) == "exact"
    print("self-test ok")


CUTOFF = "2026-12-08T19:33:51Z"  # latest merge in the data files; PRs merged later are not counted


def csv_note(m, ic, co, search):
    parts = []
    for repo, n in (("IronClaude", ic), ("Coder", co)):
        s = search[repo].get(m)
        if s is None:
            parts.append(f"{repo}: search API total not recorded")
        elif s[0] != n:
            parts.append(f"{repo}: search API total {s[0]} against {n} counted")
    if m == PARTIAL:
        parts.append(f"December 1 to 8 only, merges through {CUTOFF[11:16]} UTC on December 8; "
                     "the search API lacks PR 1216, so its total is one lower than the count at that time")
    return "; ".join(parts) or "exact"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data_dir", nargs="?")
    ap.add_argument("--csv", help="write the headline CSV here")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0
    data = pathlib.Path(args.data_dir)
    ctrl = data / "control"
    prs, stats = load(data)

    search = {r: {} for r in REPOS}
    for repo in REPOS:
        for row in load_jsonl(ctrl / f"{repo}-search-totals.jsonl"):
            s = row.get("search") or {}
            # The last record without a note is the value at run time; a later re-check carries a note.
            if "total_count" in s and not row.get("note"):
                search[repo][row["month"]] = (s["total_count"], bool(s.get("incomplete_results")))
    full = {}
    for repo in REPOS:
        obj = json.loads((ctrl / f"{repo}-merged-all.json").read_text(encoding="utf-8"))
        full[repo] = obj["nodes"] if isinstance(obj, dict) else obj
    merges = {}
    for repo in REPOS:
        c = collections.Counter()
        for line in (ctrl / f"{repo}-merges-default.tsv").read_text(encoding="utf-8").splitlines():
            if line.strip():
                c[dt.datetime.fromtimestamp(int(line.split("\t")[1]), dt.timezone.utc).strftime("%Y-%m")] += 1
        merges[repo] = c

    P = print
    total = {r: collections.Counter() for r in REPOS}

    P("## 1. Deduplication and month assignment")
    for repo in REPOS:
        nums = [int(p["number"]) for p in prs[repo].values()]
        out_of_year = [p for p in prs[repo].values() if p["mergedAt"][:4] != "2026"]
        P(f"- {repo}: {sum(stats[repo][f'rows:{m}'] for m in MONTHS)} rows in the 12 month files, {len(nums)} distinct PRs, "
          f"{stats[repo]['duplicate_rows']} repeated rows (a PR on a window boundary day), "
          f"{stats[repo]['boundary_rows']} rows whose mergedAt is outside the month named in the file, "
          f"PRs merged outside 2026: {len(out_of_year)}, distinct numbers: {len(set(nums)) == len(nums)}, "
          f"files with 1,000 rows: {stats[repo]['possibly_capped']}.")
    P()

    P("## 2. Headline, search totals, full-list control, local clone merges")
    P("| Month | IronClaude | search | full | clone | Coder | search | full | clone |")
    P("|---|---|---|---|---|---|---|---|---|")
    for m in MONTHS:
        cells = [m]
        for repo in REPOS:
            n = len(month_rows(prs, repo, m))
            total[repo][m] = n
            s = search[repo].get(m)
            f = len([p for p in full[repo] if (p.get("mergedAt") or "")[:7] == m])
            cells += [str(n), "?" if s is None else str(s[0]), str(f), str(merges[repo].get(m, 0))]
        P("| " + " | ".join(cells) + " |")
    cells = ["Total"]
    for repo in REPOS:
        ssum = sum(v[0] for k, v in search[repo].items() if k in MONTHS)
        cells += [str(sum(total[repo].values())), str(ssum),
                  str(len([p for p in full[repo] if (p.get("mergedAt") or "")[:4] == "2026"])), str(sum(merges[repo].get(m, 0) for m in MONTHS))]
    P("| " + " | ".join(cells) + " |")
    P()

    P("## 3. Year controls (REST search)")
    for repo in REPOS:
        for row in load_jsonl(ctrl / f"{repo}-search-totals-year.jsonl"):
            s = row.get("search") or {}
            P(f"- {repo} {row['label']} `is:pr is:merged {row['qualifier']}`: total_count {s.get('total_count')} at {row['at']}")
    P()

    P("## 4. Base branch per month")
    for repo in REPOS:
        bases = collections.Counter(p["baseRefName"] for p in prs[repo].values())
        keep = [b for b, _ in bases.most_common() if b == DEFAULT_BRANCH[repo] or b in ("integration", "master", "main") or bases[b] >= 5]
        other = [b for b in bases if b not in keep]
        P(f"### {repo} (default {DEFAULT_BRANCH[repo]}); columns: {keep}; other bases folded into one column: {[(b, bases[b]) for b in other]}")
        P("| Month | Total | " + " | ".join(keep) + " | other | merged into a base other than the default |")
        P("|---|---|" + "---|" * (len(keep) + 2))
        for m in MONTHS:
            c = collections.Counter(p["baseRefName"] for p in month_rows(prs, repo, m))
            cells = [str(c.get(b, 0)) for b in keep] + [str(sum(c[b] for b in other))]
            P(f"| {m} | {total[repo][m]} | " + " | ".join(cells) + f" | {total[repo][m] - c.get(DEFAULT_BRANCH[repo], 0)} |")
        P()

    P("## 5. Concentrations per month")
    for repo in REPOS:
        P(f"### {repo}")
        P("| Month | Total | Automated | Promotion or merge-back | Other maintenance | Excluding the three | Of which docs | Of which chore | Work (feat, fix, test, ci, other) |")
        P("|---|---|---|---|---|---|---|---|---|")
        for m in MONTHS:
            rows = month_rows(prs, repo, m)
            c = collections.Counter(classify(p) for p in rows)
            tt = collections.Counter(title_type(p["title"]) for p in rows)
            ex = len(rows) - c["automated"] - c["promotion"] - c["maintenance"]
            P(f"| {m} | {len(rows)} | {c['automated']} | {c['promotion']} | {c['maintenance']} | {ex} | {tt['docs']} | {tt['chore']} | {c['work']} |")
        rows = list(prs[repo].values())
        c = collections.Counter(classify(p) for p in rows)
        P(f"| 2026 | {len(rows)} | {c['automated']} | {c['promotion']} | {c['maintenance']} | {len(rows) - c['automated'] - c['promotion'] - c['maintenance']} | | | {c['work']} |")
        P()

    P("## 6. What the classes contain")
    for repo in REPOS:
        P(f"### {repo}")
        for cls in ("automated", "promotion", "maintenance"):
            rows = [p for p in prs[repo].values() if classify(p) == cls]
            heads = collections.Counter(head_family(p["headRefName"]) for p in rows)
            P(f"- {cls} ({len(rows)}): head families {dict(heads.most_common(10))}")
        tt = collections.Counter(title_type(p["title"]) for p in prs[repo].values())
        P(f"- title types, whole year: {dict(tt.most_common(14))}")
        for m in MONTHS:
            days = collections.Counter(p["mergedAt"][:10] for p in month_rows(prs, repo, m))
            top = days.most_common(3)
            if top and top[0][1] >= 10:
                P(f"  - {m}: busiest days {top} of {total[repo][m]}")
    P()

    P("## 7. Authors")
    for repo in REPOS:
        a = collections.Counter((login(p["author"]), bool((p.get("author") or {}).get("is_bot"))) for p in prs[repo].values())
        P(f"- {repo}: {[(k[0], 'bot' if k[1] else 'human', v) for k, v in a.most_common()]}")
    P()

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh, lineterminator="\n")
            w.writerow(["month", "ironclaude_merged_prs", "coder_merged_prs", "combined", "month_completeness", "coverage_note"])
            for m in MONTHS:
                ic, co = total["IronClaude"][m], total["Coder"][m]
                w.writerow([m, ic, co, ic + co, "partial" if m == PARTIAL else "full", csv_note(m, ic, co, search)])
        P(f"CSV written: {args.csv}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
