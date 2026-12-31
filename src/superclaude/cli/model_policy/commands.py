"""``superclaude model-policy``: decide what to do with newly listed models."""

from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path

import click

from superclaude.cli.model_policy import lookup, policy, refresh

_TIERS_PAGE = (
    Path(__file__).resolve().parents[2] / "skills/ccsession-tag/MODEL-TIERS.md"
)
_FILE = click.Path(exists=True, dir_okay=False, path_type=Path)


def _rows(data: object, key: str) -> list[dict]:
    """``data[key]`` as a list of records that each name an upstream ID."""
    rows = data.get(key) if isinstance(data, dict) else None
    if not isinstance(rows, list) or not all(
        isinstance(row, dict)
        and isinstance(row.get("upstream_id"), str)
        and row["upstream_id"]
        for row in rows
    ):
        raise ValueError(f"the file has no usable {key!r} list")
    return rows


def _load(path: Path, schema: str) -> dict:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != schema:
        raise ValueError(f"{path.name} is not a {schema} file")
    return data


def _earlier(path: Path | None) -> dict[str, dict]:
    """Records of an earlier run by upstream ID, the carried ones included."""
    if path is None:
        return {}
    data = _load(path, "model-decisions/1")
    rows = _rows(data, "results")
    if "carried" in data:
        rows = _rows(data, "carried") + rows
    if not all(isinstance(row.get("availability"), dict | None) for row in rows):
        raise ValueError(f"{path.name} holds a malformed availability result")
    return {row["upstream_id"]: row for row in rows}


def _write(path: Path, data: dict) -> None:
    handle, name = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as stream:
            json.dump(data, stream, indent=2)
            stream.write("\n")
        os.replace(name, path)
    finally:
        Path(name).unlink(missing_ok=True)


def _decide(candidates: Path, previous: Path | None, tiers_page: Path) -> dict:
    import httpx  # loaded on use: the CLI must not pull it in

    base = os.environ.get("MODEL_WATCH_GATEWAY_URL", "")
    key = os.environ.get("MODEL_WATCH_API_KEY", "")
    if not base or not key:
        raise ValueError("set MODEL_WATCH_GATEWAY_URL and MODEL_WATCH_API_KEY")
    lookup.check_gateway(base)
    listed = _load(candidates, "gateway-model-candidates/1")
    ids = list(dict.fromkeys(r["upstream_id"] for r in _rows(listed, "candidates")))
    earlier = _earlier(previous)
    page = policy.read_tiers(tiers_page.read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc)
    at = now.isoformat(timespec="seconds").replace("+00:00", "Z")
    known = {*page.placed, *page.retired}

    # No environment proxy: the request must reach the configured gateway itself.
    with httpx.Client(timeout=30, trust_env=False) as gateway:
        availability = {
            model_id: lookup.probe(
                gateway,
                base,
                key,
                model_id,
                earlier.get(model_id, {}).get("availability"),
                at,
                known,
            )
            for model_id in ids
            if not policy.not_eligible(model_id, page)
        }

    # A second client: the public pages never see the gateway key.
    with httpx.Client(timeout=30) as public:

        def read_page(model_id: str) -> lookup.ModelPage | None:
            try:
                return lookup.fetch_model_page(public, model_id, now.date().isoformat())
            except lookup.LookupFailed as exc:
                click.echo(f"{model_id}: page not read: {exc}", err=True)
                return None

        results = policy.decide(ids, page, availability, read_page)

    output = {
        "schema": "model-decisions/1",
        "parent": policy.PARENT,
        "results": results,
    }
    carried = [row for model_id, row in earlier.items() if model_id not in ids]
    if carried:
        output["carried"] = carried
    return output


@click.group("model-policy")
def model_policy_group() -> None:
    """Placement decisions for newly listed gateway models."""


@model_policy_group.command("decide")
@click.option("--candidates", type=_FILE, required=True, help="Monitor candidate file.")
@click.option(
    "--out",
    type=click.Path(dir_okay=False, path_type=Path),
    required=True,
    help="Where to write the decision records.",
)
@click.option("--previous", type=_FILE, help="Decision file of an earlier run.")
@click.option(
    "--tiers-page",
    type=_FILE,
    default=_TIERS_PAGE,
    help="Tier page to read (default: the packaged one).",
)
def decide_command(
    candidates: Path, out: Path, previous: Path | None, tiers_page: Path
) -> None:
    """Write one decision record per candidate.

    Sends one tiny request to $MODEL_WATCH_GATEWAY_URL with $MODEL_WATCH_API_KEY
    for each eligible candidate, then reads public model pages. Changes no tier.
    """
    try:
        output = _decide(candidates, previous, tiers_page)
        _write(out, output)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    for record in output["results"]:
        click.echo(f"{record['upstream_id']}: {record['action']} ({record['reason']})")


@model_policy_group.command("refresh-evidence")
@click.option(
    "--out",
    type=click.Path(dir_okay=False, path_type=Path),
    required=True,
    help="Where to write the evidence document.",
)
@click.option(
    "--tiers-page",
    type=_FILE,
    default=_TIERS_PAGE,
    help="Tier page to read (default: the packaged one).",
)
def refresh_evidence_command(out: Path, tiers_page: Path) -> None:
    """Write current score evidence for every current row of the score table.

    Reads public model pages only: no gateway, no key. Changes no tier and
    releases no hold.
    """
    import httpx  # loaded on use: the CLI must not pull it in

    today = datetime.now(timezone.utc).date().isoformat()
    try:
        if out.resolve() in (tiers_page.resolve(), _TIERS_PAGE.resolve()):
            raise ValueError("--out must not be the tier page")
        text = tiers_page.read_text(encoding="utf-8")
        with httpx.Client(timeout=30) as public:
            document = refresh.build(
                text, lambda slug: lookup.fetch_page(public, slug, today), today
            )
        _write(out, document)
    except (OSError, ValueError) as exc:
        raise click.ClickException(str(exc)) from exc
    rows = document["rows"]
    unread = sum(row["lookup"]["outcome"] != "read" for row in rows)
    state = "complete" if document["complete"] else "incomplete"
    click.echo(f"{len(rows)} rows, {unread} unreadable: {state}")
