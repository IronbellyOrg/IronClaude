eccea89c6712372eb59cd470007133d84538ce93

## Family: wrong-cut-count

defect form: a printed count of left-out lines counts one line more than once, or counts a line that is printed.

command:

```
grep -n -E -e 'lost|_count\(|cut = |failures-elided|total' -- src/superclaude/cli/evidence/summarize.py
```

before:

```
116:def _count(tally: list[int], number: int) -> None:
128:        self.lost = [[0, 0, 0] for _ in range(4)]
140:            _count(self.lost[priority], number)
693:    lost = [list(tally) for tally in keep.lost]
694:    if not any(tally[0] for tally in lost):
701:            return everything, lost
708:        full = priority > FAILING and lost[FAILING][0]
720:                _count(lost[priority], number)
721:    return chosen, lost
728:    chosen, lost = _fit(pick.keep, lines_left, bytes_left)
729:    truncated = any(tally[0] for tally in lost)
730:    total = None
733:        total = len(set().union(*whole.buckets)) + sum(t[0] for t in whole.lost)
734:        chosen, lost = _fit(pick.fallback, lines_left - 2, bytes_left - _NOTE_BYTES)
735:    if lost[OUTCOME][0]:
752:    failures, first, last = lost[FAILING]
753:    if total is None:
754:        cut = sum(tally[0] for i, tally in enumerate(lost) if i != FAILING)
756:        cut = total - len(numbers)
760:        body.append(f"failures-elided: {failures} raw: {first}-{last}".encode())
```

coupled sites: `Keep.add` (counts an overflowed line on every add), `_fit` (counts a line once per priority group), `_blocks` (the printed numbers, the diff fallback total); tests/evidence/test_summarize_command.py.
after:

```
116:def _count(tally: list[int], number: int) -> None:
150:        self.lost = [[0, 0, 0] for _ in range(4)]
167:            _count(self.lost[priority], number)
720:    lost = [list(tally) for tally in keep.lost]
721:    if not any(tally[0] for tally in lost):
728:            return everything, lost
735:        full = priority > FAILING and lost[FAILING][0]
747:                _count(lost[priority], number)
748:    return chosen, lost
755:    chosen, lost = _fit(pick.keep, lines_left, bytes_left)
756:    truncated = any(tally[0] for tally in lost)
760:        chosen, lost = _fit(source, lines_left - 2, bytes_left - _NOTE_BYTES)
761:    if lost[OUTCOME][0]:
778:    lost_failing, first, last = lost[FAILING]
780:    if lost_failing:  # a failing line printed from another priority is not elided
782:    cut = len(pick.keep.picked) - len(numbers) - failures if truncated else 0
786:        body.append(f"failures-elided: {failures} raw: {first}-{last}".encode())
```
