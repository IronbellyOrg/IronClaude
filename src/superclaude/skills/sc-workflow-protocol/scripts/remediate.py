#!/usr/bin/env python3
"""Surgical-remediation helper for /sc:workflow (standard library only).

Subcommands (``route``, ``mark``, ``medium-ids`` and ``complexity`` take no
``--root``, the others take ``--root <checkout>``; failures print
``E-REMEDIATE-*`` (or the helper's ``E-ARCHIVE-*``) on stderr and exit 1):

  route      print the remediation route as JSON (reads `--review` and the package's prior-findings.md when given)
  reserve    pick a new package id and create the empty leaf in to-do/
  prepare    private copy of the old plan + source under /tmp
  archive    move a superseded package to archive/ and mark its contract
  place      fill the reserved leaf with the repaired package (surgical route)
  restore    undo ``archive`` (package back to to-do/, contract as before)
  mark       the one writer of review_verdict/open_blockers/superseded_by/...
  release    remove the reserved leaf when it is empty or holds only place output
  medium-ids read-only: the Medium findings still open in a loop, as R<k>:<id>
             (takes --package and --review)
  gate       read-only check that no plan package the branch touches carries a
             failed review (``E-PLAN-REVIEW-FAIL``) or a bad contract
             (``E-PLAN-CONTRACT``); prints JSON, exits 1 when it refuses
  complexity print whether the plan of --package counts as simple

Every move uses ``rename_noreplace`` of the sibling sc-implement-protocol
skill (loaded by file path); contracts are edited as text, never as YAML.
"""

import argparse
import datetime
import difflib
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

FORCED_ROUTES = ("none", "surgical", "regenerate")  # choices of --forced
ROUTES = FORCED_ROUTES + ("medium",)  # every route a package contract can carry
PRINTED_ROUTES = ROUTES + ("escalate",)  # every value `route` can print
MAX_FIX_CYCLES = 3  # blocker fix cycles in one loop (4 reviews, issue 1350); a regeneration counts as one

ID_RE = re.compile(r"^TASK-WF-([a-z][A-Za-z0-9]{0,15})-(\d{8}-\d{6})(?:-[2-9])?$")
COUNT_KEYS = ("blocking", "label_high", "medium", "note")
HELPER_PATH = (
    Path(__file__).resolve().parent.parent.parent
    / "sc-implement-protocol"
    / "scripts"
    / "archive_workspace.py"
)
UNDO_NAME = "archive-undo.txt"
# the routes `place` writes into the contract it creates
PLACE_ROUTES = ("surgical", "medium")
# keys of the superseded package contract that `place` carries forward unchanged
LINEAGE_KEYS = ("regenerations", "medium_pass")
# files `place` writes (relative to the new package); release removes only these
PLACE_FILES = (
    "{id}.md",
    "source.md",
    "return-contract.yaml",
    "artifacts/plan.diff",
    "artifacts/prior-findings.md",
    "artifacts/old-plan.md",
    "artifacts/revision-log.md",
)


class RemediateError(Exception):
    def __init__(self, code, msg):
        super().__init__(msg)
        self.code, self.msg = code, msg


# --------------------------------------------------------------------- route
# A full regenerate happens only at the first review of a plan (a package whose contract
# has no ``remediation_route``); every later review with blockers is repaired surgically,
# whatever the counts, for at most MAX_FIX_CYCLES cycles (a regeneration counts as one).
# Once no blocker is open, a plan with Medium findings gets one Medium-only pass (the
# ``medium`` route); that pass and its one final review sit outside the cap (issue 1319).
# Row R0 stops earlier: a blocker that is open or regressed in two reviews in a row
# (``repeats`` above 0) escalates at once, before the cap (issue 1414).


def route(
    blocking,
    label_high,
    medium,
    *,
    first_review,
    fix_cycles=0,
    medium_pass_used=False,
    forced=None,
    owner_order=False,
    repeats=0,
):
    """Return (route, forced). Rows R0 to R9, first match wins.

    ``first_review`` is true when the package under review has no ``remediation_route``;
    ``fix_cycles`` counts the blocker fix cycles already run in this loop and
    ``medium_pass_used`` is true once a Medium pass was placed. A row that changes a forced
    route prints ``forced`` false. An explicit owner order (``owner_order`` with ``forced``)
    keeps a forced route; the script cannot verify an order. ``repeats`` counts the blocking
    findings of this review that repeat a blocker open or regressed in the review before;
    it is at most ``blocking``.
    """
    for name, v in (
        ("blocking", blocking),
        ("label_high", label_high),
        ("medium", medium),
        ("fix_cycles", fix_cycles),
        ("repeats", repeats),
    ):
        if isinstance(v, bool) or not isinstance(v, int) or v < 0:
            raise ValueError(f"{name} must be a non-negative integer, got {v!r}")
    for name, v in (
        ("first_review", first_review),
        ("medium_pass_used", medium_pass_used),
        ("owner_order", owner_order),
    ):
        if not isinstance(v, bool):
            raise ValueError(f"{name} must be a bool, got {v!r}")
    if fix_cycles > MAX_FIX_CYCLES:
        raise ValueError(f"fix_cycles is at most {MAX_FIX_CYCLES}, got {fix_cycles}")
    if forced is not None and forced not in FORCED_ROUTES:
        raise ValueError(f"forced must be one of {FORCED_ROUTES}, got {forced!r}")
    if first_review and (fix_cycles > 0 or medium_pass_used):
        raise ValueError("a first review has no fix cycle and no Medium pass behind it")
    if first_review and repeats > 0:
        raise ValueError("a first review has no repeat")
    if repeats > blocking:
        raise ValueError(
            f"a repeat is an open blocker: repeats <= blocking, got {repeats} > {blocking}"
        )
    if blocking > 0 and repeats > 0:  # R0
        return "escalate", False
    if blocking and fix_cycles >= MAX_FIX_CYCLES:  # R1
        return "escalate", False
    if forced == "regenerate" and not first_review:  # R2
        forced = None
    if (
        forced is not None
        and owner_order
        and not (forced == "surgical" and blocking == 0)
    ):  # R3
        return forced, True
    if forced == "surgical" and blocking == 0:  # R4
        return ("medium" if medium >= 1 and not medium_pass_used else "none"), False
    if first_review and blocking > 6:  # R5
        return "regenerate", False
    if forced is not None:  # R6
        return forced, True
    if blocking == 0:  # R7
        if medium == 0:
            return "none", False
        if first_review and medium >= 10:
            return "regenerate", False
        return ("none" if medium_pass_used else "medium"), False
    if first_review and (blocking >= 4 or label_high >= 6 or medium >= 10):  # R8
        return "regenerate", False
    return "surgical", False  # R9


def _count(text):
    try:
        v = int(text)
    except ValueError:
        raise argparse.ArgumentTypeError(f"not an integer: {text!r}")
    if v < 0:
        raise argparse.ArgumentTypeError(f"negative count: {v}")
    return v


def _cycles(text):
    v = _count(text)
    if v > MAX_FIX_CYCLES:
        raise argparse.ArgumentTypeError(f"at most {MAX_FIX_CYCLES} fix cycles: {v}")
    return v


def _cmd_route(args):
    pkg, tasks, contract = _validate_package(args.package)
    first_review = _read_contract_key(contract, "remediation_route") is None
    used = _read_contract_key(contract, "medium_pass") == "used"
    cycles = _chain_cycles(tasks, pkg)
    if args.fix_cycles != cycles:
        _fail(
            "E-REMEDIATE-ARGS",
            f"--fix-cycles {args.fix_cycles} differs from the {cycles} fix cycle(s) "
            f"counted from the supersedes chain of {pkg.name}",
        )
    review = args.review
    # the one state row R1 decides alone: a card changes nothing there, so none is required or read
    decided = args.blocking >= 1 and cycles >= MAX_FIX_CYCLES
    head_open = _surgical_open(pkg)
    simple = head_open and _complexity(_read_source_text(pkg))
    if review is not None:
        if not head_open:
            _fail(
                "E-REMEDIATE-ARGS",
                "--review is only for the re-review of a placed surgical package",
            )
        if os.path.islink(review) or not Path(review).is_file():  # V1
            _fail("E-REMEDIATE-SOURCE", f"--review {review} must be a regular file")
    before = pkg / "artifacts" / "prior-findings.md"  # the review before
    if not decided and review is not None:
        if os.path.islink(before) or not before.is_file():  # V2
            _fail(
                "E-REMEDIATE-SOURCE",
                f"{before} is missing: the review before cannot be read",
            )
        before_text = before.read_text(encoding="utf-8", errors="replace")
        finds, priors = _check_current_card(
            Path(review).read_text(encoding="utf-8", errors="replace"),
            before_text,
            blocking=args.blocking,
            cycles=cycles,
            review_label=str(review),
            prior_label=str(before),
        )
        _check_prior_lines(priors, str(review))
        regraded_check(
            finds,
            priors,
            before_text,
            simple=simple,
            cycles=cycles,
            review_label=str(review),
            prior_label=str(before),
        )
    elif not decided and simple:
        _fail(
            "E-REMEDIATE-ARGS",
            "--review is required for the re-review of a Simple surgical package",
        )
    repeats = 0
    parent = _narrow_state(tasks, pkg, args.blocking, cycles)
    if parent is not None:
        if review is None:
            _fail(
                "E-REMEDIATE-ARGS",
                "--review is required for the re-review of a second surgical package "
                "in a row",
            )
        grand = parent / "artifacts" / "prior-findings.md"  # the review before that
        grand_text = None
        if not os.path.islink(grand) and grand.is_file():
            grand_text = grand.read_text(encoding="utf-8", errors="replace")
        repeats, _ = repeat_count(
            Path(review).read_text(encoding="utf-8", errors="replace"),
            before.read_text(encoding="utf-8", errors="replace"),
            cycles,
            grand_text,
            blocking=args.blocking,
            review_label=str(review),
            prior_label=str(before),
        )
    try:
        r, forced = route(
            args.blocking,
            args.label_high,
            args.medium,
            first_review=first_review,
            fix_cycles=cycles,
            medium_pass_used=used,
            forced=args.forced,
            owner_order=args.owner_order,
            repeats=repeats,
        )
    except ValueError as exc:  # main catches only RemediateError and OSError
        _fail("E-REMEDIATE-CONTRACT", f"inconsistent package state: {exc}")
    print(json.dumps({"route": r, "forced": forced}))
    return 0


# spaces and tabs only: `\s*` would also cross a line end, so a bare "- Complexity:" line
# followed by a line that starts with "Simple" would read as a Simple label
_COMPLEXITY_RE = re.compile(r"^- Complexity:[ \t]*([A-Za-z]+)", re.M)


def _complexity(source_text):
    """True when ``source.md`` text labels the plan Simple: exactly one ``- Complexity:`` line
    whose leading word, lower-cased, is ``simple`` (``simple,`` and ``simple (rubric: x)`` count).
    Takes the text, never a path: zero lines, two or more lines or any other word is False."""
    words = _COMPLEXITY_RE.findall(source_text)
    return len(words) == 1 and words[0].lower() == "simple"


def _read_source_text(pkg):
    """The text of ``<pkg>/source.md``, or ``""`` when it is missing, not a regular file, a
    symlink or unreadable. Decodes with ``errors="replace"`` (as ``_cmd_route`` reads reviews),
    because ``main`` catches only ``RemediateError`` and ``OSError``."""
    path = Path(pkg) / "source.md"
    if os.path.islink(path) or not path.is_file():
        return ""
    try:
        return path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return ""


def _cmd_complexity(args):
    pkg, _, _ = _validate_package(args.package)
    print(json.dumps({"simple": _complexity(_read_source_text(pkg))}))
    return 0


# ------------------------------------------------------------------- helpers
def _fail(code, msg):
    raise RemediateError(code, msg)


def _check_id(value, what):
    if not isinstance(value, str) or not ID_RE.match(value):
        _fail("E-REMEDIATE-ID", f"{what} is not a TASK-WF package id: {value!r}")
    return value


def _tasks(root):
    root = Path(os.path.realpath(root))
    if not os.path.lexists(root / ".git"):
        _fail("E-REMEDIATE-ROOT", f"{root} is not a checkout root (.git missing)")
    return root, root / ".dev" / "tasks"


def _real_dir(p):
    return os.path.isdir(p) and not os.path.islink(p)


def _check_tree(root, tasks):
    """Fail closed unless .dev, tasks, to-do and archive (those that exist) are real dirs."""
    for d in (root / ".dev", tasks, tasks / "to-do", tasks / "archive"):
        if os.path.islink(d) or (os.path.lexists(d) and not os.path.isdir(d)):
            _fail(
                "E-REMEDIATE-ROOT",
                f"{d} must be a real directory (no symlink); nothing moved",
            )


def _load_helper():
    if not HELPER_PATH.is_file():
        _fail(
            "E-REMEDIATE-HELPER",
            f"sibling helper missing, nothing moved: {HELPER_PATH}",
        )
    spec = importlib.util.spec_from_file_location(
        "archive_workspace_helper", HELPER_PATH
    )
    mod = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(mod)
    except Exception as exc:  # fail closed on any load problem
        _fail("E-REMEDIATE-HELPER", f"cannot load {HELPER_PATH}: {exc}")
    if not hasattr(mod, "rename_noreplace"):
        _fail("E-REMEDIATE-HELPER", f"{HELPER_PATH} has no rename_noreplace")
    return mod


def _move(helper, src, dst):
    try:
        helper.rename_noreplace(str(src), str(dst))
    except RemediateError:
        raise
    except Exception as exc:
        code = getattr(exc, "code", "E-REMEDIATE-MOVE")
        _fail(code, getattr(exc, "msg", str(exc)))


def _sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _write_atomic(path, text):
    tmp = f"{path}.tmp-{os.getpid()}"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def _write_new(path, data):
    """Exclusive create (never overwrites)."""
    binary = isinstance(data, bytes)
    try:
        f = open(
            path, "xb" if binary else "x", **({} if binary else {"encoding": "utf-8"})
        )
    except FileExistsError:
        raise  # not ours: never remove it
    try:
        with f:
            f.write(data)
    except BaseException:
        try:  # the file is ours (just created); do not leave a partial one
            os.unlink(path)
        except OSError:
            pass
        raise


def _parse_counts(text):
    try:
        obj = json.loads(text)
    except ValueError as exc:
        _fail("E-REMEDIATE-COUNTS", f"--finding-counts is not JSON: {exc}")
    if (
        not isinstance(obj, dict)
        or set(obj) != set(COUNT_KEYS)
        or any(
            isinstance(v, bool) or not isinstance(v, int) or v < 0 for v in obj.values()
        )
    ):
        _fail(
            "E-REMEDIATE-COUNTS",
            f"--finding-counts needs exactly {COUNT_KEYS} as non-negative integers",
        )
    return "{" + ", ".join(f'"{k}": {obj[k]}' for k in COUNT_KEYS) + "}"


# ------------------------------------------------------ contract text edits
def _key_idx(lines, key):
    rx = re.compile(rf"^{re.escape(key)}:(\s|$)")
    return [i for i, ln in enumerate(lines) if rx.match(ln)]


def _block_end(lines, i):
    """Index after the block lines (indented or '- ') that follow top-level line i."""
    j = i + 1
    last = i
    while j < len(lines):
        ln = lines[j]
        if ln.strip() == "":
            j += 1
            continue
        if ln[0] in " \t" or ln.startswith("- "):
            last = j
            j += 1
            continue
        break
    return last + 1


def _ins(lines, ops, idx, line):
    lines.insert(idx, line)
    ops.append(["ins", idx, line])


def _rep(lines, ops, idx, new):
    ops.append(["rep", idx, new, lines[idx]])
    lines[idx] = new


def _del(lines, ops, idx):
    ops.append(["del", idx, lines[idx]])
    del lines[idx]


def _append_idx(lines):
    return len(lines) - 1 if lines and lines[-1] == "" else len(lines)


def _set_key(lines, ops, key, value):
    """Replace the line of an existing key (dropping its block), else append once."""
    hits = _key_idx(lines, key)
    if len(hits) > 1:
        _fail("E-REMEDIATE-CONTRACT", f"key {key} already appears {len(hits)} times")
    new = f"{key}: {value}"
    if hits:
        i = hits[0]
        for _ in range(_block_end(lines, i) - i - 1):
            _del(lines, ops, i + 1)
        _rep(lines, ops, i, new)
    else:
        _ins(lines, ops, _append_idx(lines), new)


def _add_unresolved(lines, ops, item):
    q = json.dumps(item)
    hits = _key_idx(lines, "unresolved")
    if len(hits) > 1:
        _fail("E-REMEDIATE-CONTRACT", "key unresolved appears more than once")
    if not hits:
        at = _append_idx(lines)
        _ins(lines, ops, at, "unresolved:")
        _ins(lines, ops, at + 1, f"  - {q}")
        return
    i = hits[0]
    rest = lines[i].split(":", 1)[1].strip()
    if rest in ("", "~", "null", "[]"):
        if rest:
            _rep(lines, ops, i, "unresolved:")
            end = i + 1
        else:
            end = _block_end(lines, i)
        indent = "  "
        for ln in lines[i + 1 : end]:
            m = re.match(r"^(\s*)- ", ln)
            if m:
                indent = m.group(1)
                break
        _ins(lines, ops, end, f"{indent}- {q}")
    elif rest.startswith("[") and rest.endswith("]"):
        _rep(lines, ops, i, lines[i][: lines[i].rindex("]")] + f", {q}]")
    else:
        _fail("E-REMEDIATE-CONTRACT", f"cannot edit unresolved value: {rest!r}")


def _undo_ops(lines, ops):
    """Reverse `ops` (recorded by the helpers above) on `lines`; raise on mismatch."""
    for op in reversed(ops):
        kind = op[0]
        if kind == "ins":
            _, idx, line = op
            if idx >= len(lines) or lines[idx] != line:
                _fail(
                    "E-REMEDIATE-RESTORE",
                    f"contract changed since archive (line {idx})",
                )
            del lines[idx]
        elif kind == "rep":
            _, idx, new, orig = op
            if idx >= len(lines) or lines[idx] != new:
                _fail(
                    "E-REMEDIATE-RESTORE",
                    f"contract changed since archive (line {idx})",
                )
            lines[idx] = orig
        elif kind == "del":
            _, idx, orig = op
            lines.insert(idx, orig)
        else:
            _fail("E-REMEDIATE-RESTORE", f"unknown undo op {kind!r}")


# ------------------------------------------------------------------- reserve
def reserve(root, old_id, now=None):
    _check_id(old_id, "--old-id")
    root, tasks = _tasks(root)
    if not _real_dir(tasks / "to-do" / old_id):
        _fail(
            "E-REMEDIATE-SOURCE", f"{tasks / 'to-do' / old_id} is not a real directory"
        )
    subject = ID_RE.match(old_id).group(1)
    stamp = now or datetime.datetime.now(datetime.timezone.utc).strftime(
        "%Y%m%d-%H%M%S"
    )
    base = f"TASK-WF-{subject}-{stamp}"
    _check_id(base, "computed id")
    todo = tasks / "to-do"
    for suffix in [""] + [f"-{n}" for n in range(2, 10)]:
        cand = base + suffix
        if any(os.path.lexists(tasks / d / cand) for d in ("to-do", "done", "archive")):
            continue
        try:
            os.mkdir(todo / cand)  # plain exclusive mkdir, never -p
        except FileExistsError:
            continue
        return cand
    _fail("E-PACKAGE-COLLISION", f"{base} and suffixes -2..-9 are all taken")


# ------------------------------------------------------------------- prepare
def prepare(root, old_id, new_id):
    _check_id(old_id, "--old-id")
    _check_id(new_id, "--new-id")
    root, tasks = _tasks(root)
    old = tasks / "to-do" / old_id
    if not _real_dir(tasks / "to-do" / new_id):
        _fail("E-REMEDIATE-LEAF", f"reserved leaf missing: {tasks / 'to-do' / new_id}")
    plan, source = old / f"{old_id}.md", old / "source.md"
    for f in (plan, source):
        if os.path.islink(f) or not f.is_file():
            _fail("E-REMEDIATE-SOURCE", f"{f} must be a regular file")
    text = plan.read_text(encoding="utf-8")
    m = re.match(r"^(---\n)(.*?)(\n---\n)", text, re.S)
    if not m or not re.search(r"^slug:.*$", m.group(2), re.M):
        _fail("E-REMEDIATE-SOURCE", "plan has no front-matter slug line")
    front = re.sub(r"^slug:.*$", f"slug: {new_id}", m.group(2), count=1, flags=re.M)
    new_text = m.group(1) + front + m.group(3) + text[m.end() :]
    tmp = tempfile.mkdtemp(
        prefix="sc-workflow-revise.", dir="/tmp"
    )  # mktemp -d semantics
    copy = Path(tmp) / new_id
    copy.mkdir()
    (copy / f"{new_id}.md").write_text(new_text, encoding="utf-8")
    (copy / "source.md").write_bytes(source.read_bytes())
    return {"tmp_dir": tmp, "copy_dir": str(copy), "old_plan_sha256": _sha(plan)}


# ------------------------------------------------------------------- archive
def _contract_edit(text, key_values, item=None):
    lines = text.split("\n")
    ops = []
    if item is not None:
        _add_unresolved(lines, ops, item)
    for k, v in key_values:
        _set_key(lines, ops, k, v)
    return "\n".join(lines), ops


def _has_superseded_warning(text):
    """True when an item of the top-level `unresolved` list starts with SUPERSEDED.

    A mention elsewhere (another item's prose, the `superseded_by` key) is not a
    warning about this package. Reads the same list shapes `_add_unresolved` edits.
    """
    lines = text.split("\n")
    hits = _key_idx(lines, "unresolved")
    if not hits:
        return False
    i = hits[0]
    rest = lines[i].split(":", 1)[1].strip()
    if rest.startswith("["):
        # quote-aware: a comma inside one quoted item does not start a new item
        inner = rest[1 : rest.rfind("]")] if "]" in rest else rest[1:]
        items = re.findall(
            r"""\s*("(?:[^"\\]|\\.)*"|'(?:[^']|'')*'|[^,"']+)\s*(?:,|$)""", inner
        )
    else:
        items = []
        for ln in lines[i + 1 : _block_end(lines, i)]:
            m = re.match(r"^\s*-\s+(.*)$", ln)
            if m:
                items.append(m.group(1))
    return any(
        re.match(r"superseded\b", it.strip().lstrip("\"'"), re.I) for it in items
    )


def archive(root, package, superseded_by):
    root, tasks = _tasks(root)
    _check_tree(root, tasks)
    pkg = Path(os.path.abspath(package))
    old_id = _check_id(pkg.name, "package")
    if os.path.realpath(pkg.parent) != str(tasks / "to-do"):
        _fail("E-REMEDIATE-SOURCE", f"{pkg} is not a direct child of to-do/ in {root}")
    if superseded_by != "none":
        _check_id(superseded_by, "--superseded-by")
    src, dst = tasks / "to-do" / old_id, tasks / "archive" / old_id
    if not _real_dir(src):
        _fail("E-REMEDIATE-SOURCE", f"{src} is not a real directory")
    if os.path.lexists(dst):
        _fail(
            "E-REMEDIATE-CONFLICT",
            f"archive destination exists: {dst}; nothing changed",
        )
    helper = _load_helper()
    contract = src / "return-contract.yaml"
    undo_ops = []
    created = not os.path.lexists(contract)
    if created:
        text = (
            'contract_version: "1.1"\nstatus: partial\n'
            f"slug: {old_id}\nplan_path: ./{old_id}.md\nsource_path: ./source.md\n"
        )
    else:
        if os.path.islink(contract) or not contract.is_file():
            _fail("E-REMEDIATE-CONTRACT", f"{contract} must be a regular file")
        text = contract.read_text(encoding="utf-8")
    had_marker = _has_superseded_warning(text)
    item = None
    if not had_marker:
        item = (
            f"SUPERSEDED by {superseded_by}: do not run /sc:implement on this package."
            if superseded_by != "none"
            else "SUPERSEDED: replaced by a newer package; the replacement id is unrecorded."
        )
    kvs = [("superseded_by", superseded_by)] if superseded_by != "none" else []
    new_text, undo_ops = _contract_edit(text, kvs, item)
    made_artifacts = not os.path.lexists(src / "artifacts")
    if not made_artifacts and not _real_dir(src / "artifacts"):
        _fail("E-REMEDIATE-SOURCE", "artifacts must be a real directory")
    if os.path.lexists(src / "artifacts" / UNDO_NAME):
        _fail(
            "E-REMEDIATE-CONFLICT",
            f"{src / 'artifacts' / UNDO_NAME} already exists; nothing moved, nothing deleted",
        )
    os.makedirs(dst.parent, exist_ok=True)
    _move(helper, src, dst)  # first mutation; fails closed with nothing moved
    try:
        if made_artifacts:
            os.mkdir(dst / "artifacts")
        record = {
            "created_contract": created,
            "made_artifacts": made_artifacts,
            "ops": undo_ops,
        }
        _write_new(dst / "artifacts" / UNDO_NAME, json.dumps(record) + "\n")
        _write_atomic(dst / "return-contract.yaml", new_text)
    except Exception as exc:
        try:  # best effort: put the package back untouched
            if made_artifacts and os.path.lexists(dst / "artifacts"):
                for n in os.listdir(dst / "artifacts"):
                    os.unlink(dst / "artifacts" / n)
                os.rmdir(dst / "artifacts")
            # absent before the move (checked above), so any such file is ours
            elif os.path.lexists(dst / "artifacts" / UNDO_NAME):
                os.unlink(dst / "artifacts" / UNDO_NAME)
            if created and os.path.lexists(dst / "return-contract.yaml"):
                os.unlink(dst / "return-contract.yaml")
            _move(helper, dst, src)
        except Exception as back:
            _fail(
                "E-REMEDIATE-ARCHIVE",
                f"{exc}; rollback failed ({back}); package is at {dst}",
            )
        _fail("E-REMEDIATE-ARCHIVE", f"{exc}; rolled back, package is in to-do/")
    return {
        "status": "archived",
        "path": str(dst),
        "added_unresolved": item is not None,
    }


def restore(root, old_id):
    _check_id(old_id, "--old-id")
    root, tasks = _tasks(root)
    _check_tree(root, tasks)
    src, dst = tasks / "archive" / old_id, tasks / "to-do" / old_id
    if not _real_dir(src):
        _fail("E-REMEDIATE-SOURCE", f"{src} is not a real directory")
    if os.path.lexists(dst):
        _fail("E-REMEDIATE-CONFLICT", f"{dst} exists; nothing changed")
    undo = src / "artifacts" / UNDO_NAME
    if not undo.is_file():
        _fail("E-REMEDIATE-RESTORE", f"{undo} missing; cannot undo archive")
    try:
        rec = json.loads(undo.read_text(encoding="utf-8"))
    except ValueError as exc:
        _fail("E-REMEDIATE-RESTORE", f"{undo} unreadable: {exc}")
    contract = src / "return-contract.yaml"
    restored = None
    if not rec["created_contract"]:
        lines = contract.read_text(encoding="utf-8").split("\n")
        _undo_ops(lines, rec["ops"])
        restored = "\n".join(lines)
    helper = _load_helper()
    _move(helper, src, dst)
    pkg = dst
    try:
        if rec["created_contract"]:
            os.unlink(pkg / "return-contract.yaml")
        else:
            _write_atomic(pkg / "return-contract.yaml", restored)
        os.unlink(pkg / "artifacts" / UNDO_NAME)
        if rec["made_artifacts"]:
            os.rmdir(pkg / "artifacts")
    except OSError as exc:
        _fail("E-REMEDIATE-RESTORE", f"moved back to {pkg} but cleanup failed: {exc}")
    return {"status": "restored", "path": str(pkg)}


_KEY_VALUES = {
    "medium_pass": ("used",),
    "remediation_route": ("surgical", "regenerate", "medium"),
}


def _read_contract_key(contract, key):
    """One strict reader for the lineage keys of a package contract.

    Returns the value, or ``None`` when the contract or the key is absent. The key may
    appear at most once; ``regenerations`` is a non-negative integer of at most 6 digits
    (returned as an int), ``medium_pass`` only ``used`` and ``remediation_route`` only
    ``surgical``, ``regenerate`` or ``medium``. An empty value, ``true``, ``null``, a
    second occurrence or any other value refuses ``E-REMEDIATE-CONTRACT``.
    """
    contract = Path(contract)
    if not os.path.lexists(contract):
        return None
    if os.path.islink(contract) or not contract.is_file():
        _fail("E-REMEDIATE-CONTRACT", f"{contract} must be a regular file")
    lines = contract.read_text(encoding="utf-8").split("\n")
    hits = _key_idx(lines, key)
    if not hits:
        return None
    if len(hits) > 1:
        _fail("E-REMEDIATE-CONTRACT", f"{contract}: {key} appears more than once")
    raw = lines[hits[0]].split(":", 1)[1].strip()
    if key == "regenerations":
        if not re.fullmatch(r"[0-9]{1,6}", raw):
            _fail(
                "E-REMEDIATE-CONTRACT",
                f"{contract}: regenerations is not a non-negative integer: {raw!r}",
            )
        return int(raw)
    if raw not in _KEY_VALUES[key]:
        _fail(
            "E-REMEDIATE-CONTRACT",
            f"{contract}: {key} must be one of {_KEY_VALUES[key]}, got {raw!r}",
        )
    return raw


def _read_regenerations(contract):
    """The ``regenerations`` counter of a package contract; ``None`` when absent."""
    return _read_contract_key(contract, "regenerations")


# ----------------------------------------------- package validation, chain state
def _contract_lines(contract):
    contract = Path(contract)
    if not os.path.lexists(contract):
        return None
    if os.path.islink(contract) or not contract.is_file():
        _fail("E-REMEDIATE-CONTRACT", f"{contract} must be a regular file")
    return contract.read_text(encoding="utf-8").split("\n")


def _text_key(lines, key, contract):
    """The value of a key that may appear once (quotes stripped); ``None`` when absent."""
    if lines is None:
        return None
    hits = _key_idx(lines, key)
    if len(hits) > 1:
        _fail("E-REMEDIATE-CONTRACT", f"{contract}: {key} appears more than once")
    if not hits:
        return None
    return lines[hits[0]].split(":", 1)[1].strip().strip("'\"")


def _validate_package(package):
    """Check a ``--package`` and return ``(package dir, tasks dir, contract path)``.

    ``E-REMEDIATE-SOURCE`` unless the package is a real, non-symlink directory named like a
    package id, directly under ``.dev/tasks/to-do`` of a checkout, and holds a regular
    ``<name>.md``; a contract ``slug`` (``place`` writes none) must equal the name, and a
    package that was replaced (``superseded_by``) is refused. A contract that reads as a
    first review while an archived package names this id in ``superseded_by`` is an
    archive that was never linked: ``E-REMEDIATE-CONTRACT``. Nothing is written. A
    well-formed path to a different live package passes: the same trust ``mark --package``
    already needs.
    """
    pkg = Path(os.path.abspath(package))
    if os.path.islink(pkg) or not os.path.isdir(pkg):
        _fail("E-REMEDIATE-SOURCE", f"--package must be a real directory: {package}")
    name = pkg.name
    if not ID_RE.match(name):
        _fail("E-REMEDIATE-SOURCE", f"{name} is not a TASK-WF package id")
    todo = pkg.parent
    tasks, dev = todo.parent, todo.parent.parent
    if (todo.name, tasks.name, dev.name) != ("to-do", "tasks", ".dev"):
        _fail("E-REMEDIATE-SOURCE", f"{pkg} is not under .dev/tasks/to-do")
    root, tasks = _tasks(dev.parent)
    _check_tree(root, tasks)
    pkg = tasks / "to-do" / name
    plan = pkg / f"{name}.md"
    if os.path.islink(plan) or not plan.is_file():
        _fail("E-REMEDIATE-SOURCE", f"{plan} must be a regular file")
    contract = pkg / "return-contract.yaml"
    lines = _contract_lines(contract)
    slug = _text_key(lines, "slug", contract)
    if slug is not None and slug != name:
        _fail("E-REMEDIATE-SOURCE", f"{contract}: slug {slug!r} is not {name}")
    replaced = _text_key(lines, "superseded_by", contract)
    if replaced not in (None, "none"):
        _fail("E-REMEDIATE-SOURCE", f"{name} was replaced by {replaced}")
    if _read_contract_key(contract, "remediation_route") is None:
        archive_dir = tasks / "archive"
        for other in sorted(archive_dir.iterdir()) if archive_dir.is_dir() else []:
            other_contract = other / "return-contract.yaml"
            try:
                link = _text_key(
                    _contract_lines(other_contract), "superseded_by", other_contract
                )
            except RemediateError:
                continue  # another package's malformed contract is not this one's problem
            if link == name:
                _fail(
                    "E-REMEDIATE-CONTRACT",
                    f"{other.name} names {name} in superseded_by, but {name} has no "
                    "remediation_route: the archive was never linked",
                )
    return pkg, tasks, contract


def _ancestor_dir(tasks, ancestor):
    """The folder of an ancestor id in ``archive/`` then ``to-do/``, else ``None``."""
    for state in ("archive", "to-do"):
        cand = tasks / state / ancestor
        if os.path.lexists(cand):
            return cand
    return None


def _supersedes(contract):
    value = _text_key(_contract_lines(contract), "supersedes", contract)
    if value is not None and not ID_RE.match(value):
        _fail(
            "E-REMEDIATE-STATE",
            f"{contract}: supersedes is not a package id: {value!r}",
        )
    return value


def _chain_cycles(tasks, pkg):
    """Fix cycles of the current loop, counted from the chain of ``supersedes`` links.

    Start at the package under review: add 1 for each package whose ``remediation_route``
    is ``surgical`` or ``regenerate`` and 0 for ``medium``; stop at the loop start (a
    package with no ``remediation_route``, or one carrying ``reviewed_plan_sha256``, which
    adds nothing). A missing ancestor, a cycle or a count above ``MAX_FIX_CYCLES`` refuses
    ``E-REMEDIATE-STATE``: the count never defaults to zero.
    """
    count, seen, cur = 0, {pkg.name}, pkg
    while True:
        contract = cur / "return-contract.yaml"
        route_name = _read_contract_key(contract, "remediation_route")
        lines = _contract_lines(contract)
        if route_name is None or (lines and _key_idx(lines, "reviewed_plan_sha256")):
            return count
        if route_name in ("surgical", "regenerate"):
            count += 1
        if count > MAX_FIX_CYCLES:
            _fail("E-REMEDIATE-STATE", f"{pkg.name}: {count} fix cycles in the chain")
        ancestor = _supersedes(contract)
        if ancestor is None:
            return count
        if ancestor in seen:
            _fail(
                "E-REMEDIATE-STATE",
                f"{pkg.name}: the supersedes chain loops at {ancestor}",
            )
        seen.add(ancestor)
        cur = _ancestor_dir(tasks, ancestor)
        if cur is None:
            _fail(
                "E-REMEDIATE-STATE",
                f"{pkg.name}: ancestor {ancestor} is in neither archive/ nor to-do/",
            )


def _surgical_open(directory):
    """True for a surgical package of a loop that carries no ``reviewed_plan_sha256``."""
    contract = Path(directory) / "return-contract.yaml"
    lines = _contract_lines(contract)
    return _read_contract_key(contract, "remediation_route") == "surgical" and not (
        lines and _key_idx(lines, "reviewed_plan_sha256")
    )


def _narrow_state(tasks, pkg, blocking, cycles):
    """The parent package folder when the call can repeat a blocker, else ``None``.

    The narrow state: the head and its parent are both open surgical packages, the head is
    below the fix-cycle cap and at least one blocker is open. ``_chain_cycles`` already ran, so
    a missing ancestor was refused there; a head with no ``supersedes`` line has no parent.
    """
    if blocking < 1 or cycles >= MAX_FIX_CYCLES or not _surgical_open(pkg):
        return None
    ancestor = _supersedes(Path(pkg) / "return-contract.yaml")
    if ancestor is None:
        return None
    parent = _ancestor_dir(tasks, ancestor)
    return parent if parent is not None and _surgical_open(parent) else None


# ---------------------------------------------------------------------- mark
MEDIUM_UNREADABLE_ITEM = (
    "Medium findings could not be read and were not repaired; "
    "their count is the value of medium_unreadable"
)


def mark(
    package,
    review_fail=False,
    open_blockers=None,
    superseded_by=None,
    fix_cycles=None,
    supersedes=None,
    route_name=None,
    finding_counts=None,
    review_digest=False,
    medium_unreadable=None,
):
    pkg = Path(package)
    contract = pkg / "return-contract.yaml"
    missing = not os.path.lexists(contract)
    if missing:
        if not _real_dir(pkg):
            _fail("E-REMEDIATE-CONTRACT", f"{pkg} is not a real package directory")
    elif os.path.islink(contract) or not contract.is_file():
        _fail("E-REMEDIATE-CONTRACT", f"{contract} must be a regular file")
    kvs = []
    if review_fail:
        ids = [x.strip() for x in (open_blockers or "").split(",") if x.strip()]
        if not ids:
            _fail("E-REMEDIATE-ARGS", "--review-fail needs --open-blockers <ids>")
        kvs.append(("review_verdict", "FAIL"))
        kvs.append(("open_blockers", json.dumps(ids)))
    elif open_blockers is not None:
        _fail("E-REMEDIATE-ARGS", "--open-blockers needs --review-fail")
    if superseded_by is not None:
        kvs.append(("superseded_by", _check_id(superseded_by, "--superseded-by")))
    if fix_cycles is not None:
        kvs.append(("fix_cycles", str(fix_cycles)))
    if supersedes is not None or route_name is not None or finding_counts is not None:
        if supersedes is None or route_name != "regenerate" or finding_counts is None:
            _fail(
                "E-REMEDIATE-ARGS",
                "--supersedes, --route regenerate and --finding-counts go together",
            )
        kvs.append(("supersedes", _check_id(supersedes, "--supersedes")))
        kvs.append(("remediation_route", route_name))
        kvs.append(("finding_counts", _parse_counts(finding_counts)))
        # a regenerate is one more regeneration than the package it supersedes: the old
        # counter is looked up in the sibling archive/ and then to-do/ (a missing package
        # or key counts as 0; a malformed counter refuses)
        tasks_dir = pkg.resolve().parent.parent
        # a regeneration builds a new package without `place`, so the Simple label could be
        # raised there: refuse a new Simple label over an old one that is not Simple (a missing
        # source.md counts as not Simple; a lowered or dropped label is accepted)
        old_simple = False
        for state in ("archive", "to-do"):
            # `_real_dir`, not `is_dir()`: a symlinked package must not lend its source.md
            if _real_dir(tasks_dir / state / supersedes):
                old_simple = _complexity(
                    _read_source_text(tasks_dir / state / supersedes)
                )
                break
        if _complexity(_read_source_text(pkg)) and not old_simple:
            _fail(
                "E-REMEDIATE-SOURCE",
                f"{pkg.name}: a regeneration may not raise the Simple label of source.md "
                f"(the superseded package {supersedes} is not Simple)",
            )
        previous = 0
        for state in ("archive", "to-do"):
            found = _read_regenerations(
                tasks_dir / state / supersedes / "return-contract.yaml"
            )
            if found is not None:
                previous = found
                break
        kvs.append(("regenerations", str(previous + 1)))
    if review_digest:
        # the sha256 of the plan text as it stands now; the gate compares it later
        plan = pkg / f"{pkg.resolve().name}.md"
        if os.path.islink(plan) or not plan.is_file():
            _fail("E-REMEDIATE-CONTRACT", f"{plan} must be a regular file")
        kvs.append(("reviewed_plan_sha256", _sha(plan)))
    if medium_unreadable is not None:
        kvs.append(("medium_unreadable", str(medium_unreadable)))
    if not kvs:
        _fail("E-REMEDIATE-ARGS", "mark has nothing to write")
    # no contract yet (regenerate route, before Wave 5): minimal text, Wave 5 merges into it
    base = (
        f'contract_version: "1.1"\nstatus: partial\nslug: {pkg.resolve().name}\n'
        if missing
        else contract.read_text(encoding="utf-8")
    )
    # one unresolved item for a count of 1 or more, never twice; 0 adds and removes none
    item = (
        MEDIUM_UNREADABLE_ITEM
        if medium_unreadable and MEDIUM_UNREADABLE_ITEM not in base
        else None
    )
    new_text, _ = _contract_edit(base, kvs, item)
    _write_atomic(contract, new_text)
    return {"status": "marked", "keys": [k for k, _ in kvs]}


# --------------------------------------------------------------------- place
def _diff_w(old_text, new_text):
    a, b = old_text.splitlines(), new_text.splitlines()
    na, nb = ["".join(x.split()) for x in a], ["".join(x.split()) for x in b]
    sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
    out = ["--- old-plan", "+++ new-plan"]
    for group in sm.get_grouped_opcodes(3):
        i1, i2, j1, j2 = group[0][1], group[-1][2], group[0][3], group[-1][4]
        out.append(f"@@ -{i1 + 1},{i2 - i1} +{j1 + 1},{j2 - j1} @@")
        for tag, a1, a2, b1, b2 in group:
            if tag == "equal":
                out += [" " + x for x in a[a1:a2]]
            else:
                out += ["-" + x for x in a[a1:a2]] + ["+" + x for x in b[b1:b2]]
    return "\n".join(out) + ("\n" if len(out) > 2 else "")


_SLUG_LINE_RE = re.compile(r"^slug:\s*\S+\s*$")
_TASK_LABEL_RE = re.compile(r"^## (Task \d+)\b")


def _sections(text):
    """``(labels in order, {label: normalised lines})`` of a plan, split at ``^## `` lines.

    Only the front-matter ``slug:`` line is dropped first: ``prepare`` rewrites it in every
    private copy, so keeping it would report ``preamble`` for an unedited copy. Every other
    front-matter key still counts. Text before the first ``## `` heading is ``preamble``; a
    repeated label gets ``#2``, ``#3``.
    """
    lines = text.split("\n")
    if lines and lines[0] == "---":
        end = next((i for i in range(1, len(lines)) if lines[i] == "---"), None)
        if end is not None:
            for i in range(1, end):
                if _SLUG_LINE_RE.match(lines[i]):
                    del lines[i]
                    break
    labels, units, seen = ["preamble"], {"preamble": []}, {"preamble": 1}
    current = "preamble"
    for line in lines:
        if line.startswith("## "):
            m = _TASK_LABEL_RE.match(line)
            label = m.group(1) if m else line[3:].strip()
            seen[label] = seen.get(label, 0) + 1
            if seen[label] > 1:
                label = f"{label}#{seen[label]}"
            labels.append(label)
            units[label] = []
            current = label
        units[current].append("".join(line.split()))
    return labels, units


def changed_sections(old_text, new_text):
    """Labels of the plan units whose text differs between two plan texts.

    Pure: no file access. A unit is changed when its lines differ with all whitespace
    removed (the ``_diff_w`` rule) or its label exists on one side only. The labels of the
    new text come first, in its order, then the labels only the old text has. ``[]`` means
    no unit changed.
    """
    old_labels, old_units = _sections(old_text)
    new_labels, new_units = _sections(new_text)
    changed = [
        label
        for label in new_labels
        if label not in old_units or old_units[label] != new_units[label]
    ]
    return changed + [label for label in old_labels if label not in new_units]


def place(root, old_id, new_id, copy_dir, finding_counts, review, route="surgical"):
    _check_id(old_id, "--old-id")
    _check_id(new_id, "--new-id")
    if route not in PLACE_ROUTES:
        _fail(
            "E-REMEDIATE-ARGS", f"--route must be one of {PLACE_ROUTES}, got {route!r}"
        )
    counts = _parse_counts(finding_counts)
    root, tasks = _tasks(root)
    leaf, old = tasks / "to-do" / new_id, tasks / "archive" / old_id
    if not _real_dir(leaf):
        _fail("E-REMEDIATE-LEAF", f"reserved leaf missing: {leaf}")
    if os.listdir(leaf):
        _fail("E-REMEDIATE-LEAF", f"reserved leaf is not empty: {leaf}")
    if os.path.lexists(tasks / "to-do" / old_id) or not _real_dir(old):
        _fail("E-REMEDIATE-SOURCE", f"{old_id} must be archived before place")
    copy, rev = Path(copy_dir), Path(review)
    if not os.path.lexists(rev):
        # a report inside the old package was moved by archive: use its archived path
        base = (tasks / "to-do" / old_id).parts
        parts = Path(os.path.realpath(rev)).parts
        if len(parts) > len(base) and parts[: len(base)] == base:
            rev = old.joinpath(*parts[len(base) :])
    new_plan, new_source = copy / f"{new_id}.md", copy / "source.md"
    old_plan, old_source = old / f"{old_id}.md", old / "source.md"
    for f in (new_plan, new_source, old_plan, old_source, rev):
        if os.path.islink(f) or not f.is_file():
            _fail("E-REMEDIATE-SOURCE", f"{f} must be a regular file")
    new_text = new_plan.read_text(encoding="utf-8")
    if not re.search(rf"^slug: {re.escape(new_id)}\s*$", new_text, re.M):
        _fail("E-REMEDIATE-SOURCE", f"{new_plan} slug is not {new_id}")
    old_text = old_plan.read_text(encoding="utf-8")
    changed = changed_sections(old_text, new_text)
    src_text = old_source.read_text(encoding="utf-8")
    n = len(re.findall(r"^## Revision \d+", src_text, re.M)) + 1
    fixmap = copy / "fixmap.md"
    fix_text = fixmap.read_text(encoding="utf-8") if fixmap.is_file() else ""
    # the lineage keys of the superseded package are carried forward unchanged, so a
    # surgical step never resets the regeneration counter or the Medium marker; a malformed
    # old contract refuses before anything is written
    carried = {
        k: _read_contract_key(old / "return-contract.yaml", k) for k in LINEAGE_KEYS
    }
    if route == "medium" and carried["medium_pass"] is not None:
        _fail(
            "E-REMEDIATE-CONTRACT",
            f"{old_id} already used the one Medium pass: place --route medium refuses",
        )
    route_lines = "- route: medium\n" if route == "medium" else ""

    _write_new(leaf / f"{new_id}.md", new_text)
    revision = (
        ("" if src_text.endswith("\n") else "\n") + f"\n## Revision {n}\n\n"
        f"- Replaces package: {old_id} (archived under .dev/tasks/archive/{old_id}/)\n"
        f"- Review report: {rev}\n"
        "- Fix map: ./artifacts/revision-log.md (diff: ./artifacts/plan.diff)\n"
        + route_lines
    )
    _write_new(leaf / "source.md", src_text + revision)
    (leaf / "artifacts").mkdir()
    _write_new(leaf / "artifacts" / "plan.diff", _diff_w(old_text, new_text))
    _write_new(leaf / "artifacts" / "prior-findings.md", rev.read_bytes())
    _write_new(leaf / "artifacts" / "old-plan.md", old_plan.read_bytes())
    log = (
        f"# Revision {n} log\n\n- old package: {old_id}\n- new package: {new_id}\n"
        f"- old plan sha256: {_sha(old_plan)}\n- review report: {rev}\n"
        f"- finding_counts: {counts}\n"
        f"- changed sections: {', '.join(changed) if changed else 'none'}\n"
        + route_lines
    )
    if fix_text:
        log += "\n## Fix map\n\n" + fix_text + ("" if fix_text.endswith("\n") else "\n")
    _write_new(leaf / "artifacts" / "revision-log.md", log)
    _write_new(
        leaf / "return-contract.yaml",
        'contract_version: "1.1"\n'
        f"supersedes: {old_id}\nremediation_route: {route}\nfinding_counts: {counts}\n"
        + (
            f"regenerations: {carried['regenerations']}\n"
            if carried["regenerations"] is not None
            else ""
        )
        + (
            "medium_pass: used\n" if route == "medium" or carried["medium_pass"] else ""
        ),
    )
    return {"status": "placed", "path": str(leaf), "changed_sections": changed}


def release(root, new_id):
    _check_id(new_id, "--new-id")
    root, tasks = _tasks(root)
    leaf = tasks / "to-do" / new_id
    if not os.path.lexists(leaf):
        return {"status": "absent"}
    if not _real_dir(leaf):
        _fail("E-REMEDIATE-RELEASE", f"{leaf} is not a real directory")
    allowed = {f.format(id=new_id) for f in PLACE_FILES}
    files, dirs = [], []
    for dp, dn, fn in os.walk(leaf, followlinks=False):
        rel = Path(dp).relative_to(leaf)
        for d in dn:
            r = str(rel / d)
            if r != "artifacts" or os.path.islink(Path(dp) / d):
                _fail(
                    "E-REMEDIATE-RELEASE",
                    f"{leaf / r} was not written by place; left alone",
                )
            dirs.append(Path(dp) / d)
        for f in fn:
            if str(rel / f) not in allowed:
                _fail(
                    "E-REMEDIATE-RELEASE",
                    f"{Path(dp) / f} was not written by place; left alone",
                )
            files.append(Path(dp) / f)
    for f in files:
        os.unlink(f)
    for d in dirs:
        os.rmdir(d)
    os.rmdir(leaf)
    return {"status": "released", "path": str(leaf)}


# ----------------------------------------------------------------- medium-ids
_FENCE_RE = re.compile(
    r"^```(findings-v1|findings-v2)[ \t]*\n(.*?)^```[ \t]*$", re.M | re.S
)


def _stated_medium(contract):
    """``finding_counts.medium`` of a contract that states it, else ``None``.

    Two forms are read: the mapping on one line (flow style), and the line that is exactly
    ``finding_counts:`` followed by indented lines, one of them ``medium: <number>``; the
    search ends at the first line that is not indented.
    """
    contract = Path(contract)
    if os.path.islink(contract) or not contract.is_file():
        return None
    lines = contract.read_text(encoding="utf-8").split("\n")
    for i, line in enumerate(lines):
        if not line.startswith("finding_counts:"):
            continue
        m = re.search(r"""["']?medium["']?\s*:\s*([0-9]+)""", line)
        if m or line.rstrip() != "finding_counts:":
            return int(m.group(1)) if m else None
        for sub in lines[i + 1 :]:
            if not sub[:1].isspace():
                break
            m = re.match(r"""\s+["']?medium["']?\s*:\s*([0-9]+)\s*$""", sub)
            if m:
                return int(m.group(1))
        return None
    return None


def _medium_rows(text):
    """``(rows, bad)`` of the last findings block of a report; ``rows`` is ``None`` without one.

    A row is a Medium finding: severity MAJOR with ``blocking`` false, in a
    ``findings-v1`` or ``findings-v2`` block. Its key is the ``anchor`` when present, else
    the first citation with ``role: plan``, else the first citation (its ``quote``, else
    ``path:line_start``); ``textual`` is false for
    the last form, which cannot be looked up in the plan. Each row also carries its
    ``claim`` with whitespace runs collapsed (empty when it is not a string): two rows are
    the same finding when key, category and claim are equal. ``bad`` counts the lines that
    could not be read as a finding.
    """
    blocks = _FENCE_RE.findall(text)
    if not blocks:
        return None, 0
    rows, bad = [], 0
    for line in blocks[-1][1].splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            bad += 1
            continue
        if not isinstance(obj, dict) or "severity" not in obj:
            continue  # a prior line of a re-review
        if obj.get("severity") != "MAJOR" or obj.get("blocking") is not False:
            continue
        fid, anchor, cites = obj.get("id"), obj.get("anchor"), obj.get("citations")
        cites = (
            [c for c in cites if isinstance(c, dict)] if isinstance(cites, list) else []
        )
        # the plan is what the Medium pass repairs: a citation with role plan comes first,
        # else the first citation (a spec quote is not in the plan and would read as stale)
        first = next(
            (c for c in cites if c.get("role") == "plan"), cites[0] if cites else {}
        )
        if isinstance(anchor, str) and anchor:
            key, textual = anchor, True
        elif isinstance(first.get("quote"), str) and first["quote"]:
            key, textual = first["quote"], True
        elif first.get("path") and first.get("line_start") is not None:
            key, textual = f"{first['path']}:{first['line_start']}", False
        else:
            bad += 1
            continue
        if not isinstance(fid, str) or not fid:
            bad += 1
            continue
        claim = obj.get("claim")
        claim = " ".join(claim.split()) if isinstance(claim, str) else ""
        rows.append((fid, key, str(obj.get("category", "")), textual, claim))
    return rows, bad


# ------------------------------------------------------------- same-blocker links
# ``repeat_of`` of a blocking finding line is ``"<n>:<id>"``: review cycle ``n`` and the id of
# a blocker of the review before. The id part copies ``superclaude.cli.review.findings._ID``
# by value (this script is standard library only and never imports it); a test pins the copy.
# ``\Z`` and not ``$``: ``$`` would also accept a trailing newline.
_LINK_RE = re.compile(r"^([1-9][0-9]{0,2}):([A-Za-z0-9][A-Za-z0-9._-]{0,15})\Z")
# a line that opens a findings fence, in every form the shared reader accepts
# (``findings.py`` ``_FENCE``: up to 3 spaces of indent, 3 or more backticks or tildes)
_FENCE_OPEN_RE = re.compile(r"^\s{0,3}(?:`{3,}|~{3,})\s*findings-v[12]\s*$")


def _whole_token(text, ident):
    """True when ``ident`` occurs in ``text`` with no id character on either side."""
    return (
        re.search(
            r"(?<![A-Za-z0-9._-])" + re.escape(ident) + r"(?![A-Za-z0-9._-])", text
        )
        is not None
    )


def _fence_problem(text):
    """The first line that opens a findings fence ``_FENCE_RE`` did not read as a block.

    ``_FENCE_RE`` needs a closing fence and reads the last closed block, so a truncated card
    could be read from an earlier block. Every opening line of a findings fence (any form the
    shared reader accepts) must be the first line of a matched block; one that is not has no
    close, is a tilde or indented form, or follows the last block. ``None`` when none.
    """
    starts = {text.count("\n", 0, m.start()) + 1 for m in _FENCE_RE.finditer(text)}
    for n, line in enumerate(text.split("\n"), 1):
        if _FENCE_OPEN_RE.match(line) and n not in starts:
            return n
    return None


def _card(text):
    """``(fence, finds, priors, bad)`` of the last findings block of a report, else ``None``.

    ``fence`` is ``findings-v1`` or ``findings-v2``; ``finds`` are the ``(line, object)`` pairs
    of finding lines (a ``severity`` key), ``priors`` those of prior lines (a ``prior`` key);
    ``bad`` lists the line numbers that are not a JSON object. Blank lines are skipped, as the
    shared reader and ``_medium_rows`` skip them. Line numbers count from 1 in the report.
    """
    blocks = list(_FENCE_RE.finditer(text))
    if not blocks:
        return None
    last = blocks[-1]
    first = text.count("\n", 0, last.start(2)) + 1
    finds, priors, bad = [], [], []
    for i, line in enumerate(last.group(2).split("\n")):
        if not line.strip():
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            obj = None
        if not isinstance(obj, dict):
            bad.append(first + i)
        elif "severity" in obj:
            finds.append((first + i, obj))
        elif "prior" in obj:
            priors.append((first + i, obj))
    return last.group(1), finds, priors, bad


def _check_current_card(
    review_text, prior_text, *, blocking, cycles, review_label, prior_label
):
    """Rules V3 to V9 on the review under routing; returns its ``(finds, priors)``.

    The first failing rule raises ``RemediateError`` (``E-REMEDIATE-REPEAT``; V6 is
    ``E-REMEDIATE-ARGS``); a card that breaks two rules shows the earlier one.
    """

    def refuse(msg):
        _fail("E-REMEDIATE-REPEAT", msg)

    if review_text == prior_text:  # V3
        refuse(f"the review under routing is the review before ({prior_label})")
    card = _card(review_text)  # V4
    if card is None or card[0] != "findings-v1":
        refuse(
            f"{review_label} has no findings-v1 block: a re-review must end with one"
        )
    _, finds, priors, bad = card
    n = _fence_problem(review_text)
    if n is not None:
        refuse(
            f"{review_label} line {n}: findings fence not closed or after the last block"
        )
    if bad:  # V5
        refuse(f"{review_label} line {bad[0]}: not a JSON object")
    seen = set()
    for _, obj in finds:
        key = repr(obj.get("id"))
        if key in seen:
            refuse(f"{review_label}: duplicate finding id {obj.get('id')}")
        seen.add(key)
    k = sum(1 for _, obj in finds if obj.get("blocking") is True)  # V6
    if blocking != k:
        _fail(
            "E-REMEDIATE-ARGS",
            f"--blocking {blocking} differs from the {k} blocking finding(s) in "
            f"{review_label}; expected {k}",
        )
    for _, obj in finds:  # V7
        if "repeat_of" not in obj:
            continue
        value = obj["repeat_of"]
        m = _LINK_RE.match(value) if isinstance(value, str) else None
        if m is None:
            refuse(f'{obj.get("id")}: repeat_of must be "<n>:<id>", got {value!r}')
        if int(m.group(1)) != cycles:
            refuse(
                f"{obj.get('id')}: repeat_of {value} names review cycle {m.group(1)}; "
                f"expected {cycles}: a link names only the review immediately before"
            )
    for _, obj in sorted(finds + priors, key=lambda x: x[0]):  # V8
        if "repeat_of" not in obj:
            continue
        if "prior" in obj and "severity" not in obj:
            refuse(
                f"prior line {obj['prior']}: repeat_of is not allowed on a prior line"
            )
        if obj.get("blocking") is not True:
            refuse(f"{obj.get('id')}: repeat_of on a non-blocking finding")
    users = {}
    for _, obj in finds:  # V9
        if "repeat_of" in obj:
            if obj["repeat_of"] in users:
                refuse(
                    f"repeat_of {obj['repeat_of']} is used by {users[obj['repeat_of']]} "
                    f"and {obj.get('id')}: one blocker, one line"
                )
            users[obj["repeat_of"]] = obj.get("id")
    return finds, priors


# ``regraded`` is the one status this script adds to the shared reader's three
# (``superclaude.cli.review.findings.PRIOR_STATUSES``): a Simple plan's re-review may demote a
# prior blocker whose only defect is test method; a test pins the difference.
_PRIOR_STATUSES = ("resolved", "open", "regressed", "regraded")


def _check_prior_lines(priors, review_label):
    """V10: every prior line needs a prior id and one of the four statuses."""
    for n, obj in priors:
        pid = obj.get("prior")
        if (
            not isinstance(pid, str)
            or not pid
            or obj.get("status") not in _PRIOR_STATUSES
        ):
            _fail(
                "E-REMEDIATE-REPEAT",
                f"{review_label} line {n}: prior line needs a prior id and status "
                "resolved, open, regressed or regraded",
            )


def _structured(text):
    """``(ids, priors)`` of an older review that has a usable findings block, else ``None``.

    Usable: a block whose every non-blank line is a JSON object and whose finding ids are
    unique strings (a ``findings-v2`` block qualifies), with no findings fence left unclosed
    or after it (``_fence_problem``), so a truncated card is never read from an earlier
    block. ``ids`` maps each finding id to its object; ``priors`` are the ``(line, object)``
    pairs of its prior lines.
    """
    card = _card(text) if text is not None else None
    if card is None or card[3] or _fence_problem(text) is not None:
        return None
    ids = {}
    for _, obj in card[1]:
        ident = obj.get("id")
        if not isinstance(ident, str) or ident in ids:
            return None
        ids[ident] = obj
    return ids, card[2]


def _kind_in(struct, text, ident):
    """How the older review holds ``ident``: ``blocking`` (a blocking finding of its block),
    ``other`` (any other trace: a non-blocking finding, or a whole token of its text) or
    ``absent`` (nowhere). A defect of an older report is never refused, only an absent id."""
    if struct is not None and ident in struct[0]:
        return "blocking" if struct[0][ident].get("blocking") is True else "other"
    return "other" if _whole_token(text, ident) else "absent"


def repeat_count(
    review_text,
    prior_text,
    cycles,
    parent_prior_text,
    *,
    blocking,
    review_label,
    prior_label,
):
    """``(repeats, ids)``: the blocking findings of the review under routing that repeat a blocker
    of the review before, which itself repeated one of the review before that.

    Pure: texts in, no file access. ``cycles`` is the fix-cycle count of the head package and
    ``parent_prior_text`` the review before the parent's (``None`` when absent). It refuses
    only a defect of the current report or of the call (rules V3 to V13); a defect of an older
    report makes a link count 0.
    """
    finds, priors = _check_current_card(
        review_text,
        prior_text,
        blocking=blocking,
        cycles=cycles,
        review_label=review_label,
        prior_label=prior_label,
    )

    def refuse(msg):
        _fail("E-REMEDIATE-REPEAT", msg)

    _check_prior_lines(priors, review_label)  # V10
    links = [
        (obj.get("id"), obj["repeat_of"].split(":", 1)[1])
        for _, obj in finds
        if "repeat_of" in obj
    ]
    linked = {x for _, x in links}
    standing = {}
    for _, obj in priors:
        if obj["status"] in (
            "open",
            "regressed",
        ):  # resolved and regraded stand for nothing
            standing[obj["prior"]] = obj["status"]
            if obj["prior"] not in linked:
                refuse(
                    f"prior line {obj['prior']} is {obj['status']} but no blocking "
                    f"finding carries repeat_of {obj['prior']}"
                )
    for fid, x in links:
        if x not in standing:
            refuse(f"{fid}: repeat_of {x} has no open or regressed prior line")
    before = _structured(prior_text)
    cover = "prior lines must cover the blocking findings of the review before exactly once: "
    named = set()  # V11: duplicate and missing prior lines
    for _, obj in priors:
        if obj["prior"] in named:
            refuse(f"{cover}duplicate prior line {obj['prior']}")
        named.add(obj["prior"])
    if before is not None:
        for ident, obj in before[0].items():
            if obj.get("blocking") is True and ident not in named:
                refuse(f"{cover}missing prior line {ident}")
    for fid, x in links:  # V12: a target the older report holds nowhere is a typo
        if _kind_in(before, prior_text, x) == "absent":
            refuse(
                f"{fid}: repeat_of {x} names no finding of the review before "
                f"({prior_label}); a link names only the review immediately before"
            )
    for (
        _,
        obj,
    ) in priors:  # V11: an extra prior line, refused only when it names nothing
        if _kind_in(before, prior_text, obj["prior"]) == "absent":
            refuse(
                f"prior line {obj['prior']} names nothing in the review before ({prior_label})"
            )
    # V13 is a counting condition: a target that the older block marks non-blocking, or that
    # it lacks, counts 0 and is never refused
    if before is None:
        return 0, []
    parent = _structured(parent_prior_text)
    ids = []
    for fid, x in links:
        target = before[0].get(x)
        if target is None or target.get("blocking") is not True:
            continue
        own = target.get("repeat_of")
        m = _LINK_RE.match(own) if isinstance(own, str) else None
        if m is None or int(m.group(1)) != cycles - 1 or parent_prior_text is None:
            continue
        y = m.group(2)
        if not any(
            p.get("prior") == y and p.get("status") in ("open", "regressed")
            for _, p in before[1]
        ):
            continue
        if parent is not None:
            held = parent[0].get(y)
            if held is None or held.get("blocking") is not True:
                continue
        elif not _whole_token(parent_prior_text, y):
            continue
        ids.append(fid)
    return len(ids), ids


# ------------------------------------------------------------ regraded priors (Simple plans)
# the grade a report row shows, found by its first word on the line
_ROW_GRADE_RE = re.compile(r"Blocking \((Safety|Decision|Missing)\)|Medium:|Note:")


def _row_grades(text, ident):
    """The grades of the table rows of a report that name ``ident``, one entry per row.

    A row is a line outside the findings blocks that starts with ``|`` and whose first cell is
    exactly ``ident`` (a line that only holds the id as a token is not a row). Its grade is the
    first of ``Blocking (Safety|Decision|Missing)``, ``Medium:`` or ``Note:`` on the line, else
    ``None``.
    """
    grades = []
    for line in _FENCE_RE.sub("", text).split("\n"):
        line = line.strip()
        if not line.startswith("|"):
            continue
        if line.strip("|").split("|", 1)[0].strip() != ident:
            continue
        m = _ROW_GRADE_RE.search(line)
        grades.append(m.group(0) if m else None)
    return grades


def regraded_check(
    finds, priors, prior_text, *, simple, cycles, review_label, prior_label
):
    """Refuse a ``regraded`` prior line that is not a safe, paired demotion; returns its ids.

    ``finds`` and ``priors`` are the ``(line, object)`` pairs of the review under routing
    (``_check_current_card``) and ``prior_text`` is the review before. A prior may be regraded
    only on a Simple package, only when its target is a blocker graded Decision or Missing (the
    findings line and exactly one report row agree; Safety in either source refuses; a source
    that cannot be read refuses), and only with exactly one finding line
    ``regraded_of: "<cycles>:<id>"`` that is MAJOR, not blocking and has an anchor, so the
    one Medium pass can read it. Every refusal is ``E-REMEDIATE-REPEAT``.
    """

    def refuse(msg):
        _fail("E-REMEDIATE-REPEAT", msg)

    regraded = [obj["prior"] for _, obj in priors if obj.get("status") == "regraded"]
    before = _structured(prior_text)
    for p in regraded:
        pre = f"regraded prior {p}: "
        if not simple:
            refuse(pre + "the package is not Simple")
        line = before[0].get(p) if before is not None else None
        rows = _row_grades(prior_text, p)
        if (line is not None and line.get("category") in ("safety", "data-loss")) or (
            "Blocking (Safety)" in rows
        ):
            refuse(pre + "its target is Safety or data-loss")
        if line is not None and line.get("blocking") is not True:
            refuse(pre + "its target is not a blocker of the review before")
        if len(rows) != 1 or rows[0] is None:
            refuse(pre + "the grade of its target is unreadable")
        if rows[0] in ("Medium:", "Note:"):
            if line is None:
                refuse(pre + "the grade of its target is unreadable")
            refuse(pre + "the sources disagree on whether its target is blocking")
    pairs = {}
    for _, obj in finds:
        if "regraded_of" not in obj:
            continue
        fid, value = obj.get("id"), obj["regraded_of"]
        m = _LINK_RE.match(value) if isinstance(value, str) else None
        if m is None:
            refuse(f'{fid}: regraded_of must be "<n>:<id>", got {value!r}')
        if int(m.group(1)) != cycles:
            refuse(
                f"{fid}: regraded_of {value} names review cycle {m.group(1)}; "
                f"expected {cycles}"
            )
        if m.group(2) not in regraded:
            refuse(f"{fid}: regraded_of {value} has no regraded prior line")
        if "repeat_of" in obj:
            refuse(f"{fid}: a regraded_of line carries repeat_of")
        anchor = obj.get("anchor")
        if (
            obj.get("severity") != "MAJOR"
            or obj.get("blocking") is not False
            or not isinstance(anchor, str)
            or not anchor
        ):
            refuse(
                f"{fid}: the regraded_of line must be MAJOR, not blocking, with an anchor"
            )
        pairs.setdefault(m.group(2), []).append(fid)
    for p in regraded:
        if len(pairs.get(p, [])) != 1:
            refuse(
                f"regraded prior {p}: needs exactly one finding line with regraded_of"
            )
    return regraded


def medium_ids(package, reviews, reviews_only=False):
    """The Medium findings still open in a loop, as ``R<k>:<id>`` (read-only).

    Sources in order, which define k: the ``reviews`` in the order given, then
    ``artifacts/prior-findings.md`` of the package, then that file of each ancestor reached
    through ``supersedes``, nearest first. The walk stops at a package with no
    ``remediation_route``, one carrying ``reviewed_plan_sha256`` or a ``regenerate`` link:
    that package's own file is not read, and a package that never had one adds nothing. A
    placed package without its file, a report with no findings block and a gap between a
    stated count and the parsed rows add to ``unreadable``, never to zero. With
    ``reviews_only`` the sources are the ``reviews`` alone: the saved report of a placed
    package states the count given to ``place``, which can cover several reports.
    """
    pkg, tasks, _ = _validate_package(package)
    sources = []  # (report path, Medium count the report states or None)
    for review in reviews:
        path = Path(review)
        if os.path.islink(path) or not path.is_file():
            _fail("E-REMEDIATE-SOURCE", f"--review {review} must be a regular file")
        sources.append((path, _stated_medium(path.parent / "return-contract.yaml")))
    unreadable, seen, cur = 0, {pkg.name}, pkg
    while not reviews_only:
        contract = cur / "return-contract.yaml"
        route_name = _read_contract_key(contract, "remediation_route")
        lines = _contract_lines(contract)
        if route_name in (None, "regenerate") or (
            lines and _key_idx(lines, "reviewed_plan_sha256")
        ):
            break
        prior = cur / "artifacts" / "prior-findings.md"
        if prior.is_file() and not os.path.islink(prior):
            sources.append((prior, _stated_medium(contract)))
        else:
            unreadable += 1
        ancestor = _supersedes(contract)
        if ancestor is None:
            break
        if ancestor in seen:
            _fail(
                "E-REMEDIATE-STATE",
                f"{pkg.name}: the supersedes chain loops at {ancestor}",
            )
        seen.add(ancestor)
        cur = _ancestor_dir(tasks, ancestor)
        if cur is None:
            unreadable += 1  # the ancestor is gone: its findings cannot be read
            break
    live = (pkg / f"{pkg.name}.md").read_text(encoding="utf-8")
    # sources with the same bytes are one source, read once at the number k of the first;
    # its stated count is that of the first of these copies that has one
    first, stated_of = {}, {}
    for k, (path, stated) in enumerate(sources, 1):
        j = first.setdefault(path.read_bytes(), k)
        if stated_of.get(j) is None:
            stated_of[j] = stated
    ids, stale, kept = [], [], set()
    for k, (path, _) in enumerate(sources, 1):
        if first[path.read_bytes()] != k:
            continue  # a later copy adds nothing and keeps its number
        stated = stated_of[k]
        rows, bad = _medium_rows(path.read_text(encoding="utf-8", errors="replace"))
        if (
            rows is None
        ):  # no findings block of either fence: only the stated count is left
            unreadable += stated if stated is not None else 1
            continue
        own = set()  # the ids this source used
        for fid, key, category, textual, claim in rows:
            if (key, category, claim) in kept:
                own.add(fid)  # not listed again, but the id is taken in this source
                continue  # the same finding: the id of the first source stays
            if fid in own:
                bad += 1  # another finding under an id already used: not readable
                continue
            kept.add((key, category, claim))
            own.add(fid)
            ids.append(f"R{k}:{fid}")
            if textual and key not in live:
                stale.append(f"R{k}:{fid}")
        if stated is None:
            unreadable += bad
        else:
            # the stated count already covers a Medium row among the lines that could not
            # be read, and a malformed row of another grade is not a Medium finding
            unreadable += max(0, stated - len({fid for fid, *_ in rows}))
    return {
        "medium": len(ids) + unreadable,
        "ids": ids,
        "stale": stale,
        "unreadable": unreadable,
    }


# ---------------------------------------------------------------------- gate
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")
TOUCHED_RE = re.compile(r"^\.dev/tasks/(to-do|done)/([^/]+)/")


def _git(root, *args):
    """Run one read-only git command in ``root``; any failure refuses the gate."""
    try:
        r = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            text=True,
            errors="replace",
            timeout=60,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        _fail("E-PLAN-CONTRACT", f"git {args[0]} could not run: {exc}")
    if r.returncode != 0:
        _fail(
            "E-PLAN-CONTRACT",
            f"git {args[0]} failed ({r.returncode}): {r.stderr.strip()}",
        )
    return r.stdout


def _gate_base(root, base):
    """The explicit --base, else the repository's own default branch (origin/HEAD)."""
    if base is None:
        try:
            r = subprocess.run(
                [
                    "git",
                    "-C",
                    str(root),
                    "symbolic-ref",
                    "--quiet",
                    "refs/remotes/origin/HEAD",
                ],
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
        except (OSError, subprocess.SubprocessError) as exc:
            _fail("E-PLAN-CONTRACT", f"git symbolic-ref could not run: {exc}")
        ref = r.stdout.strip()
        if r.returncode != 0 or not ref.startswith("refs/remotes/"):
            _fail(
                "E-PLAN-CONTRACT",
                "no --base given and refs/remotes/origin/HEAD is not set; pass --base <ref>",
            )
        base = ref[len("refs/remotes/") :]
    if not base or base.startswith("-"):
        _fail("E-PLAN-CONTRACT", f"--base is not a usable ref: {base!r}")
    try:
        _git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
    except RemediateError:
        _fail("E-PLAN-CONTRACT", f"base ref does not resolve: {base}")
    return base


def _dev_repo(root):
    """None while ``.dev`` is a plain folder. When the index records it as a submodule: the
    ``.dev`` checkout, or "" when it is not fetched (git would answer for ``root`` there)."""
    listing = _git(root, "ls-files", "-s", "-z", "--", ".dev").split("\0")
    if not any(e.startswith("160000 ") and e.endswith("\t.dev") for e in listing):
        return None
    dev = Path(root) / ".dev"
    if not dev.is_dir():
        return ""
    top = _git(dev, "rev-parse", "--show-toplevel").strip()
    return dev if os.path.realpath(top) == os.path.realpath(dev) else ""


def _published_dev(root):
    """The ``.dev`` commit HEAD records, which is what a push publishes, or None."""
    entry = _git(root, "ls-tree", "HEAD", "--", ".dev")
    return entry.split()[2] if entry.startswith("160000 ") else None


def _blobs(root, commit, prefix):
    """path -> blob id of every file ``commit`` holds under ``prefix``."""
    listing = _git(root, "ls-tree", "-r", "-z", "--full-tree", commit, "--", prefix)
    pairs = (e.partition("\t") for e in listing.split("\0") if e)
    return {path: meta.split()[2] for meta, _, path in pairs}


def _dev_touched(root, dev, merge_base):
    """The ``.dev/`` paths the branch touches when ``.dev`` is a submodule."""
    entry = _git(root, "ls-tree", merge_base, "--", ".dev")
    published = _published_dev(root)
    if not dev:  # not fetched: plain files there count like untracked ones
        if published and published not in entry:
            _fail(
                "E-PLAN-CONTRACT",
                "the branch records another .dev commit and .dev is not fetched; "
                "run: git submodule update --init --checkout .dev",
            )
        walk = os.walk(Path(root) / ".dev" / "tasks")
        return [
            os.path.relpath(os.path.join(dp, name), root).replace(os.sep, "/")
            for dp, _, names in walk
            for name in names
        ]
    others = ("ls-files", "--others", "--exclude-standard", "-z")
    if entry.startswith("160000 "):
        # against the commit the merge base records, not the checkout's own latest one
        recorded = entry.split()[2]
        diff = ("diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", recorded)
        found = _git(dev, *diff) + _git(dev, *diff, "HEAD") + _git(dev, *others)
        if published:  # the checkout may sit at another commit than the one recorded
            found += _git(dev, *diff, published)
        return [f".dev/{p}" for p in found.split("\0") if p]
    # the merge base holds .dev as a plain folder: compare contents path by path
    base = _blobs(root, merge_base, ".dev/tasks")
    head = {f".dev/{p}": sha for p, sha in _blobs(dev, "HEAD", "tasks").items()}
    recorded = _blobs(dev, published, "tasks") if published else {}
    recorded = {f".dev/{p}": sha for p, sha in recorded.items()}
    listed = _git(dev, "ls-files", "-z", "--cached", *others[1:], "--", "tasks")
    work = {}
    for name in filter(None, listed.split("\0")):
        full = Path(dev) / name
        if full.is_symlink():
            work[f".dev/{name}"] = "link"  # never equal: counted as touched
        elif full.is_file():
            work[f".dev/{name}"] = _git(dev, "hash-object", "--", name).strip()
    return sorted(
        path
        for path in {*base, *head, *work, *recorded}
        if not base.get(path) == head.get(path) == work.get(path)
        or (published and recorded.get(path) != base.get(path))
    )


def _gate_touched(root, base):
    """(state, id) of every package the branch touches: committed, uncommitted, untracked."""
    merge_base = _git(root, "merge-base", base, "HEAD").strip()
    changed = _git(
        root, "diff", "--no-ext-diff", "--no-renames", "--name-only", "-z", merge_base
    ).split("\0")
    # what the push publishes: a package committed on the branch and then deleted or moved
    # without a commit shows no net change against the merge base in the working tree
    committed = _git(
        root,
        "diff",
        "--no-ext-diff",
        "--no-renames",
        "--name-only",
        "-z",
        merge_base,
        "HEAD",
    ).split("\0")
    untracked = _git(root, "ls-files", "--others", "--exclude-standard", "-z").split(
        "\0"
    )
    paths = changed + committed + untracked
    dev = _dev_repo(root)
    if dev is not None:
        # git names only the pointer now; old plain files show as deleted, which they are not
        paths = [p for p in paths if not p.startswith(".dev/")]
        paths += _dev_touched(root, dev, merge_base)
    seen = []
    for path in paths:
        m = TOUCHED_RE.match(path)
        if m and ID_RE.match(m.group(2)) and (m.group(1), m.group(2)) not in seen:
            seen.append((m.group(1), m.group(2)))
    return seen


def _git_bytes(root, *args):
    """Like ``_git`` but the exact bytes (no newline translation); any failure refuses the gate."""
    try:
        r = subprocess.run(
            ["git", "-C", str(root), *args],
            capture_output=True,
            timeout=60,
            check=False,
        )
    except (OSError, subprocess.SubprocessError) as exc:
        _fail("E-PLAN-CONTRACT", f"git {args[0]} could not run: {exc}")
    if r.returncode != 0:
        _fail(
            "E-PLAN-CONTRACT",
            f"git {args[0]} failed ({r.returncode}): {r.stderr.decode(errors='replace').strip()}",
        )
    return r.stdout


def _head_package(root, state, pid, dest, commit="HEAD"):
    """Copy the plan and contract of a package as committed in HEAD under ``dest``.

    Returns the tasks directory of the copy, or ``None`` when HEAD holds no such package. A
    symlink (package, contract or plan) is recreated as a symlink so the package check refuses
    it as it does in the working tree. Only the two files the gate reads are copied.
    """
    prefix = f".dev/tasks/{state}/{pid}"
    dev = _dev_repo(root)
    if dev is not None:  # the committed copy lives in the .dev repository
        if not dev:
            return None
        root, prefix = dev, f"tasks/{state}/{pid}"
    listing = _git(root, "ls-tree", "-r", "-z", "--full-tree", commit, "--", prefix)
    entries = {}
    for entry in listing.split("\0"):
        if not entry:
            continue
        meta, _, path = entry.partition("\t")
        mode, _, sha = meta.split()
        entries[path] = (mode, sha)
    if not entries:
        return None
    tasks = Path(dest) / "tasks"
    pkg = tasks / state / pid
    if entries.get(prefix, ("", ""))[0] == "120000":
        pkg.parent.mkdir(parents=True)
        os.symlink("missing-target", pkg)
        return tasks
    pkg.mkdir(parents=True)
    for name in ("return-contract.yaml", f"{pid}.md"):
        found = entries.get(f"{prefix}/{name}")
        if found is None:
            continue
        mode, sha = found
        if mode == "120000":
            os.symlink("missing-target", pkg / name)
        else:
            (pkg / name).write_bytes(_git_bytes(root, "cat-file", "blob", sha))
    return tasks


def _gate_scalar(value):
    """The value of ``key: value`` without quotes or a trailing comment."""
    v = value.strip()
    if v.startswith("#"):
        return ""
    if v[:1] in ("'", '"'):
        end = v.find(v[0], 1)
        return v[1:end] if end > 0 else v[1:]
    return re.split(r"\s#", v, maxsplit=1)[0].strip()


def _gate_blockers(lines, i):
    """(items, problem) of the ``open_blockers`` key at line ``i``."""
    val = _gate_scalar(lines[i].split(":", 1)[1])
    if val.startswith("["):
        if not val.endswith("]"):
            return [], "unreadable inline list"
        items = [x.strip().strip("'\"").strip() for x in val[1:-1].split(",")]
        return [x for x in items if x], None
    if val == "":
        items = []
        for ln in lines[i + 1 : _block_end(lines, i)]:
            m = re.match(r"^\s*-\s*(.*)$", ln)
            if m and _gate_scalar(m.group(1)):
                items.append(_gate_scalar(m.group(1)))
        return items, None
    if val in ("null", "~"):
        return [], None
    return [], f"scalar value {val!r}"


def _gate_package(tasks, state, pid):
    """(info, refusals, unreviewed) for one live package; info is None when it is gone."""
    pkg = tasks / state / pid
    if not os.path.lexists(pkg):
        return None, [], False  # a repair that archived it shows the path as deleted
    refusals = []

    def refuse(code, key, msg):
        refusals.append(
            {
                "package": pid,
                "state": state,
                "code": code,
                "key": key,
                "message": f"{pid}: {key}: {msg}",
            }
        )

    info = {
        "id": pid,
        "state": state,
        "verdict": None,
        "open_blockers": [],
        "reviewed_plan_sha256": None,
    }
    contract = pkg / "return-contract.yaml"
    if os.path.islink(pkg) or not os.path.isdir(pkg):
        refuse("E-PLAN-CONTRACT", "package", "is not a real directory")
    elif not os.path.lexists(contract):
        refuse("E-PLAN-CONTRACT", "return-contract.yaml", "missing")
    elif os.path.islink(contract) or not contract.is_file():
        refuse("E-PLAN-CONTRACT", "return-contract.yaml", "must be a regular file")
    else:
        try:
            lines = contract.read_text(encoding="utf-8").splitlines()
        except (OSError, UnicodeDecodeError) as exc:
            refuse("E-PLAN-CONTRACT", "return-contract.yaml", f"unreadable: {exc}")
            lines = None
        if lines is not None:
            hits = {
                k: _key_idx(lines, k)
                for k in ("review_verdict", "open_blockers", "reviewed_plan_sha256")
            }
            for k, h in hits.items():
                if len(h) > 1:
                    refuse("E-PLAN-CONTRACT", k, f"appears {len(h)} times")
            if len(hits["review_verdict"]) == 1:
                raw = _gate_scalar(lines[hits["review_verdict"][0]].split(":", 1)[1])
                info["verdict"] = raw
                if raw.upper() != "PASS":
                    refuse(
                        "E-PLAN-REVIEW-FAIL", "review_verdict", f"is {raw!r}, not PASS"
                    )
            if len(hits["open_blockers"]) == 1:
                items, problem = _gate_blockers(lines, hits["open_blockers"][0])
                info["open_blockers"] = items
                if problem:
                    refuse("E-PLAN-CONTRACT", "open_blockers", problem)
                if items:
                    refuse(
                        "E-PLAN-REVIEW-FAIL",
                        "open_blockers",
                        f"{len(items)} open: {', '.join(items)}",
                    )
            has_digest = len(hits["reviewed_plan_sha256"]) == 1
            if has_digest:
                digest = _gate_scalar(
                    lines[hits["reviewed_plan_sha256"][0]].split(":", 1)[1]
                )
                info["reviewed_plan_sha256"] = digest
                plan = pkg / f"{pid}.md"
                if not SHA256_RE.match(digest):
                    refuse(
                        "E-PLAN-CONTRACT",
                        "reviewed_plan_sha256",
                        "is not 64 lowercase hex",
                    )
                elif os.path.islink(plan) or not plan.is_file():
                    refuse(
                        "E-PLAN-CONTRACT", "reviewed_plan_sha256", "plan file missing"
                    )
                elif _sha(plan) != digest:
                    refuse(
                        "E-PLAN-CONTRACT",
                        "reviewed_plan_sha256",
                        "differs from the plan text (edited after its review)",
                    )
            elif info["verdict"] is not None and not hits["reviewed_plan_sha256"]:
                refuse(
                    "E-PLAN-CONTRACT",
                    "reviewed_plan_sha256",
                    "a review verdict is present but the reviewed plan digest is absent",
                )
            unreviewed = (
                not refusals
                and not hits["review_verdict"]
                and not hits["reviewed_plan_sha256"]
            )
            return info, refusals, unreviewed
    return info, refusals, False


DEFAULT_STORE = "~/.claude/state/launch-level"

# The publish-ok row schema, copied from superclaude.cli.issue_pipeline.approval_record
# (``_valid_publish_row``): this script is installed on its own and uses the standard library
# only, so it cannot import that module. tests/skills/test_plan_gate_record_schema.py compares
# the two on a matrix of rows so they cannot drift apart.
_PUBLISH_KEYS = frozenset(
    {
        "kind",
        "issue",
        "repository",
        "head",
        "packages",
        "evidence",
        "state",
        "created_at",
        "updated_at",
    }
)
_PUBLISH_EVIDENCE_KEYS = frozenset({"channel", "id", "actor", "time"})
_PUBLISH_HEAD = re.compile(r"[0-9a-f]{40}")
_PUBLISH_REPOSITORY = re.compile(r"[A-Za-z0-9_.-]{1,100}/[A-Za-z0-9_.-]{1,100}")
_PUBLISH_PACKAGE = re.compile(
    r"TASK-WF-[a-z][A-Za-z0-9]{0,15}-[0-9]{8}-[0-9]{6}(?:-[2-9])?"
)
_PUBLISH_ID = re.compile(r"[0-9A-Za-z_:.=-]{1,80}")
_PUBLISH_TIME = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z")


def _publish_match(pattern, value):
    return isinstance(value, str) and pattern.fullmatch(value) is not None


def _valid_publish_row(row, issue):
    """True only for a row the CLI's own reader accepts (same keys, patterns and ordering)."""
    if not isinstance(row, dict) or set(row) != _PUBLISH_KEYS:
        return False
    if row["kind"] != "publish_ok" or type(row["issue"]) is not int:
        return False
    if row["issue"] != issue or row["state"] not in ("recorded", "revoked"):
        return False
    if not _publish_match(_PUBLISH_REPOSITORY, row["repository"]):
        return False
    if not _publish_match(_PUBLISH_HEAD, row["head"]):
        return False
    pkgs = row["packages"]
    if (
        not isinstance(pkgs, list)
        or not pkgs
        or any(not _publish_match(_PUBLISH_PACKAGE, p) for p in pkgs)
        or pkgs != sorted(set(pkgs))
    ):
        return False
    ev = row["evidence"]
    if (
        not isinstance(ev, dict)
        or set(ev) != _PUBLISH_EVIDENCE_KEYS
        or ev["channel"] != "chat"
        or not _publish_match(_PUBLISH_ID, ev["id"])
        or not _publish_match(_PUBLISH_ID, ev["actor"])
        or not _publish_match(_PUBLISH_TIME, ev["time"])
    ):
        return False
    return _publish_match(_PUBLISH_TIME, row["created_at"]) and _publish_match(
        _PUBLISH_TIME, row["updated_at"]
    )


def _origin_repository(root):
    """The canonical ``owner/repo`` the checkout's origin sends a push to, or ``None``.

    Reads every push address (``remote get-url --push --all origin``: the push addresses when
    any is set, else the fetch addresses, with ``insteadOf`` and ``pushInsteadOf`` already
    applied) and reduces each line by itself, as the ``REPO`` line of ``/sc:pr-submit`` Wave 0
    does: strip ``ssh://host/``, ``git@host:``, ``http(s)://host/`` and a trailing ``.git``.
    Fails closed: no address, one unreadable address, or addresses that name different
    repositories give ``None``.
    """
    try:
        output = _git(root, "remote", "get-url", "--push", "--all", "origin")
    except RemediateError:
        return None
    identities = set()
    for line in output.splitlines():
        url = line.strip()
        if not url:
            continue
        for pattern in (
            r"^ssh://[^/]+/",
            r"^git@[^:]+:",
            r"^https?://[^/]+/",
            r"\.git$",
        ):
            url = re.sub(pattern, "", url)
        if not _publish_match(_PUBLISH_REPOSITORY, url):
            return None
        identities.add(url)
    return identities.pop() if len(identities) == 1 else None


def _gate_record(root, store, issue, refusals):
    """(row, reason): the owner's publish-ok row when it may lift ``refusals``, else why not.

    Read with the standard library only. The row lifts a refusal only while it is
    ``recorded``, names this issue, names the repository this checkout pushes to (every push
    address of origin, not its fetch address; the store is global to the machine), its head
    equals the checkout's HEAD, it lists every refused
    package id, and every refusal is a failed review (E-PLAN-REVIEW-FAIL): a contract-shape
    refusal (E-PLAN-CONTRACT) is never lifted by a record. A row with no repository field is
    malformed and lifts nothing.
    """
    path = Path(os.path.expanduser(str(store))) / "publish-ok" / f"issue-{issue}.json"
    if not os.path.lexists(path):
        return None, "no publish-ok record for this issue"
    if os.path.islink(path) or not path.is_file():
        return None, "the publish-ok record is not a regular file"
    try:
        row = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None, "the publish-ok record is malformed"
    if not _valid_publish_row(row, issue):
        return None, "the publish-ok record is malformed"
    if row.get("state") != "recorded":
        return None, f"the publish-ok record is {row.get('state')!r}, not recorded"
    if any(r["code"] != "E-PLAN-REVIEW-FAIL" for r in refusals):
        return None, "a contract refusal (E-PLAN-CONTRACT) is never lifted by a record"
    origin = _origin_repository(root)
    if origin is None:
        return (
            None,
            "the push addresses of origin cannot be read or name different "
            "repositories, so the record is not bound",
        )
    if origin != row["repository"]:
        return None, (
            f"the publish-ok record is for repository {row['repository']}, "
            f"this checkout pushes to {origin}"
        )
    if _git(root, "rev-parse", "HEAD").strip() != row["head"]:
        return None, "the publish-ok record head does not match HEAD (the head moved)"
    missing = sorted({r["package"] for r in refusals} - set(row["packages"]))
    if missing:
        return None, f"the publish-ok record does not list: {', '.join(missing)}"
    return row, None


def gate(root, base=None, store=None, issue=None):
    """Read-only: refuse when a touched live plan package carries a failed review."""
    root, tasks = _tasks(root)
    _check_tree(root, tasks)
    base = _gate_base(root, base)
    packages, refusals, unreviewed = [], [], []
    published = _published_dev(root) if _dev_repo(root) else None
    committed_at = ["HEAD", published] if published else ["HEAD"]
    with tempfile.TemporaryDirectory(prefix="sc-gate-head-") as tmp:
        for state, pid in _gate_touched(root, base):
            info, refs, unrev = _gate_package(tasks, state, pid)
            # the push publishes the committed HEAD, so the committed copy is checked too: a
            # deletion, a move or a replaced contract that was never committed must not hide it
            # HEAD of the repository that holds the package and, for a ``.dev``
            # submodule, the commit this branch records for it
            for n, commit in enumerate(committed_at):
                head_tasks = _head_package(
                    root, state, pid, Path(tmp) / f"{state}-{pid}-{n}", commit
                )
                if head_tasks is None:
                    continue
                head_info, head_refs, head_unrev = _gate_package(head_tasks, state, pid)
                known = {(r["code"], r["key"], r["message"]) for r in refs}
                for r in head_refs:
                    message = r["message"] + " (in the committed HEAD)"
                    if (
                        not {
                            (r["code"], r["key"], r["message"]),
                            (r["code"], r["key"], message),
                        }
                        & known
                    ):
                        refs.append({**r, "message": message})
                if info is None:
                    info, unrev = head_info, head_unrev
            if info is None:
                continue
            info["refused"] = bool(refs)
            packages.append(info)
            refusals += refs
            if unrev:
                unreviewed.append(pid)
    result = {
        "status": "refused" if refusals else "ok",
        "base": base,
        "packages": packages,
        "refusals": refusals,
        "unreviewed": unreviewed,
    }
    if refusals and issue is not None:
        row, why = _gate_record(root, store or DEFAULT_STORE, issue, refusals)
        if row is None:
            result["record"] = {"honoured": False, "reason": why}
        else:
            result.update(
                status="ok",
                refusals=[],
                approved_by_record=True,
                lifted_refusals=refusals,
                record={
                    "honoured": True,
                    "issue": issue,
                    "head": row["head"],
                    "packages": row["packages"],
                },
            )
    return result


def _cmd_gate(a):
    try:
        res = gate(a.root, a.base, a.store, a.issue)
    except RemediateError as exc:
        res = {
            "status": "refused",
            "base": a.base,
            "packages": [],
            "unreviewed": [],
            "refusals": [
                {
                    "package": None,
                    "state": None,
                    "code": exc.code,
                    "key": "gate",
                    "message": exc.msg,
                }
            ],
        }
    print(json.dumps(res))
    for r in res["refusals"]:
        print(f"{r['code']}: {r['message']}", file=sys.stderr)
    rec = res.get("record")
    if rec and not rec["honoured"]:
        print(f"E-PLAN-RECORD: not honoured: {rec['reason']}", file=sys.stderr)
    return 0 if res["status"] == "ok" else 1


# ----------------------------------------------------------------------- CLI
def _cmd_reserve(a):
    print(reserve(a.root, a.old_id))
    return 0


def _json(fn):
    def run(a):
        print(json.dumps(fn(a)))
        return 0

    return run


def main(argv=None):
    p = argparse.ArgumentParser(prog="remediate.py")
    sub = p.add_subparsers(dest="command", required=True)

    def add(name, fn, root=True):
        s = sub.add_parser(name)
        if root:
            s.add_argument("--root", default=".", help="checkout root (default: cwd)")
        s.set_defaults(func=fn)
        return s

    r = add("route", _cmd_route, root=False)
    r.add_argument("--blocking", type=_count, required=True)
    r.add_argument("--label-high", type=_count, required=True)
    r.add_argument("--medium", type=_count, required=True)
    r.add_argument(
        "--package",
        required=True,
        help="the package under review (.dev/tasks/to-do/<id>); its contract and chain give the state",
    )
    r.add_argument(
        "--fix-cycles",
        type=_cycles,
        required=True,
        help="blocker fix cycles run in this loop (0 to 3); must equal the count derived from the package chain",
    )
    r.add_argument("--forced", choices=FORCED_ROUTES, default=None)
    r.add_argument(
        "--owner-order",
        action="store_true",
        help="the run's order is an explicit owner order: lets --forced beat the more-than-six rule",
    )
    r.add_argument(
        "--review",
        default=None,
        help="the re-review report under routing (findings-v1); its repeat_of links are "
        "checked against the package's artifacts/prior-findings.md, the review before",
    )

    s = add("reserve", _cmd_reserve)
    s.add_argument("--old-id", required=True)

    s = add("prepare", _json(lambda a: prepare(a.root, a.old_id, a.new_id)))
    s.add_argument("--old-id", required=True)
    s.add_argument("--new-id", required=True)

    s = add("archive", _json(lambda a: archive(a.root, a.package, a.superseded_by)))
    s.add_argument("--package", required=True)
    s.add_argument("--superseded-by", required=True, help="<new-id> or none")

    s = add(
        "place",
        _json(
            lambda a: place(
                a.root,
                a.old_id,
                a.new_id,
                a.copy_dir,
                a.finding_counts,
                a.review,
                a.route,
            )
        ),
    )
    s.add_argument("--old-id", required=True)
    s.add_argument("--new-id", required=True)
    s.add_argument("--copy-dir", required=True)
    s.add_argument("--finding-counts", required=True)
    s.add_argument("--review", required=True)
    s.add_argument("--route", choices=PLACE_ROUTES, default="surgical")

    s = add("restore", _json(lambda a: restore(a.root, a.old_id)))
    s.add_argument("--old-id", required=True)

    s = add(
        "mark",
        _json(
            lambda a: mark(
                a.package,
                a.review_fail,
                a.open_blockers,
                a.superseded_by,
                a.fix_cycles,
                a.supersedes,
                a.route,
                a.finding_counts,
                a.review_digest,
                a.medium_unreadable,
            )
        ),
        root=False,
    )
    s.add_argument("--package", required=True)
    s.add_argument("--review-fail", action="store_true")
    s.add_argument("--open-blockers")
    s.add_argument("--superseded-by")
    s.add_argument("--fix-cycles", type=_count)
    s.add_argument("--supersedes")
    s.add_argument("--route", choices=("regenerate",))
    s.add_argument("--finding-counts")
    s.add_argument(
        "--review-digest",
        action="store_true",
        help="write reviewed_plan_sha256: the sha256 of the plan text as it stands now",
    )
    s.add_argument(
        "--medium-unreadable",
        type=_count,
        help="write medium_unreadable: how many Medium findings could not be read",
    )

    s = add("release", _json(lambda a: release(a.root, a.new_id)))
    s.add_argument("--new-id", required=True)

    s = add(
        "medium-ids",
        _json(lambda a: medium_ids(a.package, a.review, a.reviews_only)),
        root=False,
    )
    s.add_argument("--package", required=True)
    s.add_argument(
        "--reviews-only",
        action="store_true",
        help="read the --review reports alone, no saved prior-findings.md",
    )
    s.add_argument(
        "--review",
        action="append",
        required=True,
        help="a review report (repeat for several, latest first)",
    )

    s = add("complexity", _cmd_complexity, root=False)
    s.add_argument(
        "--package",
        required=True,
        help="the package (.dev/tasks/to-do/<id>); prints whether its source.md labels the plan Simple",
    )

    s = add("gate", _cmd_gate)
    s.add_argument(
        "--base",
        default=None,
        help="base ref (default: the repository's own default branch from origin/HEAD)",
    )
    s.add_argument(
        "--issue",
        type=_count,
        default=None,
        help="honour the owner's publish-ok record of this issue (only for a failed review)",
    )
    s.add_argument(
        "--store",
        default=None,
        help=f"the launch-level store holding publish-ok/ (default {DEFAULT_STORE})",
    )

    args = p.parse_args(argv)
    try:
        return args.func(args)
    except RemediateError as exc:
        print(f"{exc.code}: {exc.msg}", file=sys.stderr)
        return 1
    except OSError as exc:
        print(f"E-REMEDIATE-IO: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
