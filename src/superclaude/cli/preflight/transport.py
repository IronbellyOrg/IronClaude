"""One POST to Jev through the company gateway.

``PLAIN_HTTP``, ``refusal``, ``_NoRedirect`` and ``post`` are copied, not imported, from
``skills/sc-issue-protocol/scripts/jev_trial.py``: that script is marked for removal.
A parity test compares the two while the script exists. ``post`` here also caps the
reply at ``MAX_REPLY_BYTES`` and checks for a cut-off body after that cap.
"""

from __future__ import annotations

import http.client
import ipaddress
import json
import threading
import urllib.request
from urllib.parse import urlsplit

MAX_REPLY_BYTES = 65536
TIMEOUT_SECONDS = 5.0  # one clock for the whole exchange

# Where a key may travel unencrypted: private, loopback and Tailscale addresses.
PLAIN_HTTP = [
    ipaddress.ip_network(network)
    for network in (
        "10.0.0.0/8",
        "172.16.0.0/12",
        "192.168.0.0/16",
        "127.0.0.0/8",
        "100.64.0.0/10",
        "::1/128",
        "fc00::/7",
    )
]


class ReplyTooLarge(Exception):
    """The reply holds more than ``MAX_REPLY_BYTES`` bytes."""


def refusal(url: str, key: str) -> str | None:
    """Why nothing may be sent: "no_key", "unsafe_address", or None."""
    if not url or not key:
        return "no_key"
    try:
        parts = urlsplit(url)
        host, _ = parts.hostname, parts.port
        if not host or "@" in parts.netloc or "\\" in parts.netloc:
            return "unsafe_address"
        if parts.scheme == "https":
            return None
        address = ipaddress.ip_address(host)
    except ValueError:
        return "unsafe_address"
    allowed = any(address in network for network in PLAIN_HTTP)
    return None if parts.scheme == "http" and allowed else "unsafe_address"


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None  # never send the key on to another address


def post(url: str, key: str, body: bytes, timeout: float = TIMEOUT_SECONDS) -> bytes:
    """One POST. ``url`` must have passed ``refusal``."""
    request = urllib.request.Request(
        url,
        data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        method="POST",
    )
    handlers = [_NoRedirect]
    if urlsplit(url).scheme == "http":  # a proxy could carry the key outside
        handlers.append(urllib.request.ProxyHandler({}))
    opener = urllib.request.build_opener(*handlers)
    done: list[tuple[bytes | None, Exception | None]] = []

    def exchange() -> None:
        try:
            with opener.open(request, timeout=timeout) as reply:
                try:
                    raw = reply.read(MAX_REPLY_BYTES + 1)
                except TimeoutError:
                    raise
                except OSError:  # a reset while reading is a broken reply too
                    raise http.client.IncompleteRead(b"") from None
                if len(raw) > MAX_REPLY_BYTES:  # before either cut-off check
                    raise ReplyTooLarge
                declared = reply.headers.get("Content-Length")
                coding = reply.headers.get("Transfer-Encoding", "").lower()
                if coding != "chunked" and declared is None:
                    # Limit: with no declared length a cut-off body and a complete
                    # but malformed one look the same, so both read as a cut.
                    try:
                        json.loads(raw)
                    except ValueError:  # also a cut inside a multi-byte character
                        raise http.client.IncompleteRead(b"") from None
                elif coding != "chunked" and len(raw) < int(declared):
                    # A read with a size does not raise on a body cut short.
                    raise http.client.IncompleteRead(raw)
                done.append((raw, None))
        except Exception as error:
            done.append((None, error))

    # The socket timeout restarts with every byte, so the whole exchange gets one
    # clock of its own. A thread given up on dies with the sender's process.
    worker = threading.Thread(target=exchange, daemon=True)
    worker.start()
    worker.join(timeout)
    if not done:
        raise TimeoutError
    raw, error = done[0]
    if error:
        raise error
    return raw
