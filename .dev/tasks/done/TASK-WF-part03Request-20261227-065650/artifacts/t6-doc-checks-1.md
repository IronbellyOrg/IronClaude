argv: uv run python /tmp/ic1671/impl5/doccheck.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=34 of=34 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t6-doc-checks-20261227T082047Z-0475199a.log sha256=0475199a777f2496d005c48bc2bfbb7ef788fbd5ab713a234dbe6d51b26f0d57 bytes=1445 lines=34 redactions=0
@@ raw 1-34 sha256=0475199a777f2496d005c48bc2bfbb7ef788fbd5ab713a234dbe6d51b26f0d57
D1 slot name in a filled text stays: {diff}|c|d
D2 tag read: False
D2 two safety= give no tag: None
D2 no tag counts as tagged: ['tag']
D3 NO FINDINGS: (None, [])
D4 continuation added to text: t more words
D4 text before the first finding refused: finding-no-answers
D4 repeated id refused: finding-no-answers
D5 path not scanned: []
D6 'drops': ['wordlist']
D6 'isAuthorized': ['wordlist']
D6 'unescaped': ['wordlist']
D6 'access control': ['wordlist']
D6 'access\n control': ['wordlist']
D6 'access_control': []
D6 'HTTPUnauthorized': []
D8 a second answer protects: ['tag']
L tag dropped behind chk= in a quote: None
D7 new name: 8
D7 old name of a renamed file: ''
D7 line no block shows gives all blocks: True
D9/D10 'F1.1 disproved quote="=="': disproved
D9/D10 'F1.1 disproved quote="b = 1"': unproven
D9/D10 'F1.1 kept trigger="z" path=new.py:2 wrong="z"': kept
D9/D10 'F1.1 kept trigger="z" path=new.py:1 wrong="z"': unproven
D9/D10 'F1.1 kept trigger="z" path=new.py wrong="z"': unproven
D9/D10 'F1.1 kept trigger="say "x"" path=new.py:2 wrong="z"': kept
D9/D10 'F1.1 kept trigger="say "x"" path=new.py:2': finding-no-answers
D9/D10 'F1.1 kept trigger="z" path=new.py:2': unproven
D9/D10 'F1.1 kept trigger="z" path=`new.py`:2 wrong="z"': finding-no-answers
D9/D10 'F1.1 unproven': unproven
D9/D10 'Here are my rulings.\nF1.1 unproven': finding-no-answers
D11 disproved forbidden finding: cannot-verify
D12 public names: (True, True)
