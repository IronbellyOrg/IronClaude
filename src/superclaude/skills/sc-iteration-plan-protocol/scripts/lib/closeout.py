"""Wave 13 and the `status` verb: where a run resumes, what waits on a person, the
close, and the result block of nine keys that every stop and `status` prints last.

The block never names an agent or a model. After a verified board write `next` names
the call of the ClickUp skill; the session runs it and relays the result.
"""

from __future__ import annotations

import json
import re

from . import apply, config, qa, render, state

TEMPLATES = state.SKILL_BASE / "templates" / "build"
BLOCK_KEYS = "run wave outcome plan board published escalations stop next".split()
OUTCOMES = ("complete", "partial", "stopped")
BOARD_WAVE = 11  # `apply --approved` ends it only when no row failed
FINAL_WAVE = 13

with open(state.SKILL_BASE / "data" / "error-codes.json", encoding="utf-8") as _fh:
    CODES = {c["code"]: c for c in json.load(_fh)["codes"]}
WAIT_CODES = tuple(c for c, entry in CODES.items() if entry["exit"] == 5)


def prints_block(code: str | None) -> bool:
    """Every stop prints the block except a usage stop and a wait (one DECISION NEEDED line)."""
    return code != "E-ITER-USAGE" and code not in WAIT_CODES


def wait_line(code: str) -> str:
    entry = CODES.get(code, {})
    why = entry.get("when", "see the error table")
    return f"DECISION NEEDED: {code} waits for a person ({why}): {entry.get('effect', '')}."


# ---------------------------------------------------------------- what the run holds
def last_wave(run: state.Run) -> int | None:
    """The last wave of the unbroken run of ended waves from the first."""
    done, last = set(state.ended_waves(run)), None
    for w in state.WAVES:
        if w not in done:
            break
        last = w
    return last


def plan_code_or_none(run: state.Run) -> str | None:
    return state.plan_code(run) if run.p("plan", "map.json").is_file() else None


def clickup_call(run: state.Run) -> str | None:
    """The call the session runs once the board write is verified: the skill name of the
    team file, the run folder and the iteration id."""
    try:
        cfg = config.validate(json.loads(run.p("config.lock.json").read_text("utf-8")))
        iteration = json.loads(run.p("facts.json").read_text("utf-8"))["iteration"][
            "id"
        ]
    except (OSError, ValueError, KeyError):
        return None
    return f"/sc:{cfg['clickup_skill']} --plan-run {run.path} --iteration {iteration}"


def escalations(run: state.Run) -> list:
    """[(one sentence "<item>: <why it waits and the next step>", the next action)]."""
    out: list = []
    done = state.ended_waves(run)
    wave = next((w for w in state.WAVES if w != FINAL_WAVE and w not in done), None)
    if wave == 10:
        act = "run `brief`, read it, then record the approver's line with `ruling approve`"
        code = plan_code_or_none(run) or "none yet"
        out.append(
            (f"approval: the approver has not answered plan code {code}: {act}.", act)
        )
    elif wave is not None:
        act = f"run the verbs of wave {wave} and check again with `status`"
        out.append((f"wave {wave} has not ended: {act}.", act))
    if run.p("qa").is_dir():
        try:
            qa.gate(run)
        except qa.QaRefused as exc:
            if exc.exit_code == 5:
                act = "the approver decides: change the plan (a new review starts) or leave it"
                out.append(
                    (
                        f"the plan review has a blocking finding after its re-check: {act}.",
                        act,
                    )
                )
    again = "run `apply --approved` again with the same approval id"
    for r in apply.last_rows(run).values():
        who = f"{r['story key']} {r['kind']}"
        if r["outcome"] == "failed":
            act = f"fix what the reason names, then {again}"
            why = render.untrusted_title(r["detail"], 200) or "no reason recorded"
            out.append((f"{who}: failed ({why}): {act}.", act))
        elif r["outcome"] == "restricted":
            act = (
                f"ask a person with {apply.NEEDS[r['kind']]} to make the write by hand"
            )
            out.append(
                (f"{who}: the writer's account may not make this write: {act}.", act)
            )
    counts = apply.board_counts(run)
    if any(counts[k] for k in ("closed", "restricted", "mismatches")):
        act = "read apply-notes.md for each row"
        said = ", ".join(f"{k} {counts[k]}" for k in apply.BOARD_KEYS)
        out.append((f"board counts: {said}: {act}.", act))
    return out


def values_for(run: state.Run | None, stop: str | None = None) -> dict:
    """The nine values of the block for a run (or for a stop before any run)."""
    if run is None:
        return dict.fromkeys(BLOCK_KEYS) | {
            "outcome": "stopped",
            "board": dict.fromkeys(apply.BOARD_KEYS, 0),
            "escalations": [],
            "stop": stop,
            "next": "fix the cause the message names, then run the command again",
        }
    items = [] if stop else escalations(run)
    nxt = items[0][1] if items else None
    if stop:
        nxt = "fix the cause the message names, then resume"
    elif state.ended(run, BOARD_WAVE) and not [i for i in items if "wave" in i[1]]:
        nxt = clickup_call(run) or nxt  # the board write is verified: the ClickUp call
    return {
        "run": run.id,
        "wave": last_wave(run),
        "outcome": "stopped" if stop else ("partial" if items else "complete"),
        "plan": plan_code_or_none(run),
        "board": apply.board_counts(run),
        "published": None,
        "escalations": [t for t, _ in items],
        "stop": stop,
        "next": nxt,
    }


# ---------------------------------------------------------------- the block
def scalar(value) -> str:
    if value is None:
        return "null"
    return (
        str(value)
        if isinstance(value, int)
        else json.dumps(str(value), ensure_ascii=False)
    )


def clean(text: str) -> str:
    """Owner-facing text: no wide dash, no `#123`, no `PR 123` outside a full reference."""
    text = text.replace(render.EM_DASH, "-").replace(render.EN_DASH, "-")
    text = re.sub(r"(?<![A-Za-z0-9._/-])#(\d+)", r"number \1", text)
    return re.sub(r"(?<!/)\bPR (\d+)", r"pull request \1", text)


def render_block(values: dict) -> str:
    """The nine keys, in order, rendered from templates/build/result.md."""
    tpl = (TEMPLATES / "result.md").read_text(encoding="utf-8")
    v, s = values, scalar
    board = ", ".join(f"{k}: {int(v['board'][k])}" for k in apply.BOARD_KEYS)
    fields = {
        "RUN": s(v["run"]),
        "WAVE": s(v["wave"]),
        "OUTCOME": v["outcome"],
        "PLAN": s(v["plan"]),
        "BOARD": "{" + board + "}",
        "PUBLISHED": s(v["published"]),
        "ESCALATIONS": "[" + ", ".join(s(e) for e in v["escalations"]) + "]",
        "STOP": s(v["stop"]),
        "NEXT": s(v["next"]),
    }
    for k, v in fields.items():
        tpl = tpl.replace("{{%s}}" % k, v)
    return render.check_text(clean(tpl))


def parse_block(text: str) -> dict:
    """The nine keys of the last yaml block of a text (used by tests and the contract)."""
    blocks = re.findall(r"```yaml\n(.*?)```", text, re.S)
    if not blocks or not blocks[-1].startswith("iteration_plan_return:\n"):
        raise ValueError("no yaml block with the single root key")
    lines = blocks[-1].splitlines()[1:]
    return {k: v for k, _, v in (ln.strip().partition(": ") for ln in lines)}


def close(run: state.Run) -> None:
    """`status --final`: the record's first line `Status: complete`, and wave 13 ended."""
    head, sep, rest = state.record_text(run).partition("\n")
    if head != "Status: complete":
        run.p("record.md").write_text("Status: complete" + sep + rest, encoding="utf-8")
    state.end_wave(run, FINAL_WAVE)
