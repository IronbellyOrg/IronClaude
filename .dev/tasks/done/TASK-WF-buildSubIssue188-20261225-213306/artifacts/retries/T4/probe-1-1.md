e26b6d315bf4813dc5dc561ca89d282c6e4368e2
family: note-reason-dropped
defect form: a reason for an `unknown` figure is added to the note column only when the note is still empty, so a second cause in the same row gets no reason.
command: grep -n -E '\bwhy\b' .dev/eval-workspaces/exp-subtract-first/run.py
before:
132:        why = [f"{role} snapshot {'none' if tree == 'none' else 'missing'}"
140:        why += [f"{p.name} missing" for p in (sent[0], second) if not p.is_file()] if home else ["no review folder"]
150:        if not why and cells[True][0] == UNKNOWN:
151:            why.append("finding without family=" if cells[False][0] != UNKNOWN else "finding without a usable at=")
152:        elif not why and UNKNOWN in (cells[True][1], cells[False][1]):
153:            why.append("the next fix cannot be read from review-2.md")
157:            *cells[True], UNKNOWN if only[0] == UNKNOWN else f"{only[0]}/{only[1]}", ", ".join(why)])))
coupled sites: run.py:150 and :152 are the two guarded appends (the defect); :132 and :140 add their reasons unconditionally and stay; the `missing` figures of the two added-line columns are always explained by :132, because `added` returns `missing` only for a snapshot that :132 names.
after:
132:        why = [f"{role} snapshot {'none' if tree == 'none' else 'missing'}"
140:        why += [f"{p.name} missing" for p in (sent[0], second) if not p.is_file()] if home else ["no review folder"]
152:            why.append("finding without family=" if cells[False][0] != UNKNOWN else "finding without a usable at=")
154:            why.append("the next fix cannot be read from review-2.md")
158:            *cells[True], UNKNOWN if only[0] == UNKNOWN else f"{only[0]}/{only[1]}", ", ".join(why)])))
after note: the two appends (run.py:151-154) no longer test whether the note is empty. The field reason is added when same place is unknown although all three snapshots are trees and review-1.md exists; the next-fix reason when review-2.md exists and a due figure is unknown beside a known same-place figure. Test: tests/test_counter.py test_a_missing_review_gives_unknown_and_a_note (failing-first run artifacts/t4-red-2.log, passing run artifacts/t4-green-2.log). The real table is byte-identical to artifacts/t4-table.log after the fix.
