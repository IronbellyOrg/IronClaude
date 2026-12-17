47b602cacb74eb7c95eb63dc1e5bed7f87d8b781
Implementer claims (attempt 3, brief T4_brief-3.md; not verified):
- Reused the attempt-2 draft text (read back from the checkpoint tree a2, 3dfcd5d2ca876d6a3b26ddcdd89644ef4f325ce4), which the A2 review found compliant except F2.1, instead of redoing the four gap sections by hand.
- Fixed F2.1: in row S-265 the grep pattern is now written 'A5\|not-authorized\|amendment', so the row has 10 cell pipes like the register header.
- Ran the brief's final gate once after the last draft edit: register rows that differ from the start copy all have 10 pipes; no changed claim-table row differs from its own header (only the old gap 9 row `#698 (S-63), #722 (S-42)` with 10 against 6 is unchanged from the start); section hashes differ from D3 only in register, gap-2, gap-3, gap-9 and gap-10.
- Installed the attempt-2 feed records (their S-265 record already quotes the escaped pattern) and appended one D4 line computed from the final draft.
- Not re-done in this attempt: the pin 2 reads and pull request blame maps behind each sentence; they stand as reviewed in A2.
- After the A3 review failed (F3.1), a local repair fixed the listed spots (repair-3-1.md, tree a306810f779dc8511bdc2585990d9a4c860e97b2); the re-review confirmed F3.1 for its listed spots and raised F3.2 in the same family at three sibling spots (:608, :278, :1238) that the repair probe missed, so the family is still open and the in-place fix failed.
