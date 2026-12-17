## T1 card excerpt

Persona: analyzer (root cause and deviation lens). Excerpt of `.dev/reflect/pre-designSpec-20261204055824/t1-card.md`, verbatim.

### Grounding checks done by the orchestrator (all re-Read in this run)

- `_read_prompts` is defined at `src/superclaude/cli/issue_watch/cycle.py:1993` and called only by `_remember_prompt` (`cycle.py:2008`) and `status_report` (`cycle.py:2128`); no test names it. Task 1 is accurate.
- `prompt_allowed` and the two closed prompt patterns are at `src/superclaude/cli/issue_watch/launch.py:33-52`; `normalize_level`, `_STAGE_LINE`, `_LEVEL_LINE` and `MAX_BYTES` exist in `src/superclaude/cli/issue_pipeline/stage_steps.py`. Tasks 2 and 3 name real symbols.
- `format_utc` is in `src/superclaude/cli/issue_watch/predicates.py:53` (Task 4 names it correctly).
- The Wake order bullet appears in `src/superclaude/core/WORKER-CONTRACT.md` (Issue pipeline duties) and word for word in `docs/designs/issue-watcher-status-pipelines.md:197`; `tests/skills/test_worker_contract.py` has a parity test between the two. The plan's Task 7 edits both and names the parity test.
- The sweep attribution sits in three places the spec names (contract Completion and Stage progress bullets, status-pipelines design line 91) and one the spec missed: `docs/designs/issue-closeout-coordinator-route.md:34`. Task 8 covers the fourth place.
- The `tests/issue_watch/test_security_invariants.py` write-sign scan and `test_membership_single_path.py` scan both read every module of `issue_pipeline`, so the new `discover.py` is scanned; Constraints and Tasks 4 and 5 name this.

### Findings

- F1 (Medium): Task 3 says `declared` should "choose a line the same way `check_next_steps` does". `check_next_steps` (`stage_steps.py:109-114`) does not choose a line: it refuses unless exactly one `Stage:` and exactly one `Level:` line exist. The plan therefore leaves open what `declared` returns for a text with two Stage or two Level lines. An implementer who takes the first match would let `level-conflict` logic trust a file the existing checker refuses.
- F2 (Note): Task 5 adds the seventh report word `worktree-too-large` but gives its row shape in the Constraints only; Task 6's CLI test list does not include a `worktree-too-large` case.
- F3 (Note): Source section 7 item 5 says the verb prints no `approved` word; no task acceptance pins that.
- F4 (Note): the live run of source section 10 is intentionally not a task (needs an owner-named test issue and grants); Constraints say so. Task 9 only prepares the record.

Paths to audit: spec `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/source.md`; plan `.dev/tasks/to-do/TASK-WF-designSpec-20261204-055333/TASK-WF-designSpec-20261204-055333.md` (both under `/home/coder/workspaces/worktrees/IronClaude/issue-770`).

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-04T06:00:58Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-770 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-770

### src/superclaude/cli/issue_watch/cycle.py:1985-2009

```python
PROMPTS_FILE = "launch-prompts.json"
"""The claim prompt of each launch, so ``status`` can print a retry command.

The dispatch store is a closed schema and keeps neither the Status nor the
Pipeline that chose the prompt (R23), so the prompt is kept beside it.
"""


def _read_prompts(state_dir: Path) -> dict[str, str]:
    """The kept prompts; an unreadable or malformed file reads as none."""
    try:
        data = json.loads((state_dir / PROMPTS_FILE).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    if not isinstance(data, dict):
        return {}
    return {k: v for k, v in data.items() if isinstance(k, str) and isinstance(v, str)}


def _remember_prompt(state_dir: Path, n: int, prompt: str) -> None:
    """Keep ``prompt`` for issue ``n`` (mode 0600, atomic). Best effort: a failure
    only means ``status`` prints no retry command for this launch."""
    try:
        data = _read_prompts(state_dir)
        data[str(n)] = prompt
```

### src/superclaude/cli/issue_watch/launch.py:33-52

```python
PROMPT_PATTERN = re.compile(
    r"^/sc:issue --claim [1-9][0-9]{0,8}"
    r" --pipeline (?:none|worktree|full(?: --submit)?)"
    r" --stage (?:research|spec|plan|implement|debug)$"
)
"""Every prompt with a stage that ``build_claim_prompt`` can return."""

NO_STAGE_PROMPT_PATTERN = re.compile(
    r"^/sc:issue --claim [1-9][0-9]{0,8}"
    r" --pipeline (?:worktree|full(?: --submit)?)$"
)
"""The one prompt without ``--stage``: a Ready claim (issue 1057). It has no ``none``
alternative: a Ready claim at Pipeline None never starts, so that prompt cannot exist."""


def prompt_allowed(prompt: object) -> bool:
    """Return True when ``prompt`` is a string either closed prompt pattern matches whole."""
    return isinstance(prompt, str) and bool(
        PROMPT_PATTERN.fullmatch(prompt) or NO_STAGE_PROMPT_PATTERN.fullmatch(prompt)
    )
```

### src/superclaude/cli/issue_pipeline/stage_steps.py:106-114

```python
def check_next_steps(text: str, stage: str, level: str) -> str | None:
    """Return ``None`` when ``text`` is a valid ``next-steps.md`` for STAGE and LEVEL, else one reason."""
    level = normalize_level(level)
    stages = _STAGE_LINE.findall(text)
    if len(stages) != 1 or stages[0] != stage or stage not in STAGES:
        return STAGE_MISMATCH
    levels = _LEVEL_LINE.findall(text)
    if len(levels) != 1 or normalize_level(levels[0]) != level or level not in LEVELS:
        return LEVEL_MISMATCH
```

### src/superclaude/cli/issue_pipeline/approval_record.py:206-214

```python
def _read_row(
    path: Path, kind: str, issue: int, stage: str, plan_hash: str | None = None
) -> dict[str, Any] | None:
    """Read one row; a row that is not exactly the expected shape is ``row-invalid``."""
    try:
        st = os.lstat(path)
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(st.st_mode):
```

### tests/skills/test_worker_contract.py:4853-4871

```python
_WO_STEPS = (
    "(1) read `claim-status`",
    "(2) Leftover files",
    "(3) Stage progress",
    "(4) Continuations",
)
_WO_STEP2_NO_SEND = "Step 2 needs no send, no idle probe and no approval, and it runs before steps 3 and 4."
_WO_ONCE = "once per move"
_WO_CLOSING = (
    "A busy probe, a failed probe, a failed send or a wake with nothing to send ends at "
    "step 4 and leaves the renames of step 2 done, so a leftover file never causes an advance."
)
_WO_LOAD_BEARING = [_WO_STEP2_NO_SEND, _WO_ONCE, _WO_CLOSING]
_WO_CLAIM_STOP = (
    "When that read shows that an issue with a live worker is closed, assigned to someone "
    "other than the own login, or edited since approval, tell the person once, noting it in "
    "the run note, and run no step 3 or 4 for that issue until a later read shows none of "
    "the three."
)
```

### tests/skills/test_worker_contract.py:4949-4951

```python
def test_the_wake_order_text_is_the_same_in_the_duties_and_the_design_note():
    wake = _bullet("- **Wake order.**")
    assert wake.removeprefix("- **Wake order.** ") in _DESIGN.read_text()
```

## Coverage slice

| Requirement / Task | Card ID | Status | Grounding |
|--------------------|---------|--------|-----------|
| INF-001 rename `_read_prompts` to `read_prompts` | Task 1 | covered (1.00) | source.md:57 |
| INF-002 `parse_prompt` splits the validated string | Task 2 | covered (0.71) | source.md:58 |
| INF-003 `declared` reads Stage and Level lines | Task 3 | covered (1.00) | source.md:59 |
| INF-005 `pending-list` registered in cli.py | Task 6 | covered (0.67) | source.md:34 |
| INF-014 approvals dir and worktrees root must be real directories | Task 5 | covered (0.86) | source.md:108 |
| INF-015 only `claimed` entries | Task 4 | covered (1.00) | source.md:109 |
| INF-016 level and stage resolution order | Task 4 | covered (0.89) | source.md:110 |
| INF-017 `row-invalid` never read as absent | Task 4 | covered (0.80) | source.md:115 |
| INF-018 500-name bound | Task 5 | covered (0.83) | source.md:116 |
| INF-021 symlink and outside-root files never listed | Task 5 | covered (1.00) | source.md:132 |
| INF-022 no file bodies or issue text | Task 5 | covered (0.80) | source.md:133 |
| INF-023 unclaimed issue numbers ignored | Task 5 | covered (0.67) | source.md:134 |
| INF-024 wake step 0 in the contract | Task 7 | covered (1.00) | source.md:142 |
| INF-025 Completion sentence replaced | Task 8 | covered (1.00) | source.md:144 |
| INF-026 status-pipelines design line 91 | Task 8 | covered (0.90) | source.md:147 |
| INF-028 `wake.md` no change | Task 7 | UNMAPPED by the lexical rule (0.58); covered by Task 8's last sentence | source.md:149 |
| INF-034 `report` row told to the owner | Task 7 | covered (1.00) | source.md:143 |
| INF-035 WC-16 and WC-19 untouched | Task 7 | covered (0.63) | source.md:146 |
| INF-036 read-only property (no write, lock, rename, subprocess, network) | Task 4 | UNMAPPED by the lexical rule (0.50); covered by Task 4 and 5 acceptance | source.md:131 |
