"""A study folder: `study.json`, the cases and answer keys, and the freeze over them.

Every command that reads or writes a folder a person named goes through `checked_folder` and
`cases.no_link`, so a link or a folder others can change is refused before any call or write.
Validation and the freeze comparison return their problems as lines, so that one problem never
hides another; `load`, `freeze` and `require_frozen` raise them for the commands that must stop.
"""

from __future__ import annotations

import json
import re
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import click

from superclaude.cli.review import panel
from superclaude.cli.review.caller_eval import cases
from superclaude.cli.review.decide.eval import evidence, runner_env

SCHEMA = "combo-eval-study/1"
FREEZE_SCHEMA = "combo-eval-freeze/1"
MODEL_ID = re.compile(r"[A-Za-z0-9._\[\]-]+")
NAME = re.compile(r"[A-Za-z0-9-]+")
KINDS = ("spec", "tasklist")
EFFORTS = ("low", "medium", "high", "xhigh", "max")
CASE_CAP = 60_000  # bytes of one case's input files together
REVIEW = Path(__file__).resolve().parents[1]
# The code files beside `combo_eval/` that decide a call or a figure, relative to `review/`.
SHARED_CODE = (
    "combo_eval_cmd.py",
    "caller_eval/score.py",
    "caller_eval/run.py",
    "caller_eval/judge-prompt.md",
    "caller_eval/pass-rules.md",
    "decide/eval/stats.py",
    "decide/eval/evidence.py",
    "decide/eval/runner_env.py",
    "decide/eval/proxy.py",
    "grader_eval/validity.py",
    "findings.py",
)


# ---------------------------------------------------------------- paths


def checked_folder(folder: Path) -> Path:
    """A folder a person named: refused when it is a link or others can change it."""
    if folder.is_symlink():
        raise click.ClickException(f"{folder}: a symlink is refused")
    cases.private_folder(folder)
    return folder


def checked_out(path: Path) -> Path:
    """An output file a person named, checked as `checked_folder` checks a folder."""
    if path.is_symlink():
        raise click.ClickException(f"{path}: a symlink is refused")
    if path.is_dir():
        raise click.ClickException(f"{path} is a folder; name a file")
    # the folder that will hold it; `private_folder` on a missing file could make a folder there
    cases.private_folder(path.parent, contents=False)
    if path.exists():
        cases.private_folder(path, contents=False)
    return path


def write_text(root: Path, path: Path, text: str) -> None:
    """One whole file below `root`, refused through a link, replaced in one step."""
    cases.no_link(root, path)
    runner_env.atomic_write(path, text)


def dumps(data: object) -> str:
    return json.dumps(data, indent=1, sort_keys=True, ensure_ascii=False) + "\n"


def _attempt(problems: list[str], fn: Callable, *args):
    """What `fn` returns, or None with its refusal added to `problems`."""
    try:
        return fn(*args)
    except click.ClickException as exc:
        problems.append(exc.message)
    except (OSError, ValueError) as exc:
        problems.append(str(exc))
    return None


def read_json(root: Path, path: Path) -> object:
    cases.no_link(root, path)
    try:
        return json.loads(path.read_bytes())
    except OSError as exc:
        raise click.ClickException(f"cannot read {path}: {exc}") from exc
    except ValueError as exc:
        raise click.ClickException(f"{path} is not valid JSON: {exc}") from exc


def read_object(root: Path, path: Path) -> dict:
    data = read_json(root, path)
    if not isinstance(data, dict):
        raise click.ClickException(f"{path} is not a JSON object")
    return data


# ---------------------------------------------------------------- loading


@dataclass
class Case:
    id: str
    kind: str
    author: str
    files: dict[str, str]  # input file name (relative to input/) -> text
    key: list[dict]


@dataclass
class Study:
    root: Path
    data: dict
    arms: dict[str, list[str]]  # arm id -> seat models, in file order
    families: dict[str, str]
    cases: dict[str, Case]  # defect cases first, then clean ones

    @property
    def baselines(self) -> list[str]:
        return self.data["baselines"]

    @property
    def primary(self) -> str:
        return self.data["primary"]

    @property
    def repeats(self) -> int:
        return self.data["repeats"]

    @property
    def effort(self) -> str:
        return self.data["effort"]

    @property
    def judge(self) -> str:
        return self.data["judge"]

    @property
    def second_judges(self) -> list[str]:
        return self.data["second_judges"]

    @property
    def defect_cases(self) -> list[str]:
        return self.data["cases"]

    @property
    def clean_cases(self) -> list[str]:
        return self.data["clean"]

    def seats(self) -> dict[str, int]:
        """Every seat model with as many seat numbers as the arm that seats it most often."""
        found: dict[str, int] = {}
        for seats in self.arms.values():
            for model in seats:
                found[model] = max(found.get(model, 0), seats.count(model))
        return found

    def models(self) -> list[str]:
        """Every seat, judge and second-judge model once."""
        return list(dict.fromkeys([*self.seats(), self.judge, *self.second_judges]))


def pilot_cases(study: Study) -> list[str]:
    """The first defect case of each kind (`S1` and `T1`)."""
    first: dict[str, str] = {}
    for cid in study.defect_cases:
        first.setdefault(study.cases[cid].kind, cid)
    return list(first.values())


def planned(study: Study, pilot: int | None = None) -> list[tuple]:
    """Every (case, model, seat, repeat) the study, or one pilot round, calls for."""
    wanted = pilot_cases(study) if pilot else list(study.cases)
    reps = [1] if pilot else range(1, study.repeats + 1)
    return [
        (cid, model, seat, rep)
        for cid in wanted
        for rep in reps
        for model, count in study.seats().items()
        for seat in range(1, count + 1)
    ]


def _field(problems: list[str], field: str, why: str) -> None:
    problems.append(f"study.json: {field}: {why}")


def _is_model(value: object) -> bool:
    return isinstance(value, str) and bool(MODEL_ID.fullmatch(value))


def _is_name(value: object) -> bool:
    return isinstance(value, str) and bool(NAME.fullmatch(value))


def _list(problems: list[str], data: dict, field: str) -> list:
    value = data.get(field)
    if isinstance(value, list):
        return value
    _field(problems, field, "not a list")
    return []


def _families(problems: list[str], data: dict) -> dict[str, str] | None:
    """Model -> family from the tier file and the study, or None when no tier file reads."""
    tiers = _attempt(problems, panel.load_tiers)
    families = dict(tiers.get("classes", {})) if tiers else {}
    extra = data.get("families", {})
    if not isinstance(extra, dict):
        _field(problems, "families", "not an object")
        extra = {}
    for model, family in extra.items():
        if not _is_model(model):
            _field(problems, "families", f"not a model id: {model!r}")
        elif not _is_name(family):
            _field(problems, f"families.{model}", f"not a family name: {family!r}")
        else:
            families[model] = family
    return families if tiers else None


def _arms(problems: list[str], data: dict) -> dict[str, list[str]]:
    arms: dict[str, list[str]] = {}
    listed = _list(problems, data, "arms")
    for arm in listed:
        if not isinstance(arm, dict):
            _field(problems, "arms", "not an object")
            continue
        aid = arm.get("id")
        if not _is_name(aid):
            _field(
                problems, "arms.id", f"not an id of letters, digits and `-`: {aid!r}"
            )
            continue
        if aid in arms:
            _field(problems, "arms.id", f"{aid} is used twice")
            continue
        seats = arm.get("seats")
        if not isinstance(seats, list) or not seats:
            _field(problems, f"arms.{aid}.seats", "not a list of models")
            seats = []
        for model in seats:
            if not _is_model(model):
                _field(problems, f"arms.{aid}.seats", f"not a model id: {model!r}")
        arms[aid] = [m for m in seats if _is_model(m)]
        for model in sorted(set(arms[aid])):
            count = arms[aid].count(model)
            if count > 2 or (count > 1 and not panel._may_repeat(model)):
                _field(
                    problems,
                    f"arms.{aid}.seats",
                    f"{model} is seated {count} times, which the seating rule does not allow",
                )
    if not listed:
        _field(problems, "arms", "empty")
    return arms


def _settings(problems: list[str], data: dict, arms: dict) -> list[str]:
    """Check the single fields; returns every model id that needs a family."""
    primary = data.get("primary")
    if not isinstance(primary, str) or primary not in arms:
        _field(problems, "primary", f"no arm has the id {primary!r}")
    baselines = _list(problems, data, "baselines")
    if not baselines:
        _field(problems, "baselines", "empty")
    for base in baselines:
        if not isinstance(base, str) or base not in arms:
            _field(problems, "baselines", f"no arm has the id {base!r}")
    if any(baselines.count(base) > 1 for base in baselines):
        _field(problems, "baselines", "an arm is named twice")
    judge = data.get("judge")
    if not _is_model(judge):
        _field(problems, "judge", f"not a model id: {judge!r}")
    seconds = _list(problems, data, "second_judges")
    if not seconds:
        _field(problems, "second_judges", "empty")
    for model in seconds:
        if not _is_model(model):
            _field(problems, "second_judges", f"not a model id: {model!r}")
    if data.get("effort") not in EFFORTS:
        _field(problems, "effort", f"not one of {', '.join(EFFORTS)}")
    repeats = data.get("repeats")
    if not isinstance(repeats, int) or isinstance(repeats, bool) or repeats < 1:
        _field(problems, "repeats", "not a positive whole number")
    return [m for m in [judge, *seconds] if _is_model(m)]


def _case_ids(problems: list[str], data: dict) -> dict[str, bool]:
    """Case id -> True for a clean case."""
    found: dict[str, bool] = {}
    for field in ("cases", "clean"):
        for cid in _list(problems, data, field):
            if not _is_name(cid):
                _field(
                    problems, field, f"not an id of letters, digits and `-`: {cid!r}"
                )
            elif cid in found:
                _field(problems, field, f"{cid} is named twice")
            else:
                found[cid] = field == "clean"
    if data.get("cases") == []:
        _field(problems, "cases", "empty")
    return found


def _input_files(problems: list[str], root: Path, cid: str) -> dict[str, str]:
    inputs = root / "cases" / cid / "input"
    if _attempt(problems, cases.no_link, root, inputs) is None:
        return {}
    files: dict[str, str] = {}
    size = 0
    # caches are no input: the freeze leaves them out too
    for path in sorted(p for p in inputs.rglob("*") if p.is_file()):
        if "__pycache__" in path.parts:
            continue
        if _attempt(problems, cases.no_link, root, path) is None:
            continue
        data = _attempt(problems, path.read_bytes)
        if data is None:
            continue
        size += len(data)
        name = path.relative_to(inputs).as_posix()
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            problems.append(f"case {cid}: input: {name} is not text")
            continue
        if runner_env.redact(text) != text:
            problems.append(
                f"case {cid}: input: {name} holds text the redaction would change"
            )
        files[name] = text
    if not files:
        problems.append(f"case {cid}: input: no file")
    if size > CASE_CAP:
        problems.append(f"case {cid}: input: {size} bytes, over {CASE_CAP} together")
    return files


def _key(
    problems: list[str], root: Path, cid: str, clean: bool, files: dict[str, str]
) -> list[dict]:
    path = root / "keys" / f"{cid}.json"
    data = _attempt(problems, read_object, root, path)
    if data is None:
        return []
    items = data.get("items")
    if not isinstance(items, list):
        problems.append(f"keys/{cid}.json: items: not a list")
        return []
    seen: set[str] = set()
    for item in items:
        if not (
            isinstance(item, dict)
            and isinstance(item.get("id"), str)
            and isinstance(item.get("blocking"), bool)
            and isinstance(item.get("text"), str)
            and isinstance(item.get("quote"), str)
            and item["id"] not in seen
            and item["text"].strip()
            and item["quote"].strip()
        ):
            problems.append(
                f"keys/{cid}.json: items: an item needs a new id, blocking, text and quote"
            )
            continue
        seen.add(item["id"])
        where = f"keys/{cid}.json"
        if not any(item["quote"] in text for text in files.values()):
            problems.append(f"{where}: quote of {item['id']}: found in no input file")
        if any(item["text"] in text for text in files.values()):
            problems.append(f"{where}: text of {item['id']}: found in an input file")
        if runner_env.redact(item["text"]) != item["text"]:
            problems.append(
                f"{where}: text of {item['id']}: holds text the redaction would change"
            )
    if clean and items:
        problems.append(f"keys/{cid}.json: items: a clean case holds none")
    if not clean and not items:
        problems.append(f"keys/{cid}.json: items: a defect case holds some")
    return items


def _case(problems: list[str], root: Path, cid: str, clean: bool) -> Case:
    meta = _attempt(problems, read_object, root, root / "cases" / cid / "case.json")
    kind = author = ""
    if meta is not None:
        kind, author = meta.get("kind"), meta.get("author")
        if kind not in KINDS:
            problems.append(f"case {cid}: kind: not one of {', '.join(KINDS)}")
        if not isinstance(author, str) or not author.strip():
            problems.append(f"case {cid}: author: empty")
            author = ""
    files = _input_files(problems, root, cid)
    key = _key(problems, root, cid, clean, files)
    return Case(cid, kind, author.strip(), files, key)


def validate(root: Path) -> tuple[Study | None, list[str]]:
    """The study, or every problem with it; raises nothing about the study's content."""
    problems: list[str] = []
    for path in sorted(root.rglob("*")):
        if path.is_symlink():
            _attempt(problems, cases.no_link, root, path)
    data = _attempt(problems, read_object, root, root / "study.json")
    if data is None:
        return None, problems
    if data.get("schema") != SCHEMA:
        _field(problems, "schema", f"not {SCHEMA}")
    families = _families(problems, data)
    arms = _arms(problems, data)
    models = _settings(problems, data, arms)
    seated = list(dict.fromkeys(m for seats in arms.values() for m in seats))
    if families is not None:
        for model in dict.fromkeys([*seated, *models]):
            if model not in families:
                _field(problems, "families", f"{model} is of no known family")
    found = {
        cid: _case(problems, root, cid, clean)
        for cid, clean in _case_ids(problems, data).items()
    }
    for case in found.values():
        if any(evidence.same_model(model, case.author) for model in seated):
            problems.append(f"case {case.id}: author: {case.author} is a seat model")
    if problems:
        return None, problems
    return Study(root, data, arms, families, found), problems


def load(root: Path) -> Study:
    """The study, or a refusal that names every field and file at fault."""
    checked_folder(root)
    study, problems = validate(root)
    if study is None:
        raise click.ClickException("\n".join(problems))
    return study


# ---------------------------------------------------------------- freeze


def tier_file() -> Path:
    """The tier file `load` reads families from."""
    return panel.find_path("tiers") or REVIEW / "data/review-tiers.default.json"


def frozen_files(root: Path) -> dict[str, Path]:
    """Name -> path of every file the freeze hashes; never a cache or a result."""
    found = {f"study/{name}": root / name for name in ("study.json", "preflight.json")}
    for folder in ("cases", "keys"):
        if (root / folder).is_symlink():
            continue
        for path in sorted((root / folder).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                found[f"study/{path.relative_to(root).as_posix()}"] = path
    package = sorted((REVIEW / "combo_eval").iterdir())
    for path in [p for p in package if p.suffix in (".py", ".md")]:
        found[f"code/combo_eval/{path.name}"] = path
    for name in SHARED_CODE:
        found[f"code/{name}"] = REVIEW / name
    found["code/tiers"] = tier_file()
    return found


def _digest(root: Path, name: str, path: Path) -> str:
    if name.startswith("study/"):
        cases.no_link(root, path)
    return cases.sha(path.read_bytes())


def _hashes(root: Path) -> tuple[dict[str, str], list[str]]:
    """(name -> sha256 of every frozen file that is there, one line per file that cannot be read)."""
    found, problems = {}, []
    for name, path in frozen_files(root).items():
        if not path.exists() and not path.is_symlink():
            continue
        digest = _attempt(problems, _digest, root, name, path)
        found[name] = digest or "unreadable"
    return found, [f"unreadable: {line}" for line in problems]


def read_preflight(root: Path) -> dict[str, dict]:
    """`preflight.json`, model id -> record."""
    data = read_object(root, root / "preflight.json")
    models = data.get("models")
    if not isinstance(models, dict) or not all(
        isinstance(r, dict) for r in models.values()
    ):
        raise click.ClickException(
            f"{root / 'preflight.json'} holds no `models` object of records"
        )
    return models


def _record(root: Path) -> tuple[dict | None, str | None]:
    """(the hashes `freeze.json` lists, or None) and what is wrong with that record, if anything."""
    path = root / "freeze.json"
    if not path.exists() and not path.is_symlink():
        return None, "missing: freeze.json"
    problems: list[str] = []
    data = _attempt(problems, read_object, root, path)
    if data is None:
        return None, f"{path} is not a freeze record: {problems[0]}"
    files = data.get("files")
    if not isinstance(files, dict):
        return None, f"{path} is not a freeze record: it lists no files"
    if data.get("schema") != FREEZE_SCHEMA or data.get("hash") != cases.sha(
        dumps(files).encode("utf-8")
    ):
        return files, f"{path} is not a freeze record: its schema or hash is wrong"
    return files, None


def changed_files(root: Path) -> list[str]:
    """What keeps the study from matching its freeze, one line each; empty when nothing does."""
    frozen, damage = _record(root)
    now, problems = _hashes(root)
    lines = [damage] if damage else []
    if not (root / "preflight.json").is_file():
        lines.append("missing: preflight.json")
    lines += problems
    if frozen is None:
        if damage != "missing: freeze.json":
            lines.append(
                "changed and added files cannot be listed without a freeze record"
            )
        return lines
    lines += sorted(
        [f"changed: {n}" for n in frozen.keys() & now.keys() if frozen[n] != now[n]]
        + [f"missing: {n}" for n in frozen.keys() - now.keys()]
        + [f"added: {n}" for n in now.keys() - frozen.keys()]
    )
    return lines


def check(root: Path) -> list[str]:
    """Every problem at once: what validation refuses, a missing or damaged freeze or preflight
    record and every file difference."""
    # an unsafe folder stops here, before anything below it is read
    checked_folder(root)
    _, problems = validate(root)
    if (root / "preflight.json").is_file():
        _attempt(problems, read_preflight, root)
    return list(dict.fromkeys([*problems, *changed_files(root)]))


def freeze(root: Path) -> Path:
    study = load(root)
    target = cases.no_link(root, root / "freeze.json")
    if not (root / "preflight.json").is_file():
        raise click.ClickException(
            f"{root / 'preflight.json'} is missing: run `preflight` first"
        )
    records = read_preflight(root)
    for model in study.models():
        record = records.get(model)
        if record is None:
            raise click.ClickException(
                f"{model} is not in preflight.json: nothing is frozen"
            )
        if record.get("removed"):
            raise click.ClickException(
                f"{model} is marked removed in preflight.json: nothing is frozen"
            )
    files, problems = _hashes(root)
    missing = [n for n in frozen_files(root) if n not in files]
    if problems or missing:
        raise click.ClickException(
            "\n".join([*problems, *(f"missing: {n}" for n in missing)])
        )
    body = {
        "schema": FREEZE_SCHEMA,
        "hash": cases.sha(dumps(files).encode("utf-8")),
        "files": files,
    }
    write_text(root, target, dumps(body))
    return target


def read_freeze(root: Path) -> dict:
    """The freeze record of a study, refused when it is missing or damaged."""
    _, damage = _record(root)
    if damage:
        raise click.ClickException(damage)
    return read_object(root, root / "freeze.json")


def require_frozen(root: Path) -> str:
    """The freeze hash of a study whose files are all as frozen."""
    if not (root / "freeze.json").is_file():
        raise click.ClickException("nothing is frozen: run `freeze` first")
    problems = changed_files(root)
    if problems:
        raise click.ClickException(
            "the study differs from its freeze:\n" + "\n".join(problems)
        )
    return read_freeze(root)["hash"]
