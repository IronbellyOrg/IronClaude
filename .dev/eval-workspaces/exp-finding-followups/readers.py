"""Blind reader items of the finding follow-ups experiment (issue 1674, part 6).

Chooses the items the two readers rate and builds their packets. No model is started here and no file is written.
"""

import hashlib
import pathlib

import answer
import drafts
import issues
import schema

from superclaude.cli.evidence.secrets import redact

CONTROLS = {"fixed": "control-fixed", "refuted": "control-refuted"}
READERS = ("reader-1", "reader-2")
PROMPT = pathlib.Path(__file__).resolve().parent / "prompts" / "reader.md"
SPLIT = "# Check one concern"  # the heading line between the rating prompt and the check prompt


def select(rows, stage, rule):
    """The items of one stage in hash order, from answer rows alone: its groups and the controls within the caps."""
    stage_of = {row["finding_id"]: row["stage"] for row in rows}
    found = []  # (kind, key, source ids, is a `before-landing` fix)
    for key in {row["group_id"] for row in rows if row["group_id"] and stage_of.get(row["group_id"]) == stage}:
        rated = [row for row in rows if row["group_id"] == key and row["stage"] == stage]
        put_off = [row for row in rated if row["final_answer"] == "put off"]
        if not any(row["issue_number"] for row in put_off):  # a recorded group is no item
            sources = sorted((row["finding_id"] for row in rated), key=drafts._key)
            found.append(("draft" if put_off else "decision", key, sources, False))
    for row in rows:
        recorded = row["final_answer"] == "put off" and row["issue_number"]
        kind = CONTROLS.get(row["final_answer"]) or ("control-recorded" if recorded else "")
        # a row that was joined to a group of another stage makes no item in its own stage
        if kind and row["stage"] == stage and stage_of.get(row["group_id"], stage) == stage:
            found.append((kind, row["finding_id"], [row["finding_id"]], row["fix_kind"] == "before-landing"))
    caps, taken, items = rule["controls"], {"answered": 0, "early": 0, "recorded": 0}, []
    for kind, key, sources, early in sorted(found, key=lambda each: _item_id(rule, each[1])):
        if kind == "control-recorded":
            if taken["recorded"] == caps["recorded"]:
                continue
            taken["recorded"] += 1
        elif kind in CONTROLS.values():
            if taken["answered"] == caps["fixed_or_refuted"] or early and taken["early"] == caps["before_landing"]:
                continue
            taken["answered"] += 1
            taken["early"] += early
        items.append({"item_id": _item_id(rule, key), "kind": kind, "stage": stage, "key": key,
                      "package": drafts._key(key)[0], "source_ids": sources})
    return items


def _item_id(rule, key):
    """`I-` and 12 characters of the hash of seed and key; its ascending order is the hash order."""
    return "I-" + hashlib.sha256(f"{rule['seed']}:{key}".encode()).hexdigest()[:12]


def sections(items, rows, findings, draft_rows, issue_rows, repo, pool):
    """Number, text and cited path of each sent item, by item id: it shows no id and no answer; no blocked draft."""
    by_id = {finding["id"]: finding for finding in findings}
    draft_of = {row["source_ids"].split()[0]: row for row in draft_rows}
    sent = {}
    for number, item in enumerate(items, 1):
        mine = [row for source in item["source_ids"] for row in rows
                if row["finding_id"] == source and row["stage"] == item["stage"]]
        row = next((each for each in mine if each["final_answer"] == "put off"), mine[0])  # the item's source
        finding, draft = by_id[row["finding_id"]], draft_of.get(item["key"]) if item["kind"] == "draft" else None
        if draft and draft["scan"] == "blocked":
            continue
        if draft:  # masked already; its `quote` field names a file or a finding id and is never shown
            shown, path, lines = (draft["title"], draft["problem"], draft["consequence"]), draft["path"], draft["line"]
        else:  # the shape of drafts.draft_fields
            shown = redact(row["problem"] or finding["text"])[:80], redact(row["problem"]), redact(row["consequence"])
            path, lines = finding["path"], finding["lines"]
        parts = [f"## Item {number}", *(answer.data_block(f"{label} item {number}", text)
                                        for label, text in zip(("title", "problem", "consequence"), shown))]
        if path:
            window = answer.code_window(repo, pool, path, lines)
            if window[:1].isdigit():  # real lines start with their number; a "(not ...)" note is our own bare line
                window = answer.data_block(f"code item {number}", window)
            parts += [f"Cited path: {path}" + (f", lines {lines}" if lines else ""), "Code at the pool commit:", window]
        else:
            parts.append("Cited path: unresolved")
        parts.append("Issues that may already record this:")
        for entry in issues.shortlist(finding, issue_rows):
            label = f"issue {entry['number']} for item {number}"
            parts += [f"Issue #{entry['number']} ({entry['state']})",
                      answer.data_block(label, f"{entry['title']}\n{entry['body']}")]
        sent[item["item_id"]] = {"number": number, "text": "\n".join(parts) + "\n", "path": path}
    return sent


def _part(index, export):
    """The rating prompt (0) or the check prompt (2) of prompts/reader.md with the export folder filled in."""
    return PROMPT.read_text(encoding="utf-8").partition(SPLIT)[index].replace("{export}", str(export))


def packets(sections, export, rule):
    """The packet texts of a stage, the same for both readers: the rating prompt, then `packet_size` items each."""
    texts = [each["text"] for each in sorted(sections.values(), key=lambda each: each["number"])]
    size = rule["packet_size"]
    return [_part(0, export) + "\n".join(texts[at:at + size]) for at in range(0, len(texts), size)]


def _text(entry, key):
    """A reply value as stripped text; a JSON null or false and a missing key are empty text."""
    value = entry.get(key)
    return "" if value is None or value is False else str(value).strip()


def _kept(repo, pool, path, quote):
    """The quote when the file at the pool commit holds it under the quote rule, otherwise empty text."""
    return quote if answer._in_pool_file(repo, pool, {"quote_path": path, "quote": quote}) else ""


def rating_rows(reply, sections, stage, reader, repo, pool, issue_rows):
    """One `rating` row per reply entry that names a sent item; a quote the script does not find becomes empty."""
    by_number = {str(each["number"]): (item_id, each["path"]) for item_id, each in sections.items()}
    known, rows = {str(issue["number"]): issue for issue in issue_rows}, []
    for entry in reply["ratings"]:
        if not isinstance(entry, dict) or _text(entry, "item") not in by_number:
            continue
        item_id, cited = by_number[_text(entry, "item")]
        got = {key: _text(entry, key) for key in schema.RATING_FIELDS[4:16]}
        got.update({key: got[key].lower() for key in ("real", "worth_filing", "serious", "secret_text")})
        got["secret_text"] = got["secret_text"] if got["secret_text"] in ("", "no") else "yes"
        got["serious"] = "none" if got["serious"] in ("no", "n/a") else got["serious"]  # words for "not serious"
        got["real_quote"] = _kept(repo, pool, got["real_path"], got["real_quote"])
        got["serious_quote"] = _kept(repo, pool, cited, got["serious_quote"])  # the form has no path field for it
        number = got["repeats_issue"].removeprefix("#").strip()
        repeat = number in known and issues.quote_ok(got["repeats_quote"], known[number])
        got.update(repeats_issue=number if repeat else "", repeats_quote=got["repeats_quote"] if repeat else "")
        rows.append(schema.make_row("rating", item_id=item_id, stage=stage, reader=reader, kind="rating", **got))
    return rows


def scan_rows(draft_rows, items, stage):
    """One row of the `reader` `scan` per blocked draft, so that the verdict can be recomputed from the rows alone."""
    blocked = {row["source_ids"].split()[0] for row in draft_rows if row["scan"] == "blocked"}
    return [schema.make_row("rating", item_id=item["item_id"], stage=stage, reader="scan", kind="rating", secret_text="yes")
            for item in items if item["kind"] == "draft" and item["key"] in blocked]


def check_packets(ratings, sections, export):
    """One check per sent item with a single serious mark and no `check` row yet: item id, checking reader, text."""
    checked, found = {row["item_id"] for row in ratings if row["kind"] == "check"}, []
    for item_id, section in sorted(sections.items(), key=lambda each: each[1]["number"]):
        marks = [row for row in ratings if row["item_id"] == item_id and row["kind"] == "rating"
                 and row["reader"] in READERS and row["serious"] not in ("", "none")]
        if len({row["reader"] for row in marks}) != 1 or item_id in checked:
            continue
        blocks = [answer.data_block(f"{label} item {section['number']}", marks[0][field])
                  for label, field in (("concern", "concern"), ("trigger", "trigger"), ("quote", "serious_quote"))]
        text = "\n".join([SPLIT + _part(2, export), section["text"].rstrip("\n"), *blocks]) + "\n"
        found.append({"item_id": item_id, "reader": READERS[1 - READERS.index(marks[0]["reader"])], "text": text})
    return found


def check_row(reply, section, item_id, stage, reader, repo, pool):
    """The `check` row of one item from the checking reader's reply; a failed call (None) gives three empty fields."""
    entries = [each for each in (reply or {}).get("checks", []) if isinstance(each, dict)]
    entry = next((each for each in entries if _text(each, "item") == str(section["number"])), {})
    quote = _kept(repo, pool, _text(entry, "path"), _text(entry, "quote"))  # the path is not stored in the row
    return schema.make_row("rating", item_id=item_id, stage=stage, reader=reader, kind="check", check_quote=quote,
                           check_answer=_text(entry, "answer").lower(), check_reason=_text(entry, "reason"))
