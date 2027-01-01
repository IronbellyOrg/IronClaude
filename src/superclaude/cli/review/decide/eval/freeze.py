"""Hash freeze of cases, arms and scorers, `freeze` and `verify` (CORE layer).

Requirements: FR-A-080 to FR-A-086, FR-A-089, RV-1, RV-9, M15, M16, OWNER-2.

Two folders are involved. The STUDY folder (`--study`) is the committed one,
`.dev/decide-eval/studies/<study_id>/`: it holds `study.json`, `arms.json` and
`analysis-plan.md` and receives `resolved/` and `freeze.json`. The PRIVATE root
(`--private`, default `<data root>/<study_id>`) holds the cases, keys, excerpts,
requests, `leak-audit.json`, the study key `study.key` and the `frozen/` copies.
With no `--private` the API uses the study folder itself (one-folder layout).

`freeze.json` (schema `decide-eval-freeze/2`) is hash-only by construction: private
files enter as HMAC-SHA256 values keyed by the random 32-byte `study.key` (never written
into it), committed files as sha256, JSON through the canonical sorted compact form
(`panel.sha256_json`). Items carry opaque ids only (`c01` to `c30`, `x01`, `p01`).
`root` is the canonical hash of every other field; it is the `freeze_root` that every
output file records and that the CLI passes to `score.score_study` as
`manifest_freeze_root`.

Groups: `cases`, `scorers`, and one `arm:<arm_id>` group per arm (its hash is
`arm_hashes[<arm_id>]`). The scorers group hashes the FROZEN copies, the files that
actually run, so a later edit of the package cannot change a running study. The
environment record is reported by `verify` and never gates it (FR-A-086).

Frozen-copy execution: `frozen/frozen_entry.py` (generated from `ENTRY_SOURCE`, no data
file) puts `frozen/` first on `sys.path`; the closure of the scorer modules is copied to
`frozen/superclaude/cli/review/decide/...` under the same package names, with empty
`__init__.py` stubs for the packages, so `import superclaude...` there never reaches the
installed package. Run it with `uv run --no-project python frozen/frozen_entry.py`.

Git and `panel resolve` and `claude --version` are reached only through `_proc`.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import hmac
import json
import os
import re
import shutil
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, NoReturn

from superclaude.cli.engine.digest import sha256_hex
from superclaude.cli.review.decide.eval import _proc, cases, leak
from superclaude.cli.review.panel import sha256_json

SCHEMA = "decide-eval-freeze/2"
MANIFEST = "freeze.json"
KEY_FILE = "study.key"
FROZEN = "frozen"
ENTRY_FILE = "frozen_entry.py"
LEAK_AUDIT = "leak-audit.json"
ARM_KINDS = ("v0", "v0-panel", "decide")
PACKAGE_ROOT = Path(__file__).resolve().parents[4]  # the `superclaude` folder
_PKG_PREFIX = "superclaude.cli.review.decide"
_EVAL = f"{_PKG_PREFIX}.eval"
SCORER_ROOTS = tuple(
    f"{_EVAL}.{m}" for m in ("score", "judge", "cases", "calls", "stats", "leak")
)
V0_REL = Path("skills") / "sc-decide-protocol" / "refs" / "v0-prompt.md"
PROXY_REL = Path("skills") / "ccsession-tag" / "local-gateway-alias-proxy.py"
CHAIR_NAME = "chair-prompt.md"
LAUNCHERS = (
    ("runner.py", Path("cli/review/decide/eval/runner.py")),
    ("evidence.py", Path("cli/review/decide/eval/evidence.py")),
    ("process.py", Path("cli/pipeline/process.py")),
    ("runner_env.py", Path("cli/review/decide/eval/runner_env.py")),
    ("runner_supervisor.py", Path("cli/review/decide/eval/runner_supervisor.py")),
    ("runner_judge.py", Path("cli/review/decide/eval/runner_judge.py")),
    ("proxy.py", Path("cli/review/decide/eval/proxy.py")),
    ("decide_arm.py", Path("cli/review/decide/eval/decide_arm.py")),
    ("case_view.py", Path("cli/review/decide/eval/case_view.py")),
    ("runner_decide.py", Path("cli/review/decide/eval/runner_decide.py")),
)
# The owner, 2026-12-23: "remove glm 5.4 from all testing" (the model id and its seat file).
# Never in an eval run: these stand in no panel, seat, launch model or judge.
OUT_OF_TESTING = ("glm-5.4", "glm-5-4")
_ARM_ID_RE = re.compile(r"[a-z0-9][a-z0-9-]{0,40}")
_HEX64_RE = re.compile(r"[0-9a-f]{64}")
_RULE_RE = re.compile(r"[A-Za-z0-9_-]{1,24}")
_STUDY_ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
# An environment string is a digest, a git commit or a version such as `2.1.351 (Claude Code)`.
_ENV_STR_RE = re.compile(
    r"[0-9a-f]{40}|[0-9a-f]{64}|unparsed-[0-9a-f]{16}"
    r"|[0-9][\w.+-]{0,30}(?: \([\w .-]{1,30}\))?"
)
# A private file may be named in the manifest only by one of these opaque shapes.
_OPAQUE_RE = re.compile(
    r"(?:(?:cases|keys|requests)/c[0-9]{2}\.[a-z]+(?:\.[a-z]+)?"
    r"|excerpts/c[0-9]{2}/x[0-9]{2}\.txt|probes/p[0-9]{2}\.json"
    r"|leak-audit\.json|case_order)"
)
_PUBLIC_ID_RE = re.compile(r"[A-Za-z0-9_./#:@+-]{1,200}")
_GROUP_RE = re.compile(r"cases|scorers|arm:[a-z0-9][a-z0-9-]{0,40}")
_KINDS = ("hmac-sha256", "hmac-sha256-json", "sha256", "sha256-json")
_SCORED_GLOB = "runs/**/eval/timing.json"

# The generated entry script of the frozen copy.
ENTRY_SOURCE = '''"""Frozen-copy entry of one decide-eval study (generated by `eval freeze`; do not edit).

    uv run --no-project python frozen_entry.py modules
    uv run --no-project python frozen_entry.py score --study DIR --freeze-root ROOT
        [--calibration-passed] [--isolation-ok] [--public-dir DIR] [--now TIME]

It puts its own folder first on sys.path, so every `superclaude.*` module it loads
comes from the frozen copy beside it. Output is one JSON object on stdout.
"""

import argparse
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from superclaude.cli.review.decide.eval import score  # noqa: E402


def loaded_modules():
    return sorted(
        {
            mod.__file__
            for name, mod in list(sys.modules.items())
            if (name == "superclaude" or name.startswith("superclaude."))
            and getattr(mod, "__file__", None)
        }
    )


def main(argv):
    parser = argparse.ArgumentParser(prog="frozen_entry.py", allow_abbrev=False)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("modules")
    one = sub.add_parser("score")
    one.add_argument("--study", required=True)
    one.add_argument("--freeze-root", required=True)
    one.add_argument("--calibration-passed", action="store_true")
    one.add_argument("--isolation-ok", action="store_true")
    one.add_argument("--public-dir")
    one.add_argument("--now")
    ns = parser.parse_args(argv)
    out = {"frozen_dir": HERE}
    if ns.command == "score":
        out["scores"] = score.score_study(
            ns.study,
            ns.freeze_root,
            calibration_passed=ns.calibration_passed,
            isolation_ok=ns.isolation_ok,
            public_dir=ns.public_dir,
            now=ns.now,
        )
    out["modules"] = loaded_modules()
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1:])
'''


class FreezeError(Exception):
    """A refused freeze or verify; `code` is the label printed on exit 1.

    `line` is the ready-made, content-free `verify` problem line for the one item the error is
    about, when the item's own name must not be printed (a private file with a non-opaque name).
    """

    def __init__(
        self, message: str, code: str = "E-FREEZE", *, line: str | None = None
    ) -> None:
        super().__init__(message)
        self.code = code
        self.line = line


def _die(exc: FreezeError) -> NoReturn:
    print(f"{exc.code}: {exc}", file=sys.stderr)
    sys.exit(1)


# `verify` turns a FreezeError about one item into an E-FREEZE-MISMATCH line; these two are not
# about an item and stay as they are.
_VERIFY_KEEP = ("E-STUDY-KEY", "E-PRIVATE-ROOT")
# What `verify` could not rebuild: ((group, item id), problem line).
Lost = list[tuple[tuple[str, str], str]]


def _lose(lost: Lost | None, group: str, item_id: str, exc: FreezeError) -> None:
    """Strict (`lost` is None, the `freeze` path): the error escapes with its own code.
    Lenient (`verify`): the item is recorded as one problem line, never its content."""
    if lost is None or exc.code in _VERIFY_KEEP:
        raise exc
    cause = exc.__cause__
    if cause is None or isinstance(cause, FileNotFoundError):
        state = "missing"
    elif isinstance(cause, (ValueError, cases.CaseError)):
        state = "changed"  # present but not valid JSON
    else:
        state = "unreadable"
    lost.append(((group, item_id), exc.line or f"{state} {item_id} [{group}]"))


def _build(
    lost: Lost | None, group: str, item_id: str, make: Any, *args: Any
) -> list[dict[str, str]]:
    """`[make(*args)]`, or `[]` when `verify` could not build the item (recorded in `lost`)."""
    try:
        return [make(*args)]
    except FreezeError as exc:
        _lose(lost, group, item_id, exc)
        return []


# ---------------------------------------------------------------- hashing


def canon(obj: Any) -> bytes:
    """The canonical sorted compact JSON bytes `panel.sha256_json` hashes."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _item(item_id: str, group: str, digest: str, kind: str) -> dict[str, str]:
    return {
        "path_or_opaque_id": item_id,
        "group": group,
        "digest": digest,
        "digest_kind": kind,
    }


def _read_json(path: Path, what: str) -> Any:
    try:
        return cases.loads_strict(path.read_text(encoding="utf-8"))
    except (OSError, ValueError, cases.CaseError) as exc:
        raise FreezeError(
            f"{what} is missing or not valid JSON", "E-FREEZE-INPUT"
        ) from exc


def _plain_file(path: Path, item_id: str, group: str) -> dict[str, str]:
    """A committed file: sha256 of its bytes."""
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
    return _item(item_id, group, sha256_hex(data), "sha256")


def _value_item(item_id: str, group: str, value: Any) -> dict[str, str]:
    """A committed JSON value: sha256 of its canonical form."""
    return _item(item_id, group, sha256_json(value), "sha256-json")


def _json_item(path: Path, item_id: str, group: str) -> dict[str, str]:
    """A committed JSON file: sha256 of its canonical form."""
    return _value_item(item_id, group, _read_json(path, item_id))


def _hmac_file(key: bytes, path: Path, item_id: str, group: str) -> dict[str, str]:
    """A private file: HMAC-SHA256 under the study key (JSON through the canonical form).

    Key opener: it reads whatever file it is given, including files under `keys/`.
    """
    if not _OPAQUE_RE.fullmatch(item_id):
        tag = sha256_hex(item_id.encode("utf-8"))[:8]
        raise FreezeError(
            f"a private file name is not an opaque id (name sha256 {tag}...)",
            "E-FREEZE-INPUT",
            line=f"unlisted file with name sha256 {tag}... [{group}]",
        )
    try:
        data = path.read_bytes()
    except OSError as exc:
        raise FreezeError(f"cannot read {item_id}", "E-FREEZE-INPUT") from exc
    kind = "hmac-sha256"
    if path.suffix == ".json":
        try:
            data = canon(cases.loads_strict(data.decode("utf-8")))
        except (ValueError, cases.CaseError) as exc:
            raise FreezeError(f"{item_id} is not valid JSON", "E-FREEZE-INPUT") from exc
        kind = "hmac-sha256-json"
    return _item(item_id, group, hmac.new(key, data, hashlib.sha256).hexdigest(), kind)


def _load_key(private: Path, *, create: bool) -> bytes:
    """The study key: 32 random bytes in `<private>/study.key`, created with mode 0600."""
    path = private / KEY_FILE
    if path.exists():
        data = path.read_bytes()
        if len(data) != 32:
            raise FreezeError(f"{KEY_FILE} is not 32 bytes", "E-STUDY-KEY")
        return data
    if not create:
        raise FreezeError(f"{KEY_FILE} is missing in the private root", "E-STUDY-KEY")
    private.mkdir(parents=True, exist_ok=True)
    data = os.urandom(32)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "wb") as handle:
        handle.write(data)
    return data


def group_hash(items: list[dict[str, str]]) -> str:
    rows = sorted(
        [i["path_or_opaque_id"], i["digest"], i["digest_kind"]] for i in items
    )
    return sha256_json(rows)


def root_of(manifest: dict[str, Any]) -> str:
    """`root`: the canonical hash of every field except `root` itself (FR-A-081)."""
    return sha256_json({k: v for k, v in manifest.items() if k != "root"})


# ---------------------------------------------------------------- study files


def _study_cfg(study: Path) -> dict[str, Any]:
    cfg = _read_json(study / "study.json", "study.json")
    sid = cfg.get("study_id") if isinstance(cfg, dict) else None
    if not (isinstance(sid, str) and _STUDY_ID_RE.fullmatch(sid)):
        raise FreezeError("study.json needs a study_id", "E-FREEZE-INPUT")
    return cfg


def load_arms(study: Path) -> list[dict[str, Any]]:
    obj = _read_json(study / "arms.json", "arms.json")
    rows = obj.get("arms") if isinstance(obj, dict) else obj
    if not (isinstance(rows, list) and rows):
        raise FreezeError("arms.json holds no arms", "E-FREEZE-INPUT")
    seen: set[str] = set()
    for arm in rows:
        aid = arm.get("arm_id") if isinstance(arm, dict) else None
        if not (isinstance(aid, str) and _ARM_ID_RE.fullmatch(aid)) or aid in seen:
            raise FreezeError(
                "arms.json: a missing, bad or duplicate arm_id", "E-FREEZE-INPUT"
            )
        seen.add(aid)
        if arm.get("kind") not in ARM_KINDS:
            raise FreezeError(
                f"arm {aid}: kind must be one of {', '.join(ARM_KINDS)}",
                "E-FREEZE-INPUT",
            )
        tpl = arm.get("panel_template")
        if not (isinstance(tpl, str) and tpl) and arm["kind"] != "decide":
            raise FreezeError(
                f"arm {aid}: panel_template is required", "E-FREEZE-INPUT"
            )
    return rows


def case_root_of(private: Path, cfg: dict[str, Any]) -> Path:
    """The folder holding `cases/`, `keys/`, ...: the private root, or `<data root>/<case_dir>`
    when study.json names a case folder (the pilot's `dev`)."""
    name = cfg.get("case_dir")
    if name is None:
        return private
    if not (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]+", name)):
        raise FreezeError(
            "study.json: case_dir must be a plain folder name", "E-FREEZE-INPUT"
        )
    return private.parent / name


def probes_folder(private: Path, cfg: dict[str, Any]) -> Path:
    """The calibration probes folder: `<data root>/probes`, or `<data root>/<probes_dir>` when
    study.json names its own (a study with fresh probes after a failed calibration)."""
    name = cfg.get("probes_dir", "probes")
    if not (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]+", name)):
        raise FreezeError(
            "study.json: probes_dir must be a plain folder name", "E-FREEZE-INPUT"
        )
    return private.parent / name


def _template_file(pkg: Path, study: Path, ref: str) -> Path:
    if ref.startswith("@"):
        return pkg / "cli" / "review" / "data" / f"review-panel.{ref[1:]}.json"
    path = Path(ref)
    for cand in (path, study / ref, pkg / "cli" / "review" / "data" / ref):
        if cand.is_file():
            return cand.resolve()
    raise FreezeError(f"panel template not found: {ref}", "E-FREEZE-INPUT")


# ---------------------------------------------------------------- external facts


def _out(argv: list[str], cwd: Path | None = None) -> str | None:
    """Stdout of an allowed read-only command, or None when it cannot run or fails."""
    try:
        done = _proc.run_readonly(argv, cwd=str(cwd) if cwd else None)
    except _proc.ProcRefused:
        raise
    except Exception:  # missing tool, timeout: the fact is then unknown, never fatal
        return None
    text = (done.stdout or "").strip()
    return text if done.returncode == 0 and text else None


def _resolve_arm(arm: dict[str, Any], template: Path, study_id: str) -> dict[str, Any]:
    args = arm.get("resolve_args") or {}
    argv = [
        "superclaude", "review", "panel", "resolve",
        "--template", str(template) if not str(arm["panel_template"]).startswith("@") else arm["panel_template"],
        "--env", str(args.get("env") or "gateway"),
        "--run-id", study_id,
    ]  # fmt: skip
    if args.get("strict_distinct"):
        argv.append("--strict-distinct")
    for cls in args.get("hard_exclude_class") or []:
        argv += ["--hard-exclude-class", str(cls)]
    done = _proc.run_readonly(argv)
    if done.returncode != 0:
        first = (done.stderr or "").strip().splitlines()[:1]
        raise FreezeError(
            f"panel resolve failed for arm {arm['arm_id']}: {first[0] if first else 'exit ' + str(done.returncode)}",
            "E-RESOLVE",
        )
    try:
        resolved = json.loads(done.stdout)
    except ValueError as exc:
        raise FreezeError(
            f"panel resolve gave no JSON for arm {arm['arm_id']}", "E-RESOLVE"
        ) from exc
    reviewers = resolved.get("reviewers") if isinstance(resolved, dict) else None
    if not (isinstance(reviewers, list) and reviewers):
        raise FreezeError(
            f"panel resolve gave no reviewers for arm {arm['arm_id']}", "E-RESOLVE"
        )
    return resolved


def _fact(text: str | None) -> str | None:
    """A version or commit string as it is; any other output as `unparsed-<sha256 prefix>`,
    so the committed manifest never carries free text."""
    if text is None or (
        _ENV_STR_RE.fullmatch(text) and not text.startswith("unparsed-")
    ):
        return text
    return "unparsed-" + sha256_hex(text.encode("utf-8"))[:16]


def _count(value: Any) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _file_sha(path: Path) -> str | None:
    try:
        return sha256_hex(path.read_bytes())
    except OSError:
        return None


def environment_record(
    private: Path, cfg: dict[str, Any], pkg: Path, repo: Path, home: Path
) -> dict[str, Any]:
    """The environment record (FR-A-086): reported by `verify`, never a gate."""
    version = None
    try:
        text = (pkg / "__init__.py").read_text(encoding="utf-8")
        found = re.search(r'(?m)^__version__\s*=\s*"([^"]+)"', text)
        version = found[1] if found else None
    except OSError:
        pass
    home_root = home / ".claude"
    return {
        "uv_lock": _file_sha(repo / "uv.lock"),
        "claude_code_version": _fact(_out(["claude", "--version"])),
        "superclaude_version": _fact(version),
        "git_head": _fact(_out(["git", "rev-parse", "HEAD"], cwd=repo)),
        "primitives": {
            "v0_prompt_package": _file_sha(pkg / V0_REL),
            "v0_prompt_project": _file_sha(repo / ".claude" / V0_REL),
            "v0_prompt_home": _file_sha(home_root / V0_REL),
            "skill_home": _file_sha(
                home_root / "skills" / "sc-decide-protocol" / "SKILL.md"
            ),
            "command_home": _file_sha(home_root / "commands" / "sc" / "decide.md"),
        },
        "proxy_copy": _file_sha(private / FROZEN / "proxy" / PROXY_REL.name),
        "proxy_slots": _count(cfg.get("proxy_slots", 3)),
        "launchers": {name: _file_sha(pkg / rel) for name, rel in LAUNCHERS},
    }


def _flatten(obj: Any, prefix: str = "") -> dict[str, Any]:
    if isinstance(obj, dict):
        out: dict[str, Any] = {}
        for k, v in obj.items():
            out.update(_flatten(v, f"{prefix}{k}."))
        return out
    return {prefix.rstrip("."): obj}


def environment_changes(old: dict[str, Any], new: dict[str, Any]) -> list[str]:
    a, b = _flatten(old), _flatten(new)
    return [
        f"{k}: {a.get(k)} -> {b.get(k)}"
        for k in sorted(set(a) | set(b))
        if a.get(k) != b.get(k)
    ]


# ---------------------------------------------------------------- frozen copy


def scorer_closure(pkg: Path, roots: tuple[str, ...] = SCORER_ROOTS) -> dict[str, Path]:
    """Every module of the decide package the scorers import, by dotted name (FR-A-089).

    A scorer that imports anything else from `superclaude` cannot be frozen and is refused.
    """
    found: dict[str, Path] = {}
    todo = list(roots)
    while todo:
        name = todo.pop()
        if name in found:
            continue
        path = pkg.joinpath(*name.split(".")[1:]).with_suffix(".py")
        if not path.is_file():
            raise FreezeError(f"scorer module {name} not found", "E-FREEZE-INPUT")
        found[name] = path
        package = name.rpartition(".")[0]
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
            if isinstance(node, ast.Import):
                names = [a.name for a in node.names]
            elif isinstance(node, ast.ImportFrom):
                base = node.module or ""
                if node.level:
                    parts = package.split(".")
                    parent = ".".join(parts[: len(parts) - node.level + 1])
                    base = f"{parent}.{base}" if base else parent
                names = [base, *(f"{base}.{a.name}" for a in node.names)]
            else:
                continue
            for dotted in names:
                if dotted.startswith(_PKG_PREFIX + "."):
                    cand = pkg.joinpath(*dotted.split(".")[1:]).with_suffix(".py")
                    if cand.is_file():
                        todo.append(dotted)
                elif (
                    dotted == "superclaude" or dotted.startswith("superclaude.")
                ) and not _PKG_PREFIX.startswith(dotted):
                    raise FreezeError(
                        f"{name} imports {dotted}, which a frozen copy cannot hold",
                        "E-FREEZE-INPUT",
                    )
    return found


def _copy(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(src.read_bytes())


def write_frozen(private: Path, pkg: Path, templates: dict[str, Path]) -> None:
    """Copy the scorer closure, the prompts, the v0 prompt, the templates, the proxy and the
    entry script into `<private>/frozen/`, and the empty package stubs."""
    frozen = private / FROZEN
    root = frozen / "superclaude"
    for path in scorer_closure(pkg).values():
        _copy(path, frozen / "superclaude" / path.relative_to(pkg))
    data = pkg / "cli/review/decide/eval/data"
    for src in sorted(data.glob("*.md")):
        _copy(src, root / "cli/review/decide/eval/data" / src.name)
    for sub in ("", "cli", "cli/review", "cli/review/decide", "cli/review/decide/eval"):
        stub = root / sub / "__init__.py"
        stub.parent.mkdir(parents=True, exist_ok=True)
        stub.write_text('"""Frozen copy stub."""\n', encoding="utf-8")
    _copy(pkg / V0_REL, frozen / "v0-prompt.md")
    _copy(pkg / PROXY_REL, frozen / "proxy" / PROXY_REL.name)
    for aid, path in templates.items():
        _copy(path, frozen / "templates" / f"{aid}.json")
    (frozen / ENTRY_FILE).write_text(ENTRY_SOURCE, encoding="utf-8")


def _check_v0_copies(pkg: Path, repo: Path) -> None:
    """RV-9: the package copy and the project `.claude/` copy of the v0 prompt must be equal."""
    one, two = pkg / V0_REL, repo / ".claude" / V0_REL
    try:
        same = one.read_bytes() == two.read_bytes()
    except OSError as exc:
        raise FreezeError(
            f"cannot compare the v0 prompt copies ({exc.filename}); run make sync-dev",
            "E-V0-PROMPT",
        ) from exc
    if not same:
        raise FreezeError(
            f"refresh the project copy: {one} and {two} differ; run make sync-dev",
            "E-V0-PROMPT",
        )


# ---------------------------------------------------------------- items


def collect_case_items(
    key: bytes,
    case_root: Path,
    private: Path,
    cfg: dict[str, Any],
    lost: Lost | None = None,
) -> tuple[list[dict[str, str]], dict[str, Any]]:
    """The `cases` group and its counts. Key opener: it reads `keys/` to hash it.

    Public files, excerpt files, key files, prebuilt requests, the case order, `E` and the
    exclusion counts, and `leak-audit.json` (`E-NO-LEAK-AUDIT` when it is missing). With a
    `lost` list (the `verify` path) an item that cannot be built goes into it instead.
    """
    g = "cases"
    audit = private / LEAK_AUDIT
    has_audit = audit.is_file()
    if not has_audit:
        _lose(
            lost, g, LEAK_AUDIT,
            FreezeError(
                f"{LEAK_AUDIT} is missing in the private root; run eval case-audit",
                "E-NO-LEAK-AUDIT",
            ),
        )  # fmt: skip
    publics = sorted((case_root / "cases").glob("*.public.json"))
    ids = [p.name[: -len(".public.json")] for p in publics]
    if not ids:
        _lose(
            lost,
            g,
            "cases/*.public.json",
            FreezeError("the study has no case files", "E-NO-CASES"),
        )
    n = cfg.get("n")
    if lost is None and (n is not None or not cfg.get("pilot")):
        # Freeze time only: `verify` sees a changed `n` as a changed item, not as a refusal.
        if not (isinstance(n, int) and not isinstance(n, bool) and n == len(ids)):
            raise FreezeError(
                f"study.json n must be an integer equal to the number of case files ({len(ids)})",
                "E-FREEZE-INPUT",
            )
    items: list[dict[str, str]] = [_value_item("study.json#n", g, n)]
    for sub, pattern in (
        ("cases", "*.public.json"),
        ("requests", "*.json"),
        ("excerpts", "**/*"),
        ("keys", "**/*"),
    ):
        for path in sorted((case_root / sub).glob(pattern)):
            if path.is_file():
                rel = path.relative_to(case_root).as_posix()
                items += _build(lost, g, rel, _hmac_file, key, path, rel, g)
    if has_audit:
        items += _build(lost, g, LEAK_AUDIT, _hmac_file, key, audit, LEAK_AUDIT, g)
    order = cfg.get("case_order")
    order = [str(c) for c in order] if isinstance(order, list) else ids
    items.append(
        _item(
            "case_order",
            g,
            hmac.new(key, canon(order), hashlib.sha256).hexdigest(),
            "hmac-sha256-json",
        )
    )
    try:
        counts = _counts(private, cfg, len(ids))
    except FreezeError as exc:
        _lose(lost, g, "counts", exc)
        return items, {}
    items.append(_value_item("counts", g, counts))
    return items, counts


def _counts(private: Path, cfg: dict[str, Any], n: int) -> dict[str, Any]:
    e = cfg.get("E")
    sel = private / "selection.json"
    if not isinstance(e, int) and sel.is_file():
        e = _read_json(sel, "selection.json").get("eligible")
    if not isinstance(e, int) or isinstance(e, bool):
        if not cfg.get("pilot"):
            raise FreezeError(
                "E is unknown: put an integer E in study.json", "E-FREEZE-INPUT"
            )
        e = None
    rules: Counter[str] = Counter()
    excluded = private / "excluded.jsonl"
    if excluded.is_file():
        for line in excluded.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    rule = json.loads(line).get("rule")
                    if not (isinstance(rule, str) and _RULE_RE.fullmatch(rule)):
                        raise ValueError("no usable rule id")
                except (ValueError, AttributeError) as exc:
                    raise FreezeError(
                        "excluded.jsonl: a row has no usable rule id", "E-FREEZE-INPUT"
                    ) from exc
                rules[rule] += 1
    return {"E": e, "n": n, "exclusions": dict(sorted(rules.items()))}


def collect_scorer_items(
    key: bytes,
    study: Path,
    private: Path,
    probes: Path,
    cfg: dict[str, Any],
    lost: Lost | None = None,
) -> list[dict[str, str]]:
    """The `scorers` group: the frozen modules, prompts and entry script, every calibration
    probe, the judge ids and settings, and `analysis-plan.md` (bootstrap seed and every
    threshold, `wide_margin_bad_ratio` and `wide_margin_consistency` included). With a
    `lost` list (the `verify` path) an item that cannot be built goes into it instead."""
    g = "scorers"
    frozen = private / FROZEN
    items: list[dict[str, str]] = []
    for path in sorted((frozen / "superclaude").rglob("*")):
        if path.suffix in (".py", ".md") and "__pycache__" not in path.parts:
            if path.name == CHAIR_NAME:
                continue  # hashed with each panel arm instead
            rel = path.relative_to(private).as_posix()
            items += _build(lost, g, rel, _plain_file, path, rel, g)
    entry = f"{FROZEN}/{ENTRY_FILE}"
    items += _build(lost, g, entry, _plain_file, frozen / ENTRY_FILE, entry, g)
    if probes.is_dir():
        for path in sorted(probes.glob("*.json")):
            pid = f"probes/{path.name}"
            items += _build(lost, g, pid, _hmac_file, key, path, pid, g)
    elif not cfg.get("pilot"):
        _lose(
            lost,
            g,
            "probes/",
            FreezeError("no calibration probes folder", "E-NO-PROBES"),
        )
    plan = study / "analysis-plan.md"
    if plan.is_file():
        items += _build(
            lost,
            g,
            "study/analysis-plan.md",
            _plain_file,
            plan,
            "study/analysis-plan.md",
            g,
        )
    else:
        _lose(
            lost,
            g,
            "study/analysis-plan.md",
            FreezeError("analysis-plan.md is missing", "E-NO-PLAN"),
        )
    items.append(_value_item("study.json#pilot", g, bool(cfg.get("pilot"))))
    judges = cfg.get("judges")
    if (
        lost is None
        and judges is not None
        and not (
            isinstance(judges, list)
            and judges
            and all(
                isinstance(j, dict)
                and all(
                    isinstance(j.get(k), str) and j[k]
                    for k in ("id", "model", "effort")
                )
                for j in judges
            )
        )
    ):
        raise FreezeError(
            "study.json judges must be a list of {id, model, effort}", "E-FREEZE-INPUT"
        )
    if judges is None and not cfg.get("pilot"):
        _lose(
            lost, g, "study.json#judges",
            FreezeError("study.json holds no judges (ids and launch settings)", "E-FREEZE-INPUT"),
        )  # fmt: skip
    else:
        items.append(_value_item("study.json#judges", g, judges))
    return items


def _unlisted_frozen(
    private: Path, arms: list[dict[str, Any]], listed: set[str]
) -> list[str]:
    """Every file under `frozen/` that `write_frozen` did not put there, and every symbolic
    link at or under it (links are reported, never followed). The expected set comes from
    the manifest, not from today's sources."""
    frozen = private / FROZEN
    chair = f"{FROZEN}/superclaude/cli/review/decide/eval/data/{CHAIR_NAME}"
    expected = listed | {
        f"{FROZEN}/proxy/{PROXY_REL.name}",
        f"{FROZEN}/v0-prompt.md",
        f"{FROZEN}/{ENTRY_FILE}",
        chair,
        *(
            f"{FROZEN}/templates/{a['arm_id']}.json"
            for a in arms
            if a.get("panel_template") and a["kind"] != "decide"
        ),
        *(
            f"{FROZEN}/superclaude/{sub}__init__.py"
            for sub in ("", "cli/", "cli/review/", "cli/review/decide/")
        ),
        f"{FROZEN}/superclaude/cli/review/decide/eval/__init__.py",
    }
    if frozen.is_symlink():
        return [f"unlisted {FROZEN} [{FROZEN}]"]
    if not frozen.is_dir():
        return []  # every item under it is already reported missing
    found = []

    def unreadable(error: OSError) -> None:
        where = Path(error.filename).relative_to(private).as_posix()
        found.append(f"unreadable {where} [{FROZEN}]")

    for folder, dirs, files in os.walk(frozen, onerror=unreadable):
        for name in (*dirs, *files):
            path = Path(folder) / name
            item = path.relative_to(private).as_posix()
            if path.is_symlink() or (name in files and item not in expected):
                found.append(f"unlisted {item} [{FROZEN}]")
    return sorted(found)


def _refuse_out_of_testing(
    resolutions: dict[str, Any], arms: list[dict[str, Any]], cfg: dict[str, Any]
) -> None:
    """`E-ARMS` or `E-NO-JUDGES` when a model that is out of all testing would sit."""

    def banned(model: Any) -> bool:
        return any(name in str(model) for name in OUT_OF_TESTING)

    for arm in arms:
        seats = [
            r.get("model")
            for r in resolutions.get(arm["arm_id"], {}).get("reviewers", [])
        ]
        if arm["kind"] == "decide":
            from superclaude.cli.review.decide.eval import decide_arm

            seats.append(decide_arm.rs.DIRECT_SEATS.get(arm["config"], ""))
        seats += list((arm.get("launch_models") or {}).values())
        for seat in seats:
            if banned(seat):
                raise FreezeError(
                    f"arm {arm['arm_id']} seats {seat}, which is out of all testing",
                    "E-ARMS",
                )
    judges = cfg.get("judges")  # a wrong type is refused by `collect_scorer_items`
    for judge in judges if isinstance(judges, list) else []:
        if isinstance(judge, dict):
            for model in (judge.get("model"), judge.get("launch_model")):
                if model and banned(model):
                    raise FreezeError(
                        f"judge {judge.get('id')} is {model}, which is out of all testing",
                        "E-NO-JUDGES",
                    )


def _decide_items(
    study: Path,
    private: Path,
    arm: dict[str, Any],
    group: str,
    lost: Lost | None,
) -> list[dict[str, str]]:
    """What a `decide` arm's hash holds besides its entry: its frozen resolution (template and
    tier-file hashes; none for a direct configuration), every frozen file it loads (skill,
    command, seat files, tier-file copy), the resolve flags and the Python version."""
    from superclaude.cli.review.decide.eval import decide_arm

    aid = arm["arm_id"]
    items: list[dict[str, str]] = []
    if not decide_arm.rs.is_direct(str(arm.get("config"))):
        rid = f"resolved/{aid}.json"
        items += _build(
            lost, group, rid, _json_item, study / "resolved" / f"{aid}.json", rid, group
        )
    for path in decide_arm.frozen_files(private / FROZEN):
        fid = path.relative_to(private).as_posix()
        items += _build(lost, group, fid, _plain_file, path, fid, group)
    items.append(_value_item(f"arms.json#{aid}.flags", group, decide_arm.FLAGS))
    items.append(
        _value_item(f"arms.json#{aid}.python", group, decide_arm.environment())
    )
    return items


def collect_arm_items(
    study: Path,
    private: Path,
    cfg: dict[str, Any],
    arms: list[dict[str, Any]],
    lost: Lost | None = None,
) -> list[dict[str, str]]:
    """One group per arm: the arm entry, its resolution and template, the frozen v0 prompt,
    the chair paragraph (panel arms) and `repeats`. With a `lost` list (the `verify` path) an
    item that cannot be built goes into it instead."""
    frozen = private / FROZEN
    items: list[dict[str, str]] = []
    for arm in arms:
        aid, g = arm["arm_id"], f"arm:{arm['arm_id']}"
        items.append(_value_item(f"arms.json#{aid}", g, arm))
        items.append(_value_item("study.json#repeats", g, cfg.get("repeats", 3)))
        if arm["kind"] == "decide":
            items += _decide_items(study, private, arm, g, lost)
        elif arm.get("panel_template"):
            rid, tid = f"resolved/{aid}.json", f"{FROZEN}/templates/{aid}.json"
            items += _build(
                lost, g, rid, _json_item, study / "resolved" / f"{aid}.json", rid, g
            )
            items += _build(
                lost, g, tid, _plain_file, frozen / "templates" / f"{aid}.json", tid, g
            )
        if arm["kind"] in ("v0", "v0-panel"):
            vid = f"{FROZEN}/v0-prompt.md"
            items += _build(lost, g, vid, _plain_file, frozen / "v0-prompt.md", vid, g)
        if arm["kind"] == "v0-panel":
            chair = frozen / "superclaude/cli/review/decide/eval/data" / CHAIR_NAME
            cid = chair.relative_to(private).as_posix()
            items += _build(lost, g, cid, _plain_file, chair, cid, g)
    return items


def collect_items(
    key: bytes,
    study: Path,
    private: Path,
    probes: Path,
    cfg: dict[str, Any],
    arms: list[dict[str, Any]],
    lost: Lost | None = None,
) -> tuple[list[dict[str, str]], dict[str, Any]]:
    """Every item and the counts. `freeze` calls it without `lost`: the first refusal escapes
    with its own code. `verify` passes a list and gets each item it cannot build in it."""
    case_items, counts = collect_case_items(
        key, case_root_of(private, cfg), private, cfg, lost
    )
    items = [
        *case_items,
        *collect_scorer_items(key, study, private, probes, cfg, lost),
        *collect_arm_items(study, private, cfg, arms, lost),
    ]
    items.sort(key=lambda i: (i["group"], i["path_or_opaque_id"]))
    return items, counts


def _hashes(
    items: list[dict[str, str]], arm_ids: list[str]
) -> tuple[dict[str, str], dict[str, str]]:
    """`group_hashes` and `arm_hashes` from a list of items."""
    by: dict[str, list[dict[str, str]]] = {}
    for item in items:
        by.setdefault(item["group"], []).append(item)
    groups = {g: group_hash(by.get(g, [])) for g in ("cases", "scorers")}
    return groups, {a: group_hash(by.get(f"arm:{a}", [])) for a in arm_ids}


# ---------------------------------------------------------------- the committed view


def committed_view(manifest: dict[str, Any]) -> dict[str, Any]:
    """The hash-only view of a manifest: a whitelist copy that holds only digests, counts,
    opaque ids and short fact strings. Raises `E-COMMITTED-VIEW` on anything else."""

    def bad(why: str) -> NoReturn:
        raise FreezeError(f"manifest is not hash-only: {why}", "E-COMMITTED-VIEW")

    try:
        view = {
            "schema": manifest["schema"],
            "study_id": manifest["study_id"],
            "frozen_at": manifest["frozen_at"],
            "items": [
                {
                    k: i[k]
                    for k in ("path_or_opaque_id", "group", "digest", "digest_kind")
                }
                for i in manifest["items"]
            ],
            "group_hashes": dict(manifest["group_hashes"]),
            "arm_hashes": dict(manifest["arm_hashes"]),
            "counts": dict(manifest["counts"]),
            "environment": manifest["environment"],
            "root": manifest["root"],
        }
    except (KeyError, TypeError) as exc:
        raise FreezeError(
            "manifest lacks a required field", "E-COMMITTED-VIEW"
        ) from exc
    if view["schema"] != SCHEMA or not _STUDY_ID_RE.fullmatch(str(view["study_id"])):
        bad("schema or study_id")
    for item in view["items"]:
        private = item["digest_kind"].startswith("hmac")
        ident = item["path_or_opaque_id"]
        if item["digest_kind"] not in _KINDS or not _HEX64_RE.fullmatch(item["digest"]):
            bad("a digest")
        if not _GROUP_RE.fullmatch(item["group"]):
            bad("a group name")
        if not (_OPAQUE_RE if private else _PUBLIC_ID_RE).fullmatch(ident):
            bad("an item id")
    for name, digest in {
        **view["group_hashes"],
        **view["arm_hashes"],
        "root": view["root"],
    }.items():
        if not (
            isinstance(name, str)
            and _PUBLIC_ID_RE.fullmatch(name)
            and _HEX64_RE.fullmatch(str(digest))
        ):
            bad("a group, arm or root hash")
    counts = view["counts"]
    if not (
        set(counts) == {"E", "n", "exclusions"}
        and all(isinstance(counts[k], int) or counts[k] is None for k in ("E", "n"))
        and isinstance(counts["exclusions"], dict)
        and all(
            _RULE_RE.fullmatch(r) and isinstance(c, int)
            for r, c in counts["exclusions"].items()
        )
    ):
        bad("counts")
    for leaf in _flatten(view["environment"]).values():
        if not (leaf is None or isinstance(leaf, (int, str))) or (
            isinstance(leaf, str) and not _ENV_STR_RE.fullmatch(leaf)
        ):
            bad("an environment value")
    return view


def write_committed_manifest(
    study_dir: str | os.PathLike[str], dest_dir: str | os.PathLike[str]
) -> Path:
    """Write the hash-only view of `<study_dir>/freeze.json` to `<dest_dir>/freeze.json`."""
    manifest = _read_json(Path(study_dir) / MANIFEST, MANIFEST)
    view = committed_view(manifest)
    target = Path(dest_dir) / MANIFEST
    cases.write_json(target, view)
    return target


# ---------------------------------------------------------------- freeze


def _now(now: str | None) -> str:
    return now or datetime.now(timezone.utc).strftime(cases.TIME_FORMAT)


AUDITED_DIRS = ("requests", "cases", "excerpts", cases.KEYS_DIRNAME)  # not `dropped/`


def case_inputs_digest(case_root: str | os.PathLike[str]) -> str:
    """One sha256 over the case files of `case_root`: the relative path and content hash of every
    file under `requests/`, `cases/`, `excerpts/` and `keys/`. case-audit stores it in
    `leak-audit.json` (a hash of a key file shows nothing of it); freeze recomputes it, so a
    case or key edited, added or removed after the audit is refused. KEY OPENER: it reads the
    key files, as freeze does to hash them."""
    return digest_of_hashes(case_file_hashes(case_root))


def digest_of_hashes(hashes: dict[str, str]) -> str:
    h = hashlib.sha256()
    for rel, digest in sorted(hashes.items()):
        h.update(f"{rel}\0{digest}\n".encode())
    return h.hexdigest()


def case_file_hashes(case_root: str | os.PathLike[str]) -> dict[str, str]:
    """The sha256 of every file under `requests/`, `cases/`, `excerpts/` and `keys/` of
    `case_root`, by relative path. KEY OPENER (see `case_inputs_digest`)."""
    root = Path(case_root)
    return {
        p.relative_to(root).as_posix(): sha256_hex(p.read_bytes())
        for name in AUDITED_DIRS
        for p in sorted((root / name).rglob("*"))
        if p.is_file()
    }


def _require_requests_match_cases(case_root: Path) -> None:
    """Every public case needs a prebuilt request that holds exactly its decision: a case edited
    after `build-case` would otherwise be audited and judged as one question and put to the
    arms as another."""
    for path in sorted((case_root / leak.CASES_DIRNAME).glob("*.public.json")):
        request = case_root / "requests" / f"{path.name[: -len('.public.json')]}.json"
        try:
            decision = json.loads(path.read_text(encoding="utf-8"))["decision"]
            got = json.loads(request.read_text(encoding="utf-8")).get("decisions")
        except (OSError, ValueError, KeyError, AttributeError, TypeError):
            got, decision = None, None
        if got != [decision]:
            raise FreezeError(
                f"requests/{request.name} is missing or does not hold the decision of "
                f"{path.name}; rebuild the case",
                "E-REQUEST-MISMATCH",
            )


def _require_complete_audit(path: Path, case_root: Path) -> None:
    """Refuse a `leak-audit.json` that is unreadable, not marked `"complete": true` (a reader
    never answered, or the field is missing), or written for other case files than the ones
    now in `case_root`: an unaudited or changed case is never frozen."""
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise FreezeError(
            f"{LEAK_AUDIT} cannot be read; run eval case-audit again",
            "E-LEAK-AUDIT-INCOMPLETE",
        ) from exc
    if not isinstance(record, dict) or record.get("complete") is not True:
        raise FreezeError(
            f"{LEAK_AUDIT} is not marked complete (a case-audit reader gave no valid answer); "
            "run eval case-audit again until it passes",
            "E-LEAK-AUDIT-INCOMPLETE",
        )
    if record.get("inputs_digest") != case_inputs_digest(case_root):
        raise FreezeError(
            f"{LEAK_AUDIT} was written for other case files than the ones now in "
            f"{case_root.name}; run eval case-audit again",
            "E-LEAK-AUDIT-STALE",
        )


def freeze_study(
    study_dir: str | os.PathLike[str],
    private_dir: str | os.PathLike[str] | None = None,
    *,
    probes_dir: str | os.PathLike[str] | None = None,
    package_root: str | os.PathLike[str] | None = None,
    repo_root: str | os.PathLike[str] | None = None,
    home: str | os.PathLike[str] | None = None,
    now: str | None = None,
) -> dict[str, Any]:
    """Resolve every arm, copy the frozen files and write `freeze.json`; returns the manifest.

    Refuses (`FreezeError`, exit 1 from the CLI): a v0 prompt copy difference (`E-V0-PROMPT`),
    a missing `leak-audit.json` (`E-NO-LEAK-AUDIT`), one not marked complete or unreadable
    (`E-LEAK-AUDIT-INCOMPLETE`), one written for other case files (`E-LEAK-AUDIT-STALE`), a
    prebuilt request that differs from its public case (`E-REQUEST-MISMATCH`), a study already frozen
    (`E-ALREADY-FROZEN`), and missing inputs. Key opener: it hashes key files.
    """
    study = Path(study_dir)
    private = Path(private_dir) if private_dir else study
    leak.assert_private_root(private)
    pkg = Path(package_root) if package_root else PACKAGE_ROOT
    repo = Path(repo_root) if repo_root else pkg.parents[1]
    homedir = Path(home) if home else Path.home()
    if (study / MANIFEST).exists() or (private / FROZEN).exists():
        raise FreezeError(
            "the study is already frozen; a change needs a new study id",
            "E-ALREADY-FROZEN",
        )
    cfg = _study_cfg(study)
    probes = Path(probes_dir) if probes_dir else probes_folder(private, cfg)
    arms = load_arms(study)
    leak.assert_private_root(case_root_of(private, cfg))
    _check_v0_copies(pkg, repo)
    if not (private / LEAK_AUDIT).is_file():
        raise FreezeError(
            f"{LEAK_AUDIT} is missing in the private root; run eval case-audit",
            "E-NO-LEAK-AUDIT",
        )
    _require_complete_audit(private / LEAK_AUDIT, case_root_of(private, cfg))
    _require_requests_match_cases(case_root_of(private, cfg))
    decide = [a for a in arms if a["kind"] == "decide"]
    if decide:
        from superclaude.cli.review.decide.eval import decide_arm

        for (
            a
        ) in decide:  # an unknown configuration is refused before anything is written
            try:
                decide_arm.check_config(a.get("config"))
            except ValueError as exc:
                raise FreezeError(f"arm {a['arm_id']}: {exc}", "E-ARMS") from exc
    templates = {
        a["arm_id"]: _template_file(pkg, study, a["panel_template"])
        for a in arms
        if a.get("panel_template") and a["kind"] != "decide"
    }
    resolutions = {
        a["arm_id"]: _resolve_arm(a, templates[a["arm_id"]], cfg["study_id"])
        for a in arms
        if a["arm_id"] in templates
    }
    key = _load_key(private, create=True)
    written: list[Path] = []
    try:
        write_frozen(private, pkg, templates)
        if decide:
            decide_arm.write_frozen(private / FROZEN, pkg)
            for a in decide:
                if not decide_arm.rs.is_direct(a["config"]):
                    resolutions[a["arm_id"]] = decide_arm.resolve(
                        a["config"], cfg["study_id"], private / FROZEN
                    )
        _refuse_out_of_testing(resolutions, arms, cfg)
        for aid, resolved in resolutions.items():
            written.append(study / "resolved" / f"{aid}.json")
            cases.write_json(written[-1], resolved)
        items, counts = collect_items(key, study, private, probes, cfg, arms)
        groups, arm_hashes = _hashes(items, [a["arm_id"] for a in arms])
        manifest: dict[str, Any] = {
            "schema": SCHEMA,
            "study_id": cfg["study_id"],
            "frozen_at": _now(now),
            "items": items,
            "group_hashes": groups,
            "arm_hashes": arm_hashes,
            "counts": counts,
            "environment": environment_record(private, cfg, pkg, repo, homedir),
        }
        manifest["root"] = root_of(manifest)
        view = committed_view(manifest)
        cases.write_json(study / MANIFEST, view)
    except BaseException:
        # A refused freeze leaves nothing behind, so it can be run again after the fix.
        shutil.rmtree(private / FROZEN, ignore_errors=True)
        for path in written:
            path.unlink(missing_ok=True)
        raise
    return view


# ---------------------------------------------------------------- verify


def _scored_starts(private: Path, cfg: dict[str, Any]) -> list[datetime]:
    """`started_at` of every scored call: `runs/**/eval/timing.json`. Calls under `preflight/`
    and the whole of a pilot study are not scored calls."""
    if cfg.get("pilot"):
        return []
    starts = []
    for path in sorted(private.glob(_SCORED_GLOB)):
        try:
            value = json.loads(path.read_text(encoding="utf-8")).get("started_at")
            starts.append(cases.parse_utc(value) if cases.is_utc(value) else None)
        except (OSError, ValueError, AttributeError):
            starts.append(None)
        if starts[-1] is None:
            raise FreezeError(
                f"{path.relative_to(private).as_posix()} has no usable started_at",
                "E-FREEZE-ORDER",
            )
    return starts


def check_committed(study: Path, private: Path, cfg: dict[str, Any]) -> None:
    """FR-A-082, M16: the manifest is committed (tracked, unmodified) and its commit time is
    earlier than the earliest `started_at` of any scored call; with no scored call yet it
    passes when the manifest is committed."""
    where = f"{study / MANIFEST}"
    if _out(["git", "status", "--porcelain", "--", MANIFEST], cwd=study) is not None:
        raise FreezeError(
            f"{where} is modified or not tracked; commit it first", "E-NOT-COMMITTED"
        )
    stamp = _out(["git", "log", "-1", "--format=%ct", "--", MANIFEST], cwd=study)
    if stamp is None or not stamp.isdigit():
        raise FreezeError(f"{where} is not committed", "E-NOT-COMMITTED")
    starts = _scored_starts(private, cfg)
    if starts and int(stamp) >= int(min(starts).timestamp()):
        raise FreezeError(
            f"the manifest was committed at {datetime.fromtimestamp(int(stamp), timezone.utc).strftime(cases.TIME_FORMAT)}"
            f", not before the first scored call at {cases.format_utc(min(starts))}",
            "E-FREEZE-ORDER",
        )


def _differs(exc: FreezeError) -> FreezeError:
    """A verify-time input problem as the mismatch it is (the message names no content)."""
    return FreezeError(
        f"1 item(s) differ from {MANIFEST}:\n  {exc}", "E-FREEZE-MISMATCH"
    )


def verify_study(
    study_dir: str | os.PathLike[str],
    private_dir: str | os.PathLike[str] | None = None,
    *,
    probes_dir: str | os.PathLike[str] | None = None,
    package_root: str | os.PathLike[str] | None = None,
    repo_root: str | os.PathLike[str] | None = None,
    home: str | os.PathLike[str] | None = None,
    require_committed: bool = False,
) -> dict[str, Any]:
    """Recompute every item (private ones by HMAC) and compare with `freeze.json`.

    Returns `{"root", "study_id", "environment_changes"}` on a match; raises `FreezeError`
    `E-FREEZE-MISMATCH` naming the differing ids otherwise, every one in one run. An item
    that was deleted, made unreadable or made invalid JSON after the freeze is a `missing`,
    `unreadable` or `changed` line, never one of the freeze-time codes (`E-NO-LEAK-AUDIT`,
    `E-FREEZE-INPUT`, ...). Only `E-STUDY-KEY` and `E-PRIVATE-ROOT` keep their own codes.
    An environment fact that changed is returned in `environment_changes` and never fails.
    With `require_committed` it also runs `check_committed`; without it commit time is not
    looked at. Key opener: it hashes key files.
    """
    study = Path(study_dir)
    private = Path(private_dir) if private_dir else study
    leak.assert_private_root(private)
    pkg = Path(package_root) if package_root else PACKAGE_ROOT
    repo = Path(repo_root) if repo_root else pkg.parents[1]
    homedir = Path(home) if home else Path.home()
    stored = _read_json(study / MANIFEST, MANIFEST)
    if not (isinstance(stored, dict) and stored.get("schema") == SCHEMA):
        raise FreezeError(f"{MANIFEST} is not a {SCHEMA} manifest", "E-FREEZE-MISMATCH")
    try:
        cfg = _study_cfg(study)
        probes = Path(probes_dir) if probes_dir else probes_folder(private, cfg)
        arms = load_arms(study)
    except FreezeError as exc:
        raise _differs(exc) from exc
    key = _load_key(private, create=False)
    lost: Lost = []
    try:
        items, _ = collect_items(key, study, private, probes, cfg, arms, lost)
    except FreezeError as exc:  # not about one item (a bad case_dir): still a mismatch
        if exc.code in _VERIFY_KEEP:
            raise
        raise _differs(exc) from exc
    problems = [line for _, line in lost]
    gone = {k for k, _ in lost}
    old = {
        (i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"])
        for i in stored["items"]
    }
    new = {
        (i["group"], i["path_or_opaque_id"]): (i["digest"], i["digest_kind"])
        for i in items
    }
    for k in sorted(set(old) | set(new)):
        if k in gone:
            continue
        if k not in new:
            problems.append(f"missing {k[1]} [{k[0]}]")
        elif k not in old:
            problems.append(f"unlisted {k[1]} [{k[0]}]")
        elif old[k] != new[k]:
            problems.append(f"changed {k[1]} [{k[0]}]")
    listed = {i["path_or_opaque_id"] for i in stored["items"]}
    said = tuple(line.rsplit(" [", 1)[0] for line in problems)
    problems += [
        line
        for line in _unlisted_frozen(private, arms, listed)
        if line.rsplit(" [", 1)[0] not in said
    ]
    groups, arm_hashes = _hashes(stored["items"], list(stored["arm_hashes"]))
    if groups != stored["group_hashes"] or arm_hashes != stored["arm_hashes"]:
        problems.append("altered group_hashes or arm_hashes of the manifest")
    if root_of(stored) != stored.get("root"):
        problems.append("altered root of the manifest")
    if problems:
        raise FreezeError(
            f"{len(problems)} item(s) differ from {MANIFEST}:\n"
            + "\n".join(f"  {p}" for p in problems[:50]),
            "E-FREEZE-MISMATCH",
        )
    changes = environment_changes(
        stored["environment"], environment_record(private, cfg, pkg, repo, homedir)
    )
    if require_committed:
        check_committed(study, private, cfg)
    return {
        "root": stored["root"],
        "study_id": stored["study_id"],
        "environment_changes": changes,
    }


# ---------------------------------------------------------------- CLI entries


def _parser(name: str) -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=f"superclaude review decide eval {name}", allow_abbrev=False
    )
    parser.add_argument("--study", required=True, help="the committed study folder")
    parser.add_argument(
        "--private", help="the private root (default <data root>/<study_id>)"
    )
    parser.add_argument(
        "--probes-dir", help="default <data root>/<study.json probes_dir or probes>"
    )
    return parser


def _private_of(ns: argparse.Namespace) -> Path:
    if ns.private:
        return Path(ns.private)
    return cases.data_root() / _study_cfg(Path(ns.study))["study_id"]


_ERRORS = (FreezeError, cases.CaseError, _proc.Timeout, OSError, ValueError)


def _named(exc: BaseException) -> FreezeError:
    """What `freeze` and `verify` can meet, as one coded refusal."""
    if isinstance(exc, FreezeError):
        return exc
    if isinstance(exc, cases.CaseError):
        return FreezeError(str(exc), exc.code)
    if isinstance(exc, _proc.Timeout):
        return FreezeError(str(exc), "E-TIMEOUT")
    if isinstance(exc, (OSError, UnicodeDecodeError)):
        return FreezeError(f"cannot read or write a file: {exc}", "E-FREEZE-INPUT")
    return FreezeError(str(exc), "E-ARMS")  # an arm that cannot be resolved


def freeze_main(args: list[str]) -> None:
    """`freeze --study <dir> [--private <dir>] [--probes-dir <dir>] [--committed-out <dir>]`.

    Exit 0 on success (prints the root and the group hashes, never a key), 1 on a named
    refusal (`E-NO-LEAK-AUDIT`, `E-V0-PROMPT`, `E-ALREADY-FROZEN`, `E-PRIVATE-ROOT`, ...),
    2 on usage. `--committed-out` also writes the hash-only view to that folder.
    """
    parser = _parser("freeze")
    parser.add_argument(
        "--committed-out", help="also write the hash-only freeze.json here"
    )
    ns = parser.parse_args(args)
    try:
        private = _private_of(ns)
        manifest = freeze_study(ns.study, private, probes_dir=ns.probes_dir)
        if ns.committed_out:
            write_committed_manifest(ns.study, ns.committed_out)
    except _ERRORS as exc:
        _die(_named(exc))
    print(
        json.dumps(
            {
                "study_id": manifest["study_id"],
                "root": manifest["root"],
                "group_hashes": manifest["group_hashes"],
                "arm_hashes": manifest["arm_hashes"],
                "items": len(manifest["items"]),
            }
        )
    )
    sys.exit(0)


def verify_main(args: list[str]) -> None:
    """`verify --study <dir> [--private <dir>] [--probes-dir <dir>] [--require-committed]`.

    Exit 0 on a match (prints the root and any environment change), 1 with
    `E-FREEZE-MISMATCH` (also for a deleted or invalid input; or `E-STUDY-KEY`,
    `E-PRIVATE-ROOT`, `E-NOT-COMMITTED`, `E-FREEZE-ORDER`), 2 on usage.
    """
    parser = _parser("verify")
    parser.add_argument("--require-committed", action="store_true")
    ns = parser.parse_args(args)
    try:
        result = verify_study(
            ns.study,
            _private_of(ns),
            probes_dir=ns.probes_dir,
            require_committed=ns.require_committed,
        )
    except _ERRORS as exc:
        _die(_named(exc))
    print(f"verify ok root={result['root']}")
    if result["environment_changes"]:
        print("environment changed (reported, never a gate):")
        for line in result["environment_changes"]:
            print(f"  {line}")
    sys.exit(0)
