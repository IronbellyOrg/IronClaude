"""The approval digest: what an approval line binds (design sections 10.1 and 10.2, increment C-1 part).

Standard library and ``lib/state.py`` only. It writes no file and sends no request. Built here: the block markers,
``strip_block``, ``digest``, ``code`` and the two checks that keep a code out of everything the digest reads (a machine
file holds no code field, a code appears only inside the one approval-lines block). Not built (a later increment):
``parse``, ``record``, ``current``, the channel rules and the ``probe-delete`` kind.

The digest is taken over a projection that leaves every code out, so a code can never be inside what it hashes:
``{"kind", "run", "machine", "owner_files": {file name: SHA-256 of the file's bytes with its one block cut out}}``,
written as canonical JSON and hashed with SHA-256. ``state.json`` and ``journal.jsonl`` are never part of it.

Arguments: ``machine_file`` is the path of the machine file (``preview.json``, ``changes.json`` or ``handmade.json``);
``owner_files`` is a dict from the owner file's name to its path. The names must be exactly the ones ``BINDS`` gives for
the kind, so a digest can never bind a wrong or a partial set of files.
"""

import hashlib
import json
import re
from pathlib import Path

from lib import state

BLOCK_BEGIN = "<!-- approval-lines -->"
BLOCK_END = "<!-- /approval-lines -->"

# kind -> (machine file, owner files). ``preview.md`` is part of all three digests; ``rollover.md`` only of the
# rollover one (design 10.1).
BINDS = {
    "push": ("preview.json", ("preview.md",)),
    "rollover": ("changes.json", ("preview.md", "rollover.md")),
    "handmade": ("handmade.json", ("preview.md", "handmade.md")),
}

STALE = "E-CLK-APPROVAL-STALE"
INVALID = "E-CLK-STATE-INVALID"
_CODE_KEY = re.compile(r"(^|_)codes?$", re.IGNORECASE)
_LINE = re.compile(
    r"approved ap-|\bap-\S+-(?:push|rollover|handmade|probe-delete)-[0-9a-f]{12}\b"
)
_BEGIN = BLOCK_BEGIN.encode("utf-8")
_END = BLOCK_END.encode("utf-8")


class ApprovalError(state.StateError):
    """A refusal with a closed code (``E-CLK-APPROVAL-STALE`` for a file that cannot be hashed)."""


def _line_ends(data):
    return [ln.rstrip(b"\r\n") for ln in data.splitlines(keepends=True)]


def _strip_bytes(data):
    lines = data.splitlines(keepends=True)
    bare = _line_ends(data)
    begins = [i for i, ln in enumerate(bare) if ln == _BEGIN]
    ends = [i for i, ln in enumerate(bare) if ln == _END]
    if len(begins) != 1 or len(ends) != 1 or ends[0] < begins[0]:
        raise ApprovalError(
            STALE,
            f"expected one approval-lines block, found {len(begins)} begin and {len(ends)} end lines",
        )
    return b"".join(lines[: begins[0]] + lines[ends[0] + 1 :])


def strip_block(text):
    """Cut the one block, from its begin line through its end line, both included; nothing else changes.

    Takes and returns ``str`` or ``bytes``. A file with no block, two blocks, or an end before its begin raises
    ``ApprovalError`` (``E-CLK-APPROVAL-STALE``): it cannot be hashed and counts as changed.
    """
    if isinstance(text, bytes):
        return _strip_bytes(text)
    return _strip_bytes(text.encode("utf-8")).decode("utf-8")


def check_machine(value):
    """Refuse a machine value that holds a code field or an approval line (machine files hold no code by construction)."""
    if isinstance(value, dict):
        for key, item in value.items():
            if _CODE_KEY.search(str(key)):
                raise ApprovalError(INVALID, "a machine file holds a code field")
            check_machine(item)
    elif isinstance(value, list):
        for item in value:
            check_machine(item)
    elif isinstance(value, str) and _LINE.search(value):
        raise ApprovalError(INVALID, "a machine file holds an approval line or code")


def check_codes_only_in_block(text, codes=()):
    """Refuse a file that shows an approval line, or one of ``codes``, anywhere but inside its one block."""
    outside = strip_block(text)
    if _LINE.search(outside) or any(c and c in outside for c in codes):
        raise ApprovalError(
            INVALID, "an approval code or line appears outside the approval-lines block"
        )


def _read_machine(path):
    try:
        value = json.loads(Path(path).read_bytes().decode("utf-8"))
    except (OSError, ValueError) as exc:
        raise ApprovalError(
            INVALID, f"the machine file {Path(path).name} cannot be read as JSON"
        ) from exc
    check_machine(value)
    return value


def digest(kind, run_id, machine_file, owner_files):
    """The 64-hex SHA-256 digest of what the owner read for ``kind`` (design 10.2)."""
    if kind not in BINDS:
        raise ValueError(f"unknown approval kind {kind!r}")
    machine_name, owner_names = BINDS[kind]
    if Path(machine_file).name != machine_name or set(owner_files) != set(owner_names):
        raise ValueError(
            f"the {kind} digest binds {machine_name} and {', '.join(owner_names)} exactly"
        )
    owners = {}
    for name in sorted(owner_files):
        try:
            data = Path(owner_files[name]).read_bytes()
        except OSError as exc:
            raise ApprovalError(STALE, f"{name} cannot be read") from exc
        owners[name] = hashlib.sha256(_strip_bytes(data)).hexdigest()
    projection = {
        "kind": kind,
        "run": run_id,
        "machine": _read_machine(machine_file),
        "owner_files": owners,
    }
    canonical = json.dumps(
        projection, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def code(full_digest):
    """The first 12 hex characters of a digest: the code the approval line shows."""
    return full_digest[:12]
