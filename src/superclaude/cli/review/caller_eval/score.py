"""Score caller_eval runs with a frozen judge: recall, precision, false pass and reliability.

Every judge call is one headless call without tools, through its own proxy, in an empty private home.
Its reply is saved, so the figures can be rebuilt with no model call.
"""

from __future__ import annotations

import json
import math
import random
import re
import shutil
import statistics
import tempfile
from collections.abc import Callable
from pathlib import Path

import click

from superclaude.cli.review import panel
from superclaude.cli.review.caller_eval import cases
from superclaude.cli.review.caller_eval import run as runs
from superclaude.cli.review.decide.eval import evidence, runner_env, stats
from superclaude.cli.review.findings import parse_block
from superclaude.cli.review.grader_eval.validity import SERVED_SYNONYMS

HERE = Path(__file__).parent
MEASURES = ("blocking_recall", "all_defect_recall", "precision", "false_pass")
COSTS = ("tokens", "usd", "seconds")
GRADES = ("real", "not real", "unsure", "setup")
CODE_PATH = re.compile(
    r"(?<![\w./-])[\w./-]+\.(?:py|md|json|ya?ml|toml|sh|js|ts|txt|cfg|ini|sql|go|rs)(?![\w-])"
)
# shortcut: one cited file is cut at this size; raise it if a judge answers unsure for that reason
FILE_CAP = 60_000
JUDGE_TURNS = 3
RUN_FOLDER = re.compile(r"caller-eval-[a-z0-9_]{8}")
JUDGE_TIMEOUT_S = 900


def _fail(name: str, text: str) -> click.ClickException:
    return click.ClickException(f"{name}: {text}")


# ---------------------------------------------------------------- the judge call


def call_judge(model: str, text: str, deps: runs.Deps) -> tuple[str, list[str]]:
    """(reply text, served model ids) of one call with no tools."""
    environ = deps.environ
    settings = runner_env.settings_file(environ)
    upstream = runner_env.resolve_upstream(None, environ, settings)
    if not upstream:
        raise click.ClickException("no gateway upstream is configured")
    runs.refuse_short(environ, runner_env.gateway_credentials(environ, settings))
    scratch = Path(deps.mkdtemp()).resolve()
    logs = Path(tempfile.mkdtemp(prefix="caller-eval-judge-"))
    try:
        (scratch / "home/.claude").mkdir(parents=True, exist_ok=True)
        env = runner_env.build_call_env(
            scratch,
            upstream,
            model,
            runner_env.gateway_credentials(environ, settings),
        )
        env["GW_PROXY_LOGFILE"] = str(logs / "proxy.log")
        code, _ = runs._launch(
            scratch,
            logs,
            env,
            text,
            upstream,
            deps,
            model=model,
            max_turns=JUDGE_TURNS,
            timeout=JUDGE_TIMEOUT_S,
            extra=("--tools", "", "--strict-mcp-config"),
        )
        reply = None
        try:
            for line in (logs / "stream.jsonl").read_text("utf-8").splitlines():
                event = json.loads(line)
                if event.get("type") == "result" and not event.get("is_error"):
                    reply = event.get("result")
            log_text = (logs / "proxy.log").read_text("utf-8", errors="replace")
        except (OSError, ValueError, AttributeError):
            log_text = ""
        if code != 0 or not isinstance(reply, str):
            raise click.ClickException(f"the judge call failed: exit code {code}")
        secrets = runs.secrets_of(environ, env)
        return runner_env.redact(reply, secrets), evidence.SERVED_RE.findall(log_text)
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        shutil.rmtree(logs, ignore_errors=True)


def parse_reply(text: str) -> list[dict]:
    """The `findings` list of the one JSON object in a reply; ValueError when there is none."""
    found = json.loads(text[text.index("{") : text.rindex("}") + 1])["findings"]
    if not isinstance(found, list) or not all(
        isinstance(f, dict) and isinstance(f.get("id"), str) for f in found
    ):
        raise ValueError("findings is not a list of objects with an id")
    if len({f["id"] for f in found}) != len(found):
        raise ValueError("a finding id is used twice")
    return found


class Judge:
    """One judge model; replies come from the saved folder when one is given."""

    def __init__(
        self,
        model: str,
        out: Path,
        replies: Path | None,
        call: Callable,
        deps: runs.Deps,
    ) -> None:
        self.model, self.out, self.replies = model, out, replies
        self.call, self.deps = call, deps

    def ask(self, name: str, text: str, check: Callable[[list[dict]], None]):
        file = f"{name}.json"
        digest = cases.sha(text.encode("utf-8"))
        if self.replies:
            try:
                saved = json.loads((self.replies / file).read_text("utf-8"))
                reply, served = saved["text"], saved["served"]
                model = saved["model"]
                asked = saved["prompt_sha256"]
            except (OSError, ValueError, KeyError, TypeError) as exc:
                raise _fail(name, f"no usable saved reply: {exc}") from exc
            if model != self.model:
                raise _fail(name, f"the saved reply is from {model}, not {self.model}")
            if asked != digest:
                raise _fail(name, "the saved reply answered another prompt")
        else:
            reply, served = self.call(self.model, text, self.deps)
        cases.no_link(self.out, self.out / file).write_text(
            json.dumps(
                {
                    "model": self.model,
                    "prompt_sha256": digest,
                    "served": served,
                    "text": reply,
                },
                indent=1,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        # exactly one known pair may differ by name; the raw served name is what was saved
        known = SERVED_SYNONYMS.get(self.model)
        if not served or not all(
            evidence.same_model(s, self.model) or s == known for s in served
        ):
            raise _fail(name, f"a substituted judge answered: {served}")
        try:
            found = parse_reply(reply)
            check(found)
        except (ValueError, KeyError, TypeError) as exc:
            raise _fail(name, f"the judge reply does not parse: {exc}") from exc
        return found


# ---------------------------------------------------------------- what the judge is given


class Cited(str):
    """A structured citation's path: a file whatever its extension, not text to search."""


def _repo_path(path: str) -> str | None:
    """The repository path a citation names, or None: a full path counts only inside a run folder."""
    cited = Path(path)
    if ".." in cited.parts:
        return None
    if not cited.is_absolute():
        return cited.as_posix()
    # the base commit is unpacked at the root of the run's folder (run.Deps). It is known by its
    # own name, so a rebuild under another temporary folder builds the same prompt
    for i, part in enumerate(cited.parts):
        if RUN_FOLDER.fullmatch(part):
            return "/".join(cited.parts[i + 1 :]) or None
    return None


def cited_files(texts: list[str], inputs: set[str], repo: Path, case: dict) -> str:
    """Each cited code file as of the case's base commit, or a "not available" line.

    Only the base commit is read, never a file on disk.
    """
    paths: set[str] = set()
    for text in texts:
        found = [text] if isinstance(text, Cited) else CODE_PATH.findall(text)
        paths.update(p.removeprefix("./") for p in found)
    parts = {}
    for path in sorted(paths):
        # a structured path is any string: one with a control character names no file
        name = _repo_path(path) if path.isprintable() else None
        if name in inputs:
            continue
        body = None
        if (
            name
            and case.get("base")
            and not runs.removed(name, case.get("masked_paths", []))
        ):
            try:
                # a file only: `show` would list a folder, masked names included
                body = cases._git(repo, "cat-file", "blob", f"{case['base']}:{name}")
            except (click.ClickException, ValueError, OSError):
                body = None
        name = name or (path if path.isprintable() else repr(path))
        if body is None:
            parts[name] = f"#### {name}: not available"
        else:
            cut = " (cut short)" if len(body) > FILE_CAP else ""
            parts[name] = f"#### {name}{cut}\n\n{body[:FILE_CAP]}"
    return "\n\n".join(parts.values())


def _in_report(original: str, report: Path) -> Path:
    """The copy of one reviewer report: its path below the run's report folder is kept."""
    path = Path(original)
    parts = path.parts
    start = next((i + 1 for i, p in enumerate(parts) if RUN_FOLDER.fullmatch(p)), None)
    if start is not None:
        parts = parts[start:]
    elif path.is_absolute():
        parts = (path.name,)
    if parts[:1] == ("report",):
        parts = parts[1:]
    found = report.joinpath(*parts).resolve()
    # never a file outside the copied report
    # a missing file fails the read: another report of the same name is never taken instead
    return (
        found if found.is_relative_to(report.resolve()) else report / "outside-report"
    )


def report_findings(folder: Path, caller: str) -> tuple[list[dict] | str, list[str]]:
    """(spec-panel: every member finding of every ledger row; reflect: the report text), and the
    texts that may cite files."""
    report = folder / "report"
    if caller == "reflect":
        text = (report / "REPORT.md").read_text("utf-8")
        return text, [text]
    ledger = json.loads((report / "ledger.json").read_text("utf-8"))
    files = {
        (rnd.get("n"), r.get("reviewer_id")): _in_report(str(r.get("report")), report)
        for rnd in ledger.get("rounds", [])
        for r in rnd.get("reviewers", [])
    }
    blocks: dict[str, dict] = {}
    kept, texts = [], []
    for row in ledger.get("rows", []):
        texts += [str(row.get(k)) for k in ("location", "claim", "anchor", "refs")]
        if not row.get("members"):
            raise ValueError(f"ledger row {row.get('lid')} has no members")
        for member in row["members"]:
            name = files.get((member.get("round"), member.get("reviewer_id")))
            if name is None:
                raise ValueError(f"ledger row {row.get('lid')}: unknown reviewer")
            if name not in blocks:
                parsed = parse_block(name.read_text("utf-8"))
                blocks[name] = {f["id"]: f for f in parsed["findings"]}
            own = blocks[name].get(member.get("fid"))
            if own is None:
                raise ValueError(f"{name.name} has no finding {member.get('fid')}")
            kept.append(
                {
                    "id": f"{member['reviewer_id']}:{member['fid']}",
                    "row": str(row.get("lid")),
                    "blocking": bool(member.get("blocking")),
                    **{k: own.get(k) for k in ("claim", "anchor", "anchor2")},
                    **{k: own[k] for k in ("citations", "refs") if own.get(k)},
                    **({"location": row["location"]} if row.get("location") else {}),
                }
            )
            texts += [str(own.get(k)) for k in ("claim", "anchor", "anchor2", "refs")]
            texts += [
                Cited(c.get("path"))
                for c in own.get("citations") or []
                if isinstance(c, dict)
            ]
    if len({f["id"] for f in kept}) != len(kept):
        raise ValueError("one member finding is in the ledger twice")
    return kept, texts


def grade_run(item: dict, judge: Judge, template: str, blind: str | None) -> list[dict]:
    """The report's findings with their matches and, for unmatched blocking ones, a grade."""
    name, findings, key = item["name"], item["findings"], item["key"]
    if findings == []:
        return []
    ids = {i["id"] for i in key}

    def check(found: list[dict]) -> None:
        for f in found:
            if not isinstance(f.get("blocking"), bool):
                raise ValueError("a finding has no true or false blocking flag")
            if not set(f["matches"]) <= ids:
                raise ValueError("a match names no key defect")
        wanted = findings if isinstance(findings, list) else item.get("listed")
        if wanted is not None and {f["id"] for f in found} != {f["id"] for f in wanted}:
            raise ValueError("the finding ids are not the given ones")

    shown = findings if isinstance(findings, str) else json.dumps(findings, indent=1)
    if item.get("listed") is not None:
        shown += (
            "\n\nUse exactly these finding ids for the findings of this report:\n\n"
        )
        shown += json.dumps(item["listed"], indent=1)
    text = (
        template.replace("{{KEY}}", json.dumps(key, indent=1))
        .replace("{{FINDINGS}}", shown)
        .replace("{{REMOVED}}", item.get("removed", "nothing"))
        .replace("{{FILES}}", item["files"])
    )
    found = judge.ask(f"{name}__match", text, check)
    marked = (
        {f["id"]: f["blocking"] for f in findings} if isinstance(findings, list) else {}
    )
    for f in found:
        f["blocking"] = marked.get(f["id"], f["blocking"])
    if isinstance(findings, list):
        rows = {f["id"]: f["row"] for f in findings}
        for f in found:
            f["row"] = rows[f["id"]]
    open_ = [f for f in found if f["blocking"] and not f["matches"]]
    if blind is None or not open_:
        return found
    if isinstance(findings, list):
        asked = [f for f in findings if f["id"] in {o["id"] for o in open_}]
    else:
        asked = [{"id": o["id"], "claim": o.get("summary")} for o in open_]

    def check_grades(graded: list[dict]) -> None:
        if {g["id"] for g in graded} != {a["id"] for a in asked} or not all(
            g.get("grade") in GRADES for g in graded
        ):
            raise ValueError("not one grade per asked finding")
        row = {a["id"]: a.get("row") for a in asked}
        for g in graded:
            if g["grade"] == "setup" and item.get("removed", "nothing") == "nothing":
                raise ValueError("setup, although nothing was removed for this case")
            if not row[g["id"]]:
                g.pop("same_as", None)  # a report without rows has nothing to merge
            other = g.get("same_as")
            if other and (other == g["id"] or row.get(other) != row[g["id"]]):
                raise ValueError("same_as names no other asked finding of the row")

    text = (
        blind.replace("{{FINDINGS}}", json.dumps(asked, indent=1))
        .replace("{{REMOVED}}", item.get("removed", "nothing"))
        .replace("{{FILES}}", item["files"])
    )
    grades = {g["id"]: g for g in judge.ask(f"{name}__blind", text, check_grades)}
    for f in open_:
        seen, root = set(), f["id"]
        while grades[root].get("same_as") and root not in seen:
            seen.add(root)
            root = grades[root]["same_as"]
        # a loop of same_as has no first finding: its lowest id stands for it
        if root in seen:
            root = min(seen)
        f["same_as"], f["grade"] = root, grades[root]["grade"]
    return found


def matched(found: list[dict]) -> tuple[list[str], list[str]]:
    every = {m for f in found for m in f["matches"]}
    block = {m for f in found if f["blocking"] for m in f["matches"]}
    return sorted(every), sorted(block)


# ---------------------------------------------------------------- the figures


def figure_sets(found: list[dict]) -> tuple[list[str], list[str], list[str]]:
    """What enters a figure: defects found, defects found by a blocking finding, and the blocking
    findings with no match."""
    loose = sorted(f["id"] for f in found if f["blocking"] and not f["matches"])
    return (*matched(found), loose)


def finding_notes(name: str, mine: list[dict], theirs: list[dict]) -> list[str]:
    """Findings the two judges matched or marked differently."""

    def read(f: dict) -> tuple:
        return f["blocking"], sorted(f["matches"])

    other = {f["id"]: read(f) for f in theirs}
    return [
        f"{name} {f['id']}: (blocking, matches) {read(f)} against {other.get(f['id'])}"
        for f in mine
        if read(f) != other.get(f["id"])
    ]


def precision_groups(flagged: list[dict]) -> dict[tuple, str | None]:
    """One entry per distinct blocking finding, with its grade (None when it matched a defect)."""
    groups: dict[tuple, str | None] = {}
    for f in flagged:
        row = f.get("row") or f["id"]
        if f["matches"]:
            groups[row, tuple(sorted(f["matches"]))] = None
        else:
            groups[row, f.get("same_as") or f["id"]] = f.get("grade")
    return groups


def run_figures(record: dict, key: list[dict], found: list[dict] | None) -> dict:
    row = {
        "rep": record["rep"],
        "valid": bool(record["valid"]),
        "tokens": sum(
            m.get(k) or 0
            for m in record.get("models", {}).values()
            for k in ("input", "cache_read", "cache_write", "output")
        ),
        "usd": record.get("usd"),
        "seconds": record.get("seconds"),
        **dict.fromkeys(MEASURES),
        "blocking_found": None,
        "new": [],
        "setup": [],
    }
    if found is None:
        return row
    every, block = matched(found)
    must = {i["id"] for i in key if i["blocking"]}
    if key:
        row["all_defect_recall"] = len(every) / len(key)
    if must:
        row["blocking_found"] = len(must & set(block))
        row["blocking_recall"] = row["blocking_found"] / len(must)
    flagged = [f for f in found if f["blocking"]]
    groups = precision_groups(flagged)
    counted = [g for g in groups.values() if g != "setup"]
    if counted:
        row["precision"] = 1 - counted.count("not real") / len(counted)
    if must:
        # blocked only by what the test itself removed is not blocked
        passed = record.get("verdict") == "pass" or (bool(groups) and not counted)
        row["false_pass"] = int(passed)
    row["new"] = sorted(key_[1] for key_, grade in groups.items() if grade == "real")
    row["setup"] = sorted(f["id"] for f in flagged if f.get("grade") == "setup")
    return row


def spread(values: list) -> dict:
    values = [v for v in values if v is not None]
    return {
        "n": len(values),
        "mean": statistics.fmean(values) if values else None,
        "sd": statistics.stdev(values) if len(values) > 1 else None,
    }


def detectable(sd: float | None, n: int) -> float | None:
    """Smallest detectable change: one-sided 5% test, 80% power, n runs per side."""
    return None if sd is None or n < 2 else (1.645 + 0.842) * sd * math.sqrt(2 / n)


def summarise(rows: dict[tuple[str, str], list[dict]]) -> dict:
    out: dict = {}
    for (caller, cid), group in sorted(rows.items()):
        entry = {k: spread([r[k] for r in group]) for k in (*MEASURES, *COSTS)}
        found = spread([r["blocking_found"] for r in group])
        entry["detectable_change"] = {
            "defects": detectable(found["sd"], found["n"]),
            "n": found["n"],
        }
        entry["invalid_runs"] = sum(not r["valid"] for r in group)
        entry["runs"] = sorted(group, key=lambda r: r["rep"])
        out.setdefault(caller, {"cases": {}})["cases"][cid] = entry
    for data in out.values():
        data["invalid_runs"] = sum(c["invalid_runs"] for c in data["cases"].values())
        for measure in (*MEASURES, *COSTS):
            means = [
                c[measure]["mean"]
                for c in data["cases"].values()
                if c[measure]["mean"] is not None
            ]
            data[measure] = {
                "mean": statistics.fmean(means) if means else None,
                "interval": stats.bootstrap(means, statistics.fmean, cases.SEED),
                "cases": len(means),
            }
    return out


def _shown(value) -> str:
    if value is None:
        return "not applicable"
    if isinstance(value, (list, tuple)):
        return "[" + ", ".join(_shown(v) for v in value) + "]"
    return f"{value:.3f}" if isinstance(value, float) else str(value)


def markdown(result: dict) -> str:
    lines = ["# Scores", ""]
    lines.append(
        f"Judge: {result['judge_model']}. Second: {result['second_judge_model']}."
    )
    if result["incomplete"]:
        lines.append(
            f"**Incomplete**: {len(result['missing'])} planned run(s) missing."
        )
    if result.get("finding_differences"):
        lines += [
            "",
            "Findings the judges matched or marked differently (scoring did not stop on these; figures use the first judge's matches, and how findings are grouped can change precision):",
            "",
        ]
        lines += [f"- {note}" for note in result["finding_differences"]]
    for caller, data in result["callers"].items():
        setup = [
            f"{cid} rep{r['rep']} {f}"
            for cid, entry in data["cases"].items()
            for r in entry["runs"]
            for f in r["setup"]
        ]
        lines += ["", f"## {caller}", "", f"Invalid runs: {data['invalid_runs']}", ""]
        lines += [f"Setup findings (counted apart): {', '.join(setup) or 'none'}", ""]
        lines += ["| case | measure | mean | sd | n |", "|---|---|---|---|---|"]
        for cid, entry in data["cases"].items():
            for measure in (*MEASURES, *COSTS):
                s = entry[measure]
                lines.append(
                    f"| {cid} | {measure} | {_shown(s['mean'])} | {_shown(s['sd'])} | {s['n']} |"
                )
            change = entry["detectable_change"]
            lines.append(
                f"| {cid} | detectable change (defects) | {_shown(change['defects'])} | | {change['n']} |"
            )
            lines.append(f"| {cid} | invalid runs | {entry['invalid_runs']} | | |")
        lines += [
            "",
            "| all cases | mean | 95% interval | cases |",
            "|---|---|---|---|",
        ]
        for measure in (*MEASURES, *COSTS):
            s = data[measure]
            lines.append(
                f"| {measure} | {_shown(s['mean'])} | {_shown(s['interval'])} | {s['cases']} |"
            )
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- the whole


def _refuse_links(*folders: Path | None) -> None:
    """Stop on a link in a folder that is read: the judge is sent what the files hold."""
    for folder in filter(None, folders):
        for path in (folder, *sorted(folder.rglob("*"))):
            if path.is_symlink():
                raise click.ClickException(
                    f"{path} is a symlink; a runs or replies folder holds plain files only"
                )


def score(
    root: Path,
    runs_dir: Path,
    judge_model: str,
    second_model: str,
    out: Path,
    replies: Path | None = None,
    call: Callable = call_judge,
    deps: runs.Deps | None = None,
) -> dict:
    """Write score.json, score.md and judge-replies/ under out; returns the figures."""
    deps = deps or runs.Deps()
    for folder in (root, out, runs_dir, replies):
        if folder:
            cases.private_folder(folder)
    root = root.resolve()
    if not (root / "freeze.json").exists():
        raise click.ClickException(
            "nothing is frozen: run `freeze` before any scored run"
        )
    problems = cases.check_frozen(root)
    if problems:
        raise click.ClickException("the frozen folder differs:\n" + "\n".join(problems))
    _refuse_links(runs_dir, replies, out / "judge-replies")
    # before any judge call is paid for
    for name in ("judge-replies", "score.json", "score.md"):
        cases.no_link(out, out / name)
    frozen = (root / "freeze.json").read_bytes()
    planned = json.loads(frozen)["order"]
    stale = [
        f"{p['caller']}__{p['case']}__rep{p['rep']}"
        for p in planned
        for record in [
            runs._json_file(
                runs_dir / p["caller"] / p["case"] / f"rep{p['rep']}" / "run.json"
            )
        ]
        if record and record.get("freeze") != cases.sha(frozen)
    ]
    if stale:
        raise click.ClickException(
            "these runs were not made under this freeze:\n" + "\n".join(sorted(stale))
        )
    classes = panel.load_tiers().get("classes", {})
    judges = []
    for model in (judge_model, second_model):
        family = runs.family(model, classes)
        if family is None:
            raise click.ClickException(f"judge {model} is of no known family")
        judges.append(family)

    repo = runs.main_repo(root)
    items, missing, records = [], [], []
    for plan in planned:
        caller, cid, rep = plan["caller"], plan["case"], plan["rep"]
        folder = runs_dir / caller / cid / f"rep{rep}"
        name = f"{caller}__{cid}__rep{rep}"
        record = runs._json_file(folder / "run.json")
        if not record:
            missing.append(name)
            continue
        key_file = cases.no_link(root, root / "keys" / f"{cid}.json")
        key = json.loads(key_file.read_bytes())["items"]
        records.append((caller, cid, name, record, key))
        if not record.get("valid"):
            continue
        # a seat whose name maps to no family may have been any Claude one
        seats = [runs.family(str(s), classes) for s in record.get("seats") or []]
        seated = {s for s in seats if s}
        if not seats or None in seats:
            seated |= set(runs.CLAUDE_FAMILIES)
        for model, family in zip((judge_model, second_model), judges, strict=True):
            if family in seated:
                raise _fail(name, f"judge {model} is of a reviewer seat's family")
        # the judge is sent these files
        runs._refuse_reserved_inputs(root, cid)
        case_file = cases.no_link(root, root / "cases" / cid / "case.json")
        case = json.loads(case_file.read_bytes())
        inputs = sorted(
            p for p in (root / "cases" / cid / "input").rglob("*") if p.is_file()
        )
        try:
            findings, texts = report_findings(folder, caller)
        except (OSError, ValueError, AttributeError, TypeError) as exc:
            raise _fail(name, f"a valid run's report cannot be read: {exc}") from exc
        files = "\n\n".join(
            f"#### {p.relative_to(root / 'cases' / cid / 'input').as_posix()} (input of the case)\n\n"
            f"{p.read_text('utf-8', errors='replace')}"
            for p in inputs
        )
        files += "\n\n" + cited_files(
            texts,
            {p.relative_to(root / "cases" / cid / "input").as_posix() for p in inputs},
            repo,
            case,
        )
        removed = "nothing"
        if case.get("base"):
            gone = [".dev/", "every ground-truth* file", *case.get("masked_paths", [])]
            removed = "\n".join(f"- {path}" for path in gone)
        items.append(
            {
                "name": name,
                "key": key,
                "findings": findings,
                "files": files,
                "removed": removed,
            }
        )

    prompts = (HERE / "judge-prompt.md").read_text("utf-8")
    template, blind = prompts.split("\n## Matching call\n", 1)[1].split(
        "\n## Blind call\n", 1
    )
    saved = out / "judge-replies"
    saved.mkdir(parents=True, exist_ok=True)
    first = Judge(judge_model, saved, replies, call, deps)
    graded = {i["name"]: grade_run(i, first, template, blind) for i in items}

    sample = random.Random(cases.SEED).sample(items, math.ceil(len(items) / 4))
    second_dir = saved / "second"
    second_dir.mkdir(exist_ok=True)
    second = Judge(second_model, second_dir, replies and replies / "second", call, deps)
    differences, notes = [], []
    for item in sorted(sample, key=lambda i: i["name"]):
        other = item
        if isinstance(item["findings"], str):
            keys = ("id", "blocking", "summary")
            listed = [{k: f.get(k) for k in keys} for f in graded[item["name"]]]
            other = {**item, "listed": listed}
        mine = graded[item["name"]]
        theirs = grade_run(other, second, template, None)
        notes += finding_notes(item["name"], mine, theirs)
        if figure_sets(mine) != figure_sets(theirs):
            differences.append(
                f"{item['name']}: {judge_model} gave {figure_sets(mine)}, "
                f"{second_model} gave {figure_sets(theirs)}"
            )
    if len(differences) * 10 > len(sample):
        raise click.ClickException(
            f"the judges differ on {len(differences)} of {len(sample)} reports:\n"
            + "\n".join(differences)
        )

    rows: dict[tuple[str, str], list[dict]] = {}
    for caller, cid, name, record, key in records:
        rows.setdefault((caller, cid), []).append(
            run_figures(record, key, graded.get(name))
        )
    result = {
        "schema": "review-callers-score/1",
        "judge_model": judge_model,
        "second_judge_model": second_model,
        "second_judged": len(sample),
        "differences": differences,
        "finding_differences": notes,
        "incomplete": bool(missing),
        "missing": sorted(missing),
        "callers": summarise(rows),
    }
    cases.no_link(out, out / "score.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    cases.no_link(out, out / "score.md").write_text(markdown(result), encoding="utf-8")
    return result
