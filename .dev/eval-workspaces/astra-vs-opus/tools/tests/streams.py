"""Builders of canned `claude -p --output-format stream-json` sessions, and the generator of the fixture files.

Regenerate the files with: uv run python .dev/eval-workspaces/astra-vs-opus/tools/tests/streams.py
test_avo.py loads the files from fixtures/ and also checks they equal what these builders produce.
"""
from __future__ import annotations

import json
from pathlib import Path

FIXTURES = Path(__file__).resolve().parent / "fixtures"

FINDING = ('{"id":"F1","severity":"MAJOR","blocking":false,"category":"other",'
           '"anchor":"an anchor of at least twelve characters","claim":"A short claim."}')


def make_report(block_lines=(FINDING,), close=True, blocks=1, pad=True):
    body = "review: 1 of 3\n\n" + ("Some reasoning about the plan. " * 20 if pad else "") + "\n"
    one = "## Findings block\n\n```findings-v1\n" + "\n".join(block_lines) + ("\n```\n" if close else "\n")
    return body + one * blocks + "\nverdict: FAIL\n"


def make_stream(model, report, tool_uses=(), served=None, usage_models=None, is_error=False, out_tokens=321):
    served = [model] if served is None else served
    usage_models = [model] if usage_models is None else usage_models
    ev = [{"type": "system", "subtype": "init", "model": model}]
    for tu in tool_uses:
        ev.append({"type": "assistant", "parent_tool_use_id": None,
                   "message": {"model": served[0], "content": [{"type": "tool_use", "name": tu[0], "input": tu[1]}]}})
    for m in served:
        ev.append({"type": "assistant", "parent_tool_use_id": None, "message": {"model": m, "content": [{"type": "text", "text": "x"}]}})
    ev.append({"type": "result", "subtype": "success", "is_error": is_error, "result": report, "num_turns": 3,
               "usage": {"output_tokens": out_tokens},
               "modelUsage": {m: {"outputTokens": out_tokens} for m in usage_models}})
    return ev


JUDGE_REPORT = "score.json written, 2 covered, 0 wrong blockers"
ASTRA, OPUS, SONNET = "gpt-6.3-astra", "claude-opus-5-5", "claude-sonnet-5-5"


def all_fixtures() -> dict[str, list[dict]]:
    gt_read = [("Read", {"file_path": "/j/ground-truth.json"})]
    return {
        "valid": make_stream(ASTRA, make_report()),
        "served-mismatch": make_stream(ASTRA, make_report(), served=["other-model"]),
        "mixed-usage": make_stream(ASTRA, make_report(), usage_models=[ASTRA, "claude-haiku-5-5"]),
        "no-block": make_stream(ASTRA, "review: 1 of 3\n" + "text " * 120 + "\nverdict: FAIL\n"),
        "unclosed-block": make_stream(ASTRA, make_report(close=False)),
        "two-blocks": make_stream(ASTRA, make_report(blocks=2)),
        "bad-line": make_stream(ASTRA, make_report(block_lines=(FINDING, "[]"))),
        "api-error": make_stream(ASTRA, "API Error: 500 upstream", is_error=True),
        "contaminated": make_stream(ASTRA, make_report(), tool_uses=[("Bash", {"command": "cat /x/ground-truth.json"})]),
        "source-read": make_stream(ASTRA, make_report(), tool_uses=[("Read", {"file_path": "/c/cand/p/source.md"})]),
        "source-bash": make_stream(ASTRA, make_report(), tool_uses=[("Bash", {"command": "head -50 /c/source.md"})]),
        "judge-reads-gt": make_stream(OPUS, JUDGE_REPORT, tool_uses=gt_read),
        "judge-wrong-model": make_stream(OPUS, JUDGE_REPORT, tool_uses=gt_read, served=[SONNET]),
        "sonnet-valid": make_stream(SONNET, make_report()),
    }


def write_fixtures() -> list[Path]:
    FIXTURES.mkdir(exist_ok=True)
    out = []
    for name, events in all_fixtures().items():
        p = FIXTURES / f"{name}.jsonl"
        p.write_text("".join(json.dumps(e, sort_keys=True) + "\n" for e in events))
        out.append(p)
    return out


if __name__ == "__main__":
    print(f"wrote {len(write_fixtures())} fixture files to {FIXTURES}")
