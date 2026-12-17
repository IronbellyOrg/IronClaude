"""Record #1040 card D4 = D4-b (owner, 2026-12-02, "1040: D4-b"). Each replacement must match exactly once."""
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
src = (HERE / 'live/1040.body.md').read_text()
pairs = [
    ('**Decisions: 1 open, 3 answered.**', '**Decisions: 0 open, 4 answered.**'),
    ('(Inference) | OPEN. Changes how many sub-issues Step 9 proposes. |',
     '(Inference) | ANSWERED (2026-12-02, the owner\'s words "1040: D4-b"): `D4-b`. The first eval PR is separate; 8 per-area eval PRs follow (9 in total). |'),
    ('Whether the first eval PR is one of the 8 is card D4.',
     'The first eval PR is not one of the 8 (card D4, `D4-b`).'),
    ('Part 5: the remaining per-area eval PRs as sub-issues (7 or 8, card D4).',
     'Part 5: the 8 per-area eval PRs as sub-issues (card D4, `D4-b`).'),
    ('8 under `D4-b`, 7 under `D4-a`)', '8 of them, card D4 `D4-b`)'),
    ('the per-area eval PRs (card D4 sets 7 or 8)', 'the 8 per-area eval PRs (card D4, `D4-b`)'),
    ('Your first output is a recommendation to the owner (ironbelly) on the open decision (D4), in plain English,',
     'Cards D1 to D4 are answered (2026-12-02); your first output is your plan for Steps 1 to 10 to the owner (ironbelly), in plain English,'),
]
for old, new in pairs:
    n = src.count(old)
    if n != 1:
        sys.exit(f'expected 1 match, found {n}: {old[:70]!r}')
    src = src.replace(old, new)
(HERE / 'drafts/1040-body.md').write_text(src)
print('ok')
