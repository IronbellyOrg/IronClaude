# Refactoring Plan

Base: variant-2-original (fixture plus guard test). Non-base: variant-1-original (fixture only). Review: auto-approved (not interactive).

## Planned Changes

### Change 1: make the guard test tolerant of a module without a file path

- Source: debate Round 1, Variant 1 advocate on C-002; base weakness.
- Target: base, section "Proposed change", item 2 (the guard test code).
- Change: read the path with `getattr(leaked, "__file__", None)` and compare only when it is set, so the test fails with an assertion (not an AttributeError or TypeError) when a module with no path sits under the name. Final code:

```python
def test_no_runner_test_leaves_a_copy_of_models_behind():
    """Issue 1903: a leaked temporary models module breaks the session tool tests."""
    leaked = sys.modules.get("models")
    path = getattr(leaked, "__file__", None)
    assert leaked is None or (
        path is not None
        and Path(path).resolve() == ROOT / "src/superclaude/skills/ccsession-tag/models.py"
    )
```

- Risk: Low.

### Change 2: soften "It cannot fail falsely"

- Source: debate Round 1 (C-002), base weakness.
- Target: base, section "Risks", first bullet.
- Change: replace the sentence with: "It passes when no module is registered under the name and when the repository's own file is; it fails for any other entry."
- Risk: Low.

### Change 3: state the guard's run-order limit

- Source: Variant 1 advocate (C-002, unresolved).
- Target: base, section "Risks", first bullet.
- Change: add: "The guard only proves something when it runs as the last test of its file, in the same process as the planting tests. Run alone, with a reordering plugin or on another worker, it passes without proving anything."
- Risk: Low.

### Change 4: carry over the unprotected-new-file risk

- Source: variant-1-original, section "Risks", first bullet.
- Target: base, section "Risks", as a new bullet.
- Change: add: "A new runner test file that forgets to import the fixture is not protected by either the fixture or the guard."
- Risk: Low.

### Change 5: save the remove-the-restore check as a log

- Source: debate Round 1 (X-001), base weakness.
- Target: base, section "Test plan".
- Change: the step "With the restore lines removed again, the guard test fails when the file runs whole" names the log file it must be saved to: `guard-fails-without-restore.log` in the troubleshoot output folder.
- Risk: Low.

## Changes Not Being Made

- Dropping the guard test (Variant 1's position on S-001): rejected. The guard is the only thing in either variant that fails when the leak returns (rubric RISK-5), and it costs one short test.
- Moving the "Documented constraints to honor" section earlier (pass 2 on STR-1): rejected. The section order is the troubleshoot fix-proposal template.
- Any edit of the frozen runner, the proxy or the two session test files: out of scope in both variants.

## Unresolved After Debate

- S-001: whether a guard test belongs in this change.
- C-002: how much the guard proves outside a whole-file, same-process run.

Both are answered by the base choice plus Changes 2 and 3, and are reported as unresolved in the return contract.
