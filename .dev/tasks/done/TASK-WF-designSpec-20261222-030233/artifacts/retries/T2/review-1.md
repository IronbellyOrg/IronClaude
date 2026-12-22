28b3b36164c984f29a670ba67758d05cbb03ac6b 278ab4581f779912a909dcdab3e52ff17796bed8
T2.AC1: met, with one edge case (F1.1). T2.AC1@src/superclaude/skills/ccsession-tag/ccsession:424-465 and :960-969.
T2.AC2: met. T2.AC2@src/superclaude/skills/ccsession-tag/ccsession:449-452.
T2.AC3: met. T2.AC3@src/superclaude/skills/ccsession-tag/ccsession:435-438 and :445-464.
T2.AC4: met. T2.AC4@src/superclaude/skills/ccsession-tag/ccsession:437.
T2.AC5: met. T2.AC5@src/superclaude/skills/ccsession-tag/ccsession:434-465.
F1.1 sev=blocking trigger=B1 ac=T2.AC1 at=src/superclaude/skills/ccsession-tag/ccsession:441 anchor=when the label file for `COORD-Repo` holds a session id on line 1 chk=y,n,n,n family=label-read-no-newline fix=read the first line so an unterminated last line keeps its text (`|| true`, as the other label readers do) first=A1 origin=new: `IFS= read -r id < "$file" 2>/dev/null || id=""` sets id to the text of a label file that has no final newline, then returns 1, so `|| id=""` wipes it; the resume matches are skipped and a live resume holder is reported free.
