ccba5a81e2fc932fa40c9007f8ddf827f978a0a9
Implementer claims, attempt 2 (not evidence).
- Built: in hook mode with uv present, the script reads standard input once with a bash read loop (at most 1048577 bytes, kept as the pieces between NUL bytes) and starts Python with exactly those bytes through a process substitution; direct modes keep the old start line.
- Why this approach: the plan allows only bash builtins, jq and uv, and no temporary file, so the bytes are kept in shell variables and replayed.
- A1 finding F2.1 (inherited TMOUT cut the read short): fixed with a local empty TMOUT in the read function.
- A2 finding F2.3 (inherited allexport put the kept input into the environment): repaired with `set +a` before the read.
- Believed met: T2.AC1 (test file: 212 passed, 2 expected failures until Task 3), T2.AC2 (byte cases pass), T2.AC3 (lines before the uv check and the Python text untouched), T2.AC4 (bash -n clean, builtins only), T2.AC5 (hooks.json untouched).
- Not handled: a non-blocking standard input (finding F2.4). The orchestrator reproduced it outside the repository (/tmp/p08-try/nb.py): bash kept 0 of 4 waiting bytes and printed a read error, Python alone read all 4.
