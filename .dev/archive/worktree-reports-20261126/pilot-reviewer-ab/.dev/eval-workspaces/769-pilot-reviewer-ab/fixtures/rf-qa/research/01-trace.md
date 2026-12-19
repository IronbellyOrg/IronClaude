# 01 Code trace: digest collector and renderer

Status: Complete

## Findings
- `collector.py` caps the whole digest at `MAX_ITEMS = 50` (collector.py:5) and applies it once, after all sources are merged (collector.py:27).
- `load_sources` opens the file and parses it with `json.load` (collector.py:11); there is no try/except, so a missing file raises FileNotFoundError.
- `fetch_items` skips entries flagged draft (collector.py:17) and does not count them.
- `render.py` starts the output with `HEADER = "# Daily digest"` (render.py:4) and appends one bullet per item (render.py:15).
- `write_digest` writes the rendered text to disk (render.py:21).

## Gaps and Questions
- No per-source limit exists. Skipped drafts are not reported anywhere.

## Key Takeaways
- Cap and draft handling live only in collector.py.
