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

HERE = Path(__file__).parent
MEASURES = ("blocking_recall", "all_defect_recall", "precision", "false_pass")
COSTS = ("tokens", "usd", "seconds")
GRADES = ("real", "not real", "unsure")
CODE_PATH = re.compile(
    r"(?<![\w./-])[\w./-]+\.(?:py|md|json|ya?ml|toml|sh|js|ts|txt|cfg|ini|sql|go|rs)(?![\w-])"
)
# shortcut: one cited file is cut at this size; raise it if a judge answers unsure for that reason
FILE_CAP = 60_000
JUDGE_TURNS = 3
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
        if self.replies:
            try:
                saved = json.loads((self.replies / file).read_text("utf-8"))
                reply, served = saved["text"], saved["served"]
                model = saved["model"]
            except (OSError, ValueError, KeyError, TypeError) as exc:
                raise _fail(name, f"no usable saved reply: {exc}") from exc
            if model != self.model:
                raise _fail(name, f"the saved reply is from {model}, not {self.model}")
        else:
            reply, served = self.call(self.model, text, self.deps)
        (self.out / file).write_text(
            json.dumps(
                {"model": self.model, "served": served, "text": reply},
                indent=1,
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        if not served or not all(evidence.same_model(s, self.model) for s in served):
            raise _fail(name, f"a substituted judge answered: {served}")
        try:
            found = parse_reply(reply)
            check(found)
        except (ValueError, KeyError, TypeError) as exc:
            raise _fail(name, f"the judge reply does not parse: {exc}") from exc
        return found


# ---------------------------------------------------------------- what the judge is given


def _repo_path(path: str) -> str | None:
    """The repository path a citation names, or None: a full path counts only inside a run folder."""
    cited = Path(path)
    if ".." in cited.parts:
        return None
    if not cited.is_absolute():
        return cited.as_posix()
    temp = Path(tempfile.gettempdir()).resolve()
    if not cited.is_relative_to(temp):
        return None
    folder, *rest = cited.relative_to(temp).parts or ("",)
    # the base commit is unpacked at the root of the run's `caller-eval-*` folder (run.Deps)
    return "/".join(rest) if folder.startswith("caller-eval-") and rest else None


def cited_files(texts: list[str], inputs: set[str], repo: Path, case: dict) -> str:
    """Each cited code file as of the case's base commit, or a "not available" line.

    Only the base commit is read, never a file on disk.
    """
    paths: set[str] = set()
    for text in texts:
        paths.update(p.removeprefix("./") for p in CODE_PATH.findall(text))
    parts = {}
    for path in sorted(paths):
        name = _repo_path(path)
        if name in inputs:
            continue
        body = None
        if (
            name
            and case.get("base")
            and not runs.removed(name, case.get("masked_paths", []))
        ):
            try:
                body = cases._git(repo, "show", f"{case['base']}:{name}")
            except (click.ClickException, UnicodeDecodeError):
                body = None
        name = name or path
        if body is None:
            parts[name] = f"#### {name}: not available"
        else:
            cut = " (cut short)" if len(body) > FILE_CAP else ""
            parts[name] = f"#### {name}{cut}\n\n{body[:FILE_CAP]}"
    return "\n\n".join(parts.values())


def report_findings(folder: Path, caller: str) -> tuple[list[dict] | str, list[str]]:
    """(spec-panel: ledger rows; reflect: the report text), and the texts that may cite files."""
    report = folder / "report"
    if caller == "reflect":
        text = (report / "REPORT.md").read_text("utf-8")
        return text, [text]
    rows = json.loads((report / "ledger.json").read_text("utf-8")).get("rows", [])
    kept = [
        {
            "id": str(r.get("lid")),
            "blocking": bool(r.get("blocking")),
            "claim": r.get("claim"),
            "anchor": r.get("anchor"),
            **({"location": r["location"]} if r.get("location") else {}),
        }
        for r in rows
    ]
    texts = [
        str(r.get(k)) for r in rows for k in ("location", "claim", "anchor", "refs")
    ]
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
        if isinstance(findings, list) and {f["id"] for f in found} != {
            f["id"] for f in findings
        }:
            raise ValueError("the finding ids are not the ledger's")

    shown = findings if isinstance(findings, str) else json.dumps(findings, indent=1)
    text = (
        template.replace("{{KEY}}", json.dumps(key, indent=1))
        .replace("{{FINDINGS}}", shown)
        .replace("{{FILES}}", item["files"])
    )
    found = judge.ask(f"{name}__match", text, check)
    marked = (
        {f["id"]: f["blocking"] for f in findings} if isinstance(findings, list) else {}
    )
    for f in found:
        f["blocking"] = marked.get(f["id"], f["blocking"])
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

    text = blind.replace("{{FINDINGS}}", json.dumps(asked, indent=1)).replace(
        "{{FILES}}", item["files"]
    )
    grades = {
        g["id"]: g["grade"] for g in judge.ask(f"{name}__blind", text, check_grades)
    }
    for f in open_:
        f["grade"] = grades[f["id"]]
    return found


def matched(found: list[dict]) -> tuple[list[str], list[str]]:
    every = {m for f in found for m in f["matches"]}
    block = {m for f in found if f["blocking"] for m in f["matches"]}
    return sorted(every), sorted(block)


# ---------------------------------------------------------------- the figures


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
        row["false_pass"] = int(record.get("verdict") == "pass")
    flagged = [f for f in found if f["blocking"]]
    if flagged:
        bad = sum(f.get("grade") == "not real" for f in flagged)
        row["precision"] = 1 - bad / len(flagged)
    row["new"] = sorted(f["id"] for f in flagged if f.get("grade") == "real")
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
    for caller, data in result["callers"].items():
        lines += ["", f"## {caller}", "", f"Invalid runs: {data['invalid_runs']}", ""]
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
    root = root.resolve()
    if not (root / "freeze.json").exists():
        raise click.ClickException(
            "nothing is frozen: run `freeze` before any scored run"
        )
    problems = cases.check_frozen(root)
    if problems:
        raise click.ClickException("the frozen folder differs:\n" + "\n".join(problems))
    planned = json.loads((root / "freeze.json").read_bytes())["order"]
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
        key = json.loads((root / "keys" / f"{cid}.json").read_bytes())["items"]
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
        case = json.loads((root / "cases" / cid / "case.json").read_bytes())
        inputs = sorted(
            p for p in (root / "cases" / cid / "input").rglob("*") if p.is_file()
        )
        try:
            findings, texts = report_findings(folder, caller)
        except (OSError, ValueError, AttributeError, TypeError) as exc:
            raise _fail(name, f"a valid run's report cannot be read: {exc}") from exc
        files = "\n\n".join(
            f"#### {p.name} (input of the case)\n\n{p.read_text('utf-8', errors='replace')}"
            for p in inputs
        )
        files += "\n\n" + cited_files(texts, {p.name for p in inputs}, repo, case)
        items.append({"name": name, "key": key, "findings": findings, "files": files})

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
    differences = []
    for item in sorted(sample, key=lambda i: i["name"]):
        mine = matched(graded[item["name"]])
        theirs = matched(grade_run(item, second, template, None))
        if mine != theirs:
            differences.append(
                f"{item['name']}: {judge_model} matched {mine}, {second_model} matched {theirs}"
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
        "incomplete": bool(missing),
        "missing": sorted(missing),
        "callers": summarise(rows),
    }
    (out / "score.json").write_text(
        json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8"
    )
    (out / "score.md").write_text(markdown(result), encoding="utf-8")
    return result
