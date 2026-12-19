"""Wave 2, the cards: `prepare` writes the inputs, the card stubs and the prompts; `check cards` judges what the workers filled.

A card is one block of a batch file (`cards/batch-<nn>.md`): four lines of machine data the driver wrote, then 21 judgment lines a worker
fills in place (REQ 5.2). Issue text reaches a worker only inside delimited data blocks, which the prompt says are data. Every word list
is read from `data/vocabulary.json` and the config; no person, repository or branch name is typed here.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from . import gh as ghmod
from . import keys as keymod
from . import render, state, tables, workers

SKILL_BASE = Path(__file__).resolve().parents[2]
with open(SKILL_BASE / "data" / "vocabulary.json", encoding="utf-8") as _fh:
    VOCAB = json.load(_fh)
with open(SKILL_BASE / "data" / "thresholds.json", encoding="utf-8") as _fh:
    THRESHOLDS = json.load(_fh)

BATCH_SIZE = THRESHOLDS["card_batch_size"]
COMMENT_CHARS = 2000
BODY_CHARS = 20000
WORKER_TEXT_CAP = 500  # one filled line of a card, a theme or a link report
MACHINE_FIELDS = ("Title", "Repository", "Input", "Input hash")
FIELD = re.compile(r"^([A-Za-z][A-Za-z -]*?):[ \t]?(.*)$")
KEY_LIST = re.compile(r"^[A-Z][A-Z0-9]{1,7}-[1-9][0-9]*$")


# ---------------------------------------------------------------- prepare
def batches(rows: list[dict], size: int = BATCH_SIZE) -> list[list[dict]]:
    """Open in-scope issues, grouped by repository (sorted by key and number), cut into batches of at most `size`."""
    out: list[list[dict]] = []
    by_repo: dict[str, list[dict]] = {}
    for r in rows:
        by_repo.setdefault(keymod.parse_key(r["key"])[0], []).append(r)
    for prefix in sorted(by_repo):
        group = sorted(by_repo[prefix], key=lambda r: int(r["number"]))
        for i in range(0, len(group), size):
            out.append(group[i : i + size])
    return out


def _data(label: str, text: str) -> str:
    """One delimited data block: the markers inside the text are broken so the text cannot close its own block."""
    safe = (
        render.drop_controls(text, keep="\n\t")
        .replace("<<<", "< < <")
        .replace(">>>", "> > >")
    )
    return f"<<<DATA-BEGIN {label}>>>\n{safe}\n<<<DATA-END {label}>>>"


def _one(value, cap: int = 300) -> str:
    """A GitHub-supplied fact on one unfenced line of a worker input file: one neutral line, bounded (the free text goes in data blocks)."""
    return render.untrusted_title(value, cap)


def read_comments(g: ghmod.Gh, repo: str, number: int) -> str:
    rows = (
        g.api_json(
            f"repos/{repo}/issues/{int(number)}/comments?per_page=100", paginate=True
        )
        or []
    )
    text = "\n\n".join(
        f"{render.untrusted_title((c.get('user') or {}).get('login', 'someone'))} at {render.untrusted_title(c.get('created_at', ''))}:\n{c.get('body') or ''}"  # the body is fenced by _data where the comments are written
        for c in rows
    )
    return text[:COMMENT_CHARS] + (
        f"\n[cut at {COMMENT_CHARS} characters]" if len(text) > COMMENT_CHARS else ""
    )


def input_file_text(
    row: dict, issue: dict, comments: str, carry: dict | None, ongoing: dict | None
) -> str:
    """`inputs/<KEY>.md`: the facts of one issue, the free text inside data blocks."""
    lines = [
        f"# {row['key']}: the input of one card",
        "",
        f"Repository: {row['repo']}",
        f"Issue number: {row['number']}",
        "State: open",
        f"Labels: {_one(','.join(sorted(str(lab.get('name', '')) for lab in issue.get('labels') or [])))}",
        f"Assignees: {_one(row['assignees'])}",
        f"Issue type: {_one((issue.get('type') or {}).get('name', ''))}",
        f"Milestone: {_one((issue.get('milestone') or {}).get('title', ''))}",
        f"Board iteration: {_one(row['iteration'])}",
        f"Updated: {_one(issue.get('updated_at', ''))}",
    ]
    if carry:
        lines += [
            f"Carried over from: {_one(carry['iteration'])}",
            f"Open pull request: {_one(carry['open_pr']) or 'none'}",
            f"Merged pull request: {_one(carry['merged_pr']) or 'none'}",
            f"Needs status note: {_one(carry['needs_status_note'])}",
        ]
        if carry["remaining"]:
            lines += [
                "",
                _data("closeout-remaining", carry["remaining"]),
                _data("closeout-why", carry["why"]),
            ]
    if ongoing and ongoing["picked_up"] == "picked-up":
        lines += [
            f"Picked up: {_one(ongoing['evidence'])}",
            f"Pull requests: {_one(ongoing['pull_requests']) or 'none'}",
        ]
    lines += [
        "",
        _data("title", row["title"]),
        "",
        _data("body", (issue.get("body") or "")[:BODY_CHARS]),
        "",
        _data("comments", comments),
        "",
    ]
    return "\n".join(lines)


def vocabulary_text() -> str:
    pairs = [
        ("review-check", "card_review_check"),
        ("kind", "card_kinds"),
        ("still-relevant", "card_still_relevant"),
        ("size", "card_sizes"),
        ("architecture-change", "card_architecture_change"),
        ("gate (kind, then `: text` unless none)", "card_gate_kinds"),
        ("priority-proposal", "card_priority"),
        ("priority-change", "card_priority_change"),
        ("iteration-fit", "card_fit"),
        ("overlap type (in overlap-candidates)", "card_overlap_types"),
        ("question kind", "question_kinds"),
    ]
    lines = [f"- `{name}`: {', '.join(VOCAB[key])}" for name, key in pairs]
    lines += [
        "- `theme`, `priority-evidence`, `fit-reason`, `evidence-read`, `unverified`: one line of plain English each; `unverified` may be `none`",
        "- `hard-depends-on`, `blocks`, `soft-related`: a comma list of keys, or `none`",
    ]
    return "\n".join(lines)


def fill_prompt(template: str, values: dict) -> str:
    for k, v in values.items():
        template = template.replace(f"@@{k}@@", v)
    if "@@" in template:  # any @@ left, whatever is between the two signs
        bad = [ln.strip()[:80] for ln in template.split("\n") if "@@" in ln]
        raise ValueError("the prompt still holds an @@ marker: " + " / ".join(bad))
    return template


def stub_text(template: str, batch_no: int, run_id: str, items: list[dict]) -> str:
    """The batch stub: the template's header and one filled block per issue (`m_` names filled, judgment markers left)."""
    begin, end = "<!-- cards-begin -->\n", "<!-- cards-end -->\n"
    head, rest = template.split(begin, 1)
    block, tail = rest.split(end, 1)
    machine = {
        "m_batch": f"{batch_no:02d}",
        "m_run": run_id,
        "m_count": str(len(items)),
    }
    head = _fill_machine(head, machine)
    blocks = "\n".join(
        _fill_machine(
            block,
            {
                "m_key": it["key"],
                "m_title": render.untrusted_title(it["title"]),
                "m_repo": it["repo"],
                "m_input": it["input"],
                "m_hash": it["hash"],
            },
        )
        for it in items
    )
    return head + begin + blocks + end + tail


def _fill_machine(text: str, values: dict) -> str:
    for k, v in values.items():
        text = text.replace("{{RF_PLACEHOLDER:%s}}" % k, workers_safe(v))
    return text


def workers_safe(value: str) -> str:
    """Machine text goes into a stub that is later split on fill markers: a marker typed in an issue title must not survive."""
    return re.sub(r"\{\{RF_PLACEHOLDER:|<!-- fill -->", "[marker removed]", value)


# ---------------------------------------------------------------- parsing and checking a filled batch
def parse_cards(text: str) -> dict[str, dict]:
    """{key: {field: value}} of a batch file. A line `name: value` opens a field; a line that starts with two spaces continues it."""
    cards: dict[str, dict] = {}
    cur: dict | None = None
    field = None
    for line in text.split("\n"):
        m = re.match(r"^## (\S+)\s*$", line)
        if m:
            cur, field = {"_line": []}, None
            cards[m.group(1)] = cur
            continue
        if cur is None or line.startswith("<!--") or not line.strip():
            continue
        if (line.startswith("  ") or line.startswith("- ")) and field:
            cur[field] += "\n" + render.untrusted_title(line, WORKER_TEXT_CAP)
            continue
        f = FIELD.match(line)
        if f:
            field = f.group(1).strip()
            # a worker wrote this from issue text: what later files and briefs show of it is one neutral bounded line
            cur[field] = render.untrusted_title(f.group(2), WORKER_TEXT_CAP)
    return cards


def _in(value: str, allowed) -> bool:
    return value in allowed


def _keys(
    value: str, known: set, own: str, what: str, problems: list, key: str
) -> None:
    if value == "none":
        return
    for item in [v.strip() for v in value.split(",") if v.strip()]:
        if not KEY_LIST.match(item):
            problems.append(f"{key} {what}: {item!r} is not a key")
        elif item not in known:
            problems.append(f"{key} {what}: {item} is not a key of this run")
        elif item == own:
            problems.append(f"{key} {what}: an issue cannot name itself")


def answered_ok(answer: str, repo: str, key: str) -> bool:
    """`answered <link>` where the link is a comment on this card's own issue: <repository>/issues/<number>#issuecomment-<id>."""
    number = keymod.parse_key(key)[1]
    return (
        re.fullmatch(
            rf"answered https://github\.com/{re.escape(repo)}/issues/{number}#issuecomment-[0-9]+",
            answer,
        )
        is not None
    )


def check_card(
    key: str, card: dict, cfg: dict, known: set, table: keymod.KeyTable
) -> list[str]:
    """The problems of one card (REQ 5.2 and design D6)."""
    problems: list[str] = []
    for f in MACHINE_FIELDS:
        if f not in card:
            problems.append(f"{key}: the machine line {f!r} is missing")
    for f in VOCAB["card_fields"]:
        if f not in card:
            problems.append(f"{key}: the field {f!r} is missing")
        elif not card[f].strip():
            problems.append(f"{key} {f}: empty")
    if problems:
        return problems
    try:
        ident = table.resolve(key)
        repo = table.repo_of(ident)["repo"]
        if card["Repository"] != repo:
            problems.append(
                f"{key}: the card says repository {card['Repository']} but the key belongs to {repo}"
            )
    except keymod.KeysError as exc:
        problems.append(f"{key}: {exc.message}")
    simple = {
        "review-check": "card_review_check",
        "kind": "card_kinds",
        "still-relevant": "card_still_relevant",
        "size": "card_sizes",
        "architecture-change": "card_architecture_change",
        "priority-proposal": "card_priority",
        "priority-change": "card_priority_change",
        "iteration-fit": "card_fit",
    }
    for f, vk in simple.items():
        if not _in(card[f], VOCAB[vk]):
            problems.append(
                f"{key} {f}: {card[f]!r} is not one of {', '.join(VOCAB[vk])}"
            )
    for f in ("hard-depends-on", "blocks", "soft-related"):
        _keys(card[f], known, key, f, problems, key)
    if card["overlap-candidates"] != "none":
        for item in [
            v.strip() for v in card["overlap-candidates"].split(",") if v.strip()
        ]:
            other, _, kind = item.partition(":")
            if not KEY_LIST.match(other) or other not in known:
                problems.append(
                    f"{key} overlap-candidates: {other!r} is not a key of this run"
                )
            elif kind not in VOCAB["card_overlap_types"]:
                problems.append(
                    f"{key} overlap-candidates: {kind!r} is not one of {', '.join(VOCAB['card_overlap_types'])}"
                )
    gate_kind, _, gate_text = card["gate"].partition(":")
    if gate_kind.strip() not in VOCAB["card_gate_kinds"]:
        problems.append(
            f"{key} gate: {gate_kind.strip()!r} is not one of {', '.join(VOCAB['card_gate_kinds'])}"
        )
    elif gate_kind.strip() != "none" and not gate_text.strip():
        problems.append(
            f"{key} gate: a gate of kind {gate_kind.strip()} needs its text after a colon"
        )
    areas = {a["id"] for a in cfg["areas"]}
    if card["area"] != "none" and card["area"] not in areas:
        problems.append(f"{key} area: {card['area']!r} is not an area of the config")
    tags = {t["tag"] for t in cfg["capability_tags"]}
    if card["needs"] != "none":
        for tag in [t.strip() for t in card["needs"].split(",") if t.strip()]:
            if tag not in tags:
                problems.append(
                    f"{key} needs: {tag!r} is not a capability tag of the config"
                )
    if card["open-questions"].strip() != "none":
        for line in card["open-questions"].split("\n"):
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in re.sub(r"^-\s*", "", line).split("|")]
            if len(parts) != 3 or not all(parts):
                problems.append(
                    f"{key} open-questions: {line!r} is not `- question | kind | answer`"
                )
                continue
            _q, kind, answer = parts
            if kind not in VOCAB["question_kinds"]:
                problems.append(
                    f"{key} open-questions: kind {kind!r} is not one of {', '.join(VOCAB['question_kinds'])}"
                )
            elif answer.startswith("answered") and not answered_ok(
                answer, card["Repository"], key
            ):
                problems.append(
                    f"{key} open-questions: {answer!r} is not `answered <link to a comment on this issue>`"
                )
            elif (
                kind == "gate"
                and answer not in VOCAB["question_answers"]
                and not answer.startswith("answered")
            ):
                problems.append(
                    f"{key} open-questions: a question of the kind gate is never answered inside the work ({answer!r}); "
                    f"use issue-owner-decides, not-now or an answered link"
                )
    return problems


def batch_state(run: state.Run, stub_rel: str, wave: int = 2) -> tuple[str, str | None]:
    """(text of the file, text of the stub the driver wrote or None when no worker wave recorded it)."""
    text = run.p(stub_rel).read_text(encoding="utf-8")
    snap = (state.load_state(run).get("wave_snapshots") or {}).get(str(wave))
    if snap:
        back = run.p("backup", snap["backup"], stub_rel)
        if back.is_file():
            return text, back.read_text(encoding="utf-8")
    return text, None


def check_batches(
    run: state.Run, cfg: dict, facts: dict
) -> tuple[list[str], list[str]]:
    """(problems, batch files checked) over every batch of manifest.tsv."""
    problems: list[str] = []
    manifest = (
        tables.read(run.p("manifest.tsv")) if run.p("manifest.tsv").is_file() else []
    )
    if not manifest:
        return ["manifest.tsv is missing or empty: run prepare first"], []
    keys_rows = tables.read(run.p("keys.tsv"))
    repos = [
        {
            "key": r["key"],
            "repo": r["repo"],
            "node_id": facts["repositories"][r["key"]]["node_id"],
        }
        for r in cfg["repositories"]
    ]
    table = keymod.KeyTable(repos, keys_rows)
    known = {r["key"] for r in keys_rows} | (
        {r["key"] for r in tables.read(run.p("known.tsv"))}
        if run.p("known.tsv").is_file()
        else set()
    )
    by_batch: dict[str, list[str]] = {}
    for m in manifest:
        by_batch.setdefault(m["batch"], []).append(m["key"])
    files = []
    for batch in sorted(by_batch):
        rel = f"cards/batch-{batch}.md"
        files.append(rel)
        if not run.p(rel).is_file():
            problems.append(f"{rel}: the file is missing")
            continue
        text, original = batch_state(run, rel)
        if workers.FILL.search(text):
            problems.append(f"{rel}: the file is still a stub (a fill marker is left)")
            continue
        if original is None:
            problems.append(
                f"{rel}: no recorded stub to compare with (no worker wave was started for it)"
            )
            continue
        if not workers.matches_stub(original, text, flipped_ok=True):
            problems.append(f"{rel}: text outside the fill markers changed")
            continue
        cards = parse_cards(text)
        if set(cards) != set(by_batch[batch]):
            problems.append(
                f"{rel}: the cards ({', '.join(sorted(cards))}) are not the batch's issues ({', '.join(sorted(by_batch[batch]))})"
            )
            continue
        for key in sorted(cards):
            problems.extend(check_card(key, cards[key], cfg, known, table))
    return problems, files


def flip_when_quiet(
    run: state.Run, rel: str, started_at: float | None
) -> tuple[bool, str]:
    """Flip a checked stub to `Status: complete`, only after `quiet` exits 0, and remember what the checker wrote.

    A first line of `Status: complete` is trusted only when the file is byte for byte what this checker flipped before; a worker that
    sets the line itself (or edits a flipped file) has it put back to `Status: incomplete` and must wait out the quiet time again.
    Returns (done, label): label is `flipped`, `already`, `quiet` timing words (`changing`, `deadline`) or `reset`."""
    f = run.p(rel)
    text = f.read_text(encoding="utf-8")
    st = state.load_state(run)
    head, sep, rest = text.partition("\n")
    if head == "Status: complete":
        if st.get("flipped", {}).get(rel) == state.sha256_bytes(text.encode("utf-8")):
            return True, "already"
        f.write_text(
            "Status: incomplete" + sep + rest, encoding="utf-8"
        )  # not the checker's own flip: back to a stub, mtime restarts
        return False, "reset"
    code, label = state.quiet_status(f, started_at=started_at)
    if code != 0:
        return False, label
    flipped = "Status: complete" + sep + rest
    f.write_text(flipped, encoding="utf-8")
    st.setdefault("flipped", {})[rel] = state.sha256_bytes(flipped.encode("utf-8"))
    state.save_state(run, st)
    return True, "flipped"
