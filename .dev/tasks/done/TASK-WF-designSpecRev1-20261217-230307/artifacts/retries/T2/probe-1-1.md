b8d650633ef128aeba3c4dd4b0e74e8ef76e284b
family: ack-without-fsync
defect form: a code path acknowledges an append (ok=True) without having fsynced the bytes this call returns for
command: grep -n -E "duplicate|_fsync\(" src/superclaude/cli/asks/decision_store.py
before-output:
52:    """``appended``, ``duplicate`` (zero lines written) or ``refused`` (with a ``reason``).
57:    duplicate, the original) and ``offset`` its byte offset.
68:        return self.status in ("appended", "duplicate")
220:        _fsync(fd)
254:    _fsync(fd)
279:                return AppendResult("duplicate", event=original, offset=offset)
coupled sites: decision_store.py:279 (the duplicate return), decision_store.py:309 (the docstring claim), tests/asks/test_decision_append.py:255-265 (pins the retry-returns-duplicate behavior)
after:
52:    """``appended``, ``duplicate`` (zero lines written) or ``refused`` (with a ``reason``).
57:    duplicate, the original) and ``offset`` its byte offset.
68:        return self.status in ("appended", "duplicate")
220:        _fsync(fd)
254:    _fsync(fd)
279:                _fsync(fd)  # F1.1: an earlier attempt may have failed its fsync; acknowledge only durable bytes
280:                return AppendResult("duplicate", event=original, offset=offset)
