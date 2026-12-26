# Reviewer brief: reviewer-1 (analyzer)

You are a read-only reviewer of a repair PLAN before it is executed (pre-execution review). Nothing has been
implemented yet. Review the plan against its source document and against the real code, as an independent
reader who did not write it. Look for concrete defects: a task that cannot be carried out as written, an
acceptance check that cannot pass or proves nothing, a source requirement no task covers, a contradiction
between plan and source or between plan and code, a wrong file, symbol or line, a safety or data-loss risk.
A result with no finding is valid: then say what you checked. Do not invent a finding.

Grade each finding by what changes if the flawed text is corrected: blocking only when a decision, required
behaviour, acceptance check or quoted number the plan rests on would change, when a required part is missing in
substance, or when following the text would lose data or break a safety boundary. A real weakness nothing rests
on is MAJOR with blocking false. Wording, format, a wrong line number on a true statement is MINOR.

Plan under review (cite it with role plan): .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/TASK-WF-remediationSourc-20261225-231821.md
Source document (cite it with role spec): .dev/tasks/to-do/TASK-WF-remediationSourc-20261225-231821/source.md
You may Read and Grep these and the repository files named in them. Change nothing and run nothing.

Your lens (analyzer): does the repair mechanism in the plan work against the real code, and does each task's check prove what it claims? Trace the fixture, the guard test and the order tests run in.

Return one review card as text: a short "What I checked" list, your findings in prose with file and line
evidence, then the findings block described below. A card with no finding still ends with the heading and an
empty findings-v2 block.

## T1 card excerpt

### Grounding checks made

- The fixture to change is at tests/skills/test_issue_research_runner.py:35-38 and has the four lines the plan says stay unchanged.
- `sys` is imported at tests/skills/test_issue_research_runner.py:13, `Path` at line 15 and `ROOT` is defined at line 20, as Tasks 2 and 3 state.
- The last test of the file starts at tests/skills/test_issue_research_runner.py:1717 and the file ends at line 1746, as Task 3 states.
- tests/skills/test_issue_research_jev.py:24 imports `default_config_dir` by name, as Task 2 states.
- tests/unit/test_ccsession_tag.py:35 and tests/unit/test_ccsession_tiers.py:36 import `models` by bare name at module level. When pytest collects them, the real module is registered before any runner test runs, so in the short selection and the three-file selection the fixture's saved value is the real module and the guard's path comparison holds.

### Observations (candidate findings)

- O1. Task 4 removes the restore lines "from `before = sys.modules.get("models")` to the end of the fixture" (plan line 77). That removes the `yield` too, which is fine for a fixture (it becomes a plain function fixture), and the put-back is checked by two equal sha256 values. No defect seen.
- O2. Task 3's guard check depends on the runner file running before the two session tool files in the three-file selection; pytest keeps command-line order, and the command lists the runner file first (plan line 27). No defect seen.
- O3. [INFERRED] In Task 4's run of the runner file alone, the saved value is None for every test, so the fixture pops the entry; with the restore removed the leaked temporary copy stays and the guard fails. This is the behaviour the task expects; it is not yet observed.
- O4. The plan saves Task 4's failing log outside the package, under .dev/troubleshoot/ (plan line 77), because the spec names that path (source.md:80). Consistent with the spec.
- O5. The spec's section on the search for other leaking test files (source.md:17-24) lists six shared names as follow-up candidates and out of scope; the plan correctly has no task for them.

### Risks

- The guard proves something only when it runs last in its file in the same process as the leaking tests (source.md:87). The plan runs it that way in Tasks 3 and 4.
- The full suite is not run inside the plan; a failure there (for example the tenth test, source.md:89) is found only after the plan.

End your card with the exact heading line "## Findings block" (not "## Findings"), then one fenced findings-v2 block (the code fence's label is exactly "findings-v2", never "json"): JSON lines, one object per line, never a table. Fields: id (F1, F2, ...), severity (CRITICAL, MAJOR or MINOR), blocking (true or false; a MINOR finding is never blocking), category (one of contradiction, data-loss, missing-requirement, other, safety, unpassable-check), lens "reflect-pre", claim (one line, at most 300 characters), refs (requirement ids, may be empty) and citations (1 to 8 objects, each with role plan or spec, a repo-relative path, line_start, line_end and an optional quote). Example line: {"id":"F1","severity":"MAJOR","blocking":false,"category":"contradiction","lens":"reflect-pre","claim":"Task 3 says X but task 5 says Y.","refs":["R-1"],"citations":[{"role":"plan","path":"plan.md","line_start":10,"line_end":12}]}. After the block add a reviewer_model_self_report line stating the model you are running as in one line.

## Grounding hunks

codegraph run state: index_state=fresh checked_at=2026-12-25T23:11:44Z worktree_root=/home/coder/workspaces/worktrees/IronClaude/issue-1903 projectPath=/home/coder/workspaces/worktrees/IronClaude/issue-1903

### tests/skills/test_issue_research_runner.py:10-38

```python
import re
import shutil
import subprocess
import sys
import tarfile
from pathlib import Path
from types import SimpleNamespace

import pytest

ROOT = Path(__file__).resolve().parents[2]
RESEARCH = ROOT / ".dev/issues/1104/research"


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


runner = _load("issue1104_run", RESEARCH / "run.py")


@pytest.fixture(autouse=True)
def default_config_dir(monkeypatch):
    """The runner reads the fake home unless a test moves the settings itself."""
    monkeypatch.delenv("CLAUDE_CONFIG_DIR", raising=False)
```

### tests/skills/test_issue_research_runner.py:1717-1746

```python
def test_finishing_counts_what_the_arms_wrote(scored_run, monkeypatch):
    finish = _load("issue1104_finish", RESEARCH / "finish.py")
    monkeypatch.setattr(finish, "MISSED", "p21-11")  # the fixture's own Jev miss
    fid = runner.read_json(runner.freeze_path(scored_run))["id"]
    records = scored_run.data / "records" / fid
    path = records / "jev/holdout/p21-11.json"
    saved = runner.read_json(path)
    saved["attempts"][-1]["rulings"]["12"] = "Overlap"  # one only Jev calls so
    runner.write_json(path, saved)
    out = finish.figures(scored_run, records)
    assert out["shortlist"]["holdout"] == {
        "today": 2,
        "jev_list": 1,
        "word_list": 2,
        "jev_ruled": 1,
        "word_ruled": 2,
        "only_jev": 1,
        "outside_jev_list": [
            {"pair": "p21-11", "issue": 11, "filler": False, "jev_highest": 0.29}
        ],
    }
    assert out["today_run_twice"] == {"both": 4, "only_s0": 0, "only_s1k": 0}
    assert out["jev"]["missed_pair"]["score"] == 0.29
    assert out["jev"]["pair_runs_with_a_shorter_list_than_today"] == 5
    assert out["jev"]["word_filter_then_jev_targets_kept"] == {
        "s0": [1, 2],
        "holdout": [0, 1],
        "s1k": [1, 2],
        "s10k": [1, 2],
    }
```

### tests/skills/test_issue_research_jev.py:19-25

```python
from tests.skills.test_issue_research_runner import (
    KEY,
    RESEARCH,
    USAGE,
    ctx,  # noqa: F401
    default_config_dir,  # noqa: F401
    fake,  # noqa: F401
```

### .dev/issues/1104/research/run.py:82-89

```python
def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(path.stem.replace("-", "_"), path)
    if spec is None or spec.loader is None:
        raise Stop(f"cannot load {path.name}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module  # dataclasses look their module up by name
    spec.loader.exec_module(module)
    return module
```

### tests/unit/test_ccsession_tiers.py:30-36

```python

import pytest

REPO_ROOT = Path(__file__).resolve().parents[2]
SKILL_DIR = REPO_ROOT / "src" / "superclaude" / "skills" / "ccsession-tag"
sys.path.insert(0, str(SKILL_DIR))
import models  # noqa: E402
```

## Coverage slice

| Requirement | Quote (start) | Citation | Matched item | Method |
|---|---|---|---|---|
| INF-003 | First edit: the always-on fixture at lines 35-38 becomes the following | source.md:30 | Task 2 | containment |
| INF-004 | Second edit: one new test appended at the very end of the same file, a | source.md:46 | Task 3 | containment |
| INF-005 | The fixture keeps its name because tests/skills/test_issue_research_je | source.md:59 | Task 2 | containment |
| INF-015 | The three-file selection exits 0 with 0 failed, including the new guar | source.md:77 | Task 3 | containment |
| INF-016 | The second file that imports the fixture still passes: uv run pytest - | source.md:78 | Task 3 | containment |
| INF-018 | The guard is shown to detect the leak: with the added restore lines of | source.md:80 | Task 4 | containment |
| INF-019 | uv run ruff check tests/skills/test_issue_research_runner.py reports n | source.md:81 | Task 2 | containment |
| INF-020 | The change is limited to the files listed under Files (git status show | source.md:82 | Task 3 | containment |
| INF-021 | No new lint error is introduced (the ruff check above is the check; th | source.md:83 | Task 3 | containment |
