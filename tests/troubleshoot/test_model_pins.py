"""Tie each rule function of ``_procedures.py``, not each clause, to the skill's text.

Changing a pinned sentence without the model fails here. The rules of
``_assertions.py`` are excluded: its flag table has the parity test in
``test_inline_fallback_parity.py``.
"""

from __future__ import annotations

import inspect
from pathlib import Path

import pytest

from tests.troubleshoot import _procedures

SKILL = (
    Path(__file__).resolve().parents[2]
    / "src/superclaude/skills/sc-troubleshoot-protocol"
)

MAIN = "SKILL.md"
PRIMITIVE = "refs/primitive-differential.md"
CARD = "refs/hypothesis-card-template.md"
AUDIT = "refs/diagnosability-audit.md"

PARSING_HELPERS = {
    "table_rows",
    "table_row_by_index",
    "producer_rows",
    "surviving_yes",
    "parse_locus",
    "parse_discriminator_form",
    "demo",  # a self-check of the helpers, no skill rule
}

# function -> (file, text copied from a sentence); not every modelled clause is listed
PINS = {
    "enumerate_producers": (
        (MAIN, "list every hit as a producer row — computed enums"),
        (MAIN, "for the exact token and `<var>=` assignments, excluding markdown"),
        (MAIN, "⇒ `producer-count=unknown`, treated as `insufficient`"),
        (
            MAIN,
            "Default every grep hit `surviving=yes`. Set `surviving=no` only with a cited taken `return`/`exit`/`break` `file:line`",
        ),
        (
            MAIN,
            "appends to a separate `## Mechanism rows` section that is excluded from the count invariant",
        ),
    ),
    "write_producers_md": (
        (
            MAIN,
            "Row count MUST equal the grep hit count and the audit line records both numbers. Zero `surviving=yes` rows while ≥1 producer row exists ⇒ contradiction",
        ),
        (MAIN, "then restore every row to `surviving=yes` before any consumer runs"),
        (MAIN, "and treat as `producer-count=unknown`"),
        (MAIN, "record `surviving=re-opened` in the contradiction audit"),
        (MAIN, "retain its prior exclusion as disputed evidence, not a filter"),
    ),
    "menu_equal": (
        (
            MAIN,
            "compare the SET of surviving producer identities (table row ID plus `file:line`) in the prompt with the SET in the on-disk table; the sets must match",
        ),
        (MAIN, "paste its full `## Producers` table verbatim (never summarised)"),
    ),
    "primitive_grep": (
        (MAIN, "Inspect each producer's source expression and immediate call operands"),
    ),
    "overwrite_run_site": (
        (
            MAIN,
            "Initial value `pending-producers` if step 1 found none; overwritten by S1.6.0b step 4 with the surviving producer's `file:line`",
        ),
    ),
    "locus_complete": (
        (
            MAIN,
            "then per *passing* arm add `CONTROL-PROOF:` `yes: <file:line>` / `no: <file:line>` / `unknown`",
        ),
        (MAIN, "One line each; `unknown` is legal, blank is illegal"),
        (MAIN, "`PRINT-SITE:` the file / stream / job / terminal"),
        (MAIN, "`RUN-SITE:` the `file:line` from step 1"),
        (MAIN, "`SAME-ENV:` `yes` / `no` / `unknown`"),
        (MAIN, "`OBSERVE-VIA:` `same-shell`"),
        (MAIN, "If the issue names more than one arm"),
    ),
    "derive_same_env": (
        (
            MAIN,
            "`no` if the issue text or the step-1 grounding (CI matrix, workflow file) names more than one machine, process, job, or environment label; `yes` if exactly one is named and RUN-SITE is in it; otherwise `unknown`",
        ),
    ),
    "requires_runs_in": (
        (
            MAIN,
            "`SAME-ENV ≠ yes` ⇒ every probe result and every hypothesis card carries `runs-in=<RUN-SITE label>`",
        ),
    ),
    "verdict_from_log": (
        (
            MAIN,
            "the verdict is the last line in that log matching the harness's result marker",
        ),
        (MAIN, "no marker line ⇒ `verdict: unobservable`, `status: blocked`"),
    ),
    "outcome_match": (
        (
            CARD,
            "`consistent` is compatibility, not confirmation; a both-consistent result cannot select a cause",
        ),
    ),
    "bracket_trigger": (
        (
            PRIMITIVE,
            "trigger = error text or `producers.md` names a numeric limit, OR the same input passes at a smaller value",
        ),
    ),
    "bracket": (
        (
            PRIMITIVE,
            "report `bracket=[<pass>,<fail>] width=<w>` or `UNDETERMINED — no passing value in [N-12, N]`; guard = highest passing value",
        ),
    ),
    "cosmetic_counter": (
        (
            MAIN,
            "`ls`, `Write`, and persist-on-receipt calls are exempt. Exempt reads inside `<output-dir>`: `job-*.log`, `job-*.md`, `*.stream.jsonl`, `<output-dir>/artifacts/**`, and any file whose content is written into a probe row. The counter resets on a source/artifact Read or Bash inspection.",
        ),
        (
            MAIN,
            "After **5** consecutive `Read`/`Glob` calls on `<output-dir>/` with no Read/Bash on a source file or downloaded artifact",
        ),
        (MAIN, "fires after 5 consecutive, re-fires at 10, 15"),
    ),
    "counter_key": (
        (
            AUDIT,
            "with digits stripped so re-numbered runs of the same venue share one 3-round key",
        ),
    ),
    "bump_rounds": (
        (
            AUDIT,
            "Increment once per invocation that emits a tasklist with `discriminator-required: yes`",
        ),
    ),
    "hardstop_verdict": (
        (
            AUDIT,
            "`capability-verdict: blocked` is valid ONLY when the search establishes `usable-capture-routes: 0`",
        ),
        (
            MAIN,
            "an emitter row plus `re-run permitted: no` ⇒ `pipeline_hardening_verdict: blocked-on-authorization`, `status: blocked`",
        ),
    ),
    "timestamp_ok": (
        (
            "refs/agent-assertions.md",
            "Timestamp/Date/pushed_at later than artifact mtime + 5 min or equal to T00:00:00Z",
        ),
    ),
    "differential_decision": (
        (
            PRIMITIVE,
            "exact≠reference on failing AND both equal on passing ⇒ cause class `substituted primitive`",
        ),
        (
            PRIMITIVE,
            "Any cell unobserved or single environment ⇒ `comparator=none`, Diagnosis begins `UNDETERMINED — no comparator`, cap 0.4",
        ),
    ),
    "check_rows": (
        (
            AUDIT,
            "**probe-rows-truncated**: <n> (omitted base pairs when more than 8 were proposed",
        ),
        (MAIN, "one `<id>-exact` / `<id>-ref` pair per `surviving=yes` producer"),
        (
            MAIN,
            "one control row (`CONTROL-PROOF: yes: <file:line>` arm, else the table's control column)",
        ),
        (MAIN, "seek at least one pair that differs between any two surviving causes"),
        (MAIN, "if `verdict ∈ {sufficient, unknown}` then `verdict := partial`"),
        (MAIN, "one shared budget of at most 8 base pairs"),
        (MAIN, "no grounded split ⇒ header `indistinguishable: <a>,<b>`"),
    ),
    "behaviour_row": (
        (
            MAIN,
            "Status `recalled, not load-bearing`, and add a probe row observing the asserted behaviour directly",
        ),
        (
            MAIN,
            "to `<output-dir>/behaviour-definitions.md` **before** issuing the fetch",
        ),
        (MAIN, "adding words about output appearance or format is a violation"),
        (MAIN, "*Fetch query* built only from the words in column 3"),
        (MAIN, "missing/empty caps the card at 0.5"),
    ),
    "hc_rename_hits": (
        ("refs/pipeline-hardening-closure.md", "ordered wave pipeline **HC0 → HC5**"),
    ),
}


def _texts() -> dict[str, str]:
    names = {name for pins in PINS.values() for name, _ in pins}
    return {name: (SKILL / name).read_text(encoding="utf-8") for name in names}


def _unpinned(texts: dict[str, str]) -> list[str]:
    return [
        rule
        for rule, pins in PINS.items()
        if any(sentence not in texts[name] for name, sentence in pins)
    ]


def test_every_model_rule_is_pinned_or_a_parsing_helper() -> None:
    public = {
        name
        for name, value in vars(_procedures).items()
        if inspect.isfunction(value)
        and value.__module__ == _procedures.__name__
        and not name.startswith("_")
    }
    assert public - PARSING_HELPERS == set(PINS)
    assert PARSING_HELPERS <= public


def test_every_pinned_sentence_is_in_the_skill() -> None:
    assert _unpinned(_texts()) == []


@pytest.mark.parametrize(
    ("rule", "index"),
    [(rule, i) for rule in sorted(PINS) for i in range(len(PINS[rule]))],
)
def test_altering_a_pinned_sentence_is_noticed(rule: str, index: int) -> None:
    name, sentence = PINS[rule][index]
    texts = _texts()
    texts[name] = texts[name].replace(sentence, sentence[:-1] + "?")
    assert rule in _unpinned(texts)
