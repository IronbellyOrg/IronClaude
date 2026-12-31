"""`superclaude review manifest`: init, advance and validate the coordinator-owned panel manifest.

The manifest is <out>/panel/manifest.json (see review/manifest.py for the contract). `init` freezes a run (or resumes
it: the same frozen fields reuse the manifest, a changed input tree or policy starts a new invocation), `advance`
commits the next stage or records one reviewer attempt, `validate` checks the file.
"""

from __future__ import annotations

import json
from contextlib import nullcontext
from pathlib import Path

import click
import yaml

from superclaude.cli.review import identity as idn
from superclaude.cli.review import identity_cmd
from superclaude.cli.review import manifest as mf
from superclaude.cli.review import panel as pnl


def _path(out: str) -> Path:
    return Path(out) / "panel" / "manifest.json"


def _fail(exc: Exception) -> click.ClickException:
    return click.ClickException(f"{type(exc).__name__}: {exc}")


def _load_valid(path: Path) -> dict:
    """A manifest a command may change: it must load and pass `mf.validate`."""
    manifest = mf.load(path)
    errors = mf.validate(manifest)
    if errors:
        raise mf.Invalid("; ".join(errors))
    return manifest


def _read_json(path: str, what: str) -> dict:
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise click.ClickException(f"cannot read {what} {path}: {exc}") from exc
    if not isinstance(data, dict):
        raise click.ClickException(f"{what} {path} must be a JSON object")
    return data


def _resolved_ids(out: str, manifest: dict) -> frozenset[str] | None:
    """The reviewer_id values of the reviewers a panel run kept: the first `reviewers_resolved` entries of
    <out>/panel/resolution.json (the saved resolution may list more than the run retains). None when the file is absent
    or the manifest has no count yet; a file that is there but cannot supply that many ids is refused."""
    if manifest.get("t2_engine_effective") != "panel":
        return None
    n = manifest.get("reviewers_resolved")
    if isinstance(n, bool) or not isinstance(n, int) or n < 1:
        return None
    path = Path(out) / "panel" / "resolution.json"
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise mf.Invalid(f"cannot read {path}: {exc}") from exc
    try:
        rows = json.loads(text).get("reviewers")
    except (ValueError, AttributeError):
        rows = None
    ids = [
        r.get("reviewer_id") if isinstance(r, dict) else None
        for r in (rows if isinstance(rows, list) else [])[:n]
    ]
    if (
        len(ids) < n
        or not all(isinstance(i, str) and i for i in ids)
        or len(set(ids)) < n
    ):
        raise mf.Invalid(
            f"{path} must list {n} reviewers, one reviewer_id each (the reviewers_resolved count of the manifest); "
            f"it gives {len(ids)} usable entries"
        )
    return frozenset(ids)


def _identity_row(manifest: dict, attempt: dict, resolution: dict) -> dict:
    """The usage-log row of one recorded attempt, made from what the manifest holds."""
    seat = idn.seat_of(resolution, attempt["reviewer_id"])
    number = attempt["attempt_id"]
    return idn.telemetry_row(
        run_id=manifest["run_id"],
        step=idn.REFLECT_STEP,
        round_=manifest["invocation"],
        reviewer_id=attempt["reviewer_id"],
        attempt=int(number) if number.isdigit() else number,
        record=attempt["identity"],
        resolution=resolution,
        seat=seat,
        launch=idn.launch_name(seat),
    )


def _record_identity(
    out: str,
    manifest: dict,
    attempt: dict,
    agent_id: str | None,
    failure_reason: str | None,
) -> bool:
    """Give one collected attempt its identity record; True when the manifest changed.

    The first stored record is final: a repeat reads no log, and another agent id is an error.
    The record sits outside the attempt's payload hash.
    """
    held = attempt.get("identity")
    if held is not None:
        if agent_id and agent_id != held.get("agent_id"):
            raise idn.IdentityError(
                f"{attempt['reviewer_id']!r} already has an identity record for another agent id"
            )
        return False
    if agent_id and any(
        a["reviewer_id"] != attempt["reviewer_id"]
        and (a.get("identity") or {}).get("agent_id") == agent_id
        for a in manifest["attempts"]
    ):
        raise idn.IdentityError(
            f"agent id {agent_id!r} already belongs to another reviewer"
        )
    resolution = idn.read_resolution(Path(out) / "panel" / "resolution.json")
    seat = idn.seat_of(resolution, attempt["reviewer_id"])
    attempt["identity"] = idn.observe(
        (seat or {}).get("model") or "",
        agent_id,
        idn.require_same_tiers(resolution, pnl.load_tiers()),
        seat=seat,
        failure_reason=failure_reason,
    )
    return True


def _missing_rows(out: str, manifest: dict, attempts: list[dict]) -> list[dict]:
    """The usage-log rows these recorded attempts still lack; raises on a conflicting row."""
    resolution = idn.read_resolution(Path(out) / "panel" / "resolution.json")
    stored = idn.read_rows(out, manifest["run_id"])
    missing: list[dict] = []
    for attempt in attempts:
        if attempt["stage"] == "collected" and attempt.get("identity"):
            row = _identity_row(manifest, attempt, resolution)
            if idn.row_is_new([*stored, *missing], row):
                missing.append(row)
    return missing


def _require_records(out: str, manifest: dict, result_dir: Path) -> None:
    """A panel run publishes only when `review identity check` finds nothing missing.

    `result_dir` holds the result file that is being published.
    """
    contract = result_dir / "return-contract.yaml"
    result = identity_cmd.run_check(
        out, manifest["run_id"], contract=contract if contract.is_file() else None
    )
    if not result["ok"]:
        gaps = "; ".join(f"{g['what']} (run: {g['repair']})" for g in result["gaps"])
        raise click.ClickException(f"cannot publish, model records are missing: {gaps}")


def _tree_sha(snapshot: Path) -> str:
    try:
        data = yaml.safe_load(snapshot.read_text(encoding="utf-8"))
    except (OSError, ValueError, yaml.YAMLError) as exc:
        raise click.ClickException(f"cannot read snapshot {snapshot}: {exc}") from exc
    for scope in (data, data.get("input_snapshot") if isinstance(data, dict) else None):
        if isinstance(scope, dict) and isinstance(scope.get("input_tree_sha256"), str):
            return scope["input_tree_sha256"]
    raise click.ClickException(f"{snapshot} has no input_tree_sha256")


@click.group(name="manifest")
def command() -> None:
    """Initialise, advance and validate the panel run manifest."""


@command.command("init")
@click.option(
    "--out",
    required=True,
    type=click.Path(file_okay=False),
    help="Reflect output directory.",
)
@click.option("--run-id", required=True)
@click.option(
    "--snapshot",
    required=True,
    type=click.Path(exists=True, dir_okay=False),
    help="artifacts/input-snapshot.yaml.",
)
@click.option("--template-sha256", required=True)
@click.option("--tiers-sha256", required=True)
@click.option("--brief-template-sha256", required=True)
@click.option(
    "--schema-id",
    "schema_ids",
    required=True,
    multiple=True,
    help="A schema id in force; repeatable.",
)
@click.option("--t2-engine-requested", required=True, type=click.Choice(mf.ENGINES))
@click.option("--t2-engine-effective", required=True, type=click.Choice(mf.ENGINES))
@click.option(
    "--author-class",
    default=None,
    help="The model class of the author of the work under review, when known.",
)
def init_cmd(
    out,
    run_id,
    snapshot,
    template_sha256,
    tiers_sha256,
    brief_template_sha256,
    schema_ids,
    t2_engine_requested,
    t2_engine_effective,
    author_class,
) -> None:
    """Freeze a run in <out>/panel/manifest.json, or resume the one that is there."""
    snap = Path(snapshot)
    frozen = {
        "snapshot_ref": snapshot,
        "snapshot_sha256": mf.sha256_file(snap),
        "input_tree_sha256": _tree_sha(snap),
        "template_sha256": template_sha256,
        "tiers_sha256": tiers_sha256,
        "brief_template_sha256": brief_template_sha256,
        "schema_ids": list(schema_ids),
    }
    path = _path(out)
    # the lock `advance` takes, held from load to save so that no record written between is lost
    with idn.locked(out):
        try:
            if path.exists():
                current = _load_valid(path)
                manifest, new = mf.resume(
                    current,
                    frozen=frozen,
                    run_id=run_id,
                    engine_requested=t2_engine_requested,
                    engine_effective=t2_engine_effective,
                )
                result = "new-invocation" if new else "reused"
            else:
                manifest = mf.new_manifest(
                    run_id=run_id,
                    frozen=frozen,
                    engine_requested=t2_engine_requested,
                    engine_effective=t2_engine_effective,
                )
                result = "created"
            if author_class:  # beside the frozen fields: it changes no reuse decision
                manifest["author_class"] = author_class.lower()
            if result != "reused" or author_class:
                mf.save(path, manifest)
        except mf.ManifestError as exc:
            raise _fail(exc) from exc
    click.echo(
        json.dumps(
            {
                "result": result,
                "state": manifest["state"],
                "invocation": manifest["invocation"],
            },
            sort_keys=True,
        )
    )


@command.command("advance")
@click.option("--out", required=True, type=click.Path(file_okay=False))
@click.option("--stage", required=True, type=click.Choice([*mf.STATES[1:], mf.FAILED]))
@click.option(
    "--payload",
    default=None,
    type=click.Path(exists=True, dir_okay=False),
    help="JSON payload: {outputs: {name: sha256}, ...}.",
)
@click.option(
    "--reviewer-id",
    default=None,
    help="With --attempt-id and --completion: record one reviewer attempt.",
)
@click.option("--attempt-id", default=None)
@click.option("--completion", default=None, type=click.Choice(mf.COMPLETIONS))
@click.option(
    "--publish-from",
    default=None,
    type=click.Path(exists=True, file_okay=False),
    help="published only: stage REPORT.md, return-contract.yaml and audit.log from this directory with temporaries and renames.",
)
@click.option(
    "--report-draft",
    default=None,
    type=click.Path(dir_okay=False),
    help="published only: take the report from this draft (an allowed name such as REPORT.md.draft inside --out, or inside --publish-from) and create REPORT.md from it by rename.",
)
@click.option("--reason", default=None, help="With --stage failed.")
@click.option(
    "--agent-id",
    default=None,
    help="A collected attempt of a panel run: the id of the started reviewer. Its answering model is read from the proxy log.",
)
@click.option(
    "--failure-reason",
    default=None,
    help="A collected attempt of a panel run: a short code for why it failed, such as agent_type_not_found.",
)
def advance_cmd(
    out,
    stage,
    payload,
    reviewer_id,
    attempt_id,
    completion,
    publish_from,
    report_draft,
    reason,
    agent_id,
    failure_reason,
) -> None:
    """Commit the next stage, record a reviewer attempt, or mark the run failed.

    `--stage published` without --publish-from and without a payload `outputs` map hashes the three files already
    in --out and rewrites nothing (shadow mode: the legacy writers stay authoritative); a payload `outputs` map is
    recorded as given. `--report-draft` supplies REPORT.md from an allowed draft name: without --publish-from the
    draft is renamed to <out>/REPORT.md first; with it the draft's bytes replace <publish-from>/REPORT.md.
    """
    if report_draft and stage != "published":
        raise click.UsageError("--report-draft goes with --stage published")
    path = _path(out)
    # no manifest: the load below says so, and nothing is created
    with idn.locked(out) if path.is_file() else nullcontext():
        try:
            manifest = _load_valid(path)
            body = _read_json(payload, "payload") if payload else {}
            changed = True
            rows: list[dict] = []
            identity_call = (
                bool(reviewer_id or attempt_id or completion)
                and stage == "collected"
                and manifest["t2_engine_effective"] == "panel"
            )
            if (
                agent_id is not None or failure_reason is not None
            ) and not identity_call:
                raise click.ClickException(
                    "--agent-id and --failure-reason go with a reviewer attempt of --stage collected under the "
                    "effective engine panel; no identity is written"
                )
            if (
                stage == "published"
                and manifest["t2_engine_effective"] == "panel"
                and not (reviewer_id or attempt_id or completion)
            ):
                # before any publish branch writes a file
                _require_records(out, manifest, Path(publish_from or out))
            if stage == mf.FAILED:
                mf.fail(manifest, reason or "unspecified")
            elif reviewer_id or attempt_id or completion:
                if not (reviewer_id and attempt_id and completion):
                    raise click.ClickException(
                        "--reviewer-id, --attempt-id and --completion go together"
                    )
                changed = mf.record_attempt(
                    manifest,
                    stage,
                    reviewer_id,
                    attempt_id,
                    completion,
                    body,
                    allowed_ids=_resolved_ids(out, manifest),
                )
                if identity_call:
                    attempt = next(
                        a
                        for a in manifest["attempts"]
                        if (a["stage"], a["reviewer_id"], a["attempt_id"])
                        == (stage, reviewer_id, attempt_id)
                    )
                    if _record_identity(
                        out, manifest, attempt, agent_id, failure_reason
                    ):
                        changed = True
                    rows = _missing_rows(out, manifest, [attempt])
            elif stage == "published" and report_draft and not publish_from:
                result = mf.publish_report_draft(Path(out), Path(report_draft), path)
                click.echo(
                    json.dumps({"result": result, "state": "published"}, sort_keys=True)
                )
                return
            elif stage == "published" and publish_from:
                contents = {
                    n: (Path(publish_from) / n).read_bytes()
                    for n in mf.PUBLISH_FILES
                    if not (report_draft and n == "REPORT.md")
                }
                if report_draft:
                    contents["REPORT.md"] = mf.read_report_draft(
                        Path(report_draft), Path(publish_from)
                    )
                before = manifest["state"]
                mf.publish_files(Path(out), contents, path)
                click.echo(
                    json.dumps(
                        {
                            "result": "advanced" if before != "published" else "noop",
                            "state": "published",
                        },
                        sort_keys=True,
                    )
                )
                return
            else:
                if stage == "published" and "outputs" not in body:
                    body = {**body, "outputs": mf.hash_published_files(Path(out))}
                expected = (
                    _resolved_ids(out, manifest) if stage == "collected" else None
                )
                if stage == "collected" and manifest["t2_engine_effective"] == "panel":
                    # a stop between the two writes is repaired before the stage closes
                    for row in _missing_rows(out, manifest, manifest["attempts"]):
                        idn.append_row(out, row)
                changed = mf.advance_stage(
                    manifest,
                    stage,
                    body,
                    expected_ids=expected,
                    require_identity=True,
                )
            if changed:
                mf.save(path, manifest)
            for (
                row
            ) in rows:  # after the manifest, so a repeat can write a row a stop lost
                idn.append_row(out, row)
        except (mf.ManifestError, idn.IdentityError) as exc:
            raise _fail(exc) from exc
        except OSError as exc:
            raise click.ClickException(str(exc)) from exc
    click.echo(
        json.dumps(
            {"result": "advanced" if changed else "noop", "state": manifest["state"]},
            sort_keys=True,
        )
    )


@command.command("validate")
@click.option("--out", required=True, type=click.Path(file_okay=False))
@click.option(
    "--require-published",
    is_flag=True,
    help="Also fail unless the state is published (a reader's view).",
)
def validate_cmd(out, require_published) -> None:
    """Check <out>/panel/manifest.json; exit 0 when valid, 1 when not."""
    path = _path(out)
    try:
        manifest = mf.load(path)
    except mf.ManifestError as exc:
        click.echo(f"{path}: {exc}")
        raise SystemExit(1) from exc
    errors = mf.validate(manifest)
    if require_published and manifest.get("state") != "published":
        errors.append(f"state is {manifest.get('state')!r}, not 'published'")
    for err in errors:
        click.echo(f"{path}: {err}")
    if errors:
        raise SystemExit(1)
    click.echo(f"{path}: valid manifest (state {manifest['state']})")
