"""Serious rule, joining and draft files of the finding follow-ups experiment (issue 1674, part 4).

No model is started here and nothing is posted: a draft stays a file on disk.
"""

import hashlib
import json
import pathlib
import re
import subprocess
import sys

import issues
import notes
import schema

from superclaude.cli.evidence.secrets import redact

HERE = pathlib.Path(__file__).resolve().parent
RULE = HERE / "pass-rule.json"
SCAN = HERE.parents[2] / "src/superclaude/skills/sc-issue-protocol/scripts/comment_scan.py"
KEPT_FIXED = ("after-landing", "code-removed")  # the kinds of `fixed` a serious finding may keep


def serious_words(path=RULE):
    """The words that mark a finding as serious, read from pass-rule.json."""
    return json.loads(pathlib.Path(path).read_text(encoding="utf-8"))["serious_words"]


def _plain(text):
    """The text in lower case with single spaces, without its `path:number` citation words and `ac=` words."""
    return " ".join(word for word in text.lower().split() if not word.startswith("ac=") and not notes._cite(word)[0])


def _key(finding_id):
    """The order of the finding ids: package, task, line as a number."""
    head, _, line = finding_id.rpartition(":")
    package, _, task = head.rpartition("/")
    return package, task, int(line)


def _serious(row):
    return "yes" in (row["serious_list"], row["serious_model"])


def apply_serious(rows, findings, words):
    """Mark each row whose finding text holds a listed word, then raise every serious row that may not stand."""
    texts = {finding["id"]: _plain(finding["text"]) for finding in findings}
    for row in rows:
        plain = texts[row["finding_id"]]
        row["serious_list"] = "yes" if any(re.search(rf"(?<!\w){re.escape(word)}", plain) for word in words) else ""
        final = row["final_answer"]
        stands = final == "needs a decision" or final == "fixed" and row["fix_kind"] in KEPT_FIXED
        if _serious(row) and not stands:
            row.update(final_answer="needs a decision", reason=f"serious: {row['reason']}")
    return rows


def decision_first(rows):
    """The `needs a decision` rows, the serious ones first, each part in the order of the finding ids."""
    waiting = [row for row in rows if row["final_answer"] == "needs a decision"]
    return sorted(waiting, key=lambda row: (not _serious(row), _key(row["finding_id"])))


def _words(finding):
    return {word for word in issues.words(_plain(finding["text"])) if len(word) > 3}


def same_problem(a, b):
    """Are two (finding, row) pairs about one problem: a `same_as` mark, or one path and half of the words?"""
    (first, row_a), (second, row_b) = a, b
    if first["package"] == second["package"] and (row_a["same_as"] == second["id"] or row_b["same_as"] == first["id"]):
        return True
    mine, theirs = _words(first), _words(second)
    return bool(first["path"] and first["path"] == second["path"] and 2 * len(mine & theirs) >= len(mine | theirs) > 0)


def _rated(group, rows, findings):
    """The (finding, row) pairs of the group's rated sources, in the order of its `source_ids`."""
    by_id = {finding["id"]: finding for finding in findings}
    return [
        (by_id[source], row) for source in group["source_ids"] if source not in group["not_rated"]
        for row in rows if row["finding_id"] == source and row["stage"] == group["stage"]
    ]


def _number(group, rows, findings):
    """The checked issue number of the group's first rated `put off` source, or ""."""
    held = (row["issue_number"] for _, row in _rated(group, rows, findings) if row["final_answer"] == "put off")
    return next((number for number in held if number), "")


def join(rows, findings):
    """(groups, recorded): one group per problem among the rows that are put off or need a decision."""
    by_id = {finding["id"]: finding for finding in findings}
    todo = [row for row in rows if row["final_answer"] in ("put off", "needs a decision")]
    groups = []
    for row in sorted(todo, key=lambda row: (row["stage"], _key(row["finding_id"]))):
        pair = (by_id[row["finding_id"]], row)
        fits = [group for group in groups if all(same_problem(pair, other) for other in _rated(group, rows, findings))]
        closed = [group for group in fits if group["stage"] != row["stage"]]  # closed groups are tried first
        if not fits:
            fits = [{"group_id": row["finding_id"], "stage": row["stage"], "package": pair[0]["package"],
                     "source_ids": [], "not_rated": []}]
            groups.append(fits[0])
        group = (closed or fits)[0]
        group["source_ids"].append(row["finding_id"])
        if group["stage"] != row["stage"]:
            group["not_rated"].append(row["finding_id"])
        row["group_id"] = group["group_id"]
    numbered = [(group, _number(group, rows, findings)) for group in groups]
    return [group for group, number in numbered if not number], [dict(g, issue_number=n) for g, n in numbered if n]


def recorded_count(rows):
    """The number of recorded findings: `put off` rows that hold a checked issue number."""
    return sum(1 for row in rows if row["final_answer"] == "put off" and row["issue_number"])


def draft_fields(group, rows, findings, pointer=False):
    """The values of the group's draft, from its first rated `put off` source; each text is masked by itself."""
    finding, row = next(pair for pair in _rated(group, rows, findings) if pair[1]["final_answer"] == "put off")
    # the quote was checked against the finding's own text or the file `quote_path`, not against the cited lines
    own = issues.quote_ok(row["quote"], {"title": "", "body": finding["text"]})
    where = redact(f"finding {finding['id']}" if own else row["quote_path"])
    quote = f"see {where}" if pointer else f"quoted from {where}: {redact(row['quote'])}"
    return {
        "title": redact(row["problem"] or finding["text"])[:80], "problem": redact(row["problem"]),
        "consequence": redact(row["consequence"]), "quote": quote, "path": finding["path"], "line": finding["lines"],
    }


def draft_text(group, rows, findings, pointer=False):
    """The text of one draft: title, problem, consequence, evidence and the ids of the rated sources."""
    values = draft_fields(group, rows, findings, pointer)
    return "\n".join([
        f"# {values['title']}", "", f"Problem: {values['problem']}", f"Consequence: {values['consequence']}",
        f"Evidence: {values['path']}:{values['line']} {values['quote']}", "Sources:",
        *(f"- {finding['id']}" for finding, _ in _rated(group, rows, findings)),
    ]) + "\n"


def run_scan(path):
    """(exit code, the one line it printed) of the repository's comment scan over the file."""
    done = subprocess.run([sys.executable, str(SCAN), "--file", str(path)], capture_output=True, text=True)
    return done.returncode, done.stdout.strip()


def write_drafts(groups, rows, findings, out_dir, scan=run_scan):
    """One scanned draft file per group that has a rated `put off` source: (draft rows, stats).

    The folder belongs to one call: draft and part files of an earlier call are removed first.
    """
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    for old in out_dir.iterdir():
        if re.fullmatch(r"D-[0-9a-f]{12}\.md(\.part)?", old.name):
            old.unlink()
    made, stats = [], {"drafts": 0, "first_hits": 0, "blocked": 0}
    for group in groups:
        if not any(row["final_answer"] == "put off" for _, row in _rated(group, rows, findings)):
            continue  # a decision item for part 06, not a draft
        draft_id = "D-" + hashlib.sha256(group["group_id"].encode("utf-8")).hexdigest()[:12]
        part, state = out_dir / f"{draft_id}.md.part", "blocked"
        for pointer, passed in ((False, "clean"), (True, "shortened")):
            values = draft_fields(group, rows, findings, pointer)
            part.write_text(redact(draft_text(group, rows, findings, pointer)), encoding="utf-8")
            code, line = scan(part)
            if code == 0:
                part.replace(out_dir / f"{draft_id}.md")
                state = passed
                break
            part.unlink(missing_ok=True)
            if code != 1:
                raise RuntimeError(f"{draft_id}: the comment scan could not run (exit {code})")
            print(f"{draft_id}: {line}")  # the scan line names the kind, never the text
            stats["first_hits"] += not pointer
        if state == "blocked":
            values.update(title="", problem="", consequence="", quote="")
        stats["blocked" if state == "blocked" else "drafts"] += 1
        made.append(schema.make_row(
            "draft", draft_id=draft_id, stage=group["stage"], package=group["package"],
            source_ids=" ".join(group["source_ids"]), scan=state, **values,
        ))
    return made, stats
