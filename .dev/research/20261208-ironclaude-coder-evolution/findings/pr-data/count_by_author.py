#!/usr/bin/env python3
"""Merged pull requests per UTC month by GitHub author account, across IronbellyOrg repositories.

Read-only. Reads the JSON files that `gh pr list --state merged --json` wrote under <data-dir>,
one file per repository named `<Repo>-merged-all.json`. Prints the per-author tables and writes
the by-author CSV. The JSON files are downloaded data: this script only parses them (json.load)
and never evaluates, imports or executes anything read from them.

    uv run python -I count_by_author.py <data-dir> [--csv <out.csv>] [--since 2026-01-01] [--until 2026-12-08]
    uv run python -I count_by_author.py --self-test

Month: the first 7 characters of each PR's own `mergedAt` (UTC). Deduplication: repository + PR number.
An account is "automation" when the login is a GitHub App (`app/...`, `*-bot`, `dependabot*`,
`renovate*`); a human-authored PR on an `auto/` branch is still counted under its author here,
because this table answers "who opened the merge", not "was a person needed".
"""

import argparse
import collections
import csv
import json
import pathlib
import sys
import tempfile

REPOS_DEFAULT = ("IronClaude", "Coder", "IronOrca", "IronFlow", "Ironbrain", "Ironeye")
MONTHS = [f"2026-{m:02d}" for m in range(1, 13)]
PARTIAL = "2026-12"


def is_automation(login):
    name = (login or "").lower()
    return (
        name.startswith("app/")
        or name.startswith("dependabot")
        or name.startswith("renovate")
        or name.endswith("[bot]")
        or name.endswith("-bot")
    )


def classify_automation(login):
    return "automation" if is_automation(login) else "person-or-agent-account"


def month_of(pr):
    return (pr.get("mergedAt") or "")[:7]


def load(data_dir, repos, since, until):
    """Return {repo: {number: pr}} for merges with since <= mergedAt[:10] <= until."""
    out = {}
    for repo in repos:
        path = pathlib.Path(data_dir) / f"{repo}-merged-all.json"
        if not path.exists():
            # a missing file would otherwise count as zero merges and print a plausible but incomplete table
            sys.exit(f"missing data file {path}; pass --repos with only the repositories whose files you have")
        rows = json.loads(path.read_text(encoding="utf-8"))
        by_number = {}
        for pr in rows:
            if pr.get("state") not in (None, "MERGED"):
                continue
            day = (pr.get("mergedAt") or "")[:10]
            if not (since <= day <= until):
                continue
            by_number[pr["number"]] = pr
        out[repo] = by_number
    return out


def author_tables(data):
    """Return (per_author_month, per_repo_author, totals)."""
    per_author_month = collections.defaultdict(lambda: collections.Counter())
    per_repo_author = collections.defaultdict(lambda: collections.Counter())
    total = 0
    for repo, prs in data.items():
        for pr in prs.values():
            login = (pr.get("author") or {}).get("login") or "(unknown)"
            per_author_month[login][month_of(pr)] += 1
            per_repo_author[login][repo] += 1
            total += 1
    return per_author_month, per_repo_author, total


def self_test():
    fake = {
        "RepoA": {
            1: {"number": 1, "mergedAt": "2026-05-03T10:00:00Z", "author": {"login": "alice"}},
            2: {"number": 2, "mergedAt": "2026-05-31T23:59:59Z", "author": {"login": "app/bot"}},
        },
        "RepoB": {
            3: {"number": 3, "mergedAt": "2026-06-01T00:00:01Z", "author": {"login": "alice"}},
        },
    }
    a, r, total = author_tables(fake)
    assert total == 3
    assert a["alice"]["2026-05"] == 1 and a["alice"]["2026-06"] == 1
    assert a["app/bot"]["2026-05"] == 1
    assert r["alice"]["RepoA"] == 1 and r["alice"]["RepoB"] == 1
    assert is_automation("app/github-actions") and is_automation("dependabot[bot]")
    assert not is_automation("alice") and not is_automation("ironbelly")
    rows = [
        {"number": 9, "mergedAt": "2025-12-31T23:00:00Z", "author": {"login": "alice"}},
        {"number": 10, "mergedAt": "2026-12-09T00:00:00Z", "author": {"login": "alice"}},
        {"number": 11, "mergedAt": "2026-01-01T00:00:00Z", "author": {"login": "alice"}},
        {"number": 12, "mergedAt": "2026-12-08T23:59:59Z", "author": {"login": "alice"}},
    ]
    with tempfile.TemporaryDirectory(prefix="ironclaude-by-author-selftest-") as tmp:
        (pathlib.Path(tmp) / "RepoC-merged-all.json").write_text(json.dumps(rows), encoding="utf-8")
        got = load(tmp, ("RepoC",), "2026-01-01", "2026-12-08")
        assert sorted(got["RepoC"]) == [11, 12], got["RepoC"]
        try:
            load(tmp, ("RepoC", "RepoMissing"), "2026-01-01", "2026-12-08")
        except SystemExit as err:
            assert "RepoMissing" in str(err)
        else:
            raise AssertionError("a missing repository file must stop the run")
    print("self-test ok")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("data_dir", nargs="?")
    ap.add_argument("--csv", help="write the by-author CSV here")
    ap.add_argument("--repos", default=",".join(REPOS_DEFAULT))
    ap.add_argument("--since", default="2026-01-01")
    ap.add_argument("--until", default="2026-12-08")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()
    if args.self_test:
        self_test()
        return 0
    repos = [r for r in args.repos.split(",") if r]
    data = load(args.data_dir, repos, args.since, args.until)
    per_author_month, per_repo_author, total = author_tables(data)

    print("## Per repository: merged PRs in period, and authors")
    for repo in repos:
        n = len(data[repo])
        authors = collections.Counter(
            ((pr.get("author") or {}).get("login") or "(unknown)") for pr in data[repo].values()
        )
        print(f"- {repo}: {n} merged; " + ", ".join(f"{k} {v}" for k, v in authors.most_common()))
    print(f"- TOTAL across the listed repositories: {total}")

    print("\n## Per author account per month (mergedAt, UTC)")
    header = "| Account | " + " | ".join(MONTHS) + " | 2026 total |"
    print(header)
    print("|---|" + "---|" * (len(MONTHS) + 1))
    order = sorted(per_author_month, key=lambda a: (-sum(per_author_month[a].values()), a))
    for acct in order:
        c = per_author_month[acct]
        print(f"| {acct} | " + " | ".join(str(c.get(m, 0)) for m in MONTHS) + f" | {sum(c.values())} |")
    totals = collections.Counter()
    for c in per_author_month.values():
        totals.update(c)
    print("| **All accounts** | " + " | ".join(str(totals.get(m, 0)) for m in MONTHS) + f" | {total} |")
    people = collections.Counter()
    bots = collections.Counter()
    for acct, c in per_author_month.items():
        (bots if is_automation(acct) else people).update(c)
    print("| Non-automation accounts | " + " | ".join(str(people.get(m, 0)) for m in MONTHS) + f" | {sum(people.values())} |")
    print("| Automation accounts | " + " | ".join(str(bots.get(m, 0)) for m in MONTHS) + f" | {sum(bots.values())} |")

    print("\n## Per author account per repository")
    print("| Account | " + " | ".join(repos) + " | total |")
    print("|---|" + "---|" * (len(repos) + 1))
    for acct in order:
        c = per_repo_author[acct]
        print(f"| {acct} | " + " | ".join(str(c.get(r, 0)) for r in repos) + f" | {sum(c.values())} |")
    rc = collections.Counter()
    for c in per_repo_author.values():
        rc.update(c)
    print("| **All accounts** | " + " | ".join(str(rc.get(r, 0)) for r in repos) + f" | {total} |")

    if args.csv:
        # exact per-repository split per account and month, straight from the PR rows
        split = collections.defaultdict(collections.Counter)
        for repo, prs in data.items():
            for pr in prs.values():
                acct = (pr.get("author") or {}).get("login") or "(unknown)"
                split[(acct, month_of(pr))][repo] += 1
        rows = []
        for acct in order:
            c = per_author_month[acct]
            for m in MONTHS:
                rows.append(
                    {
                        "account": acct,
                        "account_kind": classify_automation(acct),
                        "month": m,
                        "merged_prs_all_repositories": c.get(m, 0),
                        **{f"{r}_merged_prs": split[(acct, m)].get(r, 0) for r in repos},
                        "month_completeness": "partial" if m == PARTIAL else "full",
                    }
                )
        out = pathlib.Path(args.csv)
        with out.open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        # assertion-based self-check: every per-repository column sums to that repository's total
        assert sum(r["merged_prs_all_repositories"] for r in rows) == total
        for repo in repos:
            assert sum(r[f"{repo}_merged_prs"] for r in rows) == len(data[repo]), repo
        print(f"\nwrote {out} ({len(rows)} rows); totals checked = {total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
