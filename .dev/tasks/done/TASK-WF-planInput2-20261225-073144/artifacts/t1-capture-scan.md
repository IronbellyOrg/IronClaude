# Scan of the kept hang captures (2026-12-25)

Folder scanned: `tests/skills/fixtures/api_retry_hang/` (22 files). All commands were run from the checkout root and only read.

## Credentials

Command:

`grep -rhoIiE -e 'sk-ant[A-Za-z0-9_-]*|api[_-]?key[^,]{0,40}|authorization[^,]{0,40}|bearer[^,]{0,30}|password[^,]{0,30}|secret[^,]{0,30}|[a-z_]*token[a-z_]*' tests/skills/fixtures/api_retry_hang`

Result: no credential found. The only matches are ten field or feature names, none of which holds a credential value: `max_tokens` (60), `token` (60, each inside the feature name `thinking-token-count-2026-05-13`), `output_tokens_details`, `output_tokens`, `m_input_tokens`, `input_tokens`, `h_input_tokens`, `cache_read_input_tokens`, `cache_creation_input_tokens` (6 each) and `thinking_tokens` (3). No match for `sk-ant`, `api key`, `authorization`, `bearer`, `password` or `secret`.

## Home folder paths

Command: `grep -rnIc -e '/home/' tests/skills/fixtures/api_retry_hang`

Result: 0 matching lines in every file. None found.

## Line count of each file

Counted as the number of newline bytes. The largest is `run.json` with 472; no file has more than 1000 lines.

| File | Lines |
|---|---|
| PROVENANCE.md | 28 |
| error-1-before.pty | 10 |
| error-2-hang.pty | 41 |
| error-3-after-escape.pty | 41 |
| error-4-after-resume.pty | 48 |
| error-after-escape.jsonl | 23 |
| error-final.jsonl | 29 |
| error-result.json | 276 |
| error-session.jsonl | 23 |
| run.json | 472 |
| silent-1-before.pty | 10 |
| silent-2-hang.pty | 28 |
| silent-3-after-escape.pty | 30 |
| silent-4-after-resume.pty | 39 |
| silent-after-escape.jsonl | 19 |
| silent-final.jsonl | 29 |
| silent-result.json | 162 |
| silent-session.jsonl | 19 |
| slow-1-before.pty | 10 |
| slow-2-after-reply.pty | 25 |
| slow-result.json | 28 |
| slow-session.jsonl | 14 |

## No capture replaced

No hang run was made for this task and no capture file was written. The content hash of each of the 22 files as it was when this task started (`git ls-tree -r e99de774bf9f0c85b1ba474f74214db7fa94ae07 -- tests/skills/fixtures/api_retry_hang`, the snapshot of the working tree taken at the task start) equals the hash of the file on disk now (`git hash-object <file>` for each file): a comparison of the two sorted lists prints nothing.

## Refusal of a launcher script

The test program refuses to start when the given Claude Code path is a launcher script (`tests/skills/api_retry_hang_harness.py`, the check in `main` that reads the first bytes of the program). The test `test_a_launcher_script_is_refused_before_anything_starts` in `tests/skills/test_api_retry_hang_harness.py` gives it two shell scripts, one of which names `node` below its interpreter line, and asserts for each exit code 2, the words `is a launcher script` on standard error, and that the output folder was not created. Both cases pass: `./t1-test.log`, lines 3 and 4. Only the interpreter line of the program is read for the word `node`.
