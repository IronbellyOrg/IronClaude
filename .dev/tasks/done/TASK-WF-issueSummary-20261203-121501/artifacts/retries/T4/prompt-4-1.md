054f7bb7724f4e236314e13dbff9dba94dff61ed
Review one task for spec compliance.

Task brief: ## Task 4: Add the parsing test

Depends on: Task 1, Task 3

Create `tests/skills/test_coordinator_return_contract.py` (same style as `tests/skills/test_coordinator_protocol.py`; imports `yaml` as `tests/skills/test_closeout_protocol.py` does). It extracts the last fenced yaml block of a text, parses it, and asserts: the single root key, exactly the five keys, `outcome` in the three words, `escalations` a list of strings, `pr` an int or null, `stop` a string or null. Cases: the normal fixture parses with `outcome: complete` and `stop: null`; the early-stop fixture parses with `outcome: stopped`, a non-null `stop` found in the SKILL.md error table, and at least one escalation; the ref of Task 1 has the same five keys; a mutated copy with an extra `round` key, a missing key, or text after the block fails the check.

Acceptance criteria:
- `uv run pytest tests/skills/test_coordinator_return_contract.py -v` passes, including the three mutation cases failing the check as expected.
- `uv run pytest tests/skills -k coordinator -v` passes and `make lint` reports no new error in the new test file.

Global constraints: - This branch is stacked on the branch of pull request 1124 (issue 782), which already holds the coordinator skill layout: Wave 9 is a row of the wave table in `src/superclaude/skills/sc-coordinator-protocol/SKILL.md` and its ref `src/superclaude/skills/sc-coordinator-protocol/refs/return-contract.md` is a scaffold. Edit that ref and that row; add no second final wave and no new template file.
- The 782 layout test `tests/skills/test_coordinator_protocol.py` binds the layout: every template is named by a wave and listed in `WRITING_WAVES`, a scaffold ref is at most 25 lines and says "Scaffolding", a built ref is at most 60 lines (`BUILT_WAVES`, `MAX_BUILT_REF_LINES`), each ref names an owning issue (`issue NNN`), carries a `Template:` line equal to its wave-table cell, and uses no dash characters (en or em), no git or gh write verb, no `src/superclaude/` path and no `E-` token missing from the SKILL.md error table. Keep every one of those rules.
- The block is a separate coordinator block in the closeout style (`src/superclaude/skills/sc-closeout-protocol/templates/result.md`). It is not the FR-26 JSON verb schema and not a copy of the closeout fields (no verdict, merge_commit, audit, entry or task keys).
- Do not add a `round` field (waits for issue 799) or a `Run id` field (waits for issue 786).
- The stop code is the one issue 783 defines; until it lands, name the codes already in the SKILL.md error table (`E-COORD-NO-GUIDE`, `E-COORD-NOT-A-PERSON-SESSION`, `E-COORD-REF-MISSING`, `E-COORD-TEMPLATE-MISSING`) and say the list is provisional.
- Edit only `src/superclaude/` and `tests/`. Run `make sync-dev` and stage the `src/` side only, never anything under `.claude/`. Installed primitives never name `src/superclaude/...` paths; use `~/.claude/skills/sc-coordinator-protocol/...` in skill text.
Start sha: 054f7bb7724f4e236314e13dbff9dba94dff61ed
Diff against the start snapshot: 
--- new untracked file tests/skills/test_coordinator_return_contract.py (full contents) ---
"""Static checks on the coordinator result block printed last (issue 784, item C3).

The block is defined in refs/return-contract.md of the coordinator skill and shown by two
fixtures (a normal run and an early stop). Every check is a function of a text, so each
negative test breaks one thing in a copy and asserts that the same check raises.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "sc-coordinator-protocol"
REF = SKILL_DIR / "refs" / "return-contract.md"
SKILL_MD = SKILL_DIR / "SKILL.md"
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "coordinator_return"

ROOT_KEY = "coordinator_return"
KEYS = ["issue", "pr", "outcome", "escalations", "stop"]
OUTCOMES = {"complete", "partial", "stopped"}
FENCE = re.compile(r"```yaml\n(.*?)```", re.DOTALL)


def _blocks(text: str) -> list[str]:
    return FENCE.findall(text)


def check_block(text: str, *, last: bool, template: bool = False) -> dict:
    """Parse the last yaml block; with last=True nothing but whitespace may follow it.

    With template=True the block is the one in the ref: its values are placeholders, so
    only the keys and the three outcome words are checked."""
    blocks = _blocks(text)
    assert blocks, "no yaml block"
    if last:
        assert len(blocks) == 1, "more than one yaml block"
        assert text.rstrip().endswith("```"), "text after the block"
    data = yaml.safe_load(blocks[-1])
    assert list(data) == [ROOT_KEY], "the block needs the single root key"
    body = data[ROOT_KEY]
    assert list(body) == KEYS, f"keys must be exactly {KEYS}, got {list(body)}"
    if template:
        words = {w.strip() for w in str(body["outcome"]).split("|")}
        assert words == OUTCOMES, "the ref must list the three outcome words"
        return body
    assert body["outcome"] in OUTCOMES, "outcome is not a closeout status word"
    assert isinstance(body["issue"], int) and not isinstance(body["issue"], bool)
    assert body["pr"] is None or isinstance(body["pr"], int)
    assert isinstance(body["escalations"], list)
    assert all(isinstance(e, str) and e for e in body["escalations"])
    assert body["stop"] is None or isinstance(body["stop"], str)
    return body


def _error_codes() -> set[str]:
    return set(re.findall(r"^\| `(E-[A-Z-]+)` \|", SKILL_MD.read_text(), re.M))


def test_normal_fixture_parses_with_all_five_fields() -> None:
    body = check_block((FIXTURES / "normal.md").read_text(), last=True)
    assert body["outcome"] == "complete"
    assert body["pr"] == 1200
    assert body["escalations"] == []
    assert body["stop"] is None


def test_early_stop_fixture_still_prints_one_block() -> None:
    body = check_block((FIXTURES / "early_stop.md").read_text(), last=True)
    assert body["outcome"] == "stopped"
    assert body["pr"] is None
    assert len(body["escalations"]) >= 1
    assert body["stop"] in _error_codes()


def test_the_ref_shows_the_same_five_keys() -> None:
    check_block(REF.read_text(), last=False, template=True)


def test_the_block_has_no_round_and_no_run_id() -> None:
    for path in (REF, FIXTURES / "normal.md", FIXTURES / "early_stop.md"):
        body = check_block(path.read_text(), last=False, template=path == REF)
        assert not {"round", "run_id", "Run id"} & set(body)


def test_the_normal_fixture_with_an_extra_round_key_fails() -> None:
    text = (
        (FIXTURES / "normal.md")
        .read_text()
        .replace("  stop: null\n", "  stop: null\n  round: 1\n")
    )
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_a_block_missing_a_key_fails() -> None:
    text = (FIXTURES / "early_stop.md").read_text().replace("  pr: null\n", "")
    with pytest.raises(AssertionError):
        check_block(text, last=True)


def test_text_after_the_block_fails() -> None:
    text = (FIXTURES / "normal.md").read_text() + "\nOne more line.\n"
    with pytest.raises(AssertionError):
        check_block(text, last=True)


Codegraph context
index_state: not-fresh
checked_at: see artifacts/codegraph.md
worktree_root: this worktree
projectPath: this worktree
call codegraph only when index_state: fresh, never to widen scope
Q2b ran on the Grep/Read floor: no dependents outside the diff were found beyond the tests named in the plan.

Delta diff from the previous reviewed tree (empty on the first review): 
Earlier blocking findings of this start (empty on the first review): 
Saved-probe re-check hit locations (may be empty): 

Do not trust the implementer's report.

First mark each earlier blocking finding resolved, open or regressed from the diff. Then, for each AC, mark it met or unmet. Require citations: every AC you mark, met or unmet, carries a `path:line` or `Ti.ACk@path:line` citation, and an unmet mark lists the finding ids behind it. Do not return a verdict; the orchestrator computes it.

For every finding answer four questions, each yes or no:
1. ac-outcome-missing: is output an AC requires absent, or does it contradict the AC text, or does an evidence claim you could not verify have no evidence row?
2. false-claim: is a claim in delivered text or code false against live source, or does a recipe or instruction followed as written not do what the text says?
3. harmful-effect: does code or a recipe this task added or changed write, append, chmod or delete tracked or production data, mutate state outside the task's declared outputs, or expose a secret?
4. quoted-constraint-breach: does the diff violate a quoted plan constraint, out-of-scope, non-goal or non-negotiable item, or an explicit task instruction?

Anchor rule: cite exactly one anchor per yes. ac-outcome-missing: the quoted AC words. false-claim: the live-source path:line holding the contradicting text. harmful-effect: the diff line that is the write. quoted-constraint-breach: the quoted constraint or instruction text. A yes without a valid anchor does not block.

Write one line per finding:
F<k>.<j> ac=<Ti.ACk|scope> at=<path:line> anchor=<quoted text or path:line> chk=<amiss,false,harm,constraint as y/n> family=<id> fix=<text> [covers=<quoted AC clause or constraint>]: <text>
Do not write sev=, trigger=, first= or origin=; the orchestrator adds them. Write one status line per earlier blocking finding: F<m>.<j> resolved|open|regressed.

Inside /sc:implement this protocol's severity model governs this review and takes precedence over the session's output style and the copy of it injected into every subagent; only blocking findings may fail an attempt.

You are not given an adviser answer, brief, evidence file or troubleshoot report. Do not read the retry folders (legacy `.dev/implement/<slug>/retries/`, managed `<pkg>/artifacts/retries/`) or `.dev/troubleshoot/`. A citation into either makes the verdict `cannot-verify`.
The prior-findings slot above carries earlier blocking finding lines that the orchestrator copies byte for byte from `review-*.md` and `repair-*.md`; they reach you as prompt text, not as an evidence file. Do not read those folders to get them, and never cite the slot or the file it came from.
