#!/usr/bin/env bash
# Prints: whole=<sha256> section:<id>=<sha256> ... for the 26 section ids of the issue 761 gap-coverage draft.
# Section hash = sha256 of the lines strictly between the opening and the closing marker line,
# joined by newlines with no trailing newline.
# usage: section-hashes.sh [draft-path]   (default .dev/issues/761/gap-coverage-761.draft.md)
f="${1:-.dev/issues/761/gap-coverage-761.draft.md}"
ids="header register summary"
for i in $(seq 1 18); do ids="$ids gap-$i"; done
ids="$ids simplification conflicts story-lines search-scope end"
out="whole=$(sha256sum "$f" | cut -d' ' -f1)"
for id in $ids; do
  h=$(awk -v o="<!-- section:$id -->" -v c="<!-- /section:$id -->" '$0==o{f=1;next} $0==c{f=0} f' "$f" | head -c -1 | sha256sum | cut -d' ' -f1)
  out="$out section:$id=$h"
done
echo "$out"
