eabd3bbb9ee60ec42ff73bf7b026cdfa100bd1ac
## review r1-1 (A1): blocking family tsv-schema-coverage (F1.1)
defect form: tsv-schemas.json lacks a schema for TSVs that wave 1 to 4 verbs write (REQ 7.5 verbs table: issues, board, fields, parents, blocked-by, known, manifest, overlaps, same-owner, connected)
command: grep -n -E '"(issues|board|fields|parents|blocked-by|known|manifest|overlaps|same-owner|connected)\.tsv"' src/superclaude/skills/sc-iteration-plan-protocol/data/tsv-schemas.json
before-output:
(no hits)
coupled sites: carryover.tsv, ongoing.tsv, selection.tsv, themes.tsv, rulings.tsv columns (REQ 7.5 shapes) in the same file; qa-counts.tsv entry (removed by DV10); qa-reads.json links row; vocabulary.json card_fields
after:
24:    "issues.tsv": {
25:      "path": "issues.tsv",
45:    "board.tsv": {
46:      "path": "board.tsv",
56:    "fields.tsv": {
57:      "path": "fields.tsv",
65:    "parents.tsv": {
66:      "path": "parents.tsv",
73:    "blocked-by.tsv": {
74:      "path": "blocked-by.tsv",
88:    "known.tsv": {
89:      "path": "known.tsv",
102:    "manifest.tsv": {
103:      "path": "manifest.tsv",
379:    "overlaps.tsv": {
394:    "same-owner.tsv": {
403:    "connected.tsv": {
