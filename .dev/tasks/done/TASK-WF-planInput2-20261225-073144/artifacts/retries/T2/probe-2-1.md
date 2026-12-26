6fda5b3b6fad9366c292082c93c9af68fe0b3df6
family: run-end-record-lost
defect form: a log split into lines with str.splitlines, which also cuts at U+2028, U+2029 and U+0085 inside a record
command: grep -n -e "splitlines" src/superclaude/cli/sweep/probes.py
before:
  430:    first_err = err.splitlines()[0].strip() if err else ""
  494:        detail = proc.stderr.decode("utf-8", "replace").strip().splitlines()
  553:        lines = proc.stderr.decode("utf-8", "replace").strip().splitlines()
  587:        lines = proc.stderr.decode("utf-8", "replace").strip().splitlines()
  868:    return any(line.lstrip().startswith("FINAL:") for line in text.splitlines())
  1342:    for line in data.decode("utf-8", "replace").splitlines():
  1400:    did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
  1427:            for line in whole.decode("utf-8", "replace").splitlines()
  1568:        lines = data.decode("utf-8", "replace").splitlines()
  1677:            lines = [s.strip() for s in path.read_text("utf-8", "replace").splitlines()]
  2146:        for line in head.decode("utf-8", "replace").splitlines()[:5]:
  2158:            for line in text.decode("utf-8", "replace").splitlines()
coupled sites: lines 1342 (_tail_from_bytes), 1427 (_read_backward, which must split like _tail_from_bytes) and the sentence at 1400 that says so; 1568 (helper read). The other hits split command output, a FINAL ledger, a status file and file heads, not session log records, and are not edited.
after: 1330:    """Each ``str.splitlines`` piece of ``text``; before the pieces of a cut record, that record.
after: 1332:    The ask scan keeps ``str.splitlines`` (INV-002, ``tests/sweep/test_transcript_backward.py``),
after: 1336:    for whole in text.split("\n"):
after: 1337:        pieces = whole.splitlines()
after: 1417:    did. Lines are split with ``str.splitlines`` like ``_tail_from_bytes``, so both agree on
after: 1444:            for line in whole.decode("utf-8", "replace").splitlines()
after: 1585:        lines = data.decode("utf-8", "replace").split("\n")
after: lines 1342 and 1427 of the before-output keep str.splitlines: tests/sweep/test_transcript_backward.py (test_a_reply_with_a_raw_line_separator_is_seen_alike_by_the_loop_and_the_final_parse, INV-002) pins that split for the ask scan and T2.AC4 forbids editing that file; the run rule gets the whole record through _log_pieces instead
