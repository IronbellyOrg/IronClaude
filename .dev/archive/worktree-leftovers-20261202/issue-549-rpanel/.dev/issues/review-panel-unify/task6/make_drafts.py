"""Record the owner's answers of 2026-12-02 to #992 cards D2, D3, D6, D7, D8, D10, D11, D12.

Owner's message (verbatim, one line each): D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A.
Builds drafts of the #992 body, the #992 cards comment and the child bodies that carry these cards.
Each replacement must match exactly once, or the script stops.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
DATE = '2026-12-02'
ANS = {  # card: (code, owner's words, what it does)
    'D2': ('D2-b', 'D2-B', "workflow relies on reflect's default engine only; #520 item 4 is recorded as not covered until reflect's default changes; RP-11 closes as not planned with these words"),
    'D3': ('D3-b', 'D3-B', "reflect's default engine flips to `panel` in RP-10 only after the blind-scored comparison G-Q1 passes"),
    'D6': ('D6-b', 'D6-b', 'the Fable and Tier 0 ban stays with #487; RP-8 closes as not planned; the tier file is not touched'),
    'D7': ('D7-a', 'D7-A', 'quality evals run on the existing hand-run rig (`.dev/eval-workspaces/tasklist-review-panel/`) now, #487 later'),
    'D8': ('D8-a', 'D8-A', "the headless-Claude backlog rule covers #487 only; the hand-run rig and reflect live runs are allowed"),
    'D10': ('D10-a', 'D10-A', '#550 is closed as superseded once RP-3 and RP-13 close, with the owner\'s go at that time'),
    'D11': ('D11-a', 'D11-A', 'branches follow the repo rule `<login>/issue-<N>`; no standing unification worktree; RP-14 records these words as replacing #549 AC5 and AC8'),
    'D12': ('D12-a', 'D12-A', "#487 stays a sibling track; the telemetry format (RP-9) moves in. The Fable check part is moot because D6-b leaves that check with #487 (INFERRED)"),
}
CARDS = ['D2', 'D3', 'D6', 'D7', 'D8', 'D10', 'D11', 'D12']


def once(src: str, old: str, new: str, name: str) -> str:
    n = src.count(old)
    if n != 1:
        sys.exit(f'{name}: expected 1 match, found {n}: {old[:80]!r}')
    return src.replace(old, new)


def status(card: str) -> str:
    code, words, what = ANS[card]
    return f'ANSWERED ({DATE}, the owner\'s words "{words}"): `{code}`: {what}. Recorded on #992 as settled row S13.'


# ---- #992 body
b = (HERE / 'live/992.body.md').read_text()
b = once(b, '🟡 8 open, ✅ 4 answered', '🟡 0 open, ✅ 12 answered', '992')
b = once(b, '**Only D1, D4, D5 and D9 are decided (D1 on 2026-12-01, `D1-a`; D4, D5 and D9 on 2026-12-02, `D4-a`, `D5-a`, `D9-a`).**',
         f'**All 12 cards are decided (D1 on 2026-12-01; the other 11 on {DATE}).**', '992')
b = once(b, 'Every other card stays `OPEN` until you answer in chat, and every "pick" is the AI agents\' suggestion, not yours.',
         'Every "pick" is the AI agents\' suggestion, not yours.', '992')
for c in CARDS:
    pat = re.compile(r'^(\| \*\*' + c + r'\*\* \| [^|]+ \| )🟡 OPEN, awaiting you[^|]*( \|)', re.M)
    b, n = pat.subn(lambda m, c=c: f'{m.group(1)}✅ ANSWERED {DATE}: `{ANS[c][0]}` (Owner answer; settled row S13){m.group(2)}', b)
    if n != 1:
        sys.exit(f'992 index row {c}: {n} matches')
b = once(b, '✅ Already settled: 8 decided by you,', '✅ Already settled: 9 decided by you,', '992')
s12 = re.search(r'^\| S12 \|.*\n', b, re.M)
if not s12:
    sys.exit('992: no S12 row')
s13 = (f'| S13 | Cards D2, D3, D6, D7, D8, D10, D11, D12: `D2-b`, `D3-b`, `D6-b`, `D7-a`, `D8-a`, `D10-a`, `D11-a`, `D12-a`. | ✅ DECIDED | Owner answer | Yes: {DATE}, one chat message listing "D11-A, D3-B, D2-B, D6-b, D12-A, D8-A, D7-A, D10-A" | '
       'What each answer does is on its card in the first comment. D12-a\'s Fable-check part is moot under D6-b (INFERRED). RP-8 and RP-11 close as not planned when the order reaches them (owner\'s go for each close). |\n')
b = b.replace(s12.group(0), s12.group(0) + s13, 1)
b = once(b, '(D2, D3, D6 to D8 and D10 to D12 today)', '(none today)', '992')
b = once(b, 'only cards D1, D4, D5 and D9 are answered.', 'all 12 cards are answered.', '992')
b = once(b, 'on the open decisions (cards D2, D3, D6 to D8 and D10 to D12 in the first comment; D1 is answered, settled row S9)',
         'on how to proceed (all 12 cards are answered; settled rows S9 to S13)', '992')
(HERE / 'drafts/992-body.md').write_text(b)

# ---- #992 cards comment
k = (HERE / 'live/992.cards.md').read_text()
k = once(k, 'an owner label (only D1, D4, D5 and D9 are answered: `D1-a` on 2026-12-01, settled row S9; `D4-a`, `D5-a` and `D9-a` on 2026-12-02, settled rows S11, S12 and S10; every other card has no owner answer yet;',
         f'an owner label (all 12 cards are answered: `D1-a` on 2026-12-01, settled row S9; `D4-a`, `D5-a` and `D9-a` on {DATE}, settled rows S11, S12 and S10; the other eight on {DATE}, settled row S13;', 'cards')
for c in CARDS:
    m = re.search(r'^<summary><b>' + c + r'</b> · ([^<]+) · <code>OPEN</code></summary>\n', k, re.M)
    if not m:
        sys.exit(f'cards: no OPEN header for {c}')
    code, words, what = ANS[c]
    new = (f'<summary><b>{c}</b> · {m.group(1)} · <code>ANSWERED: {code}</code></summary>\n\n'
           f'**✅ Owner answer.** `{code}`, given in chat on {DATE} ("{words}", in one message with the other seven answers). Class: Decided. Label: Owner answer. '
           f'Scope: {what}. The options, labels and facts below are unchanged from the filed card.\n')
    k = k.replace(m.group(0), new, 1)
(HERE / 'drafts/992-cards.md').write_text(k)

# ---- children: status cell of each card row, then the decision count
CHILD = {'1001': ['D11'], '1005': ['D6'], '1006': ['D12'], '1007': ['D3', 'D7', 'D8'], '1008': ['D2'],
         '1009': ['D2'], '1010': ['D7', 'D8'], '1011': ['D11']}
for n, cards in CHILD.items():
    s = (HERE / f'live/{n}.body.md').read_text()
    for c in cards:
        pat = re.compile(r'^(\| ' + c + r' \|.*\| )OPEN\. Answer on the parent #992, card ' + c + r'\.[^|]*\|$', re.M)
        s, k2 = pat.subn(lambda m, c=c: f'{m.group(1)}{status(c)} |', s)
        if k2 != 1:
            sys.exit(f'{n} {c}: {k2} rows')
    rows = re.findall(r'^\| D\d+ \|.*$', s, re.M)
    opened = sum(1 for r in rows if r.rstrip(' |').split('|')[-1].strip().startswith('OPEN'))
    answered = sum(1 for r in rows if 'ANSWERED' in r.split('|')[-2])
    s, k3 = re.subn(r'^\*\*Decisions: [^*]+\.\*\*', f'**Decisions: {opened} open, {answered} answered.**', s, count=1, flags=re.M)
    if k3 != 1:
        sys.exit(f'{n}: no decisions line')
    (HERE / f'drafts/{n}-body.md').write_text(s)
print('ok')
