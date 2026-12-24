826ca04595f496dff2bb2feff631ef1e543db365
family forged-owner (F1.1,F1.2,F1.3)
defect form: an owner label resting on text not tied to the owner's message, comment or cited record row
search command: grep -n -E -e "owner_route|origin_ref|state_word" src/superclaude/cli/review/decide/pipeline/evidence.py
before-output: 44 81 84 156 158 161
family legend-fragment (F1.4)
defect form: a legend matched by a fragment
search command: grep -n -E -e " in line| in quote" src/superclaude/cli/review/decide/pipeline/legend.py
before-output: 80 82
family partial-word (F1.5)
defect form: a quote matched as a plain substring
search command: grep -n -E -e "locate|findings.flat" src/superclaude/cli/review/decide/pipeline/evidence.py
before-output: 91 122
family named-sources (F1.6)
defect form: a source the request names that coverage does not count
search command: grep -n -F -e "request.get(" src/superclaude/cli/review/decide/pipeline/evidence.py
before-output: 50 51 170 174
family input-crash (F1.8)
defect form: a value from a run file used without becoming text
search command: grep -n -E -e "o\[.ref.\]|re.escape|origins.get" src/superclaude/cli/review/decide/pipeline/evidence.py
before-output: 84 87 173
coupled sites: tests/skills/test_decide_protocol.py, refs/stages.md
after: grep -n -E -e "owner_route|origin_ref|st... -> 44 86 93 114 187 189 195 
after: grep -n -E -e " in line| in quote" src/s... -> 84 
after: grep -n -E -e "locate|findings.flat" src... -> 100 101 
after: grep -n -F -e "request.get(" src/supercl... -> 50 53 56 204 208 
after: grep -n -E -e "o\[.ref.\]|re.escape|orig... -> 93 207 
