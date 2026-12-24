29f92c55f286eff01a3104eb27397bd7043530e3
family unverified-rewrite (F4.1)
defect form: the claim check's mark changes what the card gate measures
search command: grep -n -E -e "split\(\)|claims.MARK" src/superclaude/cli/review/decide/pipeline/cards.py
before-output: 31 109 227 363 
coupled sites: tests/review/decide/test_cards.py
after: 31 109 227 365 
