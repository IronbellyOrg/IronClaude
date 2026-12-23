f0d39e5e41e54ac3d65d71a72c9f9f313a693ae6
family extraction (F1.1)
defect form: every reference of a list or a quotation is a claim
search command: grep -n -E -e "re.finditer|TYPED" src/superclaude/cli/review/decide/pipeline/claims.py
before-output: 55 108 109 
family unverified-rewrite (F1.3)
defect form: a rewrite that breaks the card contract or obeys the reply
search command: grep -n -E -e "_mark|authority_labels|where" src/superclaude/cli/review/decide/pipeline/claims.py
before-output: 73 76 81 89 90 91 99 103 104 111 114 117 255 259 262 264 265 307 308 
family fresh-context (F1.5)
defect form: a producing context accepted as the verifier
search command: grep -n -E -e "PRODUCERS|context" src/superclaude/cli/review/decide/pipeline/claims.py
before-output: 9 12 41 42 191 192 199 200 205 207 209 210 284 286 331 342 
family spec-text (F1.6)
defect form: the spec names the wrong agent for the verifier
search command: grep -n -E -e "decide-grader" .dev/issues/917/spec/decide-spec.md
before-output: 111 288 419 437 555 
family brief-docstring (F1.9)
defect form: a description of the brief that is not true
search command: grep -n -E -e "earlier reasoning|claim rows" src/superclaude/cli/review/decide/pipeline/claims.py
before-output: 4 149 175 
coupled sites: refs/roles/verifier.md, refs/stages.md, tests/review/decide/test_claims.py
after: 55 116 121 123 
after: 73 76 81 98 99 100 108 112 113 117 126 129 132 274 278 282 284 285 286 287 329 
after: 9 12 207 208 215 216 221 223 225 226 306 308 352 363 
after: 111 419 437 555 
after: 4 164 190 191 
