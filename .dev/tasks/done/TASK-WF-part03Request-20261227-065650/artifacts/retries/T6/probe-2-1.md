f62549f60023bb13fde466989e5ccc67e47d3dfa
families=left-out-any-line (probe written after the brief run)
defect form: a statement about which reply lines are refused that is wider than the readers
search: grep -n 'unreadable' .dev/eval-workspaces/exp-find-then-disprove/LEFT-OUT-RULES.md
32:- A reply that cannot be read (lines 102 and 374): the live run asks once more and stops when the second reply cannot
74:- D4: blank lines and bare code-fence lines (three backticks, alone or followed by letters) are skipped. After a find
86:- In a find reply, a line before the first finding that is not blank and not a bare code-fence line makes the reply u
92:- A `kept` line that lacks a field and holds a quote mark inside `trigger=` or `wrong=` makes the reply unreadable in
93:- In `path=`, code marks around the file name alone (the name in backticks, then `:2`) make a disprove reply unreadab
coupled: .dev/eval-workspaces/exp-find-then-disprove/ftd/reply.py (parse_find, parse_disprove)
