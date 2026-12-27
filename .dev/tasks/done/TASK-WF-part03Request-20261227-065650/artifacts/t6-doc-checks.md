argv: uv run python /tmp/ic1671/impl5/doccheck2.py
exit code: 0
result: pass
complete: yes
summary: kind=command kept=56 of=56 truncated=no
raw: .dev/evidence/TASK-WF-part03Request-20261227-065650/t6-doc-checks-20261227T084208Z-331a6455.log sha256=331a6455c81ae13107fb7b9900184fc9941ae1a4b70dbc082d06cf572d745f13 bytes=2171 lines=56 redactions=0
@@ raw 1-56 sha256=331a6455c81ae13107fb7b9900184fc9941ae1a4b70dbc082d06cf572d745f13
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
D6 'access_control': ['wordlist']
D6 'HTTPUnauthorized': ['wordlist']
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
S9 UNAUTHORIZED: ['wordlist']
S9 DBPASSWORD: []
S9 DBpassword: []
S9 DBPassword: ['wordlist']
S9 HTTPunauthorized: []
S9 preinject: []
S9 isUnauthorized: ['wordlist']
S9 accessControl: ['wordlist']
S7 lone NO FINDINGS in fences: None
S7 fence with extra text: finding-no-answers
S2 value outside y/n: None
D4 continuation with four answers: finding-no-answers
D5 Makefile:3: ['wordlist']
D5 Dockerfile:3 token: ['wordlist', 'scan']
D5 auth/x:3: []
D2 chk in a quote before the real one: None
D2 that finding is still protected: ['tag']
S10 range with one added line: kept
S10 blank trigger: unproven
S10 quote not found: unproven
S10 renamed file, old name: ''
S10 renamed file, old name taken again: True
