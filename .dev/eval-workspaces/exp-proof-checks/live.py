"""The real reader caller (issue 1672, part 06): one model, no tools, an empty folder, our gateway proxy.

It follows `live_caller` of `exp-autonomy-suite/probe_grader.py` and also returns the tokens.
The token goes into the call's environment only; no text that leaves here holds it.
"""

from __future__ import annotations

import contextlib
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path

import common

from superclaude.cli.pipeline.process import ClaudeProcess
from superclaude.cli.review.decide.eval import proxy
from superclaude.cli.review.decide.eval.runner_env import (
    ISOLATION_ARGS,
    build_call_env,
    redact,
    resolve_upstream,
    settings_file,
)

SUITE = common.ROOT.parent / "exp-autonomy-suite"
SLOT = 3  # `run.py` uses slot 1 and `probe_grader.py` slot 2
CALL_SECONDS = 300
SERVED = re.compile(r"RESPONSE backend served model=(\S+)")


class CallError(ValueError):
    """A call that gave no complete answer; `usd` is the cost it reported, if any."""

    def __init__(self, message: str, usd: float | None = None):
        super().__init__(message)
        self.usd = usd


def _gateway(environ) -> dict[str, str]:
    sys.path.insert(0, str(SUITE))
    import sandbox

    try:
        return sandbox._gateway(environ)
    except Exception as err:  # its own error type; the runner stops on a ValueError
        raise ValueError(str(err)) from None


def _number(value):
    return value if isinstance(value, (int, float)) and not isinstance(value, bool) else None


def _answer(code: int, stream: Path, logged: str, secrets) -> dict:
    """The five fields from the last `result` record and this call's part of the proxy log."""
    record: dict = {}
    if stream.is_file():
        for line in stream.read_text(encoding="utf-8", errors="replace").splitlines():
            with contextlib.suppress(ValueError):
                entry = json.loads(line)
                if isinstance(entry, dict) and entry.get("type") == "result":
                    record = entry
    usage = record.get("usage") or {}
    usd, text = _number(record.get("total_cost_usd")), record.get("result")
    tokens = [_number(usage.get(name)) for name in ("input_tokens", "output_tokens")]
    served = sorted(set(SERVED.findall(logged)))
    if code or record.get("is_error") or not isinstance(text, str):
        raise CallError(f"the call failed with exit {code}", usd)
    if usd is None or None in tokens:
        raise CallError("the call reported no token or cost figure", usd)
    if len(served) != 1:
        raise CallError(f"the proxy log names {len(served)} served models", usd)
    return {"text": redact(text, secrets), "served": served[0], "tokens_in": tokens[0], "tokens_out": tokens[1],
            "usd": usd}


@contextlib.contextmanager
def live_caller(environ=os.environ):
    """One proxy for all calls; yields the `call(model, prompt)` of `readers.read`."""
    upstream = resolve_upstream(None, environ, settings_file(environ))
    if not upstream:
        raise ValueError("no gateway address for the proxy")
    gateway = _gateway(environ)
    url, log = proxy.start(SLOT, upstream=upstream)

    def call(model: str, prompt: str) -> dict:
        scratch = Path(tempfile.mkdtemp(prefix="proof-reader-"))
        try:
            before = log.stat().st_size if log.is_file() else 0
            (scratch / "work").mkdir()  # empty: no project file is in reach
            process = ClaudeProcess(
                prompt=prompt, output_file=scratch / "stream.jsonl", error_file=scratch / "stderr.log",
                max_turns=1, model=model, timeout_seconds=CALL_SECONDS, output_format="stream-json",
                extra_args=[*ISOLATION_ARGS, "--tools", ""], env_vars=build_call_env(scratch, url, model, gateway),
                reviewer_profile=True, cwd=scratch / "work")
            process.start()
            code = process.wait()
            with log.open(encoding="utf-8", errors="replace") as handle:
                handle.seek(before)
                logged = handle.read()
            return _answer(code, scratch / "stream.jsonl", logged, gateway.values())
        except CallError:
            raise
        except Exception as err:
            raise CallError(redact(str(err), gateway.values())) from None
        finally:
            shutil.rmtree(scratch, ignore_errors=True)

    try:
        yield call
    finally:
        proxy.stop(SLOT)
