5b6e499c4cadebff73617430c7951d2b2bf7a2b5
family: exec-key-binding
defect form: a branch of `_check_move` that returns before the `execution.*` keys are checked against `_EXEC_WITH`
command: grep -n "_EXEC_WITH\|settle-not-allowed" src/superclaude/cli/issue_pipeline/handoff.py
before:
431:_EXEC_WITH = {
447:SET_KEYS = frozenset((*_PLAIN_SETS, *_EXEC_WITH))
456:        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
459:        _need(doc["outcome"] != "ready", "settle-not-allowed")
465:        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")
coupled sites: the same-state branch (line 456) and the forward branch (line 465) already check; the settle branch (458-460) is the only branch without the check.
after:
456:        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
459:        _need(doc["outcome"] != "ready", "settle-not-allowed")
460:        _need(not (set(sets) & set(_EXEC_WITH)), "execution-key-misplaced")
465:        _need(_EXEC_WITH.get(key, to_state) == to_state, "execution-key-misplaced")
