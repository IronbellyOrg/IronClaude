"""Record #992 cards D4 = D4-a and D5 = D5-a (owner, chat, 2026-12-02: "D4-A Drop it", "D5-A").

Builds drafts of the #992 body, the #992 cards comment and the #1001 body from the live copies.
Each replacement must match exactly once, or the script stops.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
DATE = '2026-12-02'
W4 = 'D4-A Drop it'
W5 = 'D5-A'
TEST = '`tests/review/test_review_default_template.py:41`'


def apply(src: str, pairs, name: str) -> str:
    for old, new in pairs:
        n = src.count(old)
        if n != 1:
            sys.exit(f'{name}: expected 1 match, found {n}: {old[:80]!r}')
        src = src.replace(old, new)
    return src


body = (HERE / 'live/992.body.md').read_text()
s10 = re.search(r'^\| S10 \|.*\n', body, re.M)
if not s10:
    sys.exit('992 body: no S10 row')
s11 = (f'| S11 | Card D4: tasklist is dropped as a caller of the panel; tasklist designs enter only through RP-3 (#1000) and RP-13 (#1010) (option `D4-a`). | ✅ DECIDED | Owner answer | Yes: {DATE}, the owner\'s chat message "{W4}" | '
       'RP-4\'s plan says tasklist is not a caller. The #550 designs are not discarded. If RP-3 proves a design that needs a tasklist host, card D4 is asked again (its "Would flip" line). |\n')
s12 = (f'| S12 | Card D5: `wonsol` stays the default panel but provisional; the gates check only that the default pointer resolves to a packaged template, not which one (option `D5-a`). | ✅ DECIDED | Owner answer | Yes: {DATE}, the owner\'s chat message "{W5}" | '
       f'Matches the owner\'s PR #886 order ("provisional by owner order"). Correction to card D5 ({DATE}): a test already pins the name, {TEST} asserts the default `== "wonsol"`; RP-4 plans changing that assert so it checks only that the pointer resolves. The default does not change. |\n')
body = apply(body, [
    ('🟡 10 open, ✅ 2 answered', '🟡 8 open, ✅ 4 answered'),
    ('**Only D1 and D9 are decided (D1 on 2026-12-01, `D1-a`; D9 on 2026-12-02, `D9-a`).**',
     f'**Only D1, D4, D5 and D9 are decided (D1 on 2026-12-01, `D1-a`; D4, D5 and D9 on {DATE}, `D4-a`, `D5-a`, `D9-a`).**'),
    ('| **D4** | Does tasklist stay a caller of the panel? | 🟡 OPEN, awaiting you |',
     f'| **D4** | Does tasklist stay a caller of the panel? | ✅ ANSWERED {DATE}: `D4-a` (Owner answer; settled row S11) |'),
    ('| **D5** | Is the default 3-reviewer panel (`wonsol`) protected by a gate, or provisional? | 🟡 OPEN, awaiting you |',
     f'| **D5** | Is the default 3-reviewer panel (`wonsol`) protected by a gate, or provisional? | ✅ ANSWERED {DATE}: `D5-a` (Owner answer; settled row S12) |'),
    ('✅ Already settled: 6 decided by you,', '✅ Already settled: 8 decided by you,'),
    (s10.group(0), s10.group(0) + s11 + s12),
    ('(D2 to D8 and D10 to D12 today)', '(D2, D3, D6 to D8 and D10 to D12 today)'),
    ('tasklist designs enter only through RP-3 and RP-13, pending card D4.',
     f'tasklist designs enter only through RP-3 and RP-13 (card D4, `D4-a`, {DATE}).'),
    ('`wonsol` stays provisional (D5); read only', '`wonsol` stays provisional (card D5, `D5-a`); read only'),
    ("D5's pick keeps `wonsol` provisional;", f'Card D5 (`D5-a`, owner, {DATE}) keeps `wonsol` provisional;'),
    ('only cards D1 and D9 are answered.', 'only cards D1, D4, D5 and D9 are answered.'),
    ('(cards D2 to D8 and D10 to D12 in the first c', '(cards D2, D3, D6 to D8 and D10 to D12 in the first c'),
], '992 body')
(HERE / 'drafts/992-body.md').write_text(body)

cards = (HERE / 'live/992.cards.md').read_text()
cards = apply(cards, [
    ('an owner label (only D1 and D9 are answered: `D1-a` on 2026-12-01, settled row S9; `D9-a` on 2026-12-02, settled row S10;',
     f'an owner label (only D1, D4, D5 and D9 are answered: `D1-a` on 2026-12-01, settled row S9; `D4-a`, `D5-a` and `D9-a` on {DATE}, settled rows S11, S12 and S10;'),
    ('<summary><b>D4</b> · Does tasklist stay a caller · <code>OPEN</code></summary>\n',
     '<summary><b>D4</b> · Does tasklist stay a caller · <code>ANSWERED: D4-a</code></summary>\n\n'
     f'**✅ Owner answer.** `D4-a`, given in chat on {DATE} ("{W4}"). Class: Decided. Label: Owner answer. Scope: option a as written in the Options table below: tasklist is not a caller of the panel; its designs enter only through RP-3 (#1000) and RP-13 (#1010); the #550 designs are not discarded. Next: RP-4 (#1001) records it. The options, labels and facts below are unchanged from the filed card.\n'),
    ('<summary><b>D5</b> · Is wonsol protected or provisional · <code>OPEN</code></summary>\n',
     '<summary><b>D5</b> · Is wonsol protected or provisional · <code>ANSWERED: D5-a</code></summary>\n\n'
     f'**✅ Owner answer.** `D5-a`, given in chat on {DATE} ("{W5}"). Class: Decided. Label: Owner answer. Scope: option a: `wonsol` stays the default and stays provisional. **Correction ({DATE}):** option a\'s text "gates pin determinism only" did not match today\'s code, because {TEST} already asserts the default `== "wonsol"`. Under this answer RP-4 (#1001) plans changing that assert so the gates check only that the default pointer resolves to a packaged template; the default itself does not change. The options, labels and facts below are otherwise unchanged from the filed card.\n'),
], '992 cards')
(HERE / 'drafts/992-cards.md').write_text(cards)

rp4 = (HERE / 'live/1001.body.md').read_text()
rp4 = apply(rp4, [
    ('**Decisions: 3 open, 1 answered.**', '**Decisions: 1 open, 3 answered.**'),
    ('OPEN. Answer on the parent #992, card D4. Blocks RP-4. |',
     f'ANSWERED ({DATE}, the owner\'s words "{W4}"): `D4-a`. Recorded on #992 as settled row S11. |'),
    ('OPEN. Answer on the parent #992, card D5. Blocks RP-4. |',
     f'ANSWERED ({DATE}, the owner\'s words "{W5}"): `D5-a`. Recorded on #992 as settled row S12, with a correction: {TEST} already pins the name `wonsol`, so the plan includes changing that assert to check only that the default pointer resolves. |'),
], '1001 body')
(HERE / 'drafts/1001-body.md').write_text(rp4)
print('ok')
