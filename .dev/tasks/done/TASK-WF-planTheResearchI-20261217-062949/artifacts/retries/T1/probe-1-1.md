dd91ef4d48a6caa4f74ef851a9a25e8d677ea6fe
family: evidence-tagging
defect form: a section-map row, or a prose claim, in baseline.md that carries no [SOURCE], [MEASURED] or [NOT KNOWN] tag.
command: grep -nE '^\| [0-9]' .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md
files: .dev/tasks/to-do/TASK-WF-planTheResearchI-20261217-062949/artifacts/baseline.md
before: rows of the section map (lines 15 to 27) whose last cell has no tag: lines 15 (title), 20, 21, 22, 23, 24, 25, 26, 27; prose sentences at lines 8, 9 and 35 without a tag.
coupled sites: the section-map table header (line 14 area), the sentence under the table that counts checklist lines (line 29), the intro line 3 that states the tag rule.
after: grep -nE "^\| [0-9]" baseline.md piped to a tag filter lists no untagged row; the three prose sentences at the former lines 7, 8 and 35 now carry a tag.
after: the 'State on' cells, the intro sentences of sections 3 and 4, the closure bullets and the section 6 results now carry a tag; the closing judgment of section 4 is its own [JUDGMENT] sentence.
