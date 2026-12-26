FILE: src/superclaude/skills/ccsession-tag/ccsession
LINES: 2638
RANGES: 1-500, 501-1000, 1001-1500, 1501-2000, 2001-2500, 2501-2639
PLACES:
- 2258 | decisions | "printf '\n%s%s (type a name to resume it):%s\n' "$bold" "$2" "$reset" >&2"
- 2299 | question | "ask_read_line "Session name ($hint): " "$limit" || { echo >&2; return 1; }"
- 2345 | question | "printf '%s' "$prompt" >&2"
- 2348 | question | "IFS= read -r -t 1 line || status=$?"
