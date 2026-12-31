"""Text pins for the Review phase of `/sc:design` (issue 603).

The command is Markdown, so this file holds the full expected rule text: a change
of wording is made in `design.md` and here. Deleting any word of a rule fails.
Reads the SOURCE file, not the installed or `.claude/` copy.
"""

from __future__ import annotations

import itertools
import json
import re
from pathlib import Path

import pytest
from click.testing import CliRunner

from superclaude.cli.review import review_group

DESIGN = (
    Path(__file__).resolve().parents[2]
    / "src"
    / "superclaude"
    / "commands"
    / "design.md"
)
TEXT = DESIGN.read_text(encoding="utf-8")


def _section(text: str, heading: str) -> str:
    """The text of one `##` or `###` section, up to the next heading of its level."""
    level = heading.split(" ", 1)[0]
    match = re.search(
        rf"^{re.escape(heading)}\n(.*?)(?=^#{{2,{len(level)}}} |\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1) if match else ""


FLOW_STEPS = """
5. **Document**: Generate clear design documentation with diagrams and specifications, with the line `Review: pending` next to the `Grounding:` line (a comment or caption line for `--format code` and `--format diagram`)
6. **Review**: Have separate reviewers check the document, fix the blocking findings and re-review, for every `--type` and `--format` (see Review phase)
""".strip()

REVIEW_PHASE = """
Separate reviewers check the design before the run completes. Read these two files in full before the first step of this phase:

- the **Review Loop** section of `~/.claude/commands/sc/spec-panel.md` (else `.claude/commands/sc/spec-panel.md`);
- `~/.claude/rules/prompts/document_review_loop_prompts.md`.

The phase follows that section, including its limit and its escalation, and the prompts of that file. This file states no limit and no grading rule of its own.

```
Document (writes "Review: pending") -> Review

Review:  prepare -> choose reviewers -> freeze copy -> review -> check reports -> merge
                        ^                                                          |
                        |                        REVISE                            |
                        +-- record revision <- re-check changed lines <- revise <--+
                                                  PASS -> delivery check -> passed
                                                  ESCALATE ---------------> escalated
         any step that cannot complete ------------------------------------> not run
         a nested reviewer returns blocked --------------------------------> blocked
```

### Design file and review folder

| Run | Design file | Review folder | Reviewer report folders |
|---|---|---|---|
| Unattended | `--output`, else `<report-dir>/design-report.md` | `<report-dir>/review-<UTC timestamp>/` | `<report-dir>/nested/spec-panel-<n>/` |
| Attended with `--output` | `--output` | a new `mktemp -d` folder | `<review folder>/nested/spec-panel-<n>/` |
| Attended without `--output` | `<review folder>/design.md` | a new `mktemp -d` folder | `<review folder>/nested/spec-panel-<n>/` |

The review folder is new on every run; create it before Document writes the design file. `<n>` counts reviewer runs, is never reused, and is the next number whose folder does not exist. An attended run prints the folder path and shows the design in chat.

The review folder holds, per round, `panel-<round>.json`, `candidate-<round>.md`, `merged-<round>.md` and `fixmap-<round>.md`, and one `ledger.json` for the run. At the start of each round, copy the design file to `candidate-<round>.md` (the frozen copy) and record its SHA-256. Reviewers read the frozen copy, which is never edited.

### Reviewers

Each reviewer is one fresh agent. The design session never reviews its own design. When no fresh reviewer can be started, the review ends as not run.

Each agent's prompt is the filled FIRST-REVIEW prompt (round 1) or the filled RE-REVIEW prompt (later rounds) of the prompts file, plus the brief additions below, and it invokes:

```
/sc:spec-panel @<review folder>/candidate-<round>.md --mode critique --target-release <release> --unattended --report-dir <nested folder>
```

A re-review adds `--re-review <review folder>/merged-<previous>.md --baseline <review folder>/candidate-<previous>.md`. The report is `<nested folder>/spec-panel-report.md`. `<release>` is the design's own `target_release` only when the whole value consists of ASCII letters, ASCII digits, `.`, `_` and `-` and starts with an ASCII letter or digit, else `unspecified` (never a trimmed or shortened form of the value); it is never written into the design, and the end message names it.

### Brief additions

- Every review: the repository root, the design target (the source of requirements), and the design's `Grounding:` line.
- After a revision: every code name, signature or `file:line` in the changed lines that could not be confirmed, with an answer required for each.
- Re-review only, these three sentences word for word:
  - "Write a blocking finding line, with its ledger id, for every prior blocker you mark open or regressed, quoting text that is in the current candidate (the nearest remaining text if the old quote is gone)."
  - "For every prior blocker you mark resolved whose quoted text is still in the candidate, write a non-blocking finding line with the same quote and the same refs as the ledger row, naming no other requirement id in the claim."
  - "Mark an id resolved only when every claim listed under it is fixed."

### Usable report

Check each nested run for a `blocked` result first: it ends the run as blocked. A report is usable only when all of these hold:

- its findings block is readable;
- its final `verdict:` line agrees with that block (`FAIL` if and only if a blocking finding line exists);
- it names the frozen copy's SHA-256;
- every blocking finding has an `anchor` quote found in the frozen copy, with runs of whitespace treated as one space;
- on a re-review, each prior blocker has a status, and each one marked open or regressed has a finding line.

A failed nested run, or one with no return contract, counts as unusable even when its report is readable. An unusable or missing report is run once more under the next `<n>`. The replaced attempt still counts as a report of the round: if it had a blocking finding and the rerun is clean, the run ends as not run and names that finding. A report that is still unusable but has readable findings goes to merge: it can add blockers and never counts toward a pass. The one exception is a report with a blocking finding whose quote cannot be found: it is not merged, the round ends as not run, and the cause names the usable reports and their blockers. The end message names every unusable report.

### Script calls

Choose the reviewers, with `<kind>` `first` in round 1 and `re-review` after it. Save the output as `panel-<round>.json`; the reviewer ids are `reviewers[].reviewer_id`.

```
superclaude review panel resolve --run-id <review folder name> --kind <kind> --claude-without-gateway
```

On a machine with no gateway the reviewers are Claude models. A Claude model in the list is started on its family's short name (`opus`, `sonnet`, `haiku` or `fable`).

Merge the round's reports, with one `--report` for each reviewer:

```
superclaude review merge --ledger <review folder>/ledger.json --doc <review folder>/candidate-<round>.md --round <round> --report <id>=<path> --resolution <review folder>/panel-<round>.json --out <review folder>/merged-<round>.md
```

Record a revision:

```
superclaude review ledger revise --ledger <review folder>/ledger.json --old <review folder>/candidate-<round>.md --new <design file> --fixmap <review folder>/fixmap-<round>.md
```

Pass no `--cap`. `--old` is the frozen copy that was reviewed; another file is refused. Copy the ledger before `ledger revise`: it saves the ledger before it prints `fixmap_ok`, so when `fixmap_ok` is false or `unknown` is not empty, restore the copy, correct the fix map and run it once more, else end as not run. When a listed reviewer model cannot be started, a fresh agent on an available model replaces it, `--resolution` is left out, and the end message names the models used.

Without the `superclaude` command: one reviewer, the same usable-report check, and that report's verdict decides within the limit of the Review Loop section. That report stands in for the merged report everywhere, including the `--re-review` argument and `blocked_question`, and its own finding ids replace ledger ids. No ledger is kept. The end message says so.

### Round decision

| State after the reports are in | Next |
|---|---|
| A nested reviewer returned `blocked` | stop: ending blocked |
| No usable report | stop: ending not run, naming the round and open blocker ids |
| Merge prints `REVISE` | revise, record the revision, next round |
| Merge prints `ESCALATE` | ending escalated |
| Merge prints `PASS` and no report of the round ends `verdict: FAIL` | delivery check, then ending passed |
| Merge prints `PASS` but a report ends `verdict: FAIL` | ending not run |
| A helper command fails for any other reason | ending not run |

In the two `PASS` rows, the last report each reviewer returned also ends `verdict: FAIL` if the Review Loop section treats it so.

### Revise

The design session applies the REVISE prompt itself to the design file (the prompt's `{{CANDIDATE}}` is the design file, not the frozen copy), to the blocking findings the merged report names and to nothing else, and saves the fix map as `fixmap-<round>.md`. Before `ledger revise` and before the next frozen copy, it re-checks every code name, signature and `file:line` in the changed lines, corrects mismatches inside those lines, and corrects the `Grounding:` line if it changed. What it cannot confirm goes into the next brief; references still unconfirmed at the end are listed in the end message. Every revision is re-reviewed.

### The `Review:` line

The line sits next to `Grounding:`: a normal line for `--format spec`, a comment or caption line for `--format code` and `--format diagram`. Document writes `Review: pending`. The line is written once more, at the end:

```
Review: <passed|escalated|not run (<cause>)>; reviews: <count>; open blocking: <ids|none>; follow-ups: <count>; folder: <path>
```

`<count>` is the number of merged rounds (reports, without the `superclaude` command). A nested `blocked` writes `not run (spec-panel: <question>)`.

Delivery check, before writing `passed`: copy the design file, restore the bytes of the `Review:` line that Document wrote to their pending form in the copy, and require the copy's SHA-256 to equal the SHA-256 of the last reviewed frozen copy. A mismatch ends as not run. Write `passed` only after this check. No other line may change after the last review. The design is shown in chat, and the worker contract written, only after the final `Review:` line.

### Endings

| Ending | Attended run |
|---|---|
| passed | reports the pass |
| escalated | lists the open findings; the person decides |
| not run | says the design has not passed review, and why |
| nested blocked | shows that question |

A run that did not pass ends its message with: do not start the next step. An attended run lists the follow-up candidates and asks at most one follow-up question: whether to open an issue for them. An unattended run only records them.

The end message names the release value, the models really used when they differ from the panel, every unusable report, every reference still unconfirmed, use of the fallback without the `superclaude` command, and the review folder path.
""".strip()


def _rules(text: str) -> tuple[str, str]:
    """The last two flow steps and the whole Review phase section."""
    flow = _section(text, "## Behavioral Flow")
    steps = re.findall(r"^\d+\. .+$", flow, re.MULTILINE)
    return "\n".join(steps[-2:]), _section(text, "## Review phase").strip()


def test_design_states_every_rule():
    assert _rules(TEXT) == (FLOW_STEPS, REVIEW_PHASE)


def test_removing_any_word_of_a_rule_is_noticed():
    for rules in (FLOW_STEPS, REVIEW_PHASE):
        start = TEXT.index(rules)
        for word in re.finditer(r"\S+", rules):
            cut = TEXT[: start + word.start()] + TEXT[start + word.end() :]
            assert _rules(cut) != (FLOW_STEPS, REVIEW_PHASE), word


# The lines outside the Review phase that the phase changes, by their section.
OUTSIDE_RULES = {
    "usage": (
        "## Usage",
        "An attended run without `--output` keeps the design in a new temporary folder and prints its path.",
    ),
    "tool-bash": (
        "## Tool Coordination",
        "- **Bash**: External design tool integration when needed, and `superclaude review` for the Review phase",
    ),
    "tool-agent": (
        "## Tool Coordination",
        "- **Agent**: The fresh reviewers of the Review phase",
    ),
    "writes": (
        "## Code-graph grounding",
        "the run reads code and writes only the design document and the review files.",
    ),
    "boundaries": (
        "## Boundaries",
        "- Review the design with independent reviewers before reporting it done",
    ),
}


@pytest.mark.parametrize("name", OUTSIDE_RULES)
def test_design_states_the_rule_outside_the_phase(name):
    heading, rule = OUTSIDE_RULES[name]
    assert rule in _section(TEXT, heading)
    assert rule not in _section(TEXT.replace(rule, ""), heading)


def _states_no_own_limit(text: str) -> bool:
    return not any(
        t in text for t in ("fix cycles (", "review: N of", "src/superclaude")
    )


def test_no_limit_number_and_no_source_path():
    assert _states_no_own_limit(TEXT)
    for forbidden in ("fix cycles (", "review: N of", "src/superclaude/"):
        assert not _states_no_own_limit(TEXT + forbidden), forbidden


def _unaccepted_review_calls(text: str) -> list[str]:
    """Each `superclaude review` command line whose words or options click refuses."""
    bad = []
    for call in re.findall(r"^superclaude review (.+)$", text, re.MULTILINE):
        words = call.split(" -", 1)[0].split()
        shown = CliRunner().invoke(review_group, [*words, "--help"])
        declared = set(re.findall(r"^  (--[a-z][a-z-]*)", shown.output, re.MULTILINE))
        written = set(re.findall(r"(?<!\S)--[a-z][a-z-]*", call))
        if shown.exit_code != 0 or not written <= declared:
            bad.append(call)
    return bad


def test_every_review_call_is_accepted_by_the_cli():
    calls = re.findall(r"^superclaude review (.+)$", TEXT, re.MULTILINE)
    assert len(calls) == 3
    assert _unaccepted_review_calls(TEXT) == []
    assert _unaccepted_review_calls(TEXT.replace("--fixmap ", "--fixmapx "))
    assert _unaccepted_review_calls(TEXT.replace("--run-id ", "--run "))
    assert _unaccepted_review_calls(
        TEXT.replace("ledger revise --", "ledger revize --")
    )


def _design_reviewers(monkeypatch, tmp_path, env, *extra) -> dict:
    """What the resolve line of `design.md` prints on a machine with ``env``."""
    for name in (
        "SUPERCLAUDE_REVIEW_ENV",
        "SUPERCLAUDE_REVIEW_TIERS",
        "SUPERCLAUDE_REVIEW_PANEL",
        "T3Model01",
    ):
        monkeypatch.delenv(name, raising=False)
    for name, value in env.items():
        monkeypatch.setenv(name, value)
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.chdir(tmp_path)
    line = re.search(r"^superclaude review (panel resolve .+)$", TEXT, re.MULTILINE)
    words = (
        line[1].replace("<review folder name>", "review-1").replace("<kind>", "first")
    )
    result = CliRunner().invoke(review_group, [*words.split(), *extra])
    assert result.exit_code == 0, result.output
    return json.loads(result.output)


@pytest.mark.parametrize(
    "env", [{}, {"SUPERCLAUDE_REVIEW_ENV": "anthropic-only", "T3Model01": "x"}]
)
def test_without_the_gateway_design_gets_claude_reviewers(monkeypatch, tmp_path, env):
    out = _design_reviewers(monkeypatch, tmp_path, env)
    assert out["environment"] == "anthropic-only"
    assert out["reviewers"]
    assert all(r["model"].startswith("claude-") for r in out["reviewers"])


@pytest.mark.parametrize(
    "env", [{"T3Model01": "x"}, {"SUPERCLAUDE_REVIEW_ENV": "gateway"}]
)
def test_with_the_gateway_design_keeps_the_gateway_reviewers(
    monkeypatch, tmp_path, env
):
    assert _design_reviewers(monkeypatch, tmp_path, env)["environment"] == "gateway"


def test_a_named_environment_wins_for_design(monkeypatch, tmp_path):
    out = _design_reviewers(monkeypatch, tmp_path, {}, "--env", "gateway")
    assert out["environment"] == "gateway"


def test_design_says_how_a_claude_model_is_started():
    assert (
        "A Claude model in the list is started on its family's short name "
        "(`opus`, `sonnet`, `haiku` or `fable`)."
    ) in _section(TEXT, "### Script calls")


# Unattended status of each ending, as the Contract bullet words it.
ENDING_PATTERNS = {
    "passed": r"Only a passed review is `(\w+)`",
    "escalated": r"escalated ends `(\w+)`",
    "not run": r"a review that did not run ends `(\w+)`",
    "nested blocked": r"a nested `blocked` ends `(\w+)`",
}
ENDING_STATUSES = {
    "passed": "succeeded",
    "escalated": "blocked",
    "not run": "failed",
    "nested blocked": "blocked",
}


def _ending_statuses(text: str) -> dict[str, str | None]:
    section = _section(text, "## Unattended mode")
    found = {name: re.search(rx, section) for name, rx in ENDING_PATTERNS.items()}
    return {name: match.group(1) if match else None for name, match in found.items()}


def _swap_statuses(text: str, first: str, second: str) -> str:
    spans = [re.search(ENDING_PATTERNS[name], text).span(1) for name in (first, second)]
    (a, b), (c, d) = sorted(spans)
    return text[:a] + text[c:d] + text[b:c] + text[a:b] + text[d:]


def test_each_ending_has_its_unattended_status():
    assert _ending_statuses(TEXT) == ENDING_STATUSES


@pytest.mark.parametrize(
    ("first", "second"),
    [
        (a, b)
        for a, b in itertools.combinations(ENDING_STATUSES, 2)
        if ENDING_STATUSES[a] != ENDING_STATUSES[b]
    ],
)
def test_swapping_two_ending_statuses_is_noticed(first, second):
    swapped = _swap_statuses(TEXT, first, second)
    assert _ending_statuses(swapped) != ENDING_STATUSES
