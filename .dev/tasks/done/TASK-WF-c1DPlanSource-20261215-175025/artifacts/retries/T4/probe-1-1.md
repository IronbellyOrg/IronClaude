d849b0c199616381fcc9702d2e6054240d3848e8
family audit-coverage
- defect form: a code or a matrix or code-table row that carries a claim word has no row in the audit
- search: grep -n -F -e E-CLK-DRIFT -e 'row 817' -e 'rows 865' -e '865' -- .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
- before: (no output: none of E-CLK-DRIFT, row 817 or 865 is in the audit)
- coupled sites: the "To change" list of the audit (it must list design rows 865 and 866), design lines 817, 865, 866 in docs/designs/sc-iteration-clickup.md
family audit-citation
- defect form: a line citation in the audit does not hold the text it is cited for
- search: grep -n -F -e '864' -e 'section 11.1' -e 'failure matrix rows' -- .dev/brainstorms/20261210-iteration-clickup-skill/c1d-told-audit.md
- before: 12:| `E-CLK-PAGE-CAP` and its S9 note | "marked incomplete" ;18:| `E-CLK-WRITE-UNKNOWN`, told and meaning | "Nothing is s;19:| `E-CLK-WRITE-FAILED`, told | "the other changes went on;
- coupled sites: the rows of E-CLK-PAGE-CAP, E-CLK-WRITE-UNKNOWN and E-CLK-WRITE-FAILED in the audit
after (family audit-coverage): 13,15,16,40,
after (family audit-citation): 12,16,
