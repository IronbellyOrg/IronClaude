f62549f60023bb13fde466989e5ccc67e47d3dfa
families=left-out-such-a-finding,left-out-capitals,left-out-tag-dropped
defect form: a statement in LEFT-OUT-RULES.md that is wider than what the module does
search: grep -n -E 'Such a finding|run of capitals|safety tag is dropped' LEFT-OUT-RULES.md
25: - The judgment that makes a finding with four `no` answers `minor` (a real defect) or `note` (cosmetic or a suggestion) (lines 42-43): reduced to a rule of place. Such a finding is `note` on text that existed before the task and `minor` otherwise. Neither grade changes an outcome.
76: - D6: a word of the list matches in either case at the start of a word (`_` separates words), at a change from a small to a capital letter, after a run of capitals (`HTTPToken`), or after the prefixes `un`, `in`, `de`, `non`, `mis`, `over`, `re`, also when the prefix follows a run of capitals (`HTTPUnauthorized`). Letters may follow it. The words of a phrase may be joined by `_`, `-` or nothing. The joined spellings and the two cases after a run of capitals were added after the plan, to close a gap found in review (coordinator message msg_d42d1224ac39).
87: - A find safety tag is dropped when an earlier quoted value holds `chk=`. The finding is then protected.
88: - The word list is English, and a word that is not on it, in another wording or language, is not matched. The two words of `access control` are also found joined (`access_control`, `accessControl`, `access-control`). Such a finding reaches the disprove step unless its safety tag or the safety scan protects it.
coupled: ftd/protect.py (_starts_word), ftd/reply.py (the key pattern)
after: 25:- The judgment that makes a finding with four `no` answers `minor` (a real defect) or `note` (cosmetic or a suggestio
after: 76:- D6: a word of the list matches in either case at the start of a word (`_` separates words), at a change from a smal
after: 87:- A find safety tag is dropped when an earlier quoted value holds `chk=` after white space. The finding is then prote
