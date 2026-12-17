# Behaviour definitions

| # | Primitive | Asserted behaviour | Defining artifact | Fetch query | Status |
|---|---|---|---|---|---|
| 1 | `python -m http.server <port> --bind 127.0.0.1 --directory <dir>` (stdlib `http.server`) | serves every file under the `--directory` root and renders a listing of any directory under it | CPython 3.11.15 `http/server.py`: `SimpleHTTPRequestHandler.__init__` sets `self.directory` from the `directory` argument, `translate_path` (line 837) maps request paths under it, `list_directory` (line 780) lists it with `os.listdir` | the code that implements serving every file under the directory root and listing a directory | fetched:stdlib-local (lines pasted in tier1-observation.md under `## Behaviour definitions`) |
