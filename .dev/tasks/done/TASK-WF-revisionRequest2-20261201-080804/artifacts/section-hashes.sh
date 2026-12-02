#!/usr/bin/env bash
# usage: section-hashes.sh <draft path>
# prints: whole=<sha256 of the file> section:<id>=<sha256 of the lines strictly between the markers, newline-joined, no trailing newline> ...
f="${1:-.dev/issues/761/gap-coverage-761.draft.md}"
ids="header register summary"; for i in $(seq 1 18); do ids="$ids gap-$i"; done; ids="$ids simplification conflicts story-lines search-scope end"
out="whole=$(sha256sum "$f" | cut -d' ' -f1)"
for id in $ids; do
  h=$(awk -v o="<!-- section:$id -->" -v c="<!-- /section:$id -->" '$0==o{f=1;next} $0==c{f=0} f' "$f" | head -c -1 | sha256sum | cut -d' ' -f1)
  out="$out section:$id=$h"
done
echo "$out"
