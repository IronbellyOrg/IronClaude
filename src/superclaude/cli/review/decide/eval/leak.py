"""Leak checks, the 6-word audit, the staged-content guard and the private-root guard (CORE layer).

Requirements: FR-A-028 (h), FR-A-030, FR-A-035, FR-A-036, RV-7 (M07), M08.

- `eval leak-check --study <dir> [--case cNN]... [--max-number N]` runs the seven
  deterministic checks of FR-A-030 on each case bundle. Checks 1 to 3 and 5 to 7 fail the
  case; check 4 only flags it for manual review. A typed answer under 25 characters is also
  always flagged by check 1; found whole (12 characters or more) it fails too, unless it is
  exactly an option's text, when it is only flagged. Exit 0 (all pass, flags allowed), 1 on
  a failure (`E-LEAK`), 2 on a usage error.
- `eval audit --study <dir>` searches every arm and judge prompt for every 6-word sequence
  of every key's `owner_words`; one hit exits 1 (`E-AUDIT-HIT`). The reader prompts of the
  LR-1 audits live in `preflight/` and are never searched. For a clicked answer (a key with
  `selection_label`) checks 1 and 5 and this audit use the typed note only, not the option's
  label (`cases.typed_words`); `leak-guard` still searches the whole `owner_words`.
- `eval leak-guard --study <dir> [--repo <dir>]` scans `git diff --cached` for every 6-word
  sequence of every excerpt and key quote (also those of `dropped/<id>/`, of the `dev/` folder
  and of the probe texts in `probes/` beside the study), also after decoding JSON string
  escapes, and checks where each staged file IS (its real path, under the study, `dev/` or
  `probes/`), never the diff text, so a summary that only names the private root passes.
  The case folder that the study's `study.json` names as `case_dir` is searched too.
  `E-PRIVATE-STAGED` on a hit, `E-NOTHING-STAGED` when nothing is staged (RV-7).
- `assert_private_root(path)` exits 1 with `E-PRIVATE-ROOT` when the root or any ancestor
  holds a `.git` entry (FR-A-035). Every eval command calls it first with its study folder.

Nothing printed here carries case text: output names case ids, check numbers, file labels
and counts only. Git is reached only through `_proc.run_readonly` (read-only subcommands).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, NoReturn

from superclaude.cli.review.decide.eval import _proc, cases

CASES_DIRNAME = "cases"
EXCERPTS_DIRNAME = "excerpts"
DROPPED_DIRNAME = "dropped"  # `dropped/<id>/excerpts` and `dropped/<id>/keys` (R2-F6)
# Where arm and judge prompts live (layout of requirements section 6.3). Reader prompts of
# the LR-1 audits are private and sit in `preflight/`, which is not listed here.
PROMPT_GLOBS = (
    "runs/**/request.json",
    "runs/**/prompt.txt",
    "runs/**/prompt.md",
    "judgments/**/input.txt",
)
RUN_LEN = 25  # check 1: a run of this many characters
SEQ_LEN = 6  # checks 5 and 7, audit, guard: a sequence of this many words
NEAR = 200  # check 4: distance in characters

_WORD_RE = re.compile(r"\w+")
_TS_RE = re.compile(
    r"(?<!\d)(\d{4})-(\d{2})-(\d{2})"
    r"(?:[T ](\d{2}):(\d{2})(?::(\d{2}))?(?:\.\d+)?(Z|[+-]\d{2}:?\d{2})?)?"
)
_SHA_REF_RE = re.compile(r"@([0-9a-f]{7,40})\b")
_JUDGMENT_RE = re.compile(
    r"(?i:owner\s+(?:chose|decided|approved|picked))|Ruling|ANSWERED"
)
_OPTION_ID_RE = re.compile(r"\bo[1-9][0-9]*\b")
_NUMBER_RE = re.compile(
    r"(?i)(?:#|\bissues?\s+#?|\bpull\s+request\s+#?|\bPRs?\s+#?|/(?:issues|pull)/)(\d{1,5})\b"
)
_ESCAPE_RE = re.compile(r"\\[ntr]")
# One JSON string escape: a surrogate pair, a single \uXXXX, or a one-character escape.
_JSON_ESCAPE_RE = re.compile(
    r"\\(?:u([dD][89abAB][0-9a-fA-F]{2})\\u([dD][c-fC-F][0-9a-fA-F]{2})"
    r"|u([0-9a-fA-F]{4})|([\"\\/bfnrt]))"
)
_JSON_SIMPLE = {'"': '"', "\\": "\\", "/": "/", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t"}
_CASE_ID_RE = re.compile(r"c[0-9]{2}")

Finding = tuple[str, int, str]  # (FAIL or FLAG, check number, detail)


def _die(code: str, message: str) -> NoReturn:
    print(f"{code}: {message}", file=sys.stderr)
    sys.exit(1)


def assert_private_root(path: str | os.PathLike[str]) -> None:
    """Exit 1 with `E-PRIVATE-ROOT` when `path` or any ancestor holds a `.git` entry.

    Every eval command calls this first with its study (private root) folder. It delegates
    to `cases.assert_outside_git`, which raises the same code.
    """
    try:
        cases.assert_outside_git(path)
    except cases.CaseError as exc:
        _die(exc.code, str(exc))


# ---------------------------------------------------------------- text helpers


def words(text: str) -> list[str]:
    return _WORD_RE.findall(text.lower())


def six_grams(text: str) -> set[tuple[str, ...]]:
    """Every 6-word sequence of `text` (case-folded, punctuation ignored)."""
    w = words(text)
    return {tuple(w[i : i + SEQ_LEN]) for i in range(len(w) - SEQ_LEN + 1)}


def has_char_run(quote: str, text: str) -> bool:
    """True when any 25-character run of `quote` (whitespace folded, case-folded) is in `text`."""
    q, t = " ".join(quote.lower().split()), " ".join(text.lower().split())
    return any(q[i : i + RUN_LEN] in t for i in range(len(q) - RUN_LEN + 1))


def _strings(obj: Any) -> list[str]:
    if isinstance(obj, str):
        return [obj]
    if isinstance(obj, dict):
        return [s for v in obj.values() for s in _strings(v)]
    if isinstance(obj, list):
        return [s for v in obj for s in _strings(v)]
    return []


def searchable(raw: str) -> str:
    """Raw text plus, for JSON, its decoded strings (so escaped newlines do not split words)."""
    try:
        obj = json.loads(raw)
    except ValueError:
        return raw
    return raw + "\n" + "\n".join(_strings(obj))


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise cases.CaseError(
            f"cannot read {path.name}: {exc.__class__.__name__}", "E-LEAK"
        ) from exc


# ---------------------------------------------------------------- key and build readers


def load_study_keys(study: Path) -> dict[str, dict[str, Any]]:
    """Every `keys/<id>.key.json` of a study, by case id. Key opener (supervisor only)."""
    keys: dict[str, dict[str, Any]] = {}
    for path in sorted((study / cases.KEYS_DIRNAME).glob("*.key.json")):
        key = cases.load_key(path)
        keys[key["case_id"]] = key
    return keys


def read_build(study: Path, case_id: str) -> dict[str, Any] | None:
    """`keys/<id>.build.json` (snapshot commit and time written by build-case), or None."""
    path = study / cases.KEYS_DIRNAME / f"{case_id}.build.json"
    if not path.is_file():
        return None
    obj = cases.loads_strict(_read(path))
    return obj if isinstance(obj, dict) else None


def read_later_text(study: Path, case_id: str, key: dict[str, Any]) -> str | None:
    """The text of the later reversing owner message: `keys/<id>.later.txt`, else the
    transcript line named by `later_answer_ref` (`<jsonl>:<line>`), else None."""
    side = study / cases.KEYS_DIRNAME / f"{case_id}.later.txt"
    if side.is_file():
        return _read(side)
    match = re.fullmatch(r"(.+):(\d+)", str(key.get("later_answer_ref") or ""))
    if match and Path(match[1]).is_file():
        entry = cases.read_transcript(match[1]).get(int(match[2]))
        return cases.entry_text(entry) if entry else None
    return None


# ---------------------------------------------------------------- leak-check


def _times_after(text: str, cutoff: datetime) -> int:
    """How many timestamps (or bare dates) in `text` fall after the cutoff."""
    later = 0
    for m in _TS_RE.finditer(text):
        year, month, day = int(m[1]), int(m[2]), int(m[3])
        try:
            if m[4] is None:
                later += date(year, month, day) > cutoff.date()
                continue
            when = datetime(year, month, day, int(m[4]), int(m[5]), int(m[6] or 0))
        except ValueError:
            continue
        zone = m[7]
        if zone and zone != "Z":
            sign = -1 if zone[0] == "-" else 1
            digits = zone[1:].replace(":", "")
            when -= sign * timedelta(hours=int(digits[:2]), minutes=int(digits[2:]))
        later += when.replace(tzinfo=timezone.utc) > cutoff
    return later


def _fold(text: str) -> str:
    return " ".join(text.lower().split())


def _check_short_answer(
    out: list[Finding], public: dict[str, Any], sources: list[tuple[str, str]], owner: str
) -> None:
    """An answer shorter than the run length passes checks 1 and 5 whatever the case holds:
    search for it whole (12 characters or more) and always flag it. The option texts are
    public, so they are cut from the question first; an answer that is exactly an option's
    text is only flagged, at the cost of also flagging a real short leak of those words."""
    quote = _fold(owner)
    if not quote or len(quote) >= RUN_LEN:
        return
    decision = public.get("decision")
    decision = decision if isinstance(decision, dict) else {}
    listed = decision.get("options")
    options = [
        _fold(o["text"])
        for o in (listed if isinstance(listed, list) else [])
        if isinstance(o, dict) and isinstance(o.get("text"), str)
    ]
    question = _fold(str(decision.get("question") or ""))
    # longest first and as whole words: "no" must not cut "not", nor a part of an option
    # leave the rest of a longer one behind
    for option in sorted(filter(None, options), key=len, reverse=True):
        question = re.sub(rf"(?<!\w){re.escape(option)}(?!\w)", " ", question)
    question = _fold(question)
    level = "FLAG" if quote in options else "FAIL"
    searched = [("question", question)] + [
        (label, _fold(text)) for label, text in sources if label != "public file"
    ]
    if len(quote) >= 12:
        out.extend(
            (level, 1, f"{label} holds the owner's whole short answer")
            for label, text in searched
            if quote in text
        )
    out.append(("FLAG", 1, "the owner's answer is too short to be fully checked"))


def check_case(
    study: Path, case_id: str, *, max_number: int | None = None
) -> list[Finding]:
    """The seven checks of FR-A-030 on one bundle. Key opener (supervisor only)."""
    out: list[Finding] = []
    try:
        public = cases.loads_strict(
            _read(study / CASES_DIRNAME / f"{case_id}.public.json")
        )
        key = cases.load_key(study / cases.KEYS_DIRNAME / f"{case_id}.key.json")
        build = read_build(study, case_id)
        if not (isinstance(public, dict) and cases.is_utc(public.get("cutoff_at"))):
            raise cases.CaseError("public file has no valid cutoff_at", "E-LEAK")
        cutoff = cases.parse_utc(public["cutoff_at"])
        excerpts = [e for e in public.get("excerpts") or [] if isinstance(e, dict)]
        sources = [("public file", "\n".join(_strings(public)))]
        for ex in excerpts:
            sources.append(
                (f"excerpt {ex.get('id')}", _read(Path(str(ex.get("text_file")))))
            )
        later = read_later_text(study, case_id, key) if key["later_reversed"] else None
    except (cases.CaseError, OSError) as exc:
        return [("FAIL", 0, f"cannot load the bundle: {exc}")]

    def fail(n: int, text: str) -> None:
        out.append(("FAIL", n, text))

    owner = cases.typed_words(key)  # a clicked answer's label is option text: not searched
    owner_grams = six_grams(owner)
    _check_short_answer(out, public, sources, owner)
    for label, text in sources:
        if has_char_run(owner, text):  # 1
            fail(1, f"{label} holds a 25-character run of the owner's words")
        later_count = _times_after(text, cutoff)  # 2
        if later_count:
            fail(2, f"{label} holds {later_count} timestamp(s) later than cutoff_at")
        if owner_grams & six_grams(text):  # 5
            fail(5, f"{label} holds a 6-word sequence of the owner's words")

    # 3: snapshot commit later than cutoff_at.
    shas = {
        s for ex in excerpts for s in _SHA_REF_RE.findall(str(ex.get("origin_ref", "")))
    }
    if build is None and shas:
        fail(3, "snapshot commit cannot be checked: no build record")
    if build is not None:
        snap_at = build.get("snapshot_at")
        if cases.is_utc(snap_at):
            if cases.parse_utc(snap_at) > cutoff:
                fail(3, "the snapshot commit is later than cutoff_at")
        elif shas:
            fail(3, "the build record has no valid snapshot_at")
        recorded = str(build.get("snapshot_commit") or "")
        for sha in sorted(shas):
            if not recorded.startswith(sha):
                fail(3, f"commit {sha[:12]} is not the recorded snapshot commit")

    # 4: judgment words near an option id (flag for manual review, never a failure).
    pieces = [*_strings(public), *(t for label, t in sources if label != "public file")]
    near = sum(
        bool(_OPTION_ID_RE.search(p[max(0, m.start() - NEAR) : m.end() + NEAR]))
        for p in pieces
        for m in _JUDGMENT_RE.finditer(p)
    )
    if near:
        out.append(
            (
                "FLAG",
                4,
                f"{near} place(s) with a ruling pattern within {NEAR} characters of an option id",
            )
        )

    # 6: an issue or pull request number above the pre-cutoff bound.
    bound = [
        int(n)
        for ex in excerpts
        if ex.get("kind") in ("issue", "comment")
        for n in _NUMBER_RE.findall(str(ex.get("origin_ref", "")))
    ]
    for extra in (max_number, (build or {}).get("max_issue_number")):
        if isinstance(extra, int) and not isinstance(extra, bool):
            bound.append(extra)
    seen = sorted({int(n) for _, t in sources for n in _NUMBER_RE.findall(t)})
    if seen and not bound:
        fail(
            6,
            "numbers are cited but no pre-cutoff number bound exists (pass --max-number)",
        )
    elif seen and seen[-1] > max(bound):
        high = [n for n in seen if n > max(bound)]
        fail(6, f"number(s) {high} are higher than the pre-cutoff maximum {max(bound)}")

    # 7: words of the later_reversed evidence.
    if key["later_reversed"]:
        if later is None:
            fail(7, "later_reversed is set but its evidence cannot be read")
        else:
            evidence = six_grams(later)
            for label, text in sources:
                if evidence & six_grams(text):
                    fail(
                        7,
                        f"{label} holds a 6-word sequence of the later_reversed evidence",
                    )
    return sorted(out, key=lambda f: f[1])


def _parser(name: str) -> argparse.ArgumentParser:
    return argparse.ArgumentParser(
        prog=f"superclaude review decide eval {name}", allow_abbrev=False
    )


def _study_arg(
    parser: argparse.ArgumentParser, args: list[str]
) -> tuple[argparse.Namespace, Path]:
    ns = parser.parse_args(args)
    study = Path(ns.study)
    assert_private_root(study)
    if not study.is_dir():
        parser.error(f"--study is not a folder: {study}")
    return ns, study


def _coded(fn: Any) -> Any:
    """One coded line for a command timeout or an unreadable file."""

    def wrapper(args: list[str]) -> None:
        try:
            fn(args)
        except _proc.Timeout as exc:
            _die("E-TIMEOUT", str(exc))
        except cases.CaseError as exc:
            _die(exc.code, str(exc))
        except (OSError, UnicodeDecodeError) as exc:
            _die("E-FILE", str(exc))

    wrapper.__name__, wrapper.__doc__ = fn.__name__, fn.__doc__
    return wrapper


@_coded
def leak_check_main(args: list[str]) -> None:
    """`leak-check --study <dir> [--case cNN]... [--max-number N]`; exit 0, 1 or 2."""
    parser = _parser("leak-check")
    parser.add_argument("--study", required=True)
    parser.add_argument("--case", action="append")
    parser.add_argument("--max-number", type=int)
    ns, study = _study_arg(parser, args)
    ids = ns.case or sorted(
        p.name[: -len(".public.json")]
        for p in (study / CASES_DIRNAME).glob("*.public.json")
    )
    if not ids or not all(_CASE_ID_RE.fullmatch(i) for i in ids):
        _die("E-NOTHING-CHECKED", "no case files to check (or a case id is not cNN)")
    failed = 0
    for case_id in ids:
        findings = check_case(study, case_id, max_number=ns.max_number)
        failed += any(f[0] == "FAIL" for f in findings)
        for level, n, detail in findings:
            print(f"{level} {case_id} check {n}: {detail}")
        if not findings:
            print(f"OK {case_id}")
    print(f"leak-check: {len(ids)} case(s), {failed} failing")
    if failed:
        _die("E-LEAK", f"{failed} case(s) failed the leak check")
    sys.exit(0)


# ---------------------------------------------------------------- audit


def prompt_files(study: Path) -> list[Path]:
    return sorted({p for g in PROMPT_GLOBS for p in study.glob(g) if p.is_file()})


def audit_study(study: Path) -> tuple[list[tuple[str, str]], list[str], int]:
    """(hits as (case id, prompt path), case ids with too few words to audit, files searched).

    Key opener (supervisor only). Raises `E-NOTHING-AUDITED` when there is no key or no
    prompt, so an audit that searched nothing never passes.
    """
    keys = load_study_keys(study)
    files = prompt_files(study)
    if not keys or not files:
        raise cases.CaseError(
            "no keys or no arm and judge prompts to audit", "E-NOTHING-AUDITED"
        )
    quotes = {cid: six_grams(cases.typed_words(k)) for cid, k in keys.items()}
    short = sorted(cid for cid, g in quotes.items() if not g)
    hits: list[tuple[str, str]] = []
    for path in files:
        try:
            grams = six_grams(searchable(path.read_text(encoding="utf-8")))
        except (OSError, UnicodeDecodeError) as exc:
            raise cases.CaseError(
                f"cannot read {path}: {exc.__class__.__name__}", "E-AUDIT-UNREADABLE"
            ) from exc
        hits += [
            (cid, str(path.relative_to(study)))
            for cid, q in quotes.items()
            if q & grams
        ]
    return hits, short, len(files)


@_coded
def audit_main(args: list[str]) -> None:
    """`audit --study <dir>`: exit 1 (`E-AUDIT-HIT`) on one hit, 0 on none, 2 on usage.

    cli.py routes `audit` here (requirements FR-A-028 h; the leak tools own it).
    """
    parser = _parser("audit")
    parser.add_argument("--study", required=True)
    _, study = _study_arg(parser, args)
    try:
        hits, short, searched = audit_study(study)
    except cases.CaseError as exc:
        _die(exc.code, str(exc))
    for cid in short:
        print(
            f"NOTE {cid}: owner words are shorter than {SEQ_LEN} words, so they cannot be audited"
        )
    for cid, rel in hits:
        print(f"HIT {cid}: a {SEQ_LEN}-word sequence of the owner's words is in {rel}")
    print(f"audit: {searched} prompt file(s) searched, {len(hits)} hit(s)")
    if hits:
        _die("E-AUDIT-HIT", f"{len(hits)} hit(s); scoring is blocked")
    sys.exit(0)


# ---------------------------------------------------------------- leak-guard


def _git(repo: Path, *args: str) -> str:
    try:
        result = _proc.run_readonly(["git", *args], cwd=str(repo))
    except (OSError, UnicodeDecodeError) as exc:
        raise cases.CaseError(
            f"git {args[0]} could not run: {exc.__class__.__name__}", "E-GIT"
        ) from exc
    if result.returncode != 0:
        raise cases.CaseError(
            f"git {args[0]} failed: {result.stderr.strip()[:200]}", "E-GIT"
        )
    return result.stdout


def _json_unescape(text: str) -> str:
    """Decode JSON string escapes (`\\uXXXX` with surrogate pairs, `\\"`, `\\\\`, `\\/`, `\\b`,
    `\\f`, `\\n`, `\\r`, `\\t`) in free text. A malformed or lone-surrogate escape stays as it
    is, so a decoding problem never stops the guard. One left-to-right pass, so `\\\\u2014`
    (an escaped backslash, then the letters u2014) is not read as an em dash."""

    def one(m: re.Match[str]) -> str:
        high, low, single, simple = m.groups()
        if high:
            return chr(0x10000 + ((int(high, 16) - 0xD800) << 10) + (int(low, 16) - 0xDC00))
        if single:
            code = int(single, 16)
            return m[0] if 0xD800 <= code <= 0xDFFF else chr(code)
        return _JSON_SIMPLE[simple]

    return _JSON_ESCAPE_RE.sub(one, text)


def _file_grams(path: Path) -> set[tuple[str, ...]]:
    """6-word sequences of a private file; for JSON, of each decoded string on its own."""
    raw = _read(path)
    if path.suffix != ".json":
        return six_grams(raw)
    try:
        obj = json.loads(raw)
    except ValueError:
        return six_grams(raw)
    return set().union(*(six_grams(s) for s in _strings(obj)))


def _private_sources(root: Path, prefix: str) -> dict[str, set[tuple[str, ...]]]:
    """Grams of what one study-shaped root (a study or `dev/`) holds: its excerpts, key
    quotes, and the excerpts and keys of its dropped cases (`dropped/<id>/...`, if present).

    The study's own keys are loaded and validated as before. Keys under `dev/` and
    `dropped/` are read as plain files, so an odd case id there cannot stop the guard."""
    out: dict[str, set[tuple[str, ...]]] = {
        f"excerpt {prefix}{p.relative_to(root)}": six_grams(_read(p))
        for p in sorted((root / EXCERPTS_DIRNAME).glob("**/*.txt"))
    }
    if prefix:
        for p in sorted((root / cases.KEYS_DIRNAME).glob("*.key.json")):
            out[f"key quote {prefix}{p.name}"] = _file_grams(p)
    else:
        for cid, key in load_study_keys(root).items():
            out[f"key quote {cid}"] = six_grams(key["owner_words"])
    for sub in (EXCERPTS_DIRNAME, cases.KEYS_DIRNAME):
        for p in sorted((root / DROPPED_DIRNAME).glob(f"*/{sub}/**/*")):
            if p.is_file():
                out[f"dropped {prefix}{p.relative_to(root)}"] = _file_grams(p)
    return out


def _case_folder(top: Path, study: Path, root: Path) -> Path | None:
    """The folder beside the private root that the study's `study.json` names as `case_dir`
    (the rule of `freeze.case_root_of`, which this module cannot import), or None."""
    studies = Path("decide-eval") / "studies" / root.name / "study.json"
    for path in (top / ".dev" / studies, top / studies, study / "study.json"):
        if not path.is_file():
            continue
        try:
            cfg = json.loads(_read(path))
        except ValueError as exc:
            raise cases.CaseError("study.json is not JSON", "E-LEAK") from exc
        name = cfg.get("case_dir") if isinstance(cfg, dict) else None
        if name is None:
            return None
        if not (isinstance(name, str) and re.fullmatch(r"[A-Za-z0-9_-]+", name)):
            raise cases.CaseError(
                "study.json: case_dir must be a plain folder name", "E-LEAK"
            )
        return root.parent / name
    return None


def guard_staged(study: Path, repo: Path) -> tuple[list[str], int, int]:
    """(hit labels, staged file count, private sources scanned) for the staged diff of `repo`.

    The private root is the study folder plus the `dev/` and `probes/` folders beside it
    (the data root holds `<study>/`, `dev/`, `probes/`). Key opener (supervisor only). Raises
    `E-NOTHING-STAGED` for an empty staged diff and `E-NOTHING-AUDITED` when nothing holds an
    excerpt, probe text or key quote to look for.
    """
    names = [
        n for n in _git(repo, "diff", "--cached", "--name-only", "-z").split("\0") if n
    ]
    diff = _git(repo, "diff", "--cached", "--no-color", "--no-ext-diff", "--text")
    if not names and not diff.strip():
        raise cases.CaseError(
            "nothing is staged, so nothing was checked", "E-NOTHING-STAGED"
        )
    hits: list[str] = []
    top = _git(repo, "rev-parse", "--show-toplevel").strip()
    root = os.path.realpath(study)
    base = Path(root).parent
    dev = base / "dev"
    # `probes/` and any `probes-<study>/` folder a study names with `probes_dir`
    probe_dirs = [p for p in sorted(base.glob("probes*")) if p.is_dir()]
    roots = [root, os.path.realpath(dev), *(os.path.realpath(p) for p in probe_dirs)]
    case_dir = _case_folder(Path(top), study, Path(root))
    if case_dir and os.path.realpath(case_dir) not in roots:
        roots.append(os.path.realpath(case_dir))
    else:
        case_dir = None
    for rel in names:  # where the file IS, never what the diff says
        where = os.path.realpath(os.path.join(top, rel))
        if any(where == r or where.startswith(r + os.sep) for r in roots):
            hits.append(f"staged file under the private root: {rel}")
    private = _private_sources(study, "")
    if os.path.realpath(dev) != root:
        private.update(_private_sources(dev, "dev/"))
    if case_dir:
        private.update(_private_sources(case_dir, f"{case_dir.name}/"))
    for folder in probe_dirs:
        for p in sorted(folder.glob("**/*.json")):
            private[f"probe {folder.name}/{p.relative_to(folder)}"] = _file_grams(p)
    private = {label: g for label, g in private.items() if g}
    if not private:
        raise cases.CaseError(
            "no excerpt, probe text or key quote of 6 words or more to look for",
            "E-NOTHING-AUDITED",
        )
    decoded = _json_unescape(diff)
    staged = set().union(
        *(six_grams(t) for t in (diff, _ESCAPE_RE.sub(" ", diff), decoded, _ESCAPE_RE.sub(" ", decoded)))
    )
    hits += [
        f"staged text holds a {SEQ_LEN}-word sequence of {label}"
        for label, g in private.items()
        if g & staged
    ]
    return hits, len(names), len(private)


@_coded
def leak_guard_main(args: list[str]) -> None:
    """`leak-guard --study <dir> [--repo <dir>]`: exit 1 with `E-PRIVATE-STAGED` on a hit,
    `E-NOTHING-STAGED` when nothing is staged, 0 when clean, 2 on usage."""
    parser = _parser("leak-guard")
    parser.add_argument("--study", required=True)
    parser.add_argument("--repo", default=".")
    ns, study = _study_arg(parser, args)
    try:
        hits, staged, scanned = guard_staged(study, Path(ns.repo))
    except cases.CaseError as exc:
        _die(exc.code, str(exc))
    for hit in hits:
        print(f"HIT {hit}")
    print(
        f"leak-guard: {staged} staged file(s), {scanned} private source(s), {len(hits)} hit(s)"
    )
    if hits:
        _die("E-PRIVATE-STAGED", f"{len(hits)} hit(s); unstage them before committing")
    sys.exit(0)
