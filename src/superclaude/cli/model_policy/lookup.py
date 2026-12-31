"""Network reads of the classifier, each over an ``httpx.Client`` the caller passes."""

from __future__ import annotations

import ipaddress
import json
import math
import re
import socket
from collections.abc import Collection
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING
from urllib.parse import urlsplit

if TYPE_CHECKING:
    import httpx

PAGE_BASE = "https://artificialanalysis.ai/models/"
PASSING = ("too_many_requests", "server_error", "timeout", "connection_error")
OUTCOMES = PASSING + ("answered", "substituted", "no_served_id", "refused")
MAX_ATTEMPTS = 3
_CHUNK = re.compile(r'self\.__next_f\.push\(\[1,("[^"\\]*(?:\\.[^"\\]*)*")\]\)')
_CURRENT = re.compile(
    r"Artificial Analysis Intelligence Index v(\d+(?:\.\d+)*) incorporates"
)
_NAMED = re.compile(r"Intelligence Index v(\d+(?:\.\d+)*)")
# Addresses earlier evidence proved; some differ from what the ID would give.
ADDRESSES = json.loads(
    Path(__file__).with_name("page_addresses.json").read_text(encoding="utf-8")
)


class LookupFailed(Exception):
    """The page could not be read. It says nothing about what is published."""


@dataclass(frozen=True)
class Entry:
    """One effort level's published values; an unpublished one is ``"n/a"``."""

    effort: str
    scores: dict[str, float | str]
    price_per_million: dict[str, float | str]
    context_window_tokens: int | str


@dataclass(frozen=True)
class ModelPage:
    edition: str  # e.g. "v5.1"
    source: str  # the address read
    read: str  # date the caller read it
    default: Entry  # the entry whose slug is the model's own
    by_effort: dict[str, Entry]  # the default and its effort variants


def page_slug(model_id: str) -> str:
    """Page address part for an ID: the proven one, else derived from the ID
    (lower case, ``.`` written ``-``)."""
    for entry in ADDRESSES:
        if entry["model_id"] == model_id:
            return entry["slug"]
    slug = model_id.lower().replace(".", "-")
    if not re.fullmatch(r"[a-z0-9-]+", slug):
        raise LookupFailed("the ID cannot be a page address")
    return slug


def _number(value: object, scale: float = 1.0, digits: int | None = None):
    if value is None:
        return "n/a"
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise LookupFailed("unexpected value type on the page")
    if not math.isfinite(value):
        raise LookupFailed("a number on the page is not finite")
    scaled = value * scale
    if digits is None:
        return scaled
    return int(scaled + 0.5) if digits == 0 else round(scaled, digits)


def _effort(model: dict) -> str:
    label = (model.get("effort") or {}).get("label") or "default"
    if not isinstance(label, str):
        raise LookupFailed("unexpected effort label on the page")
    return label


def _is_own_or_variant(model: dict, slug: str) -> bool:
    """The model's entry, or one whose slug is ``<slug>-<effort label>``."""
    own = model.get("slug")
    if own == slug:
        return True
    if not isinstance(own, str) or not own.startswith(f"{slug}-"):
        return False
    return own == f"{slug}-{_effort(model).lower()}"


def _entry(model: dict) -> Entry:
    return Entry(
        effort=_effort(model),
        scores={
            "intelligence_index": _number(model.get("intelligenceIndex"), digits=0),
            "hle_diamond": _number(model.get("hleDiamond"), 100, 1),
            "terminal_bench_4_0": _number(model.get("terminalBench40"), 100, 1),
            "terminal_bench_4_1": _number(model.get("terminalBench41"), 100, 1),
        },
        price_per_million={
            "input": _number(model.get("price1mInputTokens")),
            "cached_input": _number(model.get("cacheHitPrice")),
            "output": _number(model.get("price1mOutputTokens")),
        },
        context_window_tokens=_number(model.get("contextWindowTokens"), digits=0),
    )


def _edition(text: str, default: Entry) -> str:
    found = _CURRENT.search(text)
    if found:
        return f"v{found[1]}"
    # A page with no intelligence score lacks that sentence.
    named = _NAMED.findall(text)
    if default.scores["intelligence_index"] == "n/a" and named:
        newest = max(named, key=lambda v: tuple(int(p) for p in v.split(".")))
        return f"v{newest}"
    raise LookupFailed("no index edition on the page")


def parse_model_page(html: str, slug: str, source: str, read: str) -> ModelPage:
    """Read one model and its effort variants out of a page's embedded data."""
    try:
        data = "".join(json.loads(chunk) for chunk in _CHUNK.findall(html))
        marker = re.search(r'"initialModels":\s*', data)
        if not marker:
            raise LookupFailed("the page has no model data")
        models, _ = json.JSONDecoder().raw_decode(data, marker.end())
        found = {m["slug"]: _entry(m) for m in models if _is_own_or_variant(m, slug)}
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        OverflowError,
        RecursionError,
    ) as exc:
        raise LookupFailed("the page data could not be read") from exc
    if slug not in found:
        raise LookupFailed("the page has no entry for this model")
    default = found[slug]
    by_effort = {entry.effort: entry for entry in found.values()}
    by_effort[default.effort] = default
    return ModelPage(_edition(html + data, default), source, read, default, by_effort)


def fetch_model_page(client: httpx.Client, model_id: str, read: str) -> ModelPage:
    """Read the published page of ``model_id``; an unreadable or unexpected page
    is a ``LookupFailed``."""
    return fetch_page(client, page_slug(model_id), read)


def fetch_page(client: httpx.Client, slug: str, read: str) -> ModelPage:
    """Read the published page at ``slug``."""
    import httpx  # loaded on use: the CLI must not pull it in

    url = PAGE_BASE + slug
    try:
        response = client.get(url, follow_redirects=False)
    except httpx.HTTPError as exc:
        raise LookupFailed(f"request failed: {type(exc).__name__}") from exc
    if response.status_code != 200:
        raise LookupFailed(f"HTTP {response.status_code}")
    return parse_model_page(response.text, slug, url, read)


def check_gateway(base_url: str) -> str:
    """The gateway address without a trailing slash; a loopback host is refused."""
    parts = urlsplit(base_url)
    host = (parts.hostname or "").rstrip(".")
    if parts.scheme not in ("http", "https") or not host:
        raise ValueError("the gateway address must be an http or https URL")
    if _is_loopback(host):
        raise ValueError(
            "a loopback gateway is refused: it may answer with another model"
        )
    return base_url.rstrip("/")


def _is_loopback(host: str) -> bool:
    if host == "localhost" or host.endswith(".localhost"):
        return True
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        try:
            # Short and numeric spellings such as "127.1" or "2130706433".
            address = ipaddress.ip_address(socket.inet_aton(host))
        except OSError:
            return False
    address = getattr(address, "ipv4_mapped", None) or address
    return address.is_loopback or address.is_unspecified


def probe(
    client: httpx.Client,
    base_url: str,
    api_key: str,
    model_id: str,
    previous: dict | None,
    at: str,
    known_ids: Collection[str] = (),
) -> dict:
    """One tiny request for ``model_id``, unless its earlier result is final.

    ``known_ids`` are the trusted IDs a substituted reply may be recorded as.
    """
    import httpx  # loaded on use: the CLI must not pull it in

    attempt = 1
    if previous and previous.get("requested_id") == model_id:
        earlier = _reuse(previous, model_id, known_ids)
        if earlier["outcome"] not in PASSING or earlier["attempt"] >= MAX_ATTEMPTS:
            return earlier
        attempt = earlier["attempt"] + 1
    base = check_gateway(base_url)
    served = None
    try:
        response = client.post(
            f"{base}/v1/chat/completions",
            headers={"Authorization": f"Bearer {api_key}"},
            json={
                "model": model_id,
                "messages": [{"role": "user", "content": "Reply with OK."}],
                "max_tokens": 16,
            },
            follow_redirects=False,
        )
    except httpx.TimeoutException:
        outcome = "timeout"
    except httpx.HTTPError:
        outcome = "connection_error"
    else:
        outcome, served = _classify(response, model_id, known_ids)
    return _record(model_id, outcome, served, at, attempt)


def _record(
    model_id: str, outcome: str, served: str | None, at: str, attempt: int
) -> dict:
    return {
        "requested_id": model_id,
        "served_id": served,
        "matches_candidate": outcome == "answered",
        "outcome": outcome,
        "at": at,
        "route": "gateway-direct",
        "settings": {"max_tokens": 16},
        "attempt": attempt,
    }


def _match(
    reply: object, model_id: str, known_ids: Collection[str]
) -> tuple[str, str | None]:
    """Compare the reply's ID; only a copy of a trusted ID is ever returned."""
    if not isinstance(reply, str) or not reply:
        return "no_served_id", None
    if reply == model_id:
        return "answered", model_id
    return "substituted", next((known for known in known_ids if known == reply), None)


def _reuse(previous: dict, model_id: str, known_ids: Collection[str]) -> dict:
    """An earlier result, rebuilt so that no stored text survives unchecked."""
    outcome, at, attempt = (previous.get(k) for k in ("outcome", "at", "attempt"))
    try:
        datetime.fromisoformat(at.replace("Z", "+00:00"))
        valid = outcome in OUTCOMES and attempt in range(1, MAX_ATTEMPTS + 1)
    except (AttributeError, ValueError):
        valid = False
    if not valid:
        raise ValueError("the earlier result is malformed")
    matched, served = _match(previous.get("served_id"), model_id, known_ids)
    if outcome == "answered":
        outcome = matched
    elif outcome != "substituted" or served == model_id:
        served = None
    return _record(model_id, outcome, served, at, attempt)


def _classify(
    response: httpx.Response, model_id: str, known_ids: Collection[str]
) -> tuple[str, str | None]:
    if response.status_code == 429:
        return "too_many_requests", None
    if 500 <= response.status_code < 600:
        return "server_error", None
    if response.status_code != 200:
        return "refused", None
    try:
        body = response.json()
    except (ValueError, RecursionError):
        return "no_served_id", None
    served = body.get("model") if isinstance(body, dict) else None
    return _match(served, model_id, known_ids)
