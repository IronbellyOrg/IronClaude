# Brief: tagsync uploads some tags twice

Issue: `tagsync run` uploads a tag again on every run when the tag has capital letters in the input list.

Scope: files under `repo/tagsync/`. Existing cache files (format 1) must keep working; do not change `CACHE_FORMAT` or the file layout. A regression test under `repo/tests/` may be added. No other file may change.

Parent-captured observations (run by the parent, in order):

- O1. `uv run tagsync run --tags Release` on an empty cache printed `uploaded 1`.
- O2. The same command again, unchanged, printed `uploaded 1`.
- O3. The cache file after O2 held `{"format": 1, "keys": ["release"]}`.
- O4. `uv run tagsync run --tags release` (lower-case) run twice printed `uploaded 1` then `uploaded 0`.

Metadata not observed: remote server logs, file mtimes.
