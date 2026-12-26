"""Issue snapshot, shortlist and quote check of the finding follow-ups experiment (issue 1674, part 2).

The issue list is read once, read-only; everything else works on the saved rows.
"""

import json
import pathlib
import re
import subprocess

import schema

OUT_DIR = pathlib.Path(__file__).resolve().parent / "local" / "issues"
LIMIT = 5000
GH_ARGS = [
    "gh", "issue", "list", "--repo", "IronbellyOrg/IronClaude", "--state", "all",
    "--limit", str(LIMIT), "--json", ",".join(schema.ISSUE_FIELDS),
]


def fetch(run=subprocess.run):
    """Read the whole issue list once; a failed or possibly cut read raises and returns nothing."""
    reply = run(GH_ARGS, capture_output=True, text=True)
    if reply.returncode != 0:
        raise RuntimeError(f"issue list read failed (exit {reply.returncode}): {reply.stderr.strip()}")
    try:
        data = json.loads(reply.stdout)
    except ValueError as err:
        raise RuntimeError(f"issue list is not JSON: {err}") from err
    if not isinstance(data, list):
        raise RuntimeError("issue list is not a JSON list")
    if len(data) >= LIMIT:
        raise RuntimeError(f"issue list holds {len(data)} rows: it may be cut short at {LIMIT}")
    try:
        rows = [schema.make_row("issue", **{field: item[field] for field in schema.ISSUE_FIELDS}) for item in data]
    except (KeyError, TypeError) as err:
        raise RuntimeError(f"issue row without the five fields: {err!r}") from err
    return sorted(rows, key=lambda row: row["number"])


def index_line(row):
    """Number, state and title on one line; white space in the title becomes single spaces."""
    return "\t".join([str(row["number"]), row["state"], " ".join(row["title"].split())])


def _refuse_existing(out):
    if out.exists() or out.is_symlink():
        raise RuntimeError(f"{out} already exists: remove that folder by hand before a new snapshot")


def write_snapshot(rows, out_dir):
    """Write index, issue files and, last, snapshot.json; its presence means the write finished."""
    out = pathlib.Path(out_dir)
    _refuse_existing(out)
    rows = sorted(rows, key=lambda row: row["number"])
    out.mkdir(parents=True)
    (out / "index.tsv").write_text("".join(index_line(row) + "\n" for row in rows), encoding="utf-8")
    for row in rows:
        head = f"# {row['number']}: {row['title']}\nstate: {row['state']}\nurl: {row['url']}\n\n"
        (out / f"issue-{row['number']}.md").write_text(head + row["body"], encoding="utf-8")
    # written under another name and renamed, so snapshot.json never exists half written
    part = out / "snapshot.json.part"
    part.write_text(json.dumps(rows, sort_keys=True) + "\n", encoding="utf-8")
    part.replace(out / "snapshot.json")
    return len(rows)


def load_snapshot(out_dir):
    return json.loads((pathlib.Path(out_dir) / "snapshot.json").read_text(encoding="utf-8"))


def _text(issue):
    return f"{issue['title']}\n{issue['body']}"


def words(text):
    return set(re.findall(r"\w{3,}", text.lower()))


# what may stand beside a file name: white space, brackets, quotes, backtick, comma, colon, semicolon, =, |, *
_EDGE = r"""\s()\[\]{}<>"'`,:;=|*"""


def _named(part, text):
    """Does text hold part as a whole path or file name: an edge, / or @ before it and an edge or # after it?"""
    # a full stop, ? or ! that ends a sentence may sit between the name and the edge
    pattern = rf"(?:^|(?<=[/@{_EDGE}])){re.escape(part)}(?=[.?!]*(?:$|[#{_EDGE}]))"
    return bool(part) and re.search(pattern, text) is not None


def shortlist(finding, issues):
    """The same 5 issues on every call: full path first, then file name, shared words, number."""
    path = (finding["path"] or finding["path_raw"]).removeprefix("./")
    name = path.rsplit("/", 1)[-1]
    mine = words(finding["text"])

    def key(issue):
        text = _text(issue)
        return (-max(2 * _named(path, text), _named(name, text)), -len(mine & words(text)), issue["number"])

    return [
        {"number": issue["number"], "title": issue["title"], "state": issue["state"], "body": issue["body"][:500]}
        for issue in sorted(issues, key=key)[:5]
    ]


def quote_ok(quote, issue):
    """True for a word-for-word quote of at least 20 non-space characters or one full line."""
    quote, text = quote.strip(), _text(issue)
    if not quote or quote not in text:
        return False
    return len("".join(quote.split())) >= 20 or quote in (line.strip() for line in text.split("\n"))


def index_hits(finding, issues):
    """Numbers of the issues whose title shares at least 2 words of 5 or more characters with the finding."""
    mine = {word for word in words(finding["text"]) if len(word) >= 5}
    return [issue["number"] for issue in issues if len(mine & words(issue["title"])) >= 2]


def known_match(pairs, issues):
    """Do made-up findings that paraphrase an issue find it, by shortlist or index? Needs 5 pairs to pass."""
    missing = [
        finding["id"] for finding, number in pairs
        if number not in [entry["number"] for entry in shortlist(finding, issues)]
        and number not in index_hits(finding, issues)
    ]
    return {"checked": len(pairs), "missing": missing, "passed": len(pairs) >= 5 and not missing}


def main(out_dir=OUT_DIR, run=subprocess.run):
    """The one read: refuse before any call when the folder exists, then fetch and save."""
    _refuse_existing(pathlib.Path(out_dir))
    print(f"issues={write_snapshot(fetch(run), out_dir)}")


if __name__ == "__main__":
    main()
