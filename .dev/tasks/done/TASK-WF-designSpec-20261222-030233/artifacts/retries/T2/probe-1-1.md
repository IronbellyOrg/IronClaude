28b3b36164c984f29a670ba67758d05cbb03ac6b
family: label-read-no-newline
defect form: `IFS= read -r <var> < "$file" ... || <var>=""` empties the variable when the file has no final newline, because `read` returns 1 at the end of such a file.
command: grep -n -F -e 'IFS= read -r' -- src/superclaude/skills/ccsession-tag/ccsession
before-output (touched file; run by /tmp/rf925-probe-T2.sh): 16 hits; the only one that assigns `""` after a failed read is line 441 (`IFS= read -r id < "$file" 2>/dev/null || id=""`); lines 476, 506 and 530 end `|| true` and keep a partial last line.
coupled sites: lines 627 and 634 read a label's first line with `head -n 1`, which also keeps an unterminated line; no other line states or depends on the id being read by `read`.
after: re-run of the probe command after the fix: no site assigns the empty string after a failed read; line 441 now ends `|| true`.
