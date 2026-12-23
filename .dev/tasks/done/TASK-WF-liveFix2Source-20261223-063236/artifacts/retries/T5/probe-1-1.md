8c17058c98b0a103869bbad17751c744ce83cf69

## unknown-reply-read-as-none
Defect form: text that says the session did not reply when only that no reply was read is known.
Command: grep -n -E 'no reply|reply may be before' src/superclaude/cli/sweep/{classify,models,report}.py
Before:
before: src/superclaude/cli/sweep/classify.py:421:    the same. With no reply at all the Dispatch start is the reference.
before: src/superclaude/cli/sweep/classify.py:442:    what = "no reply since" if row.last_reply else "no reply since the Dispatch start"
before: src/superclaude/cli/sweep/classify.py:1086:        return None  # the reply may be before the cut: no helper log stands in
Coupled sites: classify._last_reply (the cut-tail comment). The fallback to the Dispatch start itself is required by plan Task 3 (F-01), so the reviewer's 'skip such rows' is not taken; only the wording claims more than is known.

## progress-comment-wrong-reference
Defect form: a comment naming the last reply as the only reference for the progress value.
Command: grep -n -E 'measured from|last reply' src/superclaude/cli/sweep/{classify,models}.py
Before:
before: src/superclaude/cli/sweep/models.py:22:# The progress value of a row (issue 1599), measured from the session's last reply: ``quiet`` when
Coupled sites: the progress_of docstring (classify.py).

## after the fix pass
unknown-reply-read-as-none
after: src/superclaude/cli/sweep/classify.py:421:    the same. With no reply at all the Dispatch start is the reference.
after: src/superclaude/cli/sweep/classify.py:442:    # With no reply time, a reply may still lie before a cut tail, so only the reading is claimed.
after: src/superclaude/cli/sweep/classify.py:444:        "no reply since" if row.last_reply else "no reply read since the Dispatch start"
after: src/superclaude/cli/sweep/classify.py:1089:        return None  # the reply may be before the cut: no helper log stands in
after: src/superclaude/cli/sweep/models.py:23:# Dispatch start for a live but silent row with no reply read: ``quiet`` when that is more than
progress-comment-wrong-reference
after: src/superclaude/cli/sweep/models.py:22:# The progress value of a row (issue 1599), measured from the session's last reply, or from the
