"""Build the #992 body, #992 cards comment and #1011 body drafts that record card D9 = D9-a.

Each replacement must match exactly once in the live text, or the script stops.
"""
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
WORDS = 'D9-A Close it now'
DATE = '2026-12-02'


def apply(src: str, pairs: list[tuple[str, str]], name: str) -> str:
    for old, new in pairs:
        n = src.count(old)
        if n != 1:
            sys.exit(f'{name}: expected 1 match, found {n}: {old[:80]!r}')
        src = src.replace(old, new)
    return src


body = (HERE / 'live/992.body.md').read_text()
body = apply(body, [
    ('🟡 11 open, ✅ 1 answered', '🟡 10 open, ✅ 2 answered'),
    ('**Only D1 is decided (2026-12-01, `D1-a`).**',
     f'**Only D1 and D9 are decided (D1 on 2026-12-01, `D1-a`; D9 on {DATE}, `D9-a`).**'),
    ('| **D9** | When does #549 close? | 🟡 OPEN, awaiting you | nothing |',
     f'| **D9** | When does #549 close? | ✅ ANSWERED {DATE}: `D9-a` (Owner answer; settled row S10) | nothing |'),
    ('✅ Already settled: 5 decided by you,', '✅ Already settled: 6 decided by you,'),
    ('findings summarised in the #992 comment "Why D1-a carries a condition" (2026-12-01) |\n',
     'findings summarised in the #992 comment "Why D1-a carries a condition" (2026-12-01) |\n'
     f'| S10 | Card D9: #549 closes now; its leftover items (AC4 final check, AC5, AC6, AC8) are carried by RP-14 (#1011), which replaces #549\'s own close rule (option `D9-a`). | ✅ DECIDED | Owner answer | Yes: {DATE}, the owner\'s chat message "{WORDS}" | #549 closed as not planned on {DATE} with a comment pointing to #992 and #1011. RP-14 still records evidence for AC4, AC5, AC6 and AC8 under card D11. |\n'),
    ('(D2 to D12 today)', '(D2 to D8 and D10 to D12 today)'),
    ('and #549 stays open until RP-14 closes (card D9).',
     f'and #549 was closed on {DATE} (card D9, `D9-a`).'),
    ('| #549 "[FEATURE] Review-Panel Merged Efforts" | OPEN, tracker |',
     f'| #549 "[FEATURE] Review-Panel Merged Efforts" | CLOSED {DATE}, was the tracker |'),
    ('| Replaced as tracker; stays open until RP-14 closes (card D9); gets a mapping comment |',
     f'| Replaced as tracker; got a mapping comment; closed {DATE} (card D9, `D9-a`); its leftover items are RP-14 (#1011) |'),
    ('and all 14 children are not built, and no card is answered.',
     'and all 14 children are not built; only cards D1 and D9 are answered.'),
    ('on the open decisions (cards D2 to D12 in the first c',
     'on the open decisions (cards D2 to D8 and D10 to D12 in the first c'),
], '992 body')
(HERE / 'drafts').mkdir(exist_ok=True)
(HERE / 'drafts/992-body.md').write_text(body)

cards = (HERE / 'live/992.cards.md').read_text()
cards = apply(cards, [
    ('an owner label (only D1 is answered, `D1-a` on 2026-12-01, settled row S9; every other card has no owner answer yet;',
     f'an owner label (only D1 and D9 are answered: `D1-a` on 2026-12-01, settled row S9; `D9-a` on {DATE}, settled row S10; every other card has no owner answer yet;'),
    ('<summary><b>D9</b> · When #549 closes · <code>OPEN</code></summary>\n',
     '<summary><b>D9</b> · When #549 closes · <code>ANSWERED: D9-a</code></summary>\n\n'
     f'**✅ Owner answer.** `D9-a`, given in chat on {DATE} ("{WORDS}"). Class: Decided. Label: Owner answer. Scope: option a as written in the Options table below: #549 closes now, and RP-14 (#1011) replaces #549\'s own close rule (AC8) and still records AC4, AC5, AC6 and AC8 under card D11. Next: #549 is closed as not planned with a comment pointing to #992 and #1011. The options, labels and facts below are unchanged from the filed card.\n'),
], '992 cards')
(HERE / 'drafts/992-cards.md').write_text(cards)

rp14 = (HERE / 'live/1011.body.md').read_text()
rp14 = apply(rp14, [
    ('When this closes, #549 is closed per card D9 (D9-b).** Nothing here is built yet; #549 stays open until this closes.',
     f'#549 was closed on {DATE} (card D9, `D9-a`, the owner\'s words "{WORDS}"); this issue now holds #549\'s close rule.** Nothing here is built yet.'),
    ('**Decisions: 2 open.**', '**Decisions: 1 open, 1 answered.**'),
    ('| OPEN. Answer on the parent #992, card D9. Blocks closing #549. RP-14 closing triggers closing #549 as this card says. |',
     f'| ANSWERED ({DATE}, the owner\'s words "{WORDS}"): `D9-a`. Recorded on #992 as settled row S10; #549 closed the same day. |'),
    ('One record file with the Gate C checklist; #549 closed afterwards per D9.',
     f'One record file with the Gate C checklist; #549 is already closed ({DATE}, card D9).'),
    ('- G3: When this closes, close #549 per D9 (D9-b).',
     f'- G3: N/A: #549 was closed on {DATE} under card D9 (`D9-a`); its AC4, AC5, AC6 and AC8 are carried by G1 and G2 here.'),
    ('  - #549 (open): closed per D9 when this closes.',
     f'  - #549 (closed {DATE}, card D9 `D9-a`): its leftover items live here.'),
    ('Nothing here is built yet; #549 stays open until this closes. Your first output',
     f'Nothing here is built yet; #549 was closed on {DATE} (card D9) and this issue holds its close rule. Your first output'),
], '1011 body')
(HERE / 'drafts/1011-body.md').write_text(rp14)
print('ok')
