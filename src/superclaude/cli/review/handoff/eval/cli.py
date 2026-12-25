"""The ``superclaude review handoff eval`` group (design sections 8.1 and 8.5).

``--root`` is the private folder of one study, outside every checkout. It holds
``cases/``, ``runs/``, ``models.jsonl`` and the study folder ``study/`` (``arms.json``,
``analysis-plan.md``, ``freeze.json``, ``probes.json`` and the results).

``probe``, ``run`` and ``score`` make model calls. Only ``score``, ``probe`` (one case,
for the scorer validation) and ``run --stage P`` open an answer key, after ``verify``.
"""

from __future__ import annotations

import dataclasses
import functools
import hashlib
import json
import statistics
import tempfile
import threading
from collections.abc import Callable, Collection, Sequence
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import click

from superclaude.cli.review.decide.eval import calls, proxy, runner_env
from superclaude.cli.review.handoff import accept
from superclaude.cli.review.handoff.eval import (
    cases,
    combos,
    freeze,
    judge,
    probes,
    report,
    runner,
    score,
    stagep,
)
from superclaude.cli.review.handoff.roles import Roles, load_roles
from superclaude.cli.review.handoff.runstate import atomic_write

STUDY_DIR = "study"
# stage -> (size letter of its cases, how many of them (0: all), repeats): design 2
PLAN = {
    "pilot": ("s", 2, 1),
    "A-screen": ("s", 2, 1),
    "A": ("m", 0, 2),
    "B-screen": ("s", 2, 1),
    "B": ("m", 0, 2),
    "C-screen": ("s", 2, 1),
    "C": ("m", 2, 1),
    "F": ("f", 0, 1),
}
STAGES = ("0", "pilot", "A-screen", "A", "B-screen", "B", "C-screen", "C", "P", "F")
# input tokens (GPT count) the design's table allows per unit; per reply in C-screen.
# Readers read page files, and each step sends the earlier pages again.
TABLE_TOKENS = {
    "pilot": 2_000_000,
    "A-screen": 1_000_000,  # both reader rounds: only when the trial measured nothing
    "A": 2_500_000,
    "B-screen": 500_000,  # the writer reads its input as files
    "B": 500_000,
    "C-screen": 350_000,
    "C": 16_000_000,
    "F": 35_000_000,
}
CHUNKS = {"s": 4, "m": 12}  # parts of a case, for the reader rounds' figures
CLOSE = 0.10  # two readers closer than this get the second repeat
GATE_TOKENS = 40_000_000  # no step goes above this without the coordinator's word
NEEDS_WORD = ("C", "F")  # and these two never start without it
SPENT_FILE = "spent.json"  # in the study folder: stage -> tokens used, stopped_at
ADDED_MODEL = "qwen4-max"  # added to the study by the owner
TRIAL_SEED = 99  # the page trial's own synthetic log: not one of the scored cases
_DATA = Path(__file__).resolve().parent / "data"


@dataclasses.dataclass(frozen=True)
class EvalSeam:
    """Test-only inputs, passed as the click context object; production has none."""

    client: runner.Client | None = None
    package_root: Path | None = None


@dataclasses.dataclass(frozen=True)
class _Study:
    private: Path
    seam: EvalSeam

    @property
    def folder(self) -> Path:
        return self.private / STUDY_DIR

    @property
    def package(self) -> Path:
        return Path(self.seam.package_root or freeze.PACKAGE_ROOT)

    def verify(self, kind: str = "final") -> str:
        return freeze.verify_study(
            self.folder, kind, self.private, package_root=self.package
        )

    def roles(self) -> Roles:
        return load_roles(self.package / freeze.FROZEN_FILES[freeze.ROLES_ITEM])

    def arms(self) -> dict[str, Any]:
        return json.loads((self.folder / "arms.json").read_text(encoding="utf-8"))

    def runner(
        self, summarizer: str = "", assembler: str = "", kind: str = "final"
    ) -> runner.Runner:
        seats = self.roles().seats
        study = runner.Study(
            self.folder,
            self.private,
            summarizer or seats["summarizer"][0],
            assembler or seats["assembler"][0],
            kind=kind,
            package_root=self.package,
        )
        return runner.Runner(study, self.seam.client or runner.real_client())


def _action(group: click.Group, name: str) -> Callable[..., Any]:
    """One action of ``group`` with ``--root``; a refusal becomes a click error."""

    def register(fn: Callable[..., Any]) -> click.Command:
        @click.pass_context
        @functools.wraps(fn)
        def wrapper(ctx: click.Context, root: str, **kwargs: Any) -> Any:
            seam = ctx.obj if isinstance(ctx.obj, EvalSeam) else EvalSeam()
            try:
                return fn(_Study(Path(root).resolve(), seam), **kwargs)
            except (
                OSError,
                ValueError,
                freeze.FreezeError,
                runner.RunnerError,
                runner_env.RunnerError,
                combos.CombosError,
                probes.ProbeError,
                stagep.StagePError,
                judge.JudgeError,
                report.ReportError,
            ) as exc:
                raise click.ClickException(f"{type(exc).__name__}: {exc}") from None

        wrapper = click.option(
            "--root", required=True, type=str, help="Private folder of the study."
        )(wrapper)
        return group.command(name)(wrapper)

    return register


def _print(body: Any) -> None:
    click.echo(json.dumps(body, indent=2))


@click.group(name="eval")
def eval_group() -> None:
    """The /sc:handoff eval study."""


@eval_group.group(name="cases")
def cases_group() -> None:
    """The synthetic cases."""


@eval_group.group(name="combos")
def combos_group() -> None:
    """The model combinations."""


@_action(cases_group, "build")
def cases_build(study: _Study) -> None:
    """Write the synthetic cases and their keys under ``cases/``."""
    built = [
        cases.build_case(seed, size, study.private / "cases")
        for seed, size in cases.CASE_SET
    ]
    _print({"cases": {c.case_id: c.sha256 for c in built}})


@_action(combos_group, "build")
def combos_build(study: _Study) -> None:
    """Write ``study/arms.json`` from the packaged past panels."""
    body = combos.build_arms(
        study.package / freeze.FROZEN_FILES["tiers.json"],
        _DATA / "past-panels.json",
        study.package / freeze.FROZEN_FILES["id-map.json"],
        roles_path=study.package / freeze.FROZEN_FILES[freeze.ROLES_ITEM],
    )
    atomic_write(study.folder / "arms.json", json.dumps(body, indent=2) + "\n")
    _print({"arms": [a["arm_id"] for a in body["arms"]], "dropped": body["dropped"]})


@_action(eval_group, "freeze")
@click.option("--kind", required=True, type=click.Choice(freeze.KINDS))
def freeze_cmd(study: _Study, kind: str) -> None:
    """Record the hashes of every study input. The first and the final lock need a
    passed page trial."""
    if kind != "post-study":
        _require_trial(study, kind)
    record = freeze.freeze_study(
        study.folder, study.private, kind, package_root=study.package
    )
    about = {"schema": "handoff-study/1", "study_id": study.private.name}
    atomic_write(study.folder / "study.json", json.dumps(about, indent=2) + "\n")
    _print({"kind": kind, "root": record["root"]})


@_action(eval_group, "verify")
@click.option("--kind", default="final", type=click.Choice(freeze.KINDS))
def verify_cmd(study: _Study, kind: str) -> None:
    """Check that every input still matches a freeze."""
    _print({"kind": kind, "root": study.verify(kind)})


# ---- Stage 0 ------------------------------------------------------------------


def _arm_models(arms: dict[str, Any]) -> list[str]:
    return sorted({m for arm in arms["arms"] for m in arm["models"]})


def _sweep_models(arms: dict[str, Any]) -> list[str]:
    return [m for m in arms["universe"] if m not in combos.NO_ARM]


def _judges(
    barred: Collection[str], models: Sequence[str], classes: dict[str, str]
) -> list[str]:
    """The first two models, of two classes, that had no part in the run."""
    free = [m for m in models if m not in barred]
    for second in free[1:]:
        if classes[second] != classes[free[0]]:
            return [free[0], second]
    raise judge.JudgeError("no two judges of two classes are left for an arm")


def _panel(arm: dict[str, Any], roles: Roles) -> list[str]:
    """The models an arm brings to a review; neither judge may be one of them."""
    seats = roles.seats["reviewer_ra"] + roles.seats["reviewer_rb"]
    # the production panel draws from these seats
    return [*arm.get("models", ()), *(seats if arm.get("panel") else ())]


def _free_models(arms: dict[str, Any], excluded: Collection[str]) -> list[str]:
    return [m for m in _sweep_models(arms) if m not in excluded]


def _check_judges(
    study: _Study, one: runner.Runner, root: str, excluded: Collection[str]
) -> dict[str, int | None]:
    """Agreements of every judge pair ``score`` can pick, over each assembler and each
    arm (none for the model sweeps), so no pair is new after a scored call."""
    arms, roles = study.arms(), study.roles()
    classes = roles.tiers["classes"]
    models = _free_models(arms, excluded)
    pairs = {}
    for assembler in sorted({*models, roles.seats["assembler"][0]}):
        for arm in [{}, *arms["arms"]]:
            barred = {assembler, *_panel(arm, roles)}
            try:
                pair = _judges(barred, models, classes)
            except judge.JudgeError:  # only C1 goes unrated; ``score`` refuses others
                continue
            pairs["+".join(pair)] = pair
    unit = one.side_unit("probe", root)

    def ask(model: str, prompt: str) -> str | None:
        return one.answer(unit, "judge", "judge", model, prompt)

    return {
        n: probes.agreement(pair, ask, classes) for n, pair in sorted(pairs.items())
    }


def _probe(study: _Study) -> None:
    records = json.loads((study.folder / freeze.MANIFEST).read_text("utf-8"))["records"]
    kind = "final" if "final" in records else "preliminary"
    root = study.verify(kind)
    if stopped := probes.read(study.folder).get("stopped"):
        raise probes.ProbeError(f"the study is stopped: {stopped}")
    keys = sorted((study.private / "cases").glob("*/key.json"))
    if not keys:
        raise probes.ProbeError("no case key: run `eval cases build` first")
    if failed := probes.validate_scorer(keys[-1]):
        probes.write(study.folder, {"scorer": "failed"})
        probes.stop(study.folder, f"scorer validation failed: {', '.join(failed)}")
    arms = study.arms()
    in_arms = _arm_models(arms)
    one = study.runner(kind=kind)
    body = probes.stage0(
        one,
        root,
        # every model any stage runs: the arms' models and those of the two sweeps
        sorted({*in_arms, *_sweep_models(arms)}),
        in_arms,
        study.roles().budget,
    )
    body["judges"] = _check_judges(study, one, root, body["excluded"])
    body["unmeasured"] += [
        f"judges {n}" for n, a in body["judges"].items() if a is None
    ]
    body["input_tokens"] = one.tokens
    body = probes.read(study.folder) | {"scorer": "passed"} | body
    probes.write(study.folder, body)
    if body["access"] == "failed":
        probes.stop(study.folder, "a child with file tools read outside its folder")
    for name, agreed in body["judges"].items():
        if agreed is not None and agreed < probes.MIN_AGREE:
            probes.stop(study.folder, f"judges {name} agreed on {agreed} of 40 probes")
    if body["unmeasured"]:  # not a result: the same folder can be probed again
        raise probes.ProbeError(
            "not measured (no answer that counts), run `eval probe` again: "
            + ", ".join(body["unmeasured"])
        )
    _print(body)


@_action(eval_group, "probe")
def probe_cmd(study: _Study) -> None:
    """Scorer validation, then P-ID, P-CTX and P-BLEED (the same as --stage 0)."""
    _probe(study)


# ---- the page trial -----------------------------------------------------------


def _trial_inputs(study: _Study) -> dict[str, str]:
    """The hashes of what a reader is given, of the code that hands it over and of the
    code that judges the call: a trial of other bytes says nothing about these."""
    found = {}
    for rel in (
        "skills/sc-handoff-protocol/refs/chunk-brief.md",
        freeze.FROZEN_FILES["reviewer-agent"],
        freeze.FROZEN_FILES[freeze.ROLES_ITEM],
        "cli/review/handoff/intake.py",
        "cli/review/handoff/chunking.py",
        "cli/review/handoff/roles.py",  # the page, part and line sizes
        "cli/review/handoff_cmd.py",
        "cli/review/handoff/eval/runner.py",
        "cli/review/decide/eval/runner_env.py",  # how the reader process is set up
        "cli/review/decide/eval/proxy.py",
        "cli/pipeline/process.py",
        "cli/review/handoff/safety.py",  # redacts the text a reader gets
        "cli/audit/credential_scanner.py",  # the patterns it redacts with
        "skills/ccsession-tag/local-gateway-alias-proxy.py",  # logs who answered
        "cli/review/handoff/eval/probes.py",  # which pages count as opened
        "cli/review/handoff/eval/score.py",  # whether the call counts
        "cli/review/decide/eval/evidence.py",
        "cli/review/handoff/eval/cli.py",  # the pass mark itself
    ):
        path = study.package / rel
        path = path if path.is_file() else freeze.PACKAGE_ROOT / rel
        found[rel] = hashlib.sha256(path.read_bytes()).hexdigest()
    return found


def _require_trial(study: _Study, kind: str) -> None:
    """The pass mark of the page trial: every reader of the screens opened every page
    file of its part, in a call that counts."""
    path = study.folder / freeze.TRIAL_FILE
    if not path.is_file():
        raise runner.RunnerError("no page trial: run `eval trial` on this study first")
    body = json.loads(path.read_text(encoding="utf-8"))
    manifest = study.folder / freeze.MANIFEST
    locked = manifest.is_file()
    if body.get("tested") != _trial_inputs(study):
        again = "start a new study" if locked else "run `eval trial` again"
        raise runner.RunnerError(
            f"the page trial is of other files than these: {again}"
        )
    if kind == "final" and locked:
        records = json.loads(manifest.read_text("utf-8"))["records"]
        first = records.get("preliminary", {}).get("items", {}).get(freeze.TRIAL_FILE)
        if first and first != hashlib.sha256(path.read_bytes()).hexdigest():
            raise runner.RunnerError("the page trial is not the one of the first lock")
    found = body["models"]
    if failed := [m for m in _screened(study) if not found.get(m, {}).get("passed")]:
        raise runner.RunnerError(
            f"the page trial was not passed by {', '.join(failed)}: tell the coordinator"
        )


@_action(eval_group, "trial")
def trial_cmd(study: _Study) -> None:
    """One reader call per model on unscored text, before the first lock: does it
    open every page file of its part? The result goes into the study folder."""
    if (study.folder / freeze.MANIFEST).exists():
        raise runner.RunnerError("the study is locked: the page trial comes before")
    if Path(tempfile.gettempdir()).resolve().is_relative_to(study.private.parent):
        raise runner.RunnerError("--root must not lie beside the temporary folder")
    roles = study.roles()
    models = [m for m in roles.models if roles.models[m]["route_proof"]["passed"]]
    models = sorted({*models, ADDED_MODEL})
    scratch = study.private / "trial-cases"  # not cases/: nothing here is scored
    case = cases.build_case(TRIAL_SEED, "S", scratch)
    one = study.runner(kind="preliminary")
    unit = one.side_unit("trial", "trial")
    unit.seam = one._seam(unit.folder, {"models": models}, unit.guard)
    log = scratch / case.case_id / "log.jsonl"
    out = unit.folder / "handoff.md"
    prepared = one._json(unit, "prepare", "--log", log, "--output", out)
    unit.run_dir = Path(prepared["run_dir"])  # the briefs are read from the run
    # a full-size part, and of those the one with the shortest last page: the page a
    # reader is most likely to skip, and tokens that stand for a part of a real case
    chunk = min(
        prepared["chunk_files"],
        key=lambda c: (-len(c["pages"]), Path(c["pages"][-1]).stat().st_size),
    )
    brief = unit.brief("chunk-brief.md")
    pages = [Path(p).name for p in chunk["pages"]]
    texts = {Path(p).name: Path(p).read_text("utf-8") for p in chunk["pages"]}
    listed = unit.run_dir / "chunks.json"
    spans = next(
        c["pages"]
        for c in json.loads(listed.read_text(encoding="utf-8"))["chunks"]
        if c["id"] == chunk["id"]
    )

    def ask(model: str) -> dict[str, Any]:
        job = one.reader_job(chunk, brief, model, 1)
        reply, row, rules = one._call(unit, job)
        said = probes.files_read(row.get("evidence_ref"))
        opened = [p for p in pages if p in said]
        read = [p for p in pages if probes.read_whole(said.get(p, ""), texts[p])]
        checked = accept.check_chunk_reply(
            reply, chunk["ln_start"], chunk["ln_end"], spans, 10**9, lambda: ""
        )
        return {
            "passed": not rules and opened == pages,
            "pages": len(pages),
            "opened": opened,
            "read_in_full": read,
            "last_page_read": pages[-1] in read,
            "refused": checked.code,
            "pages_without_an_item": checked.details,
            "seconds": row.get("seconds"),
            "input_tokens": one._call_tokens.get(row.get("call_id"), 0),
            "invalid": rules,
        }

    path = study.folder / freeze.TRIAL_FILE
    old = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    tested = _trial_inputs(study)
    same = old.get("tested") == tested
    # a call that counted stands, passed or not; only the others are asked again
    found = {
        m: r
        for m, r in old.get("models", {}).items()
        if same and m in models and not r["invalid"]
    }
    # a result on other files is never dropped
    earlier = old.get("earlier", [])
    if old and not same:
        earlier = earlier + [{k: v for k, v in old.items() if k != "earlier"}]
    saving = threading.Lock()

    def save() -> dict[str, Any]:
        body = {
            "chunk": chunk["id"],
            "passed": all(m in found and found[m]["passed"] for m in models),
            "tested": tested,
            "models": dict(sorted(found.items())),
            "input_tokens": one.tokens,
            "earlier": earlier,
        }
        atomic_write(path, json.dumps(body, indent=2) + "\n")
        return body

    def record(model: str) -> None:
        result = ask(model)
        with saving:  # saved at once: a stopped trial loses no answer
            found[model] = result
            save()

    with ThreadPoolExecutor(proxy.MAX_SLOTS) as pool:
        # not pool.map: it cancels the calls still waiting when one raises
        asked = [pool.submit(record, m) for m in models if m not in found]
    for one_call in asked:
        one_call.result()
    _print(save())


# ---- run ----------------------------------------------------------------------


def _cases(study: _Study, stage: str) -> list[str]:
    size, count, _ = PLAN[stage]
    found = sorted(p.name for p in (study.private / "cases").glob(f"{size}[0-9][0-9]"))
    if not found:
        raise runner.RunnerError(f"no {size.upper()} case under cases/")
    return found[: count or None]


def _screened(study: _Study) -> list[str]:
    """The models of the reader and writer screens: those the command has a route
    proof for. A winner without a proof could run nothing."""
    roles = study.roles()
    return [
        m
        for m in _sweep_models(study.arms())
        if roles.models.get(m, {}).get("route_proof", {}).get("passed")
    ]


def _stage_arms(
    study: _Study,
    stage: str,
    wanted: Sequence[str],
    probed: dict[str, Any],
) -> list[tuple[str, dict[str, Any] | None]]:
    """``(arm id, the arm when arms.json does not hold it)``."""
    arms = study.arms()
    letter = stage.split("-")[0]
    if not wanted and stage in ("A", "B", "C", "F"):
        raise runner.RunnerError(f"Stage {stage} needs --arm, the ones to run")
    if letter in ("A", "B"):
        barred = set(probed["excluded"])
        if letter == "A":  # P-CTX: a summarizer finds at least 2 of 3 needles
            barred |= {m for m, r in probed["p_ctx"].items() if not r["summarizer"]}
        kind = "summarizer" if letter == "A" else "assembler"
        found = []
        for model in _screened(study):
            arm_id = f"{letter}-{model.replace('.', '-')}"
            if model not in barred and (not wanted or arm_id in wanted):
                arm = {"arm_id": arm_id, "kind": kind, "models": [], "model": model}
                found.append((arm_id, arm))
        if unknown := set(wanted) - {a for a, _ in found}:
            raise runner.RunnerError(f"no such arm: {', '.join(sorted(unknown))}")
        return found
    by_id = {a["arm_id"]: a for a in arms["arms"]}
    if stage == "pilot" and not wanted:
        first = next(a["arm_id"] for a in arms["arms"] if a["kind"] == "panel")
        wanted = ("C1", "C0", first)
    if stage == "C-screen" and not wanted:  # C0 makes no review call
        wanted = [a for a, arm in by_id.items() if arm["models"] or arm.get("panel")]
    if unknown := set(wanted) - by_id.keys():
        raise runner.RunnerError(f"no such arm: {', '.join(sorted(unknown))}")
    return [
        (arm_id, None)
        for arm_id in wanted
        if not set(by_id[arm_id]["models"]) & set(probed["excluded"])
    ]


BEFORE = {"B-screen": "A-screen", "B": "A", "C-screen": "A-screen", "C": "B"}


def _source(
    study: _Study, stage: str, summarizer: str, assembler: str
) -> dict[tuple[str, int], Path]:
    """The core run folders a stage reuses: a B stage and the C screen the chunk
    summaries of the reader, Stage C also the draft-1 of the B winner."""
    before = BEFORE[stage]
    found = [
        r
        for _, r in stagep.records(study.private, before)
        if not r["invalid"]
        and r["summarizer"] == summarizer
        and (before != "B" or (r["assembler"] == assembler and r["document"]))
    ]
    if before in ("A", "A-screen"):  # the reader's first run serves both repeats
        return {
            (r["case_id"], repeat): Path(r["run_dir"])
            for r in found
            if r["repeat"] == 1
            for repeat in (1, 2)
        }
    return {(r["case_id"], r["repeat"]): Path(r["run_dir"]) for r in found}


def _reader_repeats(
    study: _Study, case_ids: Sequence[str], arms: dict[str, Any]
) -> tuple[int, float | None, str]:
    """``(repeats the reader round needs, gap of the two averages, the reader)``. The
    second repeat runs only when the first leaves the readers less than ``CLOSE``
    apart; still closer after both, the tie rule of the plan names the reader."""
    records = [r for _, r in stagep.records(study.private, "A") if r["arm_id"] in arms]
    valid = {
        (r["arm_id"], r["case_id"], r["repeat"]): r for r in records if not r["invalid"]
    }
    runs = {
        n: [valid.get((arm, case, n)) for arm in arms for case in case_ids]
        for n in (1, 2)
    }
    if not all(runs[1]):
        return 1, None, ""
    if not all(r.get("scored") for r in valid.values()):
        raise runner.RunnerError(
            "run `eval score` first: whether the second repeat runs depends on it"
        )

    def apart(used: list[dict[str, Any]]) -> tuple[float, str]:
        means = {
            arm: statistics.fmean(r["kfr"] for r in used if r["arm_id"] == arm)
            for arm in arms
        }
        low, high = sorted(means, key=means.get)
        return means[high] - means[low], high

    gap, best = apart(runs[1])
    if round(gap, 6) >= CLOSE:
        return 1, gap, arms[best]["model"]
    if not all(runs[2]):
        return 2, gap, ""
    gap, best = apart(runs[1] + runs[2])
    if round(gap, 6) >= CLOSE:
        return 2, gap, arms[best]["model"]
    invalid = {
        arm: sum(len(r.get("invalid_calls", [])) for r in records if r["arm_id"] == arm)
        for arm in arms
    }
    best = min(arms, key=lambda a: (invalid[a], arms[a]["model"]))
    return 2, gap, arms[best]["model"]


def _unit_tokens(study: _Study, stage: str, model: str) -> int:
    """The table figure of one run. In the reader rounds it comes from the page trial:
    what the model's one call used, times the parts of a case, and a quarter for
    retries."""
    if stage in ("A-screen", "A"):
        path = study.folder / freeze.TRIAL_FILE
        body = json.loads(path.read_text(encoding="utf-8"))
        if tokens := body["models"].get(model, {}).get("input_tokens"):
            return tokens * CHUNKS[PLAN[stage][0]] * 5 // 4
    return TABLE_TOKENS[stage]


def _spoken(stage: str, tokens: float) -> str:
    return f"{stage}: {tokens / 1e6:.1f} million input tokens"


def _spent(study: _Study, stage: str) -> dict[str, int]:
    """What earlier runs of the stage used, and the projection it last stopped at."""
    path = study.folder / SPENT_FILE
    body = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {"tokens": 0, "stopped_at": 0} | body.get(stage, {})


def _note_spent(study: _Study, stage: str, **values: int) -> None:
    path = study.folder / SPENT_FILE
    body = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    body[stage] = _spent(study, stage) | values
    atomic_write(path, json.dumps(body, indent=2) + "\n")


def _needs(stage: str, tokens: float) -> str:
    return (
        f"{_spoken(stage, tokens)} projected: this step needs the coordinator's word "
        f"(--word-millions {int(tokens / 1e6) + 1})"
    )


def _may_start(
    stage: str, table: int, word: int, earlier: int = 0, stopped_at: int = 0
) -> None:
    """Refuse a step the coordinator has to allow first; ``word`` is in millions.
    ``earlier`` counts what the stage already used, and a stage that stopped itself
    starts again only with a word that covers its projection."""
    total = earlier + table
    if (word or stage in NEEDS_WORD or total > GATE_TOKENS) and word * 1e6 < total:
        raise runner.RunnerError(_needs(stage, total))
    if word * 1e6 < stopped_at:
        raise runner.RunnerError(
            f"it stopped itself before: {_needs(stage, stopped_at)}"
        )


def _must_stop(
    stage: str,
    table: int,
    projected: float,
    word: int,
    earlier: int = 0,
    lifted: bool = False,
) -> str:
    """Why the step ends here, or "". ``lifted``: the coordinator gave the word after a
    stop, so twice the table no longer ends it."""
    total = earlier + projected
    said = f"{_spoken(stage, total)} projected"
    if not lifted and projected > 2 * table:
        return f"{said}: more than twice the table's {table / 1e6:.1f} million"
    if total > _limit(word):
        return f"{said}: above {_limit(word) / 1e6:.0f} million, the most it may use"
    return ""


def _limit(word: int) -> float:
    """The most a stage may use: the coordinator's word, else 40 million."""
    return word * 1e6 if word else GATE_TOKENS


def _screen(
    study: _Study,
    arms: dict[str, Any],
    probed: dict[str, Any],
    word: int,
    reader: str,
) -> None:
    """The review-only screen: one reply per model and lens of a case serves every
    combination that seats that pair. Every seat gets the summaries ``reader`` made of
    the case in the A screen, so the screen makes no reader call."""
    case_ids = _cases(study, "C-screen")
    by_id = {a["arm_id"]: a for a in study.arms()["arms"]}
    before = [r for _, r in stagep.records(study.private, "C-screen")]
    if other := {r["summarizer"] for r in before} - {reader}:
        raise runner.RunnerError(
            f"the C screen already ran with the reader {', '.join(sorted(other))}"
        )
    done = {(r["arm_id"], r["case_id"]) for r in before if not r["invalid"]}
    have: dict[str, dict[tuple[str, str], dict[str, Any]]] = {}
    for review in (v | {"case": r["case_id"]} for r in before for v in r["reviews"]):
        if not review["invalid"]:
            pair = (review["model"], review["lens"])
            have.setdefault(review.pop("case"), {})[pair] = review
    todo = {
        case_id: {a: by_id[a] for a in arms if (a, case_id) not in done}
        for case_id in case_ids
    }
    todo = {case_id: chosen for case_id, chosen in todo.items() if chosen}
    sources = _source(study, "C-screen", reader, "")
    if lacking := [c for c in todo if (c, 1) not in sources]:
        raise runner.RunnerError(
            f"the A screen has no valid run of {reader} on {', '.join(lacking)}"
        )
    ids = ["support", "coverage", "operations", "support"]
    replies = {  # the calls still to be made: a kept reply is not asked again
        case_id: len(
            {(m, ids[i]) for a in chosen.values() for i, m in enumerate(a["models"])}
            - have.get(case_id, {}).keys()
        )
        + 3 * any(a.get("panel") for a in chosen.values())
        for case_id, chosen in todo.items()
    }
    table = TABLE_TOKENS["C-screen"] * sum(replies.values())
    spent = _spent(study, "C-screen")
    earlier, stopped_at = spent["tokens"], spent["stopped_at"]
    if todo:  # nothing left to run asks for no word
        _may_start("C-screen", table, word, earlier, stopped_at)
    lifted = bool(stopped_at) and word * 1e6 >= stopped_at
    one, ran, invalid, stopped, projected = study.runner(), 0, 0, "", 0.0
    for number, (case_id, chosen) in enumerate(todo.items()):
        try:
            records = one.screen(
                chosen,
                case_id,
                "C-screen",
                sources[case_id, 1],
                reader,
                have.get(case_id, {}),
            )
        finally:
            _note_spent(study, "C-screen", tokens=earlier + one.tokens)
        ran += len(records)
        invalid += sum(bool(r["invalid"]) for r in records)
        if number == 0:
            asked = max(replies[case_id], 1)
            projected = one.tokens * sum(replies.values()) / asked
            click.echo(_spoken("C-screen projection", projected), err=True)
            stopped = _must_stop("C-screen", table, projected, word, earlier, lifted)
        used = earlier + one.tokens
        if not stopped and used > _limit(word):
            stopped = f"{_spoken('C-screen', used)} used: above the most it may use"
        if number + 1 == len(todo):
            stopped = ""  # nothing is left, so nothing was stopped
        if stopped:
            at = int(max(earlier + projected, used))
            _note_spent(study, "C-screen", stopped_at=at)
            break
    _print(
        {
            "stage": "C-screen",
            "arms": sorted(arms),
            "ran": ran,
            "invalid": invalid,
            "excluded_models": probed["excluded"],
            "not_asked_after_a_limit": one.blocked,
            "input_tokens": one.tokens,
            "projected_input_tokens": int(projected),
            "stopped": stopped,
        }
    )


@_action(eval_group, "run")
@click.option("--stage", required=True, type=click.Choice(STAGES))
@click.option("--summarizer", default="", help="Model; for every stage after A.")
@click.option("--assembler", default="", help="Model; for C and F.")
@click.option("--arm", "wanted", multiple=True, help="Only these arms.")
@click.option(
    "--word-millions",
    "word",
    default=0,
    help="The coordinator's word: the most input tokens the stage may use, in "
    "millions, what it used before included.",
)
@click.option(
    "--runs",
    "runs_file",
    help="Stage P: JSON list of {arm_id, case_id, repeat, run_dir}.",
)
def run_cmd(
    study: _Study,
    stage: str,
    summarizer: str,
    assembler: str,
    wanted: tuple[str, ...],
    word: int,
    runs_file: str | None,
) -> None:
    """Run one stage. A unit that already has a valid record is not run again. The first
    case runs first, and the step stops itself when its projection is too high."""
    if stage == "0":
        _probe(study)
        return
    root = study.verify()
    probed = probes.require(study.folder)
    if stage == "P":
        if not runs_file:
            raise runner.RunnerError("Stage P needs --runs")
        entries = json.loads(Path(runs_file).read_text(encoding="utf-8"))
        _print(
            stagep.collect(study.folder, study.private, entries, study.arms()["arms"])
        )
        return
    if (stage in ("B-screen", "B", "C-screen", "C", "F") and not summarizer) or (
        stage in ("C", "F") and not assembler
    ):
        raise runner.RunnerError("give the winners: --summarizer (and --assembler)")
    for model in filter(None, (summarizer, assembler)):
        if model not in _sweep_models(study.arms()) or model in probed["excluded"]:
            raise runner.RunnerError(f"{model} is not a model of this study")

    if stage in ("C-screen", "C", "F") and probed.get("unavailable"):
        # the reviewer stages wait until Stage 0 could ask every model
        raise runner.RunnerError(
            "Stage 0 could not ask: " + ", ".join(probed["unavailable"])
        )
    arms = dict(_stage_arms(study, stage, wanted, probed))
    if stage in ("C", "F") and (
        kept := [
            a for a in arms if set(by_id_models(study, a)) & combos.KEPT_OUT.keys()
        ]
    ):
        raise runner.RunnerError(
            f"{', '.join(kept)} holds a model the command cannot seat: C-screen only"
        )
    if stage in ("C", "F") and (left_out := set(wanted) - arms.keys()):
        raise runner.RunnerError(
            "a model of these arms is excluded: " + ", ".join(sorted(left_out))
        )
    if not arms:
        raise runner.RunnerError("no arm to run")
    client = study.seam.client or runner.real_client()
    study = dataclasses.replace(study, seam=EvalSeam(client, study.package))
    if stage == "C-screen":
        _screen(study, arms, probed, word, summarizer)
        return
    repeats = PLAN[stage][2]
    case_ids = _cases(study, stage)
    decided: dict[str, Any] = {}
    if stage == "A":
        if len(arms) > 2:
            raise runner.RunnerError("Stage A compares two readers: give two --arm")
        repeats = 1  # one reader alone has nothing to be told apart from
        if len(arms) == 2:
            repeats, gap, reader = _reader_repeats(study, case_ids, arms)
            decided = {"repeats": repeats, "gap": gap, "reader": reader}
    source = _source(study, stage, summarizer, assembler) if stage in BEFORE else None
    if source == {}:
        raise runner.RunnerError("the stage before has no run to reuse")
    done = {
        (r["arm_id"], r["case_id"], r["repeat"], r["summarizer"], r["assembler"])
        for _, r in stagep.records(study.private, stage)
        if not r["invalid"]
    }
    seats = study.roles().seats
    units, skipped = [], []
    for repeat in range(1, repeats + 1):
        for case_id, arm_id in runner_env.run_order(root, repeat, case_ids, arms):
            swept = arms[arm_id]
            letter = stage.split("-")[0]
            reads = swept["model"] if letter == "A" else summarizer
            writes = swept["model"] if letter == "B" else assembler
            reads = reads or seats["summarizer"][0]
            writes = writes or seats["assembler"][0]
            if (arm_id, case_id, repeat, reads, writes) in done:
                continue
            if source is not None and (case_id, repeat) not in source:
                skipped.append([arm_id, case_id, repeat])
                continue
            units.append((arm_id, case_id, repeat, reads, writes))
    # the first case first: its real token use projects the rest
    units.sort(key=lambda u: (u[1], u[2]) != (case_ids[0], 1))
    first = (
        sum((u[1], u[2]) == (units[0][1], units[0][2]) for u in units) if units else 0
    )
    first = 1 if stage == "F" else first  # one case: the first combination projects
    table = sum(_unit_tokens(study, stage, unit[3]) for unit in units)
    spent = _spent(study, stage)
    earlier, stopped_at = spent["tokens"], spent["stopped_at"]
    if units:  # nothing left to run asks for no word
        _may_start(stage, table, word, earlier, stopped_at)
    lifted = bool(stopped_at) and word * 1e6 >= stopped_at

    blocked: dict[str, str] = {}
    ran, invalid, used, limited, stopped, projected = 0, 0, 0, [], "", 0.0
    for number, (arm_id, case_id, repeat, reads, writes) in enumerate(units, 1):
        arm = arms[arm_id]
        seated = arm["models"] if arm else by_id_models(study, arm_id)
        reuse = None if source is None else source[case_id, repeat]
        if stage == "F":  # readers and writer run once; the combinations share them
            reuse, failed = _shared_draft(study, case_id, reads, writes)
            if failed:
                stopped = (
                    "the shared draft failed, so every combination would get no draft: "
                    "tell the coordinator"
                )
                break
        # only the models this stage calls: a reused reader or writer is not asked
        calls_of = {"A": [reads], "B": [writes], "C": [writes, *seated]}
        asked = calls_of.get(stage.split("-")[0], [reads, writes, *seated])
        if stage == "F" and reuse:
            asked = [writes, *seated]
        if blocked.keys() & set(asked):
            limited.append([arm_id, case_id, repeat])
            continue
        one = study.runner(reads, writes)
        one.blocked = blocked
        try:
            record = one.run(
                arm_id,
                case_id,
                repeat,
                arm=arms[arm_id],
                stage=stage,
                source=reuse,
                until={"A": "map", "B": "draft"}.get(stage.split("-")[0], ""),
            )
        finally:
            used += one.tokens
            _note_spent(study, stage, tokens=earlier + used)
        ran += 1
        invalid += bool(record["invalid"])
        if number >= first:
            said = bool(projected)
            projected = used * len(units) / ran
            if not said:
                click.echo(_spoken(f"{stage} projection", projected), err=True)
            stopped = _must_stop(stage, table, projected, word, earlier, lifted)
        if not stopped and earlier + used > _limit(word):
            stopped = (
                f"{_spoken(stage, earlier + used)} used: above the most it may use"
            )
        if number == len(units):
            stopped = ""  # nothing is left, so nothing was stopped
        if stopped:
            _note_spent(study, stage, stopped_at=int(earlier + max(projected, used)))
            break
    _print(
        {
            "stage": stage,
            "arms": sorted(arms),
            "ran": ran,
            **decided,
            "invalid": invalid,
            "skipped_no_source": skipped,
            "excluded_models": probed["excluded"],
            "not_asked_after_a_limit": blocked,
            "skipped_after_a_limit": limited,
            "input_tokens": used,
            "projected_input_tokens": int(projected),
            "stopped": stopped,
        }
    )


def _shared_draft(
    study: _Study, case_id: str, reads: str, writes: str
) -> tuple[Path | None, bool]:
    """``(the F run to start from, True when the draft itself failed)``."""
    same = [
        r
        for _, r in stagep.records(study.private, "F")
        if (r["case_id"], r["summarizer"], r["assembler"]) == (case_id, reads, writes)
    ]
    kept = (Path(r["run_dir"]) / runner.AT_DRAFT for r in same)
    if found := next((p for p in kept if (p / "draft-1.md").is_file()), None):
        return found, False
    # a valid run with no kept draft: the writer's own result was no draft
    return None, any(not r["invalid"] for r in same)


def by_id_models(study: _Study, arm_id: str) -> list[str]:
    return next(a["models"] for a in study.arms()["arms"] if a["arm_id"] == arm_id)


# ---- score and report ---------------------------------------------------------


def _text_at(log: Path, ln: int) -> str:
    content = json.loads(log.read_text(encoding="utf-8").splitlines()[ln - 1])[
        "message"
    ]["content"]
    if isinstance(content, str):
        return content
    return " ".join(b["text"] for b in content if b.get("type") == "text")


def _why_items(record: dict[str, Any], private: Path) -> dict[str, tuple[str, str]]:
    """The statement pairs a literal marker cannot score: for each DECISION and
    RULED_OUT fact the log statement and the document line that names it."""
    folder = private / "cases" / record["case_id"]
    key = json.loads((folder / "key.json").read_text(encoding="utf-8"))
    lines = Path(record["document"]).read_text(encoding="utf-8").splitlines()
    items = {}
    for n, fact in enumerate(key["key_facts"]):
        if fact["class"] not in ("DECISION", "RULED_OUT"):
            continue
        if note := next((x for x in lines if fact["marker"] in x), None):
            items[str(n)] = (_text_at(folder / "log.jsonl", fact["ln"]), note)
    return items


def _score_reviews(record: dict[str, Any], private: Path) -> None:
    """Which missing facts each reviewer reply named, or only pointed at by line."""
    if not record.get("reviews"):
        return
    key_path = private / "cases" / record["case_id"] / "key.json"
    key = json.loads(key_path.read_text(encoding="utf-8"))
    for review in record["reviews"]:
        review["facts"] = score.review_facts(
            Path(review["file"]).read_text(encoding="utf-8"),
            key,
            Path(review["draft"]).read_text(encoding="utf-8"),
        )


@_action(eval_group, "score")
def score_cmd(study: _Study) -> None:
    """Score every unscored run: the scorer, then the two judges on the why clauses.
    Only a judge pair that Stage 0 checked rates."""
    root = study.verify()
    probed = probes.require(study.folder)
    roles = study.roles()
    classes = roles.tiers["classes"]
    arms = study.arms()
    by_id = {a["arm_id"]: a for a in arms["arms"]}
    models = _free_models(arms, probed["excluded"])
    one = None
    scored = 0
    for path, record in stagep.records(study.private):
        if record.get("scored"):
            continue
        _score_reviews(record, study.private)
        if record["stage"] == "C-screen":  # replies only: there is no document
            record["scored"] = True
            atomic_write(path, json.dumps(record, indent=2) + "\n")
            scored += 1
            continue
        record = stagep.score_run(record, study.private)
        # judges rate Stage C and the full size only. C1 alone goes unrated there; any
        # other such run without two judges stops the scoring
        rated = record["stage"] in ("C", "F") and record["arm_id"] != report.UNRATED_ARM
        if rated and record["document"] and not record["invalid"]:
            if items := _why_items(record, study.private):
                arm = by_id.get(record["arm_id"], {})
                reviewed = sum(record["reviewers"], [])
                barred = {record["assembler"], *_panel(arm, roles), *reviewed}
                pair = _judges(barred, models, classes)
                name = "+".join(pair)
                if name not in probed["judges"]:
                    raise judge.JudgeError(f"judges {name} were not checked in Stage 0")
                one = one or study.runner()
                unit = one.side_unit(record["arm_id"], root, record["label"])

                def ask(model: str, prompt: str, unit: Any = unit) -> str | None:
                    return one.answer(unit, "judge", "judge", model, prompt)

                record["ratings"] = judge.rate(
                    items, pair, ask, barred=barred, classes=classes
                )
        atomic_write(path, json.dumps(record, indent=2) + "\n")
        scored += 1
    _print({"scored": scored})


@_action(eval_group, "report")
@click.option(
    "--stage", default="C", type=click.Choice([s for s in STAGES if s in PLAN])
)
def report_cmd(study: _Study, stage: str) -> None:
    """Write scores.json and report-public.md: Stage C in the study folder, any other
    stage in its own folder under it. The reviewer stages also get reviewers.md."""
    root = study.verify()
    runs = [r for _, r in stagep.records(study.private, stage)]
    if not runs:
        raise report.ReportError("the stage has no run")
    if not all(r.get("scored") for r in runs):
        raise report.ReportError("a run is not scored: run `eval score` first")
    folder = study.folder if stage == "C" else study.folder / stage
    if any(r.get("reviews") for r in runs):
        report.write_reviewers(folder, runs)
    if any(r.get("writer_opened") for r in runs):
        report.write_writers(folder, runs)
    if stage == "C-screen":
        _print({"stage": stage, "report": str(folder / report.REVIEWERS_FILE)})
        return
    labels = {r["label"] for r in runs}
    rows = [
        row
        for row in calls.read_calls(study.private / runner.ROWS_FILE)
        if row["run_id"] in labels
    ]
    body = report.write_report(
        folder,
        runs,
        rows,
        budget=study.roles().budget,
        freeze_root=root,
        # the reader round runs its second repeat only for two close readers
        planned=len(_cases(study, stage))
        * (max(r["repeat"] for r in runs) if stage == "A" else PLAN[stage][2]),
        screen=stage.endswith("-screen"),
    )
    if stage == "pilot":
        path = folder / "report-public.md"
        atomic_write(
            path, "Pilot: harness check only, not ranked.\n\n" + path.read_text("utf-8")
        )
    _print(
        {
            "stage": stage,
            "report": str(folder / "report-public.md"),
            "labels": {a: v["label"] for a, v in body["arms"].items()},
        }
    )
