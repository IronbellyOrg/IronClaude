#!/usr/bin/env python3
"""proof_seal.py: seal the owed proof of a diagnosis report, so an edit of the report is refused.

Standard library only. The seal is the chained ledger of stoprule.py. Writes only
proof-seal.jsonl in the folder of the report.

Exit codes: 0 ok, 4 proof still owed (check), 5 refused input, 6 edited after sealing.
Every non-zero exit means "not verified".
"""

import importlib.util
import json
import pathlib
import re
import sys

SKILL_DIR = pathlib.Path(__file__).resolve().parent.parent
TEMPLATE = SKILL_DIR / "refs" / "report-template.md"


def load_sibling(skill, name):
    """Load another skill's script by file path: installed or project copy alike."""
    path = SKILL_DIR.parent / skill / "scripts" / f"{name}.py"
    sys.dont_write_bytecode = True
    try:
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    except (OSError, ImportError, SyntaxError) as exc:
        print(f"cannot load {path}: {exc}", file=sys.stderr)
        sys.exit(5)
    return module


stoprule = load_sibling("sc-spec-panel-stoprule-protocol", "stoprule")
Stop, EXIT_OK = stoprule.Stop, stoprule.EXIT_OK
EXIT_REFUSED, EXIT_EDITED = stoprule.EXIT_STOP, stoprule.EXIT_TAMPER
EXIT_OWED = stoprule.EXIT_HALT

LEDGER = "proof-seal.jsonl"
SECTION = "**Open repair proof**"
REFUSED_LINE = "refused: earlier list not copied"
# The three lines a verifier may change after sealing.
MUTABLE = (
    "  - output without the repair: ",
    "  - output with the repair: ",
    "  - substitute reason: ",
)
IMMUTABLE = ("id", "gate", "command", "boundary", "expected_without", "expected_with")
FIELD_LINES = (
    ("expected_without", "expected without the repair"),
    ("expected_with", "expected with the repair"),
    ("output_without", "output without the repair"),
    ("output_with", "output with the repair"),
    ("substitute_reason", "substitute reason"),
)
# The form of the Item `id` rule in refs/hardening-output-contract.md.
ID_FORM = r"HC[1345]-[1-9][0-9]{0,3}-[0-9]{8}T[0-9]{6}Z"
RECORD_RE = re.compile(
    r"- (?P<id>[^|]+?) \| gate: (?P<gate>[^|]+?) \| command or review: (?P<command>[^|]+?)"
    r" \| real boundary: (?P<boundary>[^|]+?)\s*"
)
# A gate line is judged by its label: "- **HCn ...**:" in bold always counts; any
# other line counts only when the gate name stands alone or carries the template's
# label. Struck-through, commented-out and <placeholder> text is not read; then the
# first word decides, and only an arrow extends it. Limits, on purpose: "- HC1 ✅"
# seals (no status word; the same mark after the bold label is refused), and
# "HC1 current-code run: PASS" seals (it reports a run, not the gate). Neither can
# drop an item: a listed item stays owed in the seal file.
HIDDEN_RE = re.compile(r"<!--.*?(?:-->|$)|~~.*?~~|<[^<>]*>")
GATE = r"HC[0-5](?![^\W_])"
NAMES = rf"{GATE}(?:[\s,/&+*|]+(?:and\s+)?{GATE})*"
EXACT_RE = re.compile(
    rf"[-*+]\s+\*\*\s*({NAMES})([^*]*?)(?:\*\*\s*:|:\s*\*\*)(.*)", re.I
)
WORD = r"(?:n\s*/\s*a|[^\W_]+(?:[_-][^\W_]+)*)(?![^\W_])"
WORD_RE = re.compile(WORD, re.I)
CHAIN_RE = re.compile(
    rf"[\W_]*({WORD}(?:[\s*_`)]*(?:[-=]+>|[→⇒➜])[\W_]*{WORD})*)", re.I
)
VERDICT_RE = re.compile(
    r"[\W_]*Closure verdict(?:[\s*_`]*\([^)]*\))?([\W_]*)(.*)", re.I
)
VERDICT_LINE = "**Closure verdict**:"
PASSING = {"pass", "passed", "n/a", "na"}
OWING = {"pending", "fail", "failed"}
VERDICT_WORDS = (
    "pass",
    "blocked",
    "advisory",
    "not_applicable",
    "blocked-on-authorization",
)


def refuse(message):
    raise Stop(EXIT_REFUSED, f"refused: {message}")


def edited(message):
    raise Stop(EXIT_EDITED, f"edited after sealing: {message}")


# --- the report -------------------------------------------------------------------


def normalised(text):
    """The report with the values of the three verifier lines of the proof section blanked."""
    out, inside = [], False
    for line in text.splitlines(keepends=True):
        if inside:
            for prefix in MUTABLE:
                if line.startswith(prefix):
                    line = prefix + line[len(line.rstrip("\r\n")) :]
        elif line.startswith(SECTION):
            inside = True
        out.append(line)
    return "".join(out)


def template_section():
    """(header tail, fixed sentences) of the proof section in the report template."""
    lines = stoprule.read_text(TEMPLATE).splitlines()
    for start, line in enumerate(lines):
        if line.startswith(SECTION + " ("):
            fixed = set()
            for body in lines[start + 1 :]:
                if body.startswith("````"):
                    break
                if body.strip() and not body.startswith(("- ", "  - ")):
                    fixed.add(body.strip())
            return line[len(SECTION) :].strip(), fixed
    refuse(f"{TEMPLATE} holds no {SECTION} block")


def parse_items(lines):
    """The records of the section body; refuse anything that is not the record shape."""
    _, fixed = template_section()
    items, none, n = [], 0, 0
    while n < len(lines):
        line = lines[n].rstrip()
        n += 1
        if not line or line.strip() in fixed:
            continue
        if line in ("none", "`none`"):
            none += 1
            continue
        if line == REFUSED_LINE:
            refuse(f"the section holds '{REFUSED_LINE}'; this report is never sealed")
        match = RECORD_RE.fullmatch(line)
        if not match:
            refuse(f"not the record shape: {line[:80]!r}")
        item = match.groupdict()
        for key, label in FIELD_LINES:
            prefix = f"  - {label}: "
            if n >= len(lines) or not lines[n].startswith(prefix):
                refuse(f"item {item['id']!r} lacks its '{label}' line")
            item[key] = lines[n][len(prefix) :].strip()
            if not item[key]:
                refuse(f"item {item['id']!r} has an empty '{label}' line")
            n += 1
        if not re.fullmatch(ID_FORM, item["id"]):
            refuse(f"bad item id {item['id']!r}")
        if item["id"].split("-")[0] != item["gate"]:
            refuse(f"item {item['id']} has gate {item['gate']!r}")
        if any(item["id"] == other["id"] for other in items):
            refuse(f"item id {item['id']} appears twice")
        items.append(item)
    if none > 1 or (none and items) or not (none or items):
        refuse("the section holds neither exactly 'none' nor records only")
    return items


def parse_report(text):
    """(items, lines before the proof section) of a report."""
    lines = text.splitlines()
    heads = [n for n, line in enumerate(lines) if line.startswith(SECTION)]
    if len(heads) > 1:
        refuse("the report has more than one proof section")
    if not heads:
        return [], lines
    tail, _ = template_section()
    if lines[heads[0]][len(SECTION) :].strip() not in ("", ":", tail):
        refuse("the proof section heading holds other text")
    return parse_items(lines[heads[0] + 1 :]), lines[: heads[0]]


def label_words(text):
    return tuple(re.findall(r"[^\W_]+", text.lower()))


def gate_labels():
    """The gate labels of the report template, as word tuples."""
    lines = stoprule.read_text(TEMPLATE).splitlines()
    return {label_words(m[2]) for m in map(EXACT_RE.match, lines) if m}


def plain_re(labels):
    """A line that names a gate alone or with the template's label, in any marks."""
    label = "|".join(r"[\W_]+".join(words) for words in sorted(labels))
    return re.compile(
        rf"[\W_]*(?:(?:\d+[.)]|\[x\])[\W_]*)*({NAMES})"
        rf"(?:[\W_]+(?:{label})(?![^\W_]))?([\W_]*)(.*)",
        re.I,
    )


def stated(marks, rest):
    """The status words; [] when the first word only opens a phrase ("PASS criteria")."""
    chain = CHAIN_RE.match(rest)
    if not chain:
        return []
    phrase = re.match(r"[\s*_`]+[^\W_]", rest[chain.end() :])
    if phrase and not set(marks) & set(":|=-–—"):
        return []
    return ["".join(word.split()).lower() for word in WORD_RE.findall(chain[1])]


def gate_line(line, labels, plain):
    """(gates, status words, is the template's own line) of one line."""
    text = HIDDEN_RE.sub("", line)
    if match := EXACT_RE.match(text):
        label = label_words(match[2])
        found, own = stated(":", match[3]), not label or label in labels
    elif match := plain.match(text):
        found, own = stated(match[2], match[3]), False
    else:
        return set(), [], False
    return set(re.findall(r"HC[0-5]", match[1].upper())), found, own


def check_verdict(line):
    """While an item is owed, no verdict line may say pass."""
    text = HIDDEN_RE.sub("", line)
    if not (match := VERDICT_RE.match(text)):
        return
    found = stated(match[1], match[2])
    unreadable = not found or found[0] not in VERDICT_WORDS
    if {"pass", "passed"} & set(found) or (
        text.startswith(VERDICT_LINE) and unreadable
    ):
        refuse(
            "an item is owed, so the closure verdict must read blocked, advisory,"
            f" not_applicable or blocked-on-authorization: {line.strip()[:80]!r}"
        )


def check_gates(items, lines):
    """Refuse a report whose gate or verdict lines do not agree with its owed items.

    A gate line that reads PENDING needs a listed item of that gate. For a listed
    gate no gate line may state PASS or N/A, and the template's own line must read
    PENDING or FAIL.
    """
    labels = gate_labels()
    plain = plain_re(labels)
    listed = {item["gate"]: item["id"] for item in items}
    for line in lines:
        if items:
            check_verdict(line)
        gates, found, own = gate_line(line, labels, plain)
        unread = (
            own
            and not set(found[:1]) & (PASSING | OWING)
            and re.search(r"\bpending\b", line, re.I)
        )
        bare = sorted(gates - listed.keys())
        if bare and ("pending" in found or unread):
            refuse(
                "a gate line shows PENDING but the report lists no owed item for"
                f" {bare[0]}"
            )
        if owed := sorted(gates & listed.keys()):
            if PASSING & set(found) or (own and not OWING & set(found[:1])):
                refuse(
                    f"item {listed[owed[0]]} is owed but a {owed[0]} line does not"
                    f" read PENDING or FAIL: {line.strip()[:80]!r}"
                )


# --- the ledger -------------------------------------------------------------------


def ledger_path(report):
    return pathlib.Path(report).parent / LEDGER


def load_records(path):
    """Every record of a ledger whose chain holds; [] when there is no ledger."""
    if path.is_symlink():
        refuse(f"{path} is a link")
    if not path.exists():
        return []
    records = []
    for n, raw in enumerate(stoprule.read_text(path).splitlines(), start=1):
        if not raw.strip():
            continue
        try:
            rec = json.loads(raw)
        except json.JSONDecodeError:
            edited(f"seal file line {n} is not JSON")
        if not isinstance(rec, dict) or rec.get("k") not in ("proof-seal", "chain"):
            edited(f"seal file line {n} is not a seal record")
        records.append(rec)
    for n, rec in enumerate(records):
        if rec["k"] == "chain" and rec.get("sha256") != stoprule.script_hash(
            records[:n]
        ):
            edited(f"a seal record before link {n + 1} was changed")
    if records and records[-1]["k"] != "chain":
        edited("a record follows the last chain link")
    return records


def is_refused(records):
    return any(rec.get("refused") for rec in records)


def append(path, records, new):
    """Append ``new`` and its chain link; return the link."""
    added = stoprule.chained(records, [new])
    head = ""
    if path.exists() and path.read_bytes()[-1:] not in (b"", b"\n"):
        head = "\n"
    with open(path, "a", encoding="utf-8") as handle:
        handle.write(head + "".join(stoprule.dump(r) + "\n" for r in added))
    return added[-1]["sha256"]


def union(records_items, into=None):
    """Items by id, never dropped; the same id may not change its immutable fields."""
    owed = {} if into is None else into
    for item in records_items:
        old = owed.get(item["id"])
        if old and any(old[k] != item[k] for k in IMMUTABLE):
            edited(f"item {item['id']} was sealed with other fields")
        owed[item["id"]] = item
    return owed


def sealed(report):
    """(chain links, owed items by id) of a report that still matches its seal."""
    records = load_records(ledger_path(report))
    if is_refused(records):
        refuse("the seal file holds a refused record")
    seals = [r for r in records if r["k"] == "proof-seal"]
    if not seals:
        refuse(f"no seal for this report ({ledger_path(report)})")
    text = stoprule.read_text(report)
    if stoprule.sha256_text(normalised(text)) != seals[-1]["report"]:
        edited("the report differs from the one that was sealed")
    owed = {}
    for rec in seals:
        union(rec["items"], into=owed)
    return [r["sha256"] for r in records if r["k"] == "chain"], owed


def require_pins(links, pins):
    for pin in pins:
        if pin not in links:
            edited(f"pin {pin[:16]} is no link of the seal file")


def require_latest(report, links, pins):
    """A pinned report must still be at a pinned seal: a later one was never recorded."""
    if pins and links[-1] not in pins:
        edited(f"{report}: its latest seal is not the one a given pin records")


def shape(item):
    """One item in the record shape."""
    head = (
        f"- {item['id']} | gate: {item['gate']} | command or review: {item['command']}"
        f" | real boundary: {item['boundary']}"
    )
    return "\n".join([head] + [f"  - {label}: {item[k]}" for k, label in FIELD_LINES])


# --- check: the saved outputs -----------------------------------------------------

# The five header lines of a captured summary (superclaude evidence capture).
HEADER = ("exit code: ", "result: ", "complete: ", "summary: kind=", "raw: ")
# The command line above a header that copied a file: it describes the copying.
COPY_RE = re.compile(r"argv: (?:\S*/)?cat(?: |$)")


def header_blocks(path):
    """((exit code, result) of every summary header, original missing) of a file.

    A copy holds the original's header below its own. A cut-down copy of a long run
    can lose it; the original is then missing and only the copying is described. A
    copy of a review record has no original header.
    """
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    found, missing = [], False
    for n in range(len(lines) - len(HEADER) + 1):
        if all(lines[n + i].startswith(head) for i, head in enumerate(HEADER)):
            found.append((lines[n][len(HEADER[0]) :], lines[n + 1][len(HEADER[1]) :]))
            copy = n > 0 and COPY_RE.match(lines[n - 1])
            review = lines[n + 3].startswith("summary: kind=review ")
            missing = bool(copy) and not review  # only the last header has none below
    return found, missing


def judge(path, with_repair):
    """Why this saved output does not count, or None."""
    if path.is_symlink() or (path.exists() and not path.is_file()):
        return f"{path.name} is not a regular file"
    if not path.exists():
        return f"{path.name} is missing"
    blocks, original_missing = header_blocks(path)
    if not blocks:
        return f"{path.name} holds no captured summary header"
    if original_missing:
        return f"{path.name} is a copy without the original's header"
    if with_repair:
        if any(code != "0" or result != "pass" for code, result in blocks):
            return f"{path.name} is not a passing run"
    elif any(c == "none" or r in ("not-run", "interrupted") for c, r in blocks):
        return f"{path.name} records a run that did not happen"
    return None


def unproven(item_id, folders):
    """Why the item lacks a saved output, or None. Names come from the sealed id only."""
    reasons = [judge(d / f"{item_id}-without.md", False) for d in folders]
    if all(reasons):
        return next((r for r in reasons if not r.endswith("is missing")), reasons[-1])
    return judge(folders[-1] / f"{item_id}-with.md", True)


def package_anchor(package):
    """(pins, proof folder) of a plan package whose plan and source match its ledger."""
    pkg = pathlib.Path(package).resolve()
    plan, source, progress = (
        pkg / f"{pkg.name}.md",
        pkg / "source.md",
        pkg / "progress.md",
    )
    for path in (plan, source, progress):
        if path.is_symlink() or not path.is_file():
            refuse(f"{path} is not a regular file")
    archive = load_sibling("sc-implement-protocol", "archive_workspace")
    try:
        recs = archive._parse_ledger(progress)
        archive.check_pin(
            recs, stoprule.sha256_file(plan), stoprule.sha256_file(source)
        )
    except archive.ArchiveError as exc:
        if exc.code == "E-ARCHIVE-PIN":
            edited(f"{pkg.name}: {exc.msg}")
        refuse(f"{pkg.name}: {exc.msg}")
    except (OSError, UnicodeDecodeError) as exc:
        refuse(f"{pkg.name}: {exc}")
    pins = re.findall(
        r"(?m)^open_proof_seal: ([0-9a-f]{64})[ \t]*$", stoprule.read_text(source)
    )
    if not pins:
        refuse(f"{source} holds no open_proof_seal line")
    return pins, pkg / "artifacts"


def cmd_check(args):
    pins = args.pin or []
    if args.package:
        if args.proof_dir or pins:
            refuse(
                "--package reads its own pins and proofs; drop --proof-dir and --pin"
            )
        pins, folder = package_anchor(args.package)
        folders = [folder]
    else:
        if not (args.proof_dir and pins):
            refuse("no anchor: give --package, or --proof-dir with --pin")
        folders = [pathlib.Path(d) for d in args.proof_dir]
    owed, seen = {}, set()
    for report in args.report:
        links, items = sealed(report)
        require_latest(report, links, pins)
        seen.update(links)
        union(items.values(), into=owed)
    require_pins(seen, pins)
    failed = 0
    for item_id in owed:
        if why := unproven(item_id, folders):
            print(f"unverified: {item_id} ({why})")
            failed += 1
    if failed:
        return EXIT_OWED
    print(f"proof complete: {len(owed)} item(s)")
    return EXIT_OK


# --- commands ---------------------------------------------------------------------


def cmd_seal(args):
    path = ledger_path(args.report)
    records = load_records(path)
    if args.refused:
        if is_refused(records):
            print("refused record already present")
        else:
            append(path, records, {"k": "proof-seal", "refused": True})
            print("refused record written: this seal file is refused from now on")
        return EXIT_OK
    if is_refused(records):
        refuse("the seal file holds a refused record")
    text = stoprule.read_text(args.report)
    items, lines = parse_report(text)
    check_gates(items, lines)
    owed = {}
    for rec in records:
        union(rec.get("items", []), into=owed)
    for item in items:
        old = owed.get(item["id"])
        if old and any(old[k] != item[k] for k in IMMUTABLE):
            refuse(f"item {item['id']} is already sealed with other fields")
    record = {
        "k": "proof-seal",
        "report": stoprule.sha256_text(normalised(text)),
        "items": items,
    }
    print(f"seal: {append(path, records, record)}")
    return EXIT_OK


def cmd_list(args):
    links, owed = sealed(args.report)
    require_pins(links, args.pin or [])
    require_latest(args.report, links, args.pin or [])
    print(f"seal: {links[-1]}")
    for item in owed.values():
        print(shape(item))
    return EXIT_OK


def build_parser():
    p = stoprule.Parser(prog="proof_seal.py", description=__doc__.splitlines()[0])
    sub = p.add_subparsers(dest="cmd", required=True, parser_class=stoprule.Parser)
    seal = sub.add_parser(
        "seal", help="append the report's owed proof to the seal file"
    )
    seal.add_argument("--report", required=True)
    seal.add_argument(
        "--refused",
        action="store_true",
        help="record that this report cannot be sealed; the seal file is refused for good",
    )
    seal.set_defaults(func=cmd_seal)
    lst = sub.add_parser("list", help="print the owed items from the seal file")
    lst.add_argument("--report", required=True)
    lst.add_argument("--pin", action="append")
    lst.set_defaults(func=cmd_list)
    check = sub.add_parser("check", help="exit 0 only when every owed item has proof")
    check.add_argument("--report", action="append", required=True)
    check.add_argument("--package", help="plan package: its pins and artifacts folder")
    check.add_argument("--proof-dir", action="append")
    check.add_argument("--pin", action="append")
    check.set_defaults(func=cmd_check)
    return p


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except Stop as exc:
        print(exc.message, file=sys.stderr)
        return exc.code


if __name__ == "__main__":
    sys.exit(main())
