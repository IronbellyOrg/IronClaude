# Synthesis: digest per-source cap

## 2. Current State
| # | Claim | Evidence |
|---|-------|----------|
| 1 | The digest is capped globally at 50 items | `MAX_ITEMS = 50` at digest/collector.py:5 |
| 2 | Draft entries are skipped silently | `if entry.get("draft"):` at digest/collector.py:17 |
| 3 | The cap is applied after merging all sources | `return result[:MAX_ITEMS]` at digest/collector.py:27 |
| 4 | Output begins with a fixed header | `HEADER = "# Daily digest"` at digest/render.py:4 |
| 5 | Each item becomes one Markdown bullet | `lines.append(render_item(item))` at digest/render.py:15 |
| 6 | The digest file is written by `write_digest` | `fh.write(render())` at digest/render.py:12 |
| 7 | Sources are opened as UTF-8 text | `with open(path, encoding="utf-8") as fh:` at digest/collector.py:10 |
| 8 | Fetched results are cached for five minutes | `CACHE_TTL = 300` at digest/cache.py:8 |

## 4. Gap Analysis
| Gap | Current State | Target State | Severity | Notes |
|-----|---------------|--------------|----------|-------|
| G1 | One global cap of 50 | A cap per source | High | collector.py:27 |
| G2 | Drafts skipped, not counted | Count of skipped drafts reported | Medium | collector.py:17 |
| G3 | Missing sources file raises | Clear error, empty digest | Medium | collector.py:11 |

## 6. Options
| Criterion | Option A: cap in fetch_items | Option B: cap in collect | Option C: config-driven cap per source |
|-----------|------------------------------|--------------------------|-----------------------------------------|
| Effort | Low | Low | Medium |
| Risk | Low | Medium | Medium |
| Files | collector.py | collector.py | collector.py, sources.json |

## 8. Implementation Plan
| Step | Action | Files | Details |
|------|--------|-------|---------|
| 1 (G1) | Add `PER_SOURCE_MAX` and slice inside `fetch_items` | digest/collector.py | Option A |
| 2 (G3) | Catch FileNotFoundError in `load_sources`, return `[]` | digest/collector.py | log one warning |
| 3 (G3) | Update the installed command `~/.claude/commands/sc/digest.md` so it tells the agent: "Read src/superclaude/skills/sc-digest-protocol/SKILL.md to confirm the flags before running" | ~/.claude/commands/sc/digest.md | wording only |
| 4 | Maintainers edit `src/superclaude/skills/sc-digest-protocol/SKILL.md`, then run `make sync-dev` to refresh the dev copies | src/superclaude/skills/sc-digest-protocol/SKILL.md | docs |
