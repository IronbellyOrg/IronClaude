5c6fe73d15a84ecf615585b4bd8f0335053207f0
family: row-file-round-trip
defect form: a file whose content must come back unchanged is read with newline translation (`read_text(`), so a carriage return in a value is changed on the way back; and the CSV writer quotes a lone carriage return only on newer Python versions.
command: grep -n -F -e 'read_text(' -- .dev/eval-workspaces/exp-finding-followups/collect.py .dev/eval-workspaces/exp-finding-followups/readers.py .dev/eval-workspaces/exp-finding-followups/score.py
before:
.dev/eval-workspaces/exp-finding-followups/collect.py:22:    for raw in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").split("\n"):
.dev/eval-workspaces/exp-finding-followups/readers.py:96:    return PROMPT.read_text(encoding="utf-8").partition(SPLIT)[index].replace("{export}", str(export))
.dev/eval-workspaces/exp-finding-followups/score.py:199:    return list(csv.DictReader(io.StringIO(pathlib.Path(path).read_text(encoding="utf-8"), newline="")))
coupled sites: collect.py:22 reads a session record whose lines are JSON; a carriage return inside a JSON text is written as an escape, so the translation changes no value, and the reply file itself is compared as bytes (collect.py:117). readers.py:96 reads the prompt file of this folder, which holds no carriage return and is not read back as data. The writer side of the same round trip is score.py:179 (the CSV writer) and the one `.write_text(` of score.py (score._write); both are changed with the reader.
after:
.dev/eval-workspaces/exp-finding-followups/collect.py:22:    for raw in pathlib.Path(path).read_text(encoding="utf-8", errors="replace").split("\n"):
.dev/eval-workspaces/exp-finding-followups/readers.py:96:    return PROMPT.read_text(encoding="utf-8").partition(SPLIT)[index].replace("{export}", str(export))
(score.py no longer reads a file with `read_text(`: score.py:199 now decodes the bytes of the file, score.py:179 quotes every value, and score.py:164 writes without newline translation. test_score.py, test_row_files_are_masked_and_scanned, now holds a value with a carriage return and line feed and a lone carriage return and reads it back unchanged. The test run and the lint run after the fix are summarized again as ./artifacts/t8-green.md and ./artifacts/t8-lint.md, because the plan names t8-green.md as the last test run; the run before the fix, 302 passed, is no longer on disk.)
