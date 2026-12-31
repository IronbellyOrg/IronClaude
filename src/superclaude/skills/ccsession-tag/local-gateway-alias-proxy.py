#!/usr/bin/env python3
"""
Local, zero-dependency name-alias proxy for Claude Code gateway model discovery.

WHY: Claude Code's model picker only shows gateway models whose id starts with
"claude" or "anthropic" (hardcoded client-side filter). The CPA gateway behind
LiteLLM's /cli passthrough serves ~58 non-claude models (gpt-*, grok-*, kimi-*,
qwen-*, glm-*, ...) that therefore never appear.

WHAT: This proxy sits between Claude Code and the upstream /cli base. It:
  - GET /v1/models   -> fetches upstream, rewrites each NON-claude id to a
                        claude-prefixed alias (claude-gw-<sanitized>), returns it.
  - POST /v1/messages (and anything else) -> if the request body names an alias,
                        swaps it back to the real id, then transparently forwards
                        (streaming) to upstream. Real claude models pass untouched.

Tier mode (Coder workspaces, see models.py): tiers and named tier models share
failover. Out-of-usage errors switch immediately; other server errors switch
on the third consecutive failure with a growing 5-minute park. Successful HTTP
replies stream immediately, without looking ahead at events or timing the body.

It changes NOTHING upstream. Point Claude Code at it:
  export ANTHROPIC_BASE_URL=http://127.0.0.1:4010
  export ANTHROPIC_AUTH_TOKEN=<your litellm key>
  export CLAUDE_CODE_ENABLE_GATEWAY_MODEL_DISCOVERY=1
  rm -f ~/.claude/cache/gateway-models.json   # force a fresh discovery
"""

import datetime
import email.utils
import errno
import fcntl
import gzip
import http.client
import http.server
import json
import logging.handlers
import math
import os
import re
import socket
import socketserver
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib

# LiteLLM /cli passthrough base. This default is a placeholder: set your real
# gateway in ~/.claude/ccsession.env as ANTHROPIC_BASE_URL, which ccsession
# passes in as GW_PROXY_UPSTREAM. The URL must end in /cli.
UPSTREAM = os.environ.get("GW_PROXY_UPSTREAM", "http://127.0.0.1:4000/cli").rstrip("/")


def listen_port():
    """Read and validate the port passed by the ccsession wrapper."""
    raw = os.environ.get("GW_PROXY_PORT", "4010")
    try:
        port = int(raw)
    except ValueError:
        raise SystemExit(f"[proxy] ERROR: invalid GW_PROXY_PORT {raw!r}") from None
    if not 1 <= port <= 65535:
        raise SystemExit(
            f"[proxy] ERROR: GW_PROXY_PORT must be between 1 and 65535, got {port}"
        )
    return port


LISTEN = ("127.0.0.1", listen_port())


def unreachable_message(exc):
    """The 502 text: name the upstream, since Claude Code shows only the shim's address."""
    return f"ccsession: gateway unreachable at {UPSTREAM}: {exc}"


def upstream_is_self():
    """True when UPSTREAM is this shim's own address (a request would loop)."""
    u = urllib.parse.urlsplit(UPSTREAM)
    host = (u.hostname or "").lower()
    loopback = host in ("localhost", "::1") or host.startswith("127.")
    try:
        return loopback and u.port == LISTEN[1]
    except ValueError:
        return False


HEALTH_PATH = "/__ccsession_shim"
LOGFILE = os.environ.get("GW_PROXY_LOGFILE") or os.path.join(
    os.environ.get("XDG_CACHE_HOME") or os.path.expanduser("~/.cache"),
    "ccsession",
    "proxy.log",
)

_lock = threading.Lock()
_audit_lock = threading.Lock()
alias_to_real = {}  # claude-gw-... -> real upstream id
_cooldowns = {}  # real model id -> epoch seconds when it may be tried again
_failures = {}  # consecutive server errors, shared by tier and named requests
_park_seconds = {}  # next temporary park duration, reset by success

# Fixed for the life of this shim; ccsession gives a show-all session its own
# shim (port) so other sessions' pickers never change.
SHOW_ALL = os.environ.get("CCSESSION_SHOW_ALL_MODELS") == "1"


def _seconds(name, default):
    """A positive number of seconds from the environment, else the default."""
    raw = os.environ.get(name)
    try:
        value = float(raw) if raw else default
    except ValueError:
        value = 0
    if not math.isfinite(value) or value <= 0:
        sys.stderr.write(
            f"[proxy] WARNING: {name} is not a positive finite number; using {default}\n"
        )
        value = default
    return value


COOLDOWN_SECONDS = _seconds("CCSESSION_COOLDOWN_SECONDS", 3600)
FAILS_BEFORE_SWITCH = max(1, math.ceil(_seconds("CCSESSION_FAILS_BEFORE_SWITCH", 3)))
PARK_SECONDS = _seconds("CCSESSION_PARK_SECONDS", 300)
PARK_MAX_SECONDS = _seconds("CCSESSION_PARK_MAX_SECONDS", 3600)
# Timers. NOTHING ever limits a reply once the gateway has started answering:
# a model may think or stream for hours, so the socket has no read timeout
# after the reply's status line arrives.
# - Opening the connection: no ccsession limit; the operating system's own
#   connect wait applies (about 1-2 minutes). Failing to connect means the
#   gateway is unreachable (passed back, never a model switch).
#   _CCSESSION_TEST_CONNECT_TIMEOUT sets a limit for tests only.
# - FIRST_BYTE_TIMEOUT: only for a streamed tier request (Claude Code's normal
#   kind, where a healthy gateway answers with headers at once), how long to
#   wait for the gateway to START answering before treating the model as
#   stalled and trying the next one (owner decision, spec 15 decision 6). Kept
#   under Claude Code's own 10-minute request timeout so the switch happens
#   before Claude Code gives up. Non-streamed requests wait without limit.
FIRST_BYTE_TIMEOUT = _seconds("CCSESSION_FIRST_BYTE_TIMEOUT", 300)
CONNECT_TIMEOUT = (
    _seconds("_CCSESSION_TEST_CONNECT_TIMEOUT", 60)
    if os.environ.get("_CCSESSION_TEST_CONNECT_TIMEOUT")
    else None
)
MAX_COOLDOWN = 7 * 86400  # cap on a gateway Retry-After
_active = 0  # requests being forwarded right now (reported in health)
TIER_PREFIX = "claude-gw-tier"


def audit(msg):
    """Bounded routing metadata only, never headers or request/response bodies."""
    # Defense against a gateway echoing a credential in its error message.
    for name, value in os.environ.items():
        if value and name.endswith(
            ("_KEY", "_TOKEN", "_SECRET", "_PASSWORD", "_COOKIE")
        ):
            msg = msg.replace(value, "<REDACTED>")
    msg = re.sub(r"(?i)bearer\s+\S+", "<REDACTED>", msg)
    msg = msg.encode("unicode_escape").decode("ascii")[:8192]
    line = f"{datetime.datetime.now().isoformat(timespec='seconds')} {msg}"
    with _audit_lock:
        sys.stderr.write("[proxy] " + line + "\n")
        sys.stderr.flush()
        try:
            os.makedirs(os.path.dirname(os.path.abspath(LOGFILE)), exist_ok=True)
            # Different shim ports share the default log. Reopen under a process
            # lock so rotation never leaves another shim writing to the old file.
            with open(LOGFILE + ".lock", "a") as lockfile:
                fcntl.flock(lockfile, fcntl.LOCK_EX)
                handler = logging.handlers.RotatingFileHandler(
                    LOGFILE, maxBytes=10 * 1024 * 1024, backupCount=1, encoding="utf-8"
                )
                try:
                    handler.emit(logging.makeLogRecord({"msg": line}))
                finally:
                    handler.close()
        except OSError:
            pass  # a read-only/full cache must never break routing


HOP = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "content-length",
    "host",
}


def sanitize(rid):
    # One rule shared with ccsession's --model window lookup (models.py).
    return model_data.gateway_alias(rid)


def is_native(rid):
    return model_data.is_native_model(rid)


# --- curation: which real models to hide, and how to order what remains ---
# The lists live in ccsession-models.json (downloaded fresh by ccsession on
# every launch). They are re-read on every model-list request, so a running
# shim picks up new data without a restart.
sys.path.insert(
    0, os.environ.get("CCSESSION_DIR") or os.path.dirname(os.path.abspath(__file__))
)
import models as model_data  # noqa: E402

# The code this shim runs; a launch reuses the shim only on the same code.
CODE = model_data.code_digest(os.path.abspath(__file__))


def curation(agent=False):
    """Return the active picker rules, tiers, and the data version.

    Model data and tier settings are re-read on every call, so a running shim
    picks up a new data file or a changed workspace env file without a restart.
    `agent=True` (a request an agent made, see _post) returns every defined
    tier instead of only the owner's: the role limit is for the person's own
    choices (issue 932). The picker and health report never ask for it.
    """
    data, _source = model_data.load()
    picker = data["picker"]
    tenv = model_data.tier_env()
    on = model_data.tier_mode(tenv=tenv)
    every, tiers, problem, access = {}, {}, "", None
    if on:
        try:
            # Only the tiers the workspace owner may use (CCSESSION_TIER_RULES).
            every, access = model_data.tier_access(data, tenv)
            tiers = {k: v for k, v in every.items() if k in access["allowed"]}
        except ValueError as exc:
            problem = str(exc)
    return {
        # Each tier model is listed on its own for an owner whose rule says
        # +models (or with show-all), in CCSESSION_MODEL_ORDER order.
        "list_models": SHOW_ALL or bool(access and access.get("models")),
        "model_order": tenv.get("CCSESSION_MODEL_ORDER", "").split() if on else [],
        "show": picker["show"],
        "one_million_context": set(picker["one_million_context"]),
        "display_overrides": picker["display_overrides"],
        "version": data["version"],
        "tier_mode": on,
        "tiers": every if agent else tiers,
        "tier_problem": problem,
        "access": access,
        "data": data,
    }


_ACR = {
    "gpt": "GPT",
    "glm": "GLM",
    "oss": "OSS",
    "ai": "AI",
    "xai": "xAI",
    "minimax": "MiniMax",
    "minimaxai": "MiniMax",
    "deepseek": "DeepSeek",
    "kimi": "Kimi",
    "qwen": "Qwen",
    "grok": "Grok",
    "claude": "Claude",
    "mistralai": "Mistral",
    "mistral": "Mistral",
    "nemo": "Nemo",
    "opus": "Opus",
    "sonnet": "Sonnet",
    "haiku": "Haiku",
    "fable": "Fable",
    "codex": "Codex",
    "instruct": "Instruct",
    "thinking": "Thinking",
    "reasoning": "Reasoning",
    "composer": "Composer",
    "build": "Build",
    "spark": "Spark",
    "latest": "Latest",
    "code": "Code",
    "highspeed": "Highspeed",
    "mini": "Mini",
    "fast": "Fast",
    "turbo": "Turbo",
    "pro": "Pro",
    "max": "Max",
    "luna": "Luna",
    "sol": "Sol",
    "terra": "Terra",
    "plus": "Plus",
    "review": "Review",
    "auto": "Auto",
    "non": "Non",
    "zai": "Z.ai",
}


def pretty(rid, overrides=None):
    """Human-friendly picker label derived from the real upstream id."""
    overrides = curation()["display_overrides"] if overrides is None else overrides
    if rid in overrides:
        return overrides[rid]
    core = rid.split("/")[-1]  # drop provider path prefixes
    out = []
    for t in re.split(r"[-_]", core):
        if not t:
            continue
        tl = t.lower()
        if tl in _ACR:
            out.append(_ACR[tl])
        elif any(c.isdigit() for c in t):  # version tokens: 5.6, k2.7, 4.20, 0905
            out.append(t)
        else:
            out.append(t.capitalize())
    return " ".join(out)


def _entry(model_id, label):
    return {
        "type": "model",
        "id": model_id,
        "display_name": label,
        "created_at": "2026-01-01T00:00:00Z",
    }


def transform_models(payload):
    """Build the picker list and the alias map.

    Tier mode: the tiers, plus (show-all only) every model named in the tier
    settings. Otherwise: the allow list (picker.show) in order, keeping only
    models the gateway lists. Every gateway model gets an alias, shown or not,
    so a hidden model typed with /model or kept by a resumed session still
    routes.
    """
    rules = curation()
    labels = rules["display_overrides"]
    data = [m for m in payload.get("data", []) if m.get("id")]
    by_id = {m["id"]: m for m in data}
    tier_models = [m for t in rules["tiers"].values() for m in t["models"]]

    # Tier models are named first, so their picker ids never depend on the
    # gateway's list order and match the window map ccsession hands Claude Code.
    alias_of = model_data.assign_aliases(
        [model for _, model, _ in tier_models] + list(by_id)
    )
    new_map = {alias: rid for rid, alias in alias_of.items()}

    out = []
    if rules["tier_mode"]:
        for name, tier in rules["tiers"].items():
            names = ", ".join(pretty(m, labels) for _, m, _ in tier["models"])
            # "[1m]" lets Claude Code accept a long session; the real limit is
            # the tier window ccsession sets at launch.
            out.append(
                _entry(f"{TIER_PREFIX}{name[4:]}[1m]", f"{tier['label']}: {names}")
            )
        listed = []
        if rules["list_models"]:
            for _, model, window in tier_models:
                if model not in (r for r, _ in listed):
                    listed.append((model, window > model_data.DEFAULT_WINDOW))
            # Models named in CCSESSION_MODEL_ORDER come first in that order;
            # any other tier model follows in tier order.
            order = {m: i for i, m in enumerate(rules["model_order"])}
            listed.sort(key=lambda item: order.get(item[0], len(order)))
    else:
        one_million = rules["one_million_context"]
        listed = [(r, r in one_million) for r in rules["show"] if r in by_id]

    for rid, big in listed:
        m = dict(by_id.get(rid) or _entry(rid, ""))
        if not is_native(rid):
            m["id"] = alias_of[rid]
        if not is_native(rid) or not m.get("display_name"):
            m["display_name"] = pretty(rid, labels)
        # Claude Code assumes 200K for any gateway model it cannot look up in
        # its own catalog. "[1m]" is the one suffix it honours, and it strips
        # the suffix before sending, so the id upstream stays unchanged.
        if big:
            m["id"] = f"{m['id']}[1m]"
        out.append(m)
    payload["data"] = out
    with _lock:
        alias_to_real.clear()
        alias_to_real.update(new_map)
    return payload


# --- failover -----------------------------------------------------------------
# Owner-approved switch rules (spec section 5.2): (status or None for any,
# body substrings, any one of which must appear; None = status alone). Matched
# case-insensitively on the error body the gateway sends before any reply.
# These still switch immediately. Other server errors are counted and passed
# back for Claude Code to retry until FAILS_BEFORE_SWITCH is reached.
SWITCH_RULES = [
    (429, ("are cooling down",), "all accounts out of usage"),
    (429, ("exceed your account's rate limit",), "account rate limit"),
    (429, ("usage credits are required", "usage_limit_reached"), "out of credits"),
    (503, ("auth_unavailable",), "no usable account"),
    (402, None, "prepaid balance empty"),
    (None, ("billing_error",), "prepaid balance empty"),
    (403, ("usage limit",), "usage quota spent"),
    (529, None, "provider busy"),
    (None, ("overloaded",), "provider busy"),
    (400, ("unknown provider for model",), "model no longer routed"),
    (502, ("unknown provider for model",), "model no longer routed"),
    (404, ("not_found_error",), "retired model"),
    (401, ("incorrect api key",), "GATEWAY KEY BROKEN for this provider"),
    # Seen live 2026-10-01: Grok answers some requests with 426 "Your Grok CLI
    # version ... is outdated" (gateway-side login too old) and others with 503
    # auth_unavailable; both mean the model cannot answer.
    (426, ("is outdated",), "provider login outdated on the gateway"),
]
_TOO_LARGE = re.compile(
    r"prompt is too long|too many tokens|context length|context window|maximum context|too large",
    re.I,
)
# A text-only model (seen live 2026-11-23: GLM 5.3) rejects any image in the
# conversation with a 400. That says nothing about the model's health, so the
# request moves to the next model and the text-only one is not parked.
_TEXT_ONLY = "allowed values: ['text']"
# A model that always thinks (seen live 2026-11-12: GLM 5.3) answers the default
# "medium" effort with a 400 although it works at low, high or none. Like the
# image case, the request moves on and the model is not parked.
_EFFORT_REJECT = "always engages in thinking"


def switch_reason(status, body_text):
    """Return why this error should move the request to the next model, or ""."""
    text = body_text.lower()
    for want, needles, reason in SWITCH_RULES:
        if want is not None and status != want:
            continue
        if needles is None or any(n in text for n in needles):
            return reason
    return ""


def named_fallback(model, agent=False):
    """The best-position allowed tier, reordered with the requested model first.

    An agent request (issue 932) looks in the owner's tiers first and in every
    defined tier (curation(agent=True)) only when none of them lists the model,
    so a model the owner can use keeps its in-role failover list.

    A GLM model backs up only a GLM request (issue 1717).
    """
    for wide in (False, True)[: 1 + bool(agent)]:
        found = model_data.best_slot(curation(wide)["tiers"], model)
        if found:
            _, name, tier, first = found
            entries = [first]
            glm = "glm" in model_data.model_family(first[1])
            for entry in tier["models"]:
                if not glm and "glm" in model_data.model_family(entry[1]):
                    continue
                if entry[1] not in {m for _, m, _ in entries}:
                    entries.append(entry)
            return name, {**tier, "window": first[2], "models": entries}
    return None


def retry_after_seconds(value):
    """Seconds from a Retry-After header (seconds or HTTP date), else None."""
    if not value:
        return None
    value = value.strip()
    if value.isascii() and value.isdigit():
        # More than 9 digits is past any cap; int() of a huge string raises.
        return min(int(value), MAX_COOLDOWN) if len(value) <= 9 else MAX_COOLDOWN
    try:
        when = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return min(max(0, int(when.timestamp() - time.time())), MAX_COOLDOWN)


def cool_down(model, retry_after=None):
    until = time.time() + (retry_after if retry_after is not None else COOLDOWN_SECONDS)
    with _lock:
        _cooldowns[model] = until
    return until


def model_failed(model, immediate=False):
    """Atomically count a server error and, at the threshold, park the model.

    Each new park starts a fresh run of failures; only a success resets the
    growing duration. A first-byte timeout parks without waiting for retries.
    """
    with _lock:
        count = _failures.get(model, 0) + 1
        # Other in-flight requests may fail after a park was already set.
        # Keep that park without spending failures from the next trial period.
        if _cooldowns.get(model, 0) > time.time():
            return count, _cooldowns[model]
        _failures[model] = count
        if not immediate and count < FAILS_BEFORE_SWITCH:
            return count, 0
        seconds = min(_park_seconds.get(model, PARK_SECONDS), PARK_MAX_SECONDS)
        until = time.time() + seconds
        _cooldowns[model] = until
        _park_seconds[model] = min(seconds * 2, PARK_MAX_SECONDS)
        _failures[model] = 0
        return count, until


def model_succeeded(model):
    with _lock:
        _failures.pop(model, None)
        _park_seconds.pop(model, None)


def cooling_until(model):
    with _lock:
        until = _cooldowns.get(model, 0)
    return until if until > time.time() else 0


def clock(epoch):
    return datetime.datetime.fromtimestamp(epoch).strftime("%H:%M")


def plain_body(headers, raw):
    """(body, headers) with any gzip/deflate encoding removed.

    Error bodies are matched against SWITCH_RULES and may get a note added, so
    they must be plain text; the Content-Encoding header goes with them.
    """
    encoding = (headers.get("Content-Encoding") or "").lower().strip()
    if encoding in ("gzip", "x-gzip", "deflate"):
        try:
            raw = gzip.decompress(raw) if "gzip" in encoding else zlib.decompress(raw)
        except (OSError, ValueError, EOFError, zlib.error):
            return raw, headers
        headers = {k: v for k, v in headers.items() if k.lower() != "content-encoding"}
    return raw, headers


def with_note(raw, note):
    """Add a ccsession note to a gateway error body (JSON or plain text).

    A JSON body stays valid JSON whatever its shape (the reply keeps its
    application/json content type); only a non-JSON body gets plain text.
    """
    try:
        obj = json.loads(raw)
    except (ValueError, TypeError):
        return raw + f" ({note})".encode()
    if not isinstance(obj, dict):
        obj = {
            "type": "error",
            "error": {"type": "api_error", "message": raw.decode("utf-8", "replace")},
        }
    err = obj.get("error")
    if isinstance(err, dict):
        message = err.get("message")
        err["message"] = f"{message} ({note})" if isinstance(message, str) else note
    elif isinstance(err, str):
        obj["error"] = f"{err} ({note})"
    elif isinstance(obj.get("message"), str):
        obj["message"] = f"{obj['message']} ({note})"
    else:
        obj["message"] = note
    return json.dumps(obj).encode()


class _FirstByteResponse(http.client.HTTPResponse):
    """A reply that may take at most `wait` seconds to send its first byte.

    The wait is on decoded reply bytes, so TLS records that are not reply data
    (TLS 1.3 session tickets) do not end it. From the first byte on (status
    line, headers, the whole body) nothing is timed.
    """

    wait = None

    def __init__(self, sock, *args, **kwargs):
        super().__init__(sock, *args, **kwargs)
        self._upstream_sock = sock

    def begin(self):
        if self.wait is not None and self.headers is None:
            self._upstream_sock.settimeout(self.wait)
            try:
                self.fp.peek(1)  # the byte stays buffered for the parser
            finally:
                self._upstream_sock.settimeout(None)
        super().begin()


class Handler(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"  # close-delimited => trivial streaming
    server_version = "gw-alias-proxy/1.0"
    _asked = ""  # the model name the current request named, for its AGENT line

    def log_message(self, fmt, *args):
        # BaseHTTPRequestHandler includes the raw URL (possibly credentials in
        # its query) and untrusted protocol text. Routing audit is sufficient.
        pass

    def _redact_credentials(self, text):
        for key in ("Authorization", "x-api-key", "Cookie", "Proxy-Authorization"):
            value = self.headers.get(key)
            if value:
                text = text.replace(value, "<REDACTED>")
                if value.lower().startswith("bearer "):
                    text = text.replace(value[7:], "<REDACTED>")
        return text

    def _log_names(self, name):
        """(model name, agent id) of this request, safe for a log line or a reply."""
        asked = re.sub(r"[^A-Za-z0-9._\[\]-]", "", name)[:128]
        agent_id = self.headers.get("x-claude-code-agent-id") or ""
        return asked, re.sub(r"[^A-Za-z0-9_-]", "", agent_id)[:64] or "-"

    def _is_message_request(self):
        """Whether this request asks a model for a reply (a token count does not)."""
        return urllib.parse.urlsplit(self.path).path.endswith("/v1/messages")

    def _fwd_headers(self):
        h = {}
        for k, v in self.headers.items():
            if k.lower() not in HOP:
                h[k] = v
        return h

    def _model_headers(self):
        """Request plain JSON because model discovery rewrites the response body."""
        headers = self._fwd_headers()
        headers["Accept-Encoding"] = "identity"
        return headers

    def _counted(self, handler, *args):
        """Run a forwarding handler while counting it as in flight (health)."""
        global _active
        with _lock:
            _active += 1
        try:
            return handler(*args)
        finally:
            with _lock:
                _active -= 1

    def do_GET(self):
        path = self.path.split("?")[0].rstrip("/")
        if path == HEALTH_PATH:
            return self._handle_health()
        if path.endswith("/v1/models"):
            return self._handle_models()
        return self._counted(self._proxy, None)

    def _handle_health(self):
        rules = curation()
        payload = json.dumps(
            {
                "service": "ccsession-gateway-alias-proxy",
                "upstream": UPSTREAM,
                "port": LISTEN[1],
                "log": os.path.abspath(LOGFILE),
                "model_data": rules["version"],
                "show_all": SHOW_ALL,
                "settings": model_data.settings_digest(),
                "code": CODE,
                "pid": os.getpid(),
                "active": _active,
                "tier_mode": rules["tier_mode"],
                "tiers": {
                    name: [m for _, m, _ in t["models"]]
                    for name, t in rules["tiers"].items()
                },
            }
        ).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def do_POST(self):
        return self._counted(self._post)

    def _post(self):
        try:
            length = int(self.headers.get("Content-Length", 0) or 0)
        except ValueError:  # text, or a number with thousands of digits
            length = -1
        if length < 0:  # rfile.read(-1) would wait for the client to close
            return self._send_error_json(
                400,
                "invalid_request_error",
                "the Content-Length header must be a whole number from 0 up",
            )
        body = self.rfile.read(length) if length else b""
        # un-alias the model field on the way out
        tier_name = ""
        stand_in = ""
        obj = None
        self._asked = ""
        # Claude Code sets this header on every request an agent makes (observed
        # 2026-12-01, .dev/research/932-agent-origin-20261201/) and on no other.
        # A header is not authentication: a person could send it, which gives
        # no tier an agent file naming that tier does not already give.
        agent = bool((self.headers.get("x-claude-code-agent-id") or "").strip())
        if body:
            try:
                obj = json.loads(body)
                m = obj.get("model") if isinstance(obj, dict) else None
                if isinstance(m, str):
                    m = re.sub(r"\[1m\]$", "", m)
                    self._asked = m
                tier = (
                    m[len(TIER_PREFIX) :]
                    if isinstance(m, str) and m.startswith(TIER_PREFIX)
                    else ""
                )
                if re.fullmatch(r"[0-9]{1,2}[a-z]?", tier):  # tier2, tier1a
                    tier_name = f"tier{tier}"
                elif isinstance(m, str) and (
                    model_data.FAMILY_NAME.fullmatch(m)
                    or model_data.SLOT_NAME.fullmatch(m)
                ):
                    stand_in = m  # never looked up as a server model name
                elif isinstance(m, str) and m.startswith("claude-gw-"):
                    with _lock:
                        known = m in alias_to_real
                    if not known:  # cold map: self-heal from upstream
                        self._refresh_models()
                    with _lock:
                        real = alias_to_real.get(m)
                    if real:
                        obj["model"] = real
                        body = json.dumps(obj).encode()
                        audit(f"REQUEST alias={m} -> real={real}")
                    else:
                        audit("WARN unknown alias (not in upstream /v1/models)")
                        if model_data.STAND_IN_LIKE.match(m):
                            stand_in = m  # mistyped: refused, not sent on
            except (ValueError, TypeError):
                tier_name = ""
        # Outside the parse guard too: a stand-in name is never sent on.
        if stand_in:
            return self._forward_stand_in(stand_in, obj, agent)
        if tier_name:
            # Outside the parse guard: an error while routing must never send
            # the request on again under its alias name.
            return self._forward_tier(tier_name, obj, agent=agent)
        if isinstance(obj, dict) and isinstance(obj.get("model"), str):
            fallback = named_fallback(re.sub(r"\[1m\]$", "", obj["model"]), agent)
            if fallback:
                name, tier = fallback
                return self._forward_tier(name, obj, tier=tier, agent=agent)
        return self._proxy(body=body)

    def _forward_stand_in(self, name, obj, agent):
        """A family or slot name, resolved from one reading of the settings."""
        rules = curation(agent)
        # Request text goes into the log and the reply: safe characters only.
        asked, agent_id = self._log_names(name)
        tag = f"asked={asked} agent={agent_id}"
        try:
            # An empty tier list must not reach the lookup: it would name the
            # wrong problem.
            if not rules["tier_mode"]:
                raise ValueError("tier routing is off")
            if rules["tier_problem"]:
                raise ValueError(rules["tier_problem"])
            tier_name, tier, passed = model_data.stand_in_tier(
                name, rules["data"], rules["tiers"], rules["access"]
            )
        except ValueError as exc:
            audit(f"STAND-IN refused {tag}: {exc}")
            return self._send_error_json(
                400, "invalid_request_error", f"ccsession {asked}: {exc}"
            )
        if passed:
            audit(
                f"TIER {tier_name}: {tag} {passed[0]} {passed[1]} "
                "passed over (GLM runs only when no other model can)"
            )
        return self._forward_tier(tier_name, obj, tier=tier, agent=agent, tag=f"{tag} ")

    def _refresh_models(self):
        """Rebuild alias map from upstream using this request's auth header."""
        try:
            req = urllib.request.Request(
                UPSTREAM + "/v1/models", headers=self._model_headers(), method="GET"
            )
            transform_models(json.loads(urllib.request.urlopen(req, timeout=10).read()))
            with _lock:
                count = len(alias_to_real)
            audit(f"map refreshed: {count} aliases")  # a file write: not under the lock
        except Exception as e:  # noqa: BLE001 - best-effort refresh
            audit(f"map refresh failed: {e}")

    def _handle_models(self):
        url = UPSTREAM + self.path
        req = urllib.request.Request(url, headers=self._model_headers(), method="GET")
        # Everything is read before anything is sent, so a gateway that cannot
        # be reached or breaks off still gets a readable answer.
        try:
            try:
                resp = urllib.request.urlopen(req, timeout=10)
                raw = resp.read()
                status = resp.status
            except urllib.error.HTTPError as e:  # itself an OSError: inner branch
                error = e.code, e.read()
            else:
                error = None
        except (OSError, http.client.HTTPException) as e:
            return self._send_error_json(502, "api_error", unreachable_message(e))
        if error:
            self.send_response(error[0])
            self.end_headers()
            self.wfile.write(error[1])
            return
        try:
            payload = transform_models(json.loads(raw))
            out = json.dumps(payload).encode()
        except ValueError:
            out = raw
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(out)))
        self.end_headers()
        self.wfile.write(out)

    def _proxy(self, body):
        """Forward any request unchanged and stream the reply, with no time limit."""
        result = self._open_upstream(body, wait=None, identity=False)
        if result[0] != "reply":
            return self._send_error_json(
                502, "api_error", unreachable_message(result[-1])
            )
        _, conn, resp = result
        try:
            self._stream(resp.status, resp.headers, resp)
        finally:
            conn.close()

    def _send_body(self, status, headers, raw):
        self.send_response(status)
        for k, v in headers.items():
            if k.lower() not in HOP:
                self.send_header(k, v)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def _send_error_json(self, status, err_type, message):
        raw = json.dumps(
            {"type": "error", "error": {"type": err_type, "message": message}}
        ).encode()
        self._send_body(status, {"Content-Type": "application/json"}, raw)

    def _open_upstream(self, body, wait=None, identity=True):
        """Send this request upstream.

        Returns ("reply", conn, resp), ("timeout", None) or ("unreachable", exc).
        `wait` limits only the time until the gateway STARTS answering (None =
        no limit). After the status line arrives there is no timeout at all.
        `identity` asks for an uncompressed reply (error bodies are matched
        against SWITCH_RULES); plain forwarding keeps the client's choice.
        """
        u = urllib.parse.urlsplit(UPSTREAM + self.path)
        cls = (
            http.client.HTTPSConnection
            if u.scheme == "https"
            else http.client.HTTPConnection
        )
        conn = cls(u.hostname, u.port, timeout=CONNECT_TIMEOUT)
        headers = self._fwd_headers()
        if identity:
            # Header names arrive in any case; replace every variant.
            headers = {
                k: v for k, v in headers.items() if k.lower() != "accept-encoding"
            }
            headers["Accept-Encoding"] = "identity"
        if body is not None:
            headers["Content-Length"] = str(len(body))
        target = u.path + (f"?{u.query}" if u.query else "")
        try:
            conn.connect()
        except OSError as exc:  # includes a connect timeout: the gateway is down
            conn.close()
            return ("unreachable", exc)
        conn.sock.settimeout(None)
        if wait is not None:
            # The only limit: until the gateway sends its FIRST byte.
            conn.response_class = type(
                "_WaitedResponse", (_FirstByteResponse,), {"wait": wait}
            )
        try:
            conn.request(self.command, target, body=body, headers=headers)
            resp = conn.getresponse()
        except socket.timeout:  # only the first-byte wait sets a timeout
            conn.close()
            return ("timeout", None)
        except (OSError, http.client.HTTPException) as exc:
            # HTTPException: a malformed or cut-off status line or headers.
            conn.close()
            return ("unreachable", exc)
        return ("reply", conn, resp)

    def _forward_tier(self, name, obj, tier=None, agent=False, tag=""):
        """One list walk, shared by tier requests, allowed named models and
        stand-in names.

        `agent`: the request came from an agent, so the owner's role limit does
        not apply (curation(agent=True) holds every defined tier). `tag`: for a
        stand-in request, "asked=... agent=... " for every TIER line.
        """
        rules = curation(agent)
        if tier is None:  # a tier request: GLM is tried only after every other model
            tier = rules["tiers"].get(name)
            if tier:
                tier = {**tier, "models": model_data.glm_last(tier["models"])}
        if not tier:
            why = rules["tier_problem"] or model_data.unavailable(name, rules["access"])
            audit(f"TIER {name}: {tag}cannot route ({why})")
            return self._send_error_json(
                400, "invalid_request_error", f"ccsession {name}: {why}"
            )
        access = rules["access"]
        if agent and access and name not in access["allowed"]:
            audit(
                f"TIER {name}: {tag}agent request (x-claude-code-agent-id); role limit not applied"
            )
        tier_window = tier["window"]
        last = None  # (status, headers, raw) of the last error seen
        # A backup that could not hold the conversation. Kept even when later
        # models fail on usage, so the reply never hides the size problem.
        size_error = None
        text_only_error = None  # last 400 from a model that takes only text
        effort_error = None  # last 400 from a model that rejects this thinking effort
        for position, (slot, model, window) in enumerate(tier["models"]):
            if window < tier_window:
                continue  # cannot hold this tier's context (spec section 6)
            if cooling_until(model):
                continue
            obj["model"] = model
            # Only a streamed request gets the start-of-reply limit.
            wait = FIRST_BYTE_TIMEOUT if obj.get("stream") else None
            result = self._open_upstream(json.dumps(obj).encode(), wait=wait)
            if result[0] == "unreachable":
                audit(
                    f"TIER {name}: {tag}gateway unreachable ({result[1]}); not switching"
                )
                return self._send_error_json(
                    502, "api_error", unreachable_message(result[1])
                )
            if result[0] == "timeout":
                count, until = model_failed(model, immediate=True)
                audit(
                    f"TIER {name}: {tag}{slot} {model} gave no reply in {FIRST_BYTE_TIMEOUT:.0f}s; kind=server count={count}; -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
                )
                last = (
                    504,
                    {"Content-Type": "application/json"},
                    json.dumps(
                        {
                            "type": "error",
                            "error": {
                                "type": "timeout_error",
                                "message": f"{model}: no reply in {FIRST_BYTE_TIMEOUT:.0f}s",
                            },
                        }
                    ).encode(),
                )
                continue
            _, conn, resp = result
            if resp.status < 400:
                model_succeeded(model)
                served = "unknown"  # stays so if streaming fails
                try:
                    served = self._stream(resp.status, resp.headers, resp) or served
                    return None
                finally:
                    conn.close()
                    # On this line the tag follows "; answered", so what reads
                    # "slot -> model; answered" still matches.
                    said = ""
                    if tag:
                        served = re.sub(r"\s", "", served)[:128] or "unknown"
                        said = f" {tag}served={served}"
                    audit(
                        f"TIER {name}: {slot} -> {model}; answered{said} status={resp.status} count=0"
                    )
            cut_off = False
            status = resp.status
            try:
                raw, headers = plain_body(resp.headers, resp.read())
            except (OSError, http.client.HTTPException):
                # Never classify a partial body as out of usage. Count the
                # transport failure and return the same readable 502 as before.
                cut_off = True
                status, headers = 502, {"Content-Type": "application/json"}
                raw = json.dumps(
                    {
                        "type": "error",
                        "error": {
                            "type": "api_error",
                            "message": f"ccsession: gateway error reply from {model} was cut off",
                        },
                    }
                ).encode()
            finally:
                conn.close()
            text = raw.decode("utf-8", "replace")
            too_large = bool(_TOO_LARGE.search(text))
            reason = switch_reason(status, text) if not (cut_off or too_large) else ""
            if reason == "retired model" and not self._is_message_request():
                # "Not found" on a side path (a token count) says nothing about
                # the model: pass it back and park nothing.
                reason = ""
            try:
                error = json.loads(raw)
                error = error.get("error", error) if isinstance(error, dict) else {}
                message = error.get("message", "") if isinstance(error, dict) else error
            except (ValueError, TypeError):
                message = text
            message = self._redact_credentials(str(message))
            with _lock:
                count = _failures.get(model, 0)
            if reason:
                until = cool_down(
                    model,
                    retry_after_seconds(
                        next(
                            (
                                v
                                for k, v in headers.items()
                                if k.lower() == "retry-after"
                            ),
                            None,
                        )
                    ),
                )
                audit(
                    f"TIER {name}: {tag}{slot} {model} -> next model ({status} {reason}); kind=usage count={count}; cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}; error={message}"
                )
                last = (status, headers, raw)
                continue
            if not too_large and (cut_off or status in (408, 429, 500, 502, 503, 504)):
                count, until = model_failed(model)
                audit(
                    f"TIER {name}: {tag}{model} status={status} kind=server count={count}; error={message}"
                )
                if until:
                    audit(
                        f"TIER {name}: {tag}{model} -> next model; park_seconds={until - time.time():.0f} cooling down until {datetime.datetime.fromtimestamp(until).isoformat(timespec='seconds')}"
                    )
                    last = (status, headers, raw)
                    continue
                return self._send_body(status, headers, raw)
            audit(
                f"TIER {name}: {tag}{model} status={status} kind=request count={count}; error={message}"
            )
            # A backup (not the tier's main model) that cannot hold the
            # conversation: try the next backup (spec section 6).
            if position > 0 and too_large:
                audit(
                    f"TIER {name}: {tag}backup {model} rejected the request as too large; trying the next one"
                )
                last = size_error = (resp.status, headers, raw)
                continue
            if status == 400 and _TEXT_ONLY in text.lower():
                audit(
                    f"TIER {name}: {tag}{model} takes only text; trying the next model, not parking it"
                )
                last = text_only_error = (status, headers, raw)
                continue
            if status == 400 and _EFFORT_REJECT in text.lower():
                audit(
                    f"TIER {name}: {tag}{model} rejects this thinking effort; trying the next model, not parking it"
                )
                last = effort_error = (status, headers, raw)
                continue
            return self._send_body(resp.status, headers, raw)  # not a switch error
        waits = [cooling_until(m) for _, m, w in tier["models"] if w >= tier_window]
        waits = [w for w in waits if w]
        retry = f"; next retry at {clock(min(waits))}" if waits else ""
        if size_error:
            # At least one available model was too small for the conversation:
            # report that, not only "out of usage" (which depends on order).
            note = f"ccsession: no available {tier['label']} model can hold this conversation"
            if waits:
                note += f"; the others are out of usage{retry}"
            audit(f"TIER {name}: {tag}{note}")
            status, headers, raw = size_error
            return self._send_body(status, headers, with_note(raw, note))
        if effort_error:
            # Same shape as the image case below: a model skipped for usage was
            # never asked, so that is a wait; otherwise say what was refused.
            what = "this request" if text_only_error else "this thinking effort"
            if waits:
                note = f"ccsession: the {tier['label']} models that did not reject {what} are out of usage{retry}"
                audit(f"TIER {name}: {tag}{note}")
                return self._send_error_json(429, "rate_limit_error", note)
            note = f"ccsession: no available {tier['label']} model accepts {what}"
            audit(f"TIER {name}: {tag}{note}")
            status, headers, raw = effort_error
            return self._send_body(status, headers, with_note(raw, note))
        if text_only_error:
            if waits:
                # A model skipped for usage was never asked and may take the
                # image, so this is a wait (429, which Claude Code retries),
                # not a refusal.
                note = f"ccsession: the {tier['label']} models that did not reject the image are out of usage{retry}"
                audit(f"TIER {name}: {tag}{note}")
                return self._send_error_json(429, "rate_limit_error", note)
            # Every model that could answer takes only text: say so, not "out of usage".
            note = f"ccsession: no available {tier['label']} model accepts an image in this conversation"
            audit(f"TIER {name}: {tag}{note}")
            status, headers, raw = text_only_error
            return self._send_body(status, headers, with_note(raw, note))
        note = f"ccsession: all {tier['label']} models are out of usage{retry}"
        audit(f"TIER {name}: {tag}{note}")
        if last:
            status, headers, raw = last
            return self._send_body(status, headers, with_note(raw, note))
        return self._send_error_json(429, "rate_limit_error", note)

    def _stream(self, status, headers, resp):
        self.send_response(status)
        for k, v in headers.items():
            if k.lower() not in HOP:
                self.send_header(k, v)
        self.end_headers()
        sniff = b""
        found = False
        served = ""
        try:
            while True:
                # read1: hand over whatever has arrived, however small (a lone
                # keep-alive or thinking event), instead of waiting for 8 KB.
                chunk = resp.read1(8192)
                if not chunk:
                    break
                if not found and len(sniff) < 8192:
                    sniff += chunk
                    mm = re.search(rb'"model"\s*:\s*"([^"]+)"', sniff)
                    if mm:
                        served = self._redact_credentials(
                            mm.group(1).decode("utf-8", "replace")
                        )
                        found = True
                try:
                    self.wfile.write(chunk)
                    self.wfile.flush()
                except BrokenPipeError:
                    break
            # File logging never precedes forwarding the first streamed bytes.
            if served:
                audit(f"RESPONSE backend served model={served}")
        finally:
            # One self-contained line per answered agent request: who asked and
            # which model answered, also when the reply breaks off partway. A
            # token count names no model, so it writes none.
            if (
                (self.headers.get("x-claude-code-agent-id") or "").strip()
                and status < 400
                and self._is_message_request()
            ):
                asked, agent_id = self._log_names(self._asked)
                model = re.sub(r"\s", "", served)[:128] or "unknown"
                audit(f"AGENT asked={asked or '-'} agent={agent_id} served={model}")
        return served


class ThreadingServer(socketserver.ThreadingMixIn, http.server.HTTPServer):
    daemon_threads = True
    allow_reuse_address = True


if __name__ == "__main__":
    host, port = LISTEN
    # One shim serves every session on its port, so signals aimed at the
    # terminal session or process group that started it must not reach it
    # (issue #341). Run by hand with output on a terminal, it stays there so
    # Ctrl-C still stops it; setsid fails harmlessly for a group leader.
    if not sys.stderr.isatty():
        try:
            os.setsid()
        except OSError:
            pass
    if upstream_is_self():
        print(
            f"[proxy] ERROR: upstream {UPSTREAM} is this shim's own address; "
            "set GW_PROXY_UPSTREAM to the gateway",
            file=sys.stderr,
        )
        sys.exit(1)
    try:
        srv = ThreadingServer(LISTEN, Handler)
    except OSError as e:
        if e.errno == errno.EADDRINUSE:  # 48 on macOS, 98 on Linux
            print(
                f"[proxy] ERROR: port {port} is already in use "
                f"(a proxy is likely already running).",
                file=sys.stderr,
            )
            sys.exit(1)
        raise
    print(f"[proxy] listening on http://{host}:{port}  ->  {UPSTREAM}", file=sys.stderr)
    srv.serve_forever()
