3103ad59d287e9c1649380148a196a1742355dc2

## family: orca-reply-recursion

defect form: delivered text says `_find_orca` does not raise on a malformed reply, while a very deeply nested reply makes `json.loads` raise `RecursionError`, which the `except` of `_find_orca` does not catch.

command: grep -n -E -e "RecursionError|does not raise|[Nn]either( function)? raises|never an exception" -- src/superclaude/cli/install_user_setup.py src/superclaude/cli/issue_watch/launch.py tests/issue_watch/test_find_orca_parity.py tests/cli/test_install_user_setup.py

before:
src/superclaude/cli/issue_watch/launch.py:309:    except (ValueError, RecursionError):
src/superclaude/cli/issue_watch/launch.py:319:    never an exception (DF-36, C19). The original ``_find_orca`` does not raise
tests/issue_watch/test_find_orca_parity.py:7:Both must return the same candidate, and neither raises on a malformed reply
tests/issue_watch/test_find_orca_parity.py:70:# Malformed ``topics`` (exit 0 so that both read it); neither function raises.
tests/issue_watch/test_find_orca_parity.py:180:    """AC-25 FR-013 NFR-014 C19: neither raises on a malformed ``topics``; both give None."""
tests/issue_watch/test_find_orca_parity.py:196:    Neither raises.

after:
src/superclaude/cli/install_user_setup.py:344:            RecursionError,  # a reply nested too deeply for the JSON reader
src/superclaude/cli/issue_watch/launch.py:309:    except (ValueError, RecursionError):
src/superclaude/cli/issue_watch/launch.py:319:    never an exception (DF-36, C19). The original ``_find_orca`` does not raise
tests/issue_watch/test_find_orca_parity.py:7:Both must return the same candidate, and neither raises on a malformed reply
tests/issue_watch/test_find_orca_parity.py:70:# Malformed ``topics`` (exit 0 so that both read it); neither function raises.
tests/issue_watch/test_find_orca_parity.py:180:    """AC-25 FR-013 NFR-014 C19: neither raises on a malformed ``topics``; both give None."""
tests/issue_watch/test_find_orca_parity.py:196:    Neither raises.
tests/issue_watch/test_find_orca_parity.py:239:    ``json.loads`` raises ``RecursionError`` on it; both functions catch that

coupled sites:
- src/superclaude/cli/install_user_setup.py, the `except` tuple of `_find_orca` (the rule being fixed: it gains `RecursionError`, as `_json_object` in launch.py:309 already has).
- src/superclaude/cli/issue_watch/launch.py:319 and tests/issue_watch/test_find_orca_parity.py:7, :70, :180, :196 (the sentences that depend on the rule; they become true and stay as written).
- tests/issue_watch/test_find_orca_parity.py: one new test that both functions skip a very deeply nested reply and try the next candidate.
