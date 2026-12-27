"""Canary probe of candidate grader models for the job suite's plan review (issue 1667).

Each candidate model gets the stop-rule review script's own 8 canary claims as one batch, with the
grader agent's own instructions, and the review script's `evaluate_reply` says whether it would
accept the reply. The probe changes no file of the runner and no grader seat.

Command line, from the repository root:
`uv run python .dev/eval-workspaces/exp-autonomy-suite/probe_grader.py freeze|run [--smoke]|report`
"""

import argparse
import contextlib
import hashlib
import importlib.util
import json
import os
import random
import re
import shutil
import sys
import tempfile
from pathlib import Path

SUITE = Path(__file__).resolve().parent
REPO = SUITE.parents[2]
SKILL = REPO / "src/superclaude/skills/sc-spec-panel-stoprule-protocol"
FROZEN_FILES = {
    "stoprule.py": SKILL / "scripts/stoprule.py",
    "canaries.json": SKILL / "refs/canaries.json",
    "rubric.md": SKILL / "refs/rubric.md",
    "finding-grader.md": REPO / "src/superclaude/agents/finding-grader.md",
}
OUT = SUITE / "probe-grader"
CANDIDATES = ("claude-haiku-5-5", "claude-sonnet-5-6", "gpt-6-luna", "muse-ember-1.1")
COUNT = 5
REVIEWER_MODEL = "claude-sonnet-5-6"
SMOKE_LIMIT_USD = 10
PROXY_SLOT = 2  # `run.py` uses slot 1
CALL_SECONDS = 300
SCORING_RULE = (
    "a reply is accepted when evaluate_reply of stoprule.py returns grades, else rejected with its reason; "
    "call-failed counts as not accepted"
)
PROPOSAL_RULE = (
    "a candidate is fit when 5 of 5 replies are accepted and every call of it was served by the requested model; "
    f"among fit candidates the proposal is the first of this order: a model other than the reviewer's ({REVIEWER_MODEL}), "
    "then the lowest summed cost; when no candidate is fit, none is proposed"
)
SERVED = re.compile(r"RESPONSE backend served model=(\S+)")


class Refused(Exception):
    """A step refused before any model call (exit code 2)."""


def _sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def stoprule():
    spec = importlib.util.spec_from_file_location(
        "stoprule_probe", FROZEN_FILES["stoprule.py"]
    )
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def build_batch():
    """The one batch `B1`: all canaries as C1..C8 in a fixed order. `index` is the claim's place in the file."""
    data = json.loads(FROZEN_FILES["canaries.json"].read_text(encoding="utf-8"))
    place = {True: 0, False: 0}
    items = []
    for index, claim in enumerate(data):
        answer = claim["answer"] is True
        # `canary` is the place among the claims with the same answer, as `load_canaries` splits them
        items.append({"canary": place[answer], "answer": answer, "index": index})
        place[answer] += 1
    random.Random(1667).shuffle(items)
    return {
        "batch": "B1",
        "map": {f"C{n}": item for n, item in enumerate(items, start=1)},
    }


def build_prompt():
    """The grader agent's instructions (the text after its frontmatter), an empty line, then the batch."""
    agent = FROZEN_FILES["finding-grader.md"].read_text(encoding="utf-8")
    body = agent.split("---", 2)[2].strip()
    rubric = FROZEN_FILES["rubric.md"].read_text(encoding="utf-8")
    batch = stoprule().render_batch(
        build_batch(),
        [{"k": "begin", "ratchet": "off"}],
        rubric,
        FROZEN_FILES["canaries.json"],
    )
    return f"{body}\n\n{batch}\n"


def check_candidates(candidates):
    for name in candidates:
        if "glm" in name.lower():
            raise Refused(f"no GLM model is called: {name}")


def freeze(out=OUT):
    out = Path(out)
    if (out / "freeze.json").exists():
        raise Refused(
            f"already frozen: {out / 'freeze.json'}; a change means a new run in a new folder"
        )
    check_candidates(CANDIDATES)
    prompt = build_prompt()
    out.mkdir(parents=True, exist_ok=True)
    (out / "prompt.txt").write_text(prompt, encoding="utf-8")
    frozen = {
        "prompt_sha256": hashlib.sha256(prompt.encode("utf-8")).hexdigest(),
        "files_sha256": {name: _sha(path) for name, path in FROZEN_FILES.items()},
        "candidates": list(CANDIDATES),
        "count": COUNT,
        "scoring_rule": SCORING_RULE,
        "proposal_rule": PROPOSAL_RULE,
    }
    (out / "freeze.json").write_text(
        json.dumps(frozen, indent=2) + "\n", encoding="utf-8"
    )
    return frozen


def read_freeze(out):
    """The frozen values, after a check that nothing they name has changed since."""
    path = Path(out) / "freeze.json"
    if not path.is_file():
        raise Refused(f"not frozen: no {path}")
    frozen = json.loads(path.read_text(encoding="utf-8"))
    check_candidates(frozen["candidates"])
    for name, digest in frozen["files_sha256"].items():
        if _sha(FROZEN_FILES[name]) != digest:
            raise Refused(f"a frozen file changed since the freeze: {name}")
    prompt = build_prompt()
    if hashlib.sha256(prompt.encode("utf-8")).hexdigest() != frozen["prompt_sha256"]:
        raise Refused("the prompt changed since the freeze")
    return frozen, prompt


def score(batch, text):
    """Accepted or rejected by the review script, plus what the reply itself shows."""
    if not text or not text.strip():
        return {
            "outcome": "call-failed",
            "reason": "the call returned no text",
            "wrong": [],
            "why_words": {},
        }
    grades, error = stoprule().evaluate_reply(batch, text)
    wrong, words = [], {}
    for raw in (
        text.splitlines()
    ):  # a lenient second read: a rejected reply still shows its answers
        try:
            line = json.loads(raw.strip())
        except ValueError:
            continue
        item = batch["map"].get(line.get("cid")) if isinstance(line, dict) else None
        if item is None:
            continue
        if isinstance(line.get("why"), str):
            words[line["cid"]] = len(line["why"].split())
        if line.get("blocking") is not item["answer"]:
            wrong.append(item["index"])
    return {
        "outcome": "accepted" if grades else "rejected",
        "reason": None if grades else error,
        "wrong": sorted(wrong),
        "why_words": words,
    }


def reply_file(out, candidate, number):
    return Path(out) / "replies" / f"{candidate}-{number}.txt"


def run_calls(out, call, *, smoke):
    """Make the replies still missing: reply 1 of each candidate with `smoke`, else up to the frozen count.

    `call(candidate, prompt)` returns `{"text", "served", "result_models", "usd", "exit"}`. A reply whose
    file exists is never requested again, and a failed call is not retried.
    """
    out = Path(out)
    frozen, prompt = read_freeze(out)
    results = out / "results.jsonl"
    if not smoke:
        first = [reply_file(out, name, 1) for name in frozen["candidates"]]
        if not all(path.exists() for path in first):
            raise Refused(
                "run the smoke step first: reply 1 of every candidate is not there yet"
            )
        rows = [row for row in read_results(out) if row["reply"] == 1]
        priced = {row["candidate"] for row in rows}
        unpriced = [row["candidate"] for row in rows if row["usd"] is None]
        unpriced += [name for name in frozen["candidates"] if name not in priced]
        if unpriced:  # an unknown cost cannot show that the limit holds
            raise Refused(f"no reported cost for reply 1 of: {', '.join(unpriced)}")
        spent = sum(row["usd"] for row in rows)  # every row is a call that was paid for
        if spent * frozen["count"] >= SMOKE_LIMIT_USD:
            raise Refused(
                f"the smoke cost times {frozen['count']} is not under {SMOKE_LIMIT_USD} USD: {spent}"
            )
    batch, made = build_batch(), 0
    (out / "replies").mkdir(exist_ok=True)
    for candidate in frozen["candidates"]:
        for number in range(1, (1 if smoke else frozen["count"]) + 1):
            target = reply_file(out, candidate, number)
            if target.exists():
                continue
            answer = call(candidate, prompt)
            target.write_text(answer["text"] or "", encoding="utf-8")
            row = {
                "candidate": candidate,
                "reply": number,
                **score(batch, answer["text"]),
            }
            row.update(
                {key: answer[key] for key in ("served", "result_models", "usd", "exit")}
            )
            with open(results, "a", encoding="utf-8") as lines:
                lines.write(json.dumps(row) + "\n")
            made += 1
    return made


def read_results(out):
    path = Path(out) / "results.jsonl"
    if not path.is_file():
        return []
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def report(out=OUT):
    """The two tables of the result note, as Markdown text."""
    rows = read_results(out)
    lines = [
        "| candidate | reply | outcome | reason | claims answered wrong | words per reason | served model | cost USD |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for row in rows:
        words = (
            ", ".join(f"{cid} {count}" for cid, count in row["why_words"].items())
            or "none read"
        )
        served = ", ".join(row["served"]) or "none seen"
        usd = "not reported" if row["usd"] is None else f"{row['usd']:.4f}"
        wrong = ", ".join(map(str, row["wrong"])) or "none"
        lines.append(
            f"| {row['candidate']} | {row['reply']} | {row['outcome']} | {row['reason'] or ''} | {wrong} | {words} | {served} | {usd} |"
        )
    lines += [
        "",
        "| candidate | accepted | served model ids seen | summed cost USD |",
        "|---|---|---|---|",
    ]
    for candidate in dict.fromkeys(row["candidate"] for row in rows):
        own = [row for row in rows if row["candidate"] == candidate]
        seen = sorted({name for row in own for name in row["served"]}) or ["none seen"]
        costs = [row["usd"] for row in own if row["usd"] is not None]
        total = (
            f"{sum(costs):.4f} ({len(costs)} of {len(own)} calls reported one)"
            if costs
            else "not reported"
        )
        accepted = sum(row["outcome"] == "accepted" for row in own)
        lines.append(
            f"| {candidate} | {accepted} of {len(own)} | {', '.join(seen)} | {total} |"
        )
    return "\n".join(lines) + "\n"


def build_process(candidate, prompt, scratch, env):
    """One headless call with no tools; `reviewer_profile` keeps the permission bypass and the default tools out."""
    from superclaude.cli.pipeline.process import ClaudeProcess
    from superclaude.cli.review.decide.eval.runner_env import ISOLATION_ARGS

    work = Path(scratch) / "work"
    work.mkdir(parents=True, exist_ok=True)
    return ClaudeProcess(
        prompt=prompt,
        output_file=Path(scratch) / "stream.jsonl",
        error_file=Path(scratch) / "stderr.log",
        max_turns=1,
        model=candidate,
        timeout_seconds=CALL_SECONDS,
        output_format="stream-json",
        extra_args=[*ISOLATION_ARGS, "--tools", ""],
        env_vars=env,
        reviewer_profile=True,
        cwd=work,  # an empty folder: no project file is in reach
    )


def read_stream(stream):
    """The text, the model ids and the cost of the last `result` record of a call's stream."""
    last = {}
    with contextlib.suppress(OSError):
        for line in (
            Path(stream).read_text(encoding="utf-8", errors="replace").splitlines()
        ):
            with contextlib.suppress(ValueError):
                record = json.loads(line)
                if isinstance(record, dict) and record.get("type") == "result":
                    last = record
    usage, usd, text = (
        last.get("modelUsage"),
        last.get("total_cost_usd"),
        last.get("result"),
    )
    return {
        "text": text if isinstance(text, str) else "",
        "result_models": sorted(usage) if isinstance(usage, dict) else [],
        "usd": usd
        if isinstance(usd, (int, float)) and not isinstance(usd, bool)
        else None,
    }


@contextlib.contextmanager
def live_caller(environ=os.environ):
    """One proxy for all calls, started as `run.py` starts it; yields `call(candidate, prompt)`."""
    import sandbox

    from superclaude.cli.review.decide.eval import proxy
    from superclaude.cli.review.decide.eval.runner_env import (
        build_call_env,
        redact,
        resolve_upstream,
        settings_file,
    )

    upstream = resolve_upstream(None, environ, settings_file(environ))
    if not upstream:
        raise Refused("no gateway address for the proxy")
    gateway = sandbox._gateway(
        environ
    )  # the token goes into the call environment and nowhere else
    proxy_url, proxy_log = proxy.start(PROXY_SLOT, upstream=upstream)
    try:

        def call(candidate, prompt):
            scratch = Path(tempfile.mkdtemp(prefix="probe-grader-"))
            try:
                before = (
                    Path(proxy_log).stat().st_size if Path(proxy_log).is_file() else 0
                )
                process = build_process(
                    candidate,
                    prompt,
                    scratch,
                    build_call_env(scratch, proxy_url, candidate, gateway),
                )
                process.start()
                code = process.wait()
                answer = read_stream(process.output_file)
                answer["text"] = redact(answer["text"], gateway.values())
                with open(proxy_log, encoding="utf-8", errors="replace") as log:
                    log.seek(before)
                    answer["served"] = SERVED.findall(log.read())
                return {**answer, "exit": code}
            finally:
                shutil.rmtree(scratch, ignore_errors=True)

        yield call
    finally:
        proxy.stop(PROXY_SLOT)


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="probe_grader.py", description=__doc__.splitlines()[0]
    )
    actions = parser.add_subparsers(dest="action", required=True)
    actions.add_parser("freeze", help="write the frozen values before any call")
    actions.add_parser("run", help="make the replies still missing").add_argument(
        "--smoke", action="store_true"
    )
    actions.add_parser("report", help="print the result tables")
    args = parser.parse_args(argv)
    try:
        if args.action == "freeze":
            print(json.dumps(freeze(), indent=2))
        elif args.action == "report":
            print(report(), end="")
        else:
            read_freeze(OUT)  # refuse before the proxy starts
            with live_caller() as call:
                print(f"replies made: {run_calls(OUT, call, smoke=args.smoke)}")
    except Refused as refused:
        print(f"refused: {refused}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
