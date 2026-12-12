e41908ccba87eefe4d13545c90f346857c1c2f94
family: missing-candidate
defect form: a sentence or table cell the v5.0.2 numbers or commit 1 make false is not in the worksheet.
command: grep -nE "Candidate \(|unscored|Not known yet|last changed|20% below" src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
before: 22 matching lines
coupled sites: the worksheet entries C01 to C29, footnote l, the 2b introduction.
family: incomplete-entry
defect form: a FALSE-BY-SCORES entry quotes part of a sentence or lacks v5.0.2 values or a URL.
command: grep -nE "^## C|Source URLs" .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
before: 29 entries, 18 with source URLs
coupled sites: C07, C08, C25.
family: misclass
defect form: a HISTORICAL or TRUE class on a sentence the v5.0.2 values contradict.
command: grep -nE "HISTORICAL|TRUE" .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
before: 10 entries
coupled sites: C12, C24.
after:
22
33
family: missing-candidate (repair, F2.1)
defect form: the header bullet Muse Wonder rows 2026-10-14 is false and not listed.
command: grep -nF -e "Muse Wonder rows" src/superclaude/skills/ccsession-tag/MODEL-TIERS.md
before: 6:  (Muse Wonder rows: 2026-10-14).;345:- **[h]** Muse Wonder rows checked 2026-10-14. Intelligence, HLE and Terminal-Bench fr;
coupled sites: footnote h (C25) names the same date.
family: evidence-precision (repair, F2.2)
defect form: a worksheet entry cites a URL that is not the source of the quoted values.
command: grep -nF -e "muse-wonder" .dev/tasks/to-do/TASK-WF-addMuseEmber10To-20261209-032024/artifacts/false-sentences.md
before: 30:- Source URLs: https://artificialanalysis.ai/models/muse-wonder;148:- Quote: - **[h]** Muse Wonder rows checked 2026-10-14. Intelligen;150:- Source URLs: https://artificialanalysis.ai/models/muse-wonder-fu;
coupled sites: C04 and C25.
after:
198:- Quote: (Muse Wonder rows: 2026-10-14)
149:- Note: The Muse Wonder rows of table 2a were read from the Artificial Analysis pages 
150:- Source URLs: https://artificialanalysis.ai/models/muse-wonder-full; https://artifici
